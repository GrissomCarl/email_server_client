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

from source.constants import BUFFER, DATA_355, QUIT_221
import source.validation
from source.client.Address_class import Server_Address_Info as ip_address

parser = argparse.ArgumentParser(description="Simple smtp client")
parser.add_argument(metavar='config', type=str, dest='config_file')
args = parser.parse_args()


def send_message(message, client_socket):
    if (message == ''):
                message = '\n'
    client_socket.send(message.encode())
    logging.debug(f"message sent to server.")

def server_smtp_response(client_socket):
    response = client_socket.recv(BUFFER).decode()
    logging.debug(f"message recieved from server.")
    if (response != ""):
                print(response)
    return response

def smtp_client():
    """"
    smtp client sends input to server for validation, prints response from server.
    """
    s = ip_address
    s.set_config(args.config_file)
    logging.info(f"smtp server address {s.address} on {s.port}.")
    try: #connecting to server
        smtp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        logging.debug(f'smtp socket created, conecting to {s.address_info()}')
        smtp_socket.connect(s.address_info())
        logging.info(f'Conected to host at: {s.address_info()}')
        # server connection response to stdout
        print(smtp_socket.recv(BUFFER).decode())
    except Exception as e:
        logging.info(f"Could not connect to host, {e}")
        raise SystemExit(f"Exiting with Error, {e}.")
    try: # communicaton with server
        while True:
            message = input()
            send_message(message, smtp_client)
            logging.debug(f'message sent to server: {message}')
            response = server_smtp_response(smtp_client)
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
    smtp_client()