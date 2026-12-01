#!/usr/bin/env python3
"""检查指定 TeX 工作源稿里独占一行的控稿注释。"""

import argparse
import re
import sys
from pathlib import Path


PREFIX = "% 控稿 "
NOTE = re.compile(r"^[%％]+\s*控稿")
LITERAL_BEGIN = re.compile(r"^\\begin\{(verbatim\*?|[BL]?Verbatim|lstlisting|minted|comment)\}")
TEX_TOKEN = re.compile(r"\\verb\*?(?P<delimiter>[^A-Za-z\s]).*?(?P=delimiter)|\\.|%")


def note_position(line):
    if NOTE.match(line):
        return 0
    # Only the first unescaped percent starts a comment. A literal \verb may contain one.
    for token in TEX_TOKEN.finditer(line):
        if token.group() == "%":
            return token.start() if NOTE.match(line[token.start():]) else None
    return None


def check_file(path):
    errors = False
    literal_end = None
    with path.open(encoding="utf-8-sig") as source:
        for number, raw_line in enumerate(source, 1):
            line = raw_line.lstrip()
            if literal_end is not None:
                if line.startswith(literal_end):
                    literal_end = None
                continue
            literal = LITERAL_BEGIN.match(line)
            if literal:
                literal_end = r"\end{" + literal.group(1) + "}"
                if literal_end in line[literal.end():]:
                    literal_end = None
                continue
            if "控稿" not in line:
                continue
            position = note_position(line)
            if position is None:
                continue
            if position:
                reason = "请把这条控稿注释移到所设计内容旁，独占一行。"
            elif not line.startswith(PREFIX):
                reason = "请写作「% 控稿 」并在后面写本处的判断。两处空格均为半角。"
            elif not line[len(PREFIX):].strip():
                reason = "控稿注释缺少内容。"
            else:
                continue
            print(f"{path}:{number}: {reason}", file=sys.stderr)
            errors = True
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, metavar="TEX", help="本次编辑的 TeX 工作源稿")
    status = 0
    for path in parser.parse_args().files:
        try:
            if check_file(path):
                status = max(status, 1)
        except (OSError, UnicodeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            status = 2
    return status


if __name__ == "__main__":
    sys.exit(main())
