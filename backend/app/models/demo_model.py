"""Demo Request Model.

Represents the structure of a document stored in the MongoDB
`demo_requests` collection. This model is for documentation and
type-hinting purposes only — it is never used for HTTP serialisation.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class DemoRequestDocument:
    """Represents the MongoDB document structure for the demo_requests collection.

    Attributes:
        full_name: Full name of the applicant.
        email: Email address of the applicant.
        phone: Contact phone number.
        organization: College or company name of the applicant.
        status: Lifecycle status of the request. Defaults to "pending".
        created_at: UTC timestamp of document creation.
        updated_at: UTC timestamp of the last document update.
    """

    full_name: str
    email: str
    phone: str
    organization: str
    status: str = field(default="pending")
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
