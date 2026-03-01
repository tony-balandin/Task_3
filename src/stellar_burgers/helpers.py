import uuid
from typing import Dict


def build_user_data() -> Dict[str, str]:
    """Build unique credentials payload for /auth/register."""
    return {
        "email": random_email(),
        "password": random_password(),
        "name": random_name(),
    }

def random_email() -> str:
    return f"tony_{uuid.uuid4().hex}@yandex.ru"

def random_password() -> str:
    return f"Pwd{uuid.uuid4().hex[:10]}"

def random_name() -> str:
    return f"Tony_{uuid.uuid4().hex[:8]}"

def auth_header(access_token: str) -> Dict[str, str]:
    return {"Authorization": access_token}
