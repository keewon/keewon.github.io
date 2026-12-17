#!/usr/bin/env python3
"""새 글 파일을 만든다. 목록 페이지는 Jekyll 이 알아서 갱신한다.

  ./_scripts/new.py 게임 "Hollow Knight"
  ./_scripts/new.py 꿈 "하늘을 나는 꿈"
  ./_scripts/new.py 꿈                           # 꿈은 제목 생략 가능
  ./_scripts/new.py 소설 "제목" -d 2008-05-01    # 옛날 글은 날짜 지정
  ./_scripts/new.py 게임,잡담 "제목"             # 태그 여러 개
"""
import argparse
import datetime
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "writings" / "_posts"
# 오타로 태그가 늘어나지 않게 여기 있는 것만 받는다. 새 태그는 여기에 추가.
TAGS = ["게임", "책", "만화", "꿈", "소설", "시", "잡담", "NetHack"]


def slugify(title):
    title = unicodedata.normalize("NFC", title).lower()
    return re.sub(r"[\W_]+", "-", title).strip("-")


def parse_tags(text):
    tags = [t.strip() for t in unicodedata.normalize("NFC", text).split(",")]
    for tag in tags:
        if tag not in TAGS:
            raise argparse.ArgumentTypeError(f"없는 태그: {tag!r} (가능: {', '.join(TAGS)})")
    return list(dict.fromkeys(tags))


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tags", type=parse_tags, help=f"{', '.join(TAGS)} (쉼표로 여러 개)")
    parser.add_argument("title", nargs="?", help="꿈만 생략 가능")
    parser.add_argument("-d", "--date", type=datetime.date.fromisoformat,
                        default=datetime.date.today(), help="YYYY-MM-DD (기본: 오늘)")
    args = parser.parse_args()

    if args.title is None and "꿈" not in args.tags:
        parser.error("제목을 적어주세요")
    title = args.title if args.title is not None else f"{args.date} 꿈"
    slug = slugify(args.title) if args.title is not None else "dream"
    if not slug:
        parser.error("제목에 글자나 숫자가 있어야 합니다")

    lines = ["---", f"title: {json.dumps(title, ensure_ascii=False)}"]
    lines.append(f"tags: [{', '.join(args.tags)}]")
    if "게임" in args.tags:
        lines += ["platform:", "rating:"]
    lines += ["---", "", ""]

    path = POSTS / f"{args.date}-{slug}.md"
    try:
        with path.open("x", encoding="utf-8") as f:
            f.write("\n".join(lines))
    except FileExistsError:
        sys.exit(f"이미 있는 글입니다: {path.relative_to(ROOT)}")
    print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
