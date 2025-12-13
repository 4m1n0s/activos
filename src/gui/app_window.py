from utils.helpers import log
from services.device import Device
from services.watcher import DeviceWatcher
from PyQt5 import QtWidgets, QtCore
from .intro_screen import IntroScreen
from .device_screen import DeviceScreen
from .done_screen import DoneScreen


class AppWindow:

    def __init__(self):
        self.main_window = None
        self.stacked_widget = None
        self.intro_widget = None
        self.device_widget = None
        self.done_widget = None
        self.device = Device()
        self.device_timer = None
        self.watcher = None

    def setup_ui(self, main_window: QtWidgets.QMainWindow):
        self.main_window = main_window
        main_window.setWindowTitle("Activos A12+")
        main_window.setFixedSize(600, 360)

        central_widget = QtWidgets.QWidget()
        main_window.setCentralWidget(central_widget)

        self.stacked_widget = QtWidgets.QStackedWidget()
        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.stacked_widget)
        central_widget.setLayout(layout)

        self.done_widget = DoneScreen(self.stacked_widget, None)
        
        # Initialize device watcher before creating device_widget
        self.watcher = DeviceWatcher(self.device, check_interval=2000)
        self.watcher.device_changed.connect(self.on_device_changed)
        self.watcher.device_disconnected.connect(self.on_device_disconnected)
        
        # Pass watcher to device_widget so it can pause/resume during activation
        self.device_widget = DeviceScreen(self.stacked_widget, self.done_widget, self.watcher)
        self.intro_widget = IntroScreen(self.stacked_widget, self.device_widget)
        self.done_widget.intro_widget = self.intro_widget
        
        self.stacked_widget.addWidget(self.intro_widget)
        self.stacked_widget.addWidget(self.device_widget)
        self.stacked_widget.addWidget(self.done_widget)

        self.stacked_widget.setCurrentWidget(self.intro_widget)

        self.device_timer = QtCore.QTimer()
        self.device_timer.timeout.connect(self.check_device)
        self.device_timer.start(2000)

    def check_device(self):
        """Initial device detection - called by timer before watcher takes over."""
        log("Detecting Device...", "info")
        if self.device.is_connected():
            log("Device Connected!", "success")
            device_info = self.device.detect()
            
            if self.device_widget:
                self.device_widget.update_device_info(device_info)
            if self.intro_widget:
                self.intro_widget.update_status("Connected!")
            self.stacked_widget.setCurrentWidget(self.device_widget)
            self.device_timer.stop()
            
            # Start watcher to monitor for device changes
            if self.watcher and not self.watcher.is_monitoring:
                self.watcher.start()
        else:
            log("No device detected.", "warning")
            if self.intro_widget:
                self.intro_widget.update_status("Searching for devices...")
    
    def on_device_changed(self, device_info):
        """Handle device change event from watcher.
        
        Args:
            device_info: Dictionary containing new device information
        """
        log("Device change detected, updating UI...", "info")
        
        if self.device_widget:
            self.device_widget.update_device_info(device_info)
        
        # Ensure we're on the device screen
        if self.stacked_widget:
            self.stacked_widget.setCurrentWidget(self.device_widget)
    
    def on_device_disconnected(self):
        """Handle device disconnection event from watcher."""
        log("Device disconnected", "info")
        
        # Stop the watcher
        if self.watcher:
            self.watcher.stop()
        
        # Restart the initial detection timer
        if self.device_timer:
            self.device_timer.start(2000)
        
        # Switch back to intro screen
        if self.stacked_widget and self.intro_widget:
            self.stacked_widget.setCurrentWidget(self.intro_widget)
            self.intro_widget.update_status("Searching for devices...")

