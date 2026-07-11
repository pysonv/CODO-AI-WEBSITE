class DatabaseUnavailableError(Exception):
    """Exception raised when the database is unavailable due to connectivity issues."""
    pass


class DatabaseOperationError(Exception):
    """Exception raised when a general database operation fails."""
    pass


class EmailDeliveryError(Exception):
    """Exception raised when an outbound email cannot be delivered.

    This is an internal domain exception. It is caught and absorbed by the
    EmailService layer and must never propagate to API clients.
    """
    pass
