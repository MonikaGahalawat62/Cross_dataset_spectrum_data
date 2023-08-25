import os
import numpy as np
import pandas as pd


def final_preprocess(input_path, output_path):
    conversion_value = 57.29
    addition_val = 180
    for each_file in os.listdir(input_path):
        print(each_file)
        input_ptest_file_path = input_path + each_file
        output_ptest_file_path = output_path + each_file
        each_file_df = pd.read_csv(input_ptest_file_path)
        error_data = each_file_df[
            (each_file_df.pose_Rx > 0.79) | (each_file_df.pose_Rx < -0.79) | (
                    each_file_df.pose_Ry > 0.79) | (each_file_df.pose_Ry < -0.79) | (
                    each_file_df.pose_Rz > 0.79) | (each_file_df.pose_Rz < -0.79)]
        print("Error verify")
        print(each_file_df.isnull().values.any(), each_file_df.isnull().sum().sum())
        print(error_data.shape)
        new_file_df = each_file_df
        new_file_df.pose_Rx = each_file_df.pose_Rx * conversion_value + addition_val
        new_file_df.pose_Ry = each_file_df.pose_Ry * conversion_value + addition_val
        new_file_df.pose_Rz = each_file_df.pose_Rz * conversion_value + addition_val
        print(new_file_df.shape)
        new_file_df.to_csv(output_ptest_file_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                           index=False)


# path to actual openface csv files after removing the errors
initial_path = "./../../../../Desktop/Regression_analysis/1_preprocessed_data/1_avec/"
# path to save the updated files
outer_path = "./../../../../Desktop/Regression_analysis/2_initial_pose_data/2_avec_initial/"
train_input_path = initial_path
train_output_path = outer_path
final_preprocess(train_input_path, train_output_path)

