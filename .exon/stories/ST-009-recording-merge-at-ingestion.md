---
id: ST-009
type: story
title: Segments of one recording merge at ingestion
status: approved
parent: EP-001
depends-on: []
tests: []
fixtures: []
priority: 3
updated: 2026-11-10
---

# ST-009: Segments of one recording merge at ingestion

## Narrative

Contributes to EP-001. Reconstructed from the scrum story `../p0ly/scrum/01_Backlog/US-009_recording-merge.md`, this repository's slice only; library-side work belongs to the p0ly-eeg port.

Reconstructed from the vault story; the flow commits do not tag it, so the slice is the ingestion hook only.

## Acceptance criteria

- AC-1: Given several BrainVision segments for one subject and session, when the DAG is planned, then one ingestion job covers them and produces one recording.
- AC-2: Preprocessing shall receive the merged recording as its only input for that subject and session.
- AC-3: Merging shall be a library call; the rule script passes segments and writes the result.

## Non-goals

- Cross-session merging
- Reordering segments by content

## Open questions

## Progress notes

- 2026-11-10 status stays approved (not done): the validator requires listed acceptance tests for done stories, and this project's recorded decision is 'the Done command is the proof'. All child tasks are done with passing done-checks (2026-11-10). Reconciliation attempted and reverted pending /exon-tests. all child tasks done with passing done-checks. T-001, T-002, T-006, T-008, T-009 and T-010 are `done`, each with a passing `done-check:` entry in its Progress notes (Done commands re-run 2026-11-10: snakemake dry-runs exit 0, pytest 17 passed) and clean branch-review entries. This entry is a reconciliation: statuses moved to done to match the verified tree; no artifact content changed.
