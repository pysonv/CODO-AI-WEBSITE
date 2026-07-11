"""Contact Message Schemas.

Defines the Pydantic models used for request validation and API response
serialisation for the Contact feature.
"""

import re

from pydantic import BaseModel, EmailStr, Field, field_validator


class ContactRequest(BaseModel):
    """Pydantic schema for validating incoming contact form payloads."""

    full_name: str = Field(
        ...,
        min_length=2,
        description="Full name of the person making contact.",
        examples=["Ravi Kumar"],
    )
    email: EmailStr = Field(
        ...,
        description="Valid email address of the contact.",
        examples=["ravi@example.com"],
    )
    phone: str = Field(
        ...,
        description="Contact phone number (10 digits, optionally prefixed with +91).",
        examples=["9876543210"],
    )
    organization: str = Field(
        ...,
        min_length=2,
        description="College or company name of the contact.",
        examples=["VIT Vellore"],
    )
    purpose: str = Field(
        ...,
        description="Purpose of the enquiry.",
        examples=["Request a demo"],
    )
    message: str = Field(
        ...,
        min_length=10,
        description="The enquiry message body (minimum 10 characters).",
        examples=["I would like to schedule a demo for our institution."],
    )

    @field_validator("full_name", "organization", "message", mode="before")
    @classmethod
    def strip_whitespace(cls, value: str) -> str:
        """Strip leading and trailing whitespace from string fields."""
        return value.strip()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        """Validate that the phone number contains exactly 10 digits.

        Allows an optional leading +91 country code. Spaces and hyphens
        between digits are accepted.

        Raises:
            ValueError: If the phone number does not match the expected format.
        """
        digits_only = re.sub(r"[\s\-]", "", value)
        if digits_only.startswith("+91"):
            digits_only = digits_only[3:]
        if not re.fullmatch(r"\d{10}", digits_only):
            raise ValueError("Phone number must contain exactly 10 digits.")
        return value.strip()

    @field_validator("purpose")
    @classmethod
    def validate_purpose(cls, value: str) -> str:
        """Validate that the purpose is one of the accepted values.

        Raises:
            ValueError: If the purpose is not in the allowed list.
        """
        allowed = {"Request a demo", "General enquiry", "Partnership", "Support"}
        if value not in allowed:
            raise ValueError(
                f"Purpose must be one of: {', '.join(sorted(allowed))}."
            )
        return value


class ContactResponse(BaseModel):
    """Pydantic schema for the contact form submission API response."""

    success: bool = Field(..., description="Indicates whether the request succeeded.")
    message: str = Field(..., description="Human-readable result message.")
    id: str = Field(..., description="MongoDB ObjectId of the created document.")
