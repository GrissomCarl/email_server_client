#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 02/19/2021
#
#	Filename: Address_class.py
#
"""
IP address class object to hold IP address and port for connecting to server.
"""

import logging

class Server_Address_Info():
    def __init__(self):
        self.address = ''
        self.port = 0
    def set_address(self, address: str):
        self.address = address
    def set_port(self, port: int):
        self.port = port
    def set_config(self, config_file: str):
        with open(config_file, 'r') as config:
            config_data = config.readlines()
        # remove config id's and strip config data
        logging.debug(config_data)
        logging.debug(config_data[0].split('=')[1].strip())
        logging.debug(config_data[1].split('=')[1].strip())
        # set server address and port number
        self.set_address(config_data[0].split('=')[1].strip())
        self.set_port(int(config_data[1].split('=')[1].strip()))
    def address_info(self):
        return (self.address, self.port)


