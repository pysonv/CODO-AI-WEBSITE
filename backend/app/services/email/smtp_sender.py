"""SMTP transport implementation of the EmailSender interface.

This is the only file in the codebase that imports ``smtplib``.
Replacing SMTP with SendGrid, Amazon SES, or Mailgun requires only
creating a new module that satisfies the ``EmailSender`` Protocol —
no other file needs to change.

Security notes:
    - SMTP credentials are never logged.
    - SMTP exception details are never propagated to callers; only an
      ``EmailDeliveryError`` is raised.
    - TLS or SSL is enforced based on configuration.
"""

from __future__ import annotations

import logging
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from app.core.exceptions import EmailDeliveryError
from app.services.email.base import EmailMessage, EmailSender

logger = logging.getLogger(__name__)


class SmtpEmailSender:
    """Concrete SMTP implementation of the ``EmailSender`` Protocol.

    Supports both STARTTLS (port 587) and SSL-wrapped connections
    (port 465) depending on the caller-supplied settings.

    Args:
        host: SMTP server hostname.
        port: SMTP server port.
        username: SMTP account username (used for AUTH LOGIN).
        password: SMTP account password.  Never logged.
        use_tls: When ``True``, upgrade the plain connection with STARTTLS.
        use_ssl: When ``True``, open an SSL-wrapped connection from the start.
                 Mutually exclusive with ``use_tls``; ``use_ssl`` takes
                 precedence when both are ``True``.
    """

    def __init__(
        self,
        *,
        host: str,
        port: int,
        username: str,
        password: str,
        use_tls: bool = True,
        use_ssl: bool = False,
    ) -> None:
        self._host = host
        self._port = port
        self._username = username
        self._password = password
        self._use_tls = use_tls
        self._use_ssl = use_ssl

    # ── Public interface ───────────────────────────────────────────────────────

    def send(self, message: EmailMessage) -> None:
        """Dispatch a single email via SMTP.

        Builds a ``multipart/alternative`` MIME message containing both a
        plain-text fallback and an HTML body, then delivers it over a
        properly secured connection.

        Args:
            message: The fully composed ``EmailMessage`` to deliver.

        Raises:
            EmailDeliveryError: Wraps any SMTP or OS-level exception so that
                callers remain decoupled from ``smtplib`` internals.
        """
        mime_message = self._build_mime(message)
        try:
            if self._use_ssl:
                self._send_ssl(mime_message, message.recipient)
            else:
                self._send_starttls(mime_message, message.recipient)
            logger.info(
                "Email sent: subject=%r to=%s",
                message.subject,
                message.recipient,
            )
        except smtplib.SMTPAuthenticationError:
            logger.error(
                "SMTP authentication failed for username=%s — "
                "check SMTP_USERNAME and SMTP_PASSWORD.",
                self._username,
            )
            raise EmailDeliveryError("SMTP authentication failure.") from None
        except smtplib.SMTPConnectError as exc:
            logger.error(
                "SMTP connection error to %s:%s — %s",
                self._host,
                self._port,
                exc,
            )
            raise EmailDeliveryError("SMTP connection failed.") from exc
        except smtplib.SMTPException as exc:
            logger.error(
                "SMTP error while sending to %s — %s",
                message.recipient,
                exc,
            )
            raise EmailDeliveryError("SMTP operation failed.") from exc
        except OSError as exc:
            logger.error(
                "Network error while connecting to SMTP host %s — %s",
                self._host,
                exc,
            )
            raise EmailDeliveryError("Network error during email delivery.") from exc

    # ── Private helpers ────────────────────────────────────────────────────────

    def _build_mime(self, message: EmailMessage) -> MIMEMultipart:
        """Construct a ``multipart/alternative`` MIME message.

        Args:
            message: Source ``EmailMessage`` value object.

        Returns:
            A fully assembled ``MIMEMultipart`` ready for ``smtplib`` dispatch.
        """
        mime = MIMEMultipart("alternative")
        mime["Subject"] = message.subject
        mime["From"] = f"{message.sender_name} <{message.sender_email}>"
        mime["To"] = message.recipient
        mime.attach(MIMEText(message.plain_text, "plain", "utf-8"))
        mime.attach(MIMEText(message.html, "html", "utf-8"))
        return mime

    def _send_starttls(self, mime: MIMEMultipart, recipient: str) -> None:
        """Open a plain SMTP connection and upgrade it with STARTTLS.

        Args:
            mime: The assembled MIME message.
            recipient: Destination address for the SMTP RCPT command.
        """
        with smtplib.SMTP(self._host, self._port, timeout=15) as server:
            server.ehlo()
            if self._use_tls:
                server.starttls()
                server.ehlo()
            server.login(self._username, self._password)
            server.sendmail(mime["From"], recipient, mime.as_string())

    def _send_ssl(self, mime: MIMEMultipart, recipient: str) -> None:
        """Open a direct SSL-wrapped SMTP connection (port 465).

        Args:
            mime: The assembled MIME message.
            recipient: Destination address for the SMTP RCPT command.
        """
        with smtplib.SMTP_SSL(self._host, self._port, timeout=15) as server:
            server.login(self._username, self._password)
            server.sendmail(mime["From"], recipient, mime.as_string())
