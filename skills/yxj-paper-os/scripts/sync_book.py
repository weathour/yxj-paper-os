#!/usr/bin/env python3
"""用已核对合订 TeX 和 PDF 的书稿原文生成 Markdown 分章参考。"""

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit


REFERENCE = Path(__file__).resolve().parents[1] / "references"
OUTPUT = REFERENCE / "book"
BOOK_NAMES = ("intro", "part1", "part2", "appendix", "readings")
INLINE_LINK = re.compile(r"(!?)\[([^\]\r\n]*)\]\((<[^>\r\n]+>|[^)\s]+)\)")


@dataclass(frozen=True)
class Section:
    file: str
    start: int
    heading_line: int


def anchor_line(anchor):
    return f'<a id="{anchor}"></a>'


def split_sections(document, book_name):
    sections = []
    marker_start = None
    for node in document.root.children:
        if id(node) in document.heading_markers:
            marker_start = node.map[0]
            continue
        if node.type == "heading" and node.tag == "h1":
            sections.append(Section(f"{book_name}.md", 0, node.map[0]))
        elif node.type == "heading" and node.tag == "h2" and book_name in BOOK_NAMES[:3]:
            start = marker_start if marker_start is not None else node.map[0]
            sections.append(Section(f"{book_name}-{len(sections):02}.md", start, node.map[0]))
        marker_start = None
    return sections


def place_anchors(build, document, sections, lines):
    """Map the TeX renderer's target labels to their chapter files and Markdown anchors."""
    aliases = defaultdict(list)
    for alias, label in document.anchors.items():
        if alias:
            aliases[label].append(alias)
    starts = [section.start for section in sections]
    targets = {}
    insertions = defaultdict(list)
    for node in document.root.walk():
        if entry := document.entries.get(id(node)):
            label, anchor = entry.label, f"{entry.kind}-{entry.number}"
        elif label := document.labels.get(id(node)):
            if node.type == "heading":
                names = aliases[label]
                anchor = next((name for name in names if name in document.explicit),
                              build.slug(build.heading_text(node)))
            else:
                anchor = build.HTML_ANCHOR.fullmatch(lines[node.map[0]].strip())[1]
        else:
            continue
        line = node.map[0]
        section = sections[bisect_right(starts, line) - 1]
        targets[label] = (section.file, anchor)
        if node.type == "heading":
            existing = anchor in document.explicit and document.anchors[anchor] == label
            if not existing or build.EXPLICIT_ID.search(lines[line]):
                insertions[line].append(anchor)
            lines[line] = build.EXPLICIT_ID.sub("", lines[line])
        elif entry:
            insertions[line].append(anchor)
    return targets, insertions


def add_table_anchors(document, book_name, insertions, lines):
    if book_name != "part2":
        return
    tables = {
        "task-table": "**表　按写作任务的最小条文调用表**",
        "table-1": "**表 1　本书设例的误差和计算时间**",
    }
    for anchor, prefix in tables.items():
        locations = [node.map[0] for node in document.root.children
                     if lines[node.map[0]].startswith(prefix)]
        if len(locations) != 1:
            raise ValueError(f"{document.path}｜找不到唯一的 {anchor} 标记位置")
        insertions[locations[0]].append(anchor)


def link_target(build, source, documents, targets, assets, path, uri, image=False):
    parsed = urlsplit(uri)
    if parsed.scheme in {"https", "http", "mailto"}:
        return uri
    if parsed.scheme == "file" or uri.startswith("/"):
        return None
    linked_path = path
    if parsed.path:
        absolute = (source / path.parent / unquote(parsed.path)).resolve()
        linked_path = absolute.relative_to(source)
    if image:
        asset = f"assets/{linked_path.name}"
        data = (source / linked_path).read_bytes()
        if assets.setdefault(asset, data) != data:
            raise ValueError(f"插图文件重名 {linked_path}")
        return asset
    if linked_path not in documents:
        # The printed edition keeps the descriptive text for local research files.
        return None
    anchors = documents[linked_path].anchors
    fragment = unquote(parsed.fragment)
    label = anchors.get(fragment) or anchors.get(build.slug(fragment))
    file, anchor = targets[label]
    if fragment in documents[linked_path].explicit:
        anchor = fragment
    return f"{file}#{anchor}" if fragment else file


def render_section(build, document, section, lines, insertions, stop, replace_target):
    removed = set()
    expected = Counter()
    rewrites = {}
    for node in document.root.walk():
        if node.type in {"paragraph", "heading"} and node.map:
            first, last = node.map
            if id(node) in document.concept_notes:
                removed.update(range(first, last))
            elif build.DESIGN_NOTE.fullmatch(node.children[0].content.strip()):
                removed.update(range(first, last))
                if last < len(lines) and not lines[last].strip():
                    removed.add(last)
        if node.type in {"link", "image"}:
            block = node.parent
            while block.map is None:
                block = block.parent
            if section.start <= block.map[0] < stop:
                attr = "src" if node.type == "image" else "href"
                image = node.type == "image"
                uri = node.attrs[attr]
                target = replace_target(document.path, uri, image)
                if target != uri:
                    rewrites[(image, unquote(uri))] = target
                if target:
                    expected[(node.type, unquote(target), build.visible(node.children))] += 1

    def rewrite_link(match):
        image, label, uri = match.groups()
        key = bool(image), unquote(uri.removeprefix("<").removesuffix(">"))
        if key not in rewrites:
            return match[0]
        target = rewrites[key]
        return f"{image}[{label}]({target})" if target else label

    result = []
    for index in range(section.start, stop):
        if index in removed:
            continue
        for anchor in insertions.get(index, ()):
            if result and result[-1]:
                result.append("")
            result.extend([anchor_line(anchor), ""])
        line = INLINE_LINK.sub(rewrite_link, lines[index])
        if section.start > 0 and index == section.heading_line:
            line = f"# {build.heading_text(document.root.children[0]).split()[0]} · {line[3:]}"
        elif section.start > 0 and line.startswith("### "):
            line = line[1:]
        result.append(line)
    content = "\n".join(result).strip() + "\n"
    tree = build.SyntaxTreeNode(build.parser().parse(content))
    actual = Counter((node.type, unquote(node.attrs["src" if node.type == "image" else "href"]),
                      build.visible(node.children)) for node in tree.walk() if node.type in {"link", "image"})
    if expected != actual:
        raise ValueError(f"{section.file}｜Markdown 链接和插图与原稿的预期转换不一致："
                         f"缺少 {list((expected - actual).elements())}，多出 {list((actual - expected).elements())}")
    return content


def render_indexes(build, documents, targets):
    entries = ["# 条目索引", ""]
    terms = []
    for document in documents.values():
        if not document.entries:
            continue
        title = build.heading_text(document.root.children[0])
        entries.append(f"## {title}")
        chapter = None
        for entry in document.entries.values():
            if entry.chapter is not chapter:
                chapter = entry.chapter
                entries.extend(["", f"### {build.heading_text(chapter)}", ""])
            file, anchor = targets[entry.label]
            label = f"{entry.kind} {entry.number}　{entry.title}"
            entries.append(f"- [{label}]({file}#{anchor})")
        entries.append("")
        for concept in document.concepts:
            entry = concept.entry
            file, anchor = targets[entry.label]
            label = f"{title.split()[0]} · {entry.kind} {entry.number}"
            terms.append((concept.english, concept.chinese, f"[{label}]({file}#{anchor})"))
    concepts = ["# 概念索引（中英文）", ""]
    concepts.extend(f"- {english} · {chinese} · {location}"
                    for english, chinese, location in sorted(terms, key=lambda term: (term[0].casefold(), term[1])))
    return {"entry-index.md": "\n".join(entries).strip() + "\n", "concept-index.md": "\n".join(concepts) + "\n"}


def validate_links(build, chapters, assets):
    anchors = {}
    for file, text in chapters.items():
        found = [match[1] for line in text.splitlines() if (match := build.HTML_ANCHOR.fullmatch(line))]
        if len(set(found)) != len(found):
            raise ValueError(f"{file}｜存在重复的 Markdown 锚点")
        anchors[file] = set(found)
    markdown = build.parser()
    for file, text in chapters.items():
        for node in build.SyntaxTreeNode(markdown.parse(text)).walk():
            if node.type == "image":
                if unquote(node.attrs["src"]) not in assets:
                    raise ValueError(f"{file}｜找不到插图 {node.attrs['src']}")
            elif node.type == "link":
                uri = urlsplit(node.attrs["href"])
                if uri.scheme in {"https", "http", "mailto"}:
                    continue
                destination = anchors.get(unquote(uri.path) or file)
                if destination is None or uri.fragment and unquote(uri.fragment) not in destination:
                    raise ValueError(f"{file}｜找不到跳转位置 {node.attrs['href']}")


def export_book(build, source):
    documents = build.read_manuscripts(source, build.MANUSCRIPTS)
    if tuple(documents) != build.MANUSCRIPTS:
        raise ValueError("书稿目录应包含同一版合订本的五份原稿")
    tex = (source / f"{build.BOOK_TITLE}.tex").read_bytes()
    if build.Renderer(source, documents, "book").render().encode() != tex:
        raise ValueError("五份书稿重出的 TeX 与指定合订 TeX 不一致")
    pdf_name = f"{build.BOOK_TITLE}.pdf"
    pdf = (source / pdf_name).read_bytes()
    if pdf != (REFERENCE / pdf_name).read_bytes():
        raise ValueError("书稿 PDF 与技能中的合订 PDF 不一致")

    prepared = []
    targets = {}
    for book_name, document in zip(BOOK_NAMES, documents.values(), strict=True):
        sections = split_sections(document, book_name)
        lines = (source / document.path).read_text(encoding="utf-8-sig").splitlines()
        locations, insertions = place_anchors(build, document, sections, lines)
        add_table_anchors(document, book_name, insertions, lines)
        targets.update(locations)
        prepared.append((document, sections, lines, insertions))

    chapters = {}
    assets = {}

    def replace_target(path, uri, image):
        return link_target(build, source, documents, targets, assets, path, uri, image)

    for document, sections, lines, insertions in prepared:
        starts = [section.start for section in sections] + [len(lines)]
        for section, stop in zip(sections, starts[1:], strict=True):
            chapters[section.file] = render_section(build, document, section, lines,
                                                    insertions, stop, replace_target)
    chapters.update(render_indexes(build, documents, targets))
    validate_links(build, chapters, assets)
    chapters["edition.md"] = (
        "# 《学术论文写作》Markdown 分章本版本\n\n"
        "正文来自合订本的五份 Markdown 原稿。同步时由书稿排版器重出 TeX，并逐字节核对原稿目录的合订 TeX。"
        "书稿目录与本技能的合订 PDF 也逐字节核对。\n\n"
        f"- 合订 TeX SHA-256 `{sha256(tex).hexdigest()}`\n"
        f"- 合订 PDF SHA-256 `{sha256(pdf).hexdigest()}`\n"
    )
    return {**{file: chapter.encode() for file, chapter in chapters.items()}, **assets}


def synchronize(files, check):
    if OUTPUT.is_symlink():
        raise ValueError(f"分章本目录须为本地目录 {OUTPUT}")
    actual = {path.relative_to(OUTPUT).as_posix(): path for path in OUTPUT.rglob("*")
              if path.is_symlink() or not path.is_dir()}
    if extra := sorted(actual.keys() - files.keys()):
        raise ValueError(f"分章本中有本次未生成的文件：{', '.join(extra)}")
    if invalid := [file for file, path in actual.items() if path.is_symlink() or not path.is_file()]:
        raise ValueError(f"分章本产物须为常规文件：{', '.join(invalid)}")
    changed = [file for file, data in files.items() if file not in actual or actual[file].read_bytes() != data]
    if changed and check:
        raise ValueError(f"分章本缺少文件或需要更新：{', '.join(changed)}")
    if changed:
        with TemporaryDirectory(prefix=".book-sync-", dir=OUTPUT.parent) as temporary:
            staging = Path(temporary)
            for file in changed:
                path = staging / file
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(files[file])
            for file in changed:
                destination = OUTPUT / file
                destination.parent.mkdir(parents=True, exist_ok=True)
                (staging / file).replace(destination)
    print(f"已核对合订 TeX、PDF 及分章本的 {len(files)} 个文件。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="含排版器与合订 TeX、PDF 的书稿目录")
    parser.add_argument("--check", action="store_true", help="校验同版和产物内容，不写文件")
    args = parser.parse_args()
    source = args.source.resolve()
    renderer = source / "排版" / "build.py"
    if not renderer.is_file():
        raise ValueError(f"找不到书稿排版器 {renderer}")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(renderer.parent))
    import build

    synchronize(export_book(build, source), args.check)


if __name__ == "__main__":
    try:
        main()
    except (ImportError, OSError, ValueError) as error:
        sys.exit(str(error))
