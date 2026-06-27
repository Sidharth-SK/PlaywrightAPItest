import os
from dotenv import load_dotenv

load_dotenv()
BASE_URL = "https://gorest.co.in"
_token = os.getenv("GOREST_TOKEN")

if not _token:
    raise EnvironmentError(
        "GOREST_TOKEN not set. Create .env and add your token."
    )

AUTH_HEADERS = {
    "Authorization": f"Bearer {_token}"
}