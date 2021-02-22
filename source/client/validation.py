#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 06/07/2020
#
#	Filename: regex.py
#
#	Description: Collection of regex validation functions
#
#
import logging

import re



def validate_email_address(email_address: str, SERVER_NAME) -> bool:
    """Validates an email address of the format 
            '^[a-zA-Z0-9]+"+"@" + SERVER_NAME + "$"' 
        where SERVER_NAME is a global with the name of a valid server.
    """
    logging.debug(f'VALIDATING EMAIL ADDRESS: {email_address}')
    valid = False
    valid_address = "^[a-zA-Z0-9]+@" + SERVER_NAME + "$"
    logging.debug(f'valid email address format: {valid_address}')
    if (re.search(valid_address, email_address)):
        valid = True
    else:
        valid = False
    logging.debug(f'VALID EMAIL ADDRESS: {valid}')
    return valid
 

def validate_http_header(http_packet: str) -> bool:
    """Validate an http header"""
    return False

def validate_ipv4(address: str) -> bool:
    address_valid = True
    split_address = address.split('.')
    if 4 == len(split_address): 
        logging.debug(f'{address} has valid split length')
        pass
    else: address_valid = False
    for x in split_address:
        logging.debug(f'checking {x}')
        logging.debug(x.isnumeric())
        if x.isnumeric() and 0 <=int(x) <= 255 and 0 < len(str(x)) <= 3:
                logging.debug(f'{x} is valid')    
                pass
        else: 
            logging.debug(f'{x} is not valid')
            address_valid = False
    return address_valid

def validate_port(port_number: str) -> bool:
    valid_port = False
    if port_number.isnumeric() and 1023 < int(port_number) < 65536:
        valid_port = True
    return valid_port

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    email_list = [
        "carl@server.edu", 
        "95carl@server.edu", 
        "carlserver.edu", 
        'carl@server.',
        'carl98@server.edu'
        ]
    server = "server.edu"
    
    ip_addresses = [
        "192.168.0.1",
        "146.163.245.1",
        "192.168.0000.1",
        "192.168.x.1",
        "266.168.0.1", 
        ".0.0.0"
    ]

    port_list = [
        '1022', 
        '65536',
        '40000'
    ]

    print('testing email list ')
    for t in email_list:
        print(f'{t} is valid email: {validate_email_address(t, server)}')
    
    print('testing ip addresses')
    for x in ip_addresses:
        print(f'{x} is valid IPv4: {validate_ipv4(x)}')

    print('testing port list')
    for x in port_list:
        print(f'{x} is valid port: {validate_port(x)}')
