import os
from utils.helpers import run_binary, get_base_path
from PyQt5 import QtWidgets, QtGui, QtCore


class DeviceScreen(QtWidgets.QWidget):
    """Device information and activation screen."""
    
    def __init__(self, stacked_widget, done_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.done_widget = done_widget
        self.labels = {}
        self.device_info = {}
        self._build_ui()
    
    def _build_ui(self):
        self.setFixedSize(600, 400)
        self.setAutoFillBackground(True)
        
        base_path = get_base_path()
        
        self._setup_phone_image(base_path)
        self._setup_logo(base_path)
        self._setup_device_name_label()
        self._setup_support_badge()
        self._setup_info_fields()
        self._setup_activate_button()
        self._setup_progress_bar()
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
    
    def _setup_device_name_label(self):
        """Setup device name label."""
        self.device_name_label = QtWidgets.QLabel("📱 Device Name", self)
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
        """Setup support status badge."""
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
        """Setup device information fields."""
        # UDID frame and label
        self.udid_frame = QtWidgets.QFrame(self)
        self.udid_frame.setGeometry(170, 120, 410, 30)
        self.udid_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 80);
            border-radius: 10px;
        """)
        
        self.udid_label = QtWidgets.QLabel("UDID: ", self)
        self.udid_label.setGeometry(180, 120, 400, 30)
        font = QtGui.QFont("Arial", 11, QtGui.QFont.Bold)
        self.udid_label.setFont(font)
        self.udid_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # iOS Version frame and label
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
        
        # Product Type frame and label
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
        
        # Activation State frame and label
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
        """Setup activation button."""
        self.activate_button = QtWidgets.QPushButton("🚀 Activate device!", self)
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
        
        self.activate_button.clicked.connect(self.on_activate)
    
    def _setup_progress_bar(self):
        """Setup progress bar."""
        self.pb_frame = QtWidgets.QFrame(self)
        self.pb_frame.setGeometry(170, 325, 410, 10)
        self.pb_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 100);
            border-radius: 5px;
        """)
        self.pb_frame.hide()
        
        self.pb = QtWidgets.QFrame(self.pb_frame)
        self.pb.setGeometry(0, 0, 0, 10)
        self.pb.setStyleSheet("""
            background-color: rgb(19, 159, 255);
            border-radius: 5px;
        """)
    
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
        self.device_name_label.raise_()
        self.support_badge.raise_()
        self.udid_frame.raise_()
        self.udid_label.raise_()
        self.ios_frame.raise_()
        self.ios_label.raise_()
        self.product_frame.raise_()
        self.product_label.raise_()
        self.activation_frame.raise_()
        self.activation_label.raise_()
        self.activate_button.raise_()
        self.pb_frame.raise_()
    
    def update_device_info(self, device_info):
        """Update the device information display."""
        self.device_info = device_info
        
        device_name = device_info.get('DeviceName', 'Unknown Device')
        udid = device_info.get('UniqueDeviceID', 'Unknown')
        ios_version = device_info.get('ProductVersion', 'Unknown')
        product_type = device_info.get('ProductType', 'Unknown')
        activation_state = device_info.get('ActivationState', 'Unknown')
        
        self.device_name_label.setText(f"📱 {device_name}")
        self.udid_label.setText(f"UDID: {udid}")
        self.ios_label.setText(f"iOS Version: {ios_version}")
        self.product_label.setText(f"Product Type: {product_type}")
        self.activation_label.setText(f"Activation Status: {activation_state}")
        
        # Check if device is supported and update badge
        if ios_version in ["26.1", "18.7.2"]:
            self.support_badge.setText("✓ SUPPORTED")
            self.support_badge.setStyleSheet("""
                color: rgb(255, 255, 255);
                background-color: rgba(34, 255, 16, 200);
                border-radius: 12px;
                padding: 2px 8px;
            """)
            self.activate_button.setText("🚀 Activate device!")
            self.activate_button.setEnabled(True)
            self.activate_button.setStyleSheet("""
                QPushButton {
                    background-color: rgba(0, 0, 0, 150);
                    color: rgb(255, 255, 255);
                    border-radius: 15px;
                    padding: 8px;
                }
                QPushButton:hover:enabled {
                    background-color: rgba(0, 0, 0, 200);
                }
            """)
        else:
            self.support_badge.setText("✗ UNSUPPORTED")
            self.support_badge.setStyleSheet("""
                color: rgb(255, 255, 255);
                background-color: rgba(252, 0, 6, 200);
                border-radius: 12px;
                padding: 2px 8px;
            """)
            self.activate_button.setText("Unsupported")
            self.activate_button.setEnabled(False)
            self.activate_button.setStyleSheet("""
                QPushButton {
                    background-color: rgba(0, 0, 0, 100);
                    color: rgba(255, 255, 255, 150);
                    border-radius: 15px;
                    padding: 8px;
                }
            """)
    
    def set_progress(self, progress):
        """Update progress bar (0-100)."""
        self.pb_frame.show()
        new_width = int(progress * 4.2)  # 420 * progress / 100
        self.pb.setGeometry(0, 0, new_width, 10)
    
    def on_activate(self):
        """Handle activation button click."""
        self.activate_button.setText("⏳ Processing...")
        self.set_progress(50)
