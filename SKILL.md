---
name: ai4math-writing
description: Route AI4Math mathematical writing and presentation tasks to the bundled skill packages.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# AI4Math Writing

Use this repository as a routing layer for source-grounded mathematical paper
writing workflows.

## Packages

- [research-compendium](skills/research-compendium/SKILL.md) for portable inputs, replay commands, evidence and distribution limits.

- [math-paper-review](skills/math-paper-review/SKILL.md) for a referee report with reproducible objections.
- [rebuttal-writing](skills/rebuttal-writing/SKILL.md) for author replies and revision checks.
- [research-poster](skills/research-poster/SKILL.md) for a one-page conference poster with source mapping.

- `skills/paper-writing/`: draft, revise, structure, and audit mathematical
  paper text from provided notes, proofs, experiment logs, references, and
  reviewer feedback. Read `SKILL.md` and `README.md` before use.
- `skills/math-beamer/`: build source-grounded mathematical presentations,
  select a reviewed starter pack, compile it, inspect layout, and maintain a
  slide-to-source ledger.

Prefer package-local instructions over this router when running a concrete
workflow.
