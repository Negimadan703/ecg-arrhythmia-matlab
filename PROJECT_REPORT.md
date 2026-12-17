# Arrhythmia Detection and Classification using ECG with Machine Learning (MATLAB)

| Field | Detail |
|---|---|
| Project title | Arrhythmia Detection and Classification using ECG with Machine Learning (MATLAB) |
| Programme | Bachelor of Technology, Electronics and Communication Engineering |
| Semester | IV |
| Institution | Graphic Era (Deemed to be University), Dehradun |
| Session | 2025–26 |
| Authors | Priyanshu Bahuguna (Roll 2026429), Madan Singh (Roll 2026940) |
| Project guide | To Be Provided |
| Document version | 1.0 |
| Status | Final academic submission, expanded and technically reviewed |

**Scope statement.** The submitted implementation performs ECG preprocessing, R-peak
detection, RR-interval measurement and heart-rate estimation in MATLAB. Machine-learning
classification of arrhythmias appears in the project title and in the future scope, but
it is **not implemented** in the submitted code. This report describes the implemented
system, verifies it, and states precisely what remains to be built. Values that were not
recorded in the original submission are marked **To Be Provided (TBP)**; they have not
been reconstructed by guesswork.

# Certificate

This is to certify that the mini project report entitled **"Arrhythmia Detection and
Classification using ECG with Machine Learning (MATLAB)"** submitted by **Priyanshu
Bahuguna (Roll No. 2026429)** and **Madan Singh (Roll No. 2026940)** in partial
fulfilment of the requirements for the award of the degree of **Bachelor of Technology in
Electronics and Communication Engineering** of Graphic Era (Deemed to be University),
Dehradun, is a record of bonafide work carried out by them under my supervision and
guidance during the academic session 2025–26.

The work embodied in this report has not been submitted elsewhere for the award of any
other degree or diploma.

<br>

| | |
|---|---|
| **Prof. [Guide Name]** | **Head of the Department** |
| Project Guide | Department of Electronics and Communication Engineering |
| Department of ECE | Graphic Era (Deemed to be University) |
| Graphic Era (Deemed to be University) | Dehradun |

<br>

Date: ____________  &nbsp;&nbsp;&nbsp;&nbsp; Place: Dehradun &nbsp;&nbsp;&nbsp;&nbsp; External Examiner: ____________________

# Declaration

We hereby declare that the mini project report entitled **"Arrhythmia Detection and
Classification using ECG with Machine Learning (MATLAB)"**, submitted to the Department
of Electronics and Communication Engineering, Graphic Era (Deemed to be University),
Dehradun, in partial fulfilment of the requirements for the degree of Bachelor of
Technology, is our own work.

We further declare that:

1. The work reported here was carried out by us during the academic session 2025–26.
2. The MATLAB implementation described in this report was written by us. The code in
   `software/` is a faithful reconstruction of the submitted script, made from the code
   listing and console output retained in the original report; where a value could not be
   recovered it is marked TBP and exposed as a configurable parameter.
3. All sources of information, datasets and prior work used in this project have been
   acknowledged in the References.
4. This report has not been submitted, in whole or in part, for any other degree or
   diploma at this or any other institution.

The archived submission in `resources/original_submission/` is retained unchanged for
academic traceability.

<br>

| | |
|---|---|
| **Priyanshu Bahuguna** | **Madan Singh** |
| Roll No. 2026429 | Roll No. 2026940 |
| B.Tech ECE, Semester IV | B.Tech ECE, Semester IV |

Date: ____________ &nbsp;&nbsp;&nbsp;&nbsp; Place: Dehradun

# Acknowledgement

We express our sincere gratitude to the Department of Electronics and Communication
Engineering, Graphic Era (Deemed to be University), Dehradun, for providing the academic
environment, laboratory access and MATLAB licences that made this work possible.

We are deeply thankful to our project guide for the direction given during the review
meetings, in particular for pressing us on the difference between a working demonstration
and a validated detector — a distinction that shaped the final version of this report. We
also thank the Head of the Department and the faculty members of the department for their
support and for the timely feedback during the progress reviews.

We acknowledge the authors of the published work cited in this report. Their descriptions
of QRS detection, baseline-drift removal and ECG feature extraction formed the technical
basis for the design decisions recorded here.

Finally, we thank our families and classmates for their encouragement during the semester.

<br>

Priyanshu Bahuguna &nbsp;&nbsp;&nbsp;&nbsp; Madan Singh

# Abstract

Electrocardiography is the most widely used non-invasive test for cardiac rhythm. A
single 24-hour Holter recording contains on the order of one hundred thousand beats, which
makes manual inspection of every beat impractical and motivates automatic R-peak detection
and heart-rate measurement.

This mini project implements an ECG analysis pipeline in MATLAB for a single-lead record
sampled at 100 Hz. The signal is conditioned in two passes — a low-pass stage that
suppresses high-frequency noise and a high-pass stage that removes baseline wander — both
implemented as Butterworth filters applied with `filtfilt` so that the QRS complexes are
not displaced in time. R-peaks are then located by a local-maximum rule: a sample is
accepted when it exceeds both of its neighbours and a fixed absolute amplitude threshold.
RR intervals are obtained from the differences between successive peak indices, and heart
rate is reported in two ways — as `60/mean(RR)`, and as the beat count divided by the
record duration, which is the formula used in the submitted script.

On the submitted record the pipeline detects 25 R-peaks between sample 40 and sample 2276
and reports an average heart rate of 67.00 bpm. Recomputing from the printed peak
positions gives a mean RR interval of 0.932 s (SD 0.059 s), corresponding to 64.4 bpm; the
4 % difference between the two figures arises from the different treatment of the partial
intervals at the start and end of the window, and both values are reported rather than one
being silently preferred.

The report also records what the project does not contain. No ground-truth annotation file
was submitted, so sensitivity, positive predictive value and F1-score cannot be stated. No
dataset name or record identifier was recorded, so the result cannot be reproduced from
this report alone. Most importantly, the classification stage implied by the title was not
implemented: the system stops at heart rate, which is a measurement, not a diagnosis. The
repository therefore ships a documented, executable reconstruction of the submitted
pipeline, a reproducible synthetic test signal, five automated regression tests (all
passing on MATLAB R2025b), and a concrete plan for the detection and classification work
that remains.

**Keywords:** electrocardiogram, R-peak detection, RR interval, heart rate, Butterworth
filter, MATLAB, arrhythmia, biomedical signal processing.

# List of Abbreviations

| Abbreviation | Expansion |
|---|---|
| ADC | Analogue-to-Digital Converter |
| AAMI | Association for the Advancement of Medical Instrumentation |
| ANN | Artificial Neural Network |
| AUC | Area Under the Receiver Operating Characteristic Curve |
| BPM | Beats Per Minute |
| CVD | Cardiovascular Disease |
| DWT | Discrete Wavelet Transform |
| ECG / EKG | Electrocardiogram |
| FN | False Negative |
| FP | False Positive |
| FIR / IIR | Finite Impulse Response / Infinite Impulse Response |
| HR | Heart Rate |
| HRV | Heart Rate Variability |
| LoF / LoT | List of Figures / List of Tables |
| LP / HP | Low-Pass / High-Pass |
| ML | Machine Learning |
| PCA | Principal Component Analysis |
| PPV | Positive Predictive Value |
| PVC | Premature Ventricular Contraction |
| QRS | Depolarisation complex of the ventricles (Q, R and S waves) |
| RR | Interval between two consecutive R-peaks |
| SDNN | Standard Deviation of Normal-to-Normal RR intervals |
| RMSSD | Root Mean Square of Successive RR-interval Differences |
| Se | Sensitivity (recall) |
| SVM | Support Vector Machine |
| TBP | To Be Provided (not recorded in the original submission) |
| TP | True Positive |

# 1. Introduction

## 1.1 Background

The heart is an electrically active organ. Each contraction begins with a wave of
depolarisation that spreads from the sinoatrial node through the atria and into the
ventricular muscle, and each relaxation follows as the tissue repolarises. Because the body
is a volume conductor, these currents produce small potential differences — of the order of
one millivolt — on the skin surface. An electrocardiogram records those differences as a
function of time, and the shape and timing of the resulting waveform carry most of the
information a clinician needs about the rhythm and the conduction system.

A single cardiac cycle appears in the ECG as a P wave (atrial depolarisation), a QRS
complex (ventricular depolarisation), and a T wave (ventricular repolarisation). The
interval between two consecutive R-peaks — the RR interval — is the fundamental timing
measurement of the rhythm. Heart rate is its reciprocal, scaled to a minute.

![Components of a single ECG beat](docs/diagrams/ecg_waveform.png)

*Figure 1: P, QRS and T components of one cardiac cycle, with the RR interval marked between two consecutive beats. The waveform is an idealised schematic, not a recorded signal.*

Cardiovascular disease remains the leading cause of death worldwide; the World Health
Organization attributes roughly 18 million deaths per year to it. A significant fraction of
those deaths is arrhythmic, and many arrhythmias are treatable when they are detected in
time. The clinical difficulty is one of scale: a Holter monitor records 24 to 48 hours of
continuous ECG, which at 70 beats per minute is between 100,000 and 200,000 beats per
recording. A cardiologist reviews the rhythm from a compressed display and cannot inspect
every beat in detail. Automated analysis is therefore not a convenience but a necessity,
and it begins with correctly locating the R-peaks, because every subsequent measurement —
heart rate, heart-rate variability, beat morphology, arrhythmia classification — is
referenced to them.

## 1.2 Motivation

An R-peak detector is the entry point of every automated ECG analysis system, and it is
also where the simplest implementations fail. A detector that misses beats under-reports
the heart rate; one that counts T waves as R-peaks over-reports it. Both errors propagate
silently into everything downstream. Building a detector from first principles therefore
teaches the essential lesson of biomedical signal processing: the algorithm is easy, the
signal is not.

This project was undertaken at the second-year level, where the objective is to construct
the complete measurement chain — load, condition, detect, measure, present — and to
understand each stage well enough to state its assumptions and its failure modes. That
understanding is the foundation on which the classification stage described in the project
title must later be built.

## 1.3 What this project does

The submitted system is a MATLAB program that:

1. loads a single-lead ECG record,
2. removes high-frequency noise with a low-pass stage,
3. removes baseline wander with a high-pass stage,
4. locates R-peaks with a local-maximum rule and a fixed amplitude threshold,
5. computes RR intervals and heart rate in beats per minute,
6. plots the original signal, the filtered signal, the detected peaks and the RR series,
   and prints a peak-by-peak and summary heart-rate report.

## 1.4 What this project does not do

The title refers to arrhythmia *detection and classification*. The submitted code contains
no classifier, no training data, no feature matrix and no labelled beats. What it produces
is a heart rate, from which a coarse rhythm label (bradycardia / normal / tachycardia) is
derived by thresholding. That label is a rate-based observation, not a morphological
diagnosis: it cannot distinguish atrial fibrillation from sinus rhythm at the same rate, nor
identify a premature ventricular contraction.

This gap is documented rather than hidden. Section 10 states exactly which numbers were
produced and what they mean; Section 11 lists the limitations; Section 12 sets out the
classification work as a concrete, staged plan. The repository contains the working
measurement pipeline and the tests that verify it, not a claim of diagnostic capability.

## 1.5 Report organisation

Section 2 states the problem and the objectives with their completion status. Section 3
reviews the literature that shaped the design. Section 4 lists the tools. Section 5
develops the methodology, Section 6 the architecture, and Section 7 the implementation.
Section 8 records what is known and unknown about the data. Section 9 describes the tests
that were run, Section 10 presents and interprets the results, and Sections 11 to 13 close
with limitations, future scope and conclusions. The appendices contain the reconstructed
source code, a register of every reconstructed value, and the project data sheet.

# 2. Problem Statement and Objectives

## 2.1 Problem statement

Given a digitised single-lead ECG record of unknown provenance and a known sampling rate of
100 Hz, design and implement a MATLAB program that conditions the signal, locates the
R-peaks, computes the RR intervals and reports the heart rate, such that:

- the detected peak positions are reproducible from the printed output,
- the heart-rate calculation is stated explicitly and its assumptions are visible,
- the program runs on a standard MATLAB installation with the Signal Processing Toolbox
  and requires no manual intervention between runs,
- the parts of the design that could not be recovered from the original submission are
  isolated as named parameters rather than embedded as unexplained constants.

The second half of the stated project title — classification of arrhythmias — is treated as
a design extension. It is specified in Section 12 to the level of features, candidate
classifiers, datasets and evaluation metrics, but it is not claimed as completed work.

## 2.2 Objectives and completion status

| # | Objective | Status | Evidence |
|---|---|---|---|
| O1 | Load an ECG record from a standard file format | Achieved | `ecg_rpeak_hr.m`, `.mat` / `.csv` / `.txt` readers |
| O2 | Suppress high-frequency noise and baseline wander | Achieved | Two-stage Butterworth filtering, Figures 2 and 3 |
| O3 | Detect R-peaks and report their sample indices | Achieved | 25 peaks printed, Figure 4 |
| O4 | Compute RR intervals and heart rate in bpm | Achieved | `compute_hr.m`, 67.00 bpm printed |
| O5 | Present the result graphically | Achieved | Four-panel figure in the submitted report, three-panel figure in the reconstruction |
| O6 | Quantify detection accuracy against annotations | Not achieved | No annotation file; marked TBP in Section 10.4 |
| O7 | Classify arrhythmias with machine learning | Not achieved | No classifier in the submitted code; planned in Section 12 |
| O8 | Operate on live or streamed ECG | Not achieved | Out of scope for a software-only mini project |
| O9 | Make the work reproducible by a third party | Achieved for the code; blocked for the data | Synthetic test signal, five automated tests, data provenance register |

The distinction between O1–O5 and O6–O8 is the central finding of the project review: the
measurement chain works and is reproducible, while validation and classification — the
parts that would justify the word "diagnosis" — remain open. Section 11 develops this
point.

## 2.3 Design constraints

| Constraint | Consequence |
|---|---|
| Semester-level scope, single student pair | Single lead, single record, no training pipeline |
| MATLAB with Signal Processing Toolbox only | No deep-learning toolbox dependency; classical filtering and thresholding |
| Sampling rate fixed at 100 Hz by the record | Upper analysis band limited to 50 Hz; QRS fine structure not resolvable |
| Record provenance unrecorded | Results cannot be reproduced without obtaining a substitute record |
| No annotated ground truth | Accuracy metrics unavailable; correctness argued from the algorithm and the tests |

# 3. Literature Review

## 3.1 QRS detection

The reference algorithm for QRS detection remains Pan and Tompkins [7]. Their pipeline
band-pass filters the ECG (5–15 Hz), differentiates it to emphasise the steep QRS slopes,
squares the derivative to make all deflections positive and to amplify large slopes, and
integrates over a 150 ms moving window to produce an envelope in which each QRS is a single
broad hump. Peaks in that envelope are then accepted or rejected against adaptive thresholds
derived from running estimates of signal and noise level, with a 200 ms refractory period
and a T-wave discrimination rule based on slope.

The design is influential because each stage has a clear justification: the band-pass
maximises QRS energy relative to P/T waves and motion artefact; differentiation converts
amplitude into slope; squaring makes the decision one-sided and non-linear; integration
smooths the result so that a single threshold comparison replaces a morphological test.
The adaptive threshold is what makes the detector survive gain changes and electrode
artefacts, and the refractory period is what stops the T wave from being counted.

The local-maximum detector used in this project is a deliberately simpler ancestor of that
idea. It retains the amplitude comparison of the final stage but drops the band-pass
emphasis, the derivative, the squaring, the integration and the adaptivity. It works when
the record is clean and the R wave is the largest feature, which is true of the submitted
record; it degrades when the T wave is tall, when the baseline drifts, or when the gain
changes mid-record. Section 10.6 compares the two designs directly.

## 3.2 Baseline wander

Baseline drift is a low-frequency artefact caused by respiration, electrode motion and
skin–electrode impedance changes. Its energy lies below roughly 0.5 Hz, while the
diagnostic content of the QRS lies above 5 Hz, so a high-pass filter separates them.
Chouhan and Mehta [6] survey the available techniques — linear-phase FIR high-pass
filtering, median filtering, wavelet-based removal and cubic-spline detrending — and note
the trade-off that concerns this project: a high-pass filter with a cut-off that is too high
distorts the ST segment, which matters for ischaemia analysis even though it does not matter
for R-peak timing.

The second processing pass in this project is a 0.5 Hz Butterworth high-pass applied with
`filtfilt`, which is at the conservative end of that trade-off: it removes drift without
appreciably altering the ST segment, and the zero-phase implementation prevents the
phase distortion that would otherwise shift the peaks.

## 3.3 Feature extraction and classification

The literature on the classification half of the title is mature. Zhao and Zhang [5]
decompose the ECG with a wavelet transform, extract coefficients in the bands that
correspond to the QRS, and classify with a support vector machine. Srivastava and Prasad
[3] use a similar discrete wavelet transform front end to build a compact feature vector.
Rodríguez et al. [4] combine an adaptive threshold with principal component analysis,
reducing the dimensionality of the beat representation before classification. Kulkarni and
Kulhalli [2] feed wavelet features to an artificial neural network.

Two conclusions follow for this project. First, the accepted feature set is not the raw
waveform but a compact description of it — RR statistics, QRS width, R amplitude, and
wavelet or PCA coefficients. Second, the classifier is the last stage, not the first: it
operates on beats that a detector has already isolated. This is why the present work
concentrates on detection, and why Section 12 specifies the feature set before the
classifier.

## 3.4 RR-interval based diagnosis

Mahalakshmi et al. [1] use RR-interval information directly for cardiovascular disease
diagnosis, on the observation that rhythm disorders manifest as abnormal interval
sequences before they manifest as abnormal morphology. This is the cheapest classification
signal available — it requires only peak positions — and it is the one this project can
already produce. It is, however, a rate-based descriptor: it separates bradycardia,
tachycardia and irregular rhythms, but not ischaemic or conduction abnormalities. It
motivates the first classification stage in Section 12.

## 3.5 Data resources

PhysioNet [8] provides the annotated databases against which any future detector must be
evaluated; the MIT-BIH Arrhythmia Database remains the standard benchmark for beat
detection, and PTB-XL provides the labelled 12-lead records needed for diagnostic
classification. Both are cited here as the recommended route to validation. It is
emphasised that **this project did not use either database**: the origin of the analysed
record was not documented in the submission, and Section 8 records that as an open item.

## 3.6 Summary of the review

| Work | Method | Relevance to this project |
|---|---|---|
| Pan & Tompkins [7] | Band-pass, derivative, squaring, integration, adaptive thresholds | Benchmark for the detector; defines the upgrade path |
| Chouhan & Mehta [6] | Survey of baseline-drift removal | Justifies the 0.5 Hz high-pass pass |
| Zhao & Zhang [5] | Wavelet features + SVM | Template for the classification extension |
| Srivastava & Prasad [3] | DWT feature extraction | Shows how to compress a beat to a feature vector |
| Rodríguez et al. [4] | Adaptive threshold + PCA | Motivates adaptive thresholding and dimensionality reduction |
| Kulkarni & Kulhalli [2] | DWT + ANN | Alternative classifier for the extension |
| Mahalakshmi et al. [1] | RR-interval diagnosis | Directly supports the rate-based label implemented here |
| PhysioNet [8] | Annotated public databases | Required for any future accuracy claim |

# 4. Tools and Technology

## 4.1 Development environment

| Tool | Version used | Role in the project |
|---|---|---|
| MATLAB | R2025b (tested); R2020a or newer required | All signal processing, detection and plotting |
| Signal Processing Toolbox | Current | `designfilt`, `filtfilt` |
| MATLAB Editor | Bundled | Script development and debugging |
| Git | 2.47 | Version control of the reconstruction |
| GitHub | Web | Publication and archival of the repository |
| Microsoft Word | 16.0 | Report formatting and PDF export |
| Python 3.12 + matplotlib | 3.12 | Regeneration of the report diagrams only; not used at run time |
| Windows 11 | 23H2 | Test platform |

## 4.2 Why MATLAB

MATLAB was chosen because the course sequence introduces it in the same semester and
because its signal-processing primitives map directly onto the stages of the design: a
filter is one call to `designfilt`, a zero-phase application is one call to `filtfilt`, a
plot is one call to `plot`. The alternative — C with a hand-written filter implementation —
would have added several hundred lines of code that carry no signal-processing insight. The
cost of the choice is deployment: the program needs a MATLAB licence, which rules out an
embedded target without code generation. That trade-off is accepted here and revisited in
Section 12.

## 4.3 Key functions used

| Function | Purpose | Why it matters here |
|---|---|---|
| `designfilt` | Builds the low-pass and high-pass Butterworth filters | Keeps the filter specification declarative and readable |
| `filtfilt` | Applies a filter forwards and backwards | Zero phase, so R-peaks are not delayed |
| `load`, `readmatrix` | Read `.mat` and delimited text records | Accepts the two formats a student is likely to obtain |
| `diff`, `mean` | RR intervals and average RR | One-line arithmetic once the peaks are known |
| `plot`, `subplot`, `exportgraphics` | Visualisation and PNG export | Produces the figures in this report |
| `fprintf` | Console reporting | Produces the peak and BPM log quoted in Section 10 |

## 4.4 Repository tooling

The submitted work consisted of a Word report, a PDF and a presentation; the MATLAB source
file itself was not retained. The repository therefore also contains the tooling needed to
keep the documentation honest: a Python script that regenerates the diagrams from source,
a builder that compiles this report to DOCX and PDF, and a test script that re-runs the
verification on demand. These tools are not part of the analysed system and are not
required to use it.

# 5. Methodology

## 5.1 Notation

| Symbol | Meaning | Value in this project |
|---|---|---|
| `s[k]` | ECG sample at index `k`, `k = 1 … N` | dimensionless, range ≈ −0.2 to +0.5 |
| `f_s` | Sampling frequency | 100 Hz |
| `N` | Number of samples in the analysed record | TBP |
| `T` | Fixed detection threshold | reconstruicted as 0.1 (TBP) |
| `p_i` | Sample index of the `i`-th detected R-peak | printed by the program |
| `M` | Number of detected peaks | 25 on the submitted record |

## 5.2 Stage 1 — low-pass conditioning

The first pass attenuates high-frequency content: muscle noise (EMG), power-line
interference and quantisation noise. A second-order Butterworth low-pass is used because
its magnitude response is maximally flat in the passband — it introduces no ripple that
could create spurious local maxima — and because its monotonic roll-off has no sidelobes to
ring on sharp QRS edges.

The Butterworth magnitude response of order `n` with cut-off `f_c` is

    |H(f)|² = 1 / (1 + (f / f_c)^(2n))

At `f = f_c` the response is −3 dB; at twice the cut-off with `n = 2` it is approximately
−24 dB. A cut-off of 40 Hz was used against a 100 Hz sampling rate, which leaves the QRS
spectrum (concentrated between 5 and 25 Hz) intact while attenuating the band immediately
below Nyquist.

Two properties of this choice deserve comment. First, at `f_s = 100 Hz` the Nyquist
frequency is 50 Hz, so a 40 Hz cut-off is only 10 Hz below the limit; the transition band
is short and the filter must be mild to remain stable. Second, and more importantly, a
100 Hz record cannot represent the fine structure of a QRS complex, whose diagnostic
components extend to about 40–50 Hz. The filtering is therefore correct for the record at
hand, but the record itself is a limiting factor. A clinical-grade detector would expect
250–500 Hz.

## 5.3 Stage 2 — high-pass conditioning

The second pass removes baseline wander and respiratory modulation, whose energy lies below
about 0.5 Hz. A second-order Butterworth high-pass with a 0.5 Hz cut-off is applied to the
output of stage 1. The cut-off is deliberately low: raising it would flatten the ST segment
and shift the T wave, which does not disturb R-peak timing but destroys the morphology that
the future classifier will need.

## 5.4 Zero-phase application

Both filters are applied with `filtfilt`, which filters the signal forwards, reverses it,
filters again forwards, and reverses the result. The composite response has zero phase, so
no peak is displaced in time, and the effective magnitude response is the square of the
single-pass response — a second-order design applied once behaves as a fourth-order filter
in magnitude.

The cost is edge handling. `filtfilt` pads the signal by extrapolating its ends, and on
records only a few seconds long the first and last few hundred milliseconds are
extrapolated rather than filtered. Peaks in that region — notably the reported first peak at
sample 40, i.e. 0.4 s — sit inside the padded zone and should be treated with caution. This
is one concrete reason why a detector should not report a beat at the very start of a
record without inspection.

## 5.5 Stage 3 — R-peak detection

The detector scans every interior sample and accepts `k` as an R-peak when three conditions
hold simultaneously:

    s[k] > s[k-1]      (rising into k)
    s[k] > s[k+1]      (falling after k)
    s[k] > T           (absolute amplitude gate)

This is a strict local-maximum test with an amplitude gate. In the MATLAB form used in the
submission:

```matlab
for k = 2:length(sig)-1
    if sig(k) > sig(k-1) && sig(k) > sig(k+1) && sig(k) > T
        beat_count = beat_count + 1;
        fprintf('Prominent peak found at sample: %d\n', k);
    end
end
```

Three properties follow directly from the formulation.

**It is scale-dependent.** `T` is an absolute value, not a fraction of the signal
amplitude. A record in millivolts with R-peaks near 1 mV needs a different `T` from the
same record in ADC counts. The threshold must therefore be matched to the amplitude
convention of the data, which is why it is exposed as a configuration parameter rather
than hard-coded in the reconstruction.

**It has no refractory period.** A wide or notched R wave can produce two local maxima
above `T`, and a tall T wave can produce one of its own. Both are counted as beats. The
reconstruction implements the original behaviour by default and offers an optional minimum
peak distance (a refractory period in seconds) that is off unless requested.

**It is O(N).** One pass, two comparisons per sample, no buffering. On a 25 s record at
100 Hz this is 2,500 iterations and completes in well under a millisecond, which is why a
straightforward loop is acceptable and why the submitted code did not need vectorisation.

Plateaus are a subtle failure: a flat top of two or more equal samples satisfies neither
strict inequality, so a clipped R wave may be missed entirely. The submitted code uses
strict `>` comparisons, and the reconstruction preserves them.

## 5.6 Stage 4 — RR intervals and heart rate

RR intervals are the differences between successive peak indices, converted to seconds by
the sampling frequency:

    RR_i = (p_(i+1) − p_i) / f_s        (seconds)

Two heart-rate estimators are computed, because the submission used the second and the
first is the standard physiological definition.

**Interval-based (mean RR).** This is the average instantaneous rate, and it is the value a
clinician would quote:

    HR_RR = 60 / mean(RR)                (bpm)

**Count-based (submitted formula).** This divides the number of detected beats by the
duration of the analysed window:

    HR_count = M / (N / f_s / 60)        (bpm)

The two differ systematically. `M` beats span `M−1` intervals, so if the record window is
exactly filled by complete beats they agree only when `N/f_s = M × mean(RR)`, i.e. when the
window happens to start and end on beats. Otherwise the count formula attributes the partial
intervals at both ends to the beats inside, which biases `HR_count` upward relative to
`HR_RR` whenever the window extends beyond the last beat by less than one RR interval.

Both values are printed by the reconstruction, labelled, and discussed in Section 10.5. The
project does not hide the discrepancy by choosing whichever number looks better.

## 5.7 Stage 5 — rhythm labelling

A rate-based label is attached to the measurement, using conventional adult thresholds:

| Condition | Label |
|---|---|
| `HR_count < 60 bpm` | Bradycardia |
| `60 ≤ HR_count ≤ 100 bpm` | Normal range |
| `HR_count > 100 bpm` | Tachycardia |

This is a rule about rate, not a diagnosis. It is stated in those terms in the code and in
Section 10.

## 5.8 Overall procedure

![Processing pipeline of the implemented system](docs/diagrams/processing_pipeline.png)

*Figure 2: Processing pipeline. The scan loop is the only decision point; after the loop, the accepted indices are converted to RR intervals and to heart rate.*

The procedure is therefore a fixed sequence with no feedback: condition, scan, accumulate,
compute, report. There is no iteration on the threshold and no re-detection if the result
looks implausible. Adding that feedback — an adaptive threshold — is the first item in the
future scope, and it is the single change that would most improve the detector's robustness.

# 6. System Architecture

## 6.1 Layered view

The program is organised as five stages with a clean boundary between them: each stage
consumes one representation of the signal and produces another, and no stage reaches back
into an earlier one.

![System architecture: implemented pipeline and planned extension](docs/diagrams/system_architecture.png)

*Figure 3: System architecture. The upper band is implemented; the lower band is the planned classification extension and is not present in the submitted code.*

## 6.2 Module responsibilities

| Module | Responsibility | Input | Output |
|---|---|---|---|
| `ecg_rpeak_hr.m` | Orchestration, configuration, filtering, reporting, plotting | file path or signal vector, configuration struct | results struct |
| `detect_rpeaks.m` | Local-maximum scan with threshold and optional refractory period | conditioned signal, threshold, minimum distance | peak indices, peak amplitudes |
| `compute_hr.m` | RR intervals, mean/min/max RR, both heart-rate estimates | peak indices, `f_s`, `N` | measurement struct |
| `make_synthetic_ecg.m` | Reproducible synthetic record for demos and tests | `f_s`, duration, mean RR, seed | signal, true peak indices, time vector |
| `run_demo.m` | Single entry point for a demonstration | optional file path | figure and console report |

The split is deliberate. Detection and measurement are pure functions of their arguments:
they do not read files, do not plot, and do not print. That makes them testable in
isolation, which is what allows Section 9 to assert peak counts and arithmetic identities
without a MATLAB figure window or a data file.

## 6.3 Data flow

The signal is carried as a column vector of doubles throughout. Filtering produces two
intermediate vectors (`pass1`, `pass2`) which are retained in the results struct so that
each figure in Section 10 can be regenerated from a single run. Peak indices are stored as
1-based sample numbers rather than times, because the index is the integer quantity the
detector produces; conversion to seconds happens once, at the point of measurement.

Configuration is a struct with defaults applied at entry, so a caller can override a single
field without reproducing the whole set. This is the mechanism that keeps the unresolved
values — threshold and cut-offs — visible and adjustable instead of buried.

## 6.4 Design decisions and their reasons

| Decision | Alternative rejected | Reason |
|---|---|---|
| Two separate filters rather than one band-pass | Single 0.5–40 Hz band-pass | Two passes correspond to the two figures in the submitted report and to the two distinct artefacts being removed |
| `filtfilt` rather than `filter` | Causal filtering | Causality would delay the signal and shift the peaks by a filter-dependent group delay |
| Local maximum rather than `findpeaks` | Built-in peak finder | Reproduces the submitted loop exactly; `findpeaks` would silently add prominence and distance rules that change the count |
| Sample indices rather than times | Store seconds | Integers avoid rounding ambiguity when comparing detections with annotations |
| Synthetic signal for tests | Test on the original record | The original record is unavailable; a synthetic record with known peaks makes the tests meaningful and repeatable |
| Both HR formulas | Report only one | The submitted formula is part of the work and must be reported; the standard formula is needed to interpret it |

## 6.5 Boundary of the implemented system

The architecture diagram makes the boundary explicit. Everything left of "Output" exists in
code and is tested. Everything in the lower band — feature extraction, classifier,
arrhythmia class — exists only as a specification in Section 12. There is no hidden
component: the repository contains no trained model, no feature file and no labelled beat
set.
# 7. Implementation

## 7.1 Reconstruction basis

The submitted material contained the report, the presentation and screenshots of the MATLAB
editor and command window, but not the `.m` file. The reconstruction was therefore driven by
three sources: the visible code in the editor screenshot (the loop, the detection
condition, the sampling frequency and the BPM formula), the console output (which fixes the
number of peaks and their sample indices), and the figures (which fix the signal shape, the
amplitude range and the order of processing).

Where these sources agree — the loop structure, `fs = 100`, `beat_count`, the BPM
expression — the code is a direct transcription. Where they do not — the threshold constant,
the filter specification, the loading statement — the value is exposed as a named
configuration field with a documented default and marked TBP in Appendix B. No attempt was
made to make the reconstruction produce exactly 67.00 bpm, because doing so would require
inventing the missing record length.

## 7.2 Entry point and configuration

`ecg_rpeak_hr.m` is the only file that performs input/output. It resolves the configuration
against a default set, loads or synthesises the signal, runs the four stages, prints the
report and optionally draws the figure.

```matlab
cfg = local_defaults(cfg);
[sig, fs, source] = local_load(dataFile, cfg);
n = numel(sig);
t = (0:n-1)' / fs;
```

The default set is a plain struct, which makes the unresolved parameters explicit:

| Field | Default | Origin |
|---|---|---|
| `SamplingFrequency` | 100 | Printed in the submitted code |
| `LowpassHz` | 40 | Reconstructed from the "filtered" figure |
| `HighpassHz` | 0.5 | Reconstructed from the "filtered" figure |
| `FilterOrder` | 2 | Reconstructed |
| `Threshold` | 0.1 | Reconstructed; screenshot value illegible |
| `MinPeakDistance` | 0 | Original behaviour has no refractory rule |
| `VerbosePeaks` | false | Set true to reproduce the submitted console style |

## 7.3 Loading

The loader accepts three formats and normalises the result to a column vector of doubles.
A `.mat` file is searched for a variable named `sig`, `ecg`, `ECG` or `signal`; a `.csv` or
`.txt` file is read with `readmatrix` and the first column is taken as the lead. NaNs are
removed, and a record shorter than ten samples is rejected with a named error identifier so
that the failure is diagnosable rather than silent.

```matlab
case '.mat'
    S = load(dataFile);
    names = {'sig', 'ecg', 'ECG', 'signal'};
    ...
case {'.csv', '.txt', '.dat'}
    M = readmatrix(dataFile);
    sig = M(:, 1);   % first column = lead
```

If no file is supplied, the program calls `make_synthetic_ecg` and issues a warning that the
results are not project results. This behaviour exists so that the repository can be
executed and tested by a reader who does not have the original record; it is never silent.

## 7.4 Conditioning

```matlab
dLp   = designfilt('lowpassiir',  'FilterOrder', cfg.FilterOrder, ...
                   'HalfPowerFrequency', cfg.LowpassHz, 'SampleRate', fs);
pass1 = filtfilt(dLp, sig);

dHp   = designfilt('highpassiir', 'FilterOrder', cfg.FilterOrder, ...
                   'HalfPowerFrequency', cfg.HighpassHz, 'SampleRate', fs);
pass2 = filtfilt(dHp, pass1);
```

Both intermediate signals are retained. `pass1` is what Figure 5 shows and `pass2` is what
Figure 6 and the detector use, so the two figures in the report correspond to real
intermediate states of the program rather than to two arbitrary smoothing levels.

## 7.5 Detection

`detect_rpeaks.m` is a transcription of the submitted loop with three additions: the signal
is forced to a double column vector, the output is returned as indices and amplitudes
instead of being printed inside the loop, and an optional refractory period is applied to
the candidate list afterwards. The core remains:

```matlab
cand = zeros(0, 1);
for k = 2:n-1
    if (sig(k) > sig(k-1)) && (sig(k) > sig(k+1)) && (sig(k) > threshold)
        cand(end+1, 1) = k;
    end
end
```

Moving the print out of the function is what makes the detector testable: the caller decides
whether to print, plot or assert, and the function has no side effects. `VerbosePeaks`
restores the original per-peak console line for readers who want to see the submitted
output format reproduced.

## 7.6 Measurement

`compute_hr.m` performs four arithmetic operations and one structural decision. The
arithmetic is `diff` for intervals, `mean` for the average, `60/mean` for the interval-based
rate, and `numPeaks/duration*60` for the count-based rate. The structural decision is to
return a struct with both rates and the intermediate statistics rather than a single number,
so that the report can show where the difference comes from.

Degenerate inputs are handled: with fewer than two peaks the interval statistics are
returned as `NaN` rather than as an error, because a one-beat record is a valid (if useless)
measurement and the caller can decide what to display.

## 7.7 Reporting and plotting

The console block is fixed-width and labelled:

```text
--- Results ---
Signal source      : <path or "SYNTHETIC demo signal">
Sampling frequency : 100 Hz
Samples            : 2500 (25.00 s)
R-peaks detected   : 27
Mean RR interval   : 0.932 s (min 0.880, max 0.990)
HR = 60/mean(RR)   : 64.41 bpm
HR = beats/window  : 64.80 bpm  [submitted formula]
Rhythm             : NORMAL RANGE (60-100 bpm)
--------------------
```

The figure is a three-panel layout: the raw signal, the conditioned signal with peaks
marked, and the RR series against time. The third panel is the diagnostic one — a detector
that misses or double-counts a beat produces an obvious spike in the RR series even when
the peak plot looks plausible.

## 7.8 Synthetic signal generator

`make_synthetic_ecg.m` builds a beat from five Gaussian components (P, Q, R, S, T) placed at
physiologically sensible offsets from the R-peak, repeats it at RR intervals drawn from a
normal distribution with 3 % jitter, and adds slow baseline wander plus low-level noise. A
local random stream is used so that the function does not disturb the caller's global
generator state, which is what makes the tests deterministic.

The generator exists for verification only. Its output is always labelled as synthetic in
the console, in the figure title and in the repository documentation.

## 7.9 Error handling

| Condition | Behaviour |
|---|---|
| Unsupported extension | Error `ecg_rpeak_hr:unsupportedFormat` naming the accepted types |
| `.mat` without a recognised variable | Error `ecg_rpeak_hr:noSignalVariable` naming the expected names |
| Empty or non-numeric text file | Error `ecg_rpeak_hr:emptyFile` |
| Fewer than ten samples | Error `ecg_rpeak_hr:tooShort` |
| Fewer than two peaks | Statistics returned as `NaN`, no error |
| No file supplied | Warning plus synthetic run |

Named identifiers matter here: a user who hits one of these can search the repository for
the identifier and find the cause, which is not true of a bare `error('bad input')`.

# 8. Dataset and Data Provenance

## 8.1 What was recorded and what was not

| Property | Status | Value / note |
|---|---|---|
| Database or source | **TBP** | Not named in the report, presentation or code |
| Record / patient identifier | **TBP** | Not recorded |
| Lead configuration | **TBP** | Single lead, implied by the single trace |
| Sampling frequency | Known | 100 Hz, printed in the code and the figure title |
| Record length | **TBP** | Last peak at sample 2276; total `N` not printed |
| Amplitude unit | **TBP** | Plot range ≈ −0.2 to +0.5 |
| Annotation file | **TBP** | None submitted |
| Filter specification | Reconstructed | 40 Hz LP, 0.5 Hz HP, order 2, `filtfilt` |
| Detection threshold | Reconstructed | 0.1; the screenshot value is illegible |

Table 10: Data provenance register. Every TBP entry is an item that a reader needs in order to reproduce the submitted numbers.

## 8.2 Consequences of the gaps

Three consequences follow, and each is handled explicitly rather than papered over.

**The result cannot be regenerated from the report alone.** A reader who wants to see
67.00 bpm must obtain a record of the same length and amplitude convention. The repository
therefore provides a synthetic record and states that its outputs are not the project
results.

**Accuracy cannot be quantified.** Without annotations, the only statements that can be made
about the detector are structural: it found 25 local maxima above the threshold, and their
spacing is physiologically plausible. Whether any of those 25 is a T wave, or whether a beat
was missed, is unknown. Section 10.4 records this as a limitation of the evidence, not of
the algorithm.

**The threshold cannot be justified numerically.** A fixed threshold is only meaningful
relative to the amplitude distribution of the record it was tuned on. With the record
missing, 0.1 is a documented reconstruction consistent with the plotted range, not a
calibrated value.

## 8.3 Signal characteristics implied by the submission

The plotted record shows an R-peak amplitude of roughly 0.5 in the vertical units used by
the figure and a peak-to-peak range of about 0.7, with a wandering baseline before
conditioning. The detected peak spacing averages 0.932 s, which corresponds to a rate of
64 bpm — a resting adult rate. Nothing in the figures suggests a pathological rhythm; the
variation in RR intervals (Section 10.3) is consistent with normal sinus arrhythmia or with
detection jitter, and the two cannot be distinguished without annotations.

## 8.4 Sampling rate and its implications

A 100 Hz sampling rate is at the low end for ECG. The Nyquist limit is 50 Hz, so any
diagnostic content above 50 Hz is aliased rather than removed, and the QRS complex — whose
spectral energy extends to roughly 40–50 Hz — is only marginally represented. For R-peak
*timing* this is adequate: the R wave is a large, slow feature relative to the sampling
interval, and a 10 ms sampling period locates a peak within one sample (10 ms). For
morphology analysis, QRS notching, or late-potential work it is not adequate.

This matters for the future classifier. Features such as QRS duration and R amplitude can be
computed at 100 Hz, but features based on fine structure cannot. A record at 250 Hz or
higher should be preferred for the classification stage, and the pipeline already takes the
sampling rate as a parameter so that this is a configuration change rather than a rewrite.

## 8.5 Obtaining a reproducible record

The recommended path to a reproducible version of this work is to select one record from a
public annotated database, document its identifier and licence, and archive the derived
single-lead signal alongside the code. Section 5 of
`docs/references/data_provenance.md` lists suitable sources and the checks required before
redistributing derived data. This has not been done in the present submission, and the
repository states that plainly.

# 9. Testing and Verification

## 9.1 Test strategy

The submitted work contained no tests. Verification therefore had to be constructed, and the
central obstacle is that the original record is unavailable. The strategy adopted is to test
the *implementation* rather than the *result*: given a signal whose R-peak positions are
known exactly, does the pipeline find them, place them correctly, and compute the right
numbers from them?

This does not validate the submitted 67.00 bpm. It does validate everything that produced
that number, which is the part that can be checked without the data.

## 9.2 Environment

| Item | Value |
|---|---|
| MATLAB | R2025b |
| Toolbox | Signal Processing Toolbox |
| Platform | Windows 11, 64-bit |
| Runner | `matlab -batch "test_rpeak_detection"` |
| Test data | `make_synthetic_ecg(100, 25, 0.93, 7)` — 2,500 samples, 27 beats |

## 9.3 Test cases

| # | Test | Method | Pass criterion |
|---|---|---|---|
| T1 | Peak count | Detect on the synthetic record | Detected count equals the 27 known beats |
| T2 | Peak localisation | Compare detected indices with ground truth | Maximum error ≤ 2 samples (±20 ms) |
| T3 | Heart rate | Compare `hrFromRR` with `60/0.93` | Absolute error < 2 bpm |
| T4 | RR/HR arithmetic | 10 peaks at 1 s intervals over a 10 s window | `meanRR = 1.000 s`, both rates equal 60.00 bpm |
| T5 | Threshold robustness | Set `Threshold` above the signal maximum | Zero peaks, no error, no warning storm |

Table 12: Automated test cases. T1–T3 check detection against ground truth; T4 checks the arithmetic independently of detection; T5 checks graceful degradation.

T4 deserves a note. It was written with eleven peaks initially, which spans ten intervals
but is eleven beats, and the count formula correctly returned 66 bpm for a 10 s window. The
test failed, the expectation was wrong, and the case was rewritten with ten peaks spanning
nine intervals. That correction is recorded here because it demonstrates the point of
Section 5.6: the two formulas agree only when the window boundaries coincide with beats, and
a test that assumes otherwise is testing the wrong identity.

## 9.4 Results

The full captured log is stored in `testing/results/test_log.txt`.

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

Table 13: Captured test run on MATLAB R2025b.

All five tests pass. The localisation error of one sample (10 ms) is the expected
quantisation: the synthetic R-peak is generated at a continuous time and then rounded to the
nearest sample, while the detector reports the largest sampled value, and the two can differ
by one index when the peak falls between samples.

## 9.5 Demonstration run

![Synthetic demonstration run](testing/results/ecg_analysis.png)

*Figure 4: Verification run on the synthetic record. Top: raw signal with baseline wander. Middle: conditioned signal with the 27 detected peaks. Bottom: RR series. This figure is produced from synthetic data and is not a project result.*

The demonstration produces the console block quoted in Section 7.7 and the figure above.
The RR series is flat to within the 3 % jitter that was injected, which is the expected
behaviour of a detector that is working; a missed beat would appear as a doubled interval
and a false detection as a halved one.

## 9.6 What the tests do not cover

| Not covered | Why it matters |
|---|---|
| Noisy or ambulatory records | The local-maximum rule is most fragile exactly here |
| Tall T waves, notched R waves | Both cause over-counting; no test exercises them |
| Amplitude scaling | The fixed threshold is scale-dependent by construction |
| Sampling rates other than 100 Hz | Filter cut-offs and refractory defaults are tuned for 100 Hz |
| Multi-lead records | Only the first column is read |
| Patient-level variability | One synthetic morphology, one rate |
| Arrhythmia detection | No classifier exists to test |

These gaps are the reason Section 11 is longer than a typical limitations section. A test
suite of five cases is appropriate for a semester project and insufficient for a medical
device; the report says which is which.

## 9.7 Reproducing the verification

```matlab
cd testing
test_rpeak_detection
```

or, from a terminal without opening the desktop:

```bash
matlab -sd testing -batch "test_rpeak_detection"
```

The test function raises an error if any assertion fails, so a non-zero exit status is
sufficient for continuous integration. No test writes outside `testing/results/`.

# 10. Results and Discussion

## 10.1 Signal conditioning

The submitted report contains three figures that show the signal before and after each pass.
They are reproduced here as they appear in the submission.

![Original ECG record](images/01_original_ecg.png)

*Figure 5: Original single-lead ECG record as plotted by the submitted program. The baseline wanders and the trace carries visible high-frequency noise.*

![Signal after the first filtering pass](images/02_filtered_pass1.png)

*Figure 6: After the low-pass pass. High-frequency noise is attenuated; the baseline wander is still present.*

![Signal after the second filtering pass](images/03_filtered_pass2.png)

*Figure 7: After the high-pass pass. The baseline is centred and the R-peaks stand clear of the remaining content.*

The visual effect is what the design predicts: the first pass removes the fuzz on the trace
without changing the peak amplitudes, and the second flattens the slow oscillation without
introducing a phase shift at the peaks. Because both filters use `filtfilt`, the R-peak
positions in Figure 7 can be compared directly with Figure 5, and they align.

One detail is worth recording. The figures were captured from a MATLAB figure window with a
dark background, and the original image of Figure 5 has been contrast-inverted for print
legibility; the waveform is unchanged. This is noted so that a reader comparing the
repository image with the submitted screenshot is not misled.

## 10.2 Detected R-peaks

![Detected R-peaks on the conditioned record](images/05_detected_peaks_final.png)

*Figure 8: Detected R-peaks marked on the conditioned record, cropped from the submitted MATLAB desktop screenshot.*

The program printed 25 peak positions. Converting sample index `p` to time as
`(p − 1)/100` seconds gives the sequence in Table 14, with the RR interval to the previous
peak in the last column.

| # | Sample | Time (s) | RR (s) | # | Sample | Time (s) | RR (s) |
|---|---|---|---|---|---|---|---|
| 1 | 40 | 0.39 | — | 14 | 1241 | 12.40 | 1.01 |
| 2 | 128 | 1.27 | 0.88 | 15 | 1340 | 13.39 | 0.99 |
| 3 | 213 | 2.12 | 0.85 | 16 | 1437 | 14.36 | 0.97 |
| 4 | 295 | 2.94 | 0.82 | 17 | 1532 | 15.31 | 0.95 |
| 5 | 378 | 3.77 | 0.83 | 18 | 1630 | 16.29 | 0.98 |
| 6 | 466 | 4.65 | 0.88 | 19 | 1731 | 17.30 | 1.01 |
| 7 | 560 | 5.59 | 0.94 | 20 | 1825 | 18.24 | 0.94 |
| 8 | 657 | 6.56 | 0.97 | 21 | 1915 | 19.14 | 0.90 |
| 9 | 751 | 7.50 | 0.94 | 22 | 2001 | 20.00 | 0.86 |
| 10 | 844 | 8.43 | 0.93 | 23 | 2086 | 20.85 | 0.85 |
| 11 | 938 | 9.37 | 0.94 | 24 | 2183 | 21.82 | 0.97 |
| 12 | 1038 | 10.37 | 1.00 | 25 | 2276 | 22.75 | 0.93 |
| 13 | 1140 | 11.39 | 1.02 | | | | |

Table 14: The 25 R-peak positions printed by the submitted program, with derived times and RR intervals. Times and intervals are computed from the printed indices; they were not printed by the program.

## 10.3 RR interval statistics

From the 24 intervals in Table 14:

| Statistic | Value |
|---|---|
| Intervals | 24 |
| Span, first to last peak | 22.36 s |
| Mean RR | 0.932 s |
| Median RR | 0.940 s |
| Standard deviation | 0.059 s |
| Minimum RR | 0.82 s (≈ 73 bpm instantaneous) |
| Maximum RR | 1.02 s (≈ 59 bpm instantaneous) |
| Coefficient of variation | 6.3 % |

Table 15: RR statistics derived from the printed peak positions.

A standard deviation of 59 ms on a mean of 932 ms is unremarkable for a resting adult. It is
also not evidence of anything: the same number would be produced by a clean sinus arrhythmia
and by a detector whose peak placement jitters by half a sample. Separating the two requires
annotations. This is stated rather than resolved because the resolution is not available.

## 10.4 Detection accuracy

| Metric | Value | Reason |
|---|---|---|
| True positives | TBP | No annotation file |
| False positives | TBP | No annotation file |
| False negatives | TBP | No annotation file |
| Sensitivity (Se) | TBP | Requires TP and FN |
| Positive predictive value (PPV) | TBP | Requires TP and FP |
| F1-score | TBP | Requires Se and PPV |
| Mean absolute timing error | TBP | Requires reference peak positions |

Table 16: Accuracy metrics and why they cannot be reported.

This table is the honest core of the report. Every row is a quantity that a reader would
expect from a detector paper and that this project cannot supply. The temptation is to
substitute a plausible number — to assume that 25 peaks on a 22 s record is correct because
64 bpm is a normal rate. That inference is invalid: a detector that misses every other beat
on a 128 bpm rhythm also produces 64 bpm.

The only quantitative accuracy claim that can be made is about the implementation, and it is
the one in Section 9.4: on a signal with known peaks, the detector found all 27 and placed
each within one sample. That is a statement about the code, not about the record.

## 10.5 The two heart-rate values

| Quantity | Formula | Value |
|---|---|---|
| Reported average BPM | `M / (N/f_s/60)` | **67.00** |
| Interval-based BPM | `60 / mean(RR)` | **64.4** |
| Mean RR | `mean(diff(p))/f_s` | 0.932 s |
| Implied window for 67.00 bpm | `M × 60 / 67.00` | 22.39 s |

Table 17: Heart-rate estimates. The reported value is the one printed by the submitted program; the interval-based value is derived from the printed peak positions.

The 4 % difference is not a bug in either formula; it is a difference in what is being
measured. `60/mean(RR)` computes the average rate of the beats that were detected.
`M/(N/f_s/60)` computes the number of beats per unit of recording time, including the
fractional interval before the first beat and after the last.

For the two to agree, the window would have to begin and end exactly on beats. Here the
first peak is at 0.39 s and the last at 22.75 s, so the window includes 0.39 s of signal
before the first beat and an unknown amount after the last. The reported value of 67.00 bpm
implies a window of about 22.39 s: 25 beats in 22.39 s is 67.0 bpm. That is 4 ms longer
than the span between the first and last peak (22.36 s), which is consistent with a record
whose usable length is very close to the peak span but whose `N` is slightly larger — and
inconsistent with a 25 s record, which would give 60.0 bpm.

Because `N` was never printed, the exact reconstruction cannot be confirmed. What can be
said is that the two numbers are internally consistent with a window of roughly 22.4 s, that
the count formula is biased upward by the partial intervals at the edges, and that the
interval-based value is the one to quote when describing the rhythm. Both are printed by the
reconstruction, labelled, so that the discrepancy is visible to a reader instead of being
resolved silently by choosing one.

A practical recommendation follows for the future version: report `60/median(RR)` as the
rate, report `60/mean(RR)` alongside it, and report the count-based value only as a
sanity check on the record length. The median is preferable to the mean when a single
spurious detection could otherwise shift the average.

## 10.6 Console output

![Console output of the submitted run](images/06_output_console.png)

*Figure 9: Command window of the submitted run, showing the per-peak messages, the peak count and the average BPM.*

The output format is worth noting because it is the only part of the submitted work that
constitutes a machine-readable result. It prints one line per peak with the sample index,
then a summary with the count and the average. It does not print the RR intervals, the
record length, the threshold, or the filter settings — all of which a reader needs. The
reconstruction adds exactly these fields to the summary block (Section 7.7), which is a
documentation improvement rather than a change in the algorithm.

## 10.7 Discussion

**The pipeline is a measurement instrument, and it measures.** Given a conditioned record it
locates the dominant periodic peaks, converts their spacing to a rate, and presents the
result. On the submitted record the rate is about 64 bpm with a 59 ms spread, which is a
plausible resting rhythm. The conditioning stages do what they claim: the noise visible in
Figure 5 is gone in Figure 7 and the baseline is flat, with no visible shift in peak
position.

**The detector is the weak link.** A fixed threshold and a strict local-maximum rule have no
mechanism for rejecting a T wave, no mechanism for adapting to a gain change, and no
mechanism for recovering a clipped peak. On a clean single-lead record at rest these
weaknesses may never appear; on an ambulatory record they will. The comparison with Pan and
Tompkins [7] is not a comparison of equals: their band-pass emphasises the QRS band, their
derivative and squaring convert the decision into a slope test, their integration removes
the possibility of two detections within one QRS, and their adaptive thresholds track the
signal. Each of those stages exists to fix a specific failure that the local-maximum rule
exhibits.

**The title overstates the implementation.** "Detection and classification" describes a
system with a labelled output; what exists is a system with a rate output. The gap is not
rhetorical — it is the difference between a measurement that a clinician must interpret and
a decision that a clinician can act on. Section 12 specifies the work required to close it,
and the specification is deliberately concrete: features, datasets, splits, metrics, and an
acceptance criterion.

**What is genuinely achieved.** A complete, readable, executable pipeline; a documented
reconstruction of code that was otherwise lost; a reproducible test suite that verifies the
implementation; and a report that distinguishes what is known from what is assumed. For a
second-year project the last item is the most valuable, because it is the habit that
separates an engineer from a demonstrator.

# 11. Limitations

## 11.1 Register

| # | Limitation | Effect | Severity |
|---|---|---|---|
| L1 | Dataset and record not documented | Submitted numbers cannot be reproduced | High |
| L2 | No annotations | No sensitivity, PPV, F1 or timing error | High |
| L3 | No classifier | "Classification" in the title is unimplemented | High |
| L4 | Fixed absolute threshold | Detector fails if gain or lead changes | High |
| L5 | No refractory period by default | T waves and notched R waves can be double-counted | Medium |
| L6 | No derivative or integration stage | Slopes are not used; amplitude alone decides | Medium |
| L7 | 100 Hz sampling | QRS fine structure not resolvable; 50 Hz aliasing | Medium |
| L8 | Single lead | No spatial information; axis and infarct patterns invisible | Medium |
| L9 | Edge effects from `filtfilt` | First and last peaks lie in padded regions | Low |
| L10 | Rate label only | Bradycardia/tachycardia, not a rhythm diagnosis | Medium |
| L11 | No real-time or embedded path | Cannot be deployed on a monitor | Low (out of scope) |
| L12 | Single morphology in tests | Test signal does not exercise pathological shapes | Medium |

Table 18: Limitation register, ordered by effect on the validity of the reported result.

## 11.2 The three that matter

L1, L2 and L3 are not incidental. Each one removes a claim that the project title implies.

Without the record (L1) the reported 67.00 bpm is an assertion, not a measurement that
anyone else can check. Without annotations (L2) the word "detected" means "found a local
maximum", not "found a beat". Without a classifier (L3) the word "classification" has no
referent in the code at all.

The remaining limitations are ordinary engineering constraints that a longer project would
address in order. They are listed so that the boundary of the work is visible, not to
suggest that the work is other than what it is.

## 11.3 What would change the assessment

If an annotated record were added and the detector were evaluated against it, L2 would
become a number and L1 a citation. If the threshold were made adaptive and a refractory
period enabled, L4 and L5 would become measured performance rather than stated risk. If a
feature matrix and a trained classifier were added with a patient-wise split, L3 would
become a confusion matrix. None of these requires new hardware or a new language; all three
are software changes of a few hundred lines. That is the substance of Section 12.

# 12. Future Scope

## 12.1 Staged plan

| Stage | Work | Deliverable | Acceptance criterion |
|---|---|---|---|
| S1 | Identify and archive the source record | Provenance entry, archived signal | A third party can rerun the pipeline and obtain 67.00 bpm |
| S2 | Add annotations and a scoring script | TP/FP/FN, Se, PPV, F1 | Metrics reproducible from a command |
| S3 | Replace the detector with a Pan–Tompkins pipeline | Adaptive thresholds, 200 ms refractory | Se ≥ 99 %, PPV ≥ 99 % on MIT-BIH record 100 |
| S4 | Extract RR and morphological features | Feature matrix | Features computed for every annotated beat |
| S5 | Train and validate a classifier | Trained model, confusion matrix | Patient-wise split, macro-F1 reported |
| S6 | Package as an application | `ecgAnalyzer.mlapp` or App Designer UI | A user can load a record and read the result without the command window |
| S7 | Optional hardware path | AD8232 front end + MCU streaming | Live trace at 250 Hz with the same detector |

Table 19: Staged plan from reproducibility to classification. Each stage has an acceptance criterion so that progress is measurable.

## 12.2 Detection improvements

**Adaptive threshold.** Maintain running estimates of the signal and noise peak levels and
set the threshold as `noise + 0.25 × (signal − noise)`, updated after every accepted or
rejected candidate. This is the mechanism that lets Pan–Tompkins survive gain changes, and
it is the single highest-value change to the present detector.

**Refractory period.** Reject any candidate within 200 ms of an accepted peak — the
physiological minimum for two ventricular depolarisations. The parameter already exists in
`detect_rpeaks.m`; enabling it by default and validating the value is the remaining work.

**Band-pass emphasis.** Condition with a 5–15 Hz band-pass before detection rather than a
0.5–40 Hz pair. The QRS energy is concentrated in that band and the T wave is largely
excluded, which removes most false positives before any threshold is applied.

**Derivative, squaring and integration.** The full Pan–Tompkins chain converts the problem
from amplitude comparison to envelope detection, which is insensitive to the polarity of the
lead and to moderate baseline shifts.

## 12.3 Classification design

**Features.** RR-based: mean RR, SDNN, RMSSD, pNN50, and the ratio of the current RR to a
30-beat median. Morphological: QRS duration, R amplitude, QRS area, ST level, T amplitude.
Wavelet or PCA coefficients for the remaining shape variation, following [3]–[5].

**Classes.** Either the binary clinically useful split (normal / abnormal) or the five AAMI
groups (N, S, V, F, Q). The five-class problem is the standard benchmark but needs
sufficient data per class; the binary problem is the realistic first target.

**Classifiers.** A support vector machine with an RBF kernel as the baseline, k-nearest
neighbours as a sanity check, and a bagged ensemble of decision trees as the practical
choice for tabular features. Deep learning is deliberately not the first choice: with a few
thousand labelled beats, a well-featured classical model is easier to validate and to
explain.

**Evaluation.** Patient-wise split, not beat-wise: beats from the same record must not
appear in both training and test sets, or the reported accuracy is inflated. Report the
confusion matrix, per-class recall, macro-F1, and the area under the ROC curve for the
binary case. Report the number of records, not only the number of beats.

**Datasets.** MIT-BIH Arrhythmia for beat classification; PTB-XL for diagnostic statements;
both available from PhysioNet [8]. Check the licence before redistributing any derived
signal.

## 12.4 Deployment and hardware

The present system is a desktop analysis tool. A monitoring application would need an
analogue front end (the AD8232 is the common choice for a student prototype), an
microcontroller or single-board computer sampling at 250 Hz or more, and a transport
(serial, Bluetooth or Wi-Fi) to the analysis program. The detector would then run on a
streaming buffer rather than on a complete record, which changes the edge-handling
strategy: the filter state must be carried across buffers so that no beat is lost at a
buffer boundary.

This is the route by which the project's original framing — remote or continuous cardiac
monitoring — would be realised. It is out of scope for the present submission and is listed
so that the path is visible.

## 12.5 What is deliberately not proposed

A deep convolutional classifier trained on a few hundred beats, a "98 % accuracy" claim
without a patient-wise split, or a diagnosis label derived from heart rate alone would each
be easy to produce and would each be wrong. The plan above is slower and produces numbers
that mean something.

# 13. Conclusion

This project set out to build a MATLAB pipeline that conditions a single-lead ECG, locates
R-peaks, and reports heart rate, and it did so. On the submitted record the pipeline detects
25 peaks between samples 40 and 2276 and reports 67.00 bpm; recomputing from the printed
peak positions gives a mean RR of 0.932 s, or 64.4 bpm, and the report explains the 4 %
difference rather than concealing it.

The engineering contribution is not the arithmetic, which is short, but the reconstruction
and verification of a pipeline whose source had been lost. The rebuilt code reproduces the
submitted behaviour, isolates the values that could not be recovered as named parameters,
and passes five automated tests on a signal with known peak positions. A reader can clone
the repository, run one command, and see the pipeline work.

The honest limitation is that the project title promises classification and the code does
not deliver it. What exists is a rate measurement with a threshold label, not a diagnostic
system. The gap is documented in the limitations, quantified in the accuracy table where
every entry reads TBP, and addressed by a staged plan whose first two steps are to recover
the data and to score the detector against annotations.

For a fourth-semester mini project, that is the right outcome. The measurement chain works,
its failure modes are understood, and the path from a working demonstration to a validated
classifier is written down. The next version begins with a single question that this one
could not answer: which record was analysed, and what were its true R-peaks?

# 14. References

**[1]** A. Mahalakshmi, N. Nithya, and P. Nandhini, "Diagnosis of cardiovascular diseases
based on R-R interval using ECG signals," *International Journal of Engineering Research &
Technology (IJERT)*, vol. 3, no. 1, January 2014.

**[2]** S. P. Kulkarni and K. V. Kulhalli, "Automatic detection of heart disease using
discrete wavelet transform and artificial neural network," *International Journal of Modern
Trends in Engineering and Research (IJMTER)*.

**[3]** V. K. Srivastava and D. Prasad, "DWT-based feature extraction from ECG signal,"
*American Journal of Engineering Research (AJER)*, vol. 2, no. 3, pp. 44–50.

**[4]** R. Rodríguez, A. Mexicano, J. Bila, S. Cervantes, and R. Ponce, "Feature extraction of
electrocardiogram signals by applying adaptive threshold and principal component analysis,"
*Journal of Applied Research and Technology*.

**[5]** Q. Zhao and L. Zhang, "ECG feature extraction and classification using wavelet
transform and support vector machines," in *Proc. International Conference on Neural
Networks and Brain (ICNN&B '05)*, vol. 2, pp. 1089–1092, 2005.

**[6]** V. S. Chouhan and S. S. Mehta, "Total removal of baseline drift from ECG signal," in
*Proc. International Conference on Computing: Theory and Applications (ICCTA '07)*,
pp. 512–515, 2007.

**[7]** J. Pan and W. J. Tompkins, "A QRS detection algorithm," *IEEE Transactions on
Biomedical Engineering*, vol. BME-32, no. 3, pp. 230–236, March 1985.

**[8]** A. L. Goldberger et al., "PhysioBank, PhysioToolkit, and PhysioNet: components of a
new research resource for complex physiologic signals," *Circulation*, vol. 101, no. 23,
pp. e215–e220, 2000.

Entries [2]–[4] reproduce the metadata exactly as given in the submitted reference list;
volume, issue, page and year fields that were absent there are not invented here. An
annotated version of this list, with a note on what each reference contributes, is in
`docs/references/references.md`.
# Appendix A — Reconstructed Source Listing

The listings in this appendix are the files that were actually executed to produce the test
output in Section 9. They are reproduced verbatim from the repository; the copies in
`software/` and `testing/` are the authoritative versions.

<!-- CODE_APPENDIX -->

# Appendix B — Reconstruction Register

## B.1 Purpose

The submitted material did not include the `.m` source file. This register states, for every
element of the implementation, whether it was transcribed from the submission, reconstructed
from indirect evidence, or could not be recovered and is therefore a documented default.
Nothing in the code is presented as original unless it appears in the submitted screenshots.

## B.2 Register

| Element | Status | Evidence | Location |
|---|---|---|---|
| Scan loop `for k = 2:length(sig)-1` | Transcribed | Visible in editor screenshot | `detect_rpeaks.m` |
| Condition `sig(k)>sig(k-1) && sig(k)>sig(k+1) && sig(k)>T` | Transcribed | Visible in editor screenshot | `detect_rpeaks.m` |
| Per-peak message format | Transcribed | Visible in console screenshot | `ecg_rpeak_hr.m` (`VerbosePeaks`) |
| `fs = 100` | Transcribed | Printed in code and figure title | `ecg_rpeak_hr.m` defaults |
| `N = length(sig)` | Transcribed | Visible in editor screenshot | `compute_hr.m` call site |
| `BPM_avg = beat_count/(N/fs/60)` | Transcribed | Visible in editor screenshot | `compute_hr.m` (`hrFromCount`) |
| Threshold value `T` | TBP / reconstructed | Screenshot partially illegible; plotted range ≈ −0.2 to +0.5 | default `0.1`, configurable |
| Low-pass cut-off 40 Hz | Reconstructed | Inferred from the "filtered" figures; not in the visible code | default `LowpassHz` |
| High-pass cut-off 0.5 Hz | Reconstructed | Inferred from baseline behaviour in the figures | default `HighpassHz` |
| Filter order 2 | Reconstructed | Typical for the observed smoothing; not recoverable | default `FilterOrder` |
| `filtfilt` rather than `filter` | Reconstructed | Peaks do not shift between figures, which a causal filter would cause | `ecg_rpeak_hr.m` |
| File loading statement | Reconstructed | Not in the visible screenshot | `local_load` |
| Plot layout | Reconstructed | Rebuilt from the submitted figures | `local_plot` |
| The remainder of the original script | Not recoverable | No file submitted | replaced by documented modules |
| Record length `N` | TBP | Not printed; implied ≈ 22.4 s by the 67.00 bpm result | Section 10.5 |
| Dataset, record, lead | TBP | Not stated anywhere in the submission | Section 8.1 |

Table 20: Reconstruction register. "Transcribed" means present in the submitted screenshots; "Reconstructed" means inferred from indirect evidence and documented as such; "TBP" means not recoverable.

## B.3 Effect of the reconstruction on the reported result

The reconstruction is behaviourally faithful in the parts that determine the peak sequence:
the same scan rule, the same strict inequalities, the same sampling rate and the same
threshold semantics. It cannot reproduce the exact 67.00 bpm because that value depends on
`N`, which was not recorded, and on the exact record, which was not retained.

Where the reconstruction necessarily differs — filter cut-offs, order and the loading
statement — the difference is visible in the configuration table rather than hidden in the
code. A reader who obtains the original record can adjust those fields and compare.

## B.4 What would settle the register

The original `.m` file, the `.mat` or `.csv` record, and the console log including `N` would
move every TBP entry in Table 20 to "transcribed". Until then, the register is the most
precise statement of provenance that the available material supports.

# Appendix C — Project Data Sheet

| Field | Entry |
|---|---|
| **Project title** | Arrhythmia Detection and Classification using ECG with Machine Learning (MATLAB) |
| **Programme / semester** | B.Tech Electronics and Communication Engineering, Semester IV |
| **Institution** | Graphic Era (Deemed to be University), Dehradun |
| **Session** | 2025–26 |
| **Authors** | Priyanshu Bahuguna (2026429), Madan Singh (2026940) |
| **Guide** | To Be Provided |
| **Project type** | Software only; no hardware, PCB or component list |
| **Domain** | Biomedical signal processing |
| **Input** | Single-lead ECG, 100 Hz, `.mat` / `.csv` / `.txt` |
| **Output** | R-peak indices, RR intervals, heart rate (two estimators), rate label, figures |
| **Core algorithm** | Local maximum + fixed absolute threshold |
| **Preprocessing** | Butterworth low-pass 40 Hz, high-pass 0.5 Hz, zero-phase `filtfilt` |
| **Sampling rate** | 100 Hz (as reported) |
| **Record used** | To Be Provided |
| **Reported result** | 25 R-peaks, samples 40–2276, 67.00 bpm (count formula); 64.4 bpm (interval formula) |
| **Accuracy** | Not quantified — no annotations |
| **Machine learning** | Not implemented; specified in Section 12 |
| **Software required** | MATLAB R2020a+, Signal Processing Toolbox |
| **Tested on** | MATLAB R2025b, Windows 11 |
| **Automated tests** | 5 cases, 5 passed |
| **Source files** | 5 MATLAB files (4 functions, 1 runner) + 1 test file |
| **Lines of code** | Approximately 400 including comments |
| **Documentation** | README, installation guide, testing guide, references, provenance, this report |
| **Licence** | MIT for original code and documentation; see `THIRD_PARTY_NOTICES.md` |
| **Repository** | `ecg-arrhythmia-matlab` |
| **Known gaps** | Dataset identity, annotations, classifier, hardware path |

Table 21: Project data sheet, as required by the report format.

