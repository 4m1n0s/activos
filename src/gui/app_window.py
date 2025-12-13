from utils.helpers import run_binary, log, detect_device
from PyQt5 import QtWidgets, QtCore
from .intro_screen import IntroScreen
from .device_screen import DeviceScreen
from .done_screen import DoneScreen


class AppWindow:

    def __init__(self):
        # Widget references
        self.main_window = None
        self.stacked_widget = None
        self.intro_widget = None
        self.device_widget = None
        self.done_widget = None

        self.device_info = {}
        self.device_timer = None

    def setup_ui(self, main_window: QtWidgets.QMainWindow):
        self.main_window = main_window
        main_window.setWindowTitle("Activos A12+")
        main_window.setFixedSize(600, 360)

        # Central widget
        central_widget = QtWidgets.QWidget()
        main_window.setCentralWidget(central_widget)

        # Stacked widget for multiple screens
        self.stacked_widget = QtWidgets.QStackedWidget()
        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.stacked_widget)
        central_widget.setLayout(layout)

        # Build each screen
        self.done_widget = DoneScreen(self.stacked_widget, None)
        self.device_widget = DeviceScreen(self.stacked_widget, self.done_widget)
        self.intro_widget = IntroScreen(self.stacked_widget, self.device_widget)
        self.done_widget.intro_widget = self.intro_widget  # Set reference after intro is created
        
        # Add screens to stacked widget
        self.stacked_widget.addWidget(self.intro_widget)
        self.stacked_widget.addWidget(self.device_widget)
        self.stacked_widget.addWidget(self.done_widget)

        # Show intro by default
        self.stacked_widget.setCurrentWidget(self.intro_widget)

        # Start periodic device detection
        self.device_timer = QtCore.QTimer()
        self.device_timer.timeout.connect(self.check_device)
        self.device_timer.start(4000)  # check every 4 seconds

    # ---------------- Device Detection ---------------- #
    def check_device(self):
        """Check if a device is connected and switch to device screen if so."""
        log("Detecting Device...", "info")
        code, out, err = run_binary("ideviceinfo")
        if code == 0:
            log("Device Connected!", "success")
            self.device_info = detect_device()
            # Update device screen with device info
            if self.device_widget:
                self.device_widget.update_device_info(self.device_info)
            # Update intro screen status
            if self.intro_widget:
                self.intro_widget.update_status("✅ Connected!")
            self.stacked_widget.setCurrentWidget(self.device_widget)
            # Stop timer once a device is found
            self.device_timer.stop()
        else:
            log(f"No device detected. Error: {err or 'Unknown'}", "warning")
            # Update intro screen status
            if self.intro_widget:
                self.intro_widget.update_status("⌛️ Searching for devices...")

