from utils.helpers import log
from services.device import Device
from services.watcher import Watcher
from PyQt5 import QtWidgets, QtCore
from .intro_screen import IntroScreen
from .device_screen import DeviceScreen
from .done_screen import DoneScreen


class AppWindow:

    def __init__(self):
        self.main_window = None
        
        self.stacked_widget = None
        self.intro_screen = None
        self.device_screen = None
        self.done_screen = None
        
        self.device = Device()
        self.watcher = Watcher(self.device)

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

        self.intro_screen = IntroScreen()
        self.done_screen = DoneScreen(self.stacked_widget)
        self.device_screen = DeviceScreen(self.stacked_widget, self.done_screen, self.watcher)
        
        self.stacked_widget.addWidget(self.intro_screen)
        self.stacked_widget.addWidget(self.device_screen)
        self.stacked_widget.addWidget(self.done_screen)

        self.stacked_widget.setCurrentWidget(self.intro_screen)
        
        self.watcher.device_connected.connect(self._on_device_connected)
        self.watcher.device_disconnected.connect(self._on_device_disconnected)
        self.watcher.device_changed.connect(self._on_device_changed)
        self.watcher.start()
    
    def _on_device_connected(self, device_info):
        log("Device connected, showing device screen", "info")
        self.device_screen.update_device_info(device_info)
        self.stacked_widget.setCurrentWidget(self.device_screen)
    
    def _on_device_disconnected(self):
        log("Device disconnected, showing intro screen", "info")
        self.stacked_widget.setCurrentWidget(self.intro_screen)
    
    def _on_device_changed(self, device_info):
        log("Device changed, updating device screen", "info")
        self.device_screen.update_device_info(device_info)

