import numpy as np
import pandas as pd


def calculate_abs_diff_avec(video_segment_path, actual_head_pose_dir_path, actual_kineme_path,
                            actual_kineme_centre_path, output_pt, segment_len, code_turn, fps):
    print("function")
    # read the segments file and save as a dataframe
    video_segment_dataframe = pd.read_csv(video_segment_path, header=None, names=['folder_name', 'file_name', 'num'])
    video_segment_actual_angles_df = pd.read_csv(actual_head_pose_dir_path, header=None)

    # read the large kineme file and save as test_kineme
    actual_kineme_dataframe = np.array(pd.read_csv(actual_kineme_path, header=None))
    kineme_centre_dataframe = (pd.read_csv(actual_kineme_centre_path, header=None))
    actual_kinemes_centre = np.array(kineme_centre_dataframe).T

    # initialize start and end frames
    start_frame = 0
    end_frame = 0

    for index in video_segment_dataframe.index:
        # get file name and num of frames for each file
        folder_name = video_segment_dataframe['folder_name'][index]
        file_name = video_segment_dataframe['file_name'][index]
        num_frames = video_segment_dataframe['num'][index]
        # get the label name and divide the file_name to get actual file name
        # change it based on how the file names are saved
        if folder_name == "3_bdi_final/":
            folder_name = f"6_config1_bdi_{code_try}_{segment_length}_{frame_per_second}/"
            actual_file_name = file_name + ".csv"
        else:
            folder_name = f"6_config1_avec_{code_try}_{segment_length}_{frame_per_second}/"
            actual_file_name = file_name + "cut_combined.csv"
        actual_file_path = folder_name + actual_file_name
        print(actual_file_path)
        # set end_frame
        end_frame = end_frame + num_frames
        # new mat created to save all values
        file_diff_mat = []
        output_save_path = output_pt + actual_file_path
        print(output_save_path)
        # Just print statements - to check if everything's working correctly
        print(folder_name, file_name, num_frames)
        print(start_frame, end_frame)
        # get the kineme representations for the specific start:end duration
        extracted_kinemes = actual_kineme_dataframe[start_frame:end_frame, 0]
        # get the actual head pose values for that duration
        extracted_head_pose_angles = video_segment_actual_angles_df.iloc[:, start_frame:end_frame]
        for each_kineme in range(0, len(extracted_kinemes)):
            actual_kineme = extracted_kinemes[each_kineme]
            # print(actual_kineme) as the kinemes discovered using matlab code start from 1 while the kineme centres
            # is a list starting from 0: So subtract 1 to get the actual kineme centre for the value; the
            # kinemes_centre[0] is the first kineme; basically the 5th kineme is centre_kineme[4] in the list
            reconstructed_head_pose = actual_kinemes_centre[actual_kineme - 1]
            # start frame is added in the below value because the column name stays unchanged as the values
            # are extracted from the original dataframe to a new dataframe
            # each_kineme basically represents the kineme index - loop iterator
            actual_head_pose = extracted_head_pose_angles[each_kineme + start_frame]
            difference_head_pose = (reconstructed_head_pose - actual_head_pose)
            # add the difference to the matrix
            file_diff_mat.append(difference_head_pose)
        ctest_final_file_kineme_matrix = pd.DataFrame(file_diff_mat).T
        # print(np.shape(np.array(patient_file_diff_matrix)))
        # print(final_file_kineme_matrix.shape)
        ctest_final_file_kineme_matrix.to_csv(output_save_path, index=False, header=False)
        start_frame = start_frame + num_frames


# parameters
code_try = 5
segment_length = 5
segment_overlap = segment_length / 2
frame_per_second = 25
nmf_rank = 20
num_kinemes = 16
config = "1_bdi"

# base path to all directories
initial_dir = f"./../../../../Desktop/Contri_2/Cdg_files_try{code_try}_seg{segment_length}_fps{frame_per_second}/"
# directory paths to the head pose angles - head pose angle test and train files
# created as output of step_1 (headpose_to_kineme_input)
input_dir_path = f"{initial_dir}/4_kineme_input_features_{code_try}_{segment_length}_{frame_per_second}/" \
                 f"configs_try{code_try}_seg{segment_length}_fps{frame_per_second}_csv/configs{config}_csv_" \
                 f"{code_try}_{segment_length}_{frame_per_second}/"
# path to the entire kineme csv files - kineme files created as output of the matlab code
kineme_output_path = f"{initial_dir}/5_entire_kinemes_{code_try}_{segment_length}_{frame_per_second}/" \
                     f"entire_kineme_configs_try{code_try}_seg{segment_length}_fps{frame_per_second}_csv/" \
                     f"ek_configs{config}_csv_{code_try}_{segment_length}_{frame_per_second}/"
# path to the actual kineme value files - files saved after calculating raw vs reconstructed vector
# to save the individual files as output of this step
output_path = f"{initial_dir}/6_kineme_files_{code_try}_{segment_length}_{frame_per_second}/" \
                     f"6_config{config}_files_{code_try}_{segment_length}_{frame_per_second}/"
# raw head pose data (used as input to create kinemes)
test_actual_head_pose_data = input_dir_path + "test_kineme_data_ts" + str(segment_length) + ".csv"

# path to the video segment information saved when the head pose angles were converted to time-series segments
# created as part of step 1
test_video_segment_path = input_dir_path + "test_video_segments_ts" + str(segment_length) + ".csv"

# kineme centre value files - created when we discover a new kineme model - the values of 16 kinemes discovered
# in terms of head pose unit - I'll share these values along each model
kineme_centre_value_path = kineme_output_path + "kineme_values_ts" + str(segment_length) + '_' + str(nmf_rank) + 'nk' \
                            + str(num_kinemes) + '.csv'

# path to test data files - kineme values for the test files created after implementing kineme in matlab
test_kineme_path = kineme_output_path + 'test_kinemes_ts' + str(segment_length) + '_' + str(nmf_rank) + 'nk' + str(
    num_kinemes) + '.csv'

# function calling
calculate_abs_diff_avec(test_video_segment_path, test_actual_head_pose_data, test_kineme_path, kineme_centre_value_path,
                        output_path, segment_length, code_try, frame_per_second)

# same for the train set - comment if no train set used
train_actual_head_pose_data = input_dir_path + "train_kineme_data_ts" + str(segment_length) + ".csv"

# path to the video segment information saved when the head pose angles were converted to time-series segments
train_video_segment_path = input_dir_path + "train_video_segments_ts" + str(segment_length) + ".csv"

# path to test data files
train_kineme_path = kineme_output_path + 'train_kinemes_ts' + str(segment_length) + '_' + str(nmf_rank) + 'nk' + str(
    num_kinemes) + '.csv'

calculate_abs_diff_avec(train_video_segment_path, train_actual_head_pose_data, train_kineme_path,
                        kineme_centre_value_path, output_path, segment_length, code_try, frame_per_second)

