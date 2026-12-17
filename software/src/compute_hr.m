function m = compute_hr(peakIdx, fs, nSamples)
%COMPUTE_HR  RR intervals and heart rate from R-peak locations.
%
%   m = COMPUTE_HR(peakIdx, fs, nSamples)
%
%   Inputs
%     peakIdx  : R-peak sample indices (vector)
%     fs       : sampling frequency in Hz
%     nSamples : total number of samples in the analysed record
%
%   Outputs (struct)
%     numPeaks    : number of detected R-peaks
%     rr          : RR intervals in seconds
%     meanRR      : mean RR interval (s)
%     hrFromRR    : 60 / meanRR (bpm)        <- average instantaneous HR
%     hrFromCount : numPeaks / duration * 60 <- formula used in the
%                   submitted script (beats counted over the whole window)
%     minRR, maxRR: shortest and longest RR interval (s)
%     durationSec : analysed record length (s)
%
%   The two heart-rate estimates differ by roughly one RR interval because
%   N peaks span N-1 intervals.  Both are reported so that the difference is
%   visible instead of hidden; see the report, Section 11.5.

peakIdx = peakIdx(:);
rr = diff(peakIdx) / fs;

m.numPeaks    = numel(peakIdx);
m.rr          = rr;
m.durationSec = nSamples / fs;

if isempty(rr)
    m.meanRR      = NaN;
    m.hrFromRR    = NaN;
    m.minRR       = NaN;
    m.maxRR       = NaN;
else
    m.meanRR   = mean(rr);
    m.hrFromRR = 60 / m.meanRR;
    m.minRR    = min(rr);
    m.maxRR    = max(rr);
end

m.hrFromCount = numel(peakIdx) / m.durationSec * 60;
end
