from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.application.protocol import GoogleDriveServiceAbstract
from google_drive.presentation.settings import (
    action_folder_scenario,
    create_folder_scenario,
    rename_folder_scenario,
    delete_folder_scenario,
    show_content_folder_scenario,
    check_content_scenario,
)
from google_drive.domain.exception import GoogleDriveObjectNotFoundError
from google_drive.presentation.dto.exception import gd_object_not_found_error

from google_drive.dto.google_drive import Folder
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.utils.show import (
    show_information_about_the_amount_of_content,
    show_metadata_object,
)


def action_folder(
    folder: Folder,
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:
    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=f"{action_folder_scenario.SEPARATOR}\n{action_folder_scenario.MESSAGE}\n",
        color_message=action_folder_scenario.COLOR,
    )
    action = console_adapter.select(
        choices=action_folder_scenario.CHOICES,
        pointer=action_folder_scenario.POINTER,
    )
    return ActionResult(next_action=action, folder=folder)


def create_folder(
    folder: Folder,
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:
    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=create_folder_scenario.SEPARATOR,
        color_message=create_folder_scenario.COLOR,
    )

    name_folder = console_adapter.enter_text(
        message=create_folder_scenario.MESSAGE,
        color=create_folder_scenario.COLOR,
    )

    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=create_folder_scenario.SEPARATOR,
        color_message=create_folder_scenario.COLOR,
    )
    action = console_adapter.confirm_action(
        text=create_folder_scenario.CONFIRMATION_ACTION.format(
            name=f"{folder.name}/{name_folder}"
        )
    )
    if action:
        created_folder = service.create_folder(
            name=name_folder,
            parent_id=folder.id,
            parent_name=folder.name,
        )
        console_adapter.display(
            title="Current Folder",
            folders=[folder],
            message_next_display=f"{create_folder_scenario.SEPARATOR}\n"
            f"{create_folder_scenario.SUCCESS}",
            color_message=create_folder_scenario.COLOR,
        )

        transition_action = console_adapter.confirm_action(
            text=create_folder_scenario.CONFIRMATION_TRANSITION,
        )
        if transition_action:
            return ActionResult(
                folder=created_folder,
                next_action=FolderActionId.ACTION_FOLDER.value,
            )
        return ActionResult(
            folder=folder, next_action=FolderActionId.ACTION_FOLDER.value
        )

    console_adapter.console_print(
        message=create_folder_scenario.CANCEL,
        color=create_folder_scenario.COLOR,
    )
    return ActionResult(folder=folder, next_action=FolderActionId.ACTION_FOLDER.value)


def rename_folder(
    folder: Folder,
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:
    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=rename_folder_scenario.SEPARATOR,
        color_message=rename_folder_scenario.COLOR,
    )

    new_name = console_adapter.enter_text(
        message=rename_folder_scenario.MESSAGE,
        color=rename_folder_scenario.COLOR,
    )

    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=rename_folder_scenario.SEPARATOR,
        color_message=rename_folder_scenario.COLOR,
    )
    action = console_adapter.confirm_action(
        text=rename_folder_scenario.CONFIRMATION_ACTION.format(
            name=f"{folder.parent_name}/{new_name}"
        )
    )
    if action:
        changed_folder = service.rename_folder(new_name=new_name, folder=folder)
        console_adapter.console_print(
            message=rename_folder_scenario.SUCCESS, color=rename_folder_scenario.COLOR
        )
        return ActionResult(
            folder=changed_folder, next_action=FolderActionId.ACTION_FOLDER.value
        )

    console_adapter.console_print(
        message=rename_folder_scenario.CANCEL,
        color=rename_folder_scenario.COLOR,
    )
    return ActionResult(folder=folder, next_action=FolderActionId.ACTION_FOLDER.value)


def delete_folder(
    folder: Folder,
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:
    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=delete_folder_scenario.SEPARATOR,
        color_message=delete_folder_scenario.COLOR,
    )
    deleted = console_adapter.confirm_action(
        text=delete_folder_scenario.MESSAGE,
    )
    if deleted:
        confirm = console_adapter.confirm_action(
            text=delete_folder_scenario.CONFIRMATION_ACTION.format(
                name=f"{folder.parent_name}/{folder.name}"
            )
        )
        if confirm:
            previous_folder = None
            if folder.parents:
                previous_folder = service.get_information_folder(
                    folder_id=folder.parents[0]
                )
            service.delete_folder(folder_id=folder.id)
            console_adapter.console_print(
                message=delete_folder_scenario.SUCCESS,
                color=delete_folder_scenario.COLOR,
            )
            if previous_folder:
                return ActionResult(
                    folder=previous_folder,
                    next_action=FolderActionId.ACTION_FOLDER.value,
                )
            return ActionResult(
                folder=previous_folder,
                next_action=FolderActionId.MAIN.value,
            )

    return ActionResult(folder=folder, next_action=FolderActionId.ACTION_FOLDER.value)


def show_content_folder(
    folder: Folder,
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:
    console_adapter.console_print(
        message=show_content_folder_scenario.MESSAGE,
        color=show_content_folder_scenario.COLOR,
    )

    folders = service.get_folder_contents(folder_id=folder.id)
    console_adapter.display_folder_contents(folders=folders)
    console_adapter.console_print(
        message=show_information_about_the_amount_of_content(folders=folders)
    )
    return ActionResult(folder=folder, next_action=FolderActionId.ACTION_FOLDER.value)


def check_content(
    folder: Folder,
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:
    console_adapter.display(
        title="Current Folder",
        folders=[folder],
        message_next_display=check_content_scenario.SEPARATOR,
        color_message=check_content_scenario.COLOR,
    )
    content_id = console_adapter.enter_text(
        message=check_content_scenario.MESSAGE,
        color=check_content_scenario.COLOR,
    )
    try:
        metadata = service.get_object_metadata(object_id=content_id)
        console_adapter.console_print(message=show_metadata_object(metadata=metadata))
    except GoogleDriveObjectNotFoundError:
        console_adapter.console_print(
            message=gd_object_not_found_error.message,
            color=gd_object_not_found_error.color,
        )
    return ActionResult(folder=folder, next_action=FolderActionId.ACTION_FOLDER.value)
