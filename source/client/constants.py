#!/usr/bin/env python3
#
#	Author: Carl Grissom
#
#	Date: 06/03/2020
#
#	Filename: constants.py
#
#	Description: constant text for smtp_server.py
#
#

BUFFER = 1024
MAX_CONNECTIONS = 10
SERVER_NAME = '447.edu'
HELO_SYNTAX = 'HELO <server name>'
MAIL_SYNTAX = 'MAIL FROM: <sender address>'
RCPT_SYNTAX = 'RCPT TO: <recipient address>'
DATA_SYNTAX = 'DATA'
RSET_SYNTAX = 'RSET'
QUIT_SYNTAX = 'QUIT'

ERROR_501 = '501 Invalid Syntax or parameters command syntax: '
ERROR_500 = '500 Syntax Error, Unrecognized Command. '
ERROR_503 = '503 Out of Sequence Commands: HELO->MAIL->RCPT(repeatable)->DATA: '

GREETING = '220 447.edu SSMTP'

DATA_355 = '355 Continue'
QUIT_221 = '221 ' + SERVER_NAME + ' closing connection...'

INVALID_EMAIL_ADDRESS = 'Invalid email address provided. '


HELP_BEGIN = '\n214 CAG-447 simplemail version 1.0\n'
HELP_END = '\n214 END of HELP'

HELP_TEXT = HELP_BEGIN + '\n214 What can I help you with:'
HELP_TEXT += '\n214 \tHELO\tMAIL\tRCPT\tDATA\tRSET\tQUIT\n'
HELP_TEXT += '\n214 For more information use "HELP <topic>' + HELP_END

HELP_HELO = HELP_BEGIN + '\n214 ' + HELO_SYNTAX
HELP_HELO += '\n214\tIntroduce yourself to the server\n'
HELP_HELO += '\n214\tUsing ' + HELO_SYNTAX 
HELP_HELO += '\n214\tafter initial introduction will reset system. \n' + HELP_END

HELP_MAIL = HELP_BEGIN + '\n214 ' + MAIL_SYNTAX
HELP_MAIL += '\n214\tSets Sender address.' + HELP_END

HELP_RCPT = HELP_BEGIN + '\n214 ' + RCPT_SYNTAX
HELP_RCPT += '\n214\tSets the mail recipient(s). '
HELP_RCPT += '\n214\tCan be repeated for multiple recipients.' + HELP_END

HELP_DATA = HELP_BEGIN + '\n214 ' + DATA_SYNTAX
HELP_DATA += '\n214\tBegins email body. Subject can be added as first '
HELP_DATA += '\n214\tline, otherwise Subject will be \'No Subject\' No '
HELP_DATA += '\n214\tother commands are useable until ended with '
HELP_DATA += '\n214\t\'<CRLF>.<CRLF>\'' + HELP_END

HELP_RSET = HELP_BEGIN + '\n214 ' + RSET_SYNTAX
HELP_RSET += '\n214\tResets system interactions.' + HELP_END

HELP_QUIT = HELP_BEGIN + '\n214 ' + QUIT_SYNTAX
HELP_QUIT += '\n214\tEnds connection to server.' + HELP_END

I_DONT_KNOW = '500 Dropped through the blackest hole returning to before we meet.\n'
I_DONT_KNOW += '\tPlease introduce yourself again.'
