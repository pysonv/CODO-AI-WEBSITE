"""Email template builders.

Pure functions — no I/O, no state, no imports from the rest of the app.
Each function accepts domain data and returns an ``EmailContent`` dataclass
containing the rendered plain-text and HTML bodies for a single email.

Adding a new template requires only a new function here.
Changing the visual style requires only editing the ``_html_wrapper`` helper.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class EmailContent:
    """Rendered email content ready for transport dispatch.

    Attributes:
        subject: Email subject line.
        plain_text: Plain-text body (always present as a fallback).
        html: HTML body.
    """

    subject: str
    plain_text: str
    html: str


# ── Private helpers ────────────────────────────────────────────────────────────

def _html_wrapper(title: str, body_rows: list[tuple[str, str]]) -> str:
    """Wrap labelled rows in a clean, branded HTML table email.

    Args:
        title: Banner heading rendered at the top of the email.
        body_rows: Ordered list of (label, value) tuples to tabulate.

    Returns:
        A complete HTML document string suitable for use as a MIME part.
    """
    rows_html = "".join(
        f"""
        <tr>
          <td style="padding:8px 12px;font-weight:600;color:#555;
                     white-space:nowrap;vertical-align:top;">{label}</td>
          <td style="padding:8px 12px;color:#222;">{value}</td>
        </tr>"""
        for label, value in body_rows
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
</head>
<body style="margin:0;padding:0;background:#f4f4f4;font-family:Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0"
         style="background:#f4f4f4;padding:32px 0;">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0"
               style="background:#ffffff;border-radius:8px;
                      box-shadow:0 2px 8px rgba(0,0,0,.08);overflow:hidden;">
          <!-- Header -->
          <tr>
            <td style="background:#1a1a2e;padding:24px 32px;">
              <h1 style="margin:0;color:#ffffff;font-size:20px;
                         font-weight:700;letter-spacing:.5px;">CodoAI</h1>
            </td>
          </tr>
          <!-- Title -->
          <tr>
            <td style="padding:24px 32px 8px;">
              <h2 style="margin:0;font-size:18px;color:#1a1a2e;">{title}</h2>
            </td>
          </tr>
          <!-- Data rows -->
          <tr>
            <td style="padding:8px 20px 24px;">
              <table width="100%" cellpadding="0" cellspacing="0"
                     style="border-collapse:collapse;">
                {rows_html}
              </table>
            </td>
          </tr>
          <!-- Footer -->
          <tr>
            <td style="background:#f9f9f9;padding:16px 32px;
                       border-top:1px solid #eeeeee;">
              <p style="margin:0;font-size:12px;color:#999999;">
                This is an automated message from CodoAI. Please do not reply.
              </p>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""


def _format_timestamp(ts: datetime) -> str:
    """Format a UTC datetime as a human-readable string."""
    return ts.strftime("%d %b %Y, %H:%M UTC")


# ── Contact templates ──────────────────────────────────────────────────────────

def build_contact_notification(
    *,
    full_name: str,
    email: str,
    phone: str,
    organization: str,
    purpose: str,
    message: str,
    timestamp: datetime,
) -> EmailContent:
    """Build the admin notification email for a new contact form submission.

    Args:
        full_name: Submitter's full name.
        email: Submitter's email address.
        phone: Submitter's phone number.
        organization: Submitter's organisation.
        purpose: Selected enquiry purpose.
        message: Enquiry message body.
        timestamp: UTC datetime of submission.

    Returns:
        Fully rendered ``EmailContent`` for admin notification.
    """
    subject = f"[CodoAI] New Contact Enquiry from {full_name}"
    rows = [
        ("Name", full_name),
        ("Email", email),
        ("Phone", phone),
        ("Organisation", organization),
        ("Purpose", purpose),
        ("Message", message),
        ("Submitted", _format_timestamp(timestamp)),
    ]
    plain_text = (
        f"New contact enquiry received.\n\n"
        f"Name:          {full_name}\n"
        f"Email:         {email}\n"
        f"Phone:         {phone}\n"
        f"Organisation:  {organization}\n"
        f"Purpose:       {purpose}\n"
        f"Message:       {message}\n"
        f"Submitted:     {_format_timestamp(timestamp)}\n"
    )
    return EmailContent(
        subject=subject,
        plain_text=plain_text,
        html=_html_wrapper("New Contact Enquiry", rows),
    )


def build_contact_acknowledgement(
    *,
    full_name: str,
    timestamp: datetime,
) -> EmailContent:
    """Build the user acknowledgement email after a contact form submission.

    Args:
        full_name: Submitter's full name (used for personalised greeting).
        timestamp: UTC datetime of submission.

    Returns:
        Fully rendered ``EmailContent`` for user acknowledgement.
    """
    subject = "We received your message — CodoAI"
    rows = [
        ("Dear", full_name),
        ("Status", "Your enquiry has been received."),
        ("Next step", "Our team will get back to you within 1–2 business days."),
        ("Received at", _format_timestamp(timestamp)),
    ]
    plain_text = (
        f"Dear {full_name},\n\n"
        "Thank you for reaching out to CodoAI.\n\n"
        "We have received your message and our team will get back to you "
        "within 1–2 business days.\n\n"
        "Best regards,\nThe CodoAI Team\n"
    )
    return EmailContent(
        subject=subject,
        plain_text=plain_text,
        html=_html_wrapper("We received your message", rows),
    )


# ── Demo templates ─────────────────────────────────────────────────────────────

def build_demo_notification(
    *,
    full_name: str,
    email: str,
    phone: str,
    organization: str,
    timestamp: datetime,
) -> EmailContent:
    """Build the admin notification email for a new demo request submission.

    Args:
        full_name: Applicant's full name.
        email: Applicant's email address.
        phone: Applicant's phone number.
        organization: Applicant's organisation.
        timestamp: UTC datetime of submission.

    Returns:
        Fully rendered ``EmailContent`` for admin notification.
    """
    subject = f"[CodoAI] New Demo Request from {full_name}"
    rows = [
        ("Name", full_name),
        ("Email", email),
        ("Phone", phone),
        ("Organisation", organization),
        ("Submitted", _format_timestamp(timestamp)),
    ]
    plain_text = (
        f"New demo request received.\n\n"
        f"Name:          {full_name}\n"
        f"Email:         {email}\n"
        f"Phone:         {phone}\n"
        f"Organisation:  {organization}\n"
        f"Submitted:     {_format_timestamp(timestamp)}\n"
    )
    return EmailContent(
        subject=subject,
        plain_text=plain_text,
        html=_html_wrapper("New Demo Request", rows),
    )


def build_demo_acknowledgement(
    *,
    full_name: str,
    timestamp: datetime,
) -> EmailContent:
    """Build the user acknowledgement email after a demo request submission.

    Args:
        full_name: Applicant's full name (used for personalised greeting).
        timestamp: UTC datetime of submission.

    Returns:
        Fully rendered ``EmailContent`` for user acknowledgement.
    """
    subject = "Your demo request is confirmed — CodoAI"
    rows = [
        ("Dear", full_name),
        ("Status", "Your demo request has been received."),
        ("Next step", "A member of our team will contact you to schedule your demo."),
        ("Received at", _format_timestamp(timestamp)),
    ]
    plain_text = (
        f"Dear {full_name},\n\n"
        "Thank you for requesting a demo of CodoAI.\n\n"
        "We have received your request and a member of our team will contact "
        "you shortly to schedule a convenient time.\n\n"
        "Best regards,\nThe CodoAI Team\n"
    )
    return EmailContent(
        subject=subject,
        plain_text=plain_text,
        html=_html_wrapper("Demo Request Confirmed", rows),
    )
