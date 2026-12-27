---
name: research-compendium
description: Package reviewed research for a local handoff or reproducibility supplement. Map claims to portable inputs, provenance, exact versions, replay instructions, acceptance tolerances and explicit access limits.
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

1. Freeze the reviewed statements and source revisions. For each claim locate the smallest sufficient inputs, code, proof or run artifacts, toolchain and acceptance rule. Preserve dependencies and failed cases needed to interpret the result. Mark unreviewed claims separately.
2. Assemble a new local directory from an explicit list of redistributable files. Check licenses, attribution, private paths, logs, data permissions, embedded metadata and credentials. Record a reason and authorized acquisition route for withheld material without copying sensitive content. An unavailable required input makes that result restricted. A local package gives no permission to publish.
3. Give relative paths, source revisions and file digests. Record interpreter and library versions, solver or hardware constraints, seeds and nondeterminism. Specify a working directory, dependencies, one replay command per result and exact outputs or metric tolerances chosen before replay. For multiple independent runs keep separate manifests and a claim index.
4. For numeric bundles use [the manifest guide](references/manifest.md) and [read-only auditor](scripts/audit.py). For a proof, preserve the formal statement, definitions, dependencies, proof checker and expected judgment or an exact human review route. Do not convert a proof to a scalar success flag.
5. Review supplied code before executing it. Run only authorized commands from a clean copy without the original checkout, cached outputs or hidden state. Record the observed environment, exit status, per-claim differences and remaining blockers. A file check, matching supplied output, clean local replay and independent reproduction are separate observations.
6. Deliver the local bundle, claim map, replay log or specific restrictions and an explicit list of what cannot be reproduced. Never infer an independent reproduction from the author's own rerun.

Use the [English example](README.md) or [中文示例](README.zh-CN.md) for a complete integer computation.
