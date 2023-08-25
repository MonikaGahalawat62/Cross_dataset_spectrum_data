% This code finds the kineme sequence representation of head motion time series data set
% ==============================================================================
% function [trainKinemeSequence, testKinemeSequence] =...
%         representation( trainHMData, testHMData, nKinemes, plot_kinemes )
% ------------------------------------------------------------------------------
% Input:
%   trainHMData      : structured training head motion time series data
%   testHMData       : structured test head motion time series data
%   nKinemes         : number of kinemes or number of GMM clusters.
%   plot_kinemes     : logical. 1 if wants to plot kinemes.
%
% Output:
%   trainKinemeSequence  : structered data. contains kineme sequence representation of the training data
%   testKinemeSequence   : structered data. contains kineme sequence representation of the test data
% ------------------------------------------------------------------------------
% Author: Atanu Samanta (PhD Student IITK)
% ==============================================================================

function [testKinemeSequence] =...
         representation( trainNMFDecomp, GMModel, testHMData, nKinemes, output_path)

%     get the trainW matrix from the nmf decomposition from the train data
    trainW = trainNMFDecomp.W;
    % testing
    % ----------------------------------------------------------------------
    % nmf coefficient of the test data
    testNMFCoeffs = nmfCoeffsTestData(trainW, testHMData);
    % save('testNMFCoeffs.mat','testNMFCoeffs');
    % generate kineme sequence for the test data
    testKinemeSequence = getKinemeSequence(GMModel, testNMFCoeffs);
end
% ==============================================================================

function kinemeSequence = getKinemeSequence(GMModel, nmfDecomp)

    % nmf coefficients
    H = nmfDecomp.H;

    % cluster NMF coefficients
    k = cluster( GMModel, H' );  % cluster labels i.e., kineme for all each coeeficients

    timeSeriesId = nmfDecomp.timeSeriesId;

    uniqId = unique(timeSeriesId,'stable');
    % uniqEm = unique(nmfDecomp.emotion, 'stable');
    emotion = zeros(1,length(uniqId));
    for i = 1:length(uniqId)
        emotion(i) = unique(nmfDecomp.emotion(timeSeriesId==uniqId(i)), 'stable');
    end

    numTimeSeries = length(uniqId);
%     disp(numTimeSeries)
    numSeg = length(timeSeriesId)/numTimeSeries;
%     disp(numSeg);

%     ks = reshape(k, numSeg, numTimeSeries);   % kineme sequence for all time series
%     kineme sequence returned
    kinemeSequence = struct('emotionNames',nmfDecomp.emotionNames,'emotion',emotion,'timeSeriesId',uniqId,'kinemeSequence',k);

end
