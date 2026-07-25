from pathlib import Path

from PySide6.QtCore import QSettings

import constants as c


class Settings(QSettings):
    def __init__(self):
        super().__init__(c.APP_ORGANIZATION, c.APP_NAME)

    @property
    def useNativeCHDMan(self) -> bool:
        return bool(self.value("useNativeCHDMan", True, bool))

    @useNativeCHDMan.setter
    def useNativeCHDMan(self, value: bool):
        self.setValue("useNativeCHDMan", value)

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
    def defaultOutputFolder(self, value: Path):
        if value.exists():
            self.setValue("defaultOutputFolder", str(value.resolve()))


settings = Settings()
