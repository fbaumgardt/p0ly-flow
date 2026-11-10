---
id: CR-001
type: change
title: Add ST-002 AC-5 to T-002's Acceptance list
status: approved
parent: T-002
updated: 2026-11-10
---

# CR-001: Add ST-002 AC-5 to T-002's Acceptance list

## Target

T-002 (Manifest rows become planned ingestion jobs), section **Acceptance** — the "Makes pass" list (`ST-002 AC-1, AC-2, AC-3, AC-4`).

## Problem

T-002 implemented and was reviewed on ST-002 AC-5, but AC-5 was never added to the task's Acceptance list, so the task's spec does not own the criterion its code carries. Evidence:

- The EP-001 branch review (2026-11-10, T-002 Review section) flagged exactly this: "no task owns AC-5 (T-002 lists AC-1..AC-4) — add it here when fixing."
- Commit `7e49183` ("Manifest is the subject universe (ST-002 AC-5)") changed Snakefile and both configs specifically to make ST-002 AC-5 pass; the independent re-review of 2026-11-10 verified AC-5 against this task's diff and cleared the blocker.
- ST-002 AC-5 ("The subject set shall come from the manifest, not from config") is otherwise unowned: no other EP-001 task lists it.

Without this change, the ladder says no task makes ST-002 AC-5 pass, contradicting both the implementation history and the reviews.

## Proposed change

In `.exon/tasks/T-002-manifest-driven-ingestion.md`, section Acceptance, change:

    - Makes pass: ST-002 AC-1, AC-2, AC-3, AC-4

to:

    - Makes pass: ST-002 AC-1, AC-2, AC-3, AC-4, AC-5

Alternative (not recommended): file the criterion under a new task. Rejected because the work is already implemented, reviewed and marked done under T-002; a new task would misattribute it.

## Impact

- T-002 has no child artifacts; no stories, tasks, tests or fixtures descend from it (`check.mjs --subtree T-002 --all`: no descendants).
- ST-002 already lists AC-5 in its own criteria; no upstream meaning changes, no work is invalidated. The task's Done command (`uv run snakemake -n -R raw_ingestion --configfile configs/test.yaml`) is unaffected.
- The re-review finding "should-fix (spec): Acceptance omits AC-5" is resolved by applying this change.

## Decision

Approved 2026-11-10: approved
