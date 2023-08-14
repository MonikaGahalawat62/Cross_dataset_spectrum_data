# Code to create the train and test files for creating the kineme feature matrices
import numpy as np
import pandas as pd


def kineme_input_train(data_list, input_dir_path, output_dir_path, code_try, segment_length, segment_overlap,
                       frame_per_second):
    train_kineme_matrix = []
    train_time_series = []
    train_label = []
    file_segment_list = []
    train_video_index = []

    for each_video_index in range(0, len(data_list)):
        # data_list is supposed to contain the video folder, file name and video label
        each_video_values = data_list[each_video_index]
        print(each_video_values)
        # initialise the parameters to count the number of segments in each video
        count_segments = 0
        # segment number is used to increment value after individual each segment
        segment_number = 0

        # get the name of video and its folder based on its index and save its entire data to a dataframe
        each_folder = each_video_values[0]
        each_video = each_video_values[1]
        print(each_folder)
        # if else because I'm considering two dataset with different naming config - change to read the file
        if each_folder == "3_bdi_final/":
            folder_name = f"3_bdi_final_{code_try}_{segment_length}_{frame_per_second}/"
            each_video_path = input_dir_path + folder_name + each_video + ".csv"
        else:
            folder_name = f"3_avec_final_{code_try}_{segment_length}_{frame_per_second}/"
            each_video_path = input_dir_path + folder_name + each_video + "cut_combined.csv"
        print(each_video_path)
        video_dataframe = pd.read_csv(each_video_path)
        video_matrix = np.array(video_dataframe, dtype='float64')
        print("video name and its shape")
        print(each_video, video_dataframe.shape)
        # a while loop that stops when seg_end_value goes higher than the length of video
        while int((segment_number + segment_length) * frame_per_second) < len(video_matrix):
            # get the start and end value for each segment by multiplying it with fps to get actual frame values
            seg_start_frame_loc = int(segment_number * frame_per_second)
            seg_end_frame_loc = int((segment_number + segment_length) * frame_per_second)
            # print("creating segments from each video")
            # print(seg_start_frame_loc, seg_end_frame_loc)
            # extract the pose angle values from each frame value based on the start and the end
            # like 0 to 5 s for first segment; 2.5 to 7.5 for second segment and so on
            seg_pose_rx = video_matrix[seg_start_frame_loc:seg_end_frame_loc, 2]
            seg_pose_ry = video_matrix[seg_start_frame_loc:seg_end_frame_loc, 3]
            seg_pose_rz = video_matrix[seg_start_frame_loc:seg_end_frame_loc, 4]

            # stack the 3 values as pitch(rx), yaw(ry) and roll (rz)
            seg_pose_stack = np.concatenate((seg_pose_rx, seg_pose_ry, seg_pose_rz), axis=0)

            # from the video details, identify if the file belongs to patient or control
            actual_label_value = each_video_values[2]
            # print("label of this video", actual_label_value)

            # append the 450 values to kineme_matrix and the label
            # train_time_series contains the index of file for each time_series segment in the train list -
            # to identify each segment based on the index of the file
            # like if file 1 has 10 segments, first 10 values in train_time_series will be 1
            train_kineme_matrix.append(seg_pose_stack)
            train_time_series.append(each_video_index + 1)
            train_label.append(actual_label_value)

            # increment number of segments by segment overlap and count
            segment_number += segment_overlap
            count_segments += 1

        # print the number of segments of this file
        print("segments in this video", count_segments)

        # append file name and its segments to segment list and train_video_index is a list to
        # identify each file based on its index
        file_segment_list.append([each_folder, each_video, count_segments])
        train_video_index.append([each_folder, each_video, each_video_index + 1])

    # add all the segments created for each file to the final_lists and transpose in case when
    # we need to stack the data vertically
    final_train_kineme_matrix = pd.DataFrame(train_kineme_matrix).T
    final_train_time_series = pd.DataFrame(train_time_series).T
    final_train_label = pd.DataFrame(train_label).T
    train_segment_dataframe = pd.DataFrame(file_segment_list)
    train_video_data = pd.DataFrame(train_video_index)

    # print the values of all
    print("All segments created")
    print(final_train_kineme_matrix.shape)
    print("Index of the files")
    print(final_train_time_series.shape)
    print("Label of the files")
    print(final_train_label.shape)
    print("Num of segments in each video")
    print(train_segment_dataframe)
    print("actual sequence of videos")
    print(train_video_data)
    #     break

    # save all these files to respective dataframes
    final_train_kineme_matrix.to_csv(output_dir_path + "train_kineme_data_ts" + str(segment_length) + ".csv",
                                     index=False, header=False)
    final_train_time_series.to_csv(output_dir_path + "train_time_series_ts" + str(segment_length) + ".csv", index=False,
                                   header=False)
    final_train_label.to_csv(output_dir_path + "train_labels_ts" + str(segment_length) + ".csv", index=False,
                             header=False)
    train_segment_dataframe.to_csv(output_dir_path + "train_video_segments_ts" + str(segment_length) + ".csv",
                                   index=False, header=False)
    train_video_data.to_csv(output_dir_path + "train_video_index_ts" + str(segment_length) + ".csv", index=False,
                            header=False)


def kineme_input_test(data_list, input_dir_path, output_dir_path, len_kineme_train, code_try, segment_length,
                      segment_overlap, frame_per_second):
    test_kineme_matrix = []
    test_time_series = []
    test_label = []
    file_segment_list_test = []
    test_video_index = []
    print("len of all train videos ", len_kineme_train)
    for each_video_index in range(0, len(data_list)):
        # data_list is supposed to contain the video folder, file name and video label
        each_video_values = data_list[each_video_index]
        # initialise the parameters to count the number of segments
        count_segments = 0
        # segment number is used to increment value after each segment
        segment_number = 0

        # get the name of video based on its index and save its entire data to a dataframe
        each_folder = each_video_values[0]
        each_video = each_video_values[1]
        # print(each_folder)
        # if else because I'm considering two dataset with different naming config - just change to read the file
        if each_folder == "3_bdi_final/":
            folder_name = f"3_bdi_final_{code_try}_{segment_length}_{frame_per_second}/"
            each_video_path = input_dir_path + folder_name + each_video + ".csv"
        else:
            folder_name = f"3_avec_final_{code_try}_{segment_length}_{frame_per_second}/"
            each_video_path = input_dir_path + folder_name + each_video + "cut_combined.csv"
        print(each_video_path)
        video_dataframe = pd.read_csv(each_video_path)
        video_matrix = np.array(video_dataframe, dtype='float64')
        # print("video name and its shape ", each_video, video_dataframe.shape)
        # a while loop that stops when seg_end_value goes higher than the length of video
        while int((segment_number + segment_length) * frame_per_second) < len(video_matrix):
            # get the start and end value for each segment by multiplying it with fps to get actual frame values
            seg_start_frame_loc = int(segment_number * frame_per_second)
            seg_end_frame_loc = int((segment_number + segment_length) * frame_per_second)
            # print("start and end frame segments")
            # print(seg_start_frame_loc, seg_end_frame_loc)
            # extract the pose angle values from each frame value based on the start and the end
            # like 0 to 5 s for first segment; 2.5 to 7.5 for second segment and so on
            seg_pose_rx = video_matrix[seg_start_frame_loc:seg_end_frame_loc, 2]
            seg_pose_ry = video_matrix[seg_start_frame_loc:seg_end_frame_loc, 3]
            seg_pose_rz = video_matrix[seg_start_frame_loc:seg_end_frame_loc, 4]

            # stack the 3 values as pitch(rx), yaw(ry) and roll (rz)
            seg_pose_stack = np.concatenate((seg_pose_rx, seg_pose_ry, seg_pose_rz), axis=0)

            # from the video name, identify if the file belongs to patient or control
            actual_label_value = each_video_values[2]

            # append the 450 values to kineme_matrix and the label
            # test_time_series contains the index of file for each time_series segment in the test list -
            # to identify each segment based on the index of the file
            # like if file 1 has 10 segments, first 10 values in test_time_series will be 1
            test_kineme_matrix.append(seg_pose_stack)
            test_time_series.append(each_video_index + 1 + len_kineme_train)
            test_label.append(actual_label_value)

            # increment number of segments by segment overlap and count
            segment_number += segment_overlap
            count_segments += 1

        # print the number of segments of this file
        print(count_segments)

        # append file name and its segments to segment list and test_video_index is a list to
        # identify each file based on its index
        file_segment_list_test.append([each_folder, each_video, count_segments])
        test_video_index.append([each_folder, each_video, each_video_index + 1 + len_kineme_train])

    # add all the segments created for each file to the final_lists and transpose in
    # case when we need to stack the data vertically
    final_test_kineme_matrix = pd.DataFrame(test_kineme_matrix).T
    final_test_time_series = pd.DataFrame(test_time_series).T
    final_test_label = pd.DataFrame(test_label).T
    test_segment_dataframe = pd.DataFrame(file_segment_list_test)
    test_video_data = pd.DataFrame(test_video_index)

    # print the values of all
    print("All segments created")
    print(final_test_kineme_matrix.shape)
    print("Index of the files")
    print(final_test_time_series.shape)
    print("Label of the files")
    print(final_test_label.shape)
    print("Num of segments in each video")
    print(test_segment_dataframe)
    print("actual sequence of videos")
    print(test_video_data)
    #     break

    # save all these files to respective dataframes
    final_test_kineme_matrix.to_csv(output_dir_path + "test_kineme_data_ts" + str(segment_length) + ".csv", index=False,
                                    header=False)
    final_test_time_series.to_csv(output_dir_path + "test_time_series_ts" + str(segment_length) + ".csv", index=False,
                                  header=False)
    final_test_label.to_csv(output_dir_path + "test_labels_ts" + str(segment_length) + ".csv", index=False,
                            header=False)
    test_segment_dataframe.to_csv(output_dir_path + "test_video_segments_ts" + str(segment_length) + ".csv",
                                  index=False, header=False)
    test_video_data.to_csv(output_dir_path + "test_video_index_ts" + str(segment_length) + ".csv", index=False,
                           header=False)
