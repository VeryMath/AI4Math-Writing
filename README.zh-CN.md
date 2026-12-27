<div align="center">

# AI4Math · 写作

面向数学论文起草、证明义务审查与 LaTeX 投稿就绪检查的来源证据驱动工作流。

[English](README.md) · [贡献者](CONTRIBUTORS.md) · [技能包](#技能包) · [安装](#安装) · [快速开始](#快速开始) · [安全边界](#安全边界)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-6-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  如果这个项目对你有帮助，欢迎为仓库点 Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Writing"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Writing?style=social"></a>
</p>

## 更新记录
- **2026-12-27** — 增加双语任务检索、独立预览版本、依赖变化报告和离线检查，详见[任务目录](scripts/skill-catalog.json)和[方法版本](scripts/skill-version.json)。
- **2026-12-21** — 新增审稿、逐条回复与 A1 学术海报示例。

- **2026-12-10** — 增加统一的 Skill 版本检查规范，基于 Git Tree SHA 检查更新，保护本地修改并记录科研任务版本，提供 CI 验证。

## 这个仓库是什么

这个仓库是 AI4Math 论文写作方向的技能入口。它不替代来源证据、证明检查或实验验证；它提供的是一个让 coding agent 基于已给材料起草、修改和审查数学论文文本的结构化 workflow。

根 README 负责说明地图；真正执行任务时，请进入 `skills/paper-writing/` 并阅读包内 README 和 `SKILL.md`。

## 技能包

| 包 | 适用任务 | 入口 |
| --- | --- | --- |
| [research-compendium](skills/research-compendium/) | 整理研究复现包，核对复算结果和分享限制 | [Euler 多项式](skills/research-compendium/README.zh-CN.md) |
| [math-paper-review](skills/math-paper-review/) | 评审数学稿件 | [审稿报告](skills/math-paper-review/README.zh-CN.md) |
| [rebuttal-writing](skills/rebuttal-writing/) | 核对审稿意见、作者回复与稿件修改 | [回复示例](skills/rebuttal-writing/README.zh-CN.md) |
| [research-poster](skills/research-poster/) | 生成学术海报并核对印刷尺寸 | [A1 示例](skills/research-poster/README.zh-CN.md) |
| [`paper-writing`](skills/paper-writing/) | 基于已提供来源起草、修改、组织和审查数学论文，包括 claim-evidence 审查、证明义务检查、符号一致性、公式可读性和 LaTeX 投稿预检。 | [`README`](skills/paper-writing/README.md) · [`SKILL`](skills/paper-writing/SKILL.md) |
| [`math-beamer`](skills/math-beamer/) | 生成来源可追溯的数学 Beamer，选择可审计模板，编译并检查版式，维护 slide-to-source ledger。 | [`README`](skills/math-beamer/README.zh-CN.md) · [`SKILL`](skills/math-beamer/SKILL.md) · [`预览`](skills/math-beamer/templates/preview-gallery.md) |

## 安装

推荐方式是 AI 自动安装：让你的 coding agent 自己 clone 或更新仓库、读取 Skill 说明、安装入口并验证 discovery。

```text
请帮我安装这个 AI4Math Skill。

仓库：https://github.com/VeryMath/AI4Math-Writing.git
分支：main
Skill 路径：
- skills/research-compendium
- skills/math-paper-review
- skills/rebuttal-writing
- skills/research-poster
- skills/paper-writing
- skills/math-beamer

请执行：
1. 本地 clone 或更新仓库。
2. 读取 README.md、SKILL.md 以及目标 Skill 入口。
3. 如果当前环境支持本地 Skill discovery，把包含 SKILL.md 的目录链接到本地 skills 目录。
4. 如果 Skill 依赖相邻支持目录，请保留这些 sibling 目录。
5. 验证安装后的 Skill 是否可被发现。
6. 告诉我安装路径、是否需要重启 agent，并给我一个测试 prompt。
```

Codex 风格本地 discovery 的手工 fallback：

```bash
git clone https://github.com/VeryMath/AI4Math-Writing.git
cd AI4Math-Writing
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/research-compendium" ~/.codex/skills/research-compendium
ln -s "$PWD/skills/math-paper-review" ~/.codex/skills/math-paper-review
ln -s "$PWD/skills/rebuttal-writing" ~/.codex/skills/rebuttal-writing
ln -s "$PWD/skills/research-poster" ~/.codex/skills/research-poster
ln -s "$PWD/skills/paper-writing" ~/.codex/skills/paper-writing
ln -s "$PWD/skills/math-beamer" ~/.codex/skills/math-beamer
```

如果你的 agent 使用别的本地 Skill 目录，把 `~/.codex/skills` 替换成对应配置路径。

## 快速开始

克隆仓库并打开技能包：

```bash
git clone https://github.com/VeryMath/AI4Math-Writing.git
cd AI4Math-Writing
```

从这里开始：

```text
skills/paper-writing/SKILL.md
```

数学报告从这里开始：

```text
skills/math-beamer/SKILL.md
```

## 仓库结构

[仓库入口](SKILL.md)按任务选择[技能包](skills/)。链接入口时保留完整仓库，在[版本清单](scripts/skill-version.json)中查看源文件和共享依赖。

## 验证

运行：

```bash
python3 -m unittest discover -s tests -v
```

修改模板时，还要使用各 `template.yaml` 声明的引擎编译受影响的 starter packs。

## 安全边界

不要提交私有草稿、未公开审稿材料、保密实验日志、API key、`.env` 文件或生成缓存。公开示例和模板应保持来源中性，并确认可以再分发。


## Skill 版本检查规范

运行 `python3 scripts/check_skill_version.py --batch --offline` 查看本地版本。去掉 `--offline` 后，每个仓库只查询一次上游。
用 `python3 scripts/check_skill_version.py --report --base HEAD^1` 比较本地提交。仅修改目录时沿用原方法。检查程序、方法和依赖发生变更时分别核对。
[项目版本工具](https://github.com/VeryMath/AI4Math-MathTool)支持独立试用、项目版本固定和任务恢复。预览版需要明确选择。清单中的检查指令与运行结果分别记录。

使用 Co-Math 时，可在研究项目中运行 `co-math skill-source add --repo /path/to/this/checkout` 登记当前仓库，再用 `co-math suggest-skills --query "研究问题"` 查找方法。单个 Skill 也可独立使用。

Codex、OpenCode 及其他 Coding Agent 统一按照 `SKILL.md` 中的版本检查指令，在科研任务首次使用对应 Skill 时运行公共检查程序。无需安装 Skillshare、Agent 插件或配置原生 Hook。该规范依赖 Agent 执行指令，无法保证宿主强制触发检查；应以检查程序的返回结果为准。

保留完整 Git 仓库及原有链接安装方式。使用 Python 3.10+ 和 Git 运行 `scripts/check_skill_version.py`，传入 `--skill` 指定的绝对 SKILL.md 路径和 `--task-dir` 指定的任务记录目录（位于安装仓库之外）。检查仅获取 Git 对象，更新须经用户批准；任务期间固定版本。无 Git 历史的独立副本无法确认来源版本。修改 Skill 时在各根 README 增加日期和一句说明，CI 检查覆盖情况及更新记录。
