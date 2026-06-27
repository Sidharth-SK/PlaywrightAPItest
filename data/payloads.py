import random
import string


def random_string(length: int = 8) -> str:
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))


def create_user_payload() -> dict:
    suffix = random_string()
    return {
        "name": "Test User",
        "email": f"test_user_{suffix}@example.com",
        "gender": "female",
        "status": "active",
    }