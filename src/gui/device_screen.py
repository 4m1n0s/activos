import os
import webbrowser
from utils.helpers import base_path
from PyQt5 import QtWidgets, QtGui, QtCore
from services.activator import Activator


class DeviceScreen(QtWidgets.QWidget):
    PURCHASE_URL = "https://example.com/purchase"
    PROGRESS_WIDTH_MULTIPLIER = 4.2
    NAVIGATION_DELAY_MS = 500
    
    def __init__(self, stacked_widget, done_screen=None, watcher=None):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.done_screen = done_screen
        self.watcher = watcher
        self.device_info = {}
        self.activator = Activator()
        self._build_ui()
    
    def _build_ui(self):
        self.setFixedSize(600, 400)
        self.setAutoFillBackground(True)
        
        base_path_value = base_path()
        
        self._setup_phone_image(base_path_value)
        self._setup_logo(base_path_value)
        self._setup_device_name_label()
        self._setup_support_badge()
        self._setup_info_fields()
        self._setup_activate_button()
        self._setup_progress_bar()
        self._setup_cable_image(base_path_value)
        self._setup_z_order()
    
    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        gradient = QtGui.QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QtGui.QColor(13, 27, 42))
        gradient.setColorAt(1, QtGui.QColor(25, 45, 65))
        painter.fillRect(self.rect(), gradient)
        super().paintEvent(event)
    
    def _setup_phone_image(self, base_path_value):
        self.phone_image = QtWidgets.QLabel(self)
        self.phone_image.setGeometry(20, 30, 132, 282)
        self.phone_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        
        phone_path = os.path.join(base_path_value, "assets", "hello.png")
        if os.path.exists(phone_path):
            self.phone_image.setPixmap(QtGui.QPixmap(phone_path))
            self.phone_image.setScaledContents(True)
    
    def _setup_logo(self, base_path_value):
        self.logo_label = QtWidgets.QLabel(self)
        self.logo_label.setGeometry(295, 5, 180, 80)
        self.logo_label.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        self.logo_label.setAlignment(QtCore.Qt.AlignCenter)
        
        logo_path = os.path.join(base_path_value, "assets", "logo.png")
        if os.path.exists(logo_path):
            self.logo_label.setPixmap(QtGui.QPixmap(logo_path))
            self.logo_label.setScaledContents(True)
    
    def _setup_device_name_label(self):
        self.device_name_label = QtWidgets.QLabel("Device Name", self)
        self.device_name_label.setGeometry(170, 80, 350, 30)
        
        font = QtGui.QFont("Arial", 18, QtGui.QFont.Bold)
        self.device_name_label.setFont(font)
        self.device_name_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        shadow = QtWidgets.QGraphicsDropShadowEffect()
        shadow.setBlurRadius(3)
        shadow.setColor(QtGui.QColor(0, 0, 0, 150))
        shadow.setOffset(1, 1)
        self.device_name_label.setGraphicsEffect(shadow)
    
    def _setup_support_badge(self):
        self.support_badge = QtWidgets.QLabel("", self)
        self.support_badge.setGeometry(480, 80, 100, 25)
        
        font = QtGui.QFont("Arial", 9, QtGui.QFont.Bold)
        self.support_badge.setFont(font)
        self.support_badge.setAlignment(QtCore.Qt.AlignCenter)
        self.support_badge.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(128, 128, 128, 180);
            border-radius: 12px;
            padding: 2px 8px;
        """)
    
    def _setup_info_fields(self):
        self.serial_frame = QtWidgets.QFrame(self)
        self.serial_frame.setGeometry(170, 120, 410, 30)
        self.serial_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 80);
            border-radius: 10px;
        """)
        
        self.serial_label = QtWidgets.QLabel("Serial: ", self)
        self.serial_label.setGeometry(180, 120, 400, 30)
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.serial_label.setFont(font)
        self.serial_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        self.ios_frame = QtWidgets.QFrame(self)
        self.ios_frame.setGeometry(170, 160, 410, 30)
        self.ios_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 80);
            border-radius: 10px;
        """)
        
        self.ios_label = QtWidgets.QLabel("iOS Version: ", self)
        self.ios_label.setGeometry(180, 160, 400, 30)
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.ios_label.setFont(font)
        self.ios_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        self.product_frame = QtWidgets.QFrame(self)
        self.product_frame.setGeometry(170, 200, 410, 30)
        self.product_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 80);
            border-radius: 10px;
        """)
        
        self.product_label = QtWidgets.QLabel("Product Type: ", self)
        self.product_label.setGeometry(180, 200, 400, 30)
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.product_label.setFont(font)
        self.product_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        self.activation_frame = QtWidgets.QFrame(self)
        self.activation_frame.setGeometry(170, 240, 410, 30)
        self.activation_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 80);
            border-radius: 10px;
        """)
        
        self.activation_label = QtWidgets.QLabel("Activation Status: Unactivated", self)
        self.activation_label.setGeometry(180, 240, 400, 30)
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.activation_label.setFont(font)
        self.activation_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
    
    def _setup_activate_button(self):
        self.activate_button = QtWidgets.QPushButton("Activate device!", self)
        self.activate_button.setGeometry(170, 280, 410, 35)
        
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.activate_button.setFont(font)
        self.activate_button.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.activate_button.setStyleSheet("""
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
        self.activate_button.setGraphicsEffect(shadow)
        
        self.activate_button.clicked.connect(self._on_activate_clicked)
    
    def _setup_progress_bar(self):
        self.progress_frame = QtWidgets.QFrame(self)
        self.progress_frame.setGeometry(170, 322, 410, 4)
        self.progress_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 100);
            border-radius: 2px;
        """)
        self.progress_frame.hide()
        
        self.progress_bar = QtWidgets.QFrame(self.progress_frame)
        self.progress_bar.setGeometry(0, 0, 0, 4)
        self.progress_bar.setStyleSheet("""
            background-color: rgb(19, 159, 255);
            border-radius: 2px;
        """)
        
        self.progress_status_label = QtWidgets.QLabel("", self)
        self.progress_status_label.setGeometry(170, 332, 410, 20)
        font = QtGui.QFont("Arial", 10)
        self.progress_status_label.setFont(font)
        self.progress_status_label.setAlignment(QtCore.Qt.AlignCenter)
        self.progress_status_label.setStyleSheet("""
            color: rgba(255, 255, 255, 200);
            background-color: rgba(255, 255, 255, 0);
        """)
        self.progress_status_label.hide()
    
    def _setup_cable_image(self, base_path_value):
        self.cable_image = QtWidgets.QLabel(self)
        self.cable_image.setGeometry(26, 286, 120, 100)
        self.cable_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        
        cable_path = os.path.join(base_path_value, "assets", "cable.png")
        if os.path.exists(cable_path):
            self.cable_image.setPixmap(QtGui.QPixmap(cable_path))
            self.cable_image.setScaledContents(True)
    
    def _setup_z_order(self):
        self.phone_image.raise_()
        self.logo_label.raise_()
        self.device_name_label.raise_()
        self.support_badge.raise_()
        self.serial_frame.raise_()
        self.serial_label.raise_()
        self.ios_frame.raise_()
        self.ios_label.raise_()
        self.product_frame.raise_()
        self.product_label.raise_()
        self.activation_frame.raise_()
        self.activation_label.raise_()
        self.activate_button.raise_()
        self.progress_frame.raise_()
        self.progress_status_label.raise_()
    
    def _get_default_button_style(self):
        return """
            QPushButton {
                background-color: rgba(0, 0, 0, 150);
                color: rgb(255, 255, 255);
                border-radius: 15px;
                padding: 8px;
            }
            QPushButton:hover:enabled {
                background-color: rgba(0, 0, 0, 200);
            }
        """
    
    def _get_unsupported_button_style(self):
        return """
            QPushButton {
                background-color: rgba(0, 0, 0, 100);
                color: rgba(255, 255, 255, 150);
                border-radius: 15px;
                padding: 8px;
            }
        """
    
    def _get_unauthorized_button_style(self):
        return """
            QPushButton {
                background-color: rgba(255, 165, 0, 200);
                color: rgb(255, 255, 255);
                border-radius: 15px;
                padding: 8px;
            }
            QPushButton:hover:enabled {
                background-color: rgba(255, 165, 0, 250);
            }
        """
    
    def _update_support_badge(self, is_supported):
        if is_supported:
            self.support_badge.setText("SUPPORTED")
            self.support_badge.setStyleSheet("""
                color: rgb(255, 255, 255);
                background-color: rgba(34, 255, 16, 200);
                border-radius: 12px;
                padding: 2px 8px;
            """)
        else:
            self.support_badge.setText("UNSUPPORTED")
            self.support_badge.setStyleSheet("""
                color: rgb(255, 255, 255);
                background-color: rgba(252, 0, 6, 200);
                border-radius: 12px;
                padding: 2px 8px;
            """)
    
    def _update_activate_button_state(self, is_supported, is_authorized):
        if not is_supported:
            self.activate_button.setText("Unsupported")
            self.activate_button.setEnabled(False)
            self.activate_button.setStyleSheet(self._get_unsupported_button_style())
        elif not is_authorized:
            self.activate_button.setText("Unauthorized (Purchase)")
            self.activate_button.setEnabled(True)
            self.activate_button.setStyleSheet(self._get_unauthorized_button_style())
        else:
            self.activate_button.setText("Activate device!")
            self.activate_button.setEnabled(True)
            self.activate_button.setStyleSheet(self._get_default_button_style())
    
    def update_device_info(self, device_info):
        self.device_info = device_info
        
        device_name = device_info.get('DeviceName', 'Unknown Device')
        serial_number = device_info.get('SerialNumber', 'Unknown')
        ios_version = device_info.get('ProductVersion', 'Unknown')
        product_type = device_info.get('ProductType', 'Unknown')
        activation_state = device_info.get('ActivationState', 'Unknown')
        is_supported = device_info.get('IsSupported', False)
        is_authorized = device_info.get('IsAuthorized', False)
        
        self.device_name_label.setText(device_name)
        self.serial_label.setText(f"Serial: {serial_number}")
        self.ios_label.setText(f"iOS Version: {ios_version}")
        self.product_label.setText(f"Product Type: {product_type}")
        self.activation_label.setText(f"Activation Status: {activation_state}")
        
        self._update_support_badge(is_supported)
        self._update_activate_button_state(is_supported, is_authorized)
    
    def set_progress(self, progress, status_text=""):
        self.progress_frame.show()
        self.progress_status_label.show()
        new_width = int(progress * self.PROGRESS_WIDTH_MULTIPLIER)
        self.progress_bar.setGeometry(0, 0, new_width, 4)
        if status_text:
            self.progress_status_label.setText(status_text)
    
    def reset_progress(self):
        self.progress_frame.hide()
        self.progress_status_label.hide()
        self.progress_status_label.setText("")
        self.progress_bar.setGeometry(0, 0, 0, 4)
    
    def _on_activate_clicked(self):
        is_authorized = self.device_info.get('IsAuthorized', False)
        is_supported = self.device_info.get('IsSupported', False)
        
        if is_supported and not is_authorized:
            webbrowser.open(self.PURCHASE_URL)
            return
        
        self.activate_button.setText("Processing...")
        self.activate_button.setEnabled(False)
        
        if self.watcher and hasattr(self.watcher, 'pause'):
            self.watcher.pause()
        
        self.activator.run(
            progress_callback=self._on_progress_update,
            completion_callback=self._on_activation_complete
        )
    
    def _on_progress_update(self, progress, status_text=""):
        self.set_progress(progress, status_text)
    
    def _on_activation_complete(self):
        if self.watcher and hasattr(self.watcher, 'resume'):
            self.watcher.resume()
        
        self.activate_button.setText("Activate device!")
        self.activate_button.setEnabled(True)
        self.activate_button.setStyleSheet(self._get_default_button_style())
        
        self.reset_progress()
        
        if self.done_screen:
            QtCore.QTimer.singleShot(
                self.NAVIGATION_DELAY_MS,
                lambda: self.stacked_widget.setCurrentWidget(self.done_screen)
            )
