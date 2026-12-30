from enum import Enum


class GoogleDriveError(Exception):
    pass


class GoogleDriveConnectionError(GoogleDriveError):
    pass


class GoogleDriveApiError(GoogleDriveError):
    pass


class GoogleDriveNotFoundError(GoogleDriveError):
    pass


class GoogleDriveObjectNotFoundError(GoogleDriveError):
    """Raised when a requested Drive object does not exist."""

class GoogleDrivePermissionError(GoogleDriveError):
    pass

class GoogleDriveFileNotWritableError(GoogleDriveError):
    """The Google Drive file cannot be modified."""



class GoogleDriveErrorCode(str, Enum):
    GD_001 = f"GD_001_{GoogleDriveConnectionError.__name__}"
    GD_002 = f"GD_002_{GoogleDriveApiError.__name__}"
    GD_003 = f"GD_003_{GoogleDriveNotFoundError.__name__}"
    GD_004 = f"GD_004_{GoogleDrivePermissionError.__name__}"
    GD_005 = f"GD_005_{GoogleDriveFileNotWritableError.__name__}"
    GD_006 = f"GD_006_{GoogleDriveObjectNotFoundError.__name__}"
