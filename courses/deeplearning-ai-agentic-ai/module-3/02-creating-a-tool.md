# 2. 工具调用的原理

本节回答：LLM 只会生成文本，它是怎么"调用函数"的？

现在的主流 LLM 都专门训练过工具使用，直接用标准语法就行（见第 3 节）。但在这之前，开发者得自己写提示词来约定调用格式。把这个老办法走一遍，就能看清工具调用的本质。

## 老办法：用文本约定格式

**第一步，写好函数：**

```python
from datetime import datetime

def get_current_time() -> str:
    return datetime.now().strftime("%H:%M")
```

**第二步，在提示词里告诉 LLM 有这个工具，以及想用时该输出什么：**

```text
你可以使用一个名为 get_current_time 的工具，它返回当前时间。
需要使用它时，请输出：
FUNCTION: get_current_time
```

**第三步，用户提问"现在几点了？"。** LLM 判断需要这个工具，于是照约定输出一行文本：

```text
FUNCTION: get_current_time
```

**第四步，你的代码检查输出。** 发现以 `FUNCTION:` 开头，就取出函数名，真正调用它，得到 `08:00`。

**第五步，把结果加进对话历史，再次调用 LLM。** 这时对话历史里有：用户的问题、LLM 的调用请求、函数的返回值。LLM 据此回答："现在是早上 8 点。"

整个过程里，**LLM 从头到尾只做了一件事：输出文本。** 它没有执行任何函数，只是用约定好的格式告诉你"请帮我调用这个"。

## 带参数的工具

让函数支持不同时区：

```python
from datetime import datetime
from zoneinfo import ZoneInfo

def get_current_time(timezone: str) -> str:
    """返回指定时区的当前时间，timezone 是 IANA 时区名"""
    return datetime.now(ZoneInfo(timezone)).strftime("%H:%M")
```

提示词也相应修改：

```text
你可以使用 get_current_time 工具，查询指定时区的当前时间。
需要使用它时，请输出：
FUNCTION: get_current_time("时区名")
```

用户问："新西兰现在几点了？"

1. LLM 输出：`FUNCTION: get_current_time("Pacific/Auckland")`。奥克兰是新西兰的主要城市，模型知道对应的时区名
2. 你的代码解析出函数名和参数，执行函数，得到 `04:00`
3. 结果交回 LLM，它回答："新西兰现在是凌晨 4 点。"

用户没有提到时区名，是 LLM 从"新西兰"推断出了参数。把自然语言转换成准确的函数参数，正是 LLM 擅长的事。

## 完整流程

```
用户提问
   │
   ▼
┌─▶ LLM 看到：对话历史 + 可用的工具
│     │
│     ├── 不需要工具 ──▶ 输出最终答案，结束
│     │
│     └── 需要工具 ──▶ 输出调用请求（函数名 + 参数）
│                          │
│                          ▼
│                   你的代码执行函数
│                          │
└──── 结果加进对话历史 ◀────┘
```

概括成四步：

1. 实现函数，并告诉 LLM 它可以使用
2. LLM 想用时，输出特定格式的调用请求
3. 你的代码执行函数，拿到返回值
4. 把返回值交回 LLM，由它决定下一步：直接回答，或者再调用另一个工具

> **工程视角**
>
> 下面是这个循环的示意代码。它就是最小的 agent loop（智能体循环，见 [模块一第 2 节](../module-1/02-degrees-of-autonomy.md)）：
>
> ```python
> import re
>
> TOOLS = {"get_current_time": get_current_time}
> CALL = re.compile(r'^FUNCTION:\s*(\w+)\("([^"]*)"\)\s*$', re.MULTILINE)
>
> def run(messages: list[dict], max_turns: int = 5) -> str:
>     for _ in range(max_turns):
>         reply = chat(messages)                         # 调用 LLM，返回文本
>         messages.append({"role": "assistant", "content": reply})
>         match = CALL.search(reply)
>         if match is None:
>             return reply                               # 没有调用请求，就是最终答案
>         name, arg = match.groups()
>         try:
>             result = TOOLS[name](arg)
>         except Exception as e:                         # 未知的工具名、无效的参数都会到这里
>             result = f"调用失败：{type(e).__name__}: {e}"
>         messages.append({"role": "user", "content": f"{name} 的返回值：{result}"})
>     raise RuntimeError("超过最大轮数")
> ```
>
> 值得注意的有两处：
>
> - **用白名单分发。** 只从 `TOOLS` 字典里取函数，绝不能把模型输出的函数名直接拿去 `eval`。模型的输出要当成不可信的外部输入来对待。
> - **错误也交回给模型。** 模型看到"时区名无效"，往往能自己换一个正确的再试。

## 老办法的问题

这种 `FUNCTION:` 约定能用，但比较笨拙：格式要自己设计，解析要自己写，模型偶尔还会不按格式输出。

现在的模型经过专门训练，会用固定的结构发出调用请求，不需要你再约定格式。下一节介绍这种现代写法。

## 要点

- LLM 不执行函数，它只输出调用请求，执行的是你的代码
- 调用请求包含函数名和参数，参数由 LLM 从用户的话里推断
- 函数的返回值要加进对话历史，再次交给 LLM
- LLM 可能连续请求多次调用，所以整个过程是一个循环
- 早期靠提示词约定格式，现在的模型原生支持

---

原课程对应：Module 3 · Creating a tool
