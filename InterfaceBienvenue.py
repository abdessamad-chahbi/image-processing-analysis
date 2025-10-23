from PyQt5.QtWidgets import QApplication,  QLabel, QPushButton, QWidget
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

from Mini_Projet.InterfacePrincipale import NewInterface
    
class HoverButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setMouseTracking(True)
        self.setStyleSheet("""
            QPushButton {
                background-color: #2E2E2E;
                border: 2px solid #1E90FF;
                border-radius: 5px;
                color: white;
                font-size: 30 px;
                padding: 5px 10px;
            }
            QPushButton:hover {
                background-color: #1E90FF;
            }
        """)

    def enterEvent(self, event):
        self.setCursor(Qt.PointingHandCursor)

    def leaveEvent(self, event):
        self.setCursor(Qt.ArrowCursor)


class ApplicationTraitementImages(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Application de traitement des images")

        self.resize_to_screen()
        
        self.set_background_image("./background1.jpg")  
        
        self.set_instruction_label("Veuillez commencer votre traitement",150,280,"white",100)
        
        self.set_button("Commencez", 900 , 460, 150, 50, self.on_start_button_clicked)

    def resize_to_screen(self):
        screen_geometry = QApplication.primaryScreen().geometry()
        self.resize(screen_geometry.width(), screen_geometry.height()) #resize
    
    
    def set_background_image(self, image_path):
        pixmap = QPixmap(image_path).scaled(self.width(), self.height())
        background_label = QLabel(self)
        background_label.setPixmap(pixmap)
        background_label.setGeometry(0, 0, self.width(), self.height())
        overlay = QWidget(self)
        overlay.setGeometry(0, 0, self.width(), self.height())
    
    
    def set_instruction_label(self, text, x, y, color, font_size):
        self.instruction_label = QLabel(text, self)
        self.instruction_label.setStyleSheet(f"color: {color}; font-size: {font_size}px;")
        self.instruction_label.move(x, y)
        
    def set_button(self, text, x, y, width, height, callback):
        self.start_button = HoverButton(text, self)  
        self.start_button.setGeometry(x, y, width, height)
        self.start_button.clicked.connect(callback)
        return self.start_button

    def on_start_button_clicked(self):
        self.delete_start_widgets()
        self.interface = NewInterface()
        self.deleteLater()
        self.interface.show() 

    def delete_start_widgets(self):
        self.start_button.deleteLater()
        self.instruction_label.deleteLater()
        





