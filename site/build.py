#!/usr/bin/env python3
"""把仓库里的笔记构建成静态网站。

用法：python site/build.py --out <输出目录>

做的事情：
1. 把根目录 README.md 和 courses/ 复制到临时目录（templates/、CONVENTIONS.md 等不会发布）
2. 按目录结构自动生成导航：
   - 顶部标签页：首页 + 每门课一个
   - 课程内：课程首页、术语表、各模块（模块 README 作为模块首页，笔记按文件名排序）
   - 标题取自每个文件的第一个一级标题
3. 生成 mkdocs.yml 并调用 mkdocs build

新增课程或笔记时不需要改这个脚本，按 CONVENTIONS.md 的目录约定放文件即可。
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
WORK = SITE / ".build"
DOCS = WORK / "docs"

H1 = re.compile(r"^#\s+(.+?)\s*$", re.M)


def title_of(md: Path) -> str:
    m = H1.search(md.read_text(encoding="utf-8"))
    return m.group(1) if m else md.stem


def module_title(readme: Path) -> str:
    # "模块一导读：智能体工作流入门" 在导航里显示成 "模块一：智能体工作流入门"
    return title_of(readme).replace("导读：", "：").replace("导读", "")


def pages_in(directory: Path, rel: Path) -> list:
    """一个模块目录：README 在前，其余按文件名排序。"""
    items = []
    if (directory / "README.md").exists():
        items.append(str(rel / "README.md"))
    for md in sorted(directory.glob("*.md")):
        if md.name in ("README.md", "SUMMARY.md"):
            continue
        items.append({title_of(md): str(rel / md.name)})
    return items


def course_nav(course: Path) -> dict:
    rel = Path("courses") / course.name
    items = []
    if (course / "README.md").exists():
        items.append({"课程首页": str(rel / "README.md")})
    if (course / "glossary.md").exists():
        items.append({"术语表": str(rel / "glossary.md")})
    for md in sorted(course.glob("*.md")):
        if md.name not in ("README.md", "SUMMARY.md", "glossary.md"):
            items.append({title_of(md): str(rel / md.name)})
    for sub in sorted(p for p in course.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
        if sub.name == "images":
            continue
        name = module_title(sub / "README.md") if (sub / "README.md").exists() else sub.name
        items.append({name: pages_in(sub, rel / sub.name)})
    tab = title_of(course / "README.md") if (course / "README.md").exists() else course.name
    return {tab: items}


def prepare_docs() -> list:
    if WORK.exists():
        shutil.rmtree(WORK)
    DOCS.mkdir(parents=True)
    shutil.copy(ROOT / "README.md", DOCS / "README.md")
    shutil.copytree(ROOT / "courses", DOCS / "courses",
                    ignore=shutil.ignore_patterns("SUMMARY.md", ".*"))

    # GitHub 上 <details> 里的 Markdown 会被渲染，MkDocs 需要显式开启
    for md in DOCS.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        new = re.sub(r"<details>(?!\s*markdown)", '<details markdown="1">', text)
        if new != text:
            md.write_text(new, encoding="utf-8")

    nav = [{"首页": "README.md"}]
    courses = sorted(p for p in (ROOT / "courses").iterdir() if p.is_dir() and not p.name.startswith("."))
    nav += [course_nav(c) for c in courses]
    return nav


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="输出目录")
    args = ap.parse_args()

    nav = prepare_docs()
    config = yaml.safe_load((SITE / "mkdocs.base.yml").read_text(encoding="utf-8"))
    config["docs_dir"] = str(DOCS)
    config["nav"] = nav
    cfg_path = WORK / "mkdocs.yml"
    cfg_path.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False), encoding="utf-8")

    out = Path(args.out).resolve()
    return subprocess.call([sys.executable, "-m", "mkdocs", "build", "-q", "-f", str(cfg_path), "-d", str(out)])


if __name__ == "__main__":
    sys.exit(main())
