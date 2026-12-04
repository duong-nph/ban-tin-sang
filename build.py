"""Bundle the daily Markdown digests into JS so index.html works when opened straight from disk.

Browsers block fetch() on file://, but <script src> still works, so every day folder
YYYY/MM/DD/*.md becomes YYYY/MM/DD/day.js, and manifest.js lists all dates (newest first).

Usage:  python build.py          rebuild everything
        python build.py --test   self-check in a temp folder
"""
import json
import sys
import tempfile
from pathlib import Path


def build(root: Path) -> list[str]:
    dates = []
    for day in sorted(root.glob("[0-9][0-9][0-9][0-9]/[0-9][0-9]/[0-9][0-9]")):
        files = sorted(day.glob("*.md"))
        if not files:
            continue
        date = "-".join(day.relative_to(root).parts)
        sections = [{"file": f.name, "md": f.read_text(encoding="utf-8")} for f in files]
        js = f"window.__newsDay({json.dumps(date)}, {json.dumps(sections, ensure_ascii=False)});\n"
        (day / "day.js").write_text(js, encoding="utf-8")
        dates.append(date)
    dates.reverse()
    (root / "manifest.js").write_text(f"window.NEWS_DATES = {json.dumps(dates)};\n", encoding="utf-8")
    return dates


def selftest() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for day, text in [("2026/12/04", "# A"), ("2026/12/05", "# Tiếng Việt")]:
            (root / day).mkdir(parents=True)
            (root / day / "01-x.md").write_text(text, encoding="utf-8")
        (root / "2026/12/06").mkdir()  # empty day folder must be skipped
        assert build(root) == ["2026-12-05", "2026-12-04"]
        js = (root / "2026/12/05/day.js").read_text(encoding="utf-8")
        assert json.loads(js[js.index("["): js.rindex("]") + 1]) == [{"file": "01-x.md", "md": "# Tiếng Việt"}]
    print("selftest ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        selftest()
    else:
        built = build(Path(__file__).resolve().parent)
        print(f"Built {len(built)} day(s); newest: {built[0] if built else '-'}")
