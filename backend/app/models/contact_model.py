"""Contact Message Model.

Represents the structure of a document stored in the MongoDB
`contact_messages` collection. This model is for documentation and
type-hinting purposes only — it is never used for HTTP serialisation.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ContactMessageDocument:
    """Represents the MongoDB document structure for the contact_messages collection.

    Attributes:
        full_name: Full name of the person making contact.
        email: Email address of the contact.
        phone: Contact phone number.
        organization: College or company name of the contact.
        purpose: The purpose of the enquiry.
        message: The enquiry message body.
        status: Lifecycle status of the message. Defaults to "pending".
        created_at: UTC timestamp of document creation.
        updated_at: UTC timestamp of the last document update.
    """

    full_name: str
    email: str
    phone: str
    organization: str
    purpose: str
    message: str
    status: str = field(default="pending")
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
