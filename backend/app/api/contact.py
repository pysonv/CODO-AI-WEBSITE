"""Contact Route.

Thin controller for the Contact API endpoint.
Responsibilities: accept a validated request body, call the service,
and return the response. No business logic. No database access.
"""

from fastapi import APIRouter, Depends, status

from app.schemas.contact_schema import ContactRequest, ContactResponse
from app.services import contact_service
from app.services.email import EmailService, SmtpEmailSender
from app.settings import settings


def get_email_service() -> EmailService:
    """FastAPI dependency factory: builds a ready-to-use ``EmailService``.

    Returns:
        An ``EmailService`` backed by the SMTP transport configured
        via environment variables.  Can be overridden in tests via
        ``app.dependency_overrides``.
    """
    sender = SmtpEmailSender(
        host=settings.SMTP_HOST,
        port=settings.SMTP_PORT,
        username=settings.SMTP_USERNAME,
        password=settings.SMTP_PASSWORD,
        use_tls=settings.SMTP_USE_TLS,
        use_ssl=settings.SMTP_USE_SSL,
    )
    return EmailService(sender=sender, settings=settings)


router = APIRouter(prefix="/api", tags=["Contact"])


@router.post(
    "/contact",
    response_model=ContactResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a contact message",
    description="Accepts contact form details and stores the message in the database.",
)
def submit_contact_message(
    request: ContactRequest,
    email_service: EmailService = Depends(get_email_service),
) -> ContactResponse:
    """Handle POST /api/contact.

    Args:
        request: Validated ContactRequest payload from the HTTP request body.
        email_service: Injected email service for post-persistence notifications.

    Returns:
        ContactResponse with success flag, message, and created document ID.
    """
    return contact_service.submit_contact_message(
        request=request,
        email_service=email_service,
    )

