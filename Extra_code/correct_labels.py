# read the entire test_labels_ts5 file and convert the labels to matlab compatible values
# the threshold considered is 7
import os
import pandas as pd
import numpy as np

base_path = "./../../../Desktop/Contri_2/Cdg_spectrum_data/Spectrum_to_Canberra/"
# print(os.listdir(base_path))
file_path = base_path + "test_actual_labels_ts5.csv"
read_file = pd.read_csv(file_path, header=None)

classification_threshold = 7


# categorise dataset using the threshold 7 - any values less than or equal to 7 is categorised as controls
# and the rest as patients
def categorize_column(column):
    return column.apply(lambda x: 1 if x > classification_threshold else 2)


print(read_file)
data_categorized = read_file.apply(categorize_column)
print("Categorized labels")
print(data_categorized)
data_categorized.to_csv(base_path + 'test_labels_ts5.csv', header=False, index=False)
