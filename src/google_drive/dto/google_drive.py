from enum import Enum
from typing import List, Optional
from dataclasses import dataclass
import logging

from pydantic import BaseModel, ConfigDict, Field


class AccessLevelObject(BaseModel):
    can_edit: Optional[bool] = Field(alias="canEdit", default=None)
    can_delete: Optional[bool] = Field(alias="canDelete", default=None)
    can_download: Optional[bool] = Field(alias="canDownload", default=None)


class DriveObjectMetadata(BaseModel):
    id: str
    name: str
    mime_type: str = Field(alias="mimeType")

    size: Optional[str] = None
    parents: Optional[List[str]] = None

    created_time: Optional[str] = Field(
        default=None,
        alias="createdTime",
    )
    modified_time: Optional[str] = Field(
        default=None,
        alias="modifiedTime",
    )

    web_view_link: Optional[str] = Field(
        default=None,
        alias="webViewLink",
    )
    description: Optional[str] = None

    trashed: Optional[bool] = None
    shared: Optional[bool] = None

    md5_checksum: Optional[str] = Field(
        default=None,
        alias="md5Checksum",
    )
    capabilities: Optional[AccessLevelObject] = None

    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )


class FieldFolderContent(str, Enum):
    NPT = "nextPageToken"


class FolderContent(BaseModel):
    id: str
    name: str
    mime_type: str = Field(alias="mimeType")
    size: Optional[str] = None

    model_config = ConfigDict(extra="forbid", populate_by_name=True)


class FolderContentPage(BaseModel):
    files: List[FolderContent]
    next_page_token: Optional[str] = None


class Folder(BaseModel):
    id: str
    name: str
    parents: Optional[List[str]] = None
    parent_name: Optional[str] = None

    model_config = ConfigDict(extra="forbid")


class FolderName(BaseModel):
    id: str
    name: str

    model_config = ConfigDict(extra="forbid")


class FileMetadata(BaseModel):
    name: str
    mime_type: str = Field(alias="mimeType")
    parents: List[str]

    model_config = ConfigDict(extra="forbid", populate_by_name=True)


@dataclass
class ActionResult:
    next_action: str
    folder: Optional[Folder] = None


@dataclass(frozen=True)
class ExceptionLogResult:
    code: str
    message: str
    reason: Optional[str] = None
    log_level: int = logging.ERROR
