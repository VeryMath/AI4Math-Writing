---
name: math-paper-review
description: Write a referee report for a mathematical manuscript with located objections, independent checks, severity and concrete acceptance criteria.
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

1. Read the provided version and record title, revision and page or equation anchors. Restate the main claim with quantifiers and its shortest dependency chain. Mark any missing appendix. Keep confidential submissions local.
2. Reconstruct the highest-impact inference independently. Test scaling, endpoints and degenerate cases before assessing exposition. Check novelty against identified sources only. For empirical claims inspect controls and denominators. Mark unchecked references explicitly.
3. Separate fatal errors, repairable gaps and presentation issues. For every concern give an ID, location, claim, evidence, impact, minimum repair and a test for closure. Explain the recommendation in terms of unresolved issues. Distinguish evidence about the claim from confidence about the authors.
4. Deliver a report for authors, a separate confidential recommendation only if requested, and reproducible checks. Use [the worked review](examples/report.md) as a format reference.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
