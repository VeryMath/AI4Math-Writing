---
name: notation-and-variable-consistency
description: Use when checking mathematical paper drafts for notation drift, variable reuse, undefined symbols, inconsistent domains, index conventions, or scalar/vector/matrix ambiguity.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Notation And Variable Consistency

Maintain a symbol ledger so notation supports comprehension and does not hide
mathematical errors.

## Inputs

- Full draft or selected sections in TeX, Markdown, or plain text.
- Definitions, theorem statements, proof notes, and formula-heavy sections.
- Optional notation conventions from the target venue or research group.

## Output Contract

Return:

- Symbol ledger: symbol, first definition, type/domain, scope, dimensions, and
  where it is reused.
- Drift report: overloaded symbols, undefined symbols, renamed objects, index
  changes, and conflicting conventions.
- Patch suggestions: concrete text or TeX edits with meaning-preservation notes.

## Workflow

1. Scan definitions, theorem statements, algorithms, equations, proofs, and
   figures for symbols.
2. Record first-use locations and expected mathematical roles.
3. Compare later uses against the ledger.
4. Flag domain, dimension, index, and notation conflicts.
5. Propose minimal renaming or clarification edits.

## Review Rules

- Do not rename symbols globally without checking proof dependencies.
- Treat variable alignment as semantic, not cosmetic, when it affects indexing,
  dimensions, or object identity.
- Preserve common field conventions such as `n`, `d`, `x`, `X`, `A`, `\epsilon`,
  and `\delta` unless the draft uses them inconsistently.
