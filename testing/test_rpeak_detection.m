function test_rpeak_detection()
%TEST_RPEAK_DETECTION  Regression tests for the R-peak / HR pipeline.
%
%   Run from MATLAB:
%       cd testing
%       test_rpeak_detection
%
%   The tests use a synthetic ECG with known R-peak positions, so they can
%   be executed without the project's original (unavailable) ECG record.
%   They verify localisation accuracy, heart-rate arithmetic and graceful
%   behaviour when the threshold is set above the signal amplitude.

here = fileparts(mfilename('fullpath'));
addpath(fullfile(here, '..', 'software', 'src'));

fprintf('\n=== ECG R-peak pipeline tests ===\n');
passed = 0;
failed = 0;

% ------------------------------------------------------------------
% Test 1: detection on a clean synthetic record
% ------------------------------------------------------------------
fs = 100;
[sig, trueIdx] = make_synthetic_ecg(fs, 25, 0.93, 7);
res = ecg_rpeak_hr('', struct( ...
    'Signal', sig, 'SamplingFrequency', fs, ...
    'MakePlots', false, 'SaveFigures', false, 'VerbosePeaks', false, 'Quiet', true));

nOk   = res.numPeaks == numel(trueIdx);
err   = NaN;
if res.numPeaks == numel(trueIdx)
    err = max(abs(res.peakIdx - trueIdx));
end
locOk = err <= 2;                       % +/- 20 ms at 100 Hz
hrOk  = abs(res.hrFromRR - 60/0.93) < 2; % expected ~64.5 bpm

[passed, failed] = report('peak count matches ground truth', nOk, ...
    sprintf('expected %d, detected %d', numel(trueIdx), res.numPeaks), passed, failed);
[passed, failed] = report('peak localisation within +/- 2 samples', locOk, ...
    sprintf('max error = %s sample(s)', num2str(err)), passed, failed);
[passed, failed] = report('heart rate from mean RR', hrOk, ...
    sprintf('%.2f bpm (expected %.2f)', res.hrFromRR, 60/0.93), passed, failed);

% ------------------------------------------------------------------
% Test 2: RR/HR arithmetic on a known peak train
% ------------------------------------------------------------------
peaks = (1:100:901)';            % 10 peaks, 9 intervals of 1 s
m = compute_hr(peaks, 100, 1000);
arithOk = abs(m.meanRR - 1.0) < 1e-12 && ...
          abs(m.hrFromRR - 60) < 1e-12 && ...
          abs(m.hrFromCount - 60) < 1e-12;
[passed, failed] = report('RR/HR arithmetic', arithOk, ...
    sprintf('meanRR=%.3f s, HR_RR=%.1f, HR_count=%.1f', ...
            m.meanRR, m.hrFromRR, m.hrFromCount), passed, failed);

% ------------------------------------------------------------------
% Test 3: threshold above signal maximum -> no detections
% ------------------------------------------------------------------
rHigh = ecg_rpeak_hr('', struct( ...
    'Signal', sig, 'SamplingFrequency', fs, 'Threshold', 5, ...
    'MakePlots', false, 'SaveFigures', false, 'Quiet', true));
highOk = rHigh.numPeaks == 0;
[passed, failed] = report('high threshold yields no peaks', highOk, ...
    sprintf('detected %d', rHigh.numPeaks), passed, failed);

% ------------------------------------------------------------------
% Summary
% ------------------------------------------------------------------
fprintf('--------------------------------\n');
fprintf('TOTAL: %d passed, %d failed\n', passed, failed);
if failed > 0
    error('test_rpeak_detection:failed', '%d test(s) failed.', failed);
end
end

% ======================================================================
function [passed, failed] = report(name, ok, detail, passed, failed)
if ok
    fprintf('[PASS] %-42s %s\n', name, detail);
    passed = passed + 1;
else
    fprintf('[FAIL] %-42s %s\n', name, detail);
    failed = failed + 1;
end
end
