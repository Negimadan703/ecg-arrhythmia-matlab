# Arrhythmia Detection and Classification using ECG with Machine Learning (MATLAB)

> **Academic mini project — Semester IV, B.Tech Electronics & Communication Engineering, Graphic Era (Deemed to be University), Dehradun, 2025–26.**

![MATLAB](https://img.shields.io/badge/MATLAB-R2020a%2B-orange)
![License](https://img.shields.io/badge/license-MIT-blue)
![Status](https://img.shields.io/badge/status-academic%20project-lightgrey)

A MATLAB pipeline that preprocesses a single-lead ECG record, detects R-peaks with a
local-maximum detector, computes RR intervals and estimates heart rate in beats per
minute (BPM).

---

## Scope and title

The project title is the title of the original university submission. The submitted
implementation covers **preprocessing, R-peak detection, RR-interval calculation and
heart-rate estimation**. Machine-learning classification of arrhythmias is **not
implemented**; it is documented as future work (see [Roadmap](#roadmap)). Every result
in this repository is limited to the four implemented stages.

---

## At a glance

| Item | Value |
|---|---|
| Signal | Single-lead ECG, **100 Hz** sampling rate |
| Preprocessing | Two-pass Butterworth filtering (low-pass and high-pass), zero-phase `filtfilt` |
| R-peak detector | Local maximum + fixed absolute amplitude threshold |
| Outputs | Annotated ECG, detected R-peaks, RR intervals, BPM, rhythm label |
| Record used in the submitted run | **To Be Provided (TBP)** — dataset and record number were not recorded |
| Reported result | **25 R-peaks**, first at sample 40, last at sample 2276, **67.00 BPM** |
| Classification / ML | **Not implemented** (future work) |
| Hardware | None — software-only project |

---

## Features

| Status | Feature |
|---|---|
| :white_check_mark: Implemented | Loads `.mat`, `.csv` and `.txt` records; first column used as the lead |
| :white_check_mark: Implemented | Two-stage preprocessing (high-frequency noise + baseline drift removal) |
| :white_check_mark: Implemented | R-peak detection using a local-maximum rule and an absolute threshold |
| :white_check_mark: Implemented | RR-interval series, mean RR, minimum/maximum RR |
| :white_check_mark: Implemented | Heart rate from mean RR and from beat count over the record window |
| :white_check_mark: Implemented | Rhythm label (bradycardia / normal / tachycardia) from the count-based BPM |
| :white_check_mark: Implemented | Three-panel analysis figure and PNG export |
| :white_check_mark: Implemented | Reproducible synthetic test signal and automated regression tests |
| :construction: Planned | Adaptive threshold, refractory period, Pan–Tompkins–style QRS detection |
| :construction: Planned | RR/HRV feature extraction and a trained classifier (SVM / k-NN / ensemble) |
| :construction: Planned | Validation against annotated public databases (Se, PPV, F1, confusion matrix) |
| :construction: Planned | Real-time acquisition and IoT/telemonitoring integration |

---

## Project architecture

![System architecture](docs/diagrams/system_architecture.png)

The full processing flow is documented in
[`docs/diagrams/processing_pipeline.png`](docs/diagrams/processing_pipeline.png) and in
[Section 6 of the report](PROJECT_REPORT.md#6-system-architecture).

---

## Repository structure

```text
ecg-arrhythmia-matlab/
├── README.md
├── LICENSE
├── CITATION.cff
├── .gitignore
├── PROJECT_REPORT.md
├── PROJECT_REPORT.pdf
├── PROJECT_REPORT.docx
├── INSTALLATION.md
├── docs/
│   ├── diagrams/                 # architecture, flowchart, ECG schematic
│   ├── references/               # annotated references and data provenance
│   └── GITHUB_CHECKLIST.md
├── images/                       # figures from the submitted report + console output
├── software/
│   ├── run_demo.m
│   └── src/
│       ├── ecg_rpeak_hr.m        # main pipeline
│       ├── detect_rpeaks.m       # local-maximum detector
│       ├── compute_hr.m          # RR / BPM calculations
│       └── make_synthetic_ecg.m  # reproducible demo/test signal
├── testing/
│   ├── test_rpeak_detection.m
│   ├── TESTING.md
│   └── results/                  # captured test log and demo figure
├── resources/
│   └── original_submission/      # submitted Word/PDF/PPT files (archival)
└── tools/
    ├── make_diagrams.py          # regenerates the diagrams
    └── build_report.py           # rebuilds PROJECT_REPORT.docx / .pdf
```

No `hardware/` or BOM files are included: the project contains no electronic hardware,
PCB, CAD or component list. See [Hardware](#hardware) below.

---

## Technologies used

| Layer | Technology |
|---|---|
| Language / environment | MATLAB (tested on **R2025b**; R2020a or newer recommended) |
| Signal processing | Signal Processing Toolbox (`designfilt`, `filtfilt`) |
| Visualisation | MATLAB graphics, `exportgraphics` |
| Data input | `load`, `readmatrix` |
| Documentation | Markdown, Microsoft Word (PDF export), Python diagram generator |
| Version control | Git / GitHub |

No Python, C/C++, Arduino or embedded toolchain is used by the project itself. The
Python script in `tools/` only regenerates documentation figures.

---

## Getting started

### Prerequisites

- MATLAB R2020a or newer
- Signal Processing Toolbox

### Run the demo

```matlab
cd software
run_demo
```

The demo uses a synthetic ECG because the original record is unavailable. The console
explicitly warns that these are **not** project results.

### Analyse a record

```matlab
addpath('software/src');
results = ecg_rpeak_hr('C:\data\record100.csv');
```

or, with configuration overrides:

```matlab
cfg = struct( ...
    'SamplingFrequency', 100, ...
    'Threshold',         0.10, ...
    'MinPeakDistance',   0.20, ...   % optional refractory period, seconds
    'MakePlots',         true, ...
    'SaveFigures',       true, ...
    'OutputDir',         'output');
results = ecg_rpeak_hr('record.mat', cfg);
```

Detailed setup, data formats and troubleshooting: **[INSTALLATION.md](INSTALLATION.md)**.

### Run the tests

```matlab
cd testing
test_rpeak_detection
```

Expected result: `TOTAL: 5 passed, 0 failed`. See **[testing/TESTING.md](testing/TESTING.md)**.

---

## Results

The figures below are the original figures from the submitted report.

| Original ECG | After pass 1 (low-pass) | After pass 2 (high-pass) |
|---|---|---|
| ![Original ECG](images/01_original_ecg.png) | ![Pass 1](images/02_filtered_pass1.png) | ![Pass 2](images/03_filtered_pass2.png) |

![Detected R-peaks](images/05_detected_peaks_final.png)

*Figure: detected R-peaks on the filtered record (cropped from the submitted MATLAB
desktop screenshot).*

| Metric | Reported value |
|---|---|
| Sampling rate | 100 Hz |
| R-peaks detected | 25 |
| First / last peak | sample 40 / sample 2276 |
| Average heart rate (submitted formula) | 67.00 BPM |
| Mean RR interval (derived from the printed peak positions) | ≈ 0.934 s |
| Heart rate from mean RR (derived) | ≈ 64.2 BPM |
| Quantitative accuracy vs. annotations | **To Be Provided** — no ground truth was recorded |

> The two heart-rate values differ because the submitted formula counts beats over the
> whole record window, while `60/mean(RR)` averages the intervals between detected
> peaks. Both are reported by the current code; see report Section 11.5.

---

## Data availability

The source ECG record, dataset name and record number were **not recorded** in the
submitted materials. They are marked **To Be Provided** throughout the documentation.
To reproduce the pipeline with a public record, see
[`docs/references/data_provenance.md`](docs/references/data_provenance.md).

The repository ships a clearly labelled **synthetic** ECG generator so that the code can
be executed and tested without the missing record. It must not be used as a substitute
for the project data.

---

## Limitations

- Fixed absolute threshold: not adaptive to patient, lead or gain changes.
- No minimum peak distance or refractory period by default (optional parameter exists).
- No derivative/squaring/integration stage; T waves and baseline excursions can cause
  false detections on noisier records.
- No machine-learning classification, despite the project title.
- No validation against expert annotations; sensitivity, PPV and F1 are unavailable.
- Tested only on the (unavailable) original record and on synthetic data.

A complete engineering review is in
[PROJECT_REPORT.md, Section 13](PROJECT_REPORT.md#13-limitations).

---

## Roadmap

1. **Data** — identify and cite the original record; add one annotated public record.
2. **Detection** — adaptive threshold, 200 ms refractory period, Pan–Tompkins pipeline.
3. **Validation** — annotate peaks, report TP/FP/FN, sensitivity, PPV, F1.
4. **Features** — RR statistics (mean, SDNN, RMSSD, pNN50), QRS width, R amplitude.
5. **Classification** — SVM / k-NN / ensemble with patient-wise splits and a confusion
   matrix.
6. **Deployment** — AD8232 front end + Arduino/Raspberry Pi, serial/Bluetooth streaming,
   optional cloud dashboard.

---

## Contributors

| Name | University roll no. | Contribution |
|---|---|---|
| Priyanshu Bahuguna | 2026429 | To Be Provided |
| Madan Singh | 2026940 | To Be Provided |

Project guide: **To Be Provided**. Department of Electronics & Communication
Engineering, Graphic Era (Deemed to be University), Dehradun.

---

## Documentation

| Document | Purpose |
|---|---|
| [PROJECT_REPORT.pdf](PROJECT_REPORT.pdf) | Formatted project report (cover, certificate template, declaration, abstract, 16 sections, appendices) |
| [PROJECT_REPORT.md](PROJECT_REPORT.md) | Same report in Markdown for GitHub reading |
| [INSTALLATION.md](INSTALLATION.md) | Prerequisites, data formats, execution, troubleshooting |
| [testing/TESTING.md](testing/TESTING.md) | Test strategy, cases and captured results |
| [docs/references/references.md](docs/references/references.md) | Annotated reference list |
| [docs/references/data_provenance.md](docs/references/data_provenance.md) | What is known and missing about the ECG data |
| [docs/GITHUB_CHECKLIST.md](docs/GITHUB_CHECKLIST.md) | Publication readiness checklist |

---

## How to cite

```bibtex
@software{bahuguna_singh_ecg_2026,
  author  = {Bahuguna, Priyanshu and Singh, Madan},
  title   = {Arrhythmia Detection and Classification using ECG with Machine Learning (MATLAB)},
  year    = {2026},
  note    = {B.Tech mini project, Graphic Era (Deemed to be University), Dehradun},
  license = {MIT}
}
```

A [`CITATION.cff`](CITATION.cff) file is included for GitHub's citation widget.

---

## License and attribution

Original source code and documentation: **MIT License** — see [LICENSE](LICENSE).

- The archived files in `resources/original_submission/` are the authors' submitted
  academic work. They may contain third-party illustrations or institutional marks that
  are **not** covered by the MIT license; see
  [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- The university name and any institutional marks belong to Graphic Era (Deemed to be
  University).
- References cited in the report remain the property of their respective authors and
  publishers.

---

## Acknowledgements

The authors thank the Department of Electronics & Communication Engineering, Graphic Era
(Deemed to be University), Dehradun, for the opportunity to carry out this mini project,
and the project guide and faculty members for their guidance. The guide's name is
recorded as **To Be Provided** in the certificate template.
