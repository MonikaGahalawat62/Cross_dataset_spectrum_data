Cross dataset generalisation code for BlackDog, AVEC2013, and Pittsburgh Spectrum Depression Dataset:

Major Files and folder: 

1. **tf_gpu_info.yml:** Conda environment details regarding the required packages
2. **0_pre_processing_code:** Folder containing the pre-processing code
   1. 01_finding_error_frames_cdg: Code to find the error frames from the csv files created from openface - the error frames are either interpolated or deleted depending on number of consecutive errors <br> 
   Input: csv file (frame, timestamp, pose_Rx, pose_Ry, pose_Rz)
   2. 02_frame_deletion_cdg: Code to delete or interpolate the frames identified in the previous file
   3. 03_pre_process_files_cdg: Code to convert angles from radians to degrees and add 180deg to get non-negative values for all angles
   4. 04_frame_selection_cdg: Code to select specific number of frames from the files
3. **1_head_pose_to_kineme_input:** Folder containing the code to convert the head pose data from each video to short overlapped segments used as kineme input
   1. kineme_methods_cdg: Code containing methods to create the required train and test files from the head pose segments
   2. 11_headpose_to_kineme_cdg: Code to create the compatible kineme input train and test files from the dataset <br>
      _Since, we plan to consider entire spectrum dataset as patient data, consider all as part of test set_
4. **2_convert_headpose_to_kinemes:** Folder containing the matlab code to convert the head pose segments to kinemes based on training model
5. **3_statistical_feature_creation:** Folder containing the code to calculate the signed difference between actual head pose segments and the learned kineme representation and calculate the sum values for each angular dimension
   1. 31_raw_vs_recons_cdg: Code to calculate the difference between raw head pose segments and the kineme representations based on kineme value
   2. 32_sum_angle_diff_cdg: Code to calculate the sum of each angular dimensions values over the entire head pose segment  - These values are further used to calculate 8 statistical features based on chunk size
