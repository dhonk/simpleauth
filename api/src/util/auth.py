from hashlib import sha256

from pwdlib import PasswordHash


def hash_password(password: str) -> str:
    hash_fn = PasswordHash.recommended()
    return hash_fn.hash(password)


def hash_session(session: str) -> str:
    return sha256(session.encode()).hexdigest()
