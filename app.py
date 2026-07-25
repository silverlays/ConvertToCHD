import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from mainwindow import MainWindow

import rc_app
import constants as c

if __name__ == "__main__":

    app = QApplication(sys.argv)
    app.setOrganizationName(c.APP_ORGANIZATION)
    app.setApplicationName(c.APP_NAME)
    app.setApplicationVersion(".".join(map(str, c.APP_VERSION)))
    app.setWindowIcon(QIcon(":/app.ico"))
    app.setStyle("Fusion")

    mainwindow = MainWindow()
    mainwindow.setWindowTitle(f"{app.applicationName()} v{app.applicationVersion()}")
    mainwindow.show()

    sys.exit(app.exec())
