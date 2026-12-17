# GitHub Publication Checklist

- [x] README with real project name, scope, features, architecture, structure, results, limitations, roadmap
- [x] LICENSE (MIT) and THIRD_PARTY_NOTICES.md
- [x] .gitignore (MATLAB/Windows/Office temp/Python/editor)
- [x] Installation and run instructions (INSTALLATION.md)
- [x] Testing notes and captured test log (testing/TESTING.md, testing/results/)
- [x] No secrets, passwords, tokens, or personal credentials committed
- [x] No machine-specific absolute paths in source code
- [x] Original data marked TBP (not fabricated); synthetic demo clearly labelled
- [x] Report provided in MD + DOCX + PDF
- [x] Diagrams and result figures included
- [x] Original submission archived with attribution notice
- [x] Code runs on a clean MATLAB install with Signal Processing Toolbox (verified R2025b)
- [ ] Replace placeholders: guide name, GitHub username in README clone URL, contributor roles
- [ ] Add the original ECG record (or document its public source) and re-run results
- [ ] Add annotated ground truth and compute Se/PPV/F1
- [ ] (Optional) add CI via MATLAB GitHub Actions for the test script

## GitHub repo settings (recommended)
- Description: MATLAB ECG preprocessing, R-peak detection, RR intervals, and heart-rate estimation (semester IV ECE mini project).
- Topics: matlab, ecg, signal-processing, iomedical-signal-processing, -peak-detection, heart-rate, ece, student-project
- Default branch: main
- License: MIT
- Visibility: public (as chosen)
