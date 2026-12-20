# AI 学习笔记

📖 **在线阅读：<https://huxiaohei.gitbook.io/ai-learning-notes/>**　｜　💻 **源码：<https://github.com/huxiaohei/ai-learning-notes>**

这是我学习 AI 应用开发时整理的课程笔记和学习资料，全部用中文写成，面向有后端开发经验、刚开始做 AI 应用的工程师。每篇笔记都按"脱离原课程也能读懂"的标准来写。

推荐在 GitBook 上阅读，有左侧目录、搜索和更好的排版。GitHub 上的 Markdown 文件和 GitBook 上的内容完全一致，推送到 `main` 分支后自动同步。

## 课程列表

| 课程 | 来源 | 进度 | 在线阅读 | 源文件 |
|------|------|------|---------|--------|
| Agentic AI | DeepLearning.AI，Andrew Ng | 模块一已完成 | [GitBook](https://huxiaohei.gitbook.io/ai-learning-notes/agentic-ai-deeplearning.ai/deeplearning-ai-agentic-ai) | [courses/deeplearning-ai-agentic-ai](courses/deeplearning-ai-agentic-ai/README.md) |

## 仓库结构

```
ai-learning-notes/
├── README.md                 # 本文件：仓库首页，也是 GitBook 站点首页
├── SUMMARY.md                # GitBook 左侧目录，所有课程都登记在这里
├── CONVENTIONS.md            # 写作约定：新增笔记前先读（只在 GitHub 上可见）
├── gitbook-docs.yaml         # GitBook 站点配置：整个仓库映射成一个空间
├── courses/                  # 课程笔记，一门课一个目录
│   └── deeplearning-ai-agentic-ai/
│       ├── README.md         # 课程首页
│       ├── glossary.md       # 本课程术语表
│       └── module-1/         # 一个模块一个目录
│           ├── README.md     # 模块导读
│           └── 01-xxx.md     # 按顺序编号的笔记
└── templates/                # 新增课程时复制的模板（只在 GitHub 上可见）
    └── course/
```

GitBook 只显示写进 `SUMMARY.md` 的页面，所以 `CONVENTIONS.md` 和 `templates/` 只在 GitHub 上能看到。

## 新增一门课程

1. 复制模板：`cp -r templates/course courses/<来源>-<课程名>`，目录名用小写英文加连字符，例如 `courses/deeplearning-ai-agentic-ai`。
2. 按 [写作约定](https://github.com/huxiaohei/ai-learning-notes/blob/main/CONVENTIONS.md) 写笔记。
3. 在根目录的 `SUMMARY.md` 里新增一个 `## 课程名` 分组，把这门课的页面都登记进去。没写进去的页面不会出现在 GitBook 上。
4. 在本文件的「课程列表」里加一行。GitBook 上的链接等推送同步后，到网站上打开这门课的首页复制即可。
5. 提交并推送到 `main`，GitBook 会自动同步。

以后如果要放非课程类的资料（比如论文笔记、工具对比），在根目录新建一个同级目录（例如 `topics/`），同样在 `SUMMARY.md` 里加一个分组。

## 版权说明

课程内容的版权属于各课程的原作者和发布方。本仓库是个人学习总结，用自己的话重新组织和补充，不包含课程视频、字幕原文或练习代码。每门课的首页都注明了原课程地址。
