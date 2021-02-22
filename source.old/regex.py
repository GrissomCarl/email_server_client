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
            '^[]^[a-zA-Z0-9]+"+"@" + SERVER_NAME + "$"' 
        where SERVER_NAME is a global with the name of a valid server.
    """
    logging.debug(f'VAlIDATING EMAIL ADDRESS: {email_address}')
    valid = False
    valid_address = "^[a-zA-Z0-9]+@" + SERVER_NAME + "$"
    logging.debug(f'valid email address format: {valid_address}')
    if (re.search(valid_address, email_address)):
        valid = True
    else:
        valid = False
    logging.debug(f'VALID EMAIL ADDRESS: {valid}')
    return valid
 
