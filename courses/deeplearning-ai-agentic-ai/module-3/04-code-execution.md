# 4. 代码执行

本节回答：为什么说代码执行是一个特别的工具？怎样安全地使用它？

## 工具越加越多的问题

假设要做一个解数学题的应用。最直接的想法是提供加、减、乘、除四个工具。用户问"13.2 加 18.9 等于多少"，LLM 调用加法工具，得到正确答案。

接着有人问："2 的平方根是多少？"于是要加一个开方工具，然后是乘方、对数、三角函数……科学计算器上有多少个按键，就得写多少个工具。

换个思路：**给 LLM 一个能执行代码的工具，让它自己写代码。** 一个工具就覆盖了所有计算。

## 怎么做

**第一步，在提示词里约定格式：**

```text
请编写 Python 代码来解决用户的问题。
把代码放在 <execute_python> 和 </execute_python> 标签之间，用 print 输出结果。
```

**第二步，LLM 针对"2 的平方根是多少"输出：**

```text
<execute_python>
import math
print(math.sqrt(2))
</execute_python>
```

**第三步，用正则表达式取出标签中间的代码，执行它**，得到 `1.4142135623730951`。

**第四步，把结果交回 LLM**，由它写成通顺的回答："2 的平方根约等于 1.4142。"

利息计算，以及比这复杂得多的数学问题，都可以用同样的方式解决。

## 出错了就反思

LLM 写的代码不一定一次就对。这时可以用上模块二的方法：把报错信息交回去，让它修改后再试，一般重试一两次。

```python
import re

CODE = re.compile(r"<execute_python>\s*(.*?)\s*</execute_python>", re.DOTALL)

def solve(question: str, max_attempts: int = 3) -> str:
    prompt = f"{CODE_INSTRUCTIONS}\n问题：{question}"
    for _ in range(max_attempts):
        reply = llm(prompt)
        match = CODE.search(reply)
        if match is None:
            prompt += "\n没有找到 <execute_python> 标签，请按格式输出代码。"
            continue
        code = match.group(1)
        ok, output = run_in_sandbox(code)        # 返回是否成功，以及输出或报错
        if ok:
            return llm(f"问题：{question}\n计算结果：{output}\n请据此回答用户。")
        prompt += f"\n上一次的代码：\n{code}\n报错：\n{output}\n请修正后重新输出。"
    return "没能算出结果"
```

## 安全：放进沙箱

执行 LLM 写的任意代码是有风险的。

Andrew Ng 讲过一件真事：他团队的一位成员在使用一个高度自主的编程助手时，助手在项目目录里执行了删除 `*.py` 的命令，删掉了一批 Python 文件。事后助手还道了歉，承认这是个愚蠢的错误。好在代码在 GitHub 上有备份，没有造成实际损失。

执行代码有两类方式：

| 方式 | 说明 | 安全性 |
|------|------|-------|
| Python 内置的 `exec()` | 直接在当前进程里执行传入的代码 | 低，代码能做你的程序能做的任何事 |
| 沙箱 | 在隔离的环境里执行，例如 Docker（容器技术）或 E2B（为 AI 生成的代码提供沙箱的服务） | 较高，出了问题影响被限制在沙箱内 |

**沙箱**（sandbox）是和主系统隔离开的运行环境。即使代码有问题，也能降低数据丢失、敏感信息泄露的风险。

Andrew Ng 的说法很坦率：单独一段代码出事的概率不高，很多开发者没怎么检查就直接执行了。但最佳实践仍然是使用沙箱。

> **工程视角**
>
> 只要执行的是模型写的代码，就按"运行陌生人提交的代码"来设计。除了误操作，还要防范提示注入（prompt injection）：模型读到的网页或文件里，可能藏着诱导它执行恶意操作的文字。
>
> 用 Docker 时，可以从这些限制开始：
>
> ```bash
> docker run --rm -i \
>   --network none \
>   --memory 512m --cpus 1 --pids-limit 100 \
>   --read-only --tmpfs /tmp \
>   --user 1000:1000 \
>   python:3.12-slim timeout 10 python - < generated.py
> ```
>
> 这些参数依次是：断开网络，限制内存、CPU 和进程数，文件系统只读，不用 root 运行，最多执行 10 秒。
>
> 另外，不要把密钥、数据库密码放进沙箱的环境变量。需要数据时，只放入这次任务用到的那一份。

## 要点

- 代码执行用一个工具，代替了几十个功能单一的工具
- 流程：LLM 写代码 → 取出代码 → 执行 → 结果交回 LLM
- 执行失败时把报错交回去，重试一两次
- 直接用 `exec()` 有风险，最佳实践是放在沙箱里运行
- 代码执行非常重要，许多模型厂商会专门为它做优化

---

原课程对应：Module 3 · Code execution
