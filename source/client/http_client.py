#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 02/19/2021
#
#	Filename: http_client.py
#
"""
http client for CS-447 project 1. client is intended to connect to mail a mail
server.
"""
import argparse
import logging
import socket
import time

from constants import BUFFER, DATA_355, QUIT_221
import validation
from Address_class import Server_Address_Info as ip_address
import os_file_functions as os

parser = argparse.ArgumentParser(description="Simple smtp client")
parser.add_argument(metavar='config', type=str, dest='config_file')
args = parser.parse_args()


class http_response_packet:
    def __init__(self, packet):
        split_packet = packet.split('\n', 7)
        self.version, self.code, self.phrase = split_packet[0].split(' ', 3)
        self.server = split_packet[1].split(':')
        self.modified = split_packet[2].split(':')
        self.count = split_packet[3].split(':')
        self.type = split_packet[4].split(':')
        self.message_id = split_packet[5].split(':')
        self.message = split_packet[6]

    def display_header(self):
        print(f'{self.version} {self.code} {self.phrase}')
        print(f'{self.server[0]}: {self.server[1]}')
        print(f'{self.modified[0]}: {self.modified[1]}')
        print(f'{self.count[0]}:{self.count[1]}')
        print(f'{self.type[0]}:{self.type[1]}')
        print(f'{self.message_id[0]}:{self.message_id[1]}')

    def display_message(self):
        print(f'{self.message}')

    def display_packet(self):
        self.display_header()
        self.display_message()

    def display_code_phrase(self):
        print(f'{self.code} {self.phrase}')

    def get_header(self):
        header = (f'{self.version} {self.code} {self.phrase}')
        header += (f'{self.server[0]}: {self.server[1]}')
        header += (f'{self.modified[0]}: {self.modified[1]}')
        header += (f'{self.count[0]}:{self.count[1]}')
        header += (f'{self.type[0]}:{self.type[1]}')
        header += (f'{self.message_id[0]}:{self.message_id[1]}')
        return header

def format_http_request(loc: str, host: str, count: int):
    http_request = f"GET /{loc} HTTP/1.1\nHost: {host}\nCount: {count}\n"
    return http_request

def send_message(message, client_socket):
    if (message == ''):
                message = '\n'
    client_socket.send(message.encode())
    logging.debug(f"message sent to server.")

def server_http_response(client_socket):
    response = client_socket.recv(BUFFER).decode()
    logging.debug(f"message recieved from server.")

    return response


def welcome_user(username):
    """
        checks a for a directory in 'path_to_cwd/db' if dirctory dne then 
        one is created as the user mailbox. 
        
        user is notifed of the mail box loaction.
    """
    directory = f'db/{username}'
    if not os.directory_exists(f'db/{directory}'):
        os.create_directory(f'db/{directory}')
        print('Welcome a mail box has been created in ')
    else:
        print(f'Welcome back {username} you can find your mail box')
    print(f'{os.get_cwd()}/{directory}')


def http_mail_client():
    """"
    http mail client requests and downloads mail from server to local file
    """
    s = ip_address()
    s.set_config(args.config_file)
    logging.info(f"http server address {s.address} on {s.port}.")
    try: #connecting to server
        http_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        logging.debug(f'smtp socket created, conecting to {s.address_info()}')
        http_socket.connect(s.address_info())
        logging.info(f'Conected to host at: {s.address_info()}')
    except Exception as e:
        logging.info(f"Could not connect to host, {e}")
        raise SystemExit(f"Exiting with Error, {e}.")
    try: # communicaton with server
        user_name = input('Please enter your username: ')
        welcome_user(user_name)
        directory= f'db/'+user_name
        # send request for emails in the user mail box
        request = format_http_request(directory, '447.edu', 0)
        response = http_response_packet(server_http_response(http_socket))    
        print(f'You have {response.count}')
        retrieve_count = input('How many emails would you like to download? ')
        for x in range(retrieve_count):
            request = format_http_request(directory, '447.edu', 1)
            send_message(request, http_socket)
            response = http_response_packet(server_http_response(http_socket))
            response.display_code_phrase()
            if 200 == response.code:
                filecount = os.number_of_files_in_directory(directory)
                filename = f'{str(filecount + 1).zfill(3)}.email'
                filepath = f'{directory}/{filename}'
                with open(filename, "w") as file:
                    file.write(response.message)
                    print(f'{filename} written to {directory}')
            else:
                response.display_packet()            
    except KeyboardInterrupt:
        logging.info("Closing program, after keyboard interrupt.")
    except Exception as e:
        logging.info(e)
    finally: #close the connection to the server
        # send close message
        http_socket.close()
        print("Connection Closed. \nGood bye.")


if __name__ == '__main__':
    logging.basicConfig(level=logging.DEBUG)

    s = ip_address()
    s.set_config(args.config_file)
    x = ("tuple", "data")
    print(f'x = {x}')
    print(f'address info: {s.address_info()}')

    print(format_http_request("/", "447.edu", 1))