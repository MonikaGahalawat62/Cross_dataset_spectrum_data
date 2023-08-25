% defined parameters
code_try = 5;
config = "1_bdi";
segment_length = 5;
frame_per_second = 25;

% base path - common to input and output folder
base_path = "./../Cdg_files_try" + code_try + "_seg" + segment_length + ...
"_fps" + frame_per_second + "/";
% input folder path - folder containing the csv files
initial_path = base_path+"4_kineme_input_features_"+code_try+"_"+...
    segment_length+"_"+frame_per_second+"/configs_try"+code_try+"_seg"+...
    segment_length+"_fps"+frame_per_second+"_csv/configs"+config+"_csv_"+...
    code_try+"_"+segment_length+"_"+frame_per_second+"/";
% output folder path - folder containing the mat files
output_path = base_path+"4_kineme_input_features_"+code_try+"_"+...
    segment_length+"_"+frame_per_second+"/configs_try"+code_try+"_seg"+...
    segment_length+"_fps"+frame_per_second+"_mat/configs"+config+"_mat_"+...
    code_try+"_"+segment_length+"_"+frame_per_second+"/";

% reading the csv files from input folder - to create structure for the
% test files
% train related data is commented - as not creating any train files
% train_data = readmatrix(initial_path + "train_kineme_data_ts"+segment_length+".csv");
% train_id = readmatrix(initial_path + "train_time_series_ts"+segment_length+".csv");
% train_label = readmatrix(initial_path + "train_labels_ts"+segment_length+".csv");

% verify the test files path
test_data = readmatrix(initial_path + "test_kineme_data_ts"+segment_length+".csv");
test_id = readmatrix(initial_path + "test_time_series_ts"+segment_length+".csv");
test_label = readmatrix(initial_path + "test_labels_ts"+segment_length+".csv");
a = 'pat';
b = 'con';
C = char(a,b);

% creating a structure using the test data
% trainHMData = struct('emotionNames',C,'emotion',train_label,'timeSeriesId',train_id,'data',train_data);
testHMData = struct('emotionNames',C,'emotion',test_label,'timeSeriesId',test_id,'data',test_data);

% saving the test files in the output folder
% train_save_path = output_path + 'trainHMData_ts'+segment_length+'.mat';
test_save_path = output_path + 'testHMData_ts'+segment_length+'.mat';
% save(train_save_path,'trainHMData');
save(test_save_path,'testHMData');
