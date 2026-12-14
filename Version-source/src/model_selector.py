from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QListWidget,
    QPushButton
)

from src.llm.ollama_models import OllamaModels
from src.config.config_manager import ConfigManager


class ModelSelectorWindow(QWidget):

    def __init__(self, parent_window=None):
        super().__init__()

        self.parent_window = parent_window

        self.selected_model = None

        self.init_ui()

    def init_ui(self):

        self.setWindowTitle(
            "Choisir un modèle"
        )

        self.resize(400, 300)

        layout = QVBoxLayout()

        self.model_list = QListWidget()

        for model in OllamaModels.model_names():
            self.model_list.addItem(model)

        layout.addWidget(
            self.model_list
        )

        self.select_button = QPushButton(
            "Valider"
        )

        self.select_button.clicked.connect(
            self.validate_selection
        )

        layout.addWidget(
            self.select_button
        )

        self.setLayout(layout)

    def validate_selection(self):

        item = self.model_list.currentItem()

        if item:

            self.selected_model = item.text()

            config = ConfigManager.load()

            config["model"] = self.selected_model

            ConfigManager.save(config)
            
            if self.parent_window:

                self.parent_window.hide()

                self.parent_window.__init__(
                    self.parent_window.parent_window
                )

                self.parent_window.show()

            self.close()
