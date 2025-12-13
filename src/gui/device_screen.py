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
        
        # Phone image on the left (if exists) - reduced height by 20px (300 -> 280)
        self.phone_image = QtWidgets.QLabel(self)
        self.phone_image.setGeometry(20, 30, 120, 280)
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
        
        # Device name label
        self.device_name_label = QtWidgets.QLabel("📱 Device Name", self)
        self.device_name_label.setGeometry(160, 50, 420, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(18)
        font.setBold(True)
        font.setWeight(75)
        self.device_name_label.setFont(font)
        self.device_name_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # UDID frame and label
        self.udid_frame = QtWidgets.QFrame(self)
        self.udid_frame.setGeometry(160, 90, 420, 30)
        self.udid_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 46);
            border-radius: 10px;
        """)
        
        self.udid_label = QtWidgets.QLabel("UDID: ", self)
        self.udid_label.setGeometry(170, 90, 410, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.udid_label.setFont(font)
        self.udid_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # iOS Version frame and label
        self.ios_frame = QtWidgets.QFrame(self)
        self.ios_frame.setGeometry(160, 130, 420, 30)
        self.ios_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 46);
            border-radius: 10px;
        """)
        
        self.ios_label = QtWidgets.QLabel("iOS Version: ", self)
        self.ios_label.setGeometry(170, 130, 410, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.ios_label.setFont(font)
        self.ios_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # Product Type frame and label
        self.product_frame = QtWidgets.QFrame(self)
        self.product_frame.setGeometry(160, 170, 420, 30)
        self.product_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 46);
            border-radius: 10px;
        """)
        
        self.product_label = QtWidgets.QLabel("Product Type: ", self)
        self.product_label.setGeometry(170, 170, 410, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.product_label.setFont(font)
        self.product_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # Activation State frame and label
        self.activation_frame = QtWidgets.QFrame(self)
        self.activation_frame.setGeometry(160, 210, 420, 30)
        self.activation_frame.setStyleSheet("""
            background-color: rgba(0, 0, 0, 46);
            border-radius: 10px;
        """)
        
        self.activation_label = QtWidgets.QLabel("Activation Status: Unactivated", self)
        self.activation_label.setGeometry(170, 210, 410, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.activation_label.setFont(font)
        self.activation_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # Support status label
        self.support_label = QtWidgets.QLabel("Your device is", self)
        self.support_label.setGeometry(170, 250, 200, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.support_label.setFont(font)
        self.support_label.setStyleSheet("""
            color: rgb(255, 255, 255);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        self.support_status = QtWidgets.QLabel("SUPPORTED!", self)
        self.support_status.setGeometry(300, 250, 200, 30)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.support_status.setFont(font)
        self.support_status.setStyleSheet("""
            color: rgb(34, 255, 16);
            background-color: rgba(255, 255, 255, 0);
        """)
        
        # Activation button
        self.activate_button = QtWidgets.QPushButton("🚀 Activate device!", self)
        self.activate_button.setGeometry(160, 300, 420, 35)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(12)
        self.activate_button.setFont(font)
        self.activate_button.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.activate_button.setStyleSheet("""
            background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, 
                stop:0 rgba(21, 151, 255, 255), stop:1 rgba(113, 163, 168, 255));
            color: rgb(255, 255, 255);
            border-radius: 15px;
        """)
        self.activate_button.clicked.connect(self.on_activate)
        
        # Progress bar frame
        self.pb_frame = QtWidgets.QFrame(self)
        self.pb_frame.setGeometry(160, 345, 420, 10)
        self.pb_frame.setStyleSheet("""
            background-color: rgb(2, 33, 51);
            color: rgb(255, 255, 255);
            border-radius: 5px;
        """)
        self.pb_frame.hide()
        
        # Progress bar
        self.pb = QtWidgets.QFrame(self.pb_frame)
        self.pb.setGeometry(0, 0, 0, 10)
        self.pb.setStyleSheet("""
            background-color: rgb(19, 159, 255);
            color: rgb(255, 255, 255);
            border-radius: 5px;
        """)
        
        # Cable image at bottom (if exists) - should be below phone
        self.cable_image = QtWidgets.QLabel(self)
        self.cable_image.setGeometry(20, 300, 120, 100)
        self.cable_image.setStyleSheet("background-color: rgba(255, 255, 255, 0);")
        cable_path = os.path.join(base_path, "assets", "cable.png")
        if os.path.exists(cable_path):
            self.cable_image.setPixmap(QtGui.QPixmap(cable_path))
            self.cable_image.setScaledContents(True)
        
        # Ensure proper z-order: bg_glow at bottom, phone above cable, text elements on top
        self.phone_image.raise_()
        self.logo_label.raise_()
        self.device_name_label.raise_()
        self.udid_frame.raise_()
        self.udid_label.raise_()
        self.ios_frame.raise_()
        self.ios_label.raise_()
        self.product_frame.raise_()
        self.product_label.raise_()
        self.activation_frame.raise_()
        self.activation_label.raise_()
        self.support_label.raise_()
        self.support_status.raise_()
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
        
        # Check if device is supported
        if ios_version in ["26.1", "18.7.2"]:
            self.support_status.setText("SUPPORTED!")
            self.support_status.setStyleSheet("""
                color: rgb(34, 255, 16);
                background-color: rgba(255, 255, 255, 0);
            """)
            self.activate_button.setText("🚀 Activate device!")
            self.activate_button.setEnabled(True)
            self.activate_button.setStyleSheet("""
                background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, 
                    stop:0 rgba(21, 151, 255, 255), stop:1 rgba(113, 163, 168, 255));
                color: rgb(255, 255, 255);
                border-radius: 15px;
            """)
        else:
            self.support_status.setText("UNSUPPORTED!")
            self.support_status.setStyleSheet("""
                color: rgb(252, 0, 6);
                background-color: rgba(255, 255, 255, 0);
            """)
            self.activate_button.setText("Unsupported")
            self.activate_button.setEnabled(False)
            self.activate_button.setStyleSheet("""
                background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, 
                    stop:0 rgba(255, 0, 0, 255), stop:1 rgba(143, 0, 0, 255));
                color: rgb(255, 255, 255);
                border-radius: 15px;
            """)
    
    def set_progress(self, progress):
        """Update progress bar (0-100)."""
        self.pb_frame.show()
        new_width = int(progress * 4.2)  # 420 * progress / 100
        self.pb.setGeometry(0, 0, new_width, 10)
    
    def on_activate(self):
        """Handle activation button click."""
        # This will be connected to the activation logic
        self.activate_button.setText("⏳ Processing...")
        self.set_progress(50)


