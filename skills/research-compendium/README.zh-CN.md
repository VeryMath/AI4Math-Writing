# 研究成果复现包

[English](README.md) · [Agent 使用说明](SKILL.md) · [清单格式](references/manifest.md)

> 请把 n²+n+41 在整数 n=0,…,40 中首次出现合数的核验材料整理好，供另一位研究者独立复算。

[示例目录](examples/euler)包含[清单](examples/euler/manifest.json)、[精确输入](examples/euler/input.json)、[复算程序](examples/euler/replay.py)和[许可证](examples/euler/LICENSE)。接收人只需取得该目录，在其中运行 `python3 -I replay.py`。程序使用 Python 3.10+ 标准库，没有私人输入、网络依赖或随机选择。

| 结论编号 | 证据与核验方法 |
| --- | --- |
| first | 对每个值试除至其平方根的整数部分。下标 0 至 39 对应 40 个素数，首个合数出现在下标 40。 |
| factor | 下标 40 对应的值为 1681，即 41²。大于 1 的最小因子为 41。 |

在 Skill 目录运行以下命令。第一条检查文件清单，第二条单独运行已审阅的算例，并把输出的 JSON 交给检查器。所有容差均为零。

```bash
python3 scripts/audit.py examples/euler/manifest.json
python3 -I examples/euler/replay.py | python3 scripts/audit.py examples/euler/manifest.json --result -
```

预期先看到 `files_checked`，再看到 `supplied_results_match`。后者仅说明提供的数值符合要求。缺少原始输入或声明了受限材料时，程序返回 `restricted` 并以非零状态退出。有限范围的计算不足以说明素数密度，也无法证明另一台设备已经复算成功。
