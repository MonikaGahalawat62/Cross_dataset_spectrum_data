# extract the pose angles from entire csv files
import os
import pandas as pd
import numpy as np

base_path = "./../../Desktop/Contri_2_updated/2_avec_data/2_openface_files/"
save_path = "./../../Desktop/Contri_2_updated/2_avec_data/20_actual_data/"

for each_csv_file in os.listdir(base_path):
    each_file_path = base_path + each_csv_file
    read_file = pd.read_csv(each_file_path)
    # extract frame, timestamp, pose_Rx, pose_Ry, and pose_Rz from the csv file
    read_file = read_file[["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"]]
    print(read_file)
    # save the extracted data to a new csv file
    read_file.to_csv(save_path + each_csv_file, index=False)

    # break
