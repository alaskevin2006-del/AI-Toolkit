"""Rebuild the small uploadable guide from the same Markdown used by local agents."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parts = [(root / "AGENTS.md").read_text(encoding="utf-8").strip()]
for path in sorted((root / "skills").glob("*/SKILL.md")):
    parts.append("## " + path.parent.name + "\n\n" + path.read_text(encoding="utf-8").split("---", 2)[2].strip())
(root / "AI-Toolkit-Web.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
