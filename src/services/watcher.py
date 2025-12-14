from PyQt5 import QtCore
from utils.helpers import log
from services.device import Device


class Watcher(QtCore.QObject):
    
    device_connected = QtCore.pyqtSignal(dict)
    device_disconnected = QtCore.pyqtSignal()
    device_changed = QtCore.pyqtSignal(dict)
    
    def __init__(self, device: Device, check_interval_ms: int = 2000):
        super().__init__()
        self.device = device
        self.check_interval_ms = check_interval_ms
        self.is_monitoring = False
        self.is_paused = False
        self.was_connected = False
        self.last_serial = None
        self.check_timer = QtCore.QTimer()
        self.check_timer.timeout.connect(self._check_device)
    
    def start(self):
        if self.is_monitoring:
            return
        
        log("Device watcher started", "info")
        self.is_monitoring = True
        self.was_connected = self.device.is_connected()
        if self.was_connected:
            device_info = self.device.get_device_info(check_authorization=True)
            if device_info:
                self.last_serial = device_info.get('SerialNumber')
                self.device_connected.emit(device_info)
        self.check_timer.start(self.check_interval_ms)
        self._check_device()
    
    def stop(self):
        if not self.is_monitoring:
            return
        
        log("Device watcher stopped", "info")
        self.is_monitoring = False
        self.check_timer.stop()
    
    def pause(self):
        if not self.is_monitoring:
            return
        self.is_paused = True
    
    def resume(self):
        if not self.is_monitoring:
            return
        self.is_paused = False
    
    def _check_device(self):
        if not self.is_monitoring or self.is_paused:
            return
        
        is_connected = self.device.is_connected()
        
        if is_connected and not self.was_connected:
            log("Device connected", "info")
            device_info = self.device.get_device_info(check_authorization=True)
            if device_info:
                self.last_serial = device_info.get('SerialNumber')
                self.device_connected.emit(device_info)
            self.was_connected = True
        elif not is_connected and self.was_connected:
            log("Device disconnected", "info")
            self.device_disconnected.emit()
            self.was_connected = False
            self.last_serial = None
        elif is_connected and self.was_connected:
            device_info = self.device.get_device_info(check_authorization=False)
            if device_info:
                current_serial = device_info.get('SerialNumber')
                if current_serial and current_serial != self.last_serial:
                    log(f"Device changed from {self.last_serial} to {current_serial}", "info")
                    device_info = self.device.get_device_info(check_authorization=True)
                    if device_info:
                        self.last_serial = current_serial
                        self.device_changed.emit(device_info)