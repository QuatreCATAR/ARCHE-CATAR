from src.main import ArcheCatarApp
import sys
from PyQt5.QtWidgets import QApplication

if __name__ == "__main__":
    app = QApplication(sys.argv)
    catar = ArcheCatarApp()
    catar.run()
    sys.exit(app.exec_())

