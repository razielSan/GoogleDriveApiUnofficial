from enum import Enum
import re
import logging

import pytest
from google_drive.dto.google_drive import ExceptionLogResult


class SensitiveValue(str, Enum):
    GOOGLE_DRIVE_ID = "23232323232323232323"
    CLIENT_ID = "123456789012-example.apps.googleusercontent.com"
    ACCESS_TOKEN = "ya29" + ".test_access_token"
    REFRESH_TOKEN = "1//" + "test_refresh_token"


SENSITIVE_PATTERNS = [
    re.compile(r"/folders/[A-Za-z0-9_-]+"),
    re.compile(r"/files/[A-Za-z0-9_-]+"),
    re.compile(r"\bya29\.[A-Za-z0-9._-]+"),
    re.compile(r"\b1//[A-Za-z0-9_-]+"),
    re.compile(r"\d+-[A-Za-z0-9_-]+\.apps\.googleusercontent\.com"),
]


def sensitivity_check(text: str) -> None:
    for pattern in SENSITIVE_PATTERNS:
        assert pattern.search(text) is None
    
    for element in SensitiveValue:
        assert element.value not in text


def sensitivity_check_log(
    caplog: pytest.LogCaptureFixture,
    exc_log_result: ExceptionLogResult,
    log_level: int,
) -> None:

    assert exc_log_result.code in caplog.text
    assert exc_log_result.message in caplog.text
    assert any(record.levelname == logging.getLevelName(log_level) for record in caplog.records)
