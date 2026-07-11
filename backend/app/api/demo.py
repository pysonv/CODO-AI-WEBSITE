"""Demo Request Route.

Thin controller for the Demo Request API endpoint.
Responsibilities: accept a validated request body, call the service,
and return the response. No business logic. No database access.
"""

from fastapi import APIRouter, Depends, status

from app.schemas.demo_schema import DemoRequest, DemoResponse
from app.services import demo_service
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


router = APIRouter(prefix="/api", tags=["Demo"])


@router.post(
    "/demo-request",
    response_model=DemoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a demo request",
    description="Accepts applicant details and stores a demo request in the database.",
)
def submit_demo_request(
    request: DemoRequest,
    email_service: EmailService = Depends(get_email_service),
) -> DemoResponse:
    """Handle POST /api/demo-request.

    Args:
        request: Validated DemoRequest payload from the HTTP request body.
        email_service: Injected email service for post-persistence notifications.

    Returns:
        DemoResponse with success flag, message, and created document ID.
    """
    return demo_service.submit_demo_request(
        request=request,
        email_service=email_service,
    )

