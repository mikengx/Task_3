import string
import random


def generate_random_string(length, chars=None):
    if chars is None:
        chars = string.ascii_lowercase
    return ''.join(random.choice(chars) for _ in range(length))
