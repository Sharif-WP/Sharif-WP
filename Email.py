#set a two factor authentication process
#generate an email password
#write a function to send the email

from email.message import EmailMessage
from i import password
import ssl 
import smtplib

email_sender = 'sharif.ssebuguzi@studmc.kiu.ac.ug'
email_password = password

email_receiver =  ''

subject = 'Tell Sharif to make this work out as planned'
body = """
This is what i want to do for my business
    """
    
em = EmailMessage()
em['From'] = email_sender
em['To'] = email_receiver
em['subject'] = subject
em.set_content(body)

context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465, context = context) as smtp:
    smtp.login(email_sender, email_password)
    smtp.sendmail(email_sender, email_receiver, em.as_string())

