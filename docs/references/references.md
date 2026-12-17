# References and Annotated Bibliography

The list below reproduces the references from the submitted report with corrected
formatting. Entries whose year, volume or pages were not present in the submitted list
are marked explicitly; no missing metadata has been invented.

The present project implements **preprocessing, R-peak detection, RR intervals and heart
rate only**. References on wavelet features, PCA, ANN and SVM are included as background
for the planned classification stage.

---

## Primary references (from the submitted report)

**[1]** A. Mahalakshmi, N. Nithya, and P. Nandhini, "Diagnosis of cardiovascular diseases
based on R-R interval using ECG signals," *International Journal of Engineering Research
& Technology (IJERT)*, vol. 3, no. 1, January 2014.

> Uses R-R interval information for cardiovascular disease diagnosis. Motivates the
> RR-interval stage implemented in this project.

**[2]** S. P. Kulkarni and K. V. Kulhalli, "Automatic detection of heart disease using
discrete wavelet transform and artificial neural network," *International Journal of
Modern Trends in Engineering and Research (IJMTER)*.

> Combines wavelet decomposition with an artificial neural network. Volume, issue and
> year were not stated in the submitted reference list.
> *Not implemented in this project.*

**[3]** V. K. Srivastava and D. Prasad, "DWT-based feature extraction from ECG signal,"
*American Journal of Engineering Research (AJER)*, vol. 2, no. 3, pp. 44–50.

> Describes wavelet-based feature extraction for ECG. Year was not stated in the
> submitted reference list.
> *Not implemented in this project.*

**[4]** R. Rodríguez, A. Mexicano, J. Bila, S. Cervantes, and R. Ponce, "Feature extraction
of electrocardiogram signals by applying adaptive threshold and principal component
analysis," *Journal of Applied Research and Technology*.

> Adaptive thresholding and PCA for ECG feature extraction. Volume, pages and year were
> not stated in the submitted reference list.
> *The adaptive threshold is relevant to the planned detector improvement; it is not
> implemented here.*

**[5]** Q. Zhao and L. Zhang, "ECG feature extraction and classification using wavelet
transform and support vector machines," in *Proc. International Conference on Neural
Networks and Brain (ICNN&B '05)*, vol. 2, pp. 1089–1092, 2005.

> Wavelet features with an SVM classifier. Background for the planned machine-learning
> extension.
> *Not implemented in this project.*

**[6]** V. S. Chouhan and S. S. Mehta, "Total removal of baseline drift from ECG signal,"
in *Proc. International Conference on Computing: Theory and Applications (ICCTA '07)*,
pp. 512–515, 2007.

> Baseline-drift removal, the objective of the second preprocessing pass used here.

---

## Additional references (standard works cited in the report)

**[7]** J. Pan and W. J. Tompkins, "A QRS detection algorithm," *IEEE Transactions on
Biomedical Engineering*, vol. BME-32, no. 3, pp. 230–236, March 1985.

> The reference QRS-detection pipeline (band-pass, derivative, squaring, moving-window
> integration, adaptive thresholds). Used in the report as the benchmark for the planned
> detector upgrade.

**[8]** A. L. Goldberger et al., "PhysioBank, PhysioToolkit, and PhysioNet: components of a
new research resource for complex physiologic signals," *Circulation*, vol. 101, no. 23,
pp. e215–e220, 2000.

> Public resource for annotated physiological signals. Recommended source for the future
> validation dataset. **It is not claimed that this project used PhysioNet data** — the
> original record is unrecorded (To Be Provided).

---

## Citation notes

- Reference [2] uses the spelling **"discrete"**; the submitted report had "discreet".
- Reference [4] author names were cleaned of PDF copy-paste artefacts.
- Links to "Google Scholar" and "CrossRef" that appeared in the submitted reference list
  were removed; they are not part of a citation.
- No DOI has been added unless it was present in the submitted material.
