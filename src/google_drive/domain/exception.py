class GoogleDriveError(Exception):
    pass


class GoogleDriveConnectionError(GoogleDriveError):
    pass


class GoogleDriveApiError(GoogleDriveError):
    pass


class GoogleDriveNotFoundError(GoogleDriveError):
    pass


class GoogleDrivePermissionError(GoogleDriveError):
    pass
