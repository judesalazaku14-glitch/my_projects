import os
import sys
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

KEY_FILE = Path("secret.key")


def load_or_create_key() -> bytes:
    """Read key from disk, or generate and save a new one."""
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()
    key = Fernet.generate_key()
    KEY_FILE.write_bytes(key)
    try:
        os.chmod(KEY_FILE, 0o600)   # owner only on POSIX
    except OSError:
        pass
    print(f"[+] New key generated: {KEY_FILE}")
    return key


def encrypt(message: str, key: bytes) -> str:
    token = Fernet(key).encrypt(message.encode("utf-8"))
    return token.decode("ascii")


def decrypt(token:str, key:bytes) -> str:
    return Fernet(key).decrypt(token.encode("ascii").decode("utf-8"))


def main() -> None:
    key = load_or_create_key()
    print("Key file", KEY_FILE.resolve())
    print("Keep this file secret - anyone with it can decrypt your message.\n")

    while True:
        cmd = input("[e]ncrypt [d]ecrypt [q]uit >").strip().lower()