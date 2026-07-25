from pathlib import Path

from PySide6.QtCore import QProcess, QThread, Signal

import constants as c
from settings import settings


class CHDManHandler(QThread):
    input: Path
    operation: c.OperationType
    output: Path
    process: QProcess

    output_ready = Signal(str)
    error_occured = Signal(str)
    finished = Signal()

    def __init__(self, operation: c.OperationType, input: Path, output: Path):
        super().__init__()

        self.input = input
        self.operation = operation
        self.output = output
        self.process = QProcess()

    @staticmethod
    def isCD(path: Path) -> bool:
        process = QProcess()
        process.start(CHDManHandler.get_chdman_path(), ["info", "-i", f"{path}"])
        process.waitForFinished()
        output = process.readAllStandardOutput().data().decode("utf-8")  # type: ignore
        if "Tag='CHT2'" in output:
            return True
        else:
            return False

    @staticmethod
    def isDVD(path: Path) -> bool:
        process = QProcess()
        process.start(CHDManHandler.get_chdman_path(), ["info", "-i", f"{path}"])
        process.waitForFinished()
        output = process.readAllStandardOutput().data().decode("utf-8")  # type: ignore
        if "Tag='DVD '" in output:
            return True
        else:
            return False

    @staticmethod
    def get_chdman_path() -> str:
        internal_chdman_path = Path("./tools/chdman.exe")
        external_chdman_path = Path(c.APP_ROOT_PATH / "chdman.exe")

        print(f"{internal_chdman_path}... ", internal_chdman_path.exists())
        print(f"{external_chdman_path}... ", external_chdman_path.exists())

        return (
            str(external_chdman_path)
            if settings.useExternalCHDMan and external_chdman_path.exists()
            else str(internal_chdman_path)
        )

    def run(self):
        self.process = QProcess()
        self.process.setProgram(CHDManHandler.get_chdman_path())
        self.process.setArguments(
            [self.operation.value, "-i", str(self.input), "-o", str(self.output)]
        )
        self.process.readyReadStandardOutput.connect(self._read_output)
        self.process.readyReadStandardError.connect(self._read_error)
        self.process.finished.connect(lambda: self.finished.emit())
        self.process.finished.connect(self.process.deleteLater)
        self.process.finished.connect(self.deleteLater)
        self.process.start()
        self.process.waitForFinished(-1)

    def _read_output(self):
        output = self.process.readAllStandardOutput().data().decode("utf8")  # type: ignore
        self.output_ready.emit(output)

    def _read_error(self):
        output = self.process.readAllStandardError().data().decode("utf8")  # type: ignore
        self.error_occured.emit(output)
