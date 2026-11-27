import locale
import re
from pathlib import Path

from PySide6.QtCore import Qt, Signal, Slot, QObject
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QFileDialog,
    QLabel,
    QRadioButton,
)

from ui.ui_mainwindow import Ui_MainWindow

import constants as c
from settings import settings
from chdman_handler import CHDManHandler


# region InputFile
class InputFile(QObject):
    _path: Path | None
    _operation: c.OperationType | None

    file_is_invalid = Signal()
    file_format_not_supported = Signal()

    def __init__(self):
        super().__init__()

        self._path = None
        self._operation = None

    def _load(self):
        if not self._path or not self._path.exists():
            self.file_is_invalid.emit()
            return

        total_size = 0

        if self._path.suffix == ".chd":
            if CHDManHandler.isCD(self._path):
                self._operation = c.OperationType.EXTRACT_CD
            elif CHDManHandler.isDVD(self._path):
                self._operation = c.OperationType.EXTRACT_DVD
            return
        elif self._path.suffix == ".cue":
            self._total_size = sum(
                f.stat().st_size for f in self._extractFilesFromCue()
            )
        elif self._path.suffix == ".iso":
            self._total_size = self._path.stat().st_size
        else:
            self.file_format_not_supported.emit()
            return

        self._operation = (
            c.OperationType.CREATE_CD
            if self._total_size < c.MAX_CD_SIZE
            else c.OperationType.CREATE_DVD
        )

    @property
    def InputPath(self) -> Path | None:
        if self._path:
            return self._path.resolve()

    @InputPath.setter
    def InputPath(self, value: str):
        path = Path(value)

        if path.exists():
            self._path = path
            self._load()
        else:
            self.file_is_invalid.emit()

    @property
    def Operation(self) -> c.OperationType | None:
        return self._operation

    @property
    def OutputPath(self) -> Path | None:
        if self.InputPath:
            folder = (
                self.InputPath.parent
                if settings.useSamePathForOutput
                else settings.defaultOutputFolder
            )
            extension = ".cue" if self.InputPath.suffix == ".chd" else ".chd"
            return Path(folder) / f"{self.InputPath.stem}{extension}"

    def _extractFilesFromCue(self) -> list[Path]:
        if not self.InputPath:
            return []

        result = []
        contenu = self.InputPath.read_text(encoding="utf-8")

        for line in contenu.split("\n"):
            file = re.findall('FILE\\s+"(.+)"', line)
            if len(file) == 1:
                result.append(Path(self.InputPath.parent) / file[0])

        return result


# endregion


# region MainWindow
class MainWindow(QMainWindow, Ui_MainWindow):
    input_file: InputFile

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.input_file = InputFile()
        self.input_file.file_is_invalid.connect(
            lambda: self.showErrorNotification("File is invalid!")
        )
        self.input_file.file_format_not_supported.connect(
            lambda: self.showErrorNotification("File format is not supported!")
        )

        # Window properties
        self.setWindowFlags(
            Qt.WindowType.WindowCloseButtonHint
            | Qt.WindowType.MSWindowsFixedSizeDialogHint
        )
        # endregion

        # Menu Bar
        self.configure_action.triggered.connect(self.showOptionsDialog)
        self.about_qt_action.triggered.connect(lambda: QMessageBox.aboutQt(self))
        # endregion

        # Warning Label
        if locale.getdefaultlocale() != "cp65001":
            self.warning_label.setVisible(False)
        else:
            self.warning_label.setVisible(True)

        # Input
        self.input_le.textChanged.connect(self.inputPath_textChanged)
        self.input_pb.clicked.connect(self.showInputFileDialog)

        # Output
        self.output_le.textChanged.connect(self.outputPath_textChanged)
        self.output_pb.clicked.connect(self.showOutputFileDialog)

        # Launch Button
        self.launch_pb.clicked.connect(self.launchButton_clicked)

        # Exit Button
        self.exit_pb.clicked.connect(self.close)

        # Status Bar
        self.notification_label = QLabel()
        self.statusbar.setContentsMargins(10, 5, 10, 5)
        self.statusbar.addPermanentWidget(self.notification_label)

        if len(QApplication.arguments()) == 2:
            self.input_file.InputPath = QApplication.arguments()[1]

        if self.input_file.InputPath:
            self.input_le.setText(str(self.input_file.InputPath))

    def inputPath_textChanged(self, text: str):
        self.input_file.InputPath = text
        self.output_le.setText(str(self.input_file.OutputPath))

        if not self.input_file.Operation:
            return

        radio_buttons = self.findChildren(QRadioButton)
        for radio_button in radio_buttons:
            if radio_button.property("operation") == self.input_file.Operation.value:
                radio_button.setChecked(True)

        self.notification_label.setText("")

    def outputPath_textChanged(self):
        if self.input_le.text() != "" and self.output_le.text() != "":
            self.launch_pb.setEnabled(True)
        else:
            self.launch_pb.setEnabled(False)

    def showInputFileDialog(self):
        filename, _ = QFileDialog.getOpenFileName(
            caption="Please select a compatible image",
            filter="Supported types (*.cue *.iso *.chd)",
            options=QFileDialog.Option.DontUseNativeDialog,
            dir=(
                str(self.input_file.InputPath.parent)
                if self.input_file.InputPath
                else str(Path.home())
            ),
        )

        if filename:
            self.input_le.setText(filename.replace("/", "\\"))

    def showOutputFileDialog(self):
        extension = (
            "chd"
            if (
                self.input_file.Operation == c.OperationType.CREATE_CD
                or self.input_file.Operation == c.OperationType.CREATE_DVD
            )
            else "cue"
        )
        filename, _ = QFileDialog.getSaveFileName(
            caption="Choose a destination",
            filter=f"Supported type (*.{extension})",
            options=QFileDialog.Option.DontUseNativeDialog,
            dir=(
                str(self.input_file.InputPath.parent)
                if self.input_file.InputPath
                else str(Path.home())
            ),
        )
        if filename:
            filename = filename.replace("/", "\\")
            filename = (
                filename + f".{extension}"
                if not filename.endswith(f".{extension}")
                else filename
            )
            self.output_le.setText(filename)

    def showOptionsDialog(self):
        from options import OptionsDialog

        dialog = OptionsDialog(self)
        dialog.show()

    @Slot()
    def showErrorNotification(self, text: str):
        self.notification_label.setText(
            f"<b><font color='#FF0000'>ERROR: {text}</font></b>"
        )

    def launchButton_clicked(self):
        if (
            not self.input_file.InputPath
            or not self.input_file.OutputPath
            or not self.input_file.Operation
        ):
            self.showErrorNotification("An error occured!")
            return

        self.chdman_thread = CHDManHandler(
            self.input_file.Operation,
            self.input_file.InputPath,
            Path(self.output_le.text()),
        )
        self.chdman_thread.started.connect(lambda: self.setEnabled(False))
        self.chdman_thread.output_ready.connect(self.thread_progress)
        self.chdman_thread.error_occured.connect(self.thread_progress)
        self.chdman_thread.finished.connect(lambda: self.setEnabled(True))
        self.chdman_thread.start()

    @Slot(str)
    def thread_progress(self, data: str):
        if data != "":
            data.removesuffix("\r\n")
            self.notification_label.setText(data)


# endregion
