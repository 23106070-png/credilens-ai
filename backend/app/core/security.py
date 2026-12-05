from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError

_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """Return a salted Argon2 hash. The plain password is never stored."""
    return _hasher.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """True only if the password matches the stored hash."""
    try:
        return _hasher.verify(hashed_password, password)
    except (VerificationError, InvalidHashError):
        return False
