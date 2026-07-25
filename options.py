from settings import settings

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QWidget, QFileDialog, QMessageBox

from ui.ui_options import Ui_OptionsDialog


class OptionsDialog(QDialog, Ui_OptionsDialog):
    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.setupUi(self)

        # Window properties

        # CHDMan
        self.chdman_cb.setChecked(settings.useExternalCHDMan)
        self.chdman_cb.checkStateChanged.connect(self.chdmanCheckBox_stateChanged)

        # Output folder
        self.output_path_cb.setChecked(settings.useSamePathForOutput)
        self.output_path_cb.checkStateChanged.connect(
            self.outputFolderCheckBox_stateChanged
        )
        self.output_path_le.setText(settings.defaultOutputFolder)
        self.output_path_le.textChanged.connect(self.on_output_path_text_changed)
        self.output_path_pb.clicked.connect(self.showOutputPathSelectionDialog)

        # Buttons Box
        self.buttonBox.accepted.disconnect()
        self.buttonBox.accepted.connect(self.buttonBox_accepted)

    def chdmanCheckBox_stateChanged(self, state: Qt.CheckState):
        settings.useExternalCHDMan = bool(state.value)

    def outputFolderCheckBox_stateChanged(self, state: Qt.CheckState):
        settings.useSamePathForOutput = bool(state.value)

    def on_output_path_text_changed(self, value: str):
        settings.defaultOutputFolder = value

    def buttonBox_accepted(self):
        if not self.output_path_cb.isChecked() and self.output_path_le.text() == "":
            QMessageBox.critical(
                self,
                "ERROR",
                'Path is not specified. You have two solutions:\n\n> Check "Use same path as input".\n> Click the three dots and select a valid output folder.',
            )
            return
        self.accept()

    def showOutputPathSelectionDialog(self):
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select the default output path",
        )

        if directory:
            self.output_path_le.setText(directory.replace("/", "\\"))
