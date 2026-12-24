"""Public demo account helpers for the live AITrustScore showcase."""
import hmac

from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.database.session import Base, engine
from app.models.models import User

DEMO_USER_NAME = "Debarjun Chatterjee"
DEMO_USER_EMAIL = "demo@aitrustscore.app"
DEMO_USER_PASSWORD = "Debarjun@AITrust2026!"
# This token only represents the intentionally public demo account.
DEMO_ACCESS_TOKEN = "aitrustscore-public-demo-session"


def matches_demo_credentials(email: str, password: str) -> bool:
    return (
        email.strip().lower() == DEMO_USER_EMAIL
        and hmac.compare_digest(password, DEMO_USER_PASSWORD)
    )


def ensure_demo_user(db: Session) -> User:
    """Create or restore the demo user when a Vercel instance starts fresh."""
    Base.metadata.create_all(bind=engine)
    user = db.query(User).filter(User.email == DEMO_USER_EMAIL).first()

    if user is None:
        user = User(
            name=DEMO_USER_NAME,
            email=DEMO_USER_EMAIL,
            password_hash=hash_password(DEMO_USER_PASSWORD),
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    if user.name != DEMO_USER_NAME or not verify_password(DEMO_USER_PASSWORD, user.password_hash):
        user.name = DEMO_USER_NAME
        user.password_hash = hash_password(DEMO_USER_PASSWORD)
        db.add(user)
        db.commit()
        db.refresh(user)

    return user
