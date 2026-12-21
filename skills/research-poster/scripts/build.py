import argparse
from pathlib import Path
import subprocess

from pypdf import PdfReader


def build(source, output):
    output.mkdir(parents=True, exist_ok=False)
    subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                    "-halt-on-error", f"-output-directory={output}", source.name],
                   cwd=source.parent, check=True, timeout=120)
    log = (output / source.with_suffix(".log").name).read_text(encoding="latin-1")
    if "Overfull" in log or "Missing character" in log:
        raise ValueError("Inspect overflow or missing glyphs in the TeX log")
    pdf = output / source.with_suffix(".pdf").name
    page, = PdfReader(pdf).pages
    box = page.mediabox
    size = [float(dim)*25.4/72 for dim in (box.width, box.height)]
    if any(abs(actual - goal) > 0.1 for actual, goal in zip(size, (841, 594))):
        raise ValueError(size)
    if not page.extract_text().strip():
        raise ValueError("Missing selectable text")
    print(pdf, size)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("output", type=Path)
    cli.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1]/"poster.tex")
    args = cli.parse_args()
    build(args.source.resolve(strict=True), args.output.resolve())
