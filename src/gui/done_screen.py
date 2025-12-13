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
        # Set widget size to match window
        self.setFixedSize(600, 400)
        
        # Main frame with dark blue background
        self.setStyleSheet("""
            background-color: rgb(1, 27, 59);
            border-radius: 0px;
        """)
        
        base_path = get_base_path()
        
        # Phone image on the left (if exists)
        self.phone_image = QtWidgets.QLabel(self)
        self.phone_image.setGeometry(20, 30, 120, 300)
        self.phone_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        phone_path = os.path.join(base_path, "assets", "hello.png")
        if os.path.exists(phone_path):
            self.phone_image.setPixmap(QtGui.QPixmap(phone_path))
            self.phone_image.setScaledContents(True)
        
        # Logo in top right (if exists)
        self.logo_label = QtWidgets.QLabel(self)
        self.logo_label.setGeometry(450, 5, 140, 50)
        self.logo_label.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        logo_path = os.path.join(base_path, "assets", "logo.png")
        if os.path.exists(logo_path):
            self.logo_label.setPixmap(QtGui.QPixmap(logo_path))
            self.logo_label.setScaledContents(True)
        
        # Done title
        self.done_label = QtWidgets.QLabel("Done!", self)
        self.done_label.setGeometry(160, 50, 420, 40)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(24)
        self.done_label.setFont(font)
        self.done_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # Done message
        self.message_label = QtWidgets.QLabel(
            "Thank you for using Activos! Your device has been successfully activated! "
            "Please complete the initial setup as usual.\n\n"
            "If you encounter any issues, please run the bypass process again.",
            self
        )
        self.message_label.setGeometry(160, 100, 420, 120)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(12)
        self.message_label.setFont(font)
        self.message_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        self.message_label.setWordWrap(True)
        self.message_label.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        
        # Back button
        self.back_button = QtWidgets.QPushButton("◀️ Back to Home Page", self)
        self.back_button.setGeometry(160, 250, 420, 35)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(14)
        self.back_button.setFont(font)
        self.back_button.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.back_button.setStyleSheet("""
            background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, 
                stop:0 rgba(21, 151, 255, 255), stop:1 rgba(113, 163, 168, 255));
            color: rgb(255, 255, 255);
            border-radius: 15px;
        """)
        self.back_button.clicked.connect(lambda: self.stacked_widget.setCurrentWidget(self.intro_widget))
        
        # Cable image at bottom (if exists) - should be below phone
        self.cable_image = QtWidgets.QLabel(self)
        self.cable_image.setGeometry(20, 300, 120, 100)
        self.cable_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        cable_path = os.path.join(base_path, "assets", "cable.png")
        if os.path.exists(cable_path):
            self.cable_image.setPixmap(QtGui.QPixmap(cable_path))
            self.cable_image.setScaledContents(True)
        
        # Ensure proper z-order: phone above cable, text elements on top
        self.phone_image.raise_()
        self.logo_label.raise_()
        self.done_label.raise_()
        self.message_label.raise_()
        self.back_button.raise_()

