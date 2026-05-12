import smtplib
from email.message import EmailMessage

# configuraton 
email_sender = 'enkeeh30@gmail.com'
email_password = 'jajn fete fxfc qnme'
email_receiver = 'alidoufranck@gmail.com'


# creation de message 
msg = EmailMessage()
msg.set_content("salut willy c'est maintenant je viens de coder le wé hein")
msg['subject']= 'envoie d\'email '
msg['From'] = email_sender
msg['To'] = email_receiver

# envoi 

try :
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smpt:
        smpt.login(email_sender, email_password)
        smpt.send_message(msg)
    print("email envoyé avec succès")
except Exception as e :
    print(f"erreur : {e}")
