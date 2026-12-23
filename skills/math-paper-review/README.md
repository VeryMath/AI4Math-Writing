# math-paper-review

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Review Proposition 1 in [the note](examples/note.md). Check its time scaling, exhibit any obstruction and state the smallest repair.

Python and SymPy check a constant velocity gap at T=4. The claimed bound is 2 while the distance is 4. A factor √T gives equality. Read the proof in [the report](examples/report.md) before accepting the repair.

Run from this package in a full checkout.

```bash
python3 scripts/scaling.py
```
