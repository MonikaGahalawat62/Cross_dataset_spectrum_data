import os

import numpy as np
import pandas as pd
from more_itertools import consecutive_groups


def delete_error_frames(input_path, deleted_folder_path):
    deleted_frames_df = pd.read_csv(deleted_folder_path + "_deleted_error_frames_info.csv")
    for each_test_row in range(0, deleted_frames_df.shape[0]):
        del_folder_name, del_file_name, del_start_frame, del_end_frame = \
            deleted_frames_df.iloc[each_test_row, 0], deleted_frames_df.iloc[each_test_row, 1], deleted_frames_df.iloc[
                each_test_row, 3], deleted_frames_df.iloc[each_test_row, 4]
        print(del_folder_name, del_file_name, del_start_frame, del_end_frame)
        # read file
        del_file_path = input_path + del_file_name
        del_file_df = pd.read_csv(del_file_path)
        print(del_file_df.shape)
        print("Num_frames to be deleted", deleted_frames_df.iloc[each_test_row, 2])
        # using & gives 0 row in return, nothing satisfies that condition - remove error frames
        error_free_df = del_file_df[
            (del_file_df.frame < del_start_frame) | (del_file_df.frame > del_end_frame)]
        # save this dataframe
        error_free_df.to_csv(del_file_path,
                             header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"], index=False)
        print(error_free_df.shape)


def interpolate_error_frames(input_path, inter_file_path):
    for each_file in os.listdir(input_path):
        print(each_file)
        each_file_path = input_path + "/" + each_file
        each_file_df = pd.read_csv(each_file_path)
        error_data = each_file_df[
            (each_file_df.pose_Rx > 0.79) | (each_file_df.pose_Rx < -0.79) | (
                    each_file_df.pose_Ry > 0.79) | (each_file_df.pose_Ry < -0.79) | (
                    each_file_df.pose_Rz > 0.79) | (each_file_df.pose_Rz < -0.79)]
        print("Error before")
        print(error_data.shape)
        # Convert error range to Nan values for interpolation
        each_file_df.loc[(each_file_df['pose_Rx'] > 0.79), 'pose_Rx'] = np.nan
        each_file_df.loc[(each_file_df['pose_Rx'] < -0.79), 'pose_Rx'] = np.nan
        each_file_df.loc[(each_file_df['pose_Ry'] > 0.79), 'pose_Ry'] = np.nan
        each_file_df.loc[(each_file_df['pose_Ry'] < -0.79), 'pose_Ry'] = np.nan
        each_file_df.loc[(each_file_df['pose_Rz'] > 0.79), 'pose_Rz'] = np.nan
        each_file_df.loc[(each_file_df['pose_Rz'] < -0.79), 'pose_Rz'] = np.nan

        # interpolate pad methos interpolates the missing NaN values
        each_file_df['pose_Rx'] = each_file_df['pose_Rx'].interpolate(method="pad")
        each_file_df['pose_Ry'] = each_file_df['pose_Ry'].interpolate(method="pad")
        each_file_df['pose_Rz'] = each_file_df['pose_Rz'].interpolate(method="pad")

        # check is any value is wrong or nan:
        error_data = each_file_df[
            (each_file_df.pose_Rx > 0.79) | (each_file_df.pose_Rx < -0.79) | (
                    each_file_df.pose_Ry > 0.79) | (each_file_df.pose_Ry < -0.79) | (
                    each_file_df.pose_Rz > 0.79) | (each_file_df.pose_Rz < -0.79)]
        print(each_file_df.isnull().values.any(), each_file_df.isnull().sum().sum())
        print("Error after----")
        print(error_data.shape)
        print("File info:", each_file, each_file_df.shape)
        each_file_df.to_csv(each_file_path,
                            header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"], index=False)


initial_path = "./../../../../Desktop/Regression_analysis/1_preprocessed_data/1_avec"
outer_path = "./../../../../Desktop/Regression_analysis/1_preprocessed_data/1_avec/"
deleted_frame_path = initial_path + "error_info/avec"
print("Train data")
# train_path = initial_path
# delete_error_frames(train_path, deleted_frame_path)
train_inter_frames = initial_path + "error_info/avec"
train_path = initial_path
interpolate_error_frames(train_path, train_inter_frames)

