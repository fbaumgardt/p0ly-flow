"""Cycle-by-cycle features for one subject x timelock (US-028).

Pure I/O shim per p0ly-flow/AGENTS.md: reads the US-008 cleaned **continuous**
recording (the signal input) and the US-017 timelock epochs, which are loaded
without preloading — they contribute their events, times, and metadata only.
``p0ly_eeg.analysis.bycycle_raw`` runs bycycle's vectorized API once over
the full ``(n_channels, n_raw_times)`` array, ``assign_cycle_conditions`` maps
each cycle midpoint onto the retained epoch windows for the configured
``group_aggregation.condition_splits`` queries, and the subject summaries /
assignment counts come from ``summarize_cycles`` and
``cycle_assignment_counts``. This script never epochs, concatenates, filters,
or computes features itself.

Outputs:
  * ``{timelock}_desc-bycycles.tsv`` : full long cycle table.
  * ``{timelock}_desc-bycycle_recording.csv`` : all cycles, per channel.
  * ``{timelock}_desc-bycycle_condition.csv`` : assigned cycles, per condition.
  * ``{timelock}_desc-bycycle_assignment.csv`` : assignment-status counts.

Note: no `from __future__ import annotations` — Snakemake's `script:` directive
prepends a preamble before this file's body, and __future__ imports must be the
first statement (flagged during US-007).
"""

import mne
from p0ly_eeg.analysis import (
    assign_cycle_conditions,
    bycycle_raw,
    cycle_assignment_counts,
    summarize_cycles,
)

p = snakemake.params
settings = p.bycycle
features = [str(feature) for feature in settings["features"]]
condition_queries = {str(name): str(query) for name, query in p.condition_queries.items()}

raw = mne.io.read_raw_fif(snakemake.input.raw, preload=True, verbose="ERROR")  # type: ignore[name-defined]
# preload=False: the epochs must not leak epoch voltage into the cycle path.
epochs = mne.read_epochs(snakemake.input.epochs, preload=False, verbose="ERROR")  # type: ignore[name-defined]

cycles = bycycle_raw(
    raw,
    subject=str(p.subject),
    f_range=(float(settings["f_range"][0]), float(settings["f_range"][1])),
    features=features,
    center_extrema=str(settings["center_extrema"]),
    burst_detection_method=str(settings["burst_detection_method"]),
    burst_detection_kwargs=settings["burst_detection_kwargs"],
)
assigned = assign_cycle_conditions(
    cycles, raw, epochs, condition_queries, timelock=str(p.timelock)
)

assigned.to_csv(snakemake.output.cycles, sep="\t", index=False)  # type: ignore[name-defined]
summarize_cycles(
    assigned, channels=raw.ch_names, features=features, scope="recording"
).to_csv(snakemake.output.recording, index=False)  # type: ignore[name-defined]
summarize_cycles(
    assigned,
    channels=raw.ch_names,
    features=features,
    scope="condition",
    conditions=list(condition_queries),
).to_csv(snakemake.output.condition, index=False)  # type: ignore[name-defined]
cycle_assignment_counts(assigned, channels=raw.ch_names).to_csv(
    snakemake.output.assignment, index=False  # type: ignore[name-defined]
)
