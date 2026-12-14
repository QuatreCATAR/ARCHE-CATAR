import os

from src.model_selector import ModelSelectorWindow
from src.llm.ollama_models import OllamaModels
from src.llm.ollama_detector import OllamaDetector
from src.config.config_manager import ConfigManager

from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton
)

from PyQt5.QtGui import (
    QPixmap,
    QFont
)

from PyQt5.QtCore import Qt


class AIConfigWindow(QWidget):

    def __init__(self, parent_window=None):

        super().__init__()

        self.parent_window = parent_window

        self.base_path = os.path.dirname(
            os.path.dirname(__file__)
        )

        self.init_ui()

    def toggle_llm(self):

        config = ConfigManager.load()

        config["use_llm"] = not config["use_llm"]

        ConfigManager.save(config)

        self.hide()

        if self.parent_window:

            self.parent_window.ai_config = AIConfigWindow(
                self.parent_window
            )

            self.parent_window.ai_config.show()

    def return_to_welcome(self):

        self.hide()

        if self.parent_window:

            self.parent_window.refresh_mode()

            self.parent_window.show()

    def open_model_selector(self):

        self.selector = ModelSelectorWindow(self)

        self.selector.show()

    def init_ui(self):

        self.setWindowTitle(
            "Configuration IA"
        )

        self.resize(1000, 600)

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

        config = ConfigManager.load()

        use_llm = config["use_llm"]
        
        configured_model = config["model"]

        if OllamaDetector.is_installed():
            moteur_ia = "Ollama détecté"
            nombre_modeles = OllamaModels.count_models()
            modeles_detectes = ", ".join(
                OllamaModels.model_names()
            )
            aide_ia = ""
        else:
            moteur_ia = "Non détecté"
            nombre_modeles = 0
            modeles_detectes = "Aucun"
            aide_ia = (
                "\nInstallation d'Ollama requise "
                "pour utiliser l'assistance IA."
            )    
        
        if OllamaModels.model_exists(configured_model):
            modele_present = "Oui"
        else:
            modele_present = "Non"
        
        if not OllamaDetector.is_installed():

            mode = "Avec IA" if use_llm else "Sans IA"

            etat = "Indisponible"

            bouton_label = "Assistance IA indisponible"

        elif use_llm:

            mode = "Avec IA"

            etat = "Activée"

            bouton_label = "Désactiver l'assistance IA"

        else:

            mode = "Sans IA"

            etat = "Désactivée"

            bouton_label = "Activer l'assistance IA"

        self.title = QLabel(
            "Configuration IA",
            self
        )

        self.title.setFont(
            QFont("Arial", 28, QFont.Bold)
        )

        self.title.setAlignment(
            Qt.AlignCenter
        )

        self.info = QLabel(
            f"""Mode actuel : {mode}
État de l'assistance IA : {etat}
Moteur IA : {moteur_ia}{aide_ia}
Modèles installés : {nombre_modeles}
Modèles détectés : {modeles_detectes}
Modèle configuré : {configured_model}
Modèle configuré présent : {modele_present}
Configuration recommandée : 16 Go de RAM minimum
Modèle minimal recommandé : qwen 2.5 3b

Vous pouvez utiliser un modèle plus puissant
selon les capacités de votre matériel.
""",
            self
        )

        self.info.setWordWrap(True)

        self.info.setAlignment(
            Qt.AlignLeft | Qt.AlignTop
        )

        self.info.setFont(
            QFont("Arial", 16)
        )

        self.toggle_button = QPushButton(
            bouton_label,
            self
        )

        self.model_button = QPushButton(
            "Choisir un modèle",
            self
        )

        self.model_button.setFont(
            QFont("Arial", 14, QFont.Bold)
        )

        if not OllamaDetector.is_installed():
            self.model_button.setEnabled(False)
    
        if not OllamaDetector.is_installed():
            self.toggle_button.setEnabled(False)

        self.model_button.clicked.connect(
            self.open_model_selector
        )

        self.toggle_button.setFont(
            QFont("Arial", 14, QFont.Bold)
        )

        self.toggle_button.clicked.connect(
            self.toggle_llm
        )

        self.close_button = QPushButton(
            "Retour",
            self
        )

        self.close_button.setFont(
            QFont("Arial", 16, QFont.Bold)
        )

        self.close_button.clicked.connect(
            self.return_to_welcome
        )

    def resizeEvent(self, event):

        self.background.setGeometry(
            0,
            0,
            self.width(),
            self.height()
        )

        self.title.setGeometry(
            (self.width() - 500) // 2,
            100,
            500,
            50
        )

        self.info.setGeometry(
            (self.width() - 700) // 2,
            155,
            700,
            300
        )

        button_y = 500

        total_width = 300 + 30 + 300 + 30 + 180

        start_x = (self.width() - total_width) // 2

        self.toggle_button.setGeometry(
            start_x,
            button_y,
            300,
            60
        )

        self.model_button.setGeometry(
            start_x + 330,
            button_y,
            300,
            60
        )

        self.close_button.setGeometry(
            start_x + 660,
            button_y,
            180,
            60
        )

