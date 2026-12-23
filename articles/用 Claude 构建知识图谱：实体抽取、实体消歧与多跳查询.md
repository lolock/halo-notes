# 用 Claude 构建知识图谱：实体抽取、实体消歧与多跳查询 / Knowledge Graph Construction with Claude

- 原始链接：https://platform.claude.com/cookbook/capabilities-knowledge-graph-guide
- 作者：Anthropic
- 发布时间：2026-03-23
- 来源：Claude Cookbook

---

<!-- bilingual:section -->

<!-- lang:zh -->

你手头有一堆非结构化文档，却要回答一些横跨多篇文档的问题——“谁和做过 X 项目的人共事？”“哪些供应商和这次事故有关？”没有任何一篇文档里写着答案，RAG 检索也没法替你把事实串起来。你需要一张知识图谱：**实体**作为节点，**带类型的关系**作为边，多跳推理于是变成图上的遍历。

过去要搭这样一张图，意味着为你的领域训练命名实体识别器、训练关系分类器、再写一套实体消歧的启发式规则，而且数据一变，这三样都要跟着维护。在 Claude 这里，每一个环节都可以只是一个提示词。

<!-- lang:en -->

You have a pile of unstructured documents and need to answer questions that span them — "who works with people who worked on project X", "which vendors are connected to this incident". No single document contains the answer. RAG retrieval won't chain the facts for you. You need a knowledge graph: **entities** as nodes, **typed relations** as edges, so that multi-hop reasoning becomes graph traversal.

Building one used to mean training a named-entity recognizer on your domain, training a relation classifier, writing entity-resolution heuristics, and maintaining all three as your data shifted. With Claude, each of those stages becomes a prompt.

<!-- /bilingual:section -->

## 你将学到什么 / What you'll learn

<!-- bilingual:section -->

<!-- lang:zh -->

读完这份指南，你将能够：

- 用**结构化输出**从任意文本里抽取带类型的实体和主谓宾三元组，不需要任何训练数据
- 用 **Claude 驱动的实体消歧**把同一实体的不同表面形式收敛成规范节点，取代脆弱的字符串相似度启发式
- 组装并查询一张内存中的图，把子图序列化后交回给 Claude，用来回答**多跳问题**
- 用**对照金标准集的精确率／召回率**衡量抽取质量，并权衡 Haiku 与 Sonnet 之间的成本／质量取舍

所有东西都跑在内存里，不依赖数据库。需要扩展到生产规模时，这些方法可以原样迁移到 Neo4j、Neptune 或 Postgres 的邻接表上。

<!-- lang:en -->

By the end of this guide you will be able to:

- Use **structured outputs** to extract typed entities and subject–predicate–object triples from arbitrary text with no training data
- Apply **Claude-driven entity resolution** to collapse surface-form variants into canonical nodes, replacing brittle string-similarity heuristics
- Assemble and query an in-memory graph, and run **multi-hop questions** by serializing subgraphs back to Claude
- Measure extraction quality with **precision/recall against a gold set** and reason about the cost/quality tradeoff between Haiku and Sonnet

Everything runs in memory with no database. The techniques transfer directly to Neo4j, Neptune, or a Postgres adjacency table when you need to scale.

<!-- /bilingual:section -->

## 前置条件 / Prerequisites

<!-- bilingual:section -->

<!-- lang:zh -->

- Python 3.11+
- Anthropic API key（[在这里获取](https://console.anthropic.com)）
- 对图有基本了解（节点、边、遍历）

<!-- lang:en -->

- Python 3.11+
- Anthropic API key ([get one here](https://console.anthropic.com))
- Basic familiarity with graphs (nodes, edges, traversal)

<!-- /bilingual:section -->

## 环境准备 / Setup

```python
%%capture
%pip install anthropic requests networkx matplotlib python-dotenv pydantic
```

```python
import json
from collections import defaultdict
from pathlib import Path
from typing import Literal
from urllib.parse import quote

import anthropic
import matplotlib.pyplot as plt
import networkx as nx
import requests
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()
client = anthropic.Anthropic()

EXTRACTION_MODEL = "claude-haiku-5-5"
SYNTHESIS_MODEL = "claude-sonnet-5-5"
```

<!-- bilingual:section -->

<!-- lang:zh -->

我们用了两个模型。Haiku 负责量大的、受 schema 约束的抽取工作——这类活速度和成本比细腻更重要。Sonnet 负责实体消歧和摘要，因为这里模型需要权衡多篇文档中相互冲突的证据。

<!-- lang:en -->

We use two models. Haiku handles the high-volume, schema-constrained extraction work where speed and cost matter more than nuance. Sonnet handles entity resolution and summarization, where the model needs to weigh conflicting evidence across documents.

<!-- /bilingual:section -->

## 构建语料库 / Building a corpus

<!-- bilingual:section -->

<!-- lang:zh -->

我们需要几篇实体彼此重叠的文档，这样实体消歧才有真正的工作可做。阿波罗计划是一个很好的试验场：六篇简短的维基百科摘要，都提到了 NASA、月球、几位宇航员和一型运载火箭——但每篇文章的叫法都略有不同。

我们从维基百科的 REST API 抓摘要而不是全文，以压低 token 开销。生产流水线里你会去切分完整文档，抽取逻辑是完全一样的。

<!-- lang:en -->

We need a handful of documents that talk about overlapping entities, so that entity resolution has real work to do. The Apollo program is a good test bed: six short Wikipedia summaries that all mention NASA, the Moon, several astronauts, and a launch vehicle — but each article names them slightly differently.

We fetch summaries from the Wikipedia REST API rather than full articles to keep token costs low. For a production pipeline you would chunk full documents; the extraction logic is identical.

<!-- /bilingual:section -->

```python
ARTICLE_TITLES = [
    "Apollo program",
    "Apollo 11",
    "Neil Armstrong",
    "Saturn V",
    "Buzz Aldrin",
    "Kennedy Space Center",
]

WIKI_API = "https://en.wikipedia.org/api/rest_v1/page/summary/"
HEADERS = {"User-Agent": "claude-cookbooks/1.0 (https://github.com/anthropics/claude-cookbooks)"}


def fetch_summary(title: str) -> str:
    slug = quote(title.replace(" ", "_"), safe="")
    r = requests.get(WIKI_API + slug, headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.json()["extract"]


documents = []
for i, title in enumerate(ARTICLE_TITLES):
    try:
        documents.append({"id": i, "title": title, "text": fetch_summary(title)})
    except requests.RequestException as e:
        print(f"Skipping {title}: {e}")

if not documents:
    raise RuntimeError("No documents loaded — check network and Wikipedia API availability")
print(f"Loaded {len(documents)} documents\n")
print(f"Sample — {documents[0]['title']}:\n{documents[0]['text'][:300]}...")
```

```text
Loaded 6 documents

Sample — Apollo program:
The Apollo program, also known as Project Apollo, was the United States human spaceflight program led by NASA, which landed the first humans on the Moon in 1969. The Apollo program was conceived in 1960 in the Dwight D. Eisenhower presidency during Project Mercury and executed after Project Gemini. ...
```

## 实体与关系抽取 / Entity and relation extraction

<!-- bilingual:section -->

<!-- lang:zh -->

经典的 NER 会给文本片段打上标签（PERSON、ORG、LOC）。经典的关系抽取再把这些片段两两配对，分类出关系类型。两者传统上都要按领域标注训练数据。

我们把这两个阶段合并成每篇文档一次 Claude 调用。关键在于**结构化输出**：把输出形状定义成一个 Pydantic 模型，交给 `client.messages.parse()`。Claude 的响应保证能通过这个 schema 的校验，并以带类型的 Python 对象返回——不用正则解析，不用处理 JSON 解码错误，也不用写防御性的 `isinstance` 检查。

<!-- lang:en -->

Classical NER tags spans of text with labels (PERSON, ORG, LOC). Classical relation extraction then classifies pairs of spans into relation types. Both traditionally require labeled training data per domain.

We collapse both stages into a single Claude call per document. The key is **structured outputs**: we define the output shape as a Pydantic model and pass it to `client.messages.parse()`. Claude's response is guaranteed to validate against that schema and comes back as a typed Python object — no regex parsing, no JSON decode errors, no defensive `isinstance` checks.

<!-- /bilingual:section -->

```python
EntityType = Literal["PERSON", "ORGANIZATION", "LOCATION", "EVENT", "ARTIFACT"]
ENTITY_TYPES = ["PERSON", "ORGANIZATION", "LOCATION", "EVENT", "ARTIFACT"]


class Entity(BaseModel):
    name: str
    type: EntityType
    description: str


class Relation(BaseModel):
    source: str
    predicate: str
    target: str


class ExtractedGraph(BaseModel):
    entities: list[Entity]
    relations: list[Relation]


EXTRACTION_PROMPT = """Extract a knowledge graph from the document below.

<document>
{text}
</document>

Guidelines:
- Extract only entities that are central to what this document is about — skip incidental mentions.
- For each entity, write a one-sentence description grounded in this document. These descriptions are used later to disambiguate entities with similar names.
- Predicates should be short verb phrases ("commanded", "launched from", "part of").
- Every relation must connect two entities you extracted."""


def extract(text: str) -> ExtractedGraph:
    response = client.messages.parse(
        model=EXTRACTION_MODEL,
        max_tokens=4096,
        messages=[{"role": "user", "content": EXTRACTION_PROMPT.format(text=text)}],
        output_format=ExtractedGraph,
    )
    return response.parsed_output
```

```python
raw_entities = []
raw_relations = []

for doc in documents:
    try:
        result = extract(doc["text"])
    except anthropic.APIError as e:
        print(f"Skipping {doc['title']}: {e}")
        continue
    for ent in result.entities:
        raw_entities.append({**ent.model_dump(), "source_doc": doc["title"]})
    for rel in result.relations:
        raw_relations.append({**rel.model_dump(), "source_doc": doc["title"]})
    print(
        f"{doc['title']:<25} {len(result.entities):>3} entities  {len(result.relations):>3} relations"
    )

print(f"\nTotal: {len(raw_entities)} raw entities, {len(raw_relations)} raw relations")
```

```text
Apollo program              7 entities    6 relations
Apollo 11                   7 entities    6 relations
Neil Armstrong              3 entities    3 relations
Saturn V                    6 entities    6 relations
Buzz Aldrin                 8 entities   10 relations
Kennedy Space Center        9 entities   13 relations

Total: 40 raw entities, 44 raw relations
```

<!-- bilingual:section -->

<!-- lang:zh -->

来看看抽出了什么。注意同一个现实实体在不同文档里以不同的表面形式出现——这就是我们下一步要解决的实体消歧问题。

<!-- lang:en -->

Let's look at what was extracted. Notice how the same real-world entity appears under different surface forms across documents — this is the entity resolution problem we solve next.

<!-- /bilingual:section -->

```python
by_type = defaultdict(list)
for e in raw_entities:
    by_type[e["type"]].append(e["name"])

for etype, names in sorted(by_type.items()):
    print(f"{etype} ({len(names)}):")
    for name in sorted(set(names)):
        print(f"  {name}")
    print()
```

```text
ARTIFACT (3):
  Lunar Module Eagle
  Saturn V
  Skylab

EVENT (13):
  Apollo
  Apollo 11
  Apollo program
  Artemis
  Gemini 12
  Project Gemini
  Project Mercury
  Skylab
  Space Shuttle

LOCATION (9):
  Cape Canaveral Space Force Station
  Kennedy Space Center Launch Complex 39
  Merritt Island
  Moon

ORGANIZATION (6):
  John F. Kennedy Space Center
  NASA

PERSON (9):
  Buzz Aldrin
  Dwight D. Eisenhower
  Edwin Aldrin
  John F. Kennedy
  Michael Collins
  Neil Armstrong
```

## 实体消歧 / Entity resolution

<!-- bilingual:section -->

<!-- lang:zh -->

原始抽取会给出彼此重叠的提及：“NASA”与“National Aeronautics and Space Administration”，“Neil Armstrong”与“Armstrong”，可能还有“the Moon”与“Moon”。如果直接拿它建图，我们会得到一个支离破碎的结果：同一个概念被拆到互不相连的节点上。

传统做法是用字符串相似度（编辑距离、token 上的 Jaccard）加上分块规则。这对拼写错误有效，但碰上“Edwin Aldrin”和“Buzz Aldrin”就失效了——两个名字没有任何字符重叠，指的却是同一个人。

我们换一种做法：让 Claude 按实体类型聚类，把抽取阶段写下的一句话描述当作消歧语境。描述很关键：“Armstrong——第一个在月球上行走的人”和“Armstrong——爵士小号手”名字相同，但不该合并。

<!-- lang:en -->

The raw extraction gives us overlapping mentions: "NASA" and "National Aeronautics and Space Administration", "Neil Armstrong" and "Armstrong", possibly "the Moon" and "Moon". If we build a graph directly from this, we get a fractured mess where the same concept is split across disconnected nodes.

Traditional approaches use string similarity (edit distance, Jaccard on tokens) plus blocking rules. That works for typos but fails on "Edwin Aldrin" vs "Buzz Aldrin" — two names with zero character overlap that refer to the same person.

We instead ask Claude to cluster entities of each type, using the one-line descriptions from extraction as disambiguation context. The descriptions matter: "Armstrong — first person to walk on the Moon" and "Armstrong — jazz trumpeter" have the same name but should not merge.

<!-- /bilingual:section -->

```python
class Cluster(BaseModel):
    canonical: str
    aliases: list[str]


class ResolvedClusters(BaseModel):
    clusters: list[Cluster]


RESOLVE_PROMPT = """Below are {entity_type} entities extracted from several documents. Some are different surface forms of the same real-world entity.

<entities>
{entity_list}
</entities>

Cluster them. Each input name must appear in exactly one cluster's aliases list. Entities that are genuinely distinct get their own single-element cluster. Use the descriptions to avoid merging entities that merely share a name. The canonical name should be the most complete, unambiguous form."""


def resolve(entity_type: str, entities: list[dict]) -> list[Cluster]:
    unique = {}
    for e in entities:
        unique.setdefault(e["name"], e["description"])
    entity_list = "\n".join(f"- {name}: {desc}" for name, desc in unique.items())

    response = client.messages.parse(
        model=SYNTHESIS_MODEL,
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": RESOLVE_PROMPT.format(entity_type=entity_type, entity_list=entity_list),
            }
        ],
        output_format=ResolvedClusters,
    )
    return response.parsed_output.clusters
```

<!-- bilingual:section -->

<!-- lang:zh -->

有两种失败模式要留意。第一，Claude 把某个原始名字漏在所有聚类之外时，它会从图上悄悄消失，因为 `alias_to_canonical` 里没有它的条目——生产级的消歧器应该给没有归入任何簇的名字补一个单元素簇，确保什么也不丢。第二，消歧器可能**过度合并**：像“Gemini 12”这样具体的任务，因为描述有重叠，可能被折进更宽泛的“Project Gemini”。前者丢节点，后者丢精度。下面两处输出都值得抽查。

<!-- lang:en -->

Two failure modes to watch for. First, any raw name Claude leaves out of every cluster silently disappears from the graph, because `alias_to_canonical` has no entry for it — a production resolver should fall back to a single-element cluster for unmatched names so nothing is lost. Second, the resolver can **over-merge**: a specific mission like "Gemini 12" may get folded into the broader "Project Gemini" because the descriptions overlap. The first loses nodes, the second loses precision. Both are worth spot-checking in the output below.

<!-- /bilingual:section -->

```python
alias_to_canonical = {}
canonical_info = {}

for etype in ENTITY_TYPES:
    entities_of_type = [e for e in raw_entities if e["type"] == etype]
    if not entities_of_type:
        continue
    try:
        clusters = resolve(etype, entities_of_type)
    except anthropic.APIError as e:
        print(f"Resolve failed for {etype}: {e}; treating each name as its own cluster")
        clusters = [
            Cluster(canonical=n, aliases=[n]) for n in {x["name"] for x in entities_of_type}
        ]
    for cluster in clusters:
        canonical_info[cluster.canonical] = {"type": etype, "aliases": cluster.aliases}
        for alias in cluster.aliases:
            alias_to_canonical[alias] = cluster.canonical

before = len({e["name"] for e in raw_entities})
after = len(canonical_info)
print(f"Entity resolution: {before} unique names → {after} canonical entities\n")

for canonical, info in sorted(canonical_info.items()):
    aliases = [a for a in info["aliases"] if a != canonical]
    alias_str = f"  (also: {', '.join(aliases)})" if aliases else ""
    print(f"{info['type']:<14} {canonical}{alias_str}")
```

```text
Entity resolution: 23 unique names → 21 canonical entities

EVENT          Apollo 11
EVENT          Apollo program  (also: Apollo)
EVENT          Artemis
PERSON         Buzz Aldrin  (also: Edwin Aldrin)
LOCATION       Cape Canaveral Space Force Station
PERSON         Dwight D. Eisenhower
EVENT          Gemini 12
PERSON         John F. Kennedy
ORGANIZATION   John F. Kennedy Space Center
LOCATION       Kennedy Space Center Launch Complex 39
ARTIFACT       Lunar Module Eagle
LOCATION       Merritt Island
PERSON         Michael Collins
LOCATION       Moon
ORGANIZATION   NASA
PERSON         Neil Armstrong
EVENT          Project Gemini
EVENT          Project Mercury
ARTIFACT       Saturn V
ARTIFACT       Skylab
EVENT          Space Shuttle
```

## 装配图结构 / Assembling the graph

<!-- bilingual:section -->

<!-- lang:zh -->

有了干净的别名映射，我们把每个关系的端点重写成规范形式，再装进 NetworkX。我们用 `MultiDiGraph`，因为两个实体之间可能有多条不同谓词的边（“launched from”和“operated by”），而且方向有意义（“Armstrong commanded Apollo 11”和“Apollo 11 commanded Armstrong”不是同一条边）。

每个节点带着它的类型、提到它的文档集合，以及被提及的次数。每条边带着谓词和来源文档。

<!-- lang:en -->

With a clean alias map, we rewrite every relation endpoint to its canonical form and load the result into NetworkX. We use a `MultiDiGraph` because two entities can be connected by several distinct predicates ("launched from" and "operated by"), and direction matters ("Armstrong commanded Apollo 11" is not the same edge as "Apollo 11 commanded Armstrong").

Each node carries its type, the set of documents that mention it, and a mention count. Each edge carries its predicate and source document.

<!-- /bilingual:section -->

```python
G = nx.MultiDiGraph()

for e in raw_entities:
    canonical = alias_to_canonical.get(e["name"])
    if canonical is None:
        continue
    if canonical not in G:
        G.add_node(
            canonical,
            type=canonical_info[canonical]["type"],
            description=e["description"],
            source_docs=[],
            mentions=0,
        )
    G.nodes[canonical]["source_docs"].append(e["source_doc"])
    G.nodes[canonical]["mentions"] += 1

for r in raw_relations:
    src = alias_to_canonical.get(r["source"])
    tgt = alias_to_canonical.get(r["target"])
    if src and tgt and src != tgt:
        G.add_edge(src, tgt, predicate=r["predicate"], source_doc=r["source_doc"])

for n in G.nodes:
    G.nodes[n]["source_docs"] = sorted(set(G.nodes[n]["source_docs"]))

print(f"Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
print(f"Connected components: {nx.number_weakly_connected_components(G)}")
print("\nMost connected entities:")
for node, deg in sorted(G.degree(), key=lambda x: -x[1])[:5]:
    print(f"  {node:<35} degree {deg:>2}  ({G.nodes[node]['type']})")
```

```text
Graph: 21 nodes, 44 edges
Connected components: 1

Most connected entities:
  Apollo 11                           degree 12  (EVENT)
  Apollo program                      degree 11  (EVENT)
  John F. Kennedy Space Center        degree  9  (ORGANIZATION)
  Moon                                degree  7  (LOCATION)
  NASA                                degree  6  (ORGANIZATION)
```

```python
COLOR = {
    "PERSON": "#4e79a7",
    "ORGANIZATION": "#f28e2c",
    "LOCATION": "#76b7b2",
    "EVENT": "#e15759",
    "ARTIFACT": "#af7aa1",
}

plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G, k=1.5, seed=42)
node_colors = [COLOR[G.nodes[n]["type"]] for n in G.nodes]
node_sizes = [300 + 200 * G.degree(n) for n in G.nodes]

nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=node_sizes, alpha=0.9)
nx.draw_networkx_labels(G, pos, font_size=8)
nx.draw_networkx_edges(G, pos, alpha=0.3, arrows=True, arrowsize=10)

handles = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=c, markersize=10, label=t)
    for t, c in COLOR.items()
    if any(G.nodes[n]["type"] == t for n in G.nodes)
]
plt.legend(handles=handles, loc="upper left")
plt.title("Apollo Program Knowledge Graph")
plt.axis("off")
plt.tight_layout()
plt.show()
```

![Apollo 计划知识图谱：21 个节点按实体类型着色，节点大小随连接度增加，边为抽取出的关系 / Apollo Program Knowledge Graph: 21 nodes colored by entity type, node size scaled by degree, edges are the extracted relations](/halo-notes/articles/assets/claude-knowledge-graph/graph.png)

<!-- bilingual:section -->

<!-- lang:zh -->

节点大小随连接度变化——枢纽节点是把整个语料串起来的实体。颜色编码类型：如果你的图几乎只有一种颜色，说明语料太窄；颜色分布均衡，意味着抽取器找出了人物、地点、事物这一整套角色。整张图只有一个连通分量，说明实体消歧尽职了——如果出现碎片化的孤岛，就意味着有些本该合并的变体没能合上。

<!-- lang:en -->

Node size scales with degree — the hubs are the entities that tie the corpus together. Color encodes type: if your graph is mostly one color, your corpus is narrow; a good mix means the extractor is finding the full cast of people, places, and things. A single connected component means entity resolution did its job — fragmented islands would indicate variants that should have merged but didn't.

<!-- /bilingual:section -->

## 实体摘要 / Entity summarization

<!-- bilingual:section -->

<!-- lang:zh -->

现在每个节点身上只有它最先被提到的那篇文档里的一句话描述。对枢纽节点——在许多文档里都出现的实体——我们可以做得更好：把它所有提及汇集起来，再加上图的邻域作为上下文，让 Claude 合成一份像样的档案。

这一步把一张由标签组成的图变成一张由知识组成的图。这些摘要会成为节点内容，你可以把它们展示在搜索结果里，或喂给下游的问答。

<!-- lang:en -->

Each node currently carries only the one-line description from whichever document mentioned it first. For the hub nodes — the ones that show up in many documents — we can do much better: pool every mention, add the graph neighborhood as context, and have Claude synthesize a proper profile.

This is the step that turns a graph of labels into a graph of knowledge. The summaries become the node content you surface in search results or feed to downstream QA.

<!-- /bilingual:section -->

```python
class TimeRange(BaseModel):
    start: str  # YYYY or YYYY-MM, or "unknown"
    end: str  # YYYY or YYYY-MM, or "ongoing"


class EntityProfile(BaseModel):
    summary: str
    key_facts: list[str]
    time_range: TimeRange


SUMMARIZE_PROMPT = """Generate a knowledge-graph profile for this entity.

Entity: {name} ({etype})

Source excerpts mentioning this entity:
{excerpts}

Known relations in the graph:
{relations}

Write a 2-3 paragraph factual summary synthesized from the excerpts, resolving any contradictions by preferring the most specific claim. Include 3-5 atomic key facts, each traceable to the sources. For the time range, use YYYY or YYYY-MM format, or "unknown"/"ongoing" where appropriate. Do not invent facts not supported by the excerpts."""


def summarize_entity(name: str) -> EntityProfile:
    # Reads module-level G and documents built earlier in the notebook.
    docs_with_entity = G.nodes[name]["source_docs"]
    excerpts = "\n\n".join(
        f"[{d['title']}]\n{d['text']}" for d in documents if d["title"] in docs_with_entity
    )
    relations = (
        "\n".join(
            f"- {name} --{d['predicate']}--> {tgt}" for _, tgt, d in G.out_edges(name, data=True)
        )
        + "\n"
        + "\n".join(
            f"- {src} --{d['predicate']}--> {name}" for src, _, d in G.in_edges(name, data=True)
        )
    )

    response = client.messages.parse(
        model=SYNTHESIS_MODEL,
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": SUMMARIZE_PROMPT.format(
                    name=name, etype=G.nodes[name]["type"], excerpts=excerpts, relations=relations
                ),
            }
        ],
        output_format=EntityProfile,
    )
    return response.parsed_output
```

```python
hub_nodes = [n for n, _ in sorted(G.degree(), key=lambda x: -x[1])[:3]]

for node in hub_nodes:
    profile = summarize_entity(node)
    G.nodes[node]["profile"] = profile.model_dump()
    print(f"═══ {node} ═══")
    print(profile.summary)
    print(f"\nTime range: {profile.time_range.start} – {profile.time_range.end}")
    print("Key facts:")
    for fact in profile.key_facts:
        print(f"  • {fact}")
    print()
```

```text
═══ Apollo 11 ═══
Apollo 11 was the American spaceflight that first landed humans on the Moon. It was the fifth crewed mission of NASA's Apollo program, conducted by NASA, and took place in 1969. The Lunar Module Eagle was part of the mission. The crew was Commander Neil Armstrong, Command Module Pilot Michael Collins, and Lunar Module Pilot Edwin Buzz Aldrin. All three were on their second and final spaceflight. Armstrong became the first person to walk on the Moon, and Aldrin was the second. Aldrin had earlier made three spacewalks on NASA's 1966 Gemini 12 mission. Armstrong died in 2012 and Collins in 2021, which leaves Aldrin as the last surviving Apollo 11 crew member and the oldest living astronaut.

Time range: 1969 – 1969
Key facts:
  • Apollo 11 was the first spaceflight to land humans on the Moon.
  • Apollo 11 was the fifth crewed mission of NASA's Apollo program.
  • The crew was Neil Armstrong (Commander), Michael Collins (Command Module Pilot) and Buzz Aldrin (Lunar Module Pilot), each on their second and final spaceflight.
  • Neil Armstrong, commander of Apollo 11, became the first person to walk on the Moon, followed by Buzz Aldrin as the second.
  • Aldrin is the last surviving Apollo 11 crew member following the deaths of Armstrong in 2012 and Collins in 2021.

═══ Apollo program ═══
The Apollo program, also known as Project Apollo, was the United States human spaceflight program led by NASA. It landed the first humans on the Moon in 1969. It was conceived in 1960 during the Eisenhower presidency, while Project Mercury was under way, and was executed after Project Gemini. It was later dedicated to President John F. Kennedy's goal, stated in his May 25, 1961 address to Congress, of landing a man on the Moon and returning him safely to the Earth before the decade was out.

Apollo 11 was the first mission to land humans on the Moon and the fifth crewed mission of the program. Its crew was Neil Armstrong, Michael Collins and Edwin "Buzz" Aldrin. The Saturn V, a three-stage, liquid-fueled, human-rated super heavy-lift rocket, was developed under the program for lunar exploration. Nine of the thirteen Saturn V launches sent 24 astronauts toward the Moon, from Apollo 8 to Apollo 17.

Launch operations for Apollo were carried out from Kennedy Space Center Launch Complex 39 and managed by the Kennedy Space Center on Merritt Island, Florida. The sources do not state an exact end date for the program.

Time range: 1960 – unknown
Key facts:
  • The Apollo program was the U.S. human spaceflight program led by NASA, and it landed the first humans on the Moon in 1969.
  • The program was conceived in 1960 during the Eisenhower presidency and executed after Project Gemini.
  • Apollo 11, crewed by Neil Armstrong, Michael Collins and Buzz Aldrin, was the fifth crewed Apollo mission and the first to land humans on the Moon.
  • The Saturn V rocket was developed under the Apollo program, and nine of its thirteen launches carried 24 astronauts toward the Moon from Apollo 8 to Apollo 17.
  • Apollo launch operations were carried out from Kennedy Space Center Launch Complex 39 and managed by the Kennedy Space Center.

═══ John F. Kennedy Space Center ═══
The John F. Kennedy Space Center (KSC) is one of the ten field centers of NASA. It is located on Merritt Island, on the east coast of Florida. Since 1968, KSC has served as NASA's primary launch center for American spaceflight, research, and technology.

Launch operations for the Apollo, Skylab, Space Shuttle, and Artemis programs were carried out from Kennedy Space Center Launch Complex 39 and managed by KSC. Launch Complex 39 is part of the center.

KSC is adjacent to Cape Canaveral Space Force Station (CCSFS). The management of the two entities works closely together, shares resources, and operates facilities on each other's property.

Time range: 1968 – ongoing
Key facts:
  • The John F. Kennedy Space Center is one of the ten field centers of NASA.
  • KSC is located on Merritt Island, Florida, on the east coast of the state.
  • Since 1968, KSC has been NASA's primary launch center of American spaceflight, research, and technology.
  • Launch operations for the Apollo, Skylab, Space Shuttle, and Artemis programs were carried out from Launch Complex 39 and managed by KSC.
  • KSC is adjacent to Cape Canaveral Space Force Station; the two share resources and operate facilities on each other's property.
```

## 查询图谱 / Querying the graph

<!-- bilingual:section -->

<!-- lang:zh -->

建知识图谱的回报在于多跳推理：回答那些需要把从未在同一篇文档里同时出现的事实串起来的问题。“哪些地点与乘坐过阿波罗 11 号的人有关？”这要求抽取器在一篇文档里找到了 人→任务 的边、在另一篇里找到了 人→地点 的边，再要求消歧器把人物节点统一起来，这些边才真正接上。

我们把相关子图序列化成三元组，交给 Claude 在上面推理。作为对比，我们先不带图上下文问同一个问题。

<!-- lang:en -->

The payoff of building a knowledge graph is multi-hop reasoning: answering questions that require chaining facts that never co-occur in a single document. "Which locations are connected to people who flew on Apollo 11?" needs the extractor to have found person→mission edges in one document and person→location edges in another, then the resolver to have unified the person nodes so those edges actually meet.

We serialize a relevant subgraph as triples and let Claude reason over it. For comparison, we first ask the same question with no graph context.

<!-- /bilingual:section -->

```python
def serialize_subgraph(center: str, hops: int = 2) -> str:
    nodes = {center}
    frontier = {center}
    for _ in range(hops):
        nxt = set()
        for n in frontier:
            nxt |= set(G.successors(n)) | set(G.predecessors(n))
        frontier = nxt - nodes
        nodes |= frontier
    sub = G.subgraph(nodes)
    lines = [f"({s}) --[{d['predicate']}]--> ({t})" for s, t, d in sub.edges(data=True)]
    return "\n".join(sorted(set(lines)))


def ask(question: str, graph_context: str | None = None) -> str:
    if graph_context is not None:
        prompt = f"""Answer using only the knowledge graph below. Cite the specific edges that support your answer.

<graph>
{graph_context}
</graph>

Question: {question}"""
    else:
        prompt = question
    response = client.messages.create(
        model=SYNTHESIS_MODEL,
        max_tokens=4096,  # leaves room for adaptive thinking before the answer
        messages=[{"role": "user", "content": prompt}],
    )
    text_block = next((b for b in response.content if b.type == "text"), None)
    if text_block is None:
        raise ValueError(f"No text block in response (stop_reason={response.stop_reason})")
    return text_block.text
```

```python
center = next((n for n in G.nodes if "Apollo" in n), hub_nodes[0])
print(f"Querying 2-hop neighborhood of: {center}\n")
subgraph = serialize_subgraph(center, hops=2)

question = "Which locations are connected to people who were part of Apollo 11, and how?"

print("WITHOUT graph context:")
print(ask(question))
print("\n" + "─" * 60 + "\n")
print("WITH graph context:")
print(ask(question, subgraph))
```

```text
Querying 2-hop neighborhood of: Apollo program

WITHOUT graph context:
# Locations linked to Apollo 11 people

I've grouped these by connection type, focusing mainly on the three crew members, with a few others at the end.

## Birthplaces and hometowns
- **Wapakoneta, Ohio**: Neil Armstrong's hometown, now home to the Armstrong Air & Space Museum.
- **Glen Ridge and Montclair, New Jersey**: Buzz Aldrin was born in Glen Ridge and attended Montclair High School.
- **Rome, Italy**: Michael Collins was born here, where his father was a U.S. Army officer.

## Education and military training
- **Purdue University (Indiana)**: Armstrong studied aeronautical engineering here.
- **U.S. Military Academy, West Point (New York)**: Both Aldrin and Collins graduated from here.
- **MIT (Massachusetts)**: Aldrin earned his doctorate in astronautics, with a thesis on orbital rendezvous.
- **Korea**: Armstrong flew Navy combat missions, and Aldrin flew Air Force combat missions.

## Careers before and after Apollo
- **Edwards Air Force Base / NASA Flight Research Center (California)**: Armstrong was a research test pilot here, and Collins attended the test pilot school.
- **Lewis Research Center (Cleveland, Ohio)**: Armstrong's early NASA work.
- **Washington, D.C.**: Collins became the director of the National Air and Space Museum.
- **University of Cincinnati**: Armstrong taught aerospace engineering here after leaving NASA.

## Mission sites
- **Kennedy Space Center, Launch Complex 39A (Florida)**: The launch site on July 16, 1969.
- **Tranquility Base (Sea of Tranquility, Moon)**: Armstrong and Aldrin's landing site.
- **Johnson Space Center / Mission Control (Houston)**: The flight controllers' base, including Flight Director Gene Kranz and capsule communicator Charlie Duke.
- **Tracking stations**: Goldstone (California), Honeysuckle Creek and Parkes Observatory (Australia). Parkes and Honeysuckle Creek were crucial for relaying the moonwalk TV broadcast.
- **Pacific Ocean, southwest of Hawaii**: The splashdown site, where the USS *Hornet* recovered the crew.
- **Honolulu and Houston**: The crew was quarantined, first in a mobile unit aboard the *Hornet* and then at the Lunar Receiving Laboratory.

## Later life and death
- **Armstrong** lived near Lebanon, Ohio, and died in Cincinnati in 2012. He was buried at sea in the Philippine Sea.
- **Collins** retired in Florida (Naples and Marco Island area), died in 2021, and is buried at Arlington National Cemetery.
- **Aldrin** has lived in California and Florida, and remains an advocate for Mars exploration.

If you're interested in a particular person or type of place (for example mission control staff, or a travel itinerary of museums and sites), I can go deeper.

────────────────────────────────────────────────────────────

WITH graph context:
**The Moon is the only location directly linked to Apollo 11 people in the graph.**

**Direct connections**
- Buzz Aldrin: `(Buzz Aldrin) --[walked on]--> (Moon)`. He is tied to Apollo 11 by `(Buzz Aldrin) --[crewed]--> (Apollo 11)` and `--[part of]--> (Apollo 11)`.
- Neil Armstrong: `(Neil Armstrong) --[walked on]--> (Moon)`. He is tied to Apollo 11 by `(Neil Armstrong) --[commanded]--> (Apollo 11)`. The graph has no explicit "part of" edge for him, but commanding the mission implies he was part of it.

**Indirect connections**
- Michael Collins: `(Michael Collins) --[crewed]--> (Apollo 11)` and `--[part of]--> (Apollo 11)`. The graph has no edge linking him directly to a location. He connects to the Moon only through the mission: `(Apollo 11) --[landed on]--> (Moon)`.
- Through the Apollo program, the crew is also loosely connected to Kennedy Space Center and its site. The chain is `(Apollo 11) --[part of]--> (Apollo program)`, then `(John F. Kennedy Space Center) --[managed launch operations for]--> (Apollo program)` and `(Kennedy Space Center Launch Complex 39) --[launched]--> (Apollo program)`. From there, `(John F. Kennedy Space Center) --[located on]--> (Merritt Island)` and `--[adjacent to]--> (Cape Canaveral Space Force Station)`. These links run through the program, not through the people themselves.

**Not locations:** Aldrin also `--[piloted]--> (Lunar Module Eagle)`, which is `--[part of]--> (Apollo 11)`, and `--[piloted]--> (Gemini 12)`. These are spacecraft and missions, not places.
```

<!-- bilingual:section -->

<!-- lang:zh -->

没有依据的回答来自 Claude 的预训练，而且可能是对的——阿波罗 11 太有名了。但有图做依据的回答是**可追溯的**：每一条论断都引用我们从某篇具体文档里抽出的边。在一份 Claude 没有任何先验知识的私有语料上，只有带依据的回答才行得通。

<!-- lang:en -->

The ungrounded answer draws on Claude's pretraining and may be correct — Apollo 11 is famous. But the grounded answer is **traceable**: every claim cites an edge we extracted from a specific document. On a private corpus where Claude has no prior knowledge, only the grounded answer works at all.

<!-- /bilingual:section -->

## 评测 / Evaluation

<!-- bilingual:section -->

<!-- lang:zh -->

知识图谱的质量对照金标准集用精确率和召回率衡量。我们在 `data/sample_triples.json` 里带了一个人工标注的小集合，覆盖其中两篇文章；另外还有 `data/alias_map.json`，把表面形式变体归一成金标准里的名字，好让“the Moon”和“Moon”算作同一次命中。

下面的检查并排给两项打分：抽取器的原始输出，以及同样这些实体经过消歧步骤的 `alias_to_canonical` 之后的结果。当消歧器选的规范形式是别名表认识的（或与金标准逐字一致），消歧后的召回率会上升。当它选了一个别名表没覆盖的冗长形式——比如“Neil Alden Armstrong”——消歧后的召回率反而可能*下降*，因为消歧前还能匹配金标准的名字，消歧后匹配不上了。这不是消歧器的 bug，而是打分口径造成的假象。解决办法是：每当看到一个打分器不认识的规范形式，就扩充 `alias_map.json`。

这个单元只给实体打分。独立脚本还会给关系打分，按 (source, target) 配对匹配、忽略谓词措辞——所以它的关系召回率是一个上界。从仓库根目录运行：

<!-- lang:en -->

Knowledge graph quality is measured with precision and recall against a gold set. We ship a small hand-labeled set in `data/sample_triples.json` covering two of the articles, plus `data/alias_map.json` which normalizes surface-form variants to the gold names so that "the Moon" and "Moon" count as the same hit.

The check below scores two things side by side: raw extractor output, and the same entities after passing through `alias_to_canonical` from the resolution step. When the resolver picks a canonical form the alias map knows about (or that matches gold verbatim), resolved recall climbs. When it picks a verbose form the alias map doesn't cover — say "Neil Alden Armstrong" — resolved recall can *drop*, because a name that matched gold before resolution no longer does after. That's not a resolver bug; it's a scoring artifact. The fix is to extend `alias_map.json` whenever you see a canonical form the scorer doesn't recognize.

This cell scores entities only. The standalone script also scores relations, matching on (source, target) pairs with predicate wording ignored — so its relation recall is an upper bound. Run it from the repo root:

<!-- /bilingual:section -->

```bash
uv run python capabilities/knowledge_graph/evaluation/eval_extraction.py
```

```python
# Expects the kernel launched from this notebook's directory
# (capabilities/knowledge_graph/). Falls back to repo root.
data_dir = Path("data")
if not data_dir.exists():
    data_dir = Path("capabilities/knowledge_graph/data")

with open(data_dir / "sample_triples.json", encoding="utf-8") as f:
    gold = json.load(f)
with open(data_dir / "alias_map.json", encoding="utf-8") as f:
    ALIASES = json.load(f)


def norm(name: str) -> str:
    lower = name.lower().strip()
    return ALIASES.get(lower, lower)


def prf(predicted: set, gold: set) -> tuple[float, float, float]:
    tp = len(predicted & gold)
    p = tp / len(predicted) if predicted else 0.0
    r = tp / len(gold) if gold else 0.0
    f1 = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f1


print("Raw extraction vs resolved-graph recall against gold:\n")
for doc_title, labels in gold.items():
    gold_names = {norm(e["name"]) for e in labels["entities"]}

    raw = {norm(e["name"]) for e in raw_entities if e["source_doc"] == doc_title}
    rp, rr, rf = prf(raw, gold_names)

    resolved = {
        norm(alias_to_canonical.get(e["name"], e["name"]))
        for e in raw_entities
        if e["source_doc"] == doc_title
    }
    _, resolved_r, _ = prf(resolved, gold_names)

    print(f"{doc_title:<20}  raw F1={rf:.2f} (P={rp:.2f} R={rr:.2f})  resolved R={resolved_r:.2f}")
    missed = gold_names - resolved
    if missed:
        print(f"  still missed after resolution: {', '.join(sorted(missed))}")
```

```text
Raw extraction vs resolved-graph recall against gold:

Apollo 11             raw F1=0.78 (P=1.00 R=0.64)  resolved R=0.64
  still missed after resolution: columbia, kennedy space center, lunar module eagle, saturn v
Neil Armstrong        raw F1=0.55 (P=1.00 R=0.38)  resolved R=0.38
  still missed after resolution: gemini 8, korean war, nasa, purdue university, united states navy
```

## 规模化 / Scaling up

<!-- bilingual:section -->

<!-- lang:zh -->

这个 notebook 在内存里处理了六篇文档。生产级的知识图谱要用成千上万篇来建。几点规模化笔记：

**抽取成本。** Haiku 便宜到足以在大语料上跑，但如果你的抽取 schema 和指令固定不变，[提示缓存](https://docs.claude.com/en/docs/build-with-claude/prompt-caching)还能把成本压得更低——缓存系统提示词和 schema，只为文档正文按全价付费。[Message Batches API](https://docs.claude.com/en/docs/build-with-claude/batch-processing)对能等最多 24 小时的任务给五折。

**大规模实体消歧。** 把一万个 PERSON 实体塞进一个提示词交给 Claude 是行不通的。先分块：按便宜的信号（同姓、token 重叠、嵌入相似度）把候选分组，让 Claude 只在小的块内仲裁。上面的消歧提示词在 50–100 的块上原样可用。

**增量更新。** 新文档到来时，抽取它的实体，拿它们对着已有的规范集合（而不是互相之间）做消歧，只加新的边。只有当某实体的来源文档集合发生实质变化时，才重新给它做摘要。

**存储。** NetworkX 撑到几十万条边都没问题。再往上，这个 schema 可以直接映射到属性图（Neo4j、Neptune）或三张 Postgres 表：`entities(id, name, type, summary)`、`relations(source_id, target_id, predicate)`、`aliases(entity_id, alias)`。抽取和消歧的代码一个字都不用改，只有持久化层要换。

<!-- lang:en -->

This notebook processed six documents in memory. Production knowledge graphs are built from thousands. A few notes on scaling:

**Extraction cost.** Haiku is cheap enough to run on large corpora, but [prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching) cuts costs further when your extraction schema and instructions stay fixed — cache the system prompt and schema, pay full price only for the document text. The [Message Batches API](https://docs.claude.com/en/docs/build-with-claude/batch-processing) gives 50% off for jobs that can wait up to 24 hours.

**Entity resolution at scale.** Feeding ten thousand PERSON entities to Claude in one prompt doesn't work. Block first: group candidates by cheap signals (same last name, overlapping tokens, embedding similarity) so Claude only arbitrates within small blocks. The resolution prompt above works unchanged on blocks of 50–100.

**Incremental updates.** When a new document arrives, extract its entities, resolve them against the existing canonical set (not against each other), and add only the new edges. Re-summarize an entity only when its source-document set changes materially.

**Storage.** NetworkX is fine to a few hundred thousand edges. Beyond that, the schema maps directly onto a property graph (Neo4j, Neptune) or three Postgres tables: `entities(id, name, type, summary)`, `relations(source_id, target_id, predicate)`, `aliases(entity_id, alias)`. The extraction and resolution code doesn't change — only the persistence layer does.

<!-- /bilingual:section -->

## 总结 / Summary

<!-- bilingual:section -->

<!-- lang:zh -->

你只靠提示词就搭出了一套完整的知识图谱流水线：

- **抽取**——每篇文档一次结构化输出调用，取代了原来训练的 NER 模型加关系分类器。Pydantic schema 就是唯一需要的“训练”。
- **消歧**——Claude 用抽取出来的描述作为上下文给表面形式聚类，抓住了“Edwin Aldrin” → “Buzz Aldrin”这种字符串相似度完全看不到的情况。
- **摘要**——枢纽节点得到了跨所有提及文档综合出来的丰富档案，带有结构化的时间范围和可追溯的关键事实。
- **查询**——序列化的子图让 Claude 能在回答多跳问题时给出边级引用，把答案锚定在你建好的图上，而不是预训练里。

`evaluation/` 里的评测工具给你一个反馈闭环：改抽取提示词，重跑打分器，看 F1 怎么动。这个闭环才是把 demo 变成生产系统的关键。

<!-- lang:en -->

You've built a complete knowledge graph pipeline with nothing but prompts:

- **Extraction** — a single structured-output call per document replaced what used to be a trained NER model plus a trained relation classifier. The Pydantic schema is the only "training" required.
- **Resolution** — Claude clustered surface forms using the extraction descriptions as context, catching cases like "Edwin Aldrin" → "Buzz Aldrin" that string similarity misses entirely.
- **Summarization** — hub nodes got rich profiles synthesized across every document that mentioned them, with structured time ranges and traceable key facts.
- **Querying** — serialized subgraphs let Claude answer multi-hop questions with edge-level citations, grounding answers in the graph you built rather than pretraining.

The evaluation harness in `evaluation/` gives you a feedback loop: change the extraction prompt, rerun the scorer, watch the F1 move. That loop is what turns a demo into a production system.

<!-- /bilingual:section -->

## 相关 cookbook / Related cookbooks

<!-- bilingual:section -->

<!-- lang:zh -->

- [抽取结构化 JSON](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/extracting_structured_json.ipynb)——同一种抽取模式的 tool-use 路线，当你已经处在 agent 工具调用流程里时会很有用
- [检索增强生成](https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/retrieval_augmented_generation/guide.ipynb)——当你需要的是文档检索而不是事实遍历时，这条路线与之互补
- [上下文嵌入](https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/contextual-embeddings/guide.ipynb)——在嵌入之前给 chunk 补上上下文，把“索引前先加语境”的思路用到向量检索上

<!-- lang:en -->

- [Extracting structured JSON](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/extracting_structured_json.ipynb) — the tool-use approach to the same extraction pattern, useful when you're already in an agentic tool-calling flow
- [Retrieval augmented generation](https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/retrieval_augmented_generation/guide.ipynb) — the complementary approach when you need document retrieval rather than fact traversal
- [Contextual embeddings](https://github.com/anthropics/claude-cookbooks/blob/main/capabilities/contextual-embeddings/guide.ipynb) — enriching chunks before embedding, the same "add context before indexing" idea applied to vector search

<!-- /bilingual:section -->
