#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 03/21/2021
#
#	Filename: smtp_reciever.py
#
#	Description: SMTP recieving server. Controls the recieving of emails, from #        sending clients. Enforces protocol, Authenticates clients, stores mail in
#

import argparse     # parser for command line arguments
import logging
import threading
import datetime
import socket

from modules.file_functions import *
from modules.constants import *
from modules.validation import validate_email_address

parser = argparse.ArgumentParser(description="http mail sever module.")
parser.add_argument(metavar='config_file', type=str, dest='config_file')
args = parser.parse_args()

def get_server_ports(config_file):
    http_port = ''
    smtp_port = ''
    with open(config_file, 'r') as config:
        ports = config.readlines()
        smtp_port = ports[0].split('=')[1].strip()
        http_port = ports[1].split('=')[1].strip()
    return http_port, smtp_port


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
    split_request = ''
    if (client_request.count(':')):
        logging.debug(f": found in request")
        split_request = client_request.split(':', 1)
    else:
        logging.debug(f": NOT found in request")
        split_request = client_request.split(' ', 1)
    logging.debug(f'{split_request}')
    smtp_request['command'] = split_request[0].upper().strip()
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
            smtp_request = get_smtp_request(client_request)
            current_state = get_state(previous_state, smtp_request)

            # if request.get('command') == HELP:
                # if ('HELO' == smtp_request.get('message').upper()):
                #     response = HELP_HELO
                # elif ('MAIL' == smtp_request.get('message').upper()):
                #     response = HELP_MAIL
                # elif ('RCPT' == smtp_request.get('message').upper()):
                #     response = HELP_RCPT
                # elif ('DATA' == smtp_request.get('message').upper()):
                #     response = HELP_DATA
                # elif ('RSET' == smtp_request.get('message').upper()):
                #     response = HELP_RSET
                # elif ('QUIT' == smtp_request.get('message').upper()):
                #     response = HELP_QUIT
                # else:
                #     response = HELP_TEXT
            # else not introduced
                # make introduction
            
            # else if not authenticated
                # authenticate user
            
            # else if introduced and authenticated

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
                if ((request_message.split(':', 1)[0].upper()) == 'SUBJECT'):
                            subject = request_message.split(':', 1)[1]
                            logging.debug(f'subject message:{request_message}')
                while True:
                    request_message = connection_socket.recv(BUFFER).decode()
                    logging.debug(f'mail message:{request_message}')
                    if (request_message == '.'):
                        logging.debug(f'Mail from {Sender_address} complete.')
                        break
                    else:
                        if request_message == '\n':
                            Mail_message += request_message
                            logging.debug(f'message:{request_message}')
                        else:
                            Mail_message += request_message + '\n'
                            logging.debug(f'message:{request_message}')

                email['date'] = str(datetime.datetime.now(tz=None))
                email['sender'] = Sender_address
                email['recipient'] = Recipient_list
                email['subject'] = subject
                email['body'] = Mail_message

                try:
                    for recipient in Recipient_list:
                        write_mail(email)
                    response = '250 Mail accepted for delivery.'
                except Exception as e:
                    logging.info(f'mail write failure: {e}')
                    response = '500 mail failure'
                Sender_address = ''
                Recipient_list = []
                Mail_message = ''
                email.clear()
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
                    response += HELO_SYNTAX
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
            elif (11 == current_state):
                current_state = previous_state
            else:
                previous_state = current_state
    except Exception as e:
        logging.critical(e)
    finally:
        logging.info(
            f"Closing connection from {address[0]} on port {address[1]}")
        connection_socket.close()




if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    http_port, smtp_port = get_server_ports(args.config_file)
    print(f'http:{http_port} smtp:{smtp_port}')
    
    insure_server_files('db', 'db/.userpass')
    
    server(simple_smtp, smtp_port)

