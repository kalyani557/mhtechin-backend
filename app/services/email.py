import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings
import logging
logger = logging.getLogger(__name__)

def _send(to, subject, html_body):
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = settings.EMAIL_FROM
        msg["To"] = to
        msg.attach(MIMEText(html_body, "html"))
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.sendmail(settings.EMAIL_FROM, to, msg.as_string())
        logger.info("Email sent to " + to)
    except Exception as e:
        logger.error("Email failed: " + str(e))

def send_welcome_email(to, name):
    _send(to, "Welcome to MHTECHIN!", "Hello " + name + ", your account is ready.")

def send_invoice_email(to, invoice_number, total):
    _send(to, "Invoice " + invoice_number + " Paid", "Payment received. Amount: Rs." + str(total))

def send_custom_email(to, subject, body):
    _send(to, subject, body)
