# 3. Agentic AI 的三个好处

本节回答：既然 agentic 工作流更慢、调用更多，为什么还值得做？

最主要的理由是：很多以前做不好的任务，现在能做好了。此外还有两个好处：可以并行执行，以及组件可以灵活替换。

## 好处一：效果更好，甚至超过模型换代

### 先认识一下 HumanEval

**HumanEval** 是 OpenAI 在 2021 年发布的一个编程基准测试（benchmark），包含 164 道 Python 编程题。每道题给出函数签名和功能描述，让模型写出函数实现，再用预先准备好的单元测试检验代码是否正确。结果用"答对的比例"表示。

### 一组对比数据

Andrew Ng 的团队汇总了多个研究团队在 HumanEval 上的结果：

| 做法 | 正确率 |
|------|-------|
| GPT-3.5，直接生成代码（zero-shot） | 48.1% |
| GPT-4，直接生成代码（zero-shot） | 67.0% |
| GPT-3.5，放进 agentic 工作流 | 最高 95.1% |
| GPT-4，放进 agentic 工作流 | 同样大幅提升 |

这里的"放进 agentic 工作流"，指的是让模型写完代码后，再检查、测试、根据问题修改，迭代几轮，而不是一次写完就交卷。具体技术在后面的模块里讲。

> **注**
>
> 数据出自 Andrew Ng 在 The Batch 上发表的文章 [Agentic Design Patterns Part 1](https://www.deeplearning.ai/the-batch/how-agents-can-improve-llm-performance/)（2024 年 3 月）。课程中使用的是同一组数据。

### 这组数据说明了什么

从 GPT-3.5 到 GPT-4 是一次很大的模型升级，正确率从 48.1% 提到 67.0%。

但给**上一代模型** GPT-3.5 套上 agentic 工作流，正确率能到 95.1%，远远超过**换一代模型**带来的提升。而且即使用的是最好的模型，加上 agentic 工作流也还能更好。

> **工程视角**
>
> 这对工程决策的含义是：效果不够好的时候，"换个更强的模型"不是唯一选项，也不一定是性价比最高的选项。改进工作流设计是你自己能掌控的事，而且收益可能更大。
>
> 这和性能优化的思路很像：加机器之前，先看看架构和算法有没有问题。

## 好处二：可以并行

还是写黑洞文章的例子。工作流可以设计成这样：

```
                ┌─ LLM：生成搜索词 A ─→ 搜索 ─→ 下载排名前 3 的网页 ─┐
用户请求 ───────┼─ LLM：生成搜索词 B ─→ 搜索 ─→ 下载排名前 3 的网页 ─┼──→ LLM：根据 9 个网页写文章
                └─ LLM：生成搜索词 C ─→ 搜索 ─→ 下载排名前 3 的网页 ─┘
```

三次生成搜索词的调用可以同时进行，9 个网页也可以同时下载。如果让人来做这件事，只能一个网页一个网页地读。

这里要分清楚是在和谁比：

- **和直接生成比**：agentic 工作流更慢，因为步骤更多
- **和人工完成同一件事比**：在可以并行的环节，agentic 工作流快得多

> **工程视角**
>
> 这就是普通的并发 IO。LLM 调用和网页下载都是网络请求，互不依赖的就可以一起发出去：
>
> ```python
> import asyncio
>
> async def research(topic, angles):
>     queries = await asyncio.gather(*[gen_query(topic, a) for a in angles])
>     results = await asyncio.gather(*[web_search(q) for q in queries])
>     urls    = [u for r in results for u in r[:3]]
>     pages   = await asyncio.gather(*[fetch(u) for u in urls])
>     return await llm(f"根据以下资料写一篇关于 {topic} 的文章：\n{pages}")
> ```
>
> 实际做的时候要注意模型供应商的并发数限制和速率限制，该加信号量（semaphore）控制并发、该加重试的地方都要加。

## 好处三：模块化，组件可以替换

构建 agentic 工作流时一个很常见的动作，是盯着某一个组件看，然后增加、删除或者替换它。

**换搜索引擎**。给 LLM 用的搜索服务有很多选择：Google 搜索（通常通过 Serper 这类第三方 API 服务调用）、Bing、DuckDuckGo，以及专门为 LLM 设计的 Tavily、You.com 等。可以逐个试，看哪个在你的场景下效果最好。

**换搜索类型**。比如把三路网页搜索中的一路换成新闻搜索，这样能找到黑洞研究的最新进展，而不只是百科类的老资料。

**换模型**。不必所有步骤都用同一个 LLM。可以在不同步骤试不同的模型、不同的供应商，看哪个在哪一步效果最好。

> **工程视角**
>
> 这就是面向接口编程。把每个步骤的依赖抽成接口，实现可以随时替换：
>
> ```python
> from typing import Protocol
>
> class SearchEngine(Protocol):
>     def search(self, query: str) -> list[str]: ...
>
> class LLM(Protocol):
>     def complete(self, prompt: str) -> str: ...
> ```
>
> 实际工作中常见的做法是：简单步骤（提取字段、生成搜索词）用便宜、快速的小模型，关键步骤（写最终稿、做判断）用更强的模型。模块化让你能一步一步地权衡成本和质量，而不是整条链路只能一刀切。

## 要点

- 最主要的理由是效果好：在 HumanEval 上，GPT-3.5 加 agentic 工作流能从 48.1% 提升到最高 95.1%，超过换成 GPT-4 的提升
- 并行：比直接生成慢，但在搜索、下载这类环节可以比人快得多
- 模块化：搜索引擎、搜索类型、模型都可以按步骤增减和替换

---

原课程对应：Module 1 · Benefits of agentic AI
