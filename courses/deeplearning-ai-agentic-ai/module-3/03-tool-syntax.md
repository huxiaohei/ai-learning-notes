# 3. 工具语法

本节回答：现在的代码里，工具具体怎么写？LLM 收到的工具描述是什么样的？

## 用 aisuite 调用工具

课程使用的是 [aisuite](https://github.com/andrewyng/aisuite)，Andrew Ng 参与开发的一个开源 Python 库。它用统一的接口调用不同供应商的模型，语法和 OpenAI 的接口很接近。

```python
import aisuite as ai
from datetime import datetime

def get_current_time() -> str:
    """返回当前时间，格式为 时:分:秒"""
    return datetime.now().strftime("%H:%M:%S")

client = ai.Client()
response = client.chat.completions.create(
    model="openai:gpt-4o",
    messages=[{"role": "user", "content": "现在几点了？"}],
    tools=[get_current_time],      # 直接传函数
    max_turns=5,                   # 最多连续调用几轮工具
)
print(response.choices[0].message.content)
```

两个重要的参数：

- **`tools`**：LLM 可以使用的函数列表
- **`max_turns`**：LLM 拿到一个工具的结果后，可能接着请求下一个。这个参数给轮数设了上限，防止无限循环。课程里设为 5，实际很少会碰到

上一节的那个循环（解析请求、执行函数、交回结果、再次调用），全部由这个库在 `create` 里完成了。

> **注**
>
> 严格来说，是 LLM **请求**调用工具，代码去执行。但开发者平时常直接说"LLM 调用了工具"，这只是简便的说法。
>
> 示例里的模型名沿用课程，请换成你实际使用的模型。

## 背后：JSON Schema

LLM 怎么知道 `get_current_time` 是做什么的？库会读取函数的名称、文档字符串（docstring，函数开头的说明文字）和参数，生成一份 **JSON Schema**，也就是用 JSON 描述数据结构的标准格式，随请求一起发给 LLM。

没有参数的版本大致是这样：

```json
{
  "type": "function",
  "function": {
    "name": "get_current_time",
    "description": "返回当前时间，格式为 时:分:秒",
    "parameters": {"type": "object", "properties": {}}
  }
}
```

给函数加上时区参数：

```python
from datetime import datetime
from zoneinfo import ZoneInfo

def get_current_time(timezone: str) -> str:
    """返回指定时区的当前时间。

    Args:
        timezone (str): IANA 时区名，例如 America/New_York 或 Pacific/Auckland
    """
    return datetime.now(ZoneInfo(timezone)).strftime("%H:%M:%S")
```

生成的描述里就多了参数部分：

```json
{
  "type": "function",
  "function": {
    "name": "get_current_time",
    "description": "返回指定时区的当前时间。",
    "parameters": {
      "type": "object",
      "properties": {
        "timezone": {
          "type": "string",
          "description": "IANA 时区名，例如 America/New_York 或 Pacific/Auckland"
        }
      },
      "required": ["timezone"]
    }
  }
}
```

对应关系：

| Schema 里的字段 | 来自函数的哪里 | LLM 用它做什么 |
|---------------|--------------|---------------|
| `name` | 函数名 | 指明要调用哪个工具 |
| `description` | docstring | 判断什么时候该用 |
| `parameters` | 参数名、类型、参数说明 | 生成正确的参数 |

所以 **docstring 不只是写给人看的，它实际上是提示词的一部分**。例子里写明 `America/New_York` 这种格式，LLM 就知道不该传"纽约"。

## 自动和手动两种方式

| | 自动 | 手动 |
|---|------|------|
| Schema | 库根据函数生成 | 自己写 JSON |
| 执行函数 | 库替你执行 | 自己解析请求、执行、交回结果 |
| 适合 | 快速开发、简单场景 | 需要在执行前加确认、权限检查、日志等 |

有些供应商的接口要求手动完成这些步骤。原理完全一样，只是哪些代码由你来写的区别。

> **工程视角**
>
> 工具描述的质量直接影响系统效果，值得像写接口文档一样认真对待：
>
> | 写法 | 问题 |
> |------|------|
> | `"""查询数据"""` | 太笼统，模型不知道能查什么 |
> | `"""按订单号查询订单状态和物流信息。订单号是以 ORD 开头的字符串。用户没有提供订单号时，不要调用，先向用户询问。"""` | 说清了用途、参数格式和不该用的情况 |
>
> 如果发现模型选错工具或传错参数，先改描述，再考虑换模型。取值固定的参数，用 `enum` 限定可选值，比在说明里写"只能是 A 或 B"更可靠。
>
> 生产环境里还要校验参数。Schema 只能让模型大概率给出正确的格式，不能代替你做权限和合法性检查。

> **动手试试**
>
> 选一个你项目里的函数，写好 docstring 做成工具。准备 10 个问题，其中 3 个不应该触发它，看看模型的判断对不对。把错的情况挑出来，只改 docstring，再试一次。

## 要点

- 现代写法是把函数列表传给 `tools` 参数，不需要自己约定格式
- LLM 看到的是 JSON Schema：名称、说明、参数
- docstring 实际上是提示词，要写清用途和参数格式
- `max_turns` 限制连续调用的轮数，防止无限循环
- 有的库自动执行工具，有的接口需要自己执行

---

原课程对应：Module 3 · Tool syntax
