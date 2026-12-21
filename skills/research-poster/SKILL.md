---
name: research-poster
description: Build a one-page mathematical conference poster from verified results, with source mapping, print dimensions and a reproducible LaTeX build.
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

1. Confirm venue dimensions, orientation, content language, author approvals, figure rights and institutional marks. Use explicit page dimensions. Exclude unsupported claims, private material, placeholders and unlicensed logos.
2. Choose one main result, state assumptions beside it and reserve space for a proof idea, a concrete failure case and a limitation. For every number, theorem and figure give its source location in a companion map. For plotted data include units and uncertainty.
3. Adapt [the one-page template](poster.tex) in a new directory. Prefer vector geometry and a legible hierarchy. Compile a trusted source with shell escape disabled. Check page count, dimensions, overflow, selectable text and clipping. Distinguish automated checks from a visual print review.
4. Deliver the PDF, editable source, source map, build command and outstanding approvals. Do not submit it to a venue.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
