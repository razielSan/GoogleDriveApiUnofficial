from typing import Dict, Optional

from google_drive.infrastructure.logging.context import HttpErrorContext


def structure_log(context: HttpErrorContext, headers: Dict[str, Optional[str]]) -> str:
    text = ", ".join(f"{k}={v}" for k, v in headers.items())
    message = (
        f"\nstatus code: {context.status_code}\n"
        f"endpoint: {context.endpoint}\n"
        f"operation: {context.operation}\n\n"
        "Headers response:\n\n"
        f"headers: {text}\n\n"
        f"Error context:\n\n"
        f"message: {context.message}\n"
        f"reason: {context.reason}\n"
        f"location: {context.location}\n"
        f"location type: {context.locationType}"
    )
    return message
