from typing import List

from unittest.mock import Mock
from google_drive.dto.google_drive import Folder


def get_display_folders(
    console_adapter: Mock,
    name_argument: str,
) -> List[Folder]:
    return [
        call.kwargs[name_argument] for call in console_adapter.display.call_args_list
    ]
