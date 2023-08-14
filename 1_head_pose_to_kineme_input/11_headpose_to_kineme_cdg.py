# imports
import os
import pandas as pd
import numpy as np
import importlib.util

file_path = "./21_kineme_methods_cdg.py"
spec = importlib.util.spec_from_file_location("module_name", file_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

segment_length = 5
segment_overlap = segment_length / 2
frame_per_second = 10
error_values_handled = 45  # all values above and below 45deg and -45deg have been either discarded, or interpolated
angle_val_added = 180  # 180 has been added to all head pose values for better clustering and getting non-negative data
# train_data_num = int(3*num_files*0.9) # number of train files
# test_data_num = int(3*num_files*0.1) # number of test files


# all input and output data paths
new_path = "./../../../../Desktop/Contri_2/Cdg_files_try1_seg5_fps10"
base_path = "./../../../../Desktop/Contri_2/Cdg_files_try1_seg" + str(segment_length) + "_fps" + \
             str(frame_per_second) + "/"
initial_dir = base_path + "3_final_pose_data/"
bdi_folder_path = base_path + "3_final_pose_data/3_bdi_final/"
avec_folder_path = base_path + "3_final_pose_data/3_avec_final/"
output_dir = base_path + "4_kineme_input_features/configs_seg" + str(segment_length) + "_fps" + \
             str(frame_per_second) + "_csv/configs2_avec_csv/"
bdi_con_files = np.array(pd.read_csv(base_path + "3_final_pose_data/bdi_control_files.csv", header=None))
bdi_pat_files = np.array(pd.read_csv(base_path + "3_final_pose_data/bdi_patient_files.csv", header=None))
avec_con_files = np.array(pd.read_csv(base_path + "3_final_pose_data/avec_control_files.csv", header=None))
avec_pat_files = np.array(pd.read_csv(base_path + "3_final_pose_data/avec_patient_files.csv", header=None))

kineme_train_list = avec_con_files
kineme_test_list = np.concatenate([avec_pat_files, bdi_con_files, bdi_pat_files])
# print(kineme_train_list)
print(len(kineme_train_list))
print(len(kineme_test_list))
#
len_kineme_train = len(kineme_train_list)

module.kineme_input_train(kineme_train_list, initial_dir, output_dir, segment_length, segment_overlap, frame_per_second)
module.kineme_input_test(kineme_test_list, initial_dir, output_dir, len_kineme_train, segment_length, segment_overlap,
                         frame_per_second)
