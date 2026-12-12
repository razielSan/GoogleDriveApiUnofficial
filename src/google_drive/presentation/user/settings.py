from dataclasses import dataclass


@dataclass(frozen=True)
class AdapterSettings:
    url_folders: str = "https://drive.google.com/drive/folders/"
    tag_open: str = "[link={url}]Open[/link]"

    exit_button: str = "CTRL+C"
    exit_console: str = "Exit"
    exit_title: str = "Controls"
    exit_color: str = "yellow"

    @property
    def information_for_exit(self) -> str:
        return f"[{self.exit_color}]{self.exit_button}[/{self.exit_color}] - {self.exit_console}"

    select_choiced_color: str = "yellow"
    select_exit_color: str = "red"


adapter_settings = AdapterSettings()
