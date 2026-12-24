# 2. 生成和执行计划

本节回答：LLM 写出的计划，怎样让代码准确地读懂并执行？

## 问题：自然语言的计划不好解析

上一节的计划是一段文字："用 `get_item_descriptions` 查看描述，找出圆形太阳镜"。人看得懂，但代码很难从中可靠地取出用哪个工具、传什么参数。

解决办法是要求 LLM **用结构化的格式输出计划**，最常用的是 JSON。现在的主流模型都很擅长输出 JSON。

## 用 JSON 表示计划

**提示词：**

```text
你可以使用以下工具：
{工具说明}

请针对用户的请求，制定一份分步计划，以 JSON 格式返回：
{"plan": [{"step": 序号, "description": "这一步做什么",
           "tool": "工具名", "args": {参数}}]}
```

**LLM 的输出：**

```json
{
  "plan": [
    {
      "step": 1,
      "description": "查找圆形太阳镜",
      "tool": "get_item_descriptions",
      "args": {"query": "圆形太阳镜"}
    },
    {
      "step": 2,
      "description": "查询找到的商品是否有货",
      "tool": "check_inventory",
      "args": {"items": "步骤 1 的结果"}
    },
    {
      "step": 3,
      "description": "查询有货商品的价格，筛选低于 100 美元的",
      "tool": "get_item_price",
      "args": {"items": "步骤 2 的结果"}
    }
  ]
}
```

每一步都写明了三件事：**做什么、用哪个工具、传什么参数**。代码可以直接解析，然后一步一步执行。

## 几种格式的比较

| 格式 | 解析是否可靠 | 说明 |
|------|------------|------|
| JSON | 高 | 最常用 |
| XML | 高 | 用标签标明每个步骤，也是好选择 |
| Markdown | 中 | 解析时偶尔有歧义 |
| 纯文本 | 低 | 最不可靠 |

课程的建议是用 JSON 或 XML。

> **工程视角**
>
> 注意上面计划里的 `"步骤 1 的结果"`。写计划时还不知道实际的结果，所以只能先占位。执行时有两种处理方式：
>
> | 方式 | 做法 | 特点 |
> |------|------|------|
> | 由 LLM 执行每一步 | 把步骤说明和前面的结果交给 LLM，由它给出真正的参数 | 灵活，每步多一次调用。课程讲的是这种 |
> | 由代码执行 | 约定引用的写法，例如 `"$1"` 代表步骤 1 的结果，由代码替换 | 快、便宜，但不能做"筛选圆形的"这类需要理解的处理 |
>
> 第一种方式的示意实现：
>
> ```python
> import json
>
> MAX_STEPS = 10
>
> def make_plan(request: str) -> list[dict]:
>     plan = json.loads(llm(PLAN_PROMPT.format(tools=TOOL_DOCS, request=request)))["plan"]
>     if len(plan) > MAX_STEPS:
>         raise ValueError("计划步骤过多")
>     unknown = {s["tool"] for s in plan} - TOOLS.keys()
>     if unknown:
>         raise ValueError(f"计划使用了不存在的工具：{unknown}")
>     return plan
>
> def execute(request: str) -> str:
>     results = []
>     for step in make_plan(request):
>         output = llm_with_tools(                    # 允许 LLM 调用工具的一次执行
>             f"用户请求：{request}\n已完成的步骤：{json.dumps(results, ensure_ascii=False)}\n"
>             f"现在只执行这一步：{step['description']}",
>             tools=[TOOLS[step["tool"]]],            # 只开放这一步需要的工具
>         )
>         results.append({"step": step["step"], "output": output})
>     return llm(f"用户请求：{request}\n执行结果：{results}\n请回答用户。")
> ```
>
> 这里有两处控制措施：执行之前校验计划；执行每一步时，只开放该步需要的工具。
>
> `PLAN_PROMPT` 如果用 `str.format`，里面 JSON 示例的花括号要写成 `{{` 和 `}}`。很多模型接口还支持指定输出的 JSON Schema，比只在提示词里要求更可靠。

## 要点

- 让 LLM 用 JSON 输出计划，代码才能准确解析
- 每一步包含：说明、工具名、参数
- XML 也可以，Markdown 和纯文本不够可靠
- 执行之前，先校验工具名和步骤数

---

原课程对应：Module 5 · Creating and executing LLM plans
