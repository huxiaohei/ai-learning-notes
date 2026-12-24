# Agentic AI

这门课讲的是：怎样把大语言模型（LLM）组织成能分多步完成任务的系统，也就是 agentic 工作流，以及怎样有章法地把这类系统做好。

本笔记是这门课的中文重写版，面向有编程基础的计算机从业者，**不看原课程视频也能读懂**。

📖 在线阅读：[book.huxiaohei.online](https://book.huxiaohei.online/courses/deeplearning-ai-agentic-ai/)

💻 源文件：[GitHub](https://github.com/huxiaohei/ai-learning-notes/tree/main/courses/deeplearning-ai-agentic-ai)

## 课程信息

| 项目 | 内容 |
|------|------|
| 原课程 | [Agentic AI](https://www.deeplearning.ai/courses/agentic-ai) |
| 发布方 | DeepLearning.AI |
| 讲师 | Andrew Ng |
| 难度 | 中级 |
| 时长 | 约 10 小时，5 个模块 |

**关于讲师**：Andrew Ng（吴恩达）是 DeepLearning.AI 的创始人，也是 Coursera 的联合创始人，曾参与创立 Google Brain、担任百度首席科学家。"agentic" 这个形容词就是他提出并推广的，用来描述用 LLM 分多步完成任务的构建方式。

## 学完能做什么

- 判断一个业务需求适不适合用 agentic 工作流来做，难度大概在哪个级别
- 把一个复杂任务拆解成 LLM 和工具可以逐步执行的步骤
- 用反思、工具使用、规划、多智能体这四种设计模式来组织工作流
- 用评估（evals）和误差分析（error analysis）持续改进系统，而不是凭感觉调提示词

## 前置知识

- 会写 Python，能看懂函数、循环、列表推导式
- 调用过 LLM 的 API，知道"给模型一段提示词，拿回一段文本"是怎么回事
- 不需要机器学习背景

## 模块一览

| 模块 | 主题 | 主要内容 | 笔记状态 |
|------|------|---------|---------|
| [模块一](module-1/README.md) | 智能体工作流入门 | 什么是 agentic、自主程度、任务拆解、评估入门、四种设计模式总览 | 已完成 |
| [模块二](module-2/README.md) | 反思（Reflection） | 让模型检查并改进自己的输出；评估反思的效果；外部反馈 | 已完成 |
| [模块三](module-3/README.md) | 工具使用（Tool Use） | 让模型调用函数；代码执行；MCP | 已完成 |
| [模块四](module-4/README.md) | 构建实践技巧 | 评估、误差分析、组件级评估、延迟和成本优化 | 已完成 |
| [模块五](module-5/README.md) | 高自主智能体的模式 | 规划、多智能体协作、通信模式 | 已完成 |

## 怎么读这份笔记

- **正文**是课程内容的重写，按逻辑重新组织，补全了背景和例子。
- **「工程视角」**引用块是笔记作者补充的类比和伪代码，不是课程原话。
- **「注」**引用块是勘误或补充的出处。
- 术语不熟时查 [术语表](glossary.md)。

如果你已经写过简单的 agent，模块一可以快速读，重点看「任务拆解」和「评估入门」两节，后面每个模块都会用到。

如果时间有限，优先读 [模块四](module-4/README.md)：评估和误差分析。Andrew Ng 认为那可能是整门课最重要的部分，而且对任何 agentic 系统都适用。

## 版权说明

课程内容的版权属于 DeepLearning.AI。本笔记是个人学习总结，用自己的话重新组织和补充，不包含课程视频、字幕原文或练习代码。
