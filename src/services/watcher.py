# import time
# from PyQt5 import QtCore
# from utils.helpers import log
# from services.device import Device


# class DeviceWatcher(QtCore.QObject):
    
#     device_changed = QtCore.pyqtSignal(dict)
#     device_disconnected = QtCore.pyqtSignal()
    
#     def __init__(self, device_service: Device, check_interval_ms: int = 5000, reboot_grace_period_seconds: int = 30):
#         super().__init__()
#         self.device_service = device_service
#         self.check_interval_ms = check_interval_ms
#         self.reboot_grace_period_seconds = reboot_grace_period_seconds
#         self.tracked_serial_number = None
#         self.is_monitoring = False
#         self.is_paused = False
#         self.disconnect_timestamp = None
#         self.check_timer = QtCore.QTimer()
#         self.check_timer.timeout.connect(self._check_device_change)
    
#     def start(self):
#         if self.is_monitoring:
#             log("Device watcher is already active", "warning")
#             return
        
#         log("Device watcher started", "info")
#         self.is_monitoring = True
#         self.check_timer.start(self.check_interval_ms)
        
#         if self.device_service.is_connected():
#             device_info = self.device_service.get_device_info(check_authorization=False)
#             self.tracked_serial_number = device_info.get('SerialNumber')
#             if self.tracked_serial_number:
#                 log(f"Monitoring device {self.tracked_serial_number}", "info")
    
#     def stop(self):
#         if not self.is_monitoring:
#             return
        
#         log("Device watcher stopped", "info")
#         self.is_monitoring = False
#         self.is_paused = False
#         self.check_timer.stop()
#         self.tracked_serial_number = None
#         self.disconnect_timestamp = None
    
#     def _handle_device_disconnection(self):
#         if self.tracked_serial_number is None:
#             return
        
#         if self.disconnect_timestamp is None:
#             log(f"Device {self.tracked_serial_number} disconnected", "info")
#             self.disconnect_timestamp = time.time()
#         else:
#             time_since_disconnect = time.time() - self.disconnect_timestamp
#             if time_since_disconnect > self.reboot_grace_period_seconds:
#                 log(f"Device {self.tracked_serial_number} disconnected for {time_since_disconnect:.1f}s (permanent)", "info")
#                 self.tracked_serial_number = None
#                 self.disconnect_timestamp = None
#                 self.device_disconnected.emit()
    
#     def _handle_new_device_detection(self, new_serial_number):
#         log(f"New device detected: {new_serial_number}", "info")
#         device_info = self.device_service.detect()
#         self.tracked_serial_number = new_serial_number
#         self.disconnect_timestamp = None
#         self.device_changed.emit(device_info)
    
#     def _handle_device_change(self, new_serial_number):
#         log(f"Device changed: {self.tracked_serial_number} -> {new_serial_number}", "info")
#         device_info = self.device_service.detect()
#         self.tracked_serial_number = new_serial_number
#         self.disconnect_timestamp = None
#         self.device_changed.emit(device_info)
    
#     def _handle_device_reconnection(self, new_serial_number):
#         time_since_disconnect = time.time() - self.disconnect_timestamp
#         if time_since_disconnect <= self.reboot_grace_period_seconds:
#             log(f"Device {new_serial_number} reconnected after {time_since_disconnect:.1f}s (reboot detected)", "info")
#             self.disconnect_timestamp = None
#         else:
#             log(f"Device {new_serial_number} reconnected after {time_since_disconnect:.1f}s (new connection)", "info")
#             device_info = self.device_service.detect()
#             self.disconnect_timestamp = None
#             self.device_changed.emit(device_info)
    
#     def _check_device_change(self):
#         if not self.is_monitoring or self.is_paused:
#             return
        
#         new_serial_number = self.device_service.get_serial_number_only()
        
#         if not new_serial_number:
#             if self.tracked_serial_number is not None:
#                 self._handle_device_disconnection()
#             return
        
#         if self.tracked_serial_number is None:
#             self._handle_new_device_detection(new_serial_number)
#         elif self.tracked_serial_number != new_serial_number:
#             self._handle_device_change(new_serial_number)
#         elif self.tracked_serial_number == new_serial_number and self.disconnect_timestamp is not None:
#             self._handle_device_reconnection(new_serial_number)
    
#     def get_current_serial(self):
#         return self.tracked_serial_number
    
#     def pause(self):
#         if not self.is_monitoring:
#             return
        
#         log("Device watcher paused", "info")
#         self.is_paused = True
    
#     def _handle_resume_with_device(self):
#         device_info = self.device_service.get_device_info(check_authorization=False)
#         new_serial_number = device_info.get('SerialNumber')
        
#         if not new_serial_number:
#             return
        
#         if self.tracked_serial_number is None:
#             device_info = self.device_service.detect()
#             self.tracked_serial_number = new_serial_number
#             self.disconnect_timestamp = None
#         elif self.tracked_serial_number == new_serial_number:
#             log(f"Device {new_serial_number} still connected", "info")
#             self.disconnect_timestamp = None
#         else:
#             log(f"Device changed while paused: {self.tracked_serial_number} -> {new_serial_number}", "info")
#             device_info = self.device_service.detect()
#             self.tracked_serial_number = new_serial_number
#             self.disconnect_timestamp = None
#             self.device_changed.emit(device_info)
    
#     def resume(self):
#         if not self.is_monitoring:
#             return
        
#         log("Device watcher resumed", "info")
#         self.is_paused = False
        
#         if self.device_service.is_connected():
#             self._handle_resume_with_device()
#         else:
#             self.disconnect_timestamp = None
    
#     def force_check(self):
#         if not self.is_paused:
#             self._check_device_change()

class Watcher:
    pass