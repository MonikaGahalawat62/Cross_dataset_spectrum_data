import os
import pandas as pd
from more_itertools import consecutive_groups


def finding_errors(input_path, output_path, folder_name):
    error_frames, error_count_list = [], []
    for each_file in os.listdir(input_path):
        each_file_df = pd.read_csv(input_path + each_file)
        error_frames_all = each_file_df[(each_file_df.pose_Rx > 0.79) | (each_file_df.pose_Rx < -0.79) | (
                each_file_df.pose_Ry > 0.79) | (each_file_df.pose_Ry < -0.79) | (each_file_df.pose_Rz > 0.79) |
                                        (each_file_df.pose_Rz < -0.79)]
        error_count = error_frames_all.shape[0]
        if error_count >= 1:
            error_count_list.append([folder_name, each_file, error_count])
            error_frames_list = error_frames_all.values.tolist()
            for index_val in range(0, error_count):
                error_frames_list[index_val].append(each_file)
            error_frames.extend(error_frames_list)
        print(each_file)
        print(error_count)
    label_columns = ["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz", "file_name"]
    count_columns = ["file_path", "file_name", "error_count"]
    # save error info in the output path
    # print(pd.DataFrame(error_frames))
    pd.DataFrame(error_frames).to_csv(output_path + folder_name + "_error_frames_info.csv", header=label_columns,
                                      index=False)
    pd.DataFrame(error_count_list).to_csv(output_path + folder_name + "_error_count_info.csv", header=count_columns,
                                          index=False)
    num_seq_error = 30
    interpolated_frames_list, deleted_frames_list = [], []
    count_columns = ["file_path", "file_name", "error_count"]
    label_columns = ["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz", "file_name"]
    error_frames_list = pd.DataFrame(error_frames, columns=label_columns)
    for each_file in error_count_list:
        # printed the actual values and the frame sequences - correct
        each_file_name = each_file[1]
        each_folder_name = each_file[0]
        # get all the error frames belonging to this file
        each_file_all_frames = error_frames_list[(error_frames_list.file_name == each_file_name)]
        # getting only frame numbers from this data frame
        only_error_frames = each_file_all_frames['frame'].values.tolist()

        # finding consecutive error frames - this code gives the list of consecutive frames from the entire list -
        # now we find the length of each list to see which ones are to be deleted - more than 30
        error_frame_subset = [list(group) for group in consecutive_groups(only_error_frames)]
        for each_list in error_frame_subset:
            start_frame, end_frame = each_list[0], each_list[-1]
            seq_error_len = len(each_list)  # finding the length of sequential errors
            if seq_error_len <= num_seq_error:
                interpolated_frames_list.append(
                    [each_folder_name, each_file_name, seq_error_len, start_frame, end_frame])
            else:
                deleted_frames_list.append(
                    [each_folder_name, each_file_name, seq_error_len, start_frame, end_frame])
    column_header = ["folder_name", "file_name", "num_frames", "start_frame", "end_frame"]
    # saving the error frames in separate files in the defined output folder
    pd.DataFrame(interpolated_frames_list).to_csv(output_path + folder_name + "_interpolated_error_frames_info.csv",
                                                  header=column_header, index=False)
    pd.DataFrame(deleted_frames_list).to_csv(output_path + folder_name + "_deleted_error_frames_info.csv",
                                             header=column_header, index=False)


# initial path containing all openface csv files
initial_path = "./../../../Desktop/Contri_2_updated/2_avec_data/20_actual_data/"
# path to save deleted_frames and interpolate_frames list for all files
outer_path = "./../../../Desktop/Contri_2_updated/2_avec_data/21_preprocessed_files/"
train_input = initial_path
# output folder contains an extra folder extra_info to save the error files
train_output = outer_path + "error_info/"
finding_errors(train_input, train_output, "avec")

