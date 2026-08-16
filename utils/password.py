import hashlib
import secrets


def hash_password(password):
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac("sha256",password.encode("utf-8"),salt,600_000)
    return f"{salt.hex()}${password_hash.hex()}"


def verify_password(password, stored_password):
    salt_hex, stored_hash = stored_password.split("$")
    salt = bytes.fromhex(salt_hex)
    password_hash = hashlib.pbkdf2_hmac("sha256",password.encode("utf-8"),salt,600_000)
    return secrets.compare_digest(password_hash.hex(),stored_hash)