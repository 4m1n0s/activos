"""Device watcher service for detecting device changes."""

from PyQt5 import QtCore
from utils.helpers import log
from services.device import Device


class DeviceWatcher(QtCore.QObject):
    """Watches for device connection changes and triggers re-authorization."""
    
    # Signal emitted when device changes
    device_changed = QtCore.pyqtSignal(dict)  # Emits device_info dict
    device_disconnected = QtCore.pyqtSignal()  # Emits when device is unplugged
    
    def __init__(self, device: Device, check_interval: int = 2000):
        """Initialize the device watcher.
        
        Args:
            device: Device service instance
            check_interval: Interval in milliseconds to check for device changes (default: 2000ms)
        """
        super().__init__()
        self.device = device
        self.check_interval = check_interval
        self.current_serial = None
        self.is_monitoring = False
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self._check_device_change)
    
    def start(self):
        """Start monitoring for device changes."""
        if self.is_monitoring:
            log("Watcher is already monitoring", "warning")
            return
        
        log("Starting device watcher...", "info")
        self.is_monitoring = True
        self.timer.start(self.check_interval)
        
        # Do initial check to set current_serial
        if self.device.is_connected():
            device_info = self.device.detect()
            self.current_serial = device_info.get('SerialNumber')
            if self.current_serial:
                log(f"Watcher initialized with device: {self.current_serial}", "info")
    
    def stop(self):
        """Stop monitoring for device changes."""
        if not self.is_monitoring:
            return
        
        log("Stopping device watcher...", "info")
        self.is_monitoring = False
        self.timer.stop()
        self.current_serial = None
    
    def _check_device_change(self):
        """Check if the connected device has changed."""
        if not self.is_monitoring:
            return
        
        # Check if device is connected
        if not self.device.is_connected():
            # Device was disconnected
            if self.current_serial is not None:
                log(f"Device {self.current_serial} disconnected", "info")
                self.current_serial = None
                self.device_disconnected.emit()
            return
        
        # Device is connected, detect it (this will also perform authorization check)
        device_info = self.device.detect()
        new_serial = device_info.get('SerialNumber')
        
        # If no serial, skip (device might be in transition state)
        if not new_serial:
            return
        
        # Check if device has changed
        if self.current_serial is None:
            # First device detected by watcher (shouldn't happen if start() was called properly)
            log(f"First device detected by watcher: {new_serial}", "info")
            self.current_serial = new_serial
            self.device_changed.emit(device_info)
        elif self.current_serial != new_serial:
            # Device changed! (e.g., Device 1 unplugged, Device 2 plugged)
            log(f"Device changed from {self.current_serial} to {new_serial}", "info")
            log("Performing new authorization check for new device...", "info")
            self.current_serial = new_serial
            # Emit signal with new device info (which includes fresh authorization from detect())
            self.device_changed.emit(device_info)
        # else: same device, no change needed (authorization already checked)
    
    def get_current_serial(self):
        """Get the currently tracked device serial number.
        
        Returns:
            str: Current device serial number, or None if no device is tracked
        """
        return self.current_serial
    
    def force_check(self):
        """Force an immediate device change check.
        Useful for manual refresh or after certain events.
        """
        self._check_device_change()

