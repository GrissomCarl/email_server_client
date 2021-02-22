#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 05/23/2020
#
#	Filename: os_file_functions.py
#
#	Description: os system call function for file and directory access and 
#       manipulation
#
#

import logging
import os

def get_cwd():
    return os.getcwd() 

def create_directory(path: str):
    """
        Creates a directory 'current_working_directory/name'. 
        raise SystemExit on error.
    """
    try:
        os.mkdir(path)
    except Exception as e:
        logging.info(f"Failed to create directory {path}. {e}")
        raise SystemExit(f"Exiting program. After failure to create directory.")
    else:
        logging.info(f"{path} created.")
    pass

def directory_exists(path: str) -> bool:
    """Checks if a directory exists in 'current_working_directory/name'."""  
    directory_exists = os.path.isdir(path)
    return directory_exists

def list_of_files_in_directory(directory_path: str) -> []:
    """returns a list of files in the directory."""    
    files = os.scandir(directory_path)
    return files

def number_of_files_in_directory(path: str)-> int:
    count = 0
    for object in os.scandir(path):
        if object.is_file() and not object.name.startswith('.'):
            count += 1
    return count

def isfile(path: str) -> bool:
    os.path.exists(path)

def renameFile(currentFilename, newFilename):
    os.rename(currentFilename, newFilename)