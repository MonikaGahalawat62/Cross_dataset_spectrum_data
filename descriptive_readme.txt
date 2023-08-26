Description for each file:
MATLAB version: R2021b
base_path: in each file this variable states the path common to both input and output folders
01_finding_error_frames_cdg.py:
    Input_folder: should contain openface csv files for entire data
    Output: saves the deleted and interpolated error files in the "error_info" folder defined in the outer_path variable

02_frame_deletion_cdg.py
    ** Caution **
    Input_path (initial_path): should contain the actual openface csv files - similar to the folder used in the first code
        Also input the path to the deleted_frames csv list created in the first code file
        But copying the original files in a different folder would be better practice as this code overwrites the actual files
    Output_path (outer_path): is the same as the input folder - to overwrite the files
    Output folder and input folder are defined same in this code to overwrite the files

03_preprocess_files_cdg.py:
    Input_folder (initial_path): use the output folder from the last code - folder containing all files with error frames removed
    Output_folder (outer_path): folder to save the updated openface csv files ( after conversion from rad to degree and adding 180)

04_frame_selection_cdg.py:
    Input_folder (initial_path_avec): containing the openface csv files as created in the previous step - after converting radians to degrees
    Output_folder (outer_path_avec): Path to save the updated openface csv files (with frames at 10 frames per second and considering only first 5 minutes of data)

11_headpose_to_kineme_cdg.py:
    Input_folder (initial_dir): Containing all processed openface csv files
    Output_folder (output_dir): Creating 5-sec head pose segments from the csv file to create different matrices used for kineme discovery adn representation
    bdi_con_files, bdi_pat_files, avec_con_files, avec_pat_files: Control and patient files for both the datasets. I have created different csv files containing all
    patient and control file name and label - bdi_con_files format (folder_name, file_name, file_label)
    In this case, the file labels are defined as [1 for patient, 0 for Control files]

    kineme_train_list: it contains all the control data files that are used for discovering the kineme model
    kineme_test_list: contains the patient files that are represented based on the discovered model
    In case of Pitts data, all files will be considered in the test_list, no need to create a kineme_train_list in this case. Create one file containing all files of the Pitts dataset
    with their corresponding labels

kineme_methods_cdg.py:
    Correct the code to read the file directly from the folder which contains the file
    Remove the if-else statements and just add the code to directly read each file

convert_csv_to_mat_cdg.m: Using the files created in the previous code file (test_kineme_data, test_labels, test_time_series),
create a structure using these lists using the matlab code

Kineme_discovery_cdg: Change the base_path, input_path, output_path in the main.m file to read and save the files
test_path: path to the testHMData structure created in the previous code
train_nmf_model_path: path to the trainNMFDecom.mat file (File shared in github folder named Kineme_models in 2_convert_headpose_to_kinemes)
train_gmm_model: path to the trainGMModel.mat file (File shared in github folder named Kineme_models in 2_convert_headpose_to_kinemes)
Once the above code is executed, the testKinemeSequence will be saved in the test_output_path

convert_mat_to_csv_cdg.m: Convert the testSequence file created in the previous code from mat to csv

31_raw_vs_recons_cdg.py:
    base_path: common path to input and output files
    input_dir_path: path to the folder containing actual csv files that are converted to mat for kineme discovery and representation
    kineme_output_path: path to the kineme files as created after discovering kinemes and converting teh testKinemeSequence to csv
    output_path: path to save the files created during this code (files containing signed difference of raw vs reconstructed head pose segments)
    kineme_centre_value_path: save the kineme centre values file in the kineme_output_path as well (File shared in github folder named Kineme_models in 2_convert_headpose_to_kinemes)
Change the path to save files in the function in this code as well: In calculate_abs_diff_avec method, remove the if-else statements and state the path
to save these files

32_sum_angle_diff_cdg.py:
    define the input and output folders to calculate the sum of head pose segment differences in the files created in previous step























