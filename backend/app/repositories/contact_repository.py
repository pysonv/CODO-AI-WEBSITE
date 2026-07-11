"""Contact Message Repository.

Encapsulates all PyMongo operations for the `contact_messages` collection.
This is the ONLY layer that interacts directly with the database for
the Contact feature. No business logic is permitted here.
"""

import logging

from pymongo.collection import Collection
from pymongo.database import Database
from pymongo.errors import (
    ServerSelectionTimeoutError,
    AutoReconnect,
    ConnectionFailure,
    NetworkTimeout,
    PyMongoError,
)
from app.core.exceptions import DatabaseUnavailableError, DatabaseOperationError

logger = logging.getLogger(__name__)


class ContactRepository:
    """Repository for the `contact_messages` MongoDB collection.

    Provides atomic data-access methods. All callers receive plain
    Python primitives or dictionaries — never PyMongo cursor objects.
    """

    COLLECTION_NAME = "contact_messages"

    def __init__(self, db: Database) -> None:
        """Initialise the repository with a database instance.

        Args:
            db: A PyMongo Database instance injected by the service layer.
        """
        self._collection: Collection = db[self.COLLECTION_NAME]

    def insert_contact_message(self, document: dict) -> str:
        """Insert a new contact message document into the collection.

        Args:
            document: A dictionary representing the full MongoDB document
                      to be stored, including status and timestamps.

        Returns:
            The string representation of the inserted document's ObjectId.

        Raises:
            Exception: Re-raises any PyMongo exception for the service
                       layer to handle.
        """
        try:
            result = self._collection.insert_one(document)
            inserted_id = str(result.inserted_id)
            logger.info("Contact message inserted with id=%s", inserted_id)
            return inserted_id
        except (ServerSelectionTimeoutError, AutoReconnect, ConnectionFailure, NetworkTimeout) as e:
            logger.exception("Database connectivity error while inserting contact message")
            raise DatabaseUnavailableError() from e
        except PyMongoError as e:
            logger.exception("Database error while inserting contact message")
            raise DatabaseOperationError("Database operation failed") from e
