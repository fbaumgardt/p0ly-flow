---
id: ST-001
type: story
title: The DAG scaffolds, lints and resolves a locked toolchain
status: approved
parent: EP-001
depends-on: []
tests: []
fixtures: []
priority: 1
updated: 2026-11-10
---

# ST-001: The DAG scaffolds, lints and resolves a locked toolchain

## Narrative

Contributes to EP-001. Reconstructed from the scrum story `../p0ly/scrum/01_Backlog/US-006_pipeline-bootstrap.md`, this repository's slice only; library-side work belongs to the p0ly-eeg port.
Work that landed: `d088603`, `88fa370`, `e6dc234`, `6b20afd`.

## Acceptance criteria

- AC-1: Given a fresh checkout, when `uv run snakemake -n --configfile configs/test.yaml` runs, then the plan contains `rule all` and at least one real rule and exits 0.
- AC-2: When `uv run snakemake --lint` runs, then it reports zero issues.
- AC-3: The project shall declare `p0ly-eeg` as a dependency in `pyproject.toml`, resolved through `uv.lock`; no unpinned install step exists.
- AC-4: While `configs/test.yaml` extended by `configs/test-bootstrap.yaml` (all analysis
  families off) is active, the plan shall not require analysis-family rules.

## Non-goals

- Analysis rules and real-data behavior
- Container or environment provisioning beyond `uv`

## Open questions

## Progress notes

- 2026-11-10 status stays approved (not done): the validator requires listed acceptance tests for done stories, and this project's recorded decision is 'the Done command is the proof'. All child tasks are done with passing done-checks (2026-11-10). Reconciliation attempted and reverted pending /exon-tests. all child tasks done with passing done-checks. T-001, T-002, T-006, T-008, T-009 and T-010 are `done`, each with a passing `done-check:` entry in its Progress notes (Done commands re-run 2026-11-10: snakemake dry-runs exit 0, pytest 17 passed) and clean branch-review entries. This entry is a reconciliation: statuses moved to done to match the verified tree; no artifact content changed.
