import smtplib
from email.message import EmailMessage

def send_email(receiver, subject, message):

    sender = "noorulainsarfraz4@gmail.com"
    password = "fifiwyuuoujhkgem"

    msg = EmailMessage()

    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    msg.set_content(message)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender, password)
            smtp.send_message(msg)

        return "Email Sent Successfully!"

    except Exception as e:
        return f"Error: {e}"