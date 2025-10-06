import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret")
    # Choose 'local' to use Flask email handler route,
    # or set to 'formspree' and update FORMSPREE_ENDPOINT to use Formspree.
    CONTACT_FORM_MODE = os.environ.get("CONTACT_FORM_MODE", "local")
    FORMSPREE_ENDPOINT = os.environ.get("FORMSPREE_ENDPOINT", "https://formspree.io/f/your-endpoint")

    # SMTP settings if you wire up real email later (optional)
    MAIL_SERVER = os.environ.get("MAIL_SERVER", "")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USE_TLS = True if os.environ.get("MAIL_USE_TLS", "1") == "1" else False
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "")
    MAIL_TO = os.environ.get("MAIL_TO", "svindustriesbengaluru@outlook.com")
