# 事件驱动架构的基本功 / Fundamentals of event-driven architecture
- 原始链接：https://x.com/boyney123/status/2128760301478682629
- 作者：David Boyne（@boyney123）
- 发布时间：2026-12-04
- X Article：https://x.com/i/article/2128759617240911872（2026-12-04）

---

![封面：事件驱动架构的基本功 / Cover: fundamentals of event-driven architecture](/halo-notes/articles/assets/x-2128760301478682629/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

在构建事件驱动架构时，我们如何确保它不仅今天能成功，明天乃至几年后依然能成功？

我把自己认为构成一个成功事件驱动架构的要素提炼为三个主要方面：首先是识别事件，理解系统行为的重要性；其次是理解消息传递与集成模式；最后是花时间去理解未来长期的运维与维护工作。

<!-- lang:en -->

When building event-driven architectures, how do we make sure they are successful today, tomorrow and in a few years’ time?

I have distilled what I believe a successful event-driven architecture into three main areas, first is identify events and the importance in understanding he behaviour of a system. Followed by understanding messaging and integration patterns then finally spending time to understanding operational and maintenance going into the future.

<!-- /bilingual:section -->
## 识别与设计 / Identify and design

<!-- bilingual:section -->

<!-- lang:zh -->

- 当你开始构建事件驱动架构时，你有两个选择：直接开始实现，或者停下来先理解系统的行为并识别出事件。
- 花时间理解你的系统，找出事件、命令、系统和聚合，能真正帮你建模出一个成功的事件驱动架构。
- [事件风暴（Event storming）](https://eda-visuals.boyney.io/visuals/event-storming)是一个非常适合与领域专家一起进行的工作坊，用来识别事件、命令和聚合。
- [事件风暴](https://eda-visuals.boyney.io/visuals/event-storming)把领域专家聚在一起，讨论并协商系统是如何运作的，以及你的领域（聚合）和事件该如何命名。事件名称明确而清晰非常重要。
- 一旦对系统有了共识并识别出事件，你就拥有了一幅图景，可以据此开始[建模你的架构和事件](https://eda-visuals.boyney.io/visuals/eda-and-ddd)。
- 请记住，事件风暴不只是项目开始时跑一次的工作坊；未来要回过头再来用它，持续借助它维持团队对系统的共识。

<!-- lang:en -->

- When you start building event-driven architectures you have two options, start to implement or stop and understand the behaviour of your system and [identify your events](https://eda-visuals.boyney.io/visuals/event-storming).
- Spending time understanding your system, finding events, commands, systems and aggregates can really help you model a successful event-driven architecture.
- [Event storming](https://eda-visuals.boyney.io/visuals/event-storming) is a great workshop to run with your domain experts to identify events, commands and aggregates.
- [Event storming](https://eda-visuals.boyney.io/visuals/event-storming) brings domain experts together to discuss and negotiate how the system works and the naming of your domains (aggregates) and events. It’s important to have event names that are explicit and clear.
- Once you have shared understanding of your system and identified your events, it can paint the picture you can use to start [modelling your architecture and events](https://eda-visuals.boyney.io/visuals/eda-and-ddd).
- Remember event storming is not just a workshop you run at the start, come back to it in the future, keep using it to help retain the shared understanding.

<!-- /bilingual:section -->

## 模式的集合 / Collection of patterns

<!-- bilingual:section -->

<!-- lang:zh -->

- 事件驱动架构本质上是一组模式的集合。根据你的需要，架构中可能同时存在消息传递模式和集成模式。
- 消息传递模式包括[点对点消息传递](https://eda-visuals.boyney.io/visuals/point-to-point-messaging)、[发布/订阅](https://eda-visuals.boyney.io/visuals/publish-subscribe)和[事件流](https://eda-visuals.boyney.io/visuals/event-streams)等。你可以用这些方式在架构中传递消息和事件；随着时间推移，你的架构里很可能同时存在多种这类消息传递模式。
- 集成模式则稍有不同：当你在处理事件驱动架构或消息传递模式遇到特定困境时，可以用它们来化解问题。典型的例子包括[认领检查模式（claim check）](https://eda-visuals.boyney.io/visuals/claim-check-pattern)、[拆分器模式（splitter）](https://eda-visuals.boyney.io/visuals/splitter-pattern)和[消息翻译器模式](https://eda-visuals.boyney.io/visuals/message-translator-pattern)，这些都可以在[《企业集成模式》](https://www.enterpriseintegrationpatterns.com/)一书中找到。
- 理解消息传递与集成模式，能帮你构建成功的事件驱动架构。

<!-- lang:en -->

- Event-driven architecture is just a collection of patterns, you may have messaging patterns and also integration patterns inside your architecture depending on what you need.
- Messaging patterns include patterns like [point-to-point messaging](https://eda-visuals.boyney.io/visuals/point-to-point-messaging), [publish/subscribe](https://eda-visuals.boyney.io/visuals/publish-subscribe), and [event streaming](https://eda-visuals.boyney.io/visuals/event-streams). You can use these methods to pass messages/events around your architecture, and over time your architecture will likely have many of these messaging patterns.
- Integration patterns are slightly different, these are patterns you can use to help you overcome certain situations when dealing with event-driven architectures or messaging patterns. Examples of these would be [claim check pattern](https://eda-visuals.boyney.io/visuals/claim-check-pattern), [splitter pattern](https://eda-visuals.boyney.io/visuals/splitter-pattern), or [message translator pattern](https://eda-visuals.boyney.io/visuals/message-translator-pattern) all can be found in [enterprise integration patterns book](https://www.enterpriseintegrationpatterns.com/).
- Understanding messaging and integration patterns can help you build successful event-driven architectures.

<!-- /bilingual:section -->
## 运维与维护 / Operational and maintenance

<!-- bilingual:section -->

<!-- lang:zh -->

- 很重要的一点是考虑：你的事件驱动架构在 6 个月、12 个月甚至 24 个月后会是什么样子？人们将如何找到事件？你将如何变更事件？谁在生产什么？
- [为你的事件驱动架构编写文档](https://eda-visuals.boyney.io/visuals/document-event-driven-architectures)能真正帮你在构建过程中把维护成本控制住。可以开始思考记录谁在消费、谁在生产什么。
- [在事件中建立标准](https://www.boyney.io/blog/2022-02-11-event-payload-patterns)也能帮你规模化事件驱动架构：架构里所有事件都应该包含哪些信息？也许可以在组织内部做一个自定义 SDK 来落实这些标准。
- 试着预想未来可能遇到的问题，提前投入时间思考可以引入哪些实践，帮你规避这些风险。

<!-- lang:en -->

- It’s important to consider what your event-driven architecture will look like in 6, 12 or even 24 months. How will people find events? How will you change events? Who is producing what?
- [Documenting your event-driven architecture](https://eda-visuals.boyney.io/visuals/document-event-driven-architectures) can really help you keep maintenance under control when building your architecture. Start to think about documenting who is consuming/producing what.
- [Having standards in your events](https://www.boyney.io/blog/2022-02-11-event-payload-patterns) can also help you scale your event-driven architecture. What information should be all events in your architecture? Maybe create a custom SDK to help you build these within your org?
- Try and think about problems you may have in the future, and spend time upfront thinking about practices you can introduce to help you mitigate away from these issues.

<!-- /bilingual:section -->

## 延伸阅读 / Extra Resources

<!-- bilingual:section -->

<!-- lang:zh -->

- [事件风暴可以帮上忙！](https://eda-visuals.boyney.io/visuals/event-storming)——事件风暴是一个很棒的工作坊，能帮你识别和理解系统的行为。通过这些工作坊来识别事件、命令、系统和聚合，是获得团队共识、开始事件驱动架构的绝佳方式。
- [领域驱动设计与 EDA](https://eda-visuals.boyney.io/visuals/eda-and-ddd)——构建事件驱动架构时，我们可以从领域驱动设计社区借鉴大量经验。这张可视化图可以带你深入探索。
- [什么是点对点消息传递](https://eda-visuals.boyney.io/visuals/point-to-point-messaging)——理解消息传递很有帮助，这张可视化图解释了点对点消息传递是什么。
- [发布/订阅是什么意思](https://eda-visuals.boyney.io/visuals/publish-subscribe)——当某件事发生时，通知下游消费者。构建事件驱动架构时，你很可能会需要这个模式。这张可视化图做了深入讲解。
- [发现你的事件](https://eda-visuals.boyney.io/visuals/document-event-driven-architectures)——未来人们会想知道你有哪些事件，以及如何去发现它们。这张可视化图深入探讨了事件驱动架构文档的各种选择，以及一些能帮上忙的开源项目。

<!-- lang:en -->

- [Event storming can help!](https://eda-visuals.boyney.io/visuals/event-storming) - Event storming is a great workshop to help you identify and understand the behavior of your system. Run these workshops to help identify events, commands, systems and aggregates. Perfect way to get shared understanding and get started with event-driven architecture.
- [Domain driven design and EDA](https://eda-visuals.boyney.io/visuals/eda-and-ddd) - We can take so many tips from the domain driven design community when building event-driven architectures. Here is a visual to dive deeper.
- [What is point-to-point messaging](https://eda-visuals.boyney.io/visuals/point-to-point-messaging) - Understanding messaging can help, here is a visual to help you understand what point-to-point messaging is.
- [What do we mean by publish/subscribe](https://eda-visuals.boyney.io/visuals/publish-subscribe) - Notify downstream consumers that something has happened. When you build event-driven architectures no doubt you may need this pattern. This visual dives deeper.
- [Discover your events](https://eda-visuals.boyney.io/visuals/document-event-driven-architectures) - In the future people will want to know what events you have, and how you can discover them. This visual dives into event-driven architecture documentation options with some open-source projects that can help.

<!-- /bilingual:section -->
