import os
import random
import re
from PyQt5.QtWidgets import QWidget, QPushButton, QTextEdit, QLineEdit, QLabel
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt


class ArcheCatarUI(QWidget):
    def __init__(self):
        super().__init__()
        self.base_path = os.path.dirname(os.path.dirname(__file__))
        self.load_images()
        self.init_ui()
        
    def set_corpus(self, corpus):
        self.corpus = corpus
        
    def set_assistant(self, assistant):
        self.assistant = assistant
          
    def invoke_oracle(self):

        oracle_file = os.path.join(
            self.base_path,
            "corpus",
            "originals",
            "oracle_minou.txt"
        )
        

        try:

            with open(oracle_file, "r", encoding="utf-8") as f:
                text = f.read()

            phrases = re.split(r'[.!?]+', text)

            phrases = [
                p.strip()
                for p in phrases
                if len(p.strip()) > 10
            ]

            if not phrases:
                self.chat_area.append(
                    "⚠ Aucun contenu exploitable dans oracle_minou.txt\n"
                )
                return

            phrase = random.choice(phrases)

            self.chat_area.append(
                f'\n🜂 ET IN ARCADIA EGO\n\n« {phrase} »\n'
            )

            scrollbar = self.chat_area.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())

        except Exception as e:

            self.chat_area.append(
                f"\n⚠ Erreur Oracle : {e}\n"
            )
  
      
    # ---------------------------------------------------------
    # CHARGEMENT DES IMAGES
    # ---------------------------------------------------------
    def load_images(self):
        img_path = os.path.join(self.base_path, "assets", "images")
        self.background = QPixmap(os.path.join(img_path, "fond.jpg"))
        self.arcadia_normal = QPixmap(os.path.join(img_path, "bouton_normal.png"))
        self.arcadia_hover = QPixmap(os.path.join(img_path, "bouton_hover.png"))
        self.arcadia_click = QPixmap(os.path.join(img_path, "bouton_clic.png"))

    # ---------------------------------------------------------
    # CONSTRUCTION DE L'INTERFACE
    # ---------------------------------------------------------
    def init_ui(self):
        self.setWindowTitle("ARCHE‑CATAR")
        self.resize(1200, 700)

        # Fond d’écran
        self.background_label = QLabel(self)
        self.background_label.setPixmap(self.background)
        self.background_label.setScaledContents(True)
        self.background_label.setGeometry(0, 0, self.width(), self.height())
        self.background_label.lower()

        # Zone de chat
        chat_width = int(self.width() * 2 / 3)
        chat_height = 350
        chat_left = (self.width() - chat_width) // 2
        chat_top = (self.height() - chat_height) // 2

        self.chat_area = QTextEdit(self)
        self.chat_area.setFont(QFont("Arial", 14))
        self.chat_area.setReadOnly(True)
        self.chat_area.setStyleSheet("background-color: rgba(255,255,255,180); border-radius: 8px;")
        self.chat_area.setGeometry(chat_left, chat_top, chat_width, chat_height)

        # Zone de saisie
        self.input_field = QLineEdit(self)
        self.input_field.setFont(QFont("Arial", 14))
        self.input_field.setPlaceholderText("Pose une question au Corpus CATAR…")
        self.input_field.setStyleSheet("background-color: white; border-radius: 6px;")
        self.input_field.setGeometry(chat_left, chat_top + chat_height + 20, chat_width - 120, 40)
        self.input_field.returnPressed.connect(self.on_user_input)

        # Bouton Envoyer
        self.send_button = QPushButton("Envoi", self)
        self.send_button.setFont(QFont("Arial", 14))
        self.send_button.setGeometry(chat_left + chat_width - 100, chat_top + chat_height + 20, 80, 40)

        # ---------------------------------------------------------
        # BOUTON ARCADIA (QLabel, version stable)
        # ---------------------------------------------------------
        self.arcadia_button = QLabel(self)
        self.arcadia_button.setPixmap(self.arcadia_normal)
        self.arcadia_button.setScaledContents(True)
        self.arcadia_button.setCursor(Qt.PointingHandCursor)

        arcadia_width = 200
        arcadia_height = 60
        arcadia_x = (self.width() - arcadia_width) // 2
        arcadia_y = chat_top + chat_height + ((self.height() - (chat_top + chat_height)) // 2) - (arcadia_height // 2) + 10
        self.arcadia_button.setGeometry(arcadia_x, arcadia_y, arcadia_width, arcadia_height)

        # Survol
        self.arcadia_button.enterEvent = self.arcadia_hover_event
        self.arcadia_button.leaveEvent = self.arcadia_leave_event
        
        # Clic (halo lumineux)
        self.arcadia_button.mousePressEvent = self.arcadia_click_event

        # Bouton Corpus
        self.corpus_button = QPushButton("CORPUS", self)
        self.corpus_button.setGeometry(chat_left, chat_top - 50, 120, 40)
        self.corpus_button.setFont(QFont("Arial", 12))
        self.corpus_button.clicked.connect(self.open_corpus_folder)

        self.chat_area.append(
            """🜂 ARCHE-CATAR

        Bienvenue.

        Interrogez librement le corpus CATAR.

        Ou cliquez sur « ET IN ARCADIA EGO »
        pour consulter l'Oracle mystérieux.
        """
        )

    # ---------------------------------------------------------
    # REDIMENSIONNEMENT
    # ---------------------------------------------------------
    def resizeEvent(self, event):
        self.background_label.setGeometry(0, 0, self.width(), self.height())

        chat_width = int(self.width() * 2 / 3)
        chat_height = 350
        chat_left = (self.width() - chat_width) // 2
        chat_top = (self.height() - chat_height) // 2

        self.chat_area.setGeometry(chat_left, chat_top, chat_width, chat_height)
        self.input_field.setGeometry(chat_left, chat_top + chat_height + 20, chat_width - 120, 40)
        self.send_button.setGeometry(chat_left + chat_width - 100, chat_top + chat_height + 20, 80, 40)

        arcadia_width = 200
        arcadia_height = 60
        arcadia_x = (self.width() - arcadia_width) // 2
        arcadia_y = chat_top + chat_height + ((self.height() - (chat_top + chat_height)) // 2) - (arcadia_height // 2) + 10
        self.arcadia_button.setGeometry(arcadia_x, arcadia_y, arcadia_width, arcadia_height)

        self.corpus_button.setGeometry(chat_left, chat_top - 50, 120, 40)

    # ---------------------------------------------------------
    # SURVOL ARCADIA
    # ---------------------------------------------------------
    def arcadia_hover_event(self, event):
        self.arcadia_button.setPixmap(self.arcadia_hover)

    def arcadia_leave_event(self, event):
        self.arcadia_button.setPixmap(self.arcadia_normal)
        
    def arcadia_click_event(self, event):
        # Halo lumineux
        self.arcadia_button.setStyleSheet(
            "border: 4px solid rgba(255, 255, 255, 180); border-radius: 8px;"
        )

        # Message dans le chat
        self.invoke_oracle()

        # Retour à l'état normal après un court délai
        from PyQt5.QtCore import QTimer
        QTimer.singleShot(150, lambda: self.arcadia_button.setStyleSheet("border: none;"))



    # ---------------------------------------------------------
    # BOUTON CORPUS
    # ---------------------------------------------------------
    def open_corpus_folder(self):
        import subprocess, os
        base = os.path.dirname(os.path.dirname(__file__))
        folder = os.path.join(base, "corpus", "public")
        folder = os.path.abspath(folder)
        subprocess.Popen(["xdg-open", folder])





    # ---------------------------------------------------------
    # SAISIE UTILISATEUR
    # ---------------------------------------------------------
    def on_user_input(self):

        text = self.input_field.text().strip()

        if not text:
            return

        self.chat_area.append(f"👤 Vous : {text}\n")

        if hasattr(self, "assistant"):
            response = self.assistant.answer(text)
        else:
            response = "(Assistant CATAR non initialisé)"


        self.chat_area.append(f"{response}\n")
        scrollbar = self.chat_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

        self.input_field.clear()
