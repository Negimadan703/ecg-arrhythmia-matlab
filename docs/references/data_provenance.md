# Data Provenance and Reproducibility

## 1. Status

The ECG record used to produce the submitted results is **not identified** in the
submitted report, presentation or code screenshot. The dataset name, record number, lead,
duration and amplitude units are therefore marked **To Be Provided (TBP)** throughout the
documentation.

| Field | Status | Value |
|---|---|---|
| Dataset / database | **TBP** | — |
| Record or patient identifier | **TBP** | — |
| Lead | **TBP** | Single lead (implied by the plots) |
| Sampling frequency | Known | **100 Hz** (plot title and code) |
| Record length | **TBP** | Last printed peak at sample 2276 |
| Amplitude units | **TBP** | Plotted range ≈ −0.2 to +0.5 |
| Annotation file | **TBP** | None submitted |
| Preprocessing cut-offs | **TBP** | Reconstructed defaults: 40 Hz LP, 0.5 Hz HP |
| Peak threshold | **TBP** | Screenshot unreadable; reconstructed default 0.1 |
| Original source file | **TBP** | No `.m`, `.mat` or `.csv` was submitted |

---

## 2. What *is* known

- The signal is a single-lead ECG sampled at 100 Hz.
- The submitted console lists 25 detected peaks between samples 40 and 2276.
- The script reports an average of **67.00 BPM**.
- The pipeline applies two filtering passes before detection (figures 1–3 of the report).
- Detection is a local-maximum rule with a fixed absolute threshold.
- Heart rate is computed as `beat_count / (N/fs/60)`.

---

## 3. What cannot be reproduced

- The exact waveform: no data file exists in the submission.
- The filter design: no code or parameter list exists.
- The threshold value: the screenshot is partially legible; OCR gives conflicting values.
- The reported 67.00 BPM cannot be re-computed without the record length `N`.

Consequently, the repository ships the reconstructed pipeline and a **synthetic** signal
for execution and testing. Synthetic outputs are always labelled and are never presented
as project results.

---

## 4. How to make the project fully reproducible

1. **Identify the record.** Add the database name, record ID, lead and license to this
   file and to report Section 5.1.
2. **Archive the signal.** Place the record in `resources/data/` (check the dataset
   license first) or document the exact download command.
3. **Record the preprocessing.** State filter type, order, cut-offs and whether
   `filter` or `filtfilt` was used.
4. **Record the detector.** State the threshold, minimum peak distance and any
   pre-processing of the detection signal.
5. **Add annotations.** Include the reference peak locations so that sensitivity and PPV
   can be computed.
6. **Re-run** `ecg_rpeak_hr` with the documented `cfg` and commit the console log to
   `testing/results/`.

---

## 5. Recommended public sources (not used here)

These are standard resources for the planned validation stage. They are **not** claims
about the original data:

- **MIT-BIH Arrhythmia Database** (PhysioNet): 48 half-hour two-lead records, 360 Hz,
  with beat annotations.
- **PTB-XL** (PhysioNet): 21,837 clinical 12-lead records, 100 Hz and 500 Hz versions,
  with diagnostic statements.
- **PhysioNet/Computing in Cardiology Challenge** datasets: varying sampling rates and
  annotation schemes.

Before publishing derived data, check the license of the source database.
