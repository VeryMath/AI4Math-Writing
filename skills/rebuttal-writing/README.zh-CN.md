# rebuttal-writing

[English](README.md) · [执行说明](SKILL.md)

> 回复[审稿意见](../math-paper-review/examples/report.md)，修改命题 1，逐条核对回复和[修订稿](examples/revised.md)。

用 Python 标准库检查[回复表](examples/reply.json)中的 R1 和 R2 各出现一次。用原稿核查修订后的引文必须失败。数学内容仍需单独审查。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/check.py examples/reply.json examples/revised.md
```
