from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QRadioButton, QWidget, QVBoxLayout, QHBoxLayout, QFrame,QFileDialog,QLineEdit,QMessageBox
from PyQt5.QtGui import QPixmap, QIcon,QImage
from PyQt5.QtCore import Qt,QSize
from PyQt5 import QtCore
import cv2
import numpy as np
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from PyQt5.QtGui import QCursor
from skimage import color, segmentation


class HoverButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setStyleSheet(
            "border:none; background-color:transparent; padding: 5px;"
        )  # Style de base sans bordure et fond transparent
        self.iconSizeNormal = QSize(70, 70)
        self.iconSizeHover = QSize(80, 80)
        self.setIconSize(self.iconSizeNormal)  # Taille de l'icône par défaut

    def enterEvent(self, event):
        self.setIconSize(self.iconSizeHover)  # Augmenter la taille de l'icône lors du survol
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setIconSize(self.iconSizeNormal)  # Rétablir la taille de l'icône lorsqu'il n'est pas survolé
        super().leaveEvent(event)
        
class CustomButton1(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setCursor(QCursor(Qt.PointingHandCursor))
        
class CustomButton(QPushButton):
    def __init__(self, text):
        super().__init__(text)
        self.setFixedSize(280, 50)  # Définir la taille du bouton
        self.setStyleSheet("""
            QPushButton {
                background-color: #A79277;  /* Couleur de fond */
                color: white;  /* Couleur du texte */
                border: 2px solid #A79277;  /* Bordure */
                border-radius: 10px;  /* Coins arrondis */
                font-size: 18px;  /* Taille de la police */
            }
            QPushButton:hover {
                background-color: #D1BB9E;  /* Couleur de fond au survol */
                border-color: #D1BB9E;  /* Couleur de la bordure au survol */
            }
        """)                

class NewInterface(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nouvelle Interface")
        self.resize_to_screen()
        self.set_background_image("./background1.jpg")
        self.setup_sidebar()
        self.add_frame() 
        self.add_greeting_frame()
        self.setup_layout()

    def setup_sidebar(self):
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedSize(320, 1000)
        self.sidebar.setStyleSheet("background-color: rgba(51, 51, 51, 150);")
        sidebar_layout = QVBoxLayout(self.sidebar)

        self.button1 = CustomButton("Editer")
        self.button1.clicked.connect(self.show_edit_options)
        
        self.button2 = CustomButton("Binariser")
        self.button2.clicked.connect(self.show_binarize_options)
        
        self.button3 = CustomButton("Histogramme d'image")
        self.button3.clicked.connect(self.show_hist_options)
        
        self.button4 = CustomButton("Filtrage d'image")
        self.button4.clicked.connect(self.show_filtre_options)
        
        self.button5 = CustomButton("Filtrage Féquentiel d'image")
        self.button5.clicked.connect(self.show_filtre_freq_options)
        
        self.button6 = CustomButton("Extraction des contours d'image")
        self.button6.clicked.connect(self.show_filtre_contours)
        
        self.button7 = CustomButton("Opérations morphologiques")
        self.button7.clicked.connect(self.show_operations_options)
        
        self.button8 = CustomButton("Segmentation")
        
        self.button9 = CustomButton("Détection des points d'intérêts")
        self.button9.clicked.connect(self.show_points_options)
        

        sidebar_layout.addWidget(self.button1)
        sidebar_layout.addWidget(self.button2)
        sidebar_layout.addWidget(self.button3)
        sidebar_layout.addWidget(self.button4)
        sidebar_layout.addWidget(self.button5)
        sidebar_layout.addWidget(self.button6)
        sidebar_layout.addWidget(self.button7)
        sidebar_layout.addWidget(self.button8)
        sidebar_layout.addWidget(self.button9)

    def add_frame(self):
        self.frame = QLabel(self)
        self.frame.setStyleSheet("background-color: rgba(213, 210, 210, 0);border:none;")
        self.frame.setFixedSize(1200, 800)
    
    def add_greeting_frame(self):
        self.greeting_frame = QFrame()
        self.greeting_frame.setStyleSheet("background-color: rgba(213, 210, 210,0); border:none;")
        self.greeting_frame.setFixedSize(250, 600)

        self.upload_button = HoverButton(self)
        self.upload_button.clicked.connect(self.import_photo)
        self.reset_button = HoverButton(self)
        self.reset_button.clicked.connect(self.reset_frame)

        self.upload_button.setIcon(QIcon("./upload.png"))
        self.reset_button.setIcon(QIcon("./reset.png"))

        self.upload_button.setGeometry(14,0, 80, 80)
        self.reset_button.setGeometry(20,0, 80, 80)

        
        self.save_button = CustomButton1("Save")
        self.save_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.save_button.clicked.connect(self.save_photo)
        self.save_button.hide()
        
        self.zoom_in_button = CustomButton1("Zoom In")
        self.zoom_in_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.zoom_in_button.clicked.connect(self.zoomIn)
        self.zoom_in_button.hide() 
        
        self.zoom_out_button = CustomButton1("Zoom Out")
        self.zoom_out_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.zoom_out_button.clicked.connect(self.zoomOut)
        self.zoom_out_button.hide() 
        
        self.negative_button = CustomButton1("Negative")
        self.negative_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.negative_button.clicked.connect(self.display_negative)
        self.negative_button.hide()
        
        self.rotate_button = CustomButton1("Rotate")
        self.rotate_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.rotate_button.clicked.connect(self.rotate)
        self.rotate_button.hide()
        
        self.angle_input = QLineEdit()
        self.angle_input.setPlaceholderText("Angle (en degrés)")
        self.angle_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                       QLineEdit:focus {border-color: #D1BB9E;} """)
        self.angle_input.hide()
        
        self.hist_button = CustomButton1("Histogramme")
        self.hist_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.hist_button.clicked.connect(self.histogramme)
        self.hist_button.hide()
        
        self.hist_etir_button = CustomButton1("Etirement")
        self.hist_etir_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.hist_etir_button.clicked.connect(self.etirement)
        self.hist_etir_button.hide()
        
        self.hist_egal_button = CustomButton1("Egalisation")
        self.hist_egal_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.hist_egal_button.clicked.connect(self.egalisation)
        self.hist_egal_button.hide()
        
        self.binMan_button = CustomButton1("Manuelle")
        self.binMan_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.binMan_button.clicked.connect(self.binarize)
        self.binMan_button.hide()
        
        self.seuil_input = QLineEdit()
        self.seuil_input.setPlaceholderText("Seuil ")
        self.seuil_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                       QLineEdit:focus {border-color: #D1BB9E;} """)
        self.seuil_input.hide()
                                       
        self.binOTSU_button = CustomButton1("OTSU")
        self.binOTSU_button.setStyleSheet("color: white;border:none;font-size:25px;")
        self.binOTSU_button.clicked.connect(self.otsu)
        self.binOTSU_button.hide()
        
        
        self.gaussien_button=CustomButton1("Gaussien")
        self.gaussien_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.gaussien_button.clicked.connect(self.gaussien)
        self.gaussien_button.hide()
        
        self.moyenneur_button=CustomButton1("Moyenneur")
        self.moyenneur_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.moyenneur_button.clicked.connect(self.moyenneur)
        self.moyenneur_button.hide()
        
        self.median_button=CustomButton1("Médian")
        self.median_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.median_button.clicked.connect(self.median)
        self.median_button.hide()
        
        self.kernel_input = QLineEdit()
        self.kernel_input.setPlaceholderText("(x,y)")
        self.kernel_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                      QLineEdit:focus {border-color: #D1BB9E;}""")
        self.kernel_input.hide()
        
        self.sigma_input = QLineEdit()
        self.sigma_input.setPlaceholderText("Sigma")
        self.sigma_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                       QLineEdit:focus {border-color: #D1BB9E;} """)
        self.sigma_input.hide()
       
        self.passHaut = QRadioButton("Passe Haut")
        self.passHaut.setStyleSheet("color: white")
        self.passBas = QRadioButton("Passe Bas ")
        self.passBas.setStyleSheet("color: white")
        self.passHaut.hide()
        self.passBas.hide()
        
        self.filtreGaussien_button=CustomButton1("Filtre Gaussien")
        self.filtreGaussien_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.filtreGaussien_button.clicked.connect(self.filtreGaussien)
        self.filtreGaussien_button.hide()
        
        self.filtreIdeal_button=CustomButton1("Idéal")
        self.filtreIdeal_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.filtreIdeal_button.clicked.connect(self.filtreIdeal)
        self.filtreIdeal_button.hide()
        
        self.filtreBW_button=CustomButton1("Filtre ButterWorth")
        self.filtreBW_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.filtreBW_button.clicked.connect(self.filtreBW)
        self.filtreBW_button.hide()
        
        self.dZero_input = QLineEdit()
        self.dZero_input.setPlaceholderText("D0")
        self.dZero_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                       QLineEdit:focus {border-color: #D1BB9E;} """)
        self.dZero_input.hide()
        
        self.rayon_input = QLineEdit()
        self.rayon_input.setPlaceholderText("Rayon")
        self.rayon_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                       QLineEdit:focus {border-color: #D1BB9E;} """)
        self.rayon_input.hide()
        
        self.N_input = QLineEdit()
        self.N_input.setPlaceholderText("N")
        self.N_input.setStyleSheet("""QLineEdit {border: 2px solid #A79277;border-radius: 10px;padding: 5px;font-size: 16px;color:white;font-size:20px;}

                                       QLineEdit:focus {border-color: #D1BB9E;} """)
        self.N_input.hide()


        self.erosion_button=CustomButton1("Erosion")
        self.erosion_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.erosion_button.clicked.connect(self.erosion)
        self.erosion_button.hide()
        
        self.dilatation_button=CustomButton1("Dilatation")
        self.dilatation_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.dilatation_button.clicked.connect(self.dilatation)
        self.dilatation_button.hide()
        
        self.ouverture_button=CustomButton1("Ouverture")
        self.ouverture_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.ouverture_button.clicked.connect(self.ouverture)
        self.ouverture_button.hide()
        
        self.fermeture_button=CustomButton1("Fermeture")
        self.fermeture_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.fermeture_button.clicked.connect(self.fermeture)
        self.fermeture_button.hide()
        
        self.filtre_morph_button=CustomButton1("Filtre Morphologique")
        self.filtre_morph_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.filtre_morph_button.clicked.connect(self.morphologique)
        self.filtre_morph_button.hide()
        
        self.robert_button=CustomButton1("Robert")
        self.robert_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.robert_button.clicked.connect(self.robert_filter)
        self.robert_button.hide()
        
        self.gradient_button = CustomButton1("Gradient")
        self.gradient_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.gradient_button.clicked.connect(self.gradient_filter)
        self.gradient_button.hide()

        self.laplacian_button = CustomButton1("Laplacian")
        self.laplacian_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.laplacian_button.clicked.connect(self.laplacian_filter)
        self.laplacian_button.hide()

        self.sobel_button = CustomButton1("Sobel")
        self.sobel_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.sobel_button.clicked.connect(self.sobel_filter)
        self.sobel_button.hide()
        
        
        
        self.Points_button = CustomButton1("Points")
        self.Points_button.setStyleSheet("color:white;border:none;font-size:25px;")
        self.Points_button.clicked.connect(self.Points_interets)
        self.Points_button.hide()
        
        
        
       
        self.layout = QVBoxLayout(self.greeting_frame)
        self.layout.addWidget(self.upload_button)
        self.layout.addWidget(self.reset_button)
        self.layout.addWidget(self.save_button)
        self.layout.addWidget(self.zoom_in_button)
        self.layout.addWidget(self.zoom_out_button)
        self.layout.addWidget(self.negative_button)
        self.layout.addWidget(self.rotate_button)
        self.layout.addWidget(self.angle_input)
        self.layout.addWidget(self.hist_button)
        self.layout.addWidget(self.hist_etir_button)
        self.layout.addWidget(self.hist_egal_button)
        self.layout.addWidget(self.binMan_button)
        self.layout.addWidget(self.binOTSU_button)
        self.layout.addWidget(self.seuil_input)
        self.layout.addWidget(self.gaussien_button)
        self.layout.addWidget(self.median_button)
        self.layout.addWidget(self.moyenneur_button)
        self.layout.addWidget(self.kernel_input)
        self.layout.addWidget(self.sigma_input)
        self.layout.addWidget(self.passBas)
        self.layout.addWidget(self.passHaut)
        self.layout.addWidget(self.filtreBW_button)
        self.layout.addWidget(self.filtreGaussien_button)
        self.layout.addWidget(self.filtreIdeal_button)
        self.layout.addWidget(self.dZero_input)
        self.layout.addWidget(self.rayon_input)
        self.layout.addWidget(self.N_input)
        self.layout.addWidget(self.erosion_button)
        self.layout.addWidget(self.dilatation_button)
        self.layout.addWidget(self.ouverture_button)
        self.layout.addWidget(self.fermeture_button)
        self.layout.addWidget(self.filtre_morph_button)
        self.layout.addWidget(self.robert_button)
        self.layout.addWidget(self.gradient_button)
        self.layout.addWidget(self.laplacian_button)
        self.layout.addWidget(self.sobel_button)
        self.layout.addWidget(self.Points_button)
        
        
        
    def setup_layout(self):
        main_layout = QHBoxLayout(self)
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.frame)
        self.add_greeting_frame() 
        main_layout.addWidget(self.greeting_frame)

        

    def resize_to_screen(self):
        screen_geometry = QApplication.primaryScreen().geometry()
        self.resize(screen_geometry.width(), screen_geometry.height())

    def set_background_image(self, image_path):
        pixmap = QPixmap(image_path).scaled(self.width(), self.height())
        background_label = QLabel(self)
        background_label.setPixmap(pixmap)
        background_label.setGeometry(0, 0, self.width(), self.height())
        
    def import_photo(self):
      file_dialog = QFileDialog(self)
      file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg *.tif)")
      file_dialog.setViewMode(QFileDialog.List)
      file_dialog.setFileMode(QFileDialog.ExistingFiles)
      if file_dialog.exec_():
        file_paths = file_dialog.selectedFiles()
        for file_path in file_paths:
            pixmap = QPixmap(file_path)
            image_cv = cv2.imread(file_path)
            pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image = pixmap.toImage()  
            self.frame.setPixmap(pixmap)
            self.frame.setAlignment(Qt.AlignCenter)
            self.initial_pixmap = pixmap 
            self.image_traitement = image_cv
            self.image_traitement1 = image_cv
            self.image_traitement2 = image_cv
    
    def reset_frame(self):
        if self.initial_pixmap is not None:
            self.frame.setPixmap(self.initial_pixmap)
            self.frame.setAlignment(Qt.AlignCenter)

    
    def save_photo(self):
      if not self.frame.pixmap():
          print("Aucune image à enregistrer.")
          return

      file_dialog = QFileDialog(self)
      file_dialog.setAcceptMode(QFileDialog.AcceptSave)
      file_dialog.setNameFilter("Images (*.png *.jpg *.jpeg *.tif)")
      if file_dialog.exec_():
        save_path = file_dialog.selectedFiles()[0]
        if save_path:
            pixmap = self.frame.pixmap().toImage() 
            if pixmap.save(save_path):
                QMessageBox.information(self, "Succès", f"Image enregistrée avec succès à l'emplacement :\n{save_path}")

    def zoomIn(self):
         if self.image_traitement is None:
            print("Aucune image à zoomer.")
            return

         pixmap = self.frame.pixmap()
         if pixmap is None:
            print("Aucune image à zoomer.")
            return

         current_size = pixmap.size()

         zoom_factor = 1.25  
         new_size = current_size * zoom_factor

         pixmap = pixmap.scaled(new_size, Qt.KeepAspectRatio)

         self.frame.setPixmap(pixmap)
         self.frame.setAlignment(Qt.AlignCenter)
         current_x = self.frame.x()
         current_y = self.frame.y()
         self.frame.setGeometry(current_x , current_y , pixmap.width(), pixmap.height())

    def zoomOut(self):
        if self.image_traitement is None:
           print("Aucune image à zoomer.")
           return

        pixmap = self.frame.pixmap()
        if pixmap is None:
           print("Aucune image à zoomer.")
           return

        current_size = pixmap.size()

        zoom_factor = 0.8 
        new_size = current_size * zoom_factor

        pixmap = pixmap.scaled(new_size, Qt.KeepAspectRatio)

        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        current_x = self.frame.x()
        current_y = self.frame.y()
        self.frame.setGeometry(current_x , current_y , pixmap.width(), pixmap.height())
    
    
    def display_negative(self):
        if self.image_traitement is None:
            print("Aucune image à afficher.")
            return

        image_gray = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        image_negative = 255 - image_gray

        q_image = QImage(image_negative.data, image_negative.shape[1], image_negative.shape[0], image_negative.strides[0], QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)

        self.frame.setPixmap(pixmap)
    
    
    def rotate(self):
        angle_text = self.angle_input.text().strip()  
        if angle_text == "":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un angle.")
            return
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        try:
            angle = float(angle_text)
            
            
            if self.image_traitement is not None:
                height, width = self.image_traitement.shape[:2]
                rotation_matrix = cv2.getRotationMatrix2D((width / 2, height / 2), angle, 1)
                rotated_image = cv2.warpAffine(self.image_traitement, rotation_matrix, (width, height))
                q_image = QImage(rotated_image.data, rotated_image.shape[1], rotated_image.shape[0], 
                                 rotated_image.strides[0], QImage.Format_RGB888).rgbSwapped()
                pixmap = QPixmap.fromImage(q_image)
                pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.frame.setPixmap(pixmap)
            else :
                QMessageBox.critical(self, "Erreur d'image'", "Vous devez importer une image.")
                return
            

        except ValueError:
            QMessageBox.critical(self, "Erreur de saisie", "L'angle doit être un nombre.")
            return

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur inattendue : {str(e)}")
            return


    def histogramme(self):
            if not hasattr(self, 'image_traitement'):
                QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
                return
            
            hist=self.calculer_histGray(self.image_traitement)
               
            plt.figure(figsize=(16, 14))
            plt.plot(hist, color='red')
            plt.xlabel("Intensité de pixel")
            plt.ylabel("Nombre de pixels") 
            plt.xlim([0, 256])
            plt.savefig("temp_plot.png", bbox_inches='tight') 
            plt.close()

            pixmap = QPixmap("temp_plot.png")

            self.frame.setPixmap(pixmap)
            self.frame.setAlignment(Qt.AlignCenter)

    
    def calculer_histGray(self,image):
         if(len(image.shape))>3:
             image_gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
         else:
             image_gris=image
         
         hist = np.zeros(256)

         for pixel in image_gris.flat:
             hist[int(pixel)] += 1
         
         return hist

    def etirement(self):
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) == 3:
            image_gris = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            image_gris = self.image_traitement  
        
        min_val, max_val = np.min(image_gris), np.max(image_gris)
        
        for i in range(image_gris.shape[0]):  
            for j in range(image_gris.shape[1]): 
                pixel_val = image_gris[i, j]
                new_val = (pixel_val - min_val) * 255 / (max_val - min_val)
                image_gris[i, j] = np.clip(new_val, 0, 255)
        
        height, width = image_gris.shape[:2]
        q_image = QImage(image_gris.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
    
    def egalisation(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) == 3:
            image_gray = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            image_gray = self.image_traitement
            
        image_array = np.array(image_gray)

        height, width = image_array.shape[:2]
         
        histoN = self.calculer_histGray(self.image_traitement) / (height*width)

        c = np.cumsum(histoN)

        image_eq = c[self.image_traitement.astype(np.uint8)] * 255

        image_eq = image_eq.astype(np.uint8)
        
        plt.figure(figsize=(16, 14))
        plt.imshow(image_eq, cmap='gray')
        plt.axis('off')  # Désactiver les axes
       
        plt.savefig("temp_plot.png", bbox_inches='tight')
        plt.close()
       
        pixmap = QPixmap("temp_plot.png")

        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
     
    def binarize(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        seuil=int(self.seuil_input.text()) 
        
        if seuil=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un seuil.")
            return
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
   
        thresholded_image = np.zeros_like(gray_image)

        for i in range(gray_image.shape[0]):
          for j in range(gray_image.shape[1]):
            if gray_image[i, j] > seuil:
               thresholded_image[i, j] = 255 
            else:
               thresholded_image[i, j] = 0   
        
        height, width = thresholded_image.shape[:2]
        q_image = QImage(thresholded_image.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
        return thresholded_image
    
    def otsu(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        hist = cv2.calcHist([gray_image], [0], None, [256], [0, 256])
        hist_norm = hist.ravel() / np.sum(hist)
        cum_sum = np.cumsum(hist_norm)
        mean_cum_sum = np.cumsum(np.arange(256) * hist_norm)
        mG = np.sum(np.arange(256) * hist_norm)
        max_sigma_B = 0.0
        optimal_seuil = 0
        for k in range(256):
          p1 = cum_sum[k]
          p2 = 1 - p1
          if p1 == 0 or p2 == 0:
            continue
          sigma_B = (mG * p1 - mean_cum_sum[k]) ** 2 / (p1 * p2)
          if sigma_B > max_sigma_B:
            max_sigma_B = sigma_B
            optimal_seuil = k
            
        _,image_seuillee = cv2.threshold(gray_image, optimal_seuil, 255, cv2.THRESH_BINARY)
        fimg_clipped = np.clip(image_seuillee, 0, 255).astype(np.uint8)
        
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
 
    
    def gaussien(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        sigma_text=self.sigma_input.text()
        
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        if sigma_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir une Sigma.")
            return
        
        kernel=eval(self.kernel_input.text())
        kernel = int(kernel[0])
        sigma=float(self.sigma_input.text())
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        noyau = np.zeros((kernel, kernel))
        centre = kernel // 2 + 1
        s = 0
        for i in range(1, kernel + 1):
          for j in range(1, kernel + 1):
            noyau[i-1, j-1] = np.exp(-((i - centre)**2 + (j - centre)**2) / (2 * sigma**2))
            s += noyau[i-1, j-1]
        noyau /= s 
        
        l, c = gray_image.shape[:2]
        img_bords = np.zeros((l + kernel - 1, c + kernel- 1))
        img_bords[kernel // 2: kernel // 2 + l, kernel // 2: kernel // 2 + c] = gray_image.astype(float)
        fimg = np.zeros((l, c))
        for i in range(l):
          for j in range(c):
            sous_matrice = img_bords[i: i +kernel, j: j + kernel]
            fimg[i, j] = np.sum(np.multiply(sous_matrice, noyau))
            
        fimg_clipped = np.clip(fimg, 0, 255).astype(np.uint8)
        
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
        
    def median(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        lignes, colonnes = gray_image.shape[:2]
        masque_lignes, masque_colonnes = int(kernel[0]), int(kernel[1])
    
        centre_lignes = masque_lignes // 2
        centre_colonnes = masque_colonnes // 2
    
        image_filtree = np.zeros_like(gray_image)
    
        for i in range(lignes):
             for j in range(colonnes):
                 voisinage = []
                 for m in range(masque_lignes):
                    for n in range(masque_colonnes):
                        img_i = i + m - centre_lignes
                        img_j = j + n - centre_colonnes
                        if 0 <= img_i < lignes and 0 <= img_j < colonnes:
                             voisinage.append(gray_image[img_i, img_j])
            
                 voisinage.sort()
                 mediane = voisinage[len(voisinage) // 2]
            
                 image_filtree[i, j] = mediane
    
        fimg_clipped = np.clip(image_filtree, 0, 255).astype(np.uint8)
        
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
    def moyenneur(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        lignes, colonnes = gray_image.shape[:2]
        masque_lignes, masque_colonnes = int(kernel[0]), int(kernel[1])
        
        masque = np.ones((masque_lignes, masque_colonnes))
        centre_lignes = masque_lignes // 2
        centre_colonnes = masque_colonnes // 2
    
        image_filtree = np.zeros_like(gray_image, dtype=np.float64)
    
        for i in range(lignes):
            for j in range(colonnes):
                sum_produits = 0.0
                for m in range(masque_lignes):
                    for n in range(masque_colonnes):
                        img_i = i + m - centre_lignes
                        img_j = j + n - centre_colonnes
                        if 0 <= img_i < lignes and 0 <= img_j < colonnes:
                             sum_produits += gray_image[img_i, img_j] * masque[m, n]
                image_filtree[i, j] = round(sum_produits / (masque_lignes * masque_colonnes))
                
    
        fimg_clipped = np.clip(image_filtree, 0, 255).astype(np.uint8)
        
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
    def filtreGaussien(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        d0_text=self.dZero_input.text()
        if d0_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir seuil D0.")
            return
        try:
         dZero=int(self.dZero_input.text())
         
         if dZero<=0:
             QMessageBox.critical(self, "Erreur de saisie", "Le D0 doit être un nombre positif non nul.")
             return
         
         if not self.passHaut.isChecked() and not self.passBas.isChecked():
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez cocher un type de filtre.")
            return
        
         if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
         else:
            gray_image = self.image_traitement
         fImaShiffted = np.fft.fftshift(np.fft.fft2(gray_image))

         if self.passHaut.isChecked():
            lignes, colonnes = gray_image.shape[:2]
            cl, cc = lignes // 2, colonnes // 2
    
            H = np.zeros((lignes, colonnes))
            for u in range(lignes):
                for v in range(colonnes):
                    D = np.sqrt((u - cl)**2 + (v - cc)**2)
                    H[u, v] = 1 - np.exp(-(D**2) / (2 * dZero**2))
                    
            fImaShiffted_filtre = fImaShiffted * H
            f_ishiffted = np.fft.ifftshift(fImaShiffted_filtre)
            f_image = np.abs(np.fft.ifft2(f_ishiffted))

            
         elif self.passBas.isChecked():
            lignes, colonnes = gray_image.shape
            cl, cc = lignes // 2, colonnes // 2
    
            H = np.zeros((lignes, colonnes))
            for u in range(lignes):
                for v in range(colonnes):
                    D = np.sqrt((u - cl)**2 + (v - cc)**2)
                    H[u, v] = np.exp(-(D**2) / (2 * dZero**2))
                    
            fImaShiffted_filtre = fImaShiffted * H
            f_ishiffted = np.fft.ifftshift(fImaShiffted_filtre)
            f_image = np.abs(np.fft.ifft2(f_ishiffted))

         plt.figure(figsize=(18, 16))            
         plt.imshow(f_image, cmap='gray')
         plt.title("Image filtrée (dZero={})".format(dZero))
         plt.colorbar()
         plt.savefig("temp_plot.png", bbox_inches='tight') 
         plt.close()

         pixmap = QPixmap("temp_plot.png")

         self.frame.setPixmap(pixmap)
         self.frame.setAlignment(Qt.AlignCenter)
         
        except ValueError:
            QMessageBox.critical(self, "Erreur de saisie", "L'angle doit être un nombre.")
            return
         
    def filtreIdeal(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        rayon_text=self.rayon_input.text()
        if rayon_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir seuil D0.")
            return
        try:
         rayon=float(self.rayon_input.text())
         
         if rayon<=0:
             QMessageBox.critical(self, "Erreur de saisie", "Le rayon doit être un nombre positif non nul.")
             return
         
         if not self.passHaut.isChecked() and not self.passBas.isChecked():
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez cocher un type de filtre.")
            return
          
         if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
         else:
            gray_image = self.image_traitement
        
         fImaShiffted = np.fft.fftshift(np.fft.fft2(gray_image))
        
         lignes, colonnes = gray_image.shape[:2]
         cl, cc = lignes // 2, colonnes // 2
         masque = np.ones((lignes, colonnes)) 
        
         if self.passHaut.isChecked():
            for i in range(lignes):
                for j in range(colonnes):
                    if  np.sqrt((i - cl)**2 + (j - cc)**2)<=rayon:
                        masque[i, j] = 0
            fImaShiffted_filtre = fImaShiffted * masque
            f_ishiffted = np.fft.ifftshift(fImaShiffted_filtre)
            f_image = np.abs(np.fft.ifft2(f_ishiffted))
                        
        
         if self.passBas.isChecked(): 
            for i in range(lignes):
                for j in range(colonnes):
                    if  np.sqrt((i - cl)**2 + (j - cc)**2)>rayon:
                        masque[i, j] = 0
                        
            fImaShiffted_filtre = fImaShiffted * masque
            f_ishiffted = np.fft.ifftshift(fImaShiffted_filtre)
            f_image = np.abs(np.fft.ifft2(f_ishiffted))
        
         plt.figure(figsize=(18, 16))            
         plt.imshow(f_image, cmap='gray')
         plt.title("Image filtrée (Rayon={})".format(rayon))
         plt.colorbar()
         plt.savefig("temp_plot.png", bbox_inches='tight') 
         plt.close()

         pixmap = QPixmap("temp_plot.png")

         self.frame.setPixmap(pixmap)
         self.frame.setAlignment(Qt.AlignCenter)
        except ValueError:
             QMessageBox.critical(self, "Erreur de saisie", "Le rayon doit être un nombre.")
             return
    
    def filtreBW(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        d0_text=self.dZero_input.text()
        if d0_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir seuil D0.")
            return
        
        N_text=self.N_input.text()
        if N_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir entier N.")
            return
        
        try:
         d0=float(self.dZero_input.text())
         n=int(self.N_input.text())
         
         if d0<=0:
             QMessageBox.critical(self, "Erreur de saisie", "Le D0 doit être un nombre positif non nul.")
             return
         
         if n<=0:
             QMessageBox.critical(self, "Erreur de saisie", "Le N doit être un nombre positif non nul.")
             return
         
         if not self.passHaut.isChecked() and not self.passBas.isChecked():
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez cocher un type de filtre.")
            return
        
         if len(self.image_traitement.shape) > 2:
           gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
         else:
           gray_image = self.image_traitement
         
         fImaShiffted = np.fft.fftshift(np.fft.fft2(gray_image))
           
         lignes, colonnes = gray_image.shape[:2]
         cl, cc = lignes // 2, colonnes // 2
         H = np.ones((lignes, colonnes)) 
         
         if self.passHaut.isChecked():
            H = np.zeros((lignes, colonnes))
            for u in range(lignes):
                for v in range(colonnes):
                    D = np.sqrt((u - cl)**2 + (v - cc)**2)
                    H[u, v] = 1/(1+(d0/D)**(2*n))
                    
            fImaShiffted_filtre = fImaShiffted * H
            f_ishiffted = np.fft.ifftshift(fImaShiffted_filtre)
            f_image = np.abs(np.fft.ifft2(f_ishiffted))
        
         elif self.passBas.isChecked():
           H = np.zeros((lignes, colonnes))
           for u in range(lignes):
               for v in range(colonnes):
                   D = np.sqrt((u - cl)**2 + (v - cc)**2)
                   H[u, v] = 1/(1+(D/d0)**(2*n))
                   
           fImaShiffted_filtre = fImaShiffted * H
           f_ishiffted = np.fft.ifftshift(fImaShiffted_filtre)
           f_image = np.abs(np.fft.ifft2(f_ishiffted))
          
         plt.figure(figsize=(18, 16))            
         plt.imshow(f_image, cmap='gray')
         plt.title("Image filtrée (dZero={})".format(d0))
         plt.colorbar()
         plt.savefig("temp_plot.png", bbox_inches='tight') 
         plt.close()
         pixmap = QPixmap("temp_plot.png")

         self.frame.setPixmap(pixmap)
         self.frame.setAlignment(Qt.AlignCenter)
         
            
        except ValueError:
             QMessageBox.critical(self, "Erreur de saisie", "Les champs doivent être des nombres.")
             return
            
    def erosion(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        if len(self.image_traitement1.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement1, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement1
        
        seuil = 127 
        _, image_binaire = cv2.threshold(gray_image, seuil, 1, cv2.THRESH_BINARY)
        
        height, width = image_binaire.shape[:2]
        kh, kw = int(kernel[0]), int(kernel[1])
        kernel_matrix = np.ones((kh, kw), dtype=np.uint8)
        hh, hw = kh // 2, kw // 2
        
        result = np.ones_like(image_binaire, dtype=np.uint8)
   
        for y in range(hh, height - hh):
           for x in range(hw, width - hw):
               match = True
               for ky in range(-hh, hh+1):
                   for kx in range(-hw, hw+1):
                       if image_binaire[y+ky, x+kx] != kernel_matrix[hh+ky, hw+kx]:
                           match = False
                           break
                   if not match:
                       break
               if match:
                   result[y, x] = 255
        
        fimg_clipped = np.clip(result, 0, 255).astype(np.uint8)

        
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)

        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
        return result
        
    def dilatation(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        
        if len(self.image_traitement1.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement1, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement1
        
        seuil = 127 
        _, image_binaire = cv2.threshold(gray_image, seuil, 1, cv2.THRESH_BINARY)
        
        kh, kw = int(kernel[0]), int(kernel[1])
        kernel_matrix = np.ones((kh, kw), dtype=np.uint8)
        result=cv2.dilate(image_binaire, kernel_matrix, iterations=1)
        
        plt.figure(figsize=(16, 14))            
        plt.imshow(result, cmap='gray')
        plt.title("Image dilatée (Kernel {}x{})".format(kh, kw))
        plt.colorbar()
        plt.savefig("temp_plot.png", bbox_inches='tight') 
        plt.show()
       
        pixmap = QPixmap("temp_plot.png")

        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
        return result

    def ouverture(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        kh, kw = int(kernel[0]), int(kernel[1])
        
        self.image_traitement1=self.erosion()
        opened_image=self.dilatation()
        
        self.image_traitement1=self.image_traitement
        
        plt.figure(figsize=(16, 14))            
        plt.imshow(opened_image, cmap='gray')
        plt.title("Image ouverte (Kernel {}x{})".format(kh, kw))
        plt.colorbar()
        plt.savefig("temp_plot.png", bbox_inches='tight') 
       
        pixmap = QPixmap("temp_plot.png")

        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
        return opened_image
        
    def fermeture(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        kh, kw = int(kernel[0]), int(kernel[1])
        
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kh, kh))
        
        closed_image = cv2.morphologyEx(self.image_traitement2, cv2.MORPH_CLOSE, kernel)
        
        plt.figure(figsize=(16, 14))            
        plt.imshow(closed_image, cmap='gray')
        plt.title("Image fermee (Kernel {}x{})".format(kh, kw))
        plt.colorbar()
        plt.savefig("temp_plot.png", bbox_inches='tight') 
       
        pixmap = QPixmap("temp_plot.png")

        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        return closed_image
        
    def morphologique(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        kernel_text=self.kernel_input.text()
        if kernel_text=="":
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez saisir un noyau.")
            return
        
        kernel=eval(self.kernel_input.text())
        kh, kw = int(kernel[0]), int(kernel[1])
        self.image_traitement2=self.ouverture()
        filtrage=self.fermeture()
            
        self.image_traitement2=self.image_traitement
        plt.figure(figsize=(16, 14))    
            
        plt.imshow(filtrage, cmap='gray')
        plt.title("Filtrage Morphologique (Kernel {}x{})".format(kh, kw))
        plt.colorbar()
        plt.savefig("temp_plot.png", bbox_inches='tight') 
           
        pixmap = QPixmap("temp_plot.png")
        
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
        
    def robert_filter(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        Kx = np.array([[1, 0], [0, -1]])
        Ky = np.array([[0, 1], [-1, 0]])

        rows, cols = gray_image.shape
        robert_magnitude = np.zeros((rows, cols))
        
        for i in range(0, rows-1):
          for j in range(0, cols-1):
            Gx = np.sum(np.multiply(Kx, gray_image[i:i+2, j:j+2]))
            Gy = np.sum(np.multiply(Ky, gray_image[i:i+2, j:j+2]))
            robert_magnitude[i, j] = np.sqrt(Gx**2 + Gy**2)
            
        fimg_clipped = np.clip(robert_magnitude, 0, 255).astype(np.uint8)
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)
        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
    
    def gradient_filter(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        Kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
        Ky = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
  
        rows, cols = gray_image.shape
        gradient_magnitude = np.zeros((rows, cols))
        for i in range(1, rows-1):
          for j in range(1, cols-1):
            Gx = np.sum(np.multiply(Kx, gray_image[i-1:i+2, j-1:j+2]))
            Gy = np.sum(np.multiply(Ky, gray_image[i-1:i+2, j-1:j+2]))
            gradient_magnitude[i, j] = np.sqrt(Gx**2 + Gy**2)
            
        fimg_clipped = np.clip(gradient_magnitude, 0, 255).astype(np.uint8)
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)
        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
    
    def sobel_filter(self):
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
    
    def laplacian_filter(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        K = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])

        rows, cols = gray_image.shape
        laplacian_edges = np.zeros((rows, cols))
        
        for i in range(1, rows-1):
          for j in range(1, cols-1):
            laplacian_edges[i, j] = np.sum(np.multiply(K, gray_image[i-1:i+2, j-1:j+2]))
        
        fimg_clipped = np.clip(laplacian_edges, 0, 255).astype(np.uint8)
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)
        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
    
    
    
    
    def Points_interets(self):
        
        if not hasattr(self, 'image_traitement'):
            QMessageBox.critical(self, "Erreur de saisie", "Veuillez importer une image.")
            return
        
        if len(self.image_traitement.shape) > 2:
            gray_image = cv2.cvtColor(self.image_traitement, cv2.COLOR_BGR2GRAY)
        else:
            gray_image = self.image_traitement
        
        laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)

        threshold = 0.1  
        keypoints = np.zeros_like(gray_image, dtype=np.uint8)
        keypoints[laplacian > threshold * laplacian.max()] = 255

        fimg_clipped = np.clip(keypoints, 0, 255).astype(np.uint8)
        height, width = fimg_clipped.shape[:2]
        q_image = QImage(fimg_clipped.data, width, height, width, QImage.Format_Grayscale8)
        pixmap = QPixmap.fromImage(q_image)
        pixmap = pixmap.scaled(self.frame.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.frame.setPixmap(pixmap)
        self.frame.setAlignment(Qt.AlignCenter)
    
    def show_edit_options(self):
        
        self.save_button.show()
        self.zoom_in_button.show()
        self.zoom_out_button.show()
        self.negative_button.show()
        self.rotate_button.show()
        self.angle_input.show()
        
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.kernel_input.hide()
        self.sigma_input.hide()
        self.passBas.hide()
        self.passHaut.hide()
        self.dZero_input.hide()
        self.filtreGaussien_button.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.Points_button.hide()
        self.repaint()
        
        
    def show_hist_options(self):
        
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.angle_input.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.kernel_input.hide()
        self.sigma_input.hide()
        self.passBas.hide()
        self.passHaut.hide()
        self.filtreGaussien_button.hide()
        self.dZero_input.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.hist_button.show()
        self.hist_etir_button.show()
        self.hist_egal_button.show()
        self.Points_button.hide()
        self.repaint()
        
    def show_binarize_options(self):
        self.binMan_button.show()
        self.seuil_input.show()
        self.binOTSU_button.show()
        
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.angle_input.hide()
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.kernel_input.hide()
        self.sigma_input.hide()
        self.passBas.hide()
        self.passHaut.hide()
        self.filtreGaussien_button.hide()
        self.dZero_input.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.Points_button.hide()
        self.repaint()
        
    def show_filtre_options(self):
        
        self.gaussien_button.show()
        self.moyenneur_button.show()
        self.median_button.show()
        self.kernel_input.show()
        self.sigma_input.show()
        
        
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.angle_input.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.passBas.hide()
        self.passHaut.hide()
        self.filtreGaussien_button.hide()
        self.dZero_input.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.Points_button.hide()
        self.repaint()
        
    def show_filtre_freq_options(self):
        
        self.passBas.show()
        self.passHaut.show()
        self.filtreGaussien_button.show()
        self.filtreIdeal_button.show()
        self.filtreBW_button.show()
        self.dZero_input.show()
        self.rayon_input.show()
        self.N_input.show()

        
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.kernel_input.hide()
        self.sigma_input.hide()
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.angle_input.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.Points_button.hide()
        self.repaint()
        
    def show_operations_options(self):
        
        self.erosion_button.show()
        self.dilatation_button.show()
        self.kernel_input.show()
        self.ouverture_button.show()
        self.fermeture_button.show()
        self.filtre_morph_button.show()

        self.passBas.hide()
        self.passHaut.hide()
        self.filtreGaussien_button.hide()
        self.dZero_input.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.sigma_input.hide()
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.angle_input.hide()
        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.Points_button.hide()
        self.repaint()
    
    def show_filtre_contours(self):
        
        self.robert_button.show()
        self.gradient_button.show()
        self.laplacian_button.show()
        self.sobel_button.show()
        
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.kernel_input.hide()
        self.passBas.hide()
        self.passHaut.hide()
        self.filtreGaussien_button.hide()
        self.dZero_input.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.sigma_input.hide()
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.angle_input.hide()
        self.Points_button.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.repaint()
    
        
    def show_points_options(self):
        
        self.Points_button.show()
        

        self.robert_button.hide()
        self.gradient_button.hide()
        self.laplacian_button.hide()
        self.sobel_button.hide()
        self.erosion_button.hide()
        self.dilatation_button.hide()
        self.ouverture_button.hide()
        self.fermeture_button.hide()
        self.filtre_morph_button.hide()
        self.kernel_input.hide()
        self.passBas.hide()
        self.passHaut.hide()
        self.filtreGaussien_button.hide()
        self.dZero_input.hide()
        self.filtreIdeal_button.hide()
        self.rayon_input.hide()
        self.filtreBW_button.hide()
        self.N_input.hide()
        self.gaussien_button.hide()
        self.moyenneur_button.hide()
        self.median_button.hide()
        self.sigma_input.hide()
        self.hist_button.hide()
        self.hist_etir_button.hide()
        self.hist_egal_button.hide()
        self.save_button.hide()
        self.zoom_in_button.hide()
        self.zoom_out_button.hide()
        self.negative_button.hide()
        self.rotate_button.hide()
        self.angle_input.hide()
        self.binMan_button.hide()
        self.seuil_input.hide()
        self.binOTSU_button.hide()
        self.repaint()
        
        


