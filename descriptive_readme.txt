Description for each file:
base_path: in each file this variable defined the path common to both input and output folders
01_finding_error_frames_cdg.py:
    Input_folder: should contain openface csv files for entire data
    Output: saves the deleted and interpolated error files in the "error_info" folder defined in the outer_path variable

02_frame_deletion_cdg.py
    ** Caution **
    Input_path (initial_path): should contain the actual openface csv files - similar to the folder used in the first code
        Also input the path to the deleted_frames csv list created in the first code file
        But copying the original files in a different folder would be better practice as this code overwrites the actual files
    Output_path (outer_path): is the same as the input folder - to overwrite the files
    Output folder and input folder are defined same in this code to overwrite the files

03_preprocess_files_cdg.py:
    Input_folder (initial_path): use the output folder from the last code - folder containing all files with error frames removed
    Output_folder (outer_path): folder to save the updated openface csv files ( after conversion from rad to degree and adding 180)

04_frame_selection_cdg.py:
    Input_folder (initial_path_avec): containing the openface csv files as created in the previous step - after converting radians to degrees
    Output_folder (outer_path_avec): Path to save the updated openface csv files (with frames at 10 frames per second and considering only first 5 minutes of data)











