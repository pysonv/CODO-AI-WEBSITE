"""Abstract email sender interface.

Defines the structural Protocol that all email transport implementations must
satisfy.  Feature code depends only on this interface — never on a concrete
SMTP, SendGrid, or SES class.  Swapping providers requires only a new
implementation of ``EmailSender``; no other file needs to change.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@dataclass(frozen=True)
class EmailMessage:
    """Value object representing a single outbound email message.

    All fields are immutable once created to prevent accidental mutation
    between composition and dispatch.

    Attributes:
        recipient: Destination email address (already validated by Pydantic).
        subject: Email subject line.
        plain_text: Plain-text fallback body.
        html: HTML body.  When provided, the message is sent as multipart/alternative.
        sender_name: Display name shown in the From header.
        sender_email: From address used in the SMTP envelope.
    """

    recipient: str
    subject: str
    plain_text: str
    html: str
    sender_name: str
    sender_email: str


@runtime_checkable
class EmailSender(Protocol):
    """Structural interface for all email transport implementations.

    Any object that exposes a ``send`` method with this exact signature
    satisfies the Protocol — no inheritance required.  This makes
    ``SmtpEmailSender`` trivially substitutable with a SendGrid or SES
    implementation without touching any calling code.
    """

    def send(self, message: EmailMessage) -> None:
        """Dispatch a single email message.

        Args:
            message: The fully composed ``EmailMessage`` to deliver.

        Raises:
            EmailDeliveryError: If the message cannot be dispatched.
        """
        ...  # pragma: no cover
