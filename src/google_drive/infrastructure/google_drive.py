from pathlib import Path
from typing import cast

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

from google_drive.settings.paths import TOKEN_JSON_PATH, CREDENTIAL_JSON_PATH


SCOPES = [
    "https://www.googleapis.com/auth/drive",
]


def get_credentials() -> Credentials:
    credentials = None

    if TOKEN_JSON_PATH.exists():
        credentials = cast(
            Credentials,
            Credentials.from_authorized_user_file(  # type: ignore[no-untyped-call]
                TOKEN_JSON_PATH,
                SCOPES,
            ),
        )

    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())  # type: ignore[no-untyped-call]
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIAL_JSON_PATH,
                SCOPES,
            )
            credentials = cast(Credentials, flow.run_local_server(port=0)) 

        Path(TOKEN_JSON_PATH).write_text(
            credentials.to_json(),  # type: ignore[no-untyped-call]
            encoding="utf-8")
    return credentials


