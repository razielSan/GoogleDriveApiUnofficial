from enum import Enum


class QueryApi:
    GET_FOLDER_ID = (
        "name = '{name}' and "
        "mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    )

    @classmethod
    def get_folder_id(cls, name: str) -> str:
        escaped_name = name.replace("\\", "\\\\").replace("'", "\\'")
        return cls.GET_FOLDER_ID.format(name=escaped_name)


class Field(str, Enum):
    ID_NAME = "id, name"
    ID_NAME_PARENTS = "id, name, parents"
    FILES_ID_NAME_PARENTS = "files(id, name,parents)"
    FOLDER_CONTENTS = "nextPageToken, files(id, name, mimeType, size)"
    DRIVE_OBJECT_CONTENTS = (
        "id, name, "
        "mimeType, size, parents, createdTime, modifiedTime, webViewLink, "
        "description, trashed, shared, md5Checksum, capabilities(canEdit, canDelete, canDownload)"
    )
