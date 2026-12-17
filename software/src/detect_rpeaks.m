function [peakIdx, peakVal] = detect_rpeaks(sig, threshold, minPeakDistance)
%DETECT_RPEAKS  Local-maximum R-peak detector.
%
%   This function reproduces the detection logic visible in the submitted
%   MATLAB screenshot: a sample k is accepted when it is strictly greater
%   than its two neighbours and strictly greater than a fixed absolute
%   threshold.  No derivative, squaring or adaptive threshold is applied.
%
%   [peakIdx, peakVal] = DETECT_RPEAKS(sig, threshold, minPeakDistance)
%
%   Inputs
%     sig             : single-lead ECG vector (any numeric type)
%     threshold       : absolute amplitude threshold (default 0.1)
%     minPeakDistance : minimum distance between accepted peaks, in samples
%                       (default 0 = original behaviour, no refractory rule)
%
%   Outputs
%     peakIdx         : column vector of sample indices (1-based)
%     peakVal         : signal value at each detected peak
%
%   Reconstruction note
%     The threshold value is not fully legible in the submitted screenshot.
%     The default of 0.1 is consistent with the plotted signal range
%     (approximately -0.2 to +0.5) and with the 25 peaks reported in the
%     submitted console output.  It is marked "To Be Provided" in the report.
%
%   See also COMPUTE_HR, ECG_RPEAK_HR.

if nargin < 2 || isempty(threshold)
    threshold = 0.1;
end
if nargin < 3 || isempty(minPeakDistance)
    minPeakDistance = 0;
end

sig = double(sig(:));
n = numel(sig);

if n < 3
    peakIdx = zeros(0, 1);
    peakVal = zeros(0, 1);
    return;
end

cand = zeros(0, 1);
for k = 2:n-1
    if (sig(k) > sig(k-1)) && (sig(k) > sig(k+1)) && (sig(k) > threshold)
        cand(end+1, 1) = k; %#ok<AGROW>
    end
end

% Optional refractory period.  Kept disabled by default so that the
% reconstructed pipeline reproduces the submitted algorithm exactly.
if minPeakDistance > 0 && ~isempty(cand)
    keep = false(size(cand));
    lastAccepted = -inf;
    for i = 1:numel(cand)
        if cand(i) - lastAccepted >= minPeakDistance
            keep(i) = true;
            lastAccepted = cand(i);
        end
    end
    cand = cand(keep);
end

peakIdx = cand;
peakVal = sig(peakIdx);
end
