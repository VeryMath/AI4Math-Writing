# research-poster

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Make an A1 landscape poster of the sharp endpoint bound using the [revised note](../rebuttal-writing/examples/revised.md).

Requires pdfLaTeX with geometry, xcolor and AMS math, and Python with pypdf. [The source map](sources.md) records the proof and equality case. Choose a fresh output directory in OUT. Expect one 841 × 594 mm page with T=4. Reject a different page size or overfull box.

Run from this package in a full checkout.

```bash
python3 scripts/build.py "$OUT"
```
