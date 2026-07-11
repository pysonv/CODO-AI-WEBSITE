"""High-level email notification façade.

``EmailService`` is the only email-related object that feature services
(contact_service, demo_service) interact with.  It hides:

    - Which transport (SMTP / SES / SendGrid) is in use.
    - Whether user acknowledgements are enabled.
    - All failure handling — a failed email is logged and silently swallowed
      so that the API request always succeeds after a successful DB insert.

Dependency injection:

    ``EmailService`` receives an ``EmailSender`` implementation at
    construction time.  In production, the route layer passes an
    ``SmtpEmailSender``.  In tests, a ``MagicMock`` is passed instead,
    allowing full control without touching the network.
"""

from __future__ import annotations

import logging
from datetime import datetime

from app.core.exceptions import EmailDeliveryError
from app.services.email.base import EmailMessage, EmailSender
from app.services.email import templates
from app.settings import Settings

logger = logging.getLogger(__name__)


class EmailService:
    """Orchestrates email composition and dispatch for all feature modules.

    Args:
        sender: Any object satisfying the ``EmailSender`` Protocol.
        settings: Application settings instance (read-only).
    """

    def __init__(self, sender: EmailSender, settings: Settings) -> None:
        self._sender = sender
        self._settings = settings

    # ── Public interface ───────────────────────────────────────────────────────

    def send_contact_notifications(
        self,
        *,
        full_name: str,
        email: str,
        phone: str,
        organization: str,
        purpose: str,
        message: str,
        timestamp: datetime,
    ) -> None:
        """Send admin notification (and optionally user acknowledgement) for a
        contact form submission.

        This method is fire-and-forget: any ``EmailDeliveryError`` is caught,
        logged at ERROR level, and suppressed.  The calling service layer must
        not retry or handle the failure.

        Args:
            full_name: Submitter's full name.
            email: Submitter's email address.
            phone: Submitter's phone number.
            organization: Submitter's organisation.
            purpose: Enquiry purpose.
            message: Enquiry message body.
            timestamp: UTC datetime of the original submission.
        """
        if not self._settings.smtp_enabled:
            logger.warning(
                "Email notifications are disabled — SMTP is not configured. "
                "Set SMTP_HOST, SMTP_USERNAME, and SMTP_FROM_EMAIL to enable."
            )
            return

        self._send_admin_notification(
            content=templates.build_contact_notification(
                full_name=full_name,
                email=email,
                phone=phone,
                organization=organization,
                purpose=purpose,
                message=message,
                timestamp=timestamp,
            ),
            context=f"contact notification for {email}",
        )

        if self._settings.SEND_USER_ACKNOWLEDGEMENT:
            self._send_user_acknowledgement(
                content=templates.build_contact_acknowledgement(
                    full_name=full_name,
                    timestamp=timestamp,
                ),
                recipient=email,
                context=f"contact acknowledgement to {email}",
            )

    def send_demo_notifications(
        self,
        *,
        full_name: str,
        email: str,
        phone: str,
        organization: str,
        timestamp: datetime,
    ) -> None:
        """Send admin notification (and optionally user confirmation) for a
        demo request submission.

        This method is fire-and-forget: any ``EmailDeliveryError`` is caught,
        logged at ERROR level, and suppressed.

        Args:
            full_name: Applicant's full name.
            email: Applicant's email address.
            phone: Applicant's phone number.
            organization: Applicant's organisation.
            timestamp: UTC datetime of the original submission.
        """
        if not self._settings.smtp_enabled:
            logger.warning(
                "Email notifications are disabled — SMTP is not configured. "
                "Set SMTP_HOST, SMTP_USERNAME, and SMTP_FROM_EMAIL to enable."
            )
            return

        self._send_admin_notification(
            content=templates.build_demo_notification(
                full_name=full_name,
                email=email,
                phone=phone,
                organization=organization,
                timestamp=timestamp,
            ),
            context=f"demo notification for {email}",
        )

        if self._settings.SEND_USER_ACKNOWLEDGEMENT:
            self._send_user_acknowledgement(
                content=templates.build_demo_acknowledgement(
                    full_name=full_name,
                    timestamp=timestamp,
                ),
                recipient=email,
                context=f"demo acknowledgement to {email}",
            )

    # ── Private helpers ────────────────────────────────────────────────────────

    def _send_admin_notification(
        self, *, content: templates.EmailContent, context: str
    ) -> None:
        """Deliver a notification to the configured admin address.

        Args:
            content: Rendered ``EmailContent`` from the template layer.
            context: Human-readable description used in log messages.
        """
        if not self._settings.ADMIN_NOTIFICATION_EMAIL:
            logger.warning(
                "Skipping admin email for %s — ADMIN_NOTIFICATION_EMAIL is not set.",
                context,
            )
            return

        self._dispatch(
            recipient=self._settings.ADMIN_NOTIFICATION_EMAIL,
            content=content,
            context=context,
        )

    def _send_user_acknowledgement(
        self,
        *,
        content: templates.EmailContent,
        recipient: str,
        context: str,
    ) -> None:
        """Deliver an acknowledgement email directly to the submitter.

        Args:
            content: Rendered ``EmailContent`` from the template layer.
            recipient: Submitter's validated email address.
            context: Human-readable description used in log messages.
        """
        self._dispatch(recipient=recipient, content=content, context=context)

    def _dispatch(
        self,
        *,
        recipient: str,
        content: templates.EmailContent,
        context: str,
    ) -> None:
        """Build an ``EmailMessage`` and call the injected sender.

        Absorbs ``EmailDeliveryError`` — the caller always succeeds.

        Args:
            recipient: Validated destination email address.
            content: Rendered ``EmailContent`` value object.
            context: Human-readable description used in log messages.
        """
        message = EmailMessage(
            recipient=recipient,
            subject=content.subject,
            plain_text=content.plain_text,
            html=content.html,
            sender_name=self._settings.SMTP_FROM_NAME,
            sender_email=self._settings.SMTP_FROM_EMAIL,
        )
        try:
            self._sender.send(message)
        except EmailDeliveryError as exc:
            logger.error(
                "Email delivery failed for %s — %s",
                context,
                exc,
            )
