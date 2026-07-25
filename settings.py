from pathlib import Path

from PySide6.QtCore import QSettings

import constants as c


class Settings(QSettings):
    def __init__(self):
        super().__init__(c.APP_ORGANIZATION, c.APP_NAME)

    @property
    def useExternalCHDMan(self) -> bool:
        return bool(self.value("useExternalCHDMan", False, bool))

    @useExternalCHDMan.setter
    def useExternalCHDMan(self, value: bool):
        self.setValue("useExternalCHDMan", value)

    @property
    def useSamePathForOutput(self) -> bool:
        return bool(self.value("useSamePathForOutput", True, bool))

    @useSamePathForOutput.setter
    def useSamePathForOutput(self, value: bool):
        self.setValue("useSamePathForOutput", value)

    @property
    def defaultOutputFolder(self) -> str:
        return str(self.value("defaultOutputFolder", c.APP_ROOT_PATH, str))

    @defaultOutputFolder.setter
    def defaultOutputFolder(self, value: str):
        path = Path(value)
        if path.exists():
            self.setValue("defaultOutputFolder", str(path.resolve()))


settings = Settings()
