---
id: ST-010
type: story
title: Ingested recordings are persisted as .fif.gz
status: approved
parent: EP-001
depends-on: []
tests: []
fixtures: []
priority: 4
updated: 2026-11-10
---

# ST-010: Ingested recordings are persisted as .fif.gz

## Narrative

Contributes to EP-001. Reconstructed from the scrum story `../p0ly/scrum/01_Backlog/US-018_ingestion-fifgz-retrofit.md`, this repository's slice only; library-side work belongs to the p0ly-eeg port.

Reconstructed from the vault story; the retrofit is not separately tagged in flow commits.

## Acceptance criteria

- AC-1: Ingestion output shall be a `.fif.gz` recording under the derivatives tree.
- AC-2: Preprocessing shall read `.fif.gz` and need no BrainVision reader of its own.
- AC-3: Both the dry-run and `--lint` shall pass with this layout.

## Non-goals

- Changing the raw input format
- Compression tuning

## Open questions

## Progress notes

- 2026-11-10 status stays approved (not done): the validator requires listed acceptance tests for done stories, and this project's recorded decision is 'the Done command is the proof'. All child tasks are done with passing done-checks (2026-11-10). Reconciliation attempted and reverted pending /exon-tests. all child tasks done with passing done-checks. T-001, T-002, T-006, T-008, T-009 and T-010 are `done`, each with a passing `done-check:` entry in its Progress notes (Done commands re-run 2026-11-10: snakemake dry-runs exit 0, pytest 17 passed) and clean branch-review entries. This entry is a reconciliation: statuses moved to done to match the verified tree; no artifact content changed.
