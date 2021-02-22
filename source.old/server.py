#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 05/23/2020
#
#	Filename: server.py
#
#	Description: server side implementation for CS-447 summer 20 Project 1.
#       SMTP server.
#

import argparse     # parser for command line arguments
import logging
import threading
import datetime

import socket

from os_file_functions import *
from constants import *
from regex import validate_email_address
#from smtp_server import *

parser = argparse.ArgumentParser(description="CS-447 PR01 SMTP sever module.")
parser.add_argument(metavar='port', type=int, dest='port')
args = parser.parse_args()

logging.basicConfig(level=logging.INFO)



def write_mail(email):

    logging.debug(f'writing mail:')
    name = email.get('recipient').split('@')[0]
    directory_name = 'DB/' +  name
    logging.debug(f'directory_name:{directory_name}')
    if not directory_exists(directory_name):
        logging.debug(f'user mail directory: {name} ' + 'being created.')
        create_directory(directory_name)
    mail_box_count = (number_of_files_in_user_mailbox(directory_name))
    mail_file_index = str(mail_box_count + 1).zfill(3)
    logging.debug(f'mail box files:{mail_box_count}')
    filename = name + mail_file_index + '.email'
    logging.debug(f'opening mail file: {filename}')
    file = open((directory_name +'/'+ filename), 'w')
    logging.debug(f'writing mail file: {filename}')
    file.write('DATE: ' + email.get('date') + '\n')
    file.write('FROM: ' + email.get('sender') + '\n')
    file.write('TO: ' + email.get('recipient') + '\n')
    file.write('Subject: ' + email.get('subject') + '\n')
    file.write(email.get('body'))
    file.close()

def echo(connection_socket, address):
    """
        Test: Echo server.
    """
    try:
        while True:
            client_message = connection_socket.recv(BUFFER).decode()
            logging.info(f"message from: {address[0]}. ")
            logging.info(
                f"client message:{len(client_message)}\n{client_message}")
            response = client_message
            connection_socket.send(response.encode())
            if (client_message == '.'):
                logging.info("Close connection recieved from client.")
                break
    except Exception as e:
        logging.critical(e)
    finally:
        logging.info(f"Client from address {address[0]} has disconected")
        connection_socket.close()

def get_state(previous_state, request):
    """Determines next state of server from current state and request command."""
    logging.debug(f'GETTING STATE')
    logging.debug(f'PREVIOUS: {previous_state}')
    logging.debug(f'REQUEST: {request}')
    next_state = ""
    # states
    # 0: introduction not made
    # 1: introduction made
    # 2: mail from:
    # 3: rctp to:
    # 4: data
    # 5: quit
    # 6: unknown command
    # 7: out of order
    # 8: rset
    # 9: invalid syntax
    # 10: invalid email
    # 11: help 
    if (request.get('command') == 'QUIT'):
        logging.debug(f'COMMAND: QUIT')
        next_state = 5
    elif (request.get('command') == 'HELP'):
        next_state = 11
    elif (previous_state == 0):
        logging.debug(f'PREVIOUS STATE: 0')
        if (request.get('command') == 'HELO'):
            if (request.get('message') == SERVER_NAME):
                next_state = 1
            elif (request.get('message').upper() == 'SERVER'):
                next_state = 1
            else:
                next_state = 9
        else:
            next_state = 0
    else:
        logging.debug(f'PREVIOUS STATE: != 0 and COMMAND != QUIT')
        if (request.get('command') == 'RSET'):
            next_state = 8
        elif (request.get('command') == 'HELO'):
            if (request.get('message') == SERVER_NAME):
                next_state = 1
            elif (request.get('message').upper() == 'SERVER'):
                next_state = 1
            else:
                next_state = 9
        elif (request.get('command') == 'MAIL FROM'):
            if ((previous_state == 1) or (previous_state == 4)):
                if (validate_email_address(request.get('message'), SERVER_NAME)):
                    next_state = 2
                else:
                    next_state = 10
            else:
                next_state = 7
        elif (request.get('command') == 'RCPT TO'):
            if ((previous_state == 2) or (previous_state == 3)):
                if (validate_email_address(request.get('message'), SERVER_NAME)):
                    next_state = 3
                else:
                    next_state = 10
            else:
                next_state = 7
        elif (request.get('command') == 'DATA'):
            next_state = 4
        else:
            logging.debug(f'DEFAULT')
            next_state = 6
    logging.debug(f'NEXT STATE: {next_state}')
    return next_state

def get_smtp_request(client_request: str, address):
    """
        Generate request packet from client request. Returns request packet.
    """
    logging.debug(f'FORMATTING SMTP REQUEST')
    smtp_request = {
        'ip': "",
        'port': "",
        'command': 'UNKN',
        'message': "",
        'length': ""
    }
    split_request = ''
    if (client_request.count(':')):
        logging.debug(f": found in request")
        split_request = client_request.split(':', 1)
    else:
        logging.debug(f": NOT found in request")
        split_request = client_request.split(' ', 1)
    logging.debug(f'{split_request}')
    smtp_request['command'] = split_request[0].upper().strip()
    smtp_request['ip'], smtp_request['port'] = address
    smtp_request['length'] = len(split_request)
    if (len(split_request) == 2):
        smtp_request['message'] = split_request[1].strip()
    return smtp_request


def simple_smtp(connection_socket, address):
    """
        Simple SMTP server functions. 
        Accepts commands: HELO, MAIL FROM, RCPT TO, DATA, HELP, QUIT, and RSET.
    """

    logging.info(f"Connected to {address[0]} on port {address[1]}.")
    current_state = 0
    previous_state = 0
    logging.debug(f"current state = {current_state}")
    logging.debug(f"pervious_state = {previous_state}")

    Sender_address = ''
    Recipient_list = []
    Mail_message = ''
    try:
        connection_socket.send(GREETING.encode())
        while True:            
            client_request = connection_socket.recv(BUFFER).decode()
            logging.debug(f"REQUEST FROM: {address[0]} on port {address[1]}")
            logging.debug(f"RAW REQUEST:\n{client_request}")
            smtp_request = get_smtp_request(client_request, address)
            current_state = get_state(previous_state, smtp_request)

            if (0 == current_state):
                response = ERROR_503 + ' Polite people introduce themselves first.'
            elif (1 == current_state):
                response = f'250 {SERVER_NAME}: Hello {address[0]}, pleased to meet you.'
            elif (2 == current_state):
                Sender_address = smtp_request.get('message')
                response = f'250 {Sender_address} ... Sender Ok'
            elif (3 == current_state):
                Recipient_list.append(smtp_request.get('message'))
                response = f'250 {Recipient_list[-1]} ... Recipient Ok'
            elif (4 == current_state):
                request_message = ''
                subject = 'No subject.'
                response = f'354 Start mail input; end with <CRLF>.<CRLF>'
                connection_socket.send(response.encode())
                while True:
                    request_message = connection_socket.recv(BUFFER).decode()
                    logging.debug(f'mail message:{request_message}')
                    if (request_message == '.'):
                        logging.debug(f'Mail from {Sender_address} complete.')
                        break
                    else:
                        if request_message == '\n':
                            Mail_message += request_message
                        elif ((request_message.split(':', 1)[0].upper()) == 'SUBJECT'):
                            subject = request_message.split(':', 1)[1]
                        else:
                            Mail_message += request_message + '\n'
                email = {
                        'date': str(datetime.datetime.now(tz=None)),
                        'sender': Sender_address,
                        'recipient': '',
                        'subject': subject,
                        'body': Mail_message
                        }
                try:        
                    for recipient in Recipient_list:
                        email['recipient'] = recipient
                        write_mail(email)
                    response = '250 Mail accepted for delivery.'
                except Exception as e:
                    logging.info(f'mail write failure: {e}')
                    response = '250 Mail accepted for delivery.'
                Sender_address = ''
                Recipient_list = []
                Mail_message = ''
                previous_state = current_state
                current_state = 1
            elif (5 == current_state):
                logging.debug("Client 'QUIT', closing connection.")
                response = QUIT_221
            elif (6 == current_state):
                logging.debug(f'UNKNON COMMAND')
                response = ERROR_500
            elif (7 == current_state):
                logging.debug(f'OUT OF SEQUENCE COMMANDS')
                response = ERROR_503
            elif (8 == current_state):
                logging.debug(f'resetting state')
                Sender_address = ''
                Recipient_list = []
                Mail_message = ''
                response = '250 RESET Complete.'
            elif (9 == current_state):
                logging.debug(f'Invalid syntax in client request')
                response = ERROR_501
                if ('HELO' == smtp_request.get('command')):
                    response +=  HELO_SYNTAX
                elif ('MAIL FROM' == smtp_request.get('command')):
                    response += MAIL_SYNTAX
                elif ('RCPT TO' == smtp_request.get('command')):
                    response += RCPT_SYNTAX
                elif ('DATA' == smtp_request.get('command')):
                    response += DATA_SYNTAX 
                else:
                    response = ERROR_500
                # invalid syntax does not change previous state to current
            elif (10 == current_state):
                response = (ERROR_501 + 
                            INVALID_EMAIL_ADDRESS + 
                            smtp_request.get('message')) 
            elif (11 == current_state):
                if ('HELO' == smtp_request.get('message').upper()):
                    response = HELP_HELO
                elif ('MAIL' == smtp_request.get('message').upper()):
                    response = HELP_MAIL
                elif ('RCPT' == smtp_request.get('message').upper()):
                    response = HELP_RCPT
                elif ('DATA' == smtp_request.get('message').upper()):
                    response = HELP_DATA
                elif ('RSET' == smtp_request.get('message').upper()):
                    response = HELP_RSET
                elif ('QUIT' == smtp_request.get('message').upper()):
                    response = HELP_QUIT    
                else:
                    response = HELP_TEXT
            else:
                logging.critical(f'Unknow response')
                response = I_DONT_KNOW
                current_state = previous_state = 0
            
            connection_socket.send(response.encode())
            if (5 == current_state):
                current_state = previous_state = 0
                break
            elif (6 == current_state):
                current_state = previous_state
            elif (7 == current_state):
                current_state = previous_state
            elif (8 == current_state):
                current_state = previous_state = 1
            elif (9 == current_state):
                current_state = previous_state
            elif (10 == current_state):
                current_state = previous_state
            else:
                previous_state = current_state
    except Exception as e:
        logging.critical(e)
    finally:
        logging.info(
            f"Closing connection from {address[0]} on port {address[1]}")
        connection_socket.close()


def server(function):
    """Server driver function."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    if directory_exists('db'):
        logging.info(f'db directory exists')
    else:
        create_directory('db')
        logging.info(f'Created db directory.')

    Mail_folders = list_of_files_in_directory('DB')

    try:

        server_socket.bind(('', args.port))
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


if __name__ == "__main__":
    server(simple_smtp)
    pass
