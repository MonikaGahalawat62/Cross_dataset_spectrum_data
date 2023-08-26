"""
Code to find the sum of all values in each angle over each time segment
For each file in the two folders, for each time_segment, sum a block of 125 values
"""
import numpy as np
import pandas as pd
import os


def calculate_sum_per_angle(file_name, input_file_path, output_file_path):
    each_file_dataframe = pd.read_csv(input_file_path + file_name, header=None)
    # print(each_file_dataframe)
    each_angle_val = int((each_file_dataframe.shape[0] + 1) / 3)
    # get each angle range
    pitch_val_range = [0, each_angle_val]
    yaw_val_range = [each_angle_val, each_angle_val * 2]
    roll_val_range = [each_angle_val * 2, each_angle_val * 3]
    angle_sum_matrix = []
    for each_time_segment in range(0, each_file_dataframe.shape[1]):
        # read each segment from the file
        each_ts_values = each_file_dataframe.iloc[:, each_time_segment]
        # get individual angle values
        pitch_all_values = each_ts_values[pitch_val_range[0]: pitch_val_range[1]]
        yaw_all_values = each_ts_values[yaw_val_range[0]: yaw_val_range[1]]
        roll_all_values = each_ts_values[roll_val_range[0]: roll_val_range[1]]
        # get the sum of values
        pitch_sum_value = np.round(np.sum(pitch_all_values), 3)
        yaw_sum_value = np.round(np.sum(yaw_all_values), 3)
        roll_sum_value = np.round(np.sum(roll_all_values), 3)
        # concatenate sum values
        each_time_segment_sum = [pitch_sum_value, yaw_sum_value, roll_sum_value]
        # save the segment in matrix
        angle_sum_matrix.append(each_time_segment_sum)
    # save the file
    final_sum_matrix = pd.DataFrame(angle_sum_matrix).T
    final_sum_matrix.to_csv(output_file_path + file_name, index=False, header=False)
    print(file_name)
    print(each_file_dataframe.shape)


# parameters
num_files = 30
code_try = 5
segment_length = 5
segment_overlap = segment_length / 2
frame_per_second = 25
nmf_rank = 20
num_kinemes = 16
config = "1_bdi"

# base path
base_path = f"./../../../../Desktop/Contri_2/Cdg_files_try{code_try}_seg{segment_length}_fps{frame_per_second}/"
# actual files created from raw vs reconstructed comparison
input_dir_path = f"{base_path}/6_kineme_files_{code_try}_{segment_length}_{frame_per_second}/" \
                 f"6_config{config}_files_{code_try}_{segment_length}_{frame_per_second}/"
input_bdi_folder = f"{input_dir_path}/6_config1_bdi_{code_try}_{segment_length}_{frame_per_second}/"
# input_avec_folder = f"{input_dir_path}/6_config1_avec_{code_try}_{segment_length}_{frame_per_second}/"

# path to save the output files
output_dir_path = f"{base_path}/7_kineme_sum_angle_files_{code_try}_{segment_length}_{frame_per_second}/" \
                  f"7_config1_bdi_files_{code_try}_{segment_length}_{frame_per_second}/"
output_bdi_folder = f"{output_dir_path}/7_config1_bdi_{code_try}_{segment_length}_{frame_per_second}/"
# output_avec_folder = f"{output_dir_path}/7_config1_avec_{code_try}_{segment_length}_{frame_per_second}/"

# read each file from the input and save to output folder
for each_train_file in os.listdir(input_bdi_folder):
    calculate_sum_per_angle(each_train_file, input_bdi_folder, output_bdi_folder)

# for each_test_file in os.listdir(input_avec_folder):
#     calculate_sum_per_angle(each_test_file, input_avec_folder, output_avec_folder)

# # Checking for correctness of file shapes
# for each_train_file in os.listdir(output_bdi_folder):
#     print("Correctness check")
#     file_shape = pd.read_csv(output_bdi_folder + each_train_file, header=None).shape
#     print(each_train_file, file_shape)
#
# for each_test_file in os.listdir(output_avec_folder):
#     print("Correctness check")
#     file_shape = pd.read_csv(output_avec_folder + each_test_file, header=None).shape
#     print(each_test_file, file_shape)
