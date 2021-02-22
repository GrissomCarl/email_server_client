#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 05/23/2020
#
#	Filename: client.py
#
#	Description: client side implementation for CS-447 summer 20 Project 1.
#       SMTP client.
#
#


import argparse
import logging

from constants import DATA_355, QUIT_221, BUFFER
from test_lists import Test001, Test002
import socket
import time

parser = argparse.ArgumentParser(description='CS-447 SMPT client')
parser.add_argument(metavar='hostname', type=str, dest='host')
parser.add_argument(metavar='port', type=int, dest='port')
args = parser.parse_args()

logging.basicConfig(level=logging.INFO)



def send_message(message, client_socket):
    if (message == ''):
                message = '\n'
    client_socket.send(message.encode())
    logging.debug(f"message sent to server.")

def server_response(client_socket):
    response = client_socket.recv(BUFFER).decode()
    logging.debug(f"message recieved from server.")
    if (response == DATA_355):
        pass
    else:
        print(response)

def test_client(test_list: []):
    logging.info(f"Connecting to Host {args.host} on port {args.port}.")
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        logging.debug(f"client_socket created.")
        client_socket.connect((args.host, args.port))
        logging.info(f"Connected to Host {args.host}.")
    except Exception as e:
        logging.info(f"Could not connect to host, {e}")
        raise SystemExit(f"Exiting with Error, {e}.")
    try:
        print(client_socket.recv(BUFFER).decode())
        for command in test_list:
            print(command)
            send_message(command, client_socket)
            #time.sleep(1)
            server_response(client_socket)
            #time.sleep(1)

    except KeyboardInterrupt:
        logging.info("Closing program, after keyboard interrupt.")
    except Exception as e:
        logging.info(e)
    finally:
        client_socket.close()
        print("Connection Closed. \nGood bye.")

def client():
    logging.info(f"Connecting to Host {args.host} on port {args.port}.")
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        logging.debug(f"client_socket created.")
        client_socket.connect((args.host, args.port))
        logging.info(f"Connected to Host {args.host}.")
    except Exception as e:
        logging.info(f"Could not connect to host, {e}")
        raise SystemExit(f"Exiting with Error, {e}.")
    try:
        print(client_socket.recv(BUFFER).decode())
        while True:
            message = input().encode()
            if (message == ''):
                message = '\n'
            client_socket.send(message)
            logging.debug(f"message sent to server.")
            response = client_socket.recv(BUFFER).decode()
            logging.debug(f"message recieved from server.")
            if (response == DATA_355):
                pass
            else:
                print(response)
            if(response == QUIT_221):
                break
    except KeyboardInterrupt:
        logging.info("Closing program, after keyboard interrupt.")
    except Exception as e:
        logging.info(e)
    finally:
        client_socket.close()
        print("Connection Closed. \nGood bye.")

if __name__ == "__main__":
    test_client(Test002)