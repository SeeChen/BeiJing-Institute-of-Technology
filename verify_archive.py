"""Check a clone with Git and the Python 3.9+ standard library.
用 Git 和 Python 3.9 及以上版本的标准库检查克隆。No files are changed. 不修改文件。
"""
import posixpath
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
TERMS = {f"{year}-{year+1}-{term}" for year in range(2020, 2024) for term in (1, 2)}
# The course guides use inline Markdown links and HTML images.
# 本仓库的课程指南使用行内 Markdown 链接和 HTML 图片。
LINK = re.compile(r"""\]\(([^)\n]+)\)|\b(?:href|src)=["']([^"']+)["']""")


def git(*args):
    return subprocess.check_output(["git", "--no-optional-locks", *args], cwd=ROOT)


def check():
    if git("rev-parse", "--show-prefix").strip():
        raise ValueError("Run this in the archive repository / 请使用课程仓库根目录中的脚本")
    files = {s.decode("utf-8") for s in git("ls-files", "-z").split(b"\0") if s}
    folders = {d.as_posix() for f in files for d in PurePosixPath(f).parents}
    terms = {d for d in folders if d != "." and "/" not in d}
    courses = {d for d in folders if d.count("/") == 1}
    if terms != TERMS or len(courses) != 43:
        raise ValueError("Expected 8 terms and 43 courses or topics / 应有 8 学期和 43 个课程或专题")
    for f in files:
        path = PurePosixPath(f)
        if {"_local", "TEMP", ".env", ".env.local"} & set(path.parts):
            raise ValueError("Private path in the index / Git 索引中含私有路径")
        if not (ROOT / f).is_file():
            raise ValueError(f"Missing tracked file / 缺少已跟踪文件: {f}")
    home_pages = {"README.md", "README.zh-CN.md"}
    for page in home_pages:
        if page not in files:
            raise ValueError(f"Missing home page / 缺少首页: {page}")
    for folder in terms | courses:
        if posixpath.join(folder, "README.md") not in files:
            raise ValueError(f"Missing README / 缺少指南: {folder}")
    for course in courses:
        if not any(f.startswith(course + "/") and PurePosixPath(f).suffix.lower()
                   not in {"", ".md"} and (ROOT / f).stat().st_size for f in files):
            raise ValueError(f"Missing study file / 缺少学习资料: {course}")

    targets = {}
    links = 0
    for f in sorted(s for s in files if s.lower().endswith(".md")):
        page = (ROOT / f).read_text(encoding="utf-8-sig")
        targets[f] = set()
        for match in LINK.finditer(page):
            url = urlsplit(match[1] or match[2])
            if url.scheme or url.netloc or not url.path:
                continue
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(f), unquote(url.path)))
            if dest not in files and dest not in folders:
                raise ValueError(f"Broken path / 路径无效: {f} -> {dest}")
            targets[f].add(dest)
            links += 1
    for page in home_pages:
        required = terms | courses | (home_pages - {page}) | {"LICENSE"}
        missing = required - targets[page]
        if missing:
            raise ValueError(f"Missing link / 首页缺少链接: {page} -> {min(missing)}")
    # Compare the destinations, not the translated labels. / 比较链接目标，忽略译文差异。
    mismatch = (targets["README.md"] ^ targets["README.zh-CN.md"]) - home_pages
    if mismatch:
        raise ValueError(f"Link on only one home page / 两版首页链接不一致: {min(mismatch)}")
    for folder in terms | courses:
        guide = folder + "/README.md"
        if not home_pages <= targets[guide]:
            raise ValueError(f"Missing home page link / 缺少返回首页的链接: {guide}")
    for course in courses:
        term = course.split("/")[0]
        if course not in targets[term + "/README.md"]:
            raise ValueError(f"Missing term link / 学期索引缺少链接: {course}")
    git("diff", "--quiet", "HEAD", "--")
    revision = git("rev-parse", "--short", "HEAD").decode("ascii").strip()
    print(f"OK {revision} | {len(terms)} terms / 学期 | {len(courses)} topics / 课程或专题")
    print(f"{len(files)} tracked files / 已跟踪文件 | {links} relative links / 相对链接")


if __name__ == "__main__":
    try:
        check()
    except subprocess.CalledProcessError as error:
        sys.exit(f"Git check failed / Git 检查失败: {error.cmd[2]}. "
                 "Check the repository and run git status. / 请检查仓库并运行 git status。")
    except (OSError, ValueError) as error:
        sys.exit(str(error))
