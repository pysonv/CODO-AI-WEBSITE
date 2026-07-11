"""Unit tests for the email service layer.

Tests are entirely isolated from SMTP, MongoDB, and FastAPI.
The ``SmtpEmailSender`` is replaced with a ``MagicMock`` that satisfies
the ``EmailSender`` Protocol, so no network connections are made.

Coverage:
    - EmailService absorbs EmailDeliveryError and does not re-raise.
    - Admin notification is dispatched with the correct recipient.
    - User acknowledgement is dispatched only when the flag is enabled.
    - Template functions produce the expected subjects for each module.
    - SMTP-disabled guard (smtp_enabled=False) skips dispatch entirely.
"""

from __future__ import annotations

from datetime import datetime, timezone
from unittest.mock import MagicMock, patch, call

import pytest

from app.core.exceptions import EmailDeliveryError
from app.services.email.email_service import EmailService
from app.services.email.base import EmailMessage
from app.services.email import templates
from app.settings import Settings


# ── Helpers ────────────────────────────────────────────────────────────────────

def _make_settings(
    *,
    smtp_host: str = "smtp.example.com",
    smtp_username: str = "user@example.com",
    smtp_from_email: str = "noreply@example.com",
    smtp_from_name: str = "CodoAI",
    admin_email: str = "admin@example.com",
    send_ack: bool = False,
) -> Settings:
    """Return a Settings-like object with controlled SMTP values."""
    s = Settings()
    s.SMTP_HOST = smtp_host
    s.SMTP_USERNAME = smtp_username
    s.SMTP_FROM_EMAIL = smtp_from_email
    s.SMTP_FROM_NAME = smtp_from_name
    s.ADMIN_NOTIFICATION_EMAIL = admin_email
    s.SEND_USER_ACKNOWLEDGEMENT = send_ack
    return s


NOW = datetime(2025, 1, 15, 10, 30, 0, tzinfo=timezone.utc)

CONTACT_KWARGS = dict(
    full_name="Alice Smith",
    email="alice@example.com",
    phone="9876543210",
    organization="Test Corp",
    purpose="General enquiry",
    message="Hello, I have a question.",
    timestamp=NOW,
)

DEMO_KWARGS = dict(
    full_name="Bob Jones",
    email="bob@example.com",
    phone="9876543211",
    organization="Demo Corp",
    timestamp=NOW,
)


# ── Contact: admin notification ────────────────────────────────────────────────

class TestContactNotifications:
    def test_admin_notification_sent_to_correct_recipient(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings())
        svc.send_contact_notifications(**CONTACT_KWARGS)

        sender.send.assert_called_once()
        msg: EmailMessage = sender.send.call_args[0][0]
        assert msg.recipient == "admin@example.com"

    def test_admin_notification_subject_contains_name(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings())
        svc.send_contact_notifications(**CONTACT_KWARGS)

        msg: EmailMessage = sender.send.call_args[0][0]
        assert "Alice Smith" in msg.subject

    def test_admin_notification_uses_from_settings(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings(smtp_from_name="MyApp"))
        svc.send_contact_notifications(**CONTACT_KWARGS)

        msg: EmailMessage = sender.send.call_args[0][0]
        assert msg.sender_name == "MyApp"

    def test_email_delivery_error_is_absorbed(self) -> None:
        sender = MagicMock()
        sender.send.side_effect = EmailDeliveryError("SMTP timeout")
        svc = EmailService(sender=sender, settings=_make_settings())
        # Must not raise
        svc.send_contact_notifications(**CONTACT_KWARGS)

    def test_acknowledgement_not_sent_when_flag_off(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings(send_ack=False))
        svc.send_contact_notifications(**CONTACT_KWARGS)
        # Only 1 send call: admin notification
        assert sender.send.call_count == 1

    def test_acknowledgement_sent_to_submitter_when_flag_on(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings(send_ack=True))
        svc.send_contact_notifications(**CONTACT_KWARGS)
        # 2 send calls: admin + user ack
        assert sender.send.call_count == 2
        recipients = {c[0][0].recipient for c in sender.send.call_args_list}
        assert "alice@example.com" in recipients

    def test_skips_when_smtp_not_configured(self) -> None:
        sender = MagicMock()
        svc = EmailService(
            sender=sender,
            settings=_make_settings(smtp_host="", smtp_username=""),
        )
        svc.send_contact_notifications(**CONTACT_KWARGS)
        sender.send.assert_not_called()

    def test_skips_admin_email_when_admin_not_configured(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings(admin_email=""))
        svc.send_contact_notifications(**CONTACT_KWARGS)
        sender.send.assert_not_called()


# ── Demo: admin notification ───────────────────────────────────────────────────

class TestDemoNotifications:
    def test_admin_notification_sent_to_correct_recipient(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings())
        svc.send_demo_notifications(**DEMO_KWARGS)

        sender.send.assert_called_once()
        msg: EmailMessage = sender.send.call_args[0][0]
        assert msg.recipient == "admin@example.com"

    def test_admin_notification_subject_contains_name(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings())
        svc.send_demo_notifications(**DEMO_KWARGS)

        msg: EmailMessage = sender.send.call_args[0][0]
        assert "Bob Jones" in msg.subject

    def test_email_delivery_error_is_absorbed(self) -> None:
        sender = MagicMock()
        sender.send.side_effect = EmailDeliveryError("Connection refused")
        svc = EmailService(sender=sender, settings=_make_settings())
        # Must not raise
        svc.send_demo_notifications(**DEMO_KWARGS)

    def test_acknowledgement_not_sent_when_flag_off(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings(send_ack=False))
        svc.send_demo_notifications(**DEMO_KWARGS)
        assert sender.send.call_count == 1

    def test_acknowledgement_sent_to_submitter_when_flag_on(self) -> None:
        sender = MagicMock()
        svc = EmailService(sender=sender, settings=_make_settings(send_ack=True))
        svc.send_demo_notifications(**DEMO_KWARGS)
        assert sender.send.call_count == 2
        recipients = {c[0][0].recipient for c in sender.send.call_args_list}
        assert "bob@example.com" in recipients

    def test_skips_when_smtp_not_configured(self) -> None:
        sender = MagicMock()
        svc = EmailService(
            sender=sender,
            settings=_make_settings(smtp_host="", smtp_username=""),
        )
        svc.send_demo_notifications(**DEMO_KWARGS)
        sender.send.assert_not_called()


# ── Template unit tests ────────────────────────────────────────────────────────

class TestTemplates:
    def test_contact_notification_subject(self) -> None:
        content = templates.build_contact_notification(**CONTACT_KWARGS)
        assert "Alice Smith" in content.subject
        assert "Contact" in content.subject

    def test_contact_notification_plain_text_contains_fields(self) -> None:
        content = templates.build_contact_notification(**CONTACT_KWARGS)
        assert "alice@example.com" in content.plain_text
        assert "General enquiry" in content.plain_text
        assert "Hello, I have a question." in content.plain_text

    def test_contact_notification_html_non_empty(self) -> None:
        content = templates.build_contact_notification(**CONTACT_KWARGS)
        assert "<html" in content.html
        assert "Alice Smith" in content.html

    def test_contact_acknowledgement_subject(self) -> None:
        content = templates.build_contact_acknowledgement(
            full_name="Alice Smith", timestamp=NOW
        )
        assert "received" in content.subject.lower()

    def test_demo_notification_subject(self) -> None:
        content = templates.build_demo_notification(**DEMO_KWARGS)
        assert "Bob Jones" in content.subject
        assert "Demo" in content.subject

    def test_demo_acknowledgement_subject(self) -> None:
        content = templates.build_demo_acknowledgement(
            full_name="Bob Jones", timestamp=NOW
        )
        assert "demo" in content.subject.lower()
