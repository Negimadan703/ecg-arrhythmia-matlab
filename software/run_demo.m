function run_demo(dataFile)
%RUN_DEMO  One-click demonstration of the ECG R-peak / heart-rate pipeline.
%
%   RUN_DEMO runs the pipeline on the built-in synthetic signal so that the
%   repository can be evaluated without the original (unavailable) ECG
%   record.  RUN_DEMO(FILE) analyses a real record instead (.mat/.csv/.txt).
%
%   The synthetic signal is clearly reported as such in the console output.

if nargin < 1
    dataFile = '';
end

here = fileparts(mfilename('fullpath'));
addpath(fullfile(here, 'src'));

ecg_rpeak_hr(dataFile, struct('MakePlots', true));
end
