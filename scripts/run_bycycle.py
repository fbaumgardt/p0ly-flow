"""Equal-subject-weight cohort cycle summaries for one timelock (US-028).

Pure I/O shim per p0ly-flow/AGENTS.md: reads the cohort's per-subject summary
CSVs (rule bycycle_subject — Snakemake expands the subject set, no Python
subject loop here) and calls ``p0ly_eeg.analysis.group_cycle_summaries``
separately for the recording and condition scopes. The per-cycle tables are
deliberately **not** read: cohort aggregation must average subject summaries
with equal subject weights, never pool cycles.

Outputs (cohort-tier under ``group_analysis/{timelock}/{cohort}/``):
  * ``desc-bycycle_recording.csv`` : cohort recording-scope summaries.
  * ``desc-bycycle_condition.csv`` : cohort condition-scope summaries
    (header-only when no condition splits are configured or nothing assigned).

Note: no `from __future__ import annotations` — Snakemake's `script:` directive
prepends a preamble before this file's body, and __future__ imports must be the
first statement (flagged during US-007).
"""

import pandas as pd
from p0ly_eeg.analysis import group_cycle_summaries

features = [str(feature) for feature in snakemake.params.features]  # type: ignore[name-defined]


def _read(path: str) -> pd.DataFrame:
    """Subject/condition ids are strings (leading zeros must survive)."""
    return pd.read_csv(path, dtype={"subject": str, "channel": str, "condition": str})


group_cycle_summaries(
    pd.concat([_read(str(path)) for path in snakemake.input.subject_recordings]),  # type: ignore[name-defined]
    features=features,
    scope="recording",
).to_csv(snakemake.output.recording, index=False)  # type: ignore[name-defined]

group_cycle_summaries(
    pd.concat([_read(str(path)) for path in snakemake.input.subject_conditions]),  # type: ignore[name-defined]
    features=features,
    scope="condition",
).to_csv(snakemake.output.condition, index=False)  # type: ignore[name-defined]
