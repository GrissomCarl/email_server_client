#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 06/07/2020
#
#	Filename: test_constants.py
#
#	Description: constants for test client: commands issued
#
#


Test001 = [
    'helo server', 
    'mail from: test@447.edu',
    'rcpt to: chad@447.edu',
    'data',
    'Subject: Test001 message 1',
    'This is  message from test001 to chad@447.edu from test@447.edu.',
    'If this message has been written to a file or been pulled from the UDP HTTP',
    'server than this test is working.',
    '',
    'Thanks',
    'Test001',
    '.',
    'QUIT'
]

Test002 = [
    'helo 447.edu', 
    'mail from: test@447.edu',
    'rcpt to: chad@447.edu',
    'rcpt to: jeff@447.edu',
    'rcpt to: test@447.edu',
    'data',
    'Subject: Test002 message 1',
    'This is  message from test@447.edu (test002) to chad@447.edu, jeff@447.edu, ',
    'and test@447.edu. If this message has been written to a file or been pulled ',
    'from the UDP HTTP server than this test is working.',
    '',
    'Thanks',
    'Test002',
    '.',
    'mail from: test@447.edu',
    'rcpt to: chad@447.edu',
    'rcpt to: jeff@447.edu',
    'rcpt to: test@447.edu',
    'rset',
    'mail from: test@447.edu',
    'rcpt to: chad@447.edu',
    'rcpt to: jeff@447.edu',
    'rcpt to: test@447.edu',
    'data',
    'Subject: Test002 message 2',
    'This is  message from test@447.edu (test002) to chad@447.edu, jeff@447.edu,',
    'and test@447.edu. If this message has been written to a file or been pulled',
    'from the UDP HTTP server than this test is working.',
    '',
    'Thanks',
    'Test002',
    '.',
    'QUIT'
]

Test003 = [
    'helo 447.edu', 
    'mail from: test@447.edu',
    'rcpt to: jeff@447.edu',
    'data',
    'Subject: Test003 message 1',
    'This is  message from test@447.edu (test003) to jeff@447.edu.', 
    'If this message has been written to a file or been pulled ',
    'from the UDP HTTP server than this test is working.',
    '',
    'Thanks',
    'Test003',
    '.',
    'mail from: test@447.edu',
    'rcpt to: chad@447.edu',
    'rcpt to: jeff@447.edu',
    'rcpt to: test@447.edu',
    'rset',
    'mail from: test@447.edu',
    'rcpt to: chad@447.edu',
    'rcpt to: jeff@447.edu',
    'rcpt to: mike@447.edu',
    'data',
    'Subject: Test003 message 2',
    'This is  message from test@447.edu (test003) to chad@447.edu, jeff@447.edu,',
    'and mike@447.edu. If this message has been written to a file or been pulled',
    'from the UDP HTTP server than this test is working.',
    '',
    'Thanks',
    'Test003',
    '.',
    'QUIT'
]



