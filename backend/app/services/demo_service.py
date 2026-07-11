"""Demo Request Service.

Contains all business logic for the Demo Request feature.
This layer orchestrates repository calls and enforces business rules.
It has no knowledge of HTTP or FastAPI internals.
"""

import logging
from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.database import db
from app.repositories.demo_repository import DemoRepository
from app.schemas.demo_schema import DemoRequest, DemoResponse
from app.core.exceptions import DatabaseUnavailableError, DatabaseOperationError
from app.services.email.email_service import EmailService

logger = logging.getLogger(__name__)

_repository = DemoRepository(db)


def submit_demo_request(
    request: DemoRequest,
    email_service: EmailService,
) -> DemoResponse:
    """Process and persist a demo request submission, then dispatch notifications.

    Builds a database document from the validated request, enforces the
    default status, stamps UTC timestamps, and delegates persistence to
    the repository.  After a successful insert, email notifications are
    dispatched via the injected ``EmailService``.  A failed email never
    causes this function to raise — the database write is the source of truth.

    Args:
        request: A validated DemoRequest Pydantic schema instance.
        email_service: Injected EmailService used for post-persistence
                       notifications.

    Returns:
        A DemoResponse containing the success flag, message, and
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
        "status": "pending",
        "created_at": now,
        "updated_at": now,
    }

    try:
        inserted_id = _repository.insert_demo_request(document)
    except DatabaseUnavailableError:
        raise
    except DatabaseOperationError:
        logger.error("Failed to insert demo request for email=%s", request.email)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save your demo request. Please try again later.",
        )

    logger.info(
        "Demo request submitted successfully: id=%s, email=%s",
        inserted_id,
        request.email,
    )

    email_service.send_demo_notifications(
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        organization=request.organization,
        timestamp=now,
    )

    return DemoResponse(
        success=True,
        message="Demo request submitted successfully.",
        id=inserted_id,
    )

