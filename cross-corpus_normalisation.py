# let's review the two files
import os
import pandas as pd
import numpy as np

# read the two files
# spectrum dataset
base_path = "./../../Desktop/Contri_2/"
# print(os.listdir(base_path))
spec_file_path = base_path + "Cdg_spectrum_data/Spectrum_to_Canberra/test_kineme_data_ts5.csv"

# avec dataset
avec_file_path = base_path + "Cdg_files_try1_seg5_fps10/4_kineme_input_features/configs_seg5_fps10_csv/" \
                             "configs2_avec_csv/avec_test_kineme_data_ts5.csv"

# reading the files
read_spec_file = pd.read_csv(spec_file_path, header=None)
print(read_spec_file)
read_avec_file = pd.read_csv(avec_file_path, header=None)
print(read_avec_file)

# Averages of the files grouped by 50 rows
spec_avg = read_spec_file.groupby(np.arange(len(read_spec_file)) // 50).mean()
print(spec_avg)
avec_avg = read_avec_file.groupby(np.arange(len(read_avec_file)) // 50).mean()
print(avec_avg)

# total average over all columns
spec_avg_total = spec_avg.mean(axis=1)
print(spec_avg_total)
avec_avg_total = avec_avg.mean(axis=1)
print(avec_avg_total)

print(spec_avg_total - avec_avg_total)
# get the three values out of difference
pitch_diff, yaw_diff, roll_diff = avec_avg_total - spec_avg_total
print(pitch_diff, yaw_diff, roll_diff)


# Create a series for the offset values based on row index
offsets = pd.Series(np.where(read_spec_file.index < 50, pitch_diff,
                             np.where(read_spec_file.index < 100, yaw_diff, roll_diff)))

# Apply the offsets to all columns
new_spec_file = read_spec_file.add(offsets, axis=0)
print(new_spec_file)

# verify if average is correct
new_spec_avg = new_spec_file.groupby(np.arange(len(new_spec_file)) // 50).mean()
new_spec_avg_total = new_spec_avg.mean(axis=1)
print(new_spec_avg_total)
# save the new spec file
new_spec_file.to_csv(base_path + "Cdg_spectrum_data/Spectrum_to_Canberra/test_kineme_data_ts5_corrected.csv",
                     header=False, index=False)

