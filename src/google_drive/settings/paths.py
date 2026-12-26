from pathlib import Path
from typing import Final

ROOT_DIR: Final[Path] = Path(__file__).parents[3]
LOG_DIR: Final[Path] = ROOT_DIR / "log"
TOKEN_JSON_PATH: Final[Path] = ROOT_DIR / "token.json"
CREDENTIAL_JSON_PATH: Final[Path] = ROOT_DIR / "credential.json"
