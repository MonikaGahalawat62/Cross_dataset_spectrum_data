% parameters defined
code_try = 5;
config = "1_bdi";
segment_length = 5;
frame_per_second = 25;

% base path - common to input and output folder
base_path = "./../Cdg_files_try" + code_try + "_seg" + segment_length + ...
"_fps" + frame_per_second + "/";
% input folder path - folder containing the csv files
initial_path = base_path +"5_entire_kinemes_"+code_try+"_"+...
    segment_length+"_"+frame_per_second+"/entire_kineme_configs_try"+code_try+"_seg"+...
    segment_length+"_fps"+frame_per_second+"_mat/ek_configs"+config+"_mat_"+...
    code_try+"_"+segment_length+"_"+frame_per_second+"/";
% output folder path - folder containing the mat files
output_path =  base_path +"5_entire_kinemes_"+code_try+"_"+...
    segment_length+"_"+frame_per_second+"/entire_kineme_configs_try"+code_try+"_seg"+...
    segment_length+"_fps"+frame_per_second+"_csv/ek_configs"+config+"_csv_"+...
    code_try+"_"+segment_length+"_"+frame_per_second+"/";


% train_file_path=initial_path+"train_kineme_seq_ts"+segment_length+"_"+nmf_rank+"nk"+num_kinemes+".mat";
% train_output_path=output_path + 'train_kinemes_ts'+segment_length+'_'+nmf_rank+'nk'+num_kinemes+'.csv';
% train_file = load(train_file_path);
% disp(train_file)
%  
% int_value = getfield(train_file, 'trainKinemeSequence');
% train_kineme_seq = getfield(int_value, 'kinemeSequence');
% 
% writematrix(train_kineme_seq,train_output_path) 

% path to the actual mat and csv file to be created
test_file_path = initial_path +"test_kineme_seq_ts"+segment_length+"_"+nmf_rank+"nk"+num_kinemes+".mat";
test_output_path = output_path + 'test_kinemes_ts'+segment_length+'_'+nmf_rank+'nk'+num_kinemes+'.csv';
test_file = load(test_file_path);
disp(test_file)
 
int_value_test = getfield(test_file, 'testKinemeSequence');
test_kineme_seq = getfield(int_value_test, 'kinemeSequence');

writematrix(test_kineme_seq,test_output_path) 

% kinemes_path = initial_path + "kineme_values_ts"+segment_length+"_"+nmf_rank+"nk"+num_kinemes+".mat";
% kineme_output_path = output_path + "kineme_values_ts"+segment_length+"_"+nmf_rank+"nk"+num_kinemes+".csv";
% % kinemes_path = initial_path + "kineme_values_16_" + data_ver + "_" + date_val + ".mat";
% % output_path = initial_path + 'kineme_values_' + data_ver + '_' + date_val + '.csv';
% kinemes_file = load(kinemes_path);

% int_value_test = getfield(kinemes_file, 'kinemes');
% writematrix(int_value_test, kineme_output_path)
% test_kineme_seq = getfield(int_value_test, 'kinemeSequence');