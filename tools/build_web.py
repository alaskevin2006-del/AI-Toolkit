"""Rebuild the small uploadable guide from the same Markdown used by local agents."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
parts = [(root / "AGENTS.md").read_text(encoding="utf-8").strip()]
for path in sorted((root / "skills").glob("*/SKILL.md")):
    parts.append("## " + path.parent.name + "\n\n" + path.read_text(encoding="utf-8").split("---", 2)[2].strip())
parts.append((root / "tools/web.md").read_text(encoding="utf8").strip())
import json
catalog = json.loads((root / "tools/catalog.json").read_text(encoding="utf8"))
parts.append("## 工具索引\n" + "\n".join("- " + row["id"] + "：" + row["use"] + "。" + row["limit"] for row in catalog))
result = "\n\n".join(parts) + "\n"
target = root / "AI-Toolkit-Web.md"
if "--check" in sys.argv:
    raise SystemExit(0 if target.exists() and target.read_text(encoding="utf8")==result else 1)
target.write_text(result, encoding="utf8")
