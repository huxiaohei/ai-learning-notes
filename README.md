# AI 学习笔记

这是我学习 AI 应用开发时整理的课程笔记和学习资料，全部用中文写成，面向有后端开发经验、刚开始做 AI 应用的工程师。

所有内容通过 GitBook 发布：仓库里每一门课对应 GitBook 站点里的一个空间（space），推送到 `main` 分支后自动同步。

## 课程列表

| 课程 | 来源 | 进度 | 目录 |
|------|------|------|------|
| Agentic AI | DeepLearning.AI，Andrew Ng | 模块一已完成 | [courses/deeplearning-ai-agentic-ai](courses/deeplearning-ai-agentic-ai/README.md) |

## 仓库结构

```
ai-learning-notes/
├── README.md                 # 本文件：仓库首页和课程索引
├── CONVENTIONS.md            # 写作约定：新增笔记前先读
├── gitbook-docs.yaml         # GitBook 站点结构：每门课映射成一个空间
├── courses/                  # 课程笔记，一门课一个目录
│   └── deeplearning-ai-agentic-ai/
│       ├── README.md         # 课程首页（GitBook 空间的首页）
│       ├── SUMMARY.md        # 课程目录（GitBook 左侧导航）
│       ├── glossary.md       # 本课程术语表
│       └── module-1/         # 一个模块一个目录
│           ├── README.md     # 模块导读
│           └── 01-xxx.md     # 按顺序编号的笔记
└── templates/                # 新增课程时复制的模板，不会发布到 GitBook
    └── course/
```

只有在 `gitbook-docs.yaml` 里登记过的目录才会出现在 GitBook 上。`templates/`、根目录的 `README.md` 和 `CONVENTIONS.md` 只在 GitHub 上可见。

## 新增一门课程

1. 复制模板：`cp -r templates/course courses/<来源>-<课程名>`，目录名用小写英文加连字符，例如 `courses/deeplearning-ai-agentic-ai`。
2. 按 [CONVENTIONS.md](CONVENTIONS.md) 写笔记，每新增一个页面，都要在该课程的 `SUMMARY.md` 里加一行。
3. 在 `gitbook-docs.yaml` 的 `courses` 分组下新增一个空间，`key` 取一个以后不再改动的英文标识，`content.directory` 指向课程目录。
4. 在本文件的「课程列表」里加一行。
5. 提交并推送到 `main`，GitBook 会自动同步出一个新空间。

以后如果要放非课程类的资料（比如论文笔记、工具对比），在根目录新建一个同级目录（例如 `topics/`），并在 `gitbook-docs.yaml` 里新增一个分组。

## 版权说明

课程内容的版权属于各课程的原作者和发布方。本仓库是个人学习总结，用自己的话重新组织和补充，不包含课程视频、字幕原文或练习代码。每门课的首页都注明了原课程地址。
