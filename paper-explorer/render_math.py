"""Regenerate native MathML. Build-only dependency: pip install latex2mathml."""

from pathlib import Path
import json
from latex2mathml.converter import convert

here = Path(__file__).resolve().parent
script = (here / "papers.js").read_text(encoding="utf-8")
papers = json.loads(script.split("const papers = ", 1)[1].rstrip(";\n"))
equations = {
    latex: convert(latex, display="block")
    for paper in papers
    for _, latex, _ in paper["math"]
}
(here / "math.js").write_text(
    "// Generated native MathML; copy buttons preserve the LaTeX.\nconst equations = "
    + json.dumps(equations, ensure_ascii=False, indent=2)
    + ";\n",
    encoding="utf-8",
)
print(f"Rendered {len(equations)} equations")
