# AI 学习笔记

📖 **在线阅读：<https://book.huxiaohei.online>**

💻 **源码：<https://github.com/huxiaohei/ai-learning-notes>**

这是我学习 AI 应用开发时整理的课程笔记和学习资料，全部用中文写成，面向有编程基础、想入门 AI 应用开发的计算机从业者。每篇笔记都按"脱离原课程也能读懂"的标准来写。

推荐在网站上阅读：顶部每门课一个栏目，有左侧目录、全文搜索和深色模式。网站由本仓库自动构建，推送到 `main` 分支后约 2 分钟内更新。

## 课程列表

| 课程 | 来源 | 进度 | 在线阅读 | 源文件 |
|------|------|------|---------|--------|
| Agentic AI | DeepLearning.AI，Andrew Ng | 全部 5 个模块已完成 | [在线阅读](https://book.huxiaohei.online/courses/deeplearning-ai-agentic-ai/) | [courses/deeplearning-ai-agentic-ai](courses/deeplearning-ai-agentic-ai/README.md) |

## 仓库结构

```
ai-learning-notes/
├── README.md                 # 本文件：仓库首页，也是网站首页
├── LICENSE                   # MIT 协议
├── CONVENTIONS.md            # 写作约定：新增笔记前先读（只在 GitHub 上可见）
├── courses/                  # 课程笔记，一门课一个目录 = 网站上的一个栏目
│   └── deeplearning-ai-agentic-ai/
│       ├── README.md         # 课程首页
│       ├── glossary.md       # 本课程术语表
│       └── module-1/         # 一个模块一个目录
│           ├── README.md     # 模块导读
│           └── 01-xxx.md     # 按顺序编号的笔记
├── templates/                # 新增课程时复制的模板（只在 GitHub 上可见）
│   └── course/
└── site/                     # 网站构建和部署
    ├── build.py              # 按目录结构自动生成导航并构建网站
    ├── mkdocs.base.yml       # 网站主题和外观配置
    ├── requirements.txt
    └── deploy/               # 服务器部署脚本和说明
```

网站只发布根目录的 `README.md` 和 `courses/`，`CONVENTIONS.md`、`templates/`、`site/` 只在 GitHub 上能看到。部署细节见 [site/deploy/README.md](https://github.com/huxiaohei/ai-learning-notes/blob/main/site/deploy/README.md)。

## 新增一门课程

1. 复制模板：`cp -r templates/course courses/<来源>-<课程名>`，目录名用小写英文加连字符，例如 `courses/deeplearning-ai-agentic-ai`。
2. 按 [写作约定](https://github.com/huxiaohei/ai-learning-notes/blob/main/CONVENTIONS.md) 写笔记。
3. 在本文件的「课程列表」里加一行，在线阅读地址是 `https://book.huxiaohei.online/courses/<目录名>/`。
4. 提交并推送到 `main`，约 2 分钟后网站顶部就会多出这门课的栏目。

网站导航是按目录自动生成的，不需要维护目录文件：栏目名取课程 `README.md` 的一级标题，模块名取模块 `README.md` 的一级标题，笔记按文件名的编号排序。

## 版权说明

本仓库中笔记作者原创的内容（文字、示例代码、网站构建脚本）以 [MIT 协议](https://github.com/huxiaohei/ai-learning-notes/blob/main/LICENSE) 开源。

课程内容的版权属于各课程的原作者和发布方。本仓库是个人学习总结，用自己的话重新组织和补充，不包含课程视频、字幕原文或练习代码。每门课的首页都注明了原课程地址。
