<div align="center">

# AI4Math · Writing

Source-grounded workflows for mathematical paper drafting, proof-obligation
review, and submission-ready LaTeX checks.

[中文说明](README.zh-CN.md) · [Contributors](CONTRIBUTORS.md) · [Skill packages](#skill-packages) · [Installation](#installation) · [Quick start](#quick-start) · [Security model](#security-and-scope)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-6-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  If this project helps your work, please consider giving the repository a Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Writing"><img alt="GitHub stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Writing?style=social"></a>
</p>

## Changelog
- **2026-12-27** — Add bilingual task discovery, individual preview versions, dependency-aware change reports and offline checks. See the [task catalog](scripts/skill-catalog.json) and [method versions](scripts/skill-version.json).
- **2026-12-21** — Add a referee report, a response with revision checks and a printable A1 poster.

- **2026-12-10** — Add a host-independent Skill Version Check Protocol with Git Tree SHA update checks, local-change protection, research task version records, and CI validation.

## What This Repository Is

This repository is the AI4Math home for mathematical paper-writing skills. It
does not replace source evidence, proof checking, or experiment validation.
Instead, the package under `skills/` gives coding agents a structured workflow
for turning verified materials into paper text and review artifacts.

Use the root page as the public map, then open the package-local README and
`SKILL.md` before writing.

## Skill Packages

| Package | Use it for | Start here |
| --- | --- | --- |
| [research-compendium](skills/research-compendium/) | Prepare reproducible research material and verify a replay | [Euler polynomial](skills/research-compendium/README.md) |
| [math-paper-review](skills/math-paper-review/) | Assess a mathematical manuscript | [Report](skills/math-paper-review/README.md) |
| [rebuttal-writing](skills/rebuttal-writing/) | Map comments to manuscript revisions | [Reply](skills/rebuttal-writing/README.md) |
| [research-poster](skills/research-poster/) | Build and check a print poster | [A1 example](skills/research-poster/README.md) |
| [`paper-writing`](skills/paper-writing/) | Draft, revise, structure, and audit mathematical papers from supplied sources, including claim-evidence review, proof-obligation checks, notation checks, formula readability, and LaTeX preflight. | [`README`](skills/paper-writing/README.md) · [`SKILL`](skills/paper-writing/SKILL.md) |
| [`math-beamer`](skills/math-beamer/) | Build source-grounded mathematical Beamer decks, choose auditable templates, compile them, inspect layout, and maintain a slide-to-source ledger. | [`README`](skills/math-beamer/README.md) · [`SKILL`](skills/math-beamer/SKILL.md) · [`gallery`](skills/math-beamer/templates/preview-gallery.md) |

## Installation

The recommended path is AI-assisted installation: ask your coding agent to clone
or update this repository, read the Skill instructions, install the entrypoint,
and verify discovery.

```text
Please install this AI4Math Skill for me.

Repository: https://github.com/VeryMath/AI4Math-Writing.git
Branch: main
Skill paths:
- skills/research-compendium
- skills/math-paper-review
- skills/rebuttal-writing
- skills/research-poster
- skills/paper-writing
- skills/math-beamer

Steps:
1. Clone or update the repository locally.
2. Read README.md, SKILL.md, and the target Skill entrypoint.
3. If this environment supports local Skill discovery, link the directory that contains SKILL.md into the local skills directory.
4. Keep sibling support directories in place when the Skill depends on them.
5. Verify that the installed Skill is discoverable.
6. Tell me the installed path, whether a restart is needed, and give me one test prompt.
```

Manual fallback for Codex-style local discovery:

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

If your agent uses a different local Skill directory, replace `~/.codex/skills`
with that configured path.

## Quick Start

Clone the repository and open the package:

```bash
git clone https://github.com/VeryMath/AI4Math-Writing.git
cd AI4Math-Writing
```

Start with:

```text
skills/paper-writing/SKILL.md
```

For mathematical presentations, start with:

```text
skills/math-beamer/SKILL.md
```

## Repository Layout

The [router](SKILL.md) selects a package under [skills](skills/). Keep the full checkout when linking an entrypoint. The [version manifest](scripts/skill-version.json) lists source paths and shared dependencies.

## Validation

Run:

```bash
python3 -m unittest discover -s tests -v
```

For template changes, also compile the affected starter packs with the engine
declared in each `template.yaml`.

## Security and Scope

Do not commit private drafts, unpublished reviewer material, confidential
experiment logs, API keys, `.env` files, or generated caches. Public examples
and templates should be source-neutral and safe to redistribute.


## Skill Version Check Protocol

Run `python3 scripts/check_skill_version.py --batch --offline` for a local inventory. Omit
`--offline` to compare with the configured upstream once per repository. To compare two
commits locally, use `python3 scripts/check_skill_version.py --report --base HEAD^1`.
Catalog changes alone keep the selected method. Verify protocol, method and dependency
changes separately. The [project version tool](https://github.com/VeryMath/AI4Math-MathTool)
supports isolated trials, exact project selections and task-specific restoration. Preview
entries require explicit selection. Each check lists its command. The trial record stores execution evidence.

For Co-Math, run `co-math skill-source add --repo /path/to/this/checkout` in the research
project and then `co-math suggest-skills --query "your research question"`. Direct use of a
package remains independent of Co-Math.

Codex, OpenCode, and other coding agents follow the version-check instructions in `SKILL.md` and run the shared checker on first use of a Skill in each research task. No Skillshare installation, agent plugin, or native hook configuration is required. This instruction-based protocol does not guarantee host-enforced invocation; report a version check only when the checker returns a result.

Keep the full Git checkout and existing linked installation. Run `scripts/check_skill_version.py` with Python 3.10+ and Git, passing `--skill` with the absolute SKILL.md path and `--task-dir` with a task record directory outside the installed repository. Checks only fetch Git objects; updates require approval and the selected version remains fixed during a task. Copies without Git history cannot establish a source version. Add one dated changelog sentence to every root README when changing Skills; CI verifies coverage and changelog entries.
