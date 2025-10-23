import sys
sys.path.append('C:/Users/HP/Desktop/CvME/')
from PyQt5.QtWidgets import QApplication
from Mini_Projet.InterfaceBienvenue import ApplicationTraitementImages  #exporter classe

def main():
    app = QApplication(sys.argv)
    window = ApplicationTraitementImages()
    window.show()
    sys.exit(app.exec_())
    
    

if __name__ == "__main__":
    main()
