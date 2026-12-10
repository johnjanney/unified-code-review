# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Outgoing email."""
import logging
import smtplib
from email.message import EmailMessage

from fdesk.config import settings

log = logging.getLogger("fdesk.mail")


def send(to: str | list[str], subject: str, body: str, attachments: list[tuple[str, bytes, str]] | None = None) -> None:
    message = EmailMessage()
    message["From"] = settings.mail_from
    message["To"] = ", ".join(to) if isinstance(to, list) else to
    message["Subject"] = subject.replace("\n", " ").replace("\r", " ")[:200]
    message.set_content(body)
    for filename, data, mime in attachments or []:
        maintype, _, subtype = mime.partition("/")
        message.add_attachment(data, maintype=maintype, subtype=subtype or "octet-stream", filename=filename)
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=30) as smtp:
        smtp.send_message(message)
    log.info("mail sent", extra={"fields": {"subject": message["Subject"], "recipients": len(message["To"].split(","))}})
