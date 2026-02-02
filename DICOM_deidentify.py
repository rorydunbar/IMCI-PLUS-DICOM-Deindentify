import os
import pydicom
from pathlib import Path 
import shutil

def uniquify(path):
    filename, extension = os.path.splitext(path)
    counter = 1

    while os.path.exists(path):
        path = filename + " (" + str(counter) + ")" + extension
        counter += 1

    return path

def find_unique_files(dir1_path, dir2_path):
    """
    Finds files present in dir1_path but not in dir2_path.

    Args:
        dir1_path (str): The path to the first directory.
        dir2_path (str): The path to the second directory.

    Returns:
        list: A list of file names unique to dir1_path.
    """
    files_in_dir1 = set()
    for entry in os.listdir(dir1_path):
        full_path = os.path.join(dir1_path, entry)
        if os.path.isfile(full_path):
            files_in_dir1.add(entry)

    files_in_dir2 = set()
    for entry in os.listdir(dir2_path):
        full_path = os.path.join(dir2_path, entry)
        if os.path.isfile(full_path):
            files_in_dir2.add(entry)

    unique_files = list(files_in_dir1 - files_in_dir2)
    return unique_files

def get_all_subdirectories_os_walk(directory_path):
    subdirectories = set()
    for root, dirs, files in os.walk(directory_path):
        for d in dirs:
            subdirectories.add((d))
    return subdirectories

def deitentify_dicom(filename):
    #do deidetify

    #print(deidentify_file)
    filepath = os.path.join(original_folder, file_name)
    ds = pydicom.dcmread(filepath)

    ds.Manufacturer = ""
    ds.InstitutionName = ""
    ds.ReferringPhysicianName = ""
    ds.PatientName = ""
    ds.PatientID = ""
    ds.PatientBirthDate = ""
    ds.PatientSex = ""
    ds.PatientAge = ""
    filepath = os.path.join(deidentify_folder, file_name)
    ds.save_as(filepath)

# Example usage:

original_folder = r"D:\Data\IMCI-PLUS\Python DICOM\DICOM_IMAGES\DICOM" # Replace with your directory path of oririginal dicom file
deidentify_folder = r"D:\Data\IMCI-PLUS\Python DICOM\deidentified"  # Replace with your deidentified directory path

unique_files_list = find_unique_files(original_folder, deidentify_folder)

if unique_files_list:
    #print(f"Files in '{original_folder}' but not in '{deidentify_folder}':")
    for file_name in unique_files_list:
        filepath = os.path.join(original_folder, file_name)
  
        deidentify_file = os.path.join(deidentify_folder, file_name)
        if not os.path.exists(deidentify_file):
            try:
                deitentify_dicom(file_name)
                print(f"deidentify_file")
                print(f"File '{filepath}' copied to '{deidentify_file}'.")
            except shutil.SameFileError:
                print(f"Source and destination represent the same file.")
            except PermissionError:
                print(f"Permission denied to write to '{deidentify_file}'.")
            except Exception as e:
                print(f"An unexpected error occurred during file copy: {e}")
        else:
            print(f"File '{os.path.basename(filepath)}' already exists in '{deidentify_file}'. Copy skipped.")
else:
    print(f"No files found in '{original_folder}' that are not in '{deidentify_folder}'.")