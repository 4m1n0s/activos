import os
from PyQt5 import QtWidgets, QtGui, QtCore
from utils.helpers import get_base_path


class DoneScreen(QtWidgets.QWidget):
    """Done/completion screen."""
    
    def __init__(self, stacked_widget, intro_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.intro_widget = intro_widget
        self._build_ui()
    
    def _build_ui(self):
        self.setFixedSize(600, 400)
        self.setAutoFillBackground(True)
        
        base_path = get_base_path()
        
        self._setup_phone_image(base_path)
        self._setup_logo(base_path)
        self._setup_done_title()
        self._setup_message()
        self._setup_back_button()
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
        """Setup logo at top center of right part."""
        self.logo_label = QtWidgets.QLabel(self)
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Logo width=180, so x = 385 - 90 = 295
        self.logo_label.setGeometry(295, 5, 180, 80)
        self.logo_label.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        self.logo_label.setAlignment(QtCore.Qt.AlignCenter)
        
        logo_path = os.path.join(base_path, "assets", "logo.png")
        if os.path.exists(logo_path):
            self.logo_label.setPixmap(QtGui.QPixmap(logo_path))
            self.logo_label.setScaledContents(True)
    
    def _setup_done_title(self):
        """Setup done title."""
        self.done_label = QtWidgets.QLabel("Device Activated!", self)
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Title width=400, so x = 385 - 200 = 185
        self.done_label.setGeometry(185, 110, 400, 30)
        
        font = QtGui.QFont("Arial", 20, QtGui.QFont.Bold)
        self.done_label.setFont(font)
        self.done_label.setStyleSheet("background-color: rgba(255, 255, 255, 0); color: rgb(255, 255, 255);")
        self.done_label.setAlignment(QtCore.Qt.AlignCenter)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(3)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.done_label.setGraphicsEffect(shadow)
    
    def _setup_message(self):
        """Setup completion message."""
        self.message_label = QtWidgets.QLabel(
            "Your device has been successfully activated!",
            self
        )
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Message width=400, so x = 385 - 200 = 185
        self.message_label.setGeometry(185, 140, 400, 25)
        
        font = QtGui.QFont("Arial", 10, QtGui.QFont.Bold)
        self.message_label.setFont(font)
        self.message_label.setStyleSheet("background-color: rgba(255, 255, 255, 0); color: rgb(255, 255, 255);")
        self.message_label.setAlignment(QtCore.Qt.AlignCenter)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(2)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.message_label.setGraphicsEffect(shadow)

        # Additional instruction label
        self.instruction_label = QtWidgets.QLabel(
            "If you encounter any issues, please run the bypass process again.",
            self
        )
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Instruction width=400, so x = 385 - 200 = 185
        self.instruction_label.setGeometry(185, 190, 400, 25)
        
        font = QtGui.QFont("Arial", 10, QtGui.QFont.Bold)
        self.instruction_label.setFont(font)
        self.instruction_label.setStyleSheet("background-color: rgba(255, 255, 255, 0); color: rgb(255, 255, 255);")
        self.instruction_label.setAlignment(QtCore.Qt.AlignCenter)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(2)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.instruction_label.setGraphicsEffect(shadow)
    
    def _setup_back_button(self):
        """Setup back button."""
        self.back_button = QtWidgets.QPushButton("Back to Home Page", self)
        # Center in right part: phone ends at 152, right area starts at 170, width=430, center at 385
        # Button width=300, so x = 385 - 150 = 235 (matching status label width)
        self.back_button.setGeometry(235, 250, 300, 35)
        
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.back_button.setFont(font)
        self.back_button.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.back_button.setStyleSheet("""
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
        self.back_button.setGraphicsEffect(shadow)
        
        self.back_button.clicked.connect(lambda: self.stacked_widget.setCurrentWidget(self.intro_widget))
    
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
        self.done_label.raise_()
        self.message_label.raise_()
        self.instruction_label.raise_()
        self.back_button.raise_()
