"""Contact Message Service.

Contains all business logic for the Contact feature.
This layer orchestrates repository calls and enforces business rules.
It has no knowledge of HTTP or FastAPI internals.
"""

import logging
from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.database import db
from app.repositories.contact_repository import ContactRepository
from app.schemas.contact_schema import ContactRequest, ContactResponse
from app.core.exceptions import DatabaseUnavailableError, DatabaseOperationError
from app.services.email.email_service import EmailService

logger = logging.getLogger(__name__)

_repository = ContactRepository(db)


def submit_contact_message(
    request: ContactRequest,
    email_service: EmailService,
) -> ContactResponse:
    """Process and persist a contact form submission, then dispatch notifications.

    Builds a database document from the validated request, enforces the
    default status, stamps UTC timestamps, and delegates persistence to
    the repository.  After a successful insert, email notifications are
    dispatched via the injected ``EmailService``.  A failed email never
    causes this function to raise — the database write is the source of truth.

    Args:
        request: A validated ContactRequest Pydantic schema instance.
        email_service: Injected EmailService used for post-persistence
                       notifications.

    Returns:
        A ContactResponse containing the success flag, message, and
        the newly created document's string ID.

    Raises:
        DatabaseUnavailableError: If the database connection fails.
        HTTPException: 500 if the database insert operation fails due to
                       non-connectivity errors.
    """
    now = datetime.now(timezone.utc)

    document = {
        "full_name": request.full_name,
        "email": request.email,
        "phone": request.phone,
        "organization": request.organization,
        "purpose": request.purpose,
        "message": request.message,
        "status": "pending",
        "created_at": now,
        "updated_at": now,
    }

    try:
        inserted_id = _repository.insert_contact_message(document)
    except DatabaseUnavailableError:
        raise
    except DatabaseOperationError:
        logger.error(
            "Failed to insert contact message for email=%s", request.email
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save your message. Please try again later.",
        )

    logger.info(
        "Contact message submitted successfully: id=%s, email=%s",
        inserted_id,
        request.email,
    )

    email_service.send_contact_notifications(
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        organization=request.organization,
        purpose=request.purpose,
        message=request.message,
        timestamp=now,
    )

    return ContactResponse(
        success=True,
        message="Your message has been received. We will get back to you shortly.",
        id=inserted_id,
    )

