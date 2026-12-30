from typing import List, Dict, cast
from logging import Logger

from googleapiclient.discovery import Resource

from pydantic import ValidationError

from google_drive.application.api.query import QueryApi, Field
from google_drive.dto.google_drive import (
    Folder,
    FolderName,
    FolderContent,
    FolderContentPage,
    FieldFolderContent,
    DriveObjectMetadata,
)
from google_drive.dto.google_drive import FileMetadata
from google_drive.infrastructure.protocol import GoogleDriveResourceProtocol
from google_drive.presentation.exception import PydanticValidationError
from google_drive.infrastructure.logging.safety import save_validation_errors
from google_drive.infrastructure.logging.dto import pydantic_validation_error_log_result
from google_drive.application.api.settings import GoogleDriveApiSettings
from google_drive.infrastructure.logging.format import write_a_message_to_the_log


class GoogleDriveApi:
    FILES = "files"

    def __init__(
        self,
        drive_resource: Resource,
        logger: Logger,
        settings: GoogleDriveApiSettings,
    ) -> None:
        self._drive_resource = cast(
            GoogleDriveResourceProtocol, drive_resource
        )  # notifies MyPy that the object conforms to this interface
        self._logger = logger
        self._settings = settings

    def get_full_information_folders(self, name: str) -> List[Folder]:
        response = (
            self._drive_resource.files()
            .list(
                q=QueryApi.get_folder_id(name=name),
                fields=Field.FILES_ID_NAME_PARENTS.value,
            )
            .execute(num_retries=3)
        )
        response_folders = response.get(self.FILES, None)
        if not response_folders:
            return []

        folders: List[Folder] = []
        parents = []
        for folder in response_folders:
            try:
                folder_object = Folder(**folder)
            except ValidationError as err:
                write_a_message_to_the_log(
                    logger=self._logger,
                    exception=pydantic_validation_error_log_result,
                    context=str(save_validation_errors(error=err)),
                )
            else:
                parents_objects = folder_object.parents
                if not parents_objects:
                    self._logger.warning(
                        f"The folder {folder.name}: the parent was not found"
                    )
                    continue

                if len(parents_objects) != 1:
                    self._logger.warning(
                        f"The folder {folder.name}: there are more than 1 parents"
                    )
                    continue

                folders.append(folder_object)
                parents.append(parents_objects[0])

        result_parents = self.get_names_folders(ids=parents)
        for folder in folders:
            if folder.parents:

                if len(folder.parents) > 1:
                    continue

                parent_name = result_parents.get(folder.parents[0], None)

                if parent_name:
                    folder.parent_name = parent_name

        return folders

    def get_names_folders(self, ids: List[str]) -> Dict[str, str]:
        folders = {}
        for folder_id in set(ids):
            response = (
                self._drive_resource.files()
                .get(fileId=folder_id, fields=Field.ID_NAME.value)
                .execute(num_retries=3)
            )
            try:
                folder = FolderName(**response)
            except ValidationError as err:
                write_a_message_to_the_log(
                    logger=self._logger,
                    exception=pydantic_validation_error_log_result,
                    context=str(save_validation_errors(error=err)),
                )
            else:
                folders[folder.id] = folder.name
        return folders

    def create_folder(self, name: str, parent_id: str) -> Folder:
        file_metadata = FileMetadata(
            name=name,
            mime_type=self._settings.mime_type_folder,
            parents=[parent_id],
        )
        folder = (
            self._drive_resource.files()
            .create(
                body=file_metadata.model_dump(by_alias=True),
                fields=Field.ID_NAME_PARENTS.value,
            )
            .execute()
        )
        try:
            return Folder(**folder)
        except ValidationError as err:
            write_a_message_to_the_log(
                logger=self._logger,
                exception=pydantic_validation_error_log_result,
                context=str(save_validation_errors(error=err)),
            )
            raise PydanticValidationError from err

    def rename_folder(self, new_name: str, folder_id: str) -> Folder:
        folder = (
            self._drive_resource.files()
            .update(
                fileId=folder_id,
                body={"name": new_name},
                fields=Field.ID_NAME_PARENTS.value,
            )
            .execute()
        )
        try:
            return Folder(**folder)
        except ValidationError as err:
            write_a_message_to_the_log(
                logger=self._logger,
                exception=pydantic_validation_error_log_result,
                context=str(save_validation_errors(error=err)),
            )
            raise PydanticValidationError from err

    def delete_folder(self, folder_id: str) -> None:
        self._drive_resource.files().delete(
            fileId=folder_id, supportsAllDrives=True
        ).execute()

    def get_information_folder(self, folder_id: str) -> Folder:
        folder = (
            self._drive_resource.files()
            .get(
                fileId=folder_id,
                fields=Field.ID_NAME_PARENTS.value,
                supportsAllDrives=True,
            )
            .execute()
        )
        try:
            return Folder(**folder)
        except ValidationError as err:
            write_a_message_to_the_log(
                logger=self._logger,
                exception=pydantic_validation_error_log_result,
                context=str(save_validation_errors(error=err)),
            )
            raise PydanticValidationError from err

    def get_folder_contents(
        self, folder_id: str, page_size: int = 1000
    ) -> FolderContentPage:
        contents = (
            self._drive_resource.files()
            .list(
                q=f"'{folder_id}' in parents and trashed = false",
                pageSize=page_size,
                fields=Field.FOLDER_CONTENTS.value,
                supportsAllDrives=True,
                includeItemsFromAllDrives=True,
            )
            .execute()
        )
        try:
            files = [
                FolderContent(**content)
                for content in contents.get(
                    self.FILES,
                    [],
                )
            ]
        except ValidationError as err:
            write_a_message_to_the_log(
                logger=self._logger,
                exception=pydantic_validation_error_log_result,
                context=str(save_validation_errors(error=err)),
            )
            raise PydanticValidationError from err
        return FolderContentPage(
            files=files,
            next_page_token=contents.get(FieldFolderContent.NPT.value),
        )

    def get_drive_object_metadata(self, object_id: str) -> DriveObjectMetadata:
        content = (
            self._drive_resource.files()
            .get(fileId=object_id, fields=Field.DRIVE_OBJECT_CONTENTS.value)
            .execute(num_retries=3)
        )
        try:
            return DriveObjectMetadata(**content)
        except ValidationError as err:
            write_a_message_to_the_log(
                logger=self._logger,
                exception=pydantic_validation_error_log_result,
                context=str(save_validation_errors(error=err)),
            )
            raise PydanticValidationError from err
