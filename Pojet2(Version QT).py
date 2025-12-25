import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QApplication, QMainWindow, QMessageBox, 
                           QVBoxLayout, QHBoxLayout, QWidget, QTabWidget, 
                           QGroupBox, QFormLayout, QGridLayout, QTextEdit,
                           QLineEdit, QSpinBox, QComboBox, QDoubleSpinBox,
                           QSlider, QLabel, QPushButton, QFrame, QSizePolicy)

class DiagnosticApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Créer l'interface directement sans .ui
        self.create_modern_ui()
        
        # Configurer l'interface
        self.setup_ui()
        
        # Connecter les signaux
        self.connect_signals()
        
    def create_modern_ui(self):
        """Créer une interface moderne et bien structurée"""
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # === EN-TÊTE ===
        header_frame = QFrame()
        header_frame.setMinimumHeight(60)
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        # Titre
        title_label = QLabel("🏥 DIAGNOSTIC MÉDICAL IA")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #2c3e50;
                padding: 10px;
            }
        """)
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        # Bouton aide
        self.help_button = QPushButton("❓ Aide")
        self.help_button.setFixedSize(100, 40)
        header_layout.addWidget(self.help_button)
        
        main_layout.addWidget(header_frame)
        
        # === ONGLETS PRINCIPAUX ===
        self.tabWidget = QTabWidget()
        self.tabWidget.setDocumentMode(True)
        main_layout.addWidget(self.tabWidget)
        
        # ===== ONGLET 1: ÉVALUATION =====
        evaluation_tab = QWidget()
        evaluation_layout = QVBoxLayout(evaluation_tab)
        evaluation_layout.setContentsMargins(15, 15, 15, 15)
        evaluation_layout.setSpacing(20)
        
        # === CONTENU PRINCIPAL EN GRID ===
        main_content = QWidget()
        content_layout = QHBoxLayout(main_content)
        content_layout.setSpacing(20)
        
        # === COLONNE GAUCHE: INFOS PATIENT ===
        left_column = QWidget()
        left_layout = QVBoxLayout(left_column)
        left_layout.setContentsMargins(0, 0, 0, 0)
        
        # Groupe Patient
        patient_group = QGroupBox("👤 INFORMATIONS PATIENT")
        patient_group.setMinimumWidth(350)
        patient_layout = QFormLayout(patient_group)
        patient_layout.setVerticalSpacing(12)
        patient_layout.setHorizontalSpacing(15)
        patient_layout.setLabelAlignment(Qt.AlignRight)
        
        # Champs patient avec température
        self.lineEdit_nom = QLineEdit()
        self.lineEdit_nom.setPlaceholderText("Entrez le nom complet")
        self.lineEdit_nom.setMinimumHeight(40)
        
        self.spinBox_age = QSpinBox()
        self.spinBox_age.setRange(0, 120)
        self.spinBox_age.setValue(30)
        self.spinBox_age.setMinimumHeight(40)
        self.spinBox_age.setSuffix(" ans")
        
        # Sexe : seulement Homme ou Femme
        self.comboBox_sexe = QComboBox()
        self.comboBox_sexe.addItems(["Homme", "Femme"])
        self.comboBox_sexe.setMinimumHeight(40)
        
        # Température
        self.doubleSpinBox_temperature = QDoubleSpinBox()
        self.doubleSpinBox_temperature.setRange(35.0, 42.0)
        self.doubleSpinBox_temperature.setValue(37.0)
        self.doubleSpinBox_temperature.setSuffix(" °C")
        self.doubleSpinBox_temperature.setDecimals(1)
        self.doubleSpinBox_temperature.setMinimumHeight(40)
        self.doubleSpinBox_temperature.setToolTip("Température corporelle mesurée")
        
        # Ajouter les champs avec labels
        patient_layout.addRow("Nom:", self.lineEdit_nom)
        patient_layout.addRow("Âge:", self.spinBox_age)
        patient_layout.addRow("Sexe:", self.comboBox_sexe)
        patient_layout.addRow("Température:", self.doubleSpinBox_temperature)
        
        left_layout.addWidget(patient_group)
        left_layout.addStretch()
        
        # === COLONNE DROITE: SYMPTÔMES ===
        right_column = QWidget()
        right_layout = QVBoxLayout(right_column)
        right_layout.setContentsMargins(0, 0, 0, 0)
        
        # Groupe Symptômes (SANS FIÈVRE)
        symptoms_group = QGroupBox("📊 ÉVALUATION DES SYMPTÔMES (0-10)")
        symptoms_layout = QVBoxLayout(symptoms_group)
        symptoms_layout.setSpacing(15)
        
        # Liste des symptômes avec icônes (FIÈVRE RETIRÉE)
        symptoms_data = [
            ("😴 Fatigue", "fatigue", "Niveau de fatigue générale"),
            ("💪 Courbatures", "courbatures", "Douleurs musculaires"),
            ("🗣️ Maux de gorge", "maux_gorge", "Irritation ou douleur à la gorge"),
            ("🤧 Toux", "toux", "Intensité et fréquence de la toux"),
            ("🤒 Frissons", "frissons", "Sensation de froid et frissons"),
            ("😫 Maux de tête", "maux_tete", "Céphalées et maux de tête")
        ]
        
        for icon_text, symptom_name, tooltip in symptoms_data:
            # Frame pour chaque symptôme
            symptom_frame = QFrame()
            symptom_frame.setFrameStyle(QFrame.Panel | QFrame.Raised)
            symptom_layout_frame = QHBoxLayout(symptom_frame)
            symptom_layout_frame.setContentsMargins(15, 10, 15, 10)
            
            # Label du symptôme
            label = QLabel(icon_text)
            label.setMinimumWidth(120)
            label.setStyleSheet("font-weight: bold; color: #2c3e50;")
            label.setToolTip(tooltip)
            
            # Slider
            slider = QSlider(Qt.Horizontal)
            slider.setObjectName(f"slider_{symptom_name}")
            slider.setRange(0, 10)
            slider.setMinimumWidth(250)
            slider.setMinimumHeight(30)
            slider.setToolTip(f"0 = absent, 10 = très intense")
            
            # Valeur
            value_label = QLabel("0")
            value_label.setObjectName(f"label_{symptom_name}_value")
            value_label.setAlignment(Qt.AlignCenter)
            value_label.setFixedSize(40, 30)
            value_label.setStyleSheet("""
                QLabel {
                    font-weight: bold;
                    font-size: 14px;
                    background-color: #f8f9fa;
                    border: 2px solid #dee2e6;
                    border-radius: 6px;
                    color: #495057;
                }
            """)
            value_label.setToolTip("Valeur actuelle")
            
            # Stocker les références
            setattr(self, f"slider_{symptom_name}", slider)
            setattr(self, f"label_{symptom_name}_value", value_label)
            
            symptom_layout_frame.addWidget(label)
            symptom_layout_frame.addWidget(slider)
            symptom_layout_frame.addWidget(value_label)
            
            symptoms_layout.addWidget(symptom_frame)
        
        right_layout.addWidget(symptoms_group)
        right_layout.addStretch()
        
        # Ajouter les colonnes au contenu principal
        content_layout.addWidget(left_column)
        content_layout.addWidget(right_column)
        
        evaluation_layout.addWidget(main_content)
        
        # === BOUTONS D'ACTION ===
        buttons_frame = QFrame()
        buttons_layout = QHBoxLayout(buttons_frame)
        buttons_layout.setContentsMargins(0, 10, 0, 0)
        
        # Bouton effacer
        self.clear_button = QPushButton("🗑️ Effacer tout")
        self.clear_button.setFixedSize(150, 45)
        
        # Bouton diagnostic
        self.diagnose_button = QPushButton("🔬 Lancer l'Analyse Médicale")
        self.diagnose_button.setFixedSize(250, 50)
        
        buttons_layout.addWidget(self.clear_button)
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.diagnose_button)
        
        evaluation_layout.addWidget(buttons_frame)
        
        # Ajouter l'onglet
        self.tabWidget.addTab(evaluation_tab, "📋 ÉVALUATION")
        
        # ===== ONGLET 2: RÉSULTATS =====
        results_tab = QWidget()
        results_layout = QVBoxLayout(results_tab)
        results_layout.setContentsMargins(20, 20, 20, 20)
        
        # Zone de résultats
        results_group = QGroupBox("📊 RÉSULTATS DU DIAGNOSTIC")
        results_group_layout = QVBoxLayout(results_group)
        
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setMinimumHeight(400)
        
        results_group_layout.addWidget(self.results_text)
        
        # Boutons d'action résultats - MISE EN RELIEF
        action_frame = QFrame()
        action_layout = QHBoxLayout(action_frame)
        action_layout.setContentsMargins(0, 20, 0, 0)
        action_layout.setSpacing(15)
        
        # Créer un cadre spécial pour les boutons d'export
        export_frame = QFrame()
        export_frame.setObjectName("exportFrame")
        export_frame.setFixedHeight(80)
        export_layout = QHBoxLayout(export_frame)
        export_layout.setContentsMargins(20, 15, 20, 15)
        
        # Boutons avec style amélioré et plus grands
        self.save_button = QPushButton("💾 SAUVEGARDER")
        self.save_button.setObjectName("saveButton")
        self.save_button.setFixedSize(180, 50)
        
        self.print_button = QPushButton("🖨️ IMPRIMER")
        self.print_button.setObjectName("printButton")
        self.print_button.setFixedSize(160, 50)
        
        self.copy_button = QPushButton("📋 COPIER")
        self.copy_button.setObjectName("copyButton")
        self.copy_button.setFixedSize(150, 50)
        
        export_layout.addStretch()
        export_layout.addWidget(self.save_button)
        export_layout.addWidget(self.print_button)
        export_layout.addWidget(self.copy_button)
        export_layout.addStretch()
        
        action_layout.addWidget(export_frame)
        results_group_layout.addWidget(action_frame)
        results_layout.addWidget(results_group)
        
        self.tabWidget.addTab(results_tab, "📈 RÉSULTATS")
        
        print("✅ Interface moderne créée avec succès !")
    
    def setup_ui(self):
        """Configurer l'interface avec un style moderne"""
        self.setWindowTitle("Diagnostic Médical IA - Système Expert")
        self.setMinimumSize(1000, 650)
        
        # Appliquer le style global
        self.setStyleSheet("""
            /* === FENÊTRE PRINCIPALE === */
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f8f9fa, stop:1 #e9ecef);
            }
            
            /* === GROUPES === */
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                color: #2c3e50;
                background-color: white;
                border: 2px solid #dee2e6;
                border-radius: 10px;
                padding-top: 15px;
                margin-top: 10px;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 15px 0 15px;
                color: #495057;
                font-weight: bold;
                font-size: 16px;
            }
            
            /* === BOUTONS PRINCIPAUX === */
            QPushButton {
                font-size: 14px;
                font-weight: 600;
                border-radius: 8px;
                border: none;
            }
            
            /* Bouton diagnostic */
            QPushButton[text="🔬 Lancer l'Analyse Médicale"] {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4e73df, stop:1 #224abe);
                color: white;
                font-size: 16px;
                padding: 12px 25px;
            }
            
            QPushButton[text="🔬 Lancer l'Analyse Médicale"]:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #224abe, stop:1 #1e3a8a);
            }
            
            /* Bouton effacer */
            QPushButton[text="🗑️ Effacer tout"] {
                background-color: #6c757d;
                color: white;
                padding: 10px 20px;
            }
            
            QPushButton[text="🗑️ Effacer tout"]:hover {
                background-color: #5a6268;
            }
            
            /* Bouton aide */
            QPushButton[text="❓ Aide"] {
                background-color: #17a2b8;
                color: white;
                padding: 8px 15px;
            }
            
            /* === BOUTONS D'EXPORT (MISE EN RELIEF) === */
            #exportFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f8f9fa, stop:1 #e9ecef);
                border: 2px solid #4e73df;
                border-radius: 12px;
                border-top: 3px solid #224abe;
                margin-top: 20px;
            }
            
            #saveButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #28a745, stop:1 #1e7e34);
                color: white;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #1c7430;
                border-radius: 8px;
                padding: 12px 20px;
            }
            
            #saveButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1e7e34, stop:1 #155724);
                border-color: #155724;
                box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3);
            }
            
            #saveButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #155724, stop:1 #0c3316);
            }
            
            #printButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #17a2b8, stop:1 #117a8b);
                color: white;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #117a8b;
                border-radius: 8px;
                padding: 12px 20px;
            }
            
            #printButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #117a8b, stop:1 #0d525c);
                border-color: #0d525c;
                box-shadow: 0 4px 12px rgba(23, 162, 184, 0.3);
            }
            
            #copyButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffc107, stop:1 #e0a800);
                color: #212529;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #d39e00;
                border-radius: 8px;
                padding: 12px 20px;
            }
            
            #copyButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #e0a800, stop:1 #c69500);
                border-color: #c69500;
                box-shadow: 0 4px 12px rgba(255, 193, 7, 0.3);
            }
            
            /* === CHAMPS DE SAISIE === */
            QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
                padding: 8px 12px;
                border: 2px solid #ced4da;
                border-radius: 6px;
                background-color: white;
                font-size: 14px;
                min-height: 35px;
            }
            
            QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
                border-color: #4e73df;
                background-color: #f8f9fa;
            }
            
            QLineEdit::placeholder {
                color: #6c757d;
                font-style: italic;
            }
            
            /* === SLIDERS === */
            QSlider::groove:horizontal {
                border: 1px solid #bbb;
                background: #dee2e6;
                height: 8px;
                border-radius: 4px;
            }
            
            QSlider::handle:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4e73df, stop:1 #224abe);
                border: 3px solid white;
                width: 20px;
                margin: -6px 0;
                border-radius: 10px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.2);
            }
            
            QSlider::sub-page:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1cc88a, stop:0.5 #f6c23e, stop:1 #e74a3b);
                border-radius: 4px;
            }
            
            /* === ONGLETS === */
            QTabWidget::pane {
                border: 2px solid #dee2e6;
                background-color: white;
                border-radius: 8px;
                margin: 5px;
            }
            
            QTabBar::tab {
                background-color: #f8f9fa;
                color: #495057;
                padding: 12px 25px;
                margin-right: 2px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                font-weight: 600;
                font-size: 14px;
                min-width: 150px;
            }
            
            QTabBar::tab:selected {
                background-color: white;
                color: #4e73df;
                border-bottom: 3px solid #4e73df;
            }
            
            QTabBar::tab:hover:!selected {
                background-color: #e9ecef;
            }
            
            /* === ZONE DE TEXTE === */
            QTextEdit {
                background-color: white;
                border: 2px solid #dee2e6;
                border-radius: 8px;
                padding: 15px;
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 13px;
                line-height: 1.5;
            }
            
            /* === FRAMES === */
            QFrame {
                background-color: transparent;
            }
        """)
    
    def connect_signals(self):
        """Connecter tous les signaux"""
        # Bouton diagnostic
        self.diagnose_button.clicked.connect(self.lancer_diagnostic)
        
        # Bouton effacer
        self.clear_button.clicked.connect(self.effacer_donnees)
        
        # Bouton aide
        self.help_button.clicked.connect(self.afficher_aide)
        
        # Boutons résultats avec feedback amélioré
        self.save_button.clicked.connect(self.sauvegarder_resultats)
        self.print_button.clicked.connect(self.imprimer_resultats)
        self.copy_button.clicked.connect(self.copier_resultats)
        
        # Connecter les sliders
        self.connect_sliders()
        
        print("✅ Tous les signaux connectés !")
    
    def connect_sliders(self):
        """Connecter les sliders à leurs labels"""
        sliders = [
            ('fatigue', 'slider_fatigue', 'label_fatigue_value'),
            ('courbatures', 'slider_courbatures', 'label_courbatures_value'),
            ('maux_gorge', 'slider_maux_gorge', 'label_maux_gorge_value'),
            ('toux', 'slider_toux', 'label_toux_value'),
            ('frissons', 'slider_frissons', 'label_frissons_value'),
            ('maux_tete', 'slider_maux_tete', 'label_maux_tete_value')
        ]
        
        for symptom_name, slider_name, label_name in sliders:
            if hasattr(self, slider_name) and hasattr(self, label_name):
                slider = getattr(self, slider_name)
                label = getattr(self, label_name)
                
                # Connecter la valeur
                slider.valueChanged.connect(
                    lambda value, lbl=label: lbl.setText(str(value))
                )
                
                # Mettre à jour la couleur
                slider.valueChanged.connect(
                    lambda value, lbl=label: self.update_slider_color(value, lbl)
                )
    
    def update_slider_color(self, value, label):
        """Mettre à jour la couleur selon la valeur"""
        if value >= 8:
            color = "#e74a3b"
        elif value >= 5:
            color = "#f6c23e"
        else:
            color = "#1cc88a"
        
        label.setStyleSheet(f"""
            QLabel {{
                font-weight: bold;
                font-size: 14px;
                color: {color};
                background-color: #f8f9fa;
                border: 2px solid {color};
                border-radius: 6px;
                padding: 2px;
            }}
        """)
    
    def effacer_donnees(self):
        """Effacer toutes les données"""
        # Confirmation
        reply = QMessageBox.question(
            self, 'Confirmation',
            'Voulez-vous vraiment effacer toutes les données ?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            # Réinitialiser les champs
            self.lineEdit_nom.clear()
            self.spinBox_age.setValue(30)
            self.comboBox_sexe.setCurrentIndex(0)
            self.doubleSpinBox_temperature.setValue(37.0)
            
            # Réinitialiser les sliders
            sliders = [
                'slider_fatigue', 'slider_courbatures', 'slider_maux_gorge',
                'slider_toux', 'slider_frissons', 'slider_maux_tete'
            ]
            
            for slider_name in sliders:
                if hasattr(self, slider_name):
                    slider = getattr(self, slider_name)
                    slider.setValue(0)
            
            # Effacer les résultats
            self.results_text.clear()
            
            # Message de confirmation
            QMessageBox.information(self, "Succès", "Toutes les données ont été effacées.")
    
    def afficher_aide(self):
        """Afficher l'aide"""
        help_text = """
        <h3>🆘 Aide - Système de Diagnostic Médical</h3>
        
        <b>🎯 Comment utiliser :</b>
        <ol>
        <li>Remplissez les informations du patient dans la colonne de gauche</li>
        <li>Ajustez les curseurs pour chaque symptôme (0 = absent, 10 = très intense)</li>
        <li>Cliquez sur "Lancer l'Analyse Médicale"</li>
        <li>Consultez les résultats dans l'onglet "RÉSULTATS"</li>
        <li>Utilisez les boutons SAUVEGARDER/IMPRIMER/COPIER pour exporter les résultats</li>
        </ol>
        
        <b>📊 Échelle des symptômes :</b>
        <ul>
        <li><span style='color: #1cc88a'>0-4 : Léger</span></li>
        <li><span style='color: #f6c23e'>5-7 : Modéré</span></li>
        <li><span style='color: #e74a3b'>8-10 : Sévère</span></li>
        </ul>
        
        <b>🌡️ Température :</b>
        <ul>
        <li>Normale : 36.5°C - 37.5°C</li>
        <li>Fièvre légère : 37.6°C - 38.0°C</li>
        <li>Fièvre modérée : 38.1°C - 39.0°C</li>
        <li>Fièvre élevée : > 39.0°C</li>
        </ul>
        
        <b>🔧 Fonctionnalités d'export :</b>
        <ul>
        <li><b>💾 SAUVEGARDER</b> : Enregistre les résultats en format PDF</li>
        <li><b>🖨️ IMPRIMER</b> : Imprime directement les résultats</li>
        <li><b>📋 COPIER</b> : Copie les résultats dans le presse-papier</li>
        </ul>
        
        <b>⚠️ AVERTISSEMENT IMPORTANT :</b>
        <p>Ce système fournit une évaluation préliminaire uniquement.<br>
        Il ne remplace PAS une consultation médicale professionnelle.<br>
        En cas de symptômes graves, contactez immédiatement un médecin.</p>
        
        <b>📞 Urgences : 15 (SAMU) ou 112</b>
        """
        
        QMessageBox.information(self, "Aide", help_text)
    
    def sauvegarder_resultats(self):
        """Sauvegarder les résultats - version améliorée avec feedback"""
        self.save_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #155724, stop:1 #0c3316);
                color: white;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #0c3316;
                border-radius: 8px;
                padding: 12px 20px;
            }
        """)
        
        # Simuler un chargement
        self.save_button.setText("💾 ENREGISTREMENT...")
        QtWidgets.QApplication.processEvents()
        
        # Sauvegarder le contenu dans un fichier texte
        try:
            from datetime import datetime
            nom_patient = self.lineEdit_nom.text() or "Patient"
            date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"diagnostic_{nom_patient}_{date_str}.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.results_text.toPlainText())
            
            QMessageBox.information(self, "Succès", 
                                  f"Résultats sauvegardés avec succès dans:\n{filename}")
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de la sauvegarde:\n{str(e)}")
        
        # Restaurer le bouton
        self.save_button.setText("💾 SAUVEGARDER")
        self.save_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #28a745, stop:1 #1e7e34);
                color: white;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #1c7430;
                border-radius: 8px;
                padding: 12px 20px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1e7e34, stop:1 #155724);
                border-color: #155724;
                box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3);
            }
        """)
    
    def imprimer_resultats(self):
        """Imprimer les résultats - version améliorée avec feedback"""
        self.print_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0d525c, stop:1 #09333b);
                color: white;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #09333b;
                border-radius: 8px;
                padding: 12px 20px;
            }
        """)
        
        # Simuler un chargement
        self.print_button.setText("🖨️ IMPRESSION...")
        QtWidgets.QApplication.processEvents()
        
        try:
            # Simuler l'impression
            QMessageBox.information(self, "Impression", 
                                  "Fonctionnalité d'impression en développement.\n"
                                  "Pour l'instant, utilisez:\n"
                                  "1. Ctrl+P dans la fenêtre de résultats\n"
                                  "2. Ou sauvegardez et imprimez le fichier")
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de l'impression:\n{str(e)}")
        
        # Restaurer le bouton
        self.print_button.setText("🖨️ IMPRIMER")
        self.print_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #17a2b8, stop:1 #117a8b);
                color: white;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #117a8b;
                border-radius: 8px;
                padding: 12px 20px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #117a8b, stop:1 #0d525c);
                border-color: #0d525c;
                box-shadow: 0 4px 12px rgba(23, 162, 184, 0.3);
            }
        """)
    
    def copier_resultats(self):
        """Copier les résultats avec feedback visuel"""
        self.copy_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #c69500, stop:1 #a07800);
                color: #212529;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #a07800;
                border-radius: 8px;
                padding: 12px 20px;
            }
        """)
        
        # Simuler un chargement
        self.copy_button.setText("📋 COPIE...")
        QtWidgets.QApplication.processEvents()
        
        # Copier le texte brut
        clipboard = QApplication.clipboard()
        plain_text = self.results_text.toPlainText()
        
        if plain_text.strip():
            clipboard.setText(plain_text)
            QMessageBox.information(self, "Succès", 
                                  "✅ Résultats copiés dans le presse-papier !\n"
                                  "Vous pouvez maintenant les coller (Ctrl+V) dans n'importe quelle application.")
        else:
            QMessageBox.warning(self, "Attention", 
                              "Aucun résultat à copier.\n"
                              "Veuillez d'abord lancer un diagnostic.")
        
        # Restaurer le bouton
        self.copy_button.setText("📋 COPIER")
        self.copy_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffc107, stop:1 #e0a800);
                color: #212529;
                font-size: 15px;
                font-weight: bold;
                border: 2px solid #d39e00;
                border-radius: 8px;
                padding: 12px 20px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #e0a800, stop:1 #c69500);
                border-color: #c69500;
                box-shadow: 0 4px 12px rgba(255, 193, 7, 0.3);
            }
        """)
    
    def collecter_symptomes(self):
        """Collecter tous les symptômes"""
        try:
            symptomes = {
                'nom': self.lineEdit_nom.text() or "Non spécifié",
                'age': self.spinBox_age.value(),
                'sexe': self.comboBox_sexe.currentText(),
                'temperature': self.doubleSpinBox_temperature.value(),
                'fatigue': self.slider_fatigue.value(),
                'courbatures': self.slider_courbatures.value(),
                'maux_gorge': self.slider_maux_gorge.value(),
                'toux': self.slider_toux.value(),
                'frissons': self.slider_frissons.value(),
                'maux_tete': self.slider_maux_tete.value()
            }
            return symptomes
        except Exception as e:
            print(f"Erreur: {e}")
            return {}
    
    def calculer_diagnostic(self, symptomes):
        """Calculer le diagnostic - version sans fièvre comme symptôme"""
        try:
            score = 0
            
            # Symptômes subjectifs
            score += symptomes.get('fatigue', 0) * 1.5
            score += symptomes.get('courbatures', 0) * 1.5
            score += symptomes.get('maux_gorge', 0)
            score += symptomes.get('toux', 0)
            score += symptomes.get('frissons', 0) * 1.2
            score += symptomes.get('maux_tete', 0) * 1.2
            
            # Température (remplace l'ancien slider fièvre)
            temp = symptomes.get('temperature', 37)
            if temp > 39.0:  # Fièvre élevée
                score += 15
            elif temp > 38.5:  # Fièvre modérée à élevée
                score += 10
            elif temp > 38.0:  # Fièvre légère
                score += 6
            elif temp > 37.5:  # Température subfébrile
                score += 3
            
            # Ajuster pour âge (les personnes âgées et jeunes enfants sont plus vulnérables)
            age = symptomes.get('age', 30)
            if age < 5 or age > 65:
                score += 5
            
            # Déterminer le diagnostic
            max_score = 50
            score_percentage = (score / max_score) * 100
            
            if score_percentage >= 70:
                return "GRIPPE", min(95, score_percentage), score
            elif score_percentage >= 50:
                return "RHUME SÉVÈRE", min(85, score_percentage), score
            elif score_percentage >= 30:
                return "INFECTION BÉNIGNE", min(70, score_percentage), score
            else:
                return "ÉTAT NORMAL", max(20, 100 - score_percentage), score
                
        except Exception as e:
            print(f"❌ Erreur calcul diagnostic: {e}")
            return "ERREUR", 0, 0
    
    def generer_recommandations(self, diagnostic, symptomes):
        """Générer des recommandations basées sur le diagnostic et les symptômes"""
        temp = symptomes.get('temperature', 37)
        
        recommandations_base = {
            "GRIPPE": [
                "💤 Repos complet au lit pendant plusieurs jours",
                "💧 Hydratation abondante (eau, bouillons, tisanes)",
                "🌡️ Paracétamol pour la fièvre et les douleurs",
                "🏥 Consultation médicale recommandée",
                "🚫 Éviter tout contact pour limiter la contagion",
                "🍲 Alimentation légère et nutritive"
            ],
            "RHUME SÉVÈRE": [
                "😴 Repos et sommeil suffisant",
                "💧 Boissons chaudes (thé au miel, bouillon)",
                "💊 Médicaments en vente libre pour les symptômes",
                "🍯 Miel pour apaiser la gorge irritée",
                "🌬️ Humidificateur d'air si nécessaire",
                "👨‍⚕️ Consultation si les symptômes persistent"
            ],
            "INFECTION BÉNIGNE": [
                "⚖️ Repos modéré",
                "💧 Bonne hydratation",
                "🥗 Alimentation équilibrée",
                "👀 Surveiller l'évolution des symptômes",
                "🌡️ Prendre la température régulièrement"
            ],
            "ÉTAT NORMAL": [
                "✅ Continuer les activités normales",
                "🥗 Alimentation équilibrée",
                "💪 Activité physique régulière",
                "😊 Maintenir une bonne hygiène de vie",
                "🩺 Contrôle médical annuel recommandé"
            ]
        }
        
        recommandations = recommandations_base.get(diagnostic, [
            "Consulter un professionnel de santé pour un avis médical"
        ])
        
        # Ajouter des recommandations spécifiques selon la température
        if temp > 39.0:
            recommandations.insert(0, "🚨 FIÈVRE ÉLEVÉE - Surveiller attentivement")
            recommandations.append("🌡️ Prendre la température toutes les 2 heures")
        elif temp > 38.5:
            recommandations.insert(0, "⚠️ Fièvre modérée - Antipyrétique recommandé")
        
        return recommandations
    
    def creer_barres_progression_html(self, symptomes):
        """Créer des barres de progression en HTML"""
        barres = ""
        symptomes_liste = [
            ('Fatigue', symptomes.get('fatigue', 0)),
            ('Courbatures', symptomes.get('courbatures', 0)),
            ('Maux gorge', symptomes.get('maux_gorge', 0)),
            ('Toux', symptomes.get('toux', 0)),
            ('Frissons', symptomes.get('frissons', 0)),
            ('Maux tête', symptomes.get('maux_tete', 0))
        ]
        
        for nom, valeur in symptomes_liste:
            pourcentage = (valeur / 10) * 100
            if valeur >= 8:
                couleur = "#e74a3b"
            elif valeur >= 5:
                couleur = "#f6c23e"
            else:
                couleur = "#1cc88a"
            
            barres += f"""
            <div style='margin: 8px 0;'>
                <div style='display: flex; justify-content: space-between;'>
                    <span style='font-weight: bold; color: #495057; min-width: 100px;'>{nom}:</span>
                    <span style='color: {couleur}; font-weight: bold;'>{valeur}/10</span>
                </div>
                <div style='background-color: #dee2e6; border-radius: 4px; height: 12px; margin: 3px 0;'>
                    <div style='background-color: {couleur}; width: {pourcentage}%; height: 100%; border-radius: 4px;'></div>
                </div>
            </div>
            """
        
        return barres
    
    def lancer_diagnostic(self):
        """Lancer le diagnostic"""
        try:
            symptomes = self.collecter_symptomes()
            if not symptomes:
                QMessageBox.warning(self, "Erreur", "Veuillez remplir les informations.")
                return
            
            diagnostic, probabilite, score = self.calculer_diagnostic(symptomes)
            recommandations = self.generer_recommandations(diagnostic, symptomes)
            barres_progression = self.creer_barres_progression_html(symptomes)
            
            # Couleurs selon le diagnostic
            couleurs_diagnostic = {
                "GRIPPE": "#e74a3b",
                "RHUME SÉVÈRE": "#f6c23e",
                "INFECTION BÉNIGNE": "#4e73df",
                "ÉTAT NORMAL": "#1cc88a"
            }
            
            couleur = couleurs_diagnostic.get(diagnostic, "#6c757d")
            
            # Évaluation de la température
            temp = symptomes.get('temperature', 37)
            eval_temp = ""
            if temp > 39.0:
                eval_temp = "🚨 <span style='color: #e74a3b;'>Fièvre élevée</span>"
            elif temp > 38.5:
                eval_temp = "⚠️ <span style='color: #f6c23e;'>Fièvre modérée</span>"
            elif temp > 38.0:
                eval_temp = "🌡️ <span style='color: #f6c23e;'>Fièvre légère</span>"
            elif temp > 37.5:
                eval_temp = "🤒 <span style='color: #4e73df;'>Température subfébrile</span>"
            else:
                eval_temp = "✅ <span style='color: #1cc88a;'>Température normale</span>"
            
            # Générer le résultat HTML
            resultat = f"""
            <div style='font-family: Segoe UI, Arial, sans-serif;'>
                <h2 style='color: #2c3e50; text-align: center; border-bottom: 2px solid #4e73df; padding-bottom: 10px;'>
                    🏥 RÉSULTAT DU DIAGNOSTIC MÉDICAL
                </h2>
                
                <div style='background-color: #f8f9fa; padding: 15px; border-radius: 8px; margin: 15px 0;'>
                    <h3 style='color: #495057;'>📋 INFORMATIONS PATIENT</h3>
                    <p><b>Nom:</b> {symptomes['nom']}</p>
                    <p><b>Âge:</b> {symptomes['age']} ans</p>
                    <p><b>Sexe:</b> {symptomes['sexe']}</p>
                    <p><b>Température:</b> {symptomes['temperature']} °C - {eval_temp}</p>
                </div>
                
                <div style='background-color: #fff3cd; padding: 15px; border-radius: 8px; margin: 15px 0; border-left: 4px solid {couleur};'>
                    <h3 style='color: #856404;'>🔬 DIAGNOSTIC</h3>
                    <p><b>Diagnostic:</b> <span style='color: {couleur}; font-weight: bold; font-size: 16px;'>{diagnostic}</span></p>
                    <p><b>Probabilité:</b> <span style='color: #1cc88a; font-weight: bold;'>{probabilite:.1f}%</span></p>
                    <p><b>Score symptômes:</b> {score:.1f}/50</p>
                </div>
                
                <div style='background-color: #e8f4fd; padding: 15px; border-radius: 8px; margin: 15px 0;'>
                    <h3 style='color: #224abe;'>📊 ANALYSE DES SYMPTÔMES</h3>
                    {barres_progression}
                </div>
                
                <div style='background-color: #d4edda; padding: 15px; border-radius: 8px; margin: 15px 0;'>
                    <h3 style='color: #155724;'>💡 RECOMMANDATIONS</h3>
            """
            
            for i, reco in enumerate(recommandations, 1):
                resultat += f"<p style='margin: 5px 0; padding: 5px; background-color: rgba(255,255,255,0.5); border-radius: 4px;'>{i}. {reco}</p>"
            
            resultat += """
                </div>
                
                <div style='background-color: #f8d7da; padding: 10px; border-radius: 6px; margin: 20px 0; border: 1px solid #f5c6cb;'>
                    <p style='color: #721c24; font-size: 12px; text-align: center;'>
                        ⚠️ <b>ATTENTION:</b> Ce diagnostic est fourni à titre informatif uniquement.<br>
                        Il ne remplace pas une consultation médicale professionnelle.<br>
                        En cas de symptômes graves ou de fièvre élevée (>39°C), consultez immédiatement un médecin.
                    </p>
                </div>
                
                <div style='background-color: #e8f4fd; padding: 10px; border-radius: 6px; margin: 20px 0; border: 2px solid #4e73df; text-align: center;'>
                    <p style='color: #224abe; font-size: 14px; font-weight: bold;'>
                        💾 <b>EXPORT DES RÉSULTATS DISPONIBLE</b> - Utilisez les boutons ci-dessous
                    </p>
                </div>
            </div>
            """
            
            self.results_text.setHtml(resultat)
            self.tabWidget.setCurrentIndex(1)
            
            QMessageBox.information(self, "Diagnostic terminé", 
                                  f"Diagnostic: {diagnostic}\nProbabilité: {probabilite:.1f}%")
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors du diagnostic: {str(e)}")

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Police par défaut
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = DiagnosticApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()