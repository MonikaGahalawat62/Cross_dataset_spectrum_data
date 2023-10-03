# read the entire test_labels_ts5 file and convert the labels to matlab compatible values
# the threshold considered is 7
import os
import pandas as pd
import numpy as np

base_path = "./../../../Desktop/Contri_2/Cdg_spectrum_data/Spectrum_to_Canberra/"
# print(os.listdir(base_path))
file_path = base_path + "test_actual_time_series_ts5.csv"
read_file = pd.read_csv(file_path, header=None)


print(read_file)
data_time_Series = read_file+76
print("Categorized labels")
print(data_time_Series)
data_time_Series.to_csv(base_path + 'test_time_series_ts5.csv', header=False, index=False)
