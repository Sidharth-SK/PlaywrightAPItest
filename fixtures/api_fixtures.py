import pytest
from typing import Generator
from playwright.sync_api import APIRequestContext, Playwright

from config.settings import BASE_URL


@pytest.fixture(scope="session")
def api_context(playwright: Playwright) -> Generator[APIRequestContext, None, None]:
    request_context = playwright.request.new_context(base_url=BASE_URL)
    yield request_context
    request_context.dispose()


@pytest.fixture(scope="session")
def user_ids() -> Generator[list, None, None]:
    ids: list[int] = []
    yield ids