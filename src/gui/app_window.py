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
        self.watcher = Watcher()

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
        # self.device_screen = DeviceScreen(self.stacked_widget, None, self.watcher)
        # self.done_screen = DoneScreen(self.stacked_widget, self.intro_screen)
        
        self.stacked_widget.addWidget(self.intro_screen)
        # self.stacked_widget.addWidget(self.device_screen)
        # self.stacked_widget.addWidget(self.done_screen)

        self.stacked_widget.setCurrentWidget(self.intro_screen)

        # self.detection_timer = QtCore.QTimer()
        # self.detection_timer.timeout.connect(self._check_device)
        # self.detection_timer.start(3000)

    # def _check_device(self):
    #     if self.device.is_connected():
    #         log("Device connected", "success")
    #         device_info = self.device.detect()
            
    #         if self.device_screen:
    #             self.device_screen.update_device_info(device_info)
    #         if self.intro_screen:
    #             self.intro_screen.update_status("Connected!")
    #         self.stacked_widget.setCurrentWidget(self.device_screen)
    #         self.detection_timer.stop()
            
    #         if self.watcher and not self.watcher.is_monitoring:
    #             self.watcher.start()
    
    # def _on_device_changed(self, device_info):
    #     log("Device information updated", "info")
        
    #     if self.device_screen:
    #         self.device_screen.update_device_info(device_info)
        
    #     if self.stacked_widget:
    #         self.stacked_widget.setCurrentWidget(self.device_screen)
    
    # def _on_device_disconnected(self):
    #     log("Device disconnected", "info")
        
    #     if self.watcher:
    #         self.watcher.stop()
        
    #     if self.detection_timer:
    #         self.detection_timer.start(3000)
        
    #     if self.stacked_widget and self.intro_screen:
    #         self.stacked_widget.setCurrentWidget(self.intro_screen)
    #         self.intro_screen.update_status("Searching for devices...")
