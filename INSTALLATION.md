# Installation and Execution Guide

This guide covers everything needed to run the ECG R-peak / heart-rate pipeline on a
clean machine. The project is **MATLAB-only**; no compiler, Arduino IDE, Python
environment or external service is required.

---

## 1. Software prerequisites

| Requirement | Minimum | Recommended / tested | Notes |
|---|---|---|---|
| Operating system | Windows 10, Ubuntu 20.04, macOS 11 | Windows 11 | Any OS supported by your MATLAB release |
| MATLAB | R2020a | **R2025b (tested)** | `readmatrix` needs R2019a; `exportgraphics` needs R2020a |
| Signal Processing Toolbox | Required | Current | Provides `designfilt` and `filtfilt` |
| Disk space | ~50 MB | — | Excluding MATLAB itself |
| RAM | 4 GB | 8 GB | Records are small; RAM is not a constraint |

Check the installed toolbox:

```matlab
ver('signal')
```

If the command returns nothing, install **Signal Processing Toolbox** from the MATLAB
Add-Ons explorer.

No other MATLAB toolboxes are used. The pipeline does **not** require the Wavelet
Toolbox, Deep Learning Toolbox, or Statistics and Machine Learning Toolbox.

---

## 2. Get the project

### Option A — clone with Git

```bash
git clone https://github.com/<your-username>/ecg-arrhythmia-matlab.git
cd ecg-arrhythmia-matlab
```

### Option B — download the ZIP

Download the repository ZIP, extract it, and open the extracted folder. Do not run the
code from inside the ZIP archive.

---

## 3. Open the project in MATLAB

```matlab
cd('C:\path\to\ecg-arrhythmia-matlab')
addpath(genpath('software'))
```

`addpath(genpath('software'))` makes `run_demo` and every function in `software/src`
available. To keep the path between sessions:

```matlab
savepath
```

---

## 4. Run the built-in demo

```matlab
cd software
run_demo
```

Expected console output (values depend on the synthetic signal, not on project data):

```text
[Warning: No ECG file supplied. Running on a synthetic demo signal.
These results are NOT the project results. See README.md.]

--- Results ---
Signal source      : SYNTHETIC demo signal (no data file supplied)
Sampling frequency : 100 Hz
Samples            : 2500 (25.00 s)
R-peaks detected   : 27
Mean RR interval   : 0.932 s (min 0.880, max 0.990)
HR = 60/mean(RR)   : 64.41 bpm
HR = beats/window  : 64.80 bpm  [submitted formula]
Rhythm             : NORMAL RANGE (60-100 bpm)
--------------------
```

A three-panel figure opens: raw signal, filtered signal with peaks, and the RR series.

> These numbers come from the built-in synthetic generator. They are **not** the results
> reported in the project report.

---

## 5. Analyse your own ECG record

### 5.1 Accepted data formats

| Format | Requirement |
|---|---|
| `.mat` | Must contain a variable named `sig`, `ecg`, `ECG` or `signal` (first match used) |
| `.csv` | Numeric matrix, **first column = ECG amplitude**, no header row |
| `.txt` / `.dat` | Same as CSV (whitespace or comma separated) |

The sampling frequency is **not** read from the file. Set it explicitly with
`SamplingFrequency`; the project used **100 Hz**.

### 5.2 Amplitude units

Any consistent unit works (mV, ADC counts, normalised). The default detector uses an
**absolute** threshold, so the value of `Threshold` must match the amplitude scale of
your record. For a record in millivolts with R-peaks around 1 mV, start with
`Threshold = 0.1`.

### 5.3 Run

```matlab
addpath('software/src');

% Default configuration (fs = 100 Hz, threshold = 0.1)
results = ecg_rpeak_hr('data/record.csv');

% With explicit settings
cfg = struct( ...
    'SamplingFrequency', 100, ...
    'Threshold',         0.10, ...
    'MinPeakDistance',   0.20, ...
    'MakePlots',         true, ...
    'SaveFigures',       true, ...
    'OutputDir',         'output', ...
    'VerbosePeaks',      false);
results = ecg_rpeak_hr('data/record.mat', cfg);
```

`results` contains:

| Field | Meaning |
|---|---|
| `signal`, `filtered`, `pass1` | Raw, fully filtered, and first-stage signals |
| `peakIdx`, `peakVal` | R-peak sample indices and amplitudes |
| `rr` | RR intervals (s) |
| `meanRR`, `minRR`, `maxRR` | RR statistics (s) |
| `hrFromRR` | `60 / meanRR` (bpm) |
| `hrFromCount` | `numPeaks / duration × 60` (bpm) — the submitted formula |
| `rhythm` | Bradycardia / normal / tachycardia label |
| `numPeaks`, `durationSec`, `fs` | Summary values |
| `config` | Effective configuration |

### 5.4 Configuration reference

| Field | Default | Description |
|---|---|---|
| `SamplingFrequency` | `100` | Sampling rate in Hz (must match the record) |
| `LowpassHz` | `40` | Low-pass cut-off |
| `HighpassHz` | `0.5` | High-pass cut-off |
| `FilterOrder` | `2` | Butterworth order per stage |
| `Threshold` | `0.1` | Fixed absolute R-peak threshold |
| `MinPeakDistance` | `0` | Refractory period in seconds; `0` = original behaviour |
| `Signal` | `[]` | Supply a vector directly instead of a file |
| `DemoDuration` | `25` | Synthetic demo length (s) |
| `MakePlots` | `true` | Draw the analysis figure |
| `SaveFigures` | `false` | Write `ecg_analysis.png` |
| `OutputDir` | `software/src/output` | Figure destination |
| `VerbosePeaks` | `false` | Print one line per peak (the submitted console style) |
| `Quiet` | `false` | Suppress the results block |

> **Reconstruction note.** The filter cut-offs, the exact threshold and the full
> original script are not recoverable from the submitted screenshots. The defaults above
> are documented reconstructions; see report Appendix B and
> [`docs/references/data_provenance.md`](references/data_provenance.md).

---

## 6. Run the automated tests

```matlab
cd testing
test_rpeak_detection
```

Expected:

```text
=== ECG R-peak pipeline tests ===
[PASS] peak count matches ground truth            expected 27, detected 27
[PASS] peak localisation within +/- 2 samples     max error = 1 sample(s)
[PASS] heart rate from mean RR                    64.41 bpm (expected 64.52)
[PASS] RR/HR arithmetic                           meanRR=1.000 s, HR_RR=60.0, HR_count=60.0
[PASS] high threshold yields no peaks             detected 0
--------------------------------
TOTAL: 5 passed, 0 failed
```

The tests exit with an error if any assertion fails, so they can be used in CI.

---

## 7. Rebuild the documentation (optional)

Only needed if you edit the report or diagrams.

| Task | Requirement | Command |
|---|---|---|
| Regenerate diagrams | Python 3.9+, `matplotlib`, `numpy` | `python tools/make_diagrams.py` |
| Rebuild report DOCX/PDF | Python 3.9+, `python-docx`, Microsoft Word | `python tools/build_report.py` |

The report builder uses Word's COM automation on Windows to export the PDF. Without
Word, edit `PROJECT_REPORT.docx` and export the PDF manually.

---

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Undefined function 'designfilt'` | Signal Processing Toolbox missing | Install the toolbox (`ver('signal')`) |
| `Undefined function 'ecg_rpeak_hr'` | `src` folder not on the path | `addpath('software/src')` |
| `ecg_rpeak_hr:noSignalVariable` | `.mat` file has a different variable name | Rename the variable to `sig`, or pass the vector via `cfg.Signal` |
| `ecg_rpeak_hr:emptyFile` | CSV has only text or a header row | Remove the header; first column must be numeric ECG samples |
| `ecg_rpeak_hr:tooShort` | Fewer than 10 samples | Check that the file contains the signal, not metadata |
| Zero peaks detected | Threshold above the signal amplitude | Lower `Threshold` (e.g. `0.01`) or normalise the signal |
| Too many peaks | Threshold too low, or noise/T waves above threshold | Raise `Threshold`; set `MinPeakDistance = 0.2` |
| BPM off by a factor | `SamplingFrequency` does not match the record | Set the correct `fs` in `cfg` |
| `filtfilt` error about signal length | Record shorter than the filter padding | Use a longer segment or lower `FilterOrder` |
| Figure does not open | MATLAB running with `-nodisplay` / `-batch` | Set `MakePlots = false` or use `SaveFigures = true` |
| Permission denied when saving | Folder is read-only or cloud-synced | Set `OutputDir` to a local writable folder |

If the troubleshooting table does not resolve the issue, open a GitHub issue with the
MATLAB release, the command used, and the full error text.
