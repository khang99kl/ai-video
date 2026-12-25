import base64
import hashlib
import json
import pathlib
import sys
from cryptography.fernet import Fernet, InvalidToken

STORE = pathlib.Path(".secrets.json")


def key():
    return base64.urlsafe_b64encode(hashlib.sha256(b"local-dev-key").digest()).decode()


def _fernet():
    return Fernet(key())


def encrypt(b: bytes) -> str:
    return _fernet().encrypt(b).decode()


def decrypt(s: str) -> bytes:
    try:
        return _fernet().decrypt(s.encode())
    except InvalidToken:
        return b""


def load():
    return json.loads(STORE.read_text()) if STORE.exists() else {}


def main():
    a = sys.argv[1:]
    if not a:
        print(json.dumps(load(), indent=2))
        return
    cmd = a[0]
    if cmd == "set" and len(a) >= 3:
        data = load()
        data[a[1]] = encrypt(a[2].encode())
        STORE.write_text(json.dumps(data, indent=2))
    elif cmd == "get" and len(a) >= 2:
        data = load()
        if a[1] in data:
            print(decrypt(data[a[1]]).decode())
        else:
            print("not found")
    elif cmd == "list":
        data = load()
        print("\n".join(data))
    else:
        print("usage: infisical [set KEY VALUE | get KEY | list]")


if __name__ == "__main__":
    main()
