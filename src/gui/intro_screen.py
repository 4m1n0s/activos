import os
from PyQt5 import QtWidgets, QtGui, QtCore
from utils.helpers import get_base_path


class IntroScreen(QtWidgets.QWidget):
    
    CABLE_ANIMATION_DURATION_MS = 2000
    CABLE_ANIMATION_OFFSET = 10
    
    def __init__(self, stacked_widget, device_screen):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.device_screen = device_screen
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
        self._setup_status_button()
        self._setup_cable_image(base_path)
        self._setup_z_order()
    
    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        gradient = QtGui.QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QtGui.QColor(13, 27, 42))
        gradient.setColorAt(1, QtGui.QColor(25, 45, 65))
        painter.fillRect(self.rect(), gradient)
        super().paintEvent(event)
    
    def _setup_phone_image(self, base_path):
        self.phone_image = QtWidgets.QLabel(self)
        self.phone_image.setGeometry(20, 30, 132, 282)
        self.phone_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        
        phone_path = os.path.join(base_path, "assets", "hello.png")
        if os.path.exists(phone_path):
            self.phone_image.setPixmap(QtGui.QPixmap(phone_path))
            self.phone_image.setScaledContents(True)
    
    def _setup_logo(self, base_path):
        self.logo_label = QtWidgets.QLabel(self)
        self.logo_label.setGeometry(295, 5, 180, 80)
        self.logo_label.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        self.logo_label.setAlignment(QtCore.Qt.AlignCenter)
        
        logo_path = os.path.join(base_path, "assets", "logo.png")
        if os.path.exists(logo_path):
            self.logo_label.setPixmap(QtGui.QPixmap(logo_path))
            self.logo_label.setScaledContents(True)
    
    def _setup_title(self):
        self.title_label = QtWidgets.QLabel("Welcome to Activos A12+", self)
        self.title_label.setGeometry(185, 120, 400, 30)
        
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
        self.desc_label = QtWidgets.QLabel(
            "This tool will help you bypass iCloud on iOS Version 26.2b1 or earlier.",
            self
        )
        self.desc_label.setGeometry(185, 140, 400, 40)
        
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
        self.instruction_label = QtWidgets.QLabel("To get started, connect your device.", self)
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
    
    def _setup_status_button(self):
        self.status_button = QtWidgets.QPushButton("Connect your device", self)
        self.status_button.setGeometry(235, 250, 300, 35)
        
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.status_button.setFont(font)
        self.status_button.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.status_button.setStyleSheet("""
            QPushButton {
                background-color: rgba(0, 0, 0, 150);
                color: rgb(255, 255, 255);
                border-radius: 15px;
                padding: 8px;
            }
            QPushButton:disabled {
                background-color: rgba(0, 0, 0, 100);
                color: rgba(255, 255, 255, 150);
            }
            QPushButton:hover:enabled {
                background-color: rgba(0, 0, 0, 200);
            }
        """)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(3)
        shadow.setColor(QtGui.QColor(0, 0, 0, 255))
        shadow.setOffset(2, 2)
        self.status_button.setGraphicsEffect(shadow)
        
        self.status_button.setEnabled(False)
        self.status_button.clicked.connect(self._on_status_clicked)
    
    def _on_status_clicked(self):
        if self.device_screen:
            self.stacked_widget.setCurrentWidget(self.device_screen)
    
    def _setup_cable_image(self, base_path):
        self.cable_image = QtWidgets.QLabel(self)
        self.cable_original_y = 296
        self.cable_image.setGeometry(26, self.cable_original_y, 120, 100)
        self.cable_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        
        cable_path = os.path.join(base_path, "assets", "cable.png")
        if os.path.exists(cable_path):
            self.cable_image.setPixmap(QtGui.QPixmap(cable_path))
            self.cable_image.setScaledContents(True)
        
        self.cable_animation = QtCore.QPropertyAnimation(self.cable_image, b"geometry")
        self.cable_animation.setDuration(self.CABLE_ANIMATION_DURATION_MS)
        self.cable_animation.setStartValue(
            QtCore.QRect(26, self.cable_original_y + self.CABLE_ANIMATION_OFFSET, 120, 100)
        )
        self.cable_animation.setEndValue(
            QtCore.QRect(26, self.cable_original_y - self.CABLE_ANIMATION_OFFSET, 120, 100)
        )
        self.cable_animation.setEasingCurve(QtCore.QEasingCurve.InOutSine)
        self.cable_animation.setLoopCount(-1)
        self.cable_animation.start()
    
    def _setup_z_order(self):
        self.phone_image.raise_()
        self.logo_label.raise_()
        self.title_label.raise_()
        self.desc_label.raise_()
        self.instruction_label.raise_()
        self.status_button.raise_()
    
    def update_status(self, status_text):
        is_connected = "Connected" in status_text or status_text.lower().startswith("connected")
        
        if is_connected:
            self.status_button.setText("Connected")
            self.status_button.setEnabled(True)
            if hasattr(self, 'cable_animation'):
                self.cable_animation.stop()
                self.cable_image.setGeometry(26, self.cable_original_y, 120, 100)
        else:
            self.status_button.setText("Connect your device")
            self.status_button.setEnabled(False)
            if hasattr(self, 'cable_animation') and self.cable_animation.state() != QtCore.QAbstractAnimation.Running:
                self.cable_animation.start()
