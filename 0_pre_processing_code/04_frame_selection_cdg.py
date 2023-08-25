import os
import numpy as np
import pandas as pd


def frame_select_avec_10fps(avec_input_path, avec_output_path):
    list_files = os.listdir(avec_input_path)
    # print(len(list_files))
    count = 1
    for each_file in list_files:
        print(count, each_file)
        actual_file_path = avec_input_path + each_file
        actual_output_path = avec_output_path + each_file
        read_each_file = pd.read_csv(actual_file_path)
        each_file_shape = read_each_file.shape
        final_each_file = pd.DataFrame()
        # print(each_file_shape)
        if each_file_shape[0] < 3000:
            print("This file has less")
        # for more than 2 minutes
        elif 3000 <= each_file_shape[0] < 6000:
            print("for more than 2 mins")
            # print(read_each_file)
            final_each_file = read_each_file.head(3000)
            print(final_each_file.shape)
        # for more than 3 minutes
        elif 6000 <= each_file_shape[0] < 7200:
            print("for more than 3 mins")
            # print(read_each_file)
            new_file_df = read_each_file.drop(read_each_file.index[::3])
            final_each_file = new_file_df.head(3000)
            print(final_each_file.shape)
        # for more than 4 minutes
        elif 7200 <= each_file_shape[0] < 9000:
            print("for more than 4 mins")
            # print(read_each_file)
            new_file_df = read_each_file[::2]
            new_file_df = new_file_df.drop(new_file_df.index[::6])
            final_each_file = new_file_df.head(3000)
            print(final_each_file.shape)
            # break
        # teh code for extracting 3000 frames from files having 7500 frames or higher
        elif each_file_shape[0] >= 9000:
            print("for more than 5 mins")
            # print(read_each_file)
            new_file_df = read_each_file[::3]
            # new_file_df = new_file_df.drop(new_file_df.index[::5])
            final_each_file = new_file_df.head(3000)
            print(final_each_file.shape)
        count += 1
        final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                               index=False)


def frame_select_avec_20fps(input_path, output_path):
    # Code to select 10fps from each video considering the entire video duration (no consideration of 3k frames)
    list_files = os.listdir(input_path)
    for each_file in list_files:
        print(each_file)
        actual_file_path = input_path + each_file
        actual_output_path = output_path + each_file
        read_each_file = pd.read_csv(actual_file_path)
        each_file_shape = read_each_file.shape
        # final_each_file = pd.DataFrame()
        print(each_file_shape)
        if each_file_shape[0] < 3000:
            print("This file has less")
            break
        # for more than 2 minutes
        else:
            # drop every third frame from the file
            new_file_df = read_each_file
            # so from 30fps, nearly 1/3rd frames are dropeed, hence ending up with 20 frames per second
            final_each_file = new_file_df.drop(new_file_df.index[::3])
            print(final_each_file.shape)
        final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                               index=False)


# basic parameters
code_try = 4
segment_length = 5
segment_overlap = segment_length / 2
frame_per_second = 20
# path common between the input and output folder path
base_path = "./../../../../Desktop/Contri_2/"
# input files path - containing the actual openface csv files after removing error and converting to degrees
initial_path_avec = base_path + "Cdg_files/2_initial_pose_data/2_avec_initial/"
# output folder path - files will be saved after extracting frame with 10 frame per second for each openface csv file
outer_path_avec = f"{base_path}Cdg_files_try{code_try}_seg{segment_length}_fps{frame_per_second}/" \
                  f"3_final_pose_data_{code_try}_{segment_length}_{frame_per_second}/3_avec_final_" \
                  f"{code_try}_{segment_length}_{frame_per_second}/"

frame_select_avec_10fps(initial_path_avec, outer_path_avec)

# Check code
# for each_file_check in os.listdir(train_output_path):
#     print("Code correctness check")
#     # read file, get shape, and create a break if file shape is less than 30000
#     read_file = pd.read_csv(train_output_path + each_file_check)
#     each_file_shape_check = read_file.shape[0]
#     # if each_file_shape_check < 3000:
    #     print(each_file_check)
