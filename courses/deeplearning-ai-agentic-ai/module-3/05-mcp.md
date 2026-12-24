# 5. MCP：共享工具的标准协议

本节回答：每个团队都在重复写同样的工具，有没有办法共享？

## 要解决的问题

假设你的应用要用到 Slack（团队聊天工具）、Google Drive、GitHub 和 PostgreSQL 数据库里的数据。你得为每一个写对接代码，包装成 LLM 能用的工具。

另一个团队做另一个应用，也要对接这几个系统，于是把同样的工作又做了一遍。

如果有 M 个应用、N 个工具，整个社区要做的对接工作就是 **M × N** 份。

**MCP**（Model Context Protocol，模型上下文协议）定义了一套统一的标准：工具方按标准提供一次，应用方按标准接入一次，总工作量变成 **M + N**。

```
没有 MCP：每个应用分别对接每个工具        有 MCP：双方都只对接协议

 应用 A ─┬─ Slack                        应用 A ─┐         ┌─ Slack
         ├─ GitHub                       应用 B ─┼── MCP ──┼─ GitHub
         └─ Drive                        应用 C ─┘         └─ Drive
 应用 B ─┬─ Slack
         ├─ GitHub                          3 + 3 = 6 份
         └─ Drive
 应用 C ── ……
        3 × 3 = 9 份
```

MCP 由 Anthropic 提出，现在已经被很多公司和开发者采用。

> **注**
>
> MCP 于 [2024 年 11 月发布](https://www.anthropic.com/news/model-context-protocol)。2025 年 12 月，Anthropic 把它[捐给了 Linux 基金会旗下的 Agentic AI Foundation](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)，成为由基金会托管的开放标准。

## 客户端和服务器

| 角色 | 是什么 | 例子 |
|------|-------|------|
| MCP 客户端（client） | 想要使用工具或数据的应用 | 桌面 AI 助手、代码编辑器、你自己的 agent |
| MCP 服务器（server） | 提供工具或数据的程序，通常是对某个系统的包装 | GitHub、Slack、Google Drive 的 MCP 服务器 |

服务器提供的内容主要有两类：

- **资源（resources）**：供读取的数据。MCP 最初的重点就是给 LLM 提供更多上下文，所以早期的服务器多数只负责取数据
- **工具（tools）**：可以调用的函数，能执行各种操作

大多数开发者会先从使用现成的 MCP 服务器开始。如果你想把自己的系统开放给别的 AI 应用，也可以写一个 MCP 服务器。

> **注**
>
> [MCP 官方文档](https://modelcontextprotocol.io/docs/learn/architecture)的划分更细：AI 应用本身叫 host（宿主），host 为每个服务器创建一个 client，由 client 维持连接。课程把 host 和 client 合称为客户端，理解概念时没有影响。文档里服务器还能提供第三类内容：prompts（可复用的提示词模板）。

## 例子：查询 GitHub 仓库

一个桌面 AI 应用连接了 GitHub 的 MCP 服务器。

**请求一**：用户输入"总结这个仓库的 README"，附上 aisuite 仓库的网址。

1. 应用通过 GitHub MCP 服务器请求 `README.md` 文件
2. 服务器返回文件全文
3. 内容放进 LLM 的上下文
4. LLM 写出摘要

**请求二**：用户输入"最新的拉取请求有哪些？"（拉取请求即 pull request，GitHub 上提交代码改动、请人审核的方式）

1. LLM 选择了另一个工具：列出拉取请求。参数包括仓库名、按更新时间排序、返回 20 条
2. 服务器返回列表
3. LLM 用文字总结

应用的开发者没有写过一行对接 GitHub 的代码，这两个工具都来自 MCP 服务器。

对 LLM 来说，MCP 提供的工具和自己写的函数没有区别，都是一段描述加一个调用请求。前面几节的原理在这里完全适用。

> **工程视角**
>
> 可以把 MCP 类比成 USB 接口，或者编辑器领域的 LSP（Language Server Protocol，让一套语言支持能用在各种编辑器里的协议），解决的都是"M 个使用方、N 个提供方"的对接问题。
>
> 用官方 Python SDK（2.x 版本）写一个 MCP 服务器很简短：
>
> ```python
> from mcp.server import MCPServer
>
> mcp = MCPServer("orders")
>
> @mcp.tool()
> def get_order_status(order_id: str) -> str:
>     """按订单号查询订单状态。订单号是以 ORD 开头的字符串。"""
>     return lookup_order(order_id)      # 换成你自己的查询逻辑
> ```
>
> 同样是根据类型标注和 docstring 自动生成 Schema。旧的 1.x 版本写法不同，见 [SDK 迁移指南](https://py.sdk.modelcontextprotocol.io/migration/)。
>
> 接入第三方 MCP 服务器前，要考虑三件事：
>
> - **信任**：它在用你的权限办事，返回的内容还会直接进入模型的上下文。只用来源可靠的服务器。
> - **权限**：给它的令牌只开必要的权限，能只读就只读。
> - **数量**：每个工具的描述都占用上下文。一次接入几十个工具，费用会上升，模型也更容易选错。只启用需要的那几个。

## 要点

- MCP 是连接 AI 应用和工具、数据的标准协议
- 它把对接工作从 M × N 份减少到 M + N 份
- 客户端使用工具和数据，服务器提供工具和数据
- 对 LLM 来说，MCP 工具和普通工具的用法一样
- 接入第三方服务器前，先考虑信任、权限和工具数量

---

原课程对应：Module 3 · MCP
