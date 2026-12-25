from typing import List, Optional
from dataclasses import dataclass
import logging

from pydantic import BaseModel, ConfigDict, Field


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