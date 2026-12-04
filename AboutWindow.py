from PySide6.QtWidgets import QWidget, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About")
        self.setGeometry(450, 150, 380, 330)

        self.image_label = QLabel(self)
        self.image_label.setGeometry(110, 20, 160, 120)
        pixmap = QPixmap("about.png")
        if pixmap.isNull():
            print("Image not found")
        else:
            pixmap = pixmap.scaled(160, 120)
            self.image_label.setPixmap(pixmap)

        self.title_label = QLabel("Heat Transfer Simulation", self)
        self.title_label.setGeometry(20, 150, 340, 30)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setObjectName("about_title")

        self.info_label = QLabel("Version 1.0\nWritten by: YOUR NAME\nIntro to Mechatronics", self)
        self.info_label.setGeometry(20, 185, 340, 70)
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # TODO: put the real link of the GitHub repository here
        self.link_label = QLabel('<a href="https://github.com/YOUR-USER/YOUR-REPO">Project on GitHub</a>', self)
        self.link_label.setGeometry(20, 265, 340, 30)
        self.link_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.link_label.setOpenExternalLinks(True)
