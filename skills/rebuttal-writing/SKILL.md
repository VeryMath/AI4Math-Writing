---
name: rebuttal-writing
description: Prepare a point-by-point response to reviewer comments, link replies to manuscript changes and track unresolved verification.
---

## Skill Version Check

Resolve the package symlink. Use Python 3.10+ and Git from the full checkout.
Run `python3 ../../scripts/check_skill_version.py --skill "$PWD/SKILL.md" --task-dir "$TASK_DIR"`
from the physical package directory, with TASK_DIR set to an absolute directory outside the checkout for this task.
Keep pinned sources fixed. On task_version_changed stop and report the change.
If unpinned, show local edits and upstream status before asking which version to keep.
Rerun with --pin after selection. Never overwrite edits or update automatically.
If verification is unavailable, identify the missing evidence.

## Workflow

1. Keep reviewer identities and numbering as supplied. Split compound comments into stable sub-IDs. Preserve quoted text, revision IDs and page labels. Do not send correspondence or disclose confidential files.
2. For each point independently inspect the cited passage. Choose agree, clarify, disagree or pending. Give the evidence, the exact changed passage and its current location. Disagreement needs a derivation or source. If an experiment is pending say so and narrow the claim.
3. Recheck downstream uses of a corrected statement, including abstract, figures and supplementary material. Record remaining questions separately. Return a reply letter plus a change table keyed by comment ID.
4. Use [check.py](scripts/check.py) to check unique IDs, completeness, status and exact excerpts against the revised text. The checker tests correspondence and anchors only. Review mathematical adequacy separately.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
