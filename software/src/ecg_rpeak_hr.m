function results = ecg_rpeak_hr(dataFile, cfg)
%ECG_RPEAK_HR  ECG preprocessing, R-peak detection and heart-rate estimation.
%
%   results = ECG_RPEAK_HR() runs the pipeline on a synthetic demo signal.
%   results = ECG_RPEAK_HR(dataFile) loads a record from dataFile.
%   results = ECG_RPEAK_HR(dataFile, cfg) overrides the default settings.
%
%   Supported inputs
%     .mat  containing a variable named sig, ecg or ECG (first vector found)
%     .csv  / .txt  numeric matrix; the first column is used as the signal
%
%   cfg fields (all optional)
%     SamplingFrequency : Hz (default 100, as reported in the project)
%     LowpassHz         : low-pass cut-off in Hz (default 40)
%     HighpassHz        : high-pass cut-off in Hz (default 0.5)
%     FilterOrder       : Butterworth order per stage (default 2)
%     Threshold         : fixed absolute R-peak threshold (default 0.1)
%     MinPeakDistance   : refractory period in seconds (default 0 = off)
%     Signal            : supply a vector directly, bypassing file loading
%     DemoDuration      : seconds of synthetic signal (default 25)
%     MakePlots         : draw the analysis figure (default true)
%     SaveFigures       : write PNG output (default false)
%     OutputDir         : destination for saved figures
%     VerbosePeaks      : print one line per detected peak (default false;
%                         set true to reproduce the submitted console log)
%
%   The preprocessing cut-offs, the threshold value and the exact original
%   script are not fully recoverable from the submitted screenshots.  Those
%   values are marked "To Be Provided" in the report and are configurable
%   here.  Everything else follows the submitted implementation.
%
%   Requires: Signal Processing Toolbox (designfilt, filtfilt).
%
%   See also DETECT_RPEAKS, COMPUTE_HR, MAKE_SYNTHETIC_ECG.

if nargin < 1 || isempty(dataFile)
    dataFile = '';
end
if nargin < 2 || isempty(cfg)
    cfg = struct();
end
cfg = local_defaults(cfg);

[sig, fs, source] = local_load(dataFile, cfg);
n = numel(sig);
t = (0:n-1)' / fs;

% ------------------------------------------------------------------
% Stage 1 and 2: two-pass preprocessing
%   Pass 1 removes high-frequency noise (low-pass).
%   Pass 2 removes baseline drift (high-pass).
%   filtfilt is used so that the filter does not shift the R-peaks.
% ------------------------------------------------------------------
dLp   = designfilt('lowpassiir',  'FilterOrder', cfg.FilterOrder, ...
                   'HalfPowerFrequency', cfg.LowpassHz, 'SampleRate', fs);
pass1 = filtfilt(dLp, sig);

dHp   = designfilt('highpassiir', 'FilterOrder', cfg.FilterOrder, ...
                   'HalfPowerFrequency', cfg.HighpassHz, 'SampleRate', fs);
pass2 = filtfilt(dHp, pass1);

% ------------------------------------------------------------------
% Stage 3: R-peak detection
% ------------------------------------------------------------------
minDistSamples = round(cfg.MinPeakDistance * fs);
[peakIdx, peakVal] = detect_rpeaks(pass2, cfg.Threshold, minDistSamples);

% ------------------------------------------------------------------
% Stage 4: RR intervals and heart rate
% ------------------------------------------------------------------
m = compute_hr(peakIdx, fs, n);

if m.hrFromCount < 60
    rhythm = 'BRADYCARDIA (< 60 bpm)';
elseif m.hrFromCount > 100
    rhythm = 'TACHYCARDIA (> 100 bpm)';
else
    rhythm = 'NORMAL RANGE (60-100 bpm)';
end

results = struct();
results.source        = source;
results.fs            = fs;
results.nSamples      = n;
results.signal        = sig;
results.filtered      = pass2;
results.pass1         = pass1;
results.peakIdx       = peakIdx;
results.peakVal       = peakVal;
results.numPeaks      = m.numPeaks;
results.rr            = m.rr;
results.meanRR        = m.meanRR;
results.hrFromRR      = m.hrFromRR;
results.hrFromCount   = m.hrFromCount;
results.minRR         = m.minRR;
results.maxRR         = m.maxRR;
results.durationSec   = m.durationSec;
results.rhythm        = rhythm;
results.config        = cfg;

if cfg.VerbosePeaks
    for i = 1:numel(peakIdx)
        fprintf('Prominent peak found at sample: %d\n', peakIdx(i));
    end
end

if ~cfg.Quiet
    fprintf('\n--- Results ---\n');
fprintf('Signal source      : %s\n', source);
fprintf('Sampling frequency : %g Hz\n', fs);
fprintf('Samples            : %d (%.2f s)\n', n, m.durationSec);
fprintf('R-peaks detected   : %d\n', m.numPeaks);
if m.numPeaks >= 2
    fprintf('Mean RR interval   : %.3f s (min %.3f, max %.3f)\n', ...
            m.meanRR, m.minRR, m.maxRR);
    fprintf('HR = 60/mean(RR)   : %.2f bpm\n', m.hrFromRR);
end
fprintf('HR = beats/window  : %.2f bpm  [submitted formula]\n', m.hrFromCount);
fprintf('Rhythm             : %s\n', rhythm);
    fprintf('--------------------\n');
end

if cfg.MakePlots
    local_plot(results, cfg);
end
end

% ======================================================================
function cfg = local_defaults(cfg)
defaults = struct( ...
    'SamplingFrequency', 100, ...
    'LowpassHz',         40, ...
    'HighpassHz',        0.5, ...
    'FilterOrder',       2, ...
    'Threshold',         0.1, ...
    'MinPeakDistance',   0, ...
    'Signal',            [], ...
    'DemoDuration',      25, ...
    'MakePlots',         true, ...
    'SaveFigures',       false, ...
    'OutputDir',         fullfile(fileparts(mfilename('fullpath')), 'output'), ...
    'VerbosePeaks',      false, ...
    'Quiet',             false);

names = fieldnames(defaults);
for i = 1:numel(names)
    if ~isfield(cfg, names{i})
        cfg.(names{i}) = defaults.(names{i});
    end
end
end

% ======================================================================
function [sig, fs, source] = local_load(dataFile, cfg)
fs = cfg.SamplingFrequency;

if ~isempty(cfg.Signal)
    sig = cfg.Signal;
    source = 'vector supplied through cfg.Signal';
elseif ~isempty(dataFile) && isfile(dataFile)
    [~, ~, ext] = fileparts(dataFile);
    switch lower(ext)
        case '.mat'
            S = load(dataFile);
            names = {'sig', 'ecg', 'ECG', 'signal'};
            sig = [];
            for i = 1:numel(names)
                if isfield(S, names{i})
                    sig = S.(names{i});
                    break;
                end
            end
            if isempty(sig)
                error('ecg_rpeak_hr:noSignalVariable', ...
                      '%s does not contain sig, ecg, ECG or signal.', dataFile);
            end
        case {'.csv', '.txt', '.dat'}
            M = readmatrix(dataFile);
            if isempty(M)
                error('ecg_rpeak_hr:emptyFile', 'No numeric data in %s.', dataFile);
            end
            sig = M(:, 1);   % first column = lead
        otherwise
            error('ecg_rpeak_hr:unsupportedFormat', ...
                  'Unsupported file type "%s". Use .mat, .csv or .txt.', ext);
    end
    source = dataFile;
else
    [sig, ~, ~] = make_synthetic_ecg(fs, cfg.DemoDuration, 0.93);
    source = 'SYNTHETIC demo signal (no data file supplied)';
    warning('ecg_rpeak_hr:demoSignal', ...
        ['No ECG file supplied. Running on a synthetic demo signal.\n' ...
         'These results are NOT the project results. See README.md.']);
end

sig = double(sig(:));
sig = sig(~isnan(sig));
if numel(sig) < 10
    error('ecg_rpeak_hr:tooShort', 'Signal is too short for analysis.');
end
end

% ======================================================================
function local_plot(results, cfg)
fig = figure('Name', 'ECG R-peak detection', 'Color', 'w', ...
             'Position', [100 100 1000 720]);
tiledlayout(3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');

nexttile;
plot((0:results.nSamples-1)/results.fs, results.signal, 'Color', [0.35 0.35 0.35]);
grid on; box off;
ylabel('Amplitude');
title('Original ECG signal');
subtitle(sprintf('Source: %s', results.source));

nexttile;
plot((0:results.nSamples-1)/results.fs, results.filtered, 'Color', [0.00 0.30 0.55]);
hold on;
plot((results.peakIdx-1)/results.fs, results.peakVal, 'rv', ...
     'MarkerFaceColor', 'r', 'MarkerSize', 5);
grid on; box off;
ylabel('Amplitude');
title(sprintf('Filtered ECG with %d detected R-peaks', results.numPeaks));
legend({'Filtered ECG', 'R-peaks'}, 'Location', 'northeast');

nexttile;
if numel(results.rr) >= 2
    plot((results.peakIdx(2:end)-1)/results.fs, results.rr, '-o', ...
         'Color', [0.00 0.30 0.55], 'MarkerSize', 3, 'MarkerFaceColor', 'w');
    ylabel('RR interval (s)');
    xlabel('Time (s)');
    title(sprintf('RR intervals - mean %.3f s, HR %.1f bpm', ...
                  results.meanRR, results.hrFromRR));
else
    text(0.5, 0.5, 'Not enough peaks for an RR series', ...
         'Units', 'normalized', 'HorizontalAlignment', 'center');
    axis off;
end
grid on; box off;

if cfg.SaveFigures
    if ~isfolder(cfg.OutputDir)
        mkdir(cfg.OutputDir);
    end
    exportgraphics(fig, fullfile(cfg.OutputDir, 'ecg_analysis.png'), ...
                   'Resolution', 200);
    fprintf('Figure saved to %s\n', fullfile(cfg.OutputDir, 'ecg_analysis.png'));
end
end
