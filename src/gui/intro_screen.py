import os
from PyQt5 import QtWidgets, QtGui, QtCore
from utils.helpers import get_base_path


class IntroScreen(QtWidgets.QWidget):
    """Intro/welcome screen."""
    
    def __init__(self, stacked_widget, device_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.device_widget = device_widget
        self._build_ui()
    
    def _build_ui(self):
        self.setFixedSize(600, 400)
        self.setAutoFillBackground(True)
        
        base_path = get_base_path()
        
        self._setup_phone_image(base_path)
        self._setup_logo(base_path)
        self._setup_title()
        self._setup_description()
        self._setup_instruction_label()
        self._setup_status_label()
        self._setup_cable_image(base_path)
        self._setup_z_order()
    
    def paintEvent(self, event):
        """Override paintEvent to draw gradient background."""
        painter = QtGui.QPainter(self)
        gradient = QtGui.QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QtGui.QColor(13, 27, 42))  # Dark blue at top
        gradient.setColorAt(1, QtGui.QColor(25, 45, 65))  # Lighter blue at bottom
        painter.fillRect(self.rect(), gradient)
        super().paintEvent(event)
    
    def _setup_phone_image(self, base_path):
        """Setup phone image on the left."""
        self.phone_image = QtWidgets.QLabel(self)
        self.phone_image.setGeometry(20, 30, 132, 282)
        self.phone_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        
        phone_path = os.path.join(base_path, "assets", "hello.png")
        if os.path.exists(phone_path):
            self.phone_image.setPixmap(QtGui.QPixmap(phone_path))
            self.phone_image.setScaledContents(True)
    
    def _setup_logo(self, base_path):
        """Setup logo at top center."""
        self.logo_label = QtWidgets.QLabel(self)
        self.logo_label.setGeometry(280, 5, 180, 80)
        self.logo_label.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        self.logo_label.setAlignment(QtCore.Qt.AlignCenter)
        
        logo_path = os.path.join(base_path, "assets", "logo.png")
        if os.path.exists(logo_path):
            self.logo_label.setPixmap(QtGui.QPixmap(logo_path))
            self.logo_label.setScaledContents(True)
    
    def _setup_title(self):
        """Setup welcome title text."""
        self.title_label = QtWidgets.QLabel("Welcome to Activos A12+", self)
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Title width=400, so x = 385 - 200 = 185
        self.title_label.setGeometry(185, 130, 400, 30)
        
        font = QtGui.QFont("Arial", 20, QtGui.QFont.Bold)
        self.title_label.setFont(font)
        self.title_label.setStyleSheet("background-color: rgba(255, 255, 255, 0); color: rgb(255, 255, 255);")
        self.title_label.setAlignment(QtCore.Qt.AlignCenter)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(3)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.title_label.setGraphicsEffect(shadow)
    
    def _setup_description(self):
        """Setup description text."""
        self.desc_label = QtWidgets.QLabel(
            "This tool will help you bypass iCloud on iOS Version 26.2b1 or earlier.",
            self
        )
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Description width=400, so x = 385 - 200 = 185
        self.desc_label.setGeometry(185, 170, 400, 40)
        
        font = QtGui.QFont("Arial", 10, QtGui.QFont.Bold)
        self.desc_label.setFont(font)
        self.desc_label.setStyleSheet("background-color: rgba(255, 255, 255, 0); color: rgb(255, 255, 255);")
        self.desc_label.setWordWrap(True)
        self.desc_label.setAlignment(QtCore.Qt.AlignCenter | QtCore.Qt.AlignTop)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(2)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.desc_label.setGraphicsEffect(shadow)
    
    def _setup_instruction_label(self):
        """Setup instruction text."""
        self.instruction_label = QtWidgets.QLabel("To get started, connect your device.", self)
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Instruction width=400, so x = 385 - 200 = 185
        self.instruction_label.setGeometry(185, 215, 400, 25)
        
        font = QtGui.QFont("Arial", 10, QtGui.QFont.Bold)
        self.instruction_label.setFont(font)
        self.instruction_label.setStyleSheet("background-color: rgba(255, 255, 255, 0); color: rgb(255, 255, 255);")
        self.instruction_label.setAlignment(QtCore.Qt.AlignCenter)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(2)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.instruction_label.setGraphicsEffect(shadow)
    
    def _setup_status_label(self):
        """Setup status label with background."""
        self.status_label = QtWidgets.QLabel("Connect your device", self)
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Status width=300, so x = 385 - 150 = 235
        self.status_label.setGeometry(235, 250, 300, 35)
        
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.status_label.setFont(font)
        self.status_label.setStyleSheet("""
            QLabel {
                background-color: rgba(0, 0, 0, 150);
                color: rgb(255, 255, 255);
                border-radius: 15px;
                padding: 8px;
            }
        """)
        self.status_label.setAlignment(QtCore.Qt.AlignCenter)
        self.status_label.setWordWrap(True)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(3)
        shadow.setColor(QtGui.QColor(0, 0, 0, 255))
        shadow.setOffset(2, 2)
        self.status_label.setGraphicsEffect(shadow)
    
    def _setup_cable_image(self, base_path):
        """Setup cable image at bottom."""
        self.cable_image = QtWidgets.QLabel(self)
        self.cable_image.setGeometry(26, 286, 120, 100)
        self.cable_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        
        cable_path = os.path.join(base_path, "assets", "cable.png")
        if os.path.exists(cable_path):
            self.cable_image.setPixmap(QtGui.QPixmap(cable_path))
            self.cable_image.setScaledContents(True)
    
    def _setup_z_order(self):
        """Ensure proper z-order of elements."""
        self.phone_image.raise_()
        self.logo_label.raise_()
        self.title_label.raise_()
        self.desc_label.raise_()
        self.instruction_label.raise_()
        self.status_label.raise_()
    
    def update_status(self, text):
        """Update the status label text."""
        self.status_label.setText(text)

