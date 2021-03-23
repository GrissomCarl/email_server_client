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
import time
import base64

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

def last_modified(path):
    return time.ctime(os.path.getmtime(path)) 
    

def get_email_count(path: str)-> int:
    count = 0
    for object in os.scandir(path):
        if object.is_file() and not object.name.startswith('.'):
            count += 1
    return count

def insure_sever_files(directory: str, filepath: str):
    if directory_exists(directory):
        logging.info(f'Mail database directory exists. cwd/{directory}')
    else:
        create_directory(directory)
        logging.info(f'Created mail database  directory. cwd/{directory}')
    
    if isfile(filepath):
        logging.info(f'User password file exists. cwd/{directory}/{filename}')
    else:
        with open('db/.userpass', 'r') as file:
            pass
        logging.info(f'User password file created')
    pass

def write_mail(email):
    logging.debug(f'writing mail:')
    name = email.get('recipient').split('@')[0]
    directory_name = 'db/' + name
    logging.debug(f'directory_name:{directory_name}')
    if not directory_exists(directory_name):
        logging.debug(f'user mail directory: {name} ' + 'being created.')
        create_directory(directory_name)
    mail_box_count = (number_of_files_in_directory(directory_name))
    logging.debug(f'mail box files:{mail_box_count}')
    filename = str(mail_box_count + 1).zfill(3) + '.email'
    logging.debug(f'opening mail file: {filename}')
    file = open((directory_name + '/' + filename), 'w')
    logging.debug(f'writing mail file: {filename}')
    file.write('DATE: ' + email.get('date') + '\n')
    file.write('FROM: ' + email.get('sender') + '\n')
    file.write('TO: ' + email.get('recipient') + '\n')
    file.write('Subject: ' + email.get('subject') + '\n\n')
    file.write(email.get('body'))
    file.close()
    pass

def decode_base64_string(string64: str) -> str:
    """Decodes a string in encoded in base 64."""
    decoded = base64.b64decode(string64.encode('ascii'))
    return decoded.decode()


def encode_base64_string(string: str) -> str:
    """Encodes a string into base 64 as a string."""
    encoded = base64.b64encode(string.encode('ascii'))
    return encoded.decode('ascii')

def server(function, port):
    """Server driver function."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server_socket.bind(('', int(port)))
        server_socket.listen(MAX_CONNECTIONS)
        logging.info("The SMTP server is ready to recieve...")
    except Exception as e:
        raise SystemExit(f"Could not bind the server: {e}.")
    while True:
        try:
            connection_socket, address = server_socket.accept()
            threading._start_new_thread(function, (connection_socket, address))
        except KeyboardInterrupt:
            logging.info(f"Closing program due to Keyboard interrupt")
            break
        except Exception as e:
            logging.info(e)
            break
    server_socket.close()
