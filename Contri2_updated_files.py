# extract openface files from folders and save to a new folder
import os
import pandas as pd
import numpy as np

orig_base_path = "./../../Desktop/Contri_2_updated/1_openface_extraction/1_openface_extracted_files/1_avec/"

train_files = orig_base_path + "1_train/"
test_files = orig_base_path + "1_test/"
val_files = orig_base_path + "1_val/"

save_base_path = "./../../Desktop/Contri_2_updated/2_avec_data/2_openface_files/"
for each_train_folder in os.listdir(train_files):
    print(each_train_folder)
    each_train_files = train_files + each_train_folder + "/"
    print(os.listdir(each_train_files))
    # if file extension is csv
    for each_file in os.listdir(each_train_files):
        if os.path.splitext(each_file)[1] == ".csv":
            each_file_path = each_train_files + each_file
            print(each_file_path)
            each_file_df = pd.read_csv(each_file_path)
            each_file_df.to_csv(save_base_path + each_file, index=False)
        else:
            continue

for each_test_folder in os.listdir(test_files):
    print(each_test_folder)
    each_test_files = test_files + each_test_folder + "/"
    print(os.listdir(each_test_files))
    # if file extension is csv
    for each_file in os.listdir(each_test_files):
        if os.path.splitext(each_file)[1] == ".csv":
            each_file_path = each_test_files + each_file
            print(each_file_path)
            each_file_df = pd.read_csv(each_file_path)
            each_file_df.to_csv(save_base_path + each_file, index=False)
        else:
            continue

for each_val_folder in os.listdir(val_files):
    print(each_val_folder)
    each_val_files = val_files + each_val_folder + "/"
    print(os.listdir(each_val_files))
    # if file extension is csv
    for each_file in os.listdir(each_val_files):
        if os.path.splitext(each_file)[1] == ".csv":
            each_file_path = each_val_files + each_file
            print(each_file_path)
            each_file_df = pd.read_csv(each_file_path)
            each_file_df.to_csv(save_base_path + each_file, index=False)
        else:
            continue


