from utils.helpers import log
from services.device import Device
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
        self.device_widget = DeviceScreen(self.stacked_widget, self.done_widget)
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
        else:
            log("No device detected.", "warning")
            if self.intro_widget:
                self.intro_widget.update_status("Searching for devices...")

