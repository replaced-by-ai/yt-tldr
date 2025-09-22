import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(subject, body, sender_email, recipient_email, smtp_server, smtp_port, smtp_username, smtp_password):
    """
    Sends an email using SMTP.

    Args:
        subject: The subject of the email.
        body: The body of the email.
        sender_email: The sender's email address.
        recipient_email: The recipient's email address.
        smtp_server: The SMTP server address.
        smtp_port: The SMTP server port.
        smtp_username: The username for the SMTP server.
        smtp_password: The password for the SMTP server.

    Returns:
        True if the email was sent successfully, False otherwise.
    """
    try:
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = recipient_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))

        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(smtp_username, smtp_password)
            server.sendmail(sender_email, recipient_email, message.as_string())

        print("Email sent successfully!")
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

if __name__ == '__main__':
    # The user needs to set the following environment variables manually.
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = os.getenv("SMTP_PORT")
    smtp_username = os.getenv("SMTP_USERNAME")
    smtp_password = os.getenv("SMTP_PASSWORD")
    sender_email = os.getenv("SENDER_EMAIL")
    recipient_email = os.getenv("RECIPIENT_EMAIL")

    if all([smtp_server, smtp_port, smtp_username, smtp_password, sender_email, recipient_email]):
        subject = "Test Email from YouTube Summarizer"
        body = "This is a test email to verify the email sending functionality."

        # The port needs to be an integer
        try:
            smtp_port = int(smtp_port)
            send_email(subject, body, sender_email, recipient_email, smtp_server, smtp_port, smtp_username, smtp_password)
        except ValueError:
            print("SMTP_PORT must be an integer.")

    else:
        print("One or more SMTP environment variables are not set.")
        print("Please set SMTP_SERVER, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD, SENDER_EMAIL, and RECIPIENT_EMAIL.")
