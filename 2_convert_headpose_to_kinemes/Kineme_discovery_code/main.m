% Parameters for discovering kinemes
code_try = 5;
nmf_rank = 20;
nKinemes = 16;
config = "1_bdi";
segment_length = 5;
frame_per_second = 25;

% base path defines the common path for both input and output files
base_path = "/home/s444046/Desktop/Contri_2/Cdg_matlab_code_updated/";
% folder containing the test input files in .mat format
input_path = base_path +"Models/";
% output folder to save the test kineme files created in .mat format
output_path = base_path +"Output/";

% path to the actual input files containing the head pose segments in .mat
% format
% train_path = input_path + "trainHMData_ts"+segment_length+".mat";
test_path = input_path + "testHMData_ts"+segment_length+".mat";
% path to trained nmfDecomp file and trainGMM model
train_nmf_model_path = input_path + "trainNMFDecomp.mat";
train_gmm_model = input_path + "trainedGMModel.mat";

% actual output files containing the kineme representation for test file
% train_output_path = output_path + "train_kineme_seq_ts"+segment_length+ ...
% "_"+nmf_rank+"nk"+num_kinemes+".mat";
test_output_path = output_path + "test_kineme_seq11_ts"+segment_length+ ...
"_"+nmf_rank+"nk"+nKinemes+".mat";

% load the files
load(train_nmf_model_path);
load(train_gmm_model);
load(test_path);


% call to representation function
[testKinemeSequence] = representation(trainNMFDecomp, GMModel, ...
    testHMData, nKinemes, output_path);
save(test_output_path, "testKinemeSequence")

