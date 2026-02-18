"""Short code generation using base62 encoding of random bytes."""

import os

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
CODE_LENGTH = 6


def generate_short_code() -> str:
    random_bytes = os.urandom(CODE_LENGTH)
    return "".join(ALPHABET[b % len(ALPHABET)] for b in random_bytes)
