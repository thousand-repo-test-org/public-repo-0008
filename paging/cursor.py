"""Opaque pagination cursors: signed base64 of (sort key, row id)."""

import base64
import hashlib
import hmac
import json
from typing import Any


class InvalidCursor(Exception):
    pass


class CursorCodec:
    def __init__(self, secret: bytes):
        if not secret:
            raise ValueError("secret must be non-empty")
        self._secret = secret

    def encode(self, sort_value: Any, row_id: str) -> str:
        payload = json.dumps({"s": sort_value, "id": row_id}, separators=(",", ":")).encode()
        sig = hmac.new(self._secret, payload, hashlib.sha256).digest()[:12]
        return base64.urlsafe_b64encode(sig + payload).decode()

    def decode(self, cursor: str) -> tuple[Any, str]:
        try:
            raw = base64.urlsafe_b64decode(cursor.encode())
        except Exception as e:
            raise InvalidCursor("malformed cursor") from e
        sig, payload = raw[:12], raw[12:]
        expected = hmac.new(self._secret, payload, hashlib.sha256).digest()[:12]
        if not hmac.compare_digest(sig, expected):
            raise InvalidCursor("bad cursor signature")
        try:
            data = json.loads(payload)
            return data["s"], data["id"]
        except (ValueError, KeyError) as e:
            raise InvalidCursor("malformed cursor payload") from e
