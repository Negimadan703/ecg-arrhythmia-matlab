function [sig, truePeakIdx, t] = make_synthetic_ecg(fs, durationSec, rrMean, seed)
%MAKE_SYNTHETIC_ECG  Reproducible synthetic ECG for demos and unit tests.
%
%   [sig, truePeakIdx, t] = MAKE_SYNTHETIC_ECG(fs, durationSec, rrMean, seed)
%
%   The waveform is built from Gaussian P, Q, R, S and T components plus a
%   slow baseline wander and low-level noise.  It is NOT patient data and
%   must not be used as a substitute for the project's original ECG record.
%   It exists only so that the repository can be executed and regression
%   tested without the (unavailable) source recording.
%
%   Defaults: fs = 100 Hz, durationSec = 25 s, rrMean = 0.93 s, seed = 7.

if nargin < 1 || isempty(fs),          fs = 100;        end
if nargin < 2 || isempty(durationSec), durationSec = 25; end
if nargin < 3 || isempty(rrMean),      rrMean = 0.93;   end
if nargin < 4 || isempty(seed),        seed = 7;        end

t = (0:1/fs:durationSec - 1/fs)';
sig = zeros(size(t));

% Local stream: does not disturb the caller's global RNG state.
rs = RandStream('mt19937ar', 'Seed', seed);
jitter = 0.03 * randn(rs, 200, 1);

beatTimes = zeros(0, 1);
beatTimes(end+1, 1) = 0.40;
while beatTimes(end) < durationSec - 0.3
    rr = rrMean * (1 + jitter(numel(beatTimes)));
    beatTimes(end+1, 1) = beatTimes(end) + rr; %#ok<AGROW>
end

gauss = @(x, mu, sigma, amp) amp .* exp(-0.5 .* ((x - mu) ./ sigma).^2);

for i = 1:numel(beatTimes)
    r = beatTimes(i);
    sig = sig + gauss(t, r - 0.16, 0.025,  0.05);   % P wave
    sig = sig + gauss(t, r - 0.02, 0.008, -0.06);   % Q wave
    sig = sig + gauss(t, r,        0.011,  0.50);   % R wave
    sig = sig + gauss(t, r + 0.03, 0.010, -0.10);   % S wave
    sig = sig + gauss(t, r + 0.28, 0.045,  0.08);   % T wave
end

sig = sig + 0.010 * sin(2 * pi * 0.30 * t) ...
          + 0.006 * sin(2 * pi * 0.10 * t) ...
          + 0.004 * randn(rs, numel(t), 1);

truePeakIdx = round(beatTimes * fs) + 1;
truePeakIdx = truePeakIdx(truePeakIdx >= 1 & truePeakIdx <= numel(sig));
end
