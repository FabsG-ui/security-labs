#!/usr/bin/env python3
"""Rebuild the lab table in README.md and labs.json from each lab's front matter.
Run from the repo root: python3 scripts/update-index.py"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
labs = []
for f in sorted((root / "labs").glob("*/README.md")):
    if f.parent.name.startswith("_"):
        continue
    m = re.match(r"---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
    if not m:
        continue
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.split("#")[0].strip() if not v.strip().startswith('"http') else v.strip()
        v = v.strip().strip('"')
        if v.startswith("["):
            v = [s.strip().strip('"') for s in v.strip("[]").split(",") if s.strip()]
        meta[k.strip()] = v
    meta["path"] = f.parent.relative_to(root).as_posix()
    labs.append(meta)

labs.sort(key=lambda x: str(x.get("date", "")), reverse=True)
(root / "labs.json").write_text(json.dumps(labs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

rows = ["| Date | Lab | Platform | Track | Skills |", "|------|-----|----------|-------|--------|"]
for l in labs:
    skills = ", ".join(l.get("skills", [])) if isinstance(l.get("skills"), list) else l.get("skills", "")
    rows.append(f"| {l.get('date','')} | [{l.get('title','')}]({l['path']}/) | {l.get('platform','')} | {l.get('track','')} | {skills} |")
readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
text = re.sub(r"(<!-- labs-index:start -->\n).*?(\n<!-- labs-index:end -->)", lambda m: m.group(1) + "\n".join(rows) + m.group(2), text, flags=re.S)
readme.write_text(text, encoding="utf-8")
print(f"Indexed {len(labs)} labs")
