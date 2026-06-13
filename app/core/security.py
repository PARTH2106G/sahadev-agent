"""Security utilities."""

import hmac
from hashlib import sha256


def sign_payload(secret: str, payload: str) -> str:
    """Create HMAC signature for payload."""

    return hmac.new(secret.encode("utf-8"), payload.encode("utf-8"), sha256).hexdigest()


def verify_signature(secret: str, payload: str, signature: str) -> bool:
    """Verify a payload signature."""

    expected = sign_payload(secret=secret, payload=payload)
    return hmac.compare_digest(expected, signature)
