"""API integration tests.

Uses FastAPI's ``TestClient`` and ``unittest.mock`` to test the full
request/response cycle without touching MongoDB or SMTP.

Strategy:
    - The MongoDB repository is patched directly on the service module.
    - The EmailService dependency is overridden via ``app.dependency_overrides``
      so no SMTP connections are ever attempted.
    - All 6 original tests are preserved exactly.
    - New tests verify email-integration behaviour (sent on success, silent on
      failure, not attempted on DB failure).
"""

import pytest
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app.main import app
from app.core.exceptions import DatabaseUnavailableError, DatabaseOperationError
from app.api.contact import get_email_service as contact_get_email_service
from app.api.demo import get_email_service as demo_get_email_service

# ── Shared payloads ────────────────────────────────────────────────────────────

CONTACT_PAYLOAD = {
    "full_name": "Test User",
    "email": "test@example.com",
    "phone": "1234567890",
    "organization": "Test Org",
    "purpose": "General enquiry",
    "message": "Hello this is a test message!",
}

DEMO_PAYLOAD = {
    "full_name": "Test User",
    "email": "test@example.com",
    "phone": "1234567890",
    "organization": "Test Org",
}

# ── Fixture: client with email service mocked out ─────────────────────────────


@pytest.fixture()
def mock_email_service() -> MagicMock:
    """Return a MagicMock that satisfies the EmailService interface."""
    svc = MagicMock()
    svc.send_contact_notifications = MagicMock()
    svc.send_demo_notifications = MagicMock()
    return svc


@pytest.fixture()
def client(mock_email_service: MagicMock) -> TestClient:
    """TestClient with EmailService dependency overridden to a no-op mock."""
    app.dependency_overrides[contact_get_email_service] = lambda: mock_email_service
    app.dependency_overrides[demo_get_email_service] = lambda: mock_email_service
    yield TestClient(app)
    app.dependency_overrides.clear()


# ── Original 6 regression tests (unchanged logic) ─────────────────────────────


def test_contact_success(client: TestClient) -> None:
    with patch("app.services.contact_service._repository.insert_contact_message") as m:
        m.return_value = "fake_id"
        response = client.post("/api/contact", json=CONTACT_PAYLOAD)
    assert response.status_code == 201
    assert response.json()["success"] is True


def test_contact_unavailable(client: TestClient) -> None:
    with patch("app.services.contact_service._repository.insert_contact_message") as m:
        m.side_effect = DatabaseUnavailableError("DB down")
        response = client.post("/api/contact", json=CONTACT_PAYLOAD)
    assert response.status_code == 503
    assert response.json()["message"] == "Database temporarily unavailable. Please try again later."


def test_contact_operation_error(client: TestClient) -> None:
    with patch("app.services.contact_service._repository.insert_contact_message") as m:
        m.side_effect = DatabaseOperationError("DB insert failed")
        response = client.post("/api/contact", json=CONTACT_PAYLOAD)
    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to save your message. Please try again later."


def test_demo_success(client: TestClient) -> None:
    with patch("app.services.demo_service._repository.insert_demo_request") as m:
        m.return_value = "fake_id"
        response = client.post("/api/demo-request", json=DEMO_PAYLOAD)
    assert response.status_code == 201
    assert response.json()["success"] is True


def test_demo_unavailable(client: TestClient) -> None:
    with patch("app.services.demo_service._repository.insert_demo_request") as m:
        m.side_effect = DatabaseUnavailableError("DB down")
        response = client.post("/api/demo-request", json=DEMO_PAYLOAD)
    assert response.status_code == 503
    assert response.json()["message"] == "Database temporarily unavailable. Please try again later."


def test_demo_operation_error(client: TestClient) -> None:
    with patch("app.services.demo_service._repository.insert_demo_request") as m:
        m.side_effect = DatabaseOperationError("DB insert failed")
        response = client.post("/api/demo-request", json=DEMO_PAYLOAD)
    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to save your demo request. Please try again later."


# ── Email integration tests ────────────────────────────────────────────────────


def test_contact_success_triggers_email(
    client: TestClient, mock_email_service: MagicMock
) -> None:
    """Email service is called exactly once after a successful contact insert."""
    with patch("app.services.contact_service._repository.insert_contact_message") as m:
        m.return_value = "fake_id"
        response = client.post("/api/contact", json=CONTACT_PAYLOAD)
    assert response.status_code == 201
    mock_email_service.send_contact_notifications.assert_called_once()


def test_contact_email_failure_still_returns_201(
    client: TestClient, mock_email_service: MagicMock
) -> None:
    """A failed email send must never cause the API to return an error.

    We use a real EmailService backed by a sender that raises EmailDeliveryError
    so the absorption logic in EmailService._dispatch is exercised end-to-end.
    """
    from app.core.exceptions import EmailDeliveryError
    from app.services.email.email_service import EmailService

    failing_sender = MagicMock()
    failing_sender.send.side_effect = EmailDeliveryError("SMTP timeout")
    failing_email_svc = EmailService(sender=failing_sender, settings=__import__('app.settings', fromlist=['settings']).settings)

    app.dependency_overrides[contact_get_email_service] = lambda: failing_email_svc
    try:
        with patch("app.services.contact_service._repository.insert_contact_message") as m:
            m.return_value = "fake_id"
            response = TestClient(app).post("/api/contact", json=CONTACT_PAYLOAD)
    finally:
        app.dependency_overrides[contact_get_email_service] = lambda: mock_email_service

    assert response.status_code == 201
    assert response.json()["success"] is True


def test_contact_db_failure_no_email_attempt(
    client: TestClient, mock_email_service: MagicMock
) -> None:
    """Email must not be attempted when the database insert fails."""
    with patch("app.services.contact_service._repository.insert_contact_message") as m:
        m.side_effect = DatabaseUnavailableError("DB down")
        client.post("/api/contact", json=CONTACT_PAYLOAD)
    mock_email_service.send_contact_notifications.assert_not_called()


def test_demo_success_triggers_email(
    client: TestClient, mock_email_service: MagicMock
) -> None:
    """Email service is called exactly once after a successful demo insert."""
    with patch("app.services.demo_service._repository.insert_demo_request") as m:
        m.return_value = "fake_id"
        response = client.post("/api/demo-request", json=DEMO_PAYLOAD)
    assert response.status_code == 201
    mock_email_service.send_demo_notifications.assert_called_once()


def test_demo_email_failure_still_returns_201(
    client: TestClient, mock_email_service: MagicMock
) -> None:
    """A failed email send must never cause the demo API to return an error.

    We use a real EmailService backed by a sender that raises EmailDeliveryError
    so the absorption logic in EmailService._dispatch is exercised end-to-end.
    """
    from app.core.exceptions import EmailDeliveryError
    from app.services.email.email_service import EmailService

    failing_sender = MagicMock()
    failing_sender.send.side_effect = EmailDeliveryError("SMTP timeout")
    failing_email_svc = EmailService(sender=failing_sender, settings=__import__('app.settings', fromlist=['settings']).settings)

    app.dependency_overrides[demo_get_email_service] = lambda: failing_email_svc
    try:
        with patch("app.services.demo_service._repository.insert_demo_request") as m:
            m.return_value = "fake_id"
            response = TestClient(app).post("/api/demo-request", json=DEMO_PAYLOAD)
    finally:
        app.dependency_overrides[demo_get_email_service] = lambda: mock_email_service

    assert response.status_code == 201
    assert response.json()["success"] is True


def test_demo_db_failure_no_email_attempt(
    client: TestClient, mock_email_service: MagicMock
) -> None:
    """Email must not be attempted when the demo database insert fails."""
    with patch("app.services.demo_service._repository.insert_demo_request") as m:
        m.side_effect = DatabaseUnavailableError("DB down")
        client.post("/api/demo-request", json=DEMO_PAYLOAD)
    mock_email_service.send_demo_notifications.assert_not_called()

