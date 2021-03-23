# SMTP Client #
The SMTP Client is a basic messgae relay with all verification done on the server.
Client program will guide user interactions with the server prompting the user to send 
email, enter sender address, enter reciepient addresses, enter the subject line and the 
mail content.

### Basic Program Flow ###
./smtp_client \<config file path>
- get smtp IP address and port numbers from config file
- while not logged in
  - connect to server
  - Prompt user for username 
    - if response 334 
      - Prompt for user password
      - send password to Server
        - if valid user
          - logged in = TRUE
    - else
      - confirm user name
      - if username good
        - register user
        - display server response
        - logged in = FALSE
        - close server connection
- while looged in
  - Prompt for sending email address
    - if not sending email
      - logged in = FALSE 
      - break
  - Prompt for RCPT
  - while adding RCPT     
    - Prompt for RCPT 
  - Prompt for Subject line
  - Prompt for email message


# SMTP Server #
The SMTP server respondse to SMTP requests.  
Supported SMTP requests:
- HELO
- HELP
- AUTH
- MAIL FROM
- RCPT TO
- DATA
- RSET

### Supported Sever Comands ### 
- HELO server
- AUTH username 
  - if user is not registered 
    - register user 
  - else validate user
- MAIL FROM sender@email_address
- RCPT TO recipient@email_address
    - repeatable up to 100 receipients
- DATA
  - SUBJECT: optional
  - email content
  - end with \<CLRF> . \<CLRF>
 

