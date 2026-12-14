from PyQt5.QtWidgets import QApplication

from src.ui import ArcheCatarUI
from src.welcome import WelcomeWindow

from src.core.catar_assistant import CatarAssistant


class ArcheCatarApp:
    def __init__(self):
    
        self.welcome = WelcomeWindow()
        
        self.ui = ArcheCatarUI()
        
        self.assistant = CatarAssistant()
        self.ui.set_assistant(self.assistant)
    
        self.connect_events()
        
        self.welcome.enter_requested.connect(
            self.open_arche
        )

    def open_arche(self):

        self.welcome.close()

        self.ui.show()

    def connect_events(self):
    
        self.ui.send_button.clicked.connect(
            self.ui.on_user_input
        )

    def run(self):
        self.welcome.show()

