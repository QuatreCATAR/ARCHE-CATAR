import os

from src.ai_config import AIConfigWindow

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton
)
from PyQt5.QtGui import (
    QPixmap,
    QFont
)


class WelcomeWindow(QWidget):

    enter_requested = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.ai_config = AIConfigWindow(self)

        self.base_path = os.path.dirname(
            os.path.dirname(__file__)
        )

        self.init_ui()

    def init_ui(self):

        self.setWindowTitle(
            "Bienvenue"
        )

        self.resize(
            1000,
            600
        )

        image_path = os.path.join(
            self.base_path,
            "assets",
            "images",
            "fond_installation.jpg"
        )

        self.background = QLabel(self)

        self.background.setPixmap(
            QPixmap(image_path)
        )

        self.background.setScaledContents(True)

        self.background.setGeometry(
            0,
            0,
            self.width(),
            self.height()
        )

        self.title = QLabel(
            "Bienvenue",
            self
        )

        self.title.setFont(
            QFont(
                "Arial",
                32
            )
        )

        self.title.setAlignment(
            Qt.AlignCenter
        )

        self.title.setGeometry(
            300,
            120,
            400,
            60
        )

        self.enter_button = QPushButton(
            "Entrer dans l'ARCHE",
            self
        )

        self.enter_button.setFont(
            QFont(
                "Arial",
                16,
                QFont.Bold
            )
        )

        self.enter_button.setGeometry(
            360,
            300,
            280,
            60
        )

        self.enter_button.clicked.connect(
            self.enter_requested.emit
        )

        self.ai_button = QPushButton(
            "Configuration IA",
            self
        )

        self.ai_button.setFont(
            QFont(
                "Arial",
                16,
                QFont.Bold
            )
        )

        self.ai_button.setGeometry(
            360,
            390,
            280,
            60
        )

        self.ai_button.clicked.connect(
            self.open_ai_config
        )

    def open_ai_config(self):

        self.hide()

        self.ai_config.show()

    def resizeEvent(self, event):

        self.background.setGeometry(
            0,
            0,
            self.width(),
            self.height()
        )

        self.title.setGeometry(
            (self.width() - 400) // 2,
            120,
            400,
            60
        )

        self.enter_button.setGeometry(
            (self.width() - 280) // 2,
            300,
            280,
            60
        )

        self.ai_button.setGeometry(
            (self.width() - 280) // 2,
            390,
            280,
            60
        )

        super().resizeEvent(event)