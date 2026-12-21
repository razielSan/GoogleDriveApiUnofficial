from googleapiclient.discovery import build
from rich.console import Console

from google_drive.infrastructure.google_drive import get_credentials
from google_drive.application.api.google_drive import GoogleDriveApi
from google_drive.application.service.google_drive import GoogleDriveService
from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.core.logging import create_logger
from google_drive.presentation.handler.main import start_main_cycle
from google_drive.presentation.user.settings import adapter_settings
from google_drive.application.api.settings import api_settings
from beaupy import Abort


def run() -> None:
    logger = create_logger()
    console = Console()
    try:
        console_adapter = BeaupyConsoleAdapter(
            console=console,
            logger=logger,
            settings=adapter_settings
        )

        credentials = get_credentials()

        if not credentials:
            console_adapter.console_print(
                message="Couldn't log in to Google account",
                color="red",
            )
            return

        drive_resource = build(
            "drive",
            "v3",
            credentials=credentials,
        )
        logger.info(
            "A resource for working with the Google api has been successfully created"
        )
        
        gd_service = GoogleDriveService(
            api_client=GoogleDriveApi(
                drive_resource=drive_resource,
                logger=logger,
                settings=api_settings,
            ),
        )

        logger.info(
            "The necessary components for the application to work are connected"
        )
        start_main_cycle(
            service=gd_service,
            console_adapter=console_adapter,
            logger=logger,
        )
    except (KeyboardInterrupt, Abort):
        console.print("[yellow]Application Terminated[/yellow]")
    except Exception:
        logger.exception("Fatal application error")
        console.print("[red]Application Terminated[/red]")


if __name__ == "__main__":
    run()
