#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 02/15/2021
#
#	Filename: smtp_client.py
#
"""Description: smtp client for simple email client."""

import argparse
import logging
import socket
import time

from modules.constants import BUFFER, DATA_355, QUIT_221
import modules.validation
from modules.Address_class import Server_Address_Info as ip_address

parser = argparse.ArgumentParser(description="Simple smtp client")
parser.add_argument(metavar='config_file', type=str, dest='config_file')
args = parser.parse_args()

def smtp_client():
    """"
    smtp client sends input to server for validation, prints response from server.
    """
    s = ip_address()
    s.set_config(args.config_file)
    logging.info(f"smtp server address {s.address} on {s.port}.")
    
    try: #connecting to server
        smtp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        logging.debug(f'smtp socket created, conecting to {s.address_info()}')
        smtp_socket.connect(s.address_info())
        logging.info(f'Conected to host at: {s.address_info()}')
        # server connection response to stdout
        response = smtp_socket.recv(BUFFER).decode()
        print(response)
    except Exception as e:
        logging.info(f"Could not connect to host, {e}")
        raise SystemExit(f"Exiting with Error, {e}.")
    try: # communicaton with server
        while True:
            reply_code = response.split(" ", 1)[0]
            # make introduction
            if (reply_code == 220):
                message = input('Please greet the server: ')
                request = f'HELO {message}'
                requerst_64 = encode_base64_string(request)
                smtp_socket.send(request_64.encode())
                response_64 = smtp_socket.recv(BUFFER).decode()
                response = decode_base64_string(response_64)
                reply_code = response.split(" ", 1)[0]
                if (reply_code == 250):
                    pass
                pass
                # authenticate
                
            # mail from

            #rcpt to

            #data
            if response == '354 Start mail input; end with <CRLF>.<CRLF>':  
                    while True:
                        message = input()
                        logging.debug(f'sending data')
                        if  message == '.':
                            break 
                        else:
                            smtp_socket.send(message.encode())

            message = input()
            if (message.upper() == 'DATA'):
                smtp_socket.send(message.encode()) 
                logging.debug(f'message:{message}')  
                response = smtp_socket.recv(BUFFER).decode()
                print(response)
                
            else:
                message = input()            
            logging.debug(f'message:{message}')
            smtp_socket.send(message.encode())
            logging.debug(f'message sent to server: {message}')
            response = smtp_socket.recv(BUFFER).decode()
            logging.debug(f"message recieved from server.")
            if (response != " "):
                print(response)
            if(response == QUIT_221):
                break
    except KeyboardInterrupt:
        logging.info("Closing program, after keyboard interrupt.")
    except Exception as e:
        logging.info(e)
    finally: #close the connection to the server
        smtp_socket.close()
        print("Connection Closed. \nGood bye.")

if __name__ == '__main__':
    recierver_log.set(logging.DEBUG)
    smtp_client()