#!/usr/bin/env python3
"""Render a self-contained card HTML into a PNG image via headless Chromium (CDP).

Usage:
    render_card_image.py CARD.html --output card.png [--width 1000] [--scale 2]

Requires: chromium / chromium-browser / google-chrome on PATH, python websocket-client.
No playwright/puppeteer needed; talks to Chromium's DevTools protocol directly.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import websocket  # websocket-client

CHROME_CANDIDATES = [
    "chromium",
    "chromium-browser",
    "google-chrome",
    "google-chrome-stable",
]


def find_chrome() -> str:
    for name in CHROME_CANDIDATES:
        path = shutil.which(name)
        if path:
            return path
    raise RuntimeError(
        "no chromium/google-chrome found on PATH; install chromium or chromium-browser"
    )


def _http_json(url: str, method: str = "GET") -> dict | list:
    req = urllib.request.Request(url, method=method)
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


class CDP:
    def __init__(self, ws_url: str):
        self.ws = websocket.create_connection(ws_url, timeout=30)
        self._next_id = 1

    def call(self, method: str, params: dict | None = None) -> dict:
        msg_id = self._next_id
        self._next_id += 1
        self.ws.send(json.dumps({"id": msg_id, "method": method, "params": params or {}}))
        while True:
            payload = json.loads(self.ws.recv())
            if payload.get("id") == msg_id:
                if "error" in payload:
                    raise RuntimeError(f"CDP {method}: {payload['error']}")
                return payload.get("result", {})

    def close(self) -> None:
        try:
            self.ws.close()
        except Exception:
            pass


class CardOverflowError(RuntimeError):
    """A fixed-canvas card clips its footer: .meta bottom is outside .card bottom."""


OVERFLOW_CHECK_EXPR = """
(() => {
  const card = document.querySelector('.card');
  const meta = document.querySelector('.meta');
  if (!card || !meta) return null;
  const c = card.getBoundingClientRect();
  const m = meta.getBoundingClientRect();
  // Cropped content does NOT extend past the card in geometry: the flex panel
  // keeps overflowing content inside the card's own coordinate space and
  // overflow:hidden paints only the canvas. The reliable crop signal is the
  // gap between the natural document height (scrollHeight) and the painted
  // client height, cross-checked against the meta rect itself.
  return {cardBottom: c.bottom, metaBottom: m.bottom,
          scrollHeight: card.scrollHeight, clientHeight: card.clientHeight,
          clipped: card.scrollHeight - card.clientHeight,
          overflow: Math.max(m.bottom - c.bottom,
                             card.scrollHeight - card.clientHeight)};
})()
"""


def check_meta_overflow(cdp: "CDP") -> dict | None:
    """Fail loudly when the meta footer is cropped out of a fixed-size card.

    Silent cropping was the recurring 2026-12 incident: overflow:hidden hides
    the footer and nothing notices until the card is on a phone. Geometry
    alone cannot see it (clipped content stays inside the card's coordinate
    space), so the gate reads scrollHeight vs clientHeight as well as the meta
    rect. Only applies when the page has the .card/.meta structure (halo
    article cards); other HTML renders through unchanged. 1px slack allowed.
    """
    info = cdp.call(
        "Runtime.evaluate", {"expression": OVERFLOW_CHECK_EXPR, "returnByValue": True}
    )["result"].get("value")
    if not info:
        return None
    overflow = float(info["overflow"])
    if overflow > 1.0:
        raise CardOverflowError(
            "card crops its content: overflow %.1fpx (meta bottom %.1f, card bottom "
            "%.1f, scrollHeight %.1f vs clientHeight %.1f) - shrink cover/type in "
            "the card builder instead of clipping silently"
            % (overflow, info["metaBottom"], info["cardBottom"],
               info["scrollHeight"], info["clientHeight"])
        )
    return info


def render_card(
    html_path: str | os.PathLike[str],
    output_path: str | os.PathLike[str],
    *,
    width: int = 1000,
    scale: float = 2.0,
    max_height: int = 20000,
    timeout: float = 60,
    selector: str = "",
) -> dict:
    html_path = str(Path(html_path).resolve())
    output_path = str(Path(output_path).resolve())
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    if not os.path.isfile(html_path):
        raise FileNotFoundError(html_path)

    chrome = find_chrome()
    port = 9222 + os.getpid() % 500
    # snap chromium's AppArmor profile blocks writing under ~ hidden dirs;
    # keep the throwaway profile in the system temp dir instead.
    user_data = tempfile.mkdtemp(prefix="render-card-chrome-", dir="/tmp")
    proc = subprocess.Popen(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            "--disable-dev-shm-usage",
            f"--remote-debugging-port={port}",
            f"--user-data-dir={user_data}",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        version = None
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                version = _http_json(f"http://127.0.0.1:{port}/json/version")
                break
            except Exception:
                time.sleep(0.25)
        if version is None:
            raise RuntimeError("chromium devtools endpoint did not come up")

        target = _http_json(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT")
        cdp = CDP(target["webSocketDebuggerUrl"])
        try:
            cdp.call("Page.enable")
            cdp.call(
                "Emulation.setDeviceMetricsOverride",
                {
                    "width": width,
                    "height": 1000,
                    "deviceScaleFactor": scale,
                    "mobile": False,
                },
            )
            # Inject the document instead of navigating to file://: snap
            # chromium's confinement cannot read files under ~/.hermes (hidden
            # dirs) and silently fails to a chrome-error page. The card HTML is
            # self-contained (covers are data-URLs), so frame injection renders
            # it identically without any filesystem access.
            html_source = Path(html_path).read_text(encoding="utf-8")
            cdp.call("Page.setDocumentContent", {"frameId": target["id"], "html": html_source})
            time.sleep(0.4)  # let the injected document parse and lay out

            # Confirm the probe is running inside the card document, not a
            # blank or error page: an injected halo card always has a .card or
            # non-trivial body content.
            deadline = time.time() + timeout
            while time.time() < deadline:
                state = cdp.call(
                    "Runtime.evaluate",
                    {"expression": (
                        "document.readyState + '|' + "
                        "(document.body ? document.body.innerHTML.length : 0)"
                    ), "returnByValue": True},
                )["result"].get("value")
                if state and state.startswith("complete|"):
                    try:
                        if int(state.split("|", 1)[1]) > 100:
                            break
                    except (ValueError, IndexError):
                        pass
                time.sleep(0.2)
            else:
                raise RuntimeError("page load timed out")

            # let fonts settle
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": "document.fonts && document.fonts.ready ? 'fonts-api' : 'no-api'",
                    "returnByValue": True,
                },
            )
            time.sleep(0.6)

            # Anti-crop gate: layout is final at this viewport (the card is a
            # fixed pixel canvas, so reflow at the measured height cannot change
            # whether the footer fits).
            meta_check = check_meta_overflow(cdp)

            height = 0
            if selector:
                # A fixed-size design (e.g. a 16:9 card) is smaller than the
                # synthetic viewport, so document scrollHeight reports the
                # viewport and leaves a paper-coloured band below the artwork.
                # Measure the element itself instead.
                expr = (
                    "(() => { const el = document.querySelector(%r);"
                    " if (!el) return null; const r = el.getBoundingClientRect();"
                    " return [Math.ceil(r.width), Math.ceil(r.height)]; })()" % selector
                )
                box = cdp.call(
                    "Runtime.evaluate", {"expression": expr, "returnByValue": True}
                )["result"].get("value")
                if box:
                    width, height = int(box[0]), int(box[1])
            if not (selector and height):
                height = cdp.call(
                    "Runtime.evaluate",
                    {
                        "expression": (
                            "Math.ceil(Math.max("
                            "document.documentElement.scrollHeight,"
                            "document.body ? document.body.scrollHeight : 0))"
                        ),
                        "returnByValue": True,
                    },
                )["result"].get("value", 1000)
            height = max(1, min(int(height), max_height))

            cdp.call(
                "Emulation.setDeviceMetricsOverride",
                {
                    "width": width,
                    "height": height,
                    "deviceScaleFactor": scale,
                    "mobile": False,
                },
            )
            time.sleep(0.3)

            shot = cdp.call(
                "Page.captureScreenshot",
                {
                    "format": "png",
                    "clip": {
                        "x": 0,
                        "y": 0,
                        "width": width,
                        "height": height,
                        "scale": scale,
                    },
                    "captureBeyondViewport": True,
                },
            )
            with open(output_path, "wb") as handle:
                handle.write(base64.b64decode(shot["data"]))
        finally:
            cdp.close()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()
        shutil.rmtree(user_data, ignore_errors=True)

    result = {
        "output": output_path,
        "width_css": width,
        "height_css": height,
        "scale": scale,
        "bytes": os.path.getsize(output_path),
    }
    if meta_check:
        result["meta_bottom"] = round(meta_check["metaBottom"], 2)
        result["card_bottom"] = round(meta_check["cardBottom"], 2)
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", help="Card HTML file to render")
    parser.add_argument("--output", "-o", required=True, help="PNG output path")
    parser.add_argument("--width", type=int, default=1000, help="Viewport width in CSS px (default 1000)")
    parser.add_argument("--scale", type=float, default=2.0, help="Device scale factor for retina output (default 2)")
    parser.add_argument("--max-height", type=int, default=20000, help="Height cap in CSS px")
    parser.add_argument("--timeout", type=float, default=60)
    parser.add_argument(
        "--selector",
        default="",
        help="Crop to this CSS selector's box instead of the whole document",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        info = render_card(
            args.html,
            args.output,
            width=args.width,
            scale=args.scale,
            max_height=args.max_height,
            timeout=args.timeout,
            selector=args.selector,
        )
    except CardOverflowError as exc:
        print(f"[ERR] {exc}", file=sys.stderr)
        return 3
    print(json.dumps(info, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
