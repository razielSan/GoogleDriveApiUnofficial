from typing import Protocol, Any

class GoogleDriveResourceProtocol(Protocol):
    def files(self) -> Any:
        ...