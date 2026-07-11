"""Email service package.

Exposes the public surface of the email layer:
    EmailService  — high-level façade consumed by feature services.
    SmtpEmailSender — concrete SMTP implementation of EmailSender.
"""

from app.services.email.email_service import EmailService
from app.services.email.smtp_sender import SmtpEmailSender

__all__ = ["EmailService", "SmtpEmailSender"]
