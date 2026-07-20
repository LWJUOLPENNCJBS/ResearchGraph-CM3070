"""Approximate chapter body word counts for draft-report.md."""
import re
from pathlib import Path

path = Path(__file__).with_name("draft-report.md")
text = path.read_text(encoding="utf-8")
text = re.split(r"\n## References\n", text)[0]
parts = re.split(r"\n(?=## \d+\. )", text)
chapters = {}
for p in parts:
    m = re.match(r"## (\d+)\. ([^(]+) \((\d+)/(\d+) words\)", p)
    if not m:
        continue
    num = m.group(1)
    title = m.group(2).strip()
    claimed = int(m.group(3))
    maxw = int(m.group(4))
    body = p.split("\n", 1)[1] if "\n" in p else ""
    lines = []
    for line in body.splitlines():
        if re.match(r"^\*Figure \d+", line):
            continue
        if line.strip().startswith("!["):
            continue
        lines.append(line)
    body2 = "\n".join(lines)
    body_no_code = re.sub(r"```.*?```", " ", body2, flags=re.S)
    # also strip markdown tables pipes somewhat - still count words in cells
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'-]*", body_no_code)
    chapters[num] = {
        "title": title,
        "claimed": claimed,
        "max": maxw,
        "words": len(words),
    }

total = sum(c["words"] for c in chapters.values())
print("Chapter word counts (body prose; excl. figure captions & code blocks; excl. References)")
print("-" * 60)
for k, v in sorted(chapters.items(), key=lambda x: int(x[0])):
    status = "OK" if v["words"] <= v["max"] else "OVER"
    print(f"Ch{k} {v['title']}: {v['words']} / {v['max']} (heading {v['claimed']}) [{status}]")
print("-" * 60)
print(f"TOTAL BODY: {total} (target 8500-9200, hard max 9500)")
