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
        # Set widget size to match window
        self.setFixedSize(600, 400)
        
        # Main frame with dark blue background
        self.setStyleSheet("""
            background-color: rgb(1, 27, 59);
            border-radius: 0px;
        """)
        
        base_path = get_base_path()
        
        # Background glow image (if exists) - created first so it's at the bottom layer
        # Use lower opacity to not interfere with text readability
        self.bg_glow = QtWidgets.QLabel(self)
        self.bg_glow.setGeometry(0, 0, 600, 400)
        self.bg_glow.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        bg_glow_path = os.path.join(base_path, "assets", "bg.png")
        if os.path.exists(bg_glow_path):
            pixmap = QtGui.QPixmap(bg_glow_path)
            # Create a painter to adjust opacity
            transparent_pixmap = QtGui.QPixmap(pixmap.size())
            transparent_pixmap.fill(QtCore.Qt.transparent)
            painter = QtGui.QPainter(transparent_pixmap)
            painter.setOpacity(0.4)  # 40% opacity for better text readability
            painter.drawPixmap(0, 0, pixmap)
            painter.end()
            self.bg_glow.setPixmap(transparent_pixmap)
            self.bg_glow.setScaledContents(True)
        
        # Phone glow image on the right (if exists) - second layer
        self.phone_glow = QtWidgets.QLabel(self)
        self.phone_glow.setGeometry(300, 0, 300, 400)
        self.phone_glow.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        phone_glow_path = os.path.join(base_path, "assets", "phone.png")
        if os.path.exists(phone_glow_path):
            pixmap = QtGui.QPixmap(phone_glow_path)
            self.phone_glow.setPixmap(pixmap)
            self.phone_glow.setScaledContents(True)
        
        # Logo (if exists) - top layer
        self.logo_label = QtWidgets.QLabel(self)
        self.logo_label.setGeometry(40, 50, 200, 70)
        self.logo_label.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        logo_path = os.path.join(base_path, "assets", "logo.png")
        if os.path.exists(logo_path):
            self.logo_label.setPixmap(QtGui.QPixmap(logo_path))
            self.logo_label.setScaledContents(True)
        
        # Welcome title - with text shadow for better readability
        self.title_label = QtWidgets.QLabel("Welcome to Activos A12+", self)
        self.title_label.setGeometry(40, 130, 520, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(20)
        font.setBold(True)
        font.setWeight(75)
        self.title_label.setFont(font)
        self.title_label.setStyleSheet("""
            background-color: rgba(255, 255, 255, 0);
            color: rgb(255, 255, 255);
        """)
        # Add text shadow effect
        shadow = QtWidgets.QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(3)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.title_label.setGraphicsEffect(shadow)
        
        # Welcome description - with text shadow for better readability
        self.desc_label = QtWidgets.QLabel(
            "Welcome to Activos! This tool will help you bypass iCloud on iPhone Xr - 16 Pro Max "
            "(iOS 18.7.2 and iOS 26.1). To get started, connect your device.",
            self
        )
        self.desc_label.setGeometry(40, 170, 520, 60)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        self.desc_label.setFont(font)
        self.desc_label.setStyleSheet("""
            background-color: rgba(255, 255, 255, 0);
            color: rgb(255, 255, 255);
        """)
        self.desc_label.setWordWrap(True)
        self.desc_label.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        # Add text shadow effect
        shadow = QtWidgets.QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(2)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.desc_label.setGraphicsEffect(shadow)
        
        # Status frame background
        self.status_frame = QtWidgets.QFrame(self)
        self.status_frame.setGeometry(40, 250, 300, 35)
        self.status_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 46);
            border-radius: 15px;
        """)
        
        # Status label
        self.status_label = QtWidgets.QLabel("⌛️ Searching for devices...", self)
        self.status_label.setGeometry(40, 250, 300, 35)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        self.status_label.setFont(font)
        self.status_label.setStyleSheet("""
            background-color: rgba(255, 255, 255, 0);
            color: rgb(255, 255, 255);
        """)
        self.status_label.setAlignment(QtCore.Qt.AlignCenter)
        self.status_label.setWordWrap(True)
        
        # Ensure all interactive/text elements are on top
        self.logo_label.raise_()
        self.title_label.raise_()
        self.desc_label.raise_()
        self.status_frame.raise_()
        self.status_label.raise_()
    
    def update_status(self, text):
        """Update the status label text."""
        self.status_label.setText(text)

