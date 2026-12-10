---
name: formula-environment-and-readability
description: Use when improving mathematical formulas, displayed derivations, theorem/proof environments, equation alignment, cases blocks, long displays, or formula-to-prose readability in paper drafts.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Formula Environment And Readability

Improve displayed mathematics so formulas communicate the argument. Environment
choice is part of exposition: it should reveal structure without changing
meaning.

## Inputs

- TeX or draft text containing formulas, theorem statements, proofs, algorithms,
  or derivations.
- Optional venue class constraints and style preferences.

## Output Contract

Return:

- Formula findings: location, issue, proposed environment or rewrite, and
  meaning-risk level.
- Revised snippets for high-value displays.
- Notes where a formula requires a correctness or notation audit before rewrite.

## Workflow

1. Identify long, dense, or ambiguous displayed formulas.
2. Check whether the surrounding prose states what the formula does.
3. Choose environments by role: `equation` for a single object, `align` for
   aligned derivations, `split` for one numbered multi-line equation,
   `multline` for long expressions, and `cases` for piecewise definitions.
4. Remove brittle manual spacing and avoid `eqnarray` and raw `$$`.
5. Preserve labels, numbering intent, punctuation, and mathematical meaning.

## Review Rules

- Do not make formulas shorter by deleting assumptions, quantifiers, or terms.
- Flag a displayed formula when the prose and formula disagree.
- Prefer readability over clever compression in proof-critical derivations.
