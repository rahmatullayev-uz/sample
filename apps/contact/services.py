import logging
import requests
from django.conf import settings
from .models import ContactMessage

logger = logging.getLogger(__name__)


def send_telegram_notification(msg: ContactMessage) -> bool:
    """Send a contact message notification to Telegram if bot credentials are configured."""
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        return False

    text = (
        f"📩 Yangi xabar!\n\n"
        f"👤 Ism: {msg.name}\n"
        f"📧 Email: {msg.email}\n"
        f"📌 Mavzu: {msg.subject}\n\n"
        f"💬 Xabar:\n{msg.message}"
    )
    try:
        response = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text},
            timeout=5,
        )
        response.raise_for_status()
        return True
    except requests.RequestException as exc:
        logger.warning("Failed to send Telegram notification: %s", exc)
        return False
