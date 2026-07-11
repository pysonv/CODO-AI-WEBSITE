import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application-wide configuration loaded from environment variables."""

    # ── Application ───────────────────────────────────────────────────────────
    PROJECT_NAME: str = "CodoAI"

    # ── Database ──────────────────────────────────────────────────────────────
    MONGODB_URI: str = os.getenv("MONGODB_URI", "")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "codoai")

    # ── External APIs ─────────────────────────────────────────────────────────
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    # ── SMTP / Email ──────────────────────────────────────────────────────────
    SMTP_HOST: str = os.getenv("SMTP_HOST", "")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USERNAME: str = os.getenv("SMTP_USERNAME", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    SMTP_FROM_EMAIL: str = os.getenv("SMTP_FROM_EMAIL", "")
    SMTP_FROM_NAME: str = os.getenv("SMTP_FROM_NAME", "CodoAI")
    SMTP_USE_TLS: bool = os.getenv("SMTP_USE_TLS", "true").lower() == "true"
    SMTP_USE_SSL: bool = os.getenv("SMTP_USE_SSL", "false").lower() == "true"

    # ── Notifications ─────────────────────────────────────────────────────────
    ADMIN_NOTIFICATION_EMAIL: str = os.getenv("ADMIN_NOTIFICATION_EMAIL", "")
    SEND_USER_ACKNOWLEDGEMENT: bool = (
        os.getenv("SEND_USER_ACKNOWLEDGEMENT", "false").lower() == "true"
    )

    @property
    def smtp_enabled(self) -> bool:
        """Return True only when all minimum SMTP settings are configured."""
        return bool(self.SMTP_HOST and self.SMTP_USERNAME and self.SMTP_FROM_EMAIL)


settings = Settings()
