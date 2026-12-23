# rebuttal-writing

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Respond to the [scaling review](../math-paper-review/examples/report.md), revise Proposition 1 and check each response against [the revision](examples/revised.md).

Use the Python standard library. [The response](examples/reply.json) should cover R1 and R2 exactly once. Running against the original note must reject stale text. Independently verify the mathematics with the review example.

Run from this package in a full checkout.

```bash
python3 scripts/check.py examples/reply.json examples/revised.md
```
