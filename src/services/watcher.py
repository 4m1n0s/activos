"""Device watcher service for detecting device changes."""

import time
from PyQt5 import QtCore
from utils.helpers import log
from services.device import Device


class DeviceWatcher(QtCore.QObject):
    """Watches for device connection changes and triggers re-authorization."""
    
    # Signal emitted when device changes
    device_changed = QtCore.pyqtSignal(dict)  # Emits device_info dict
    device_disconnected = QtCore.pyqtSignal()  # Emits when device is unplugged
    
    def __init__(self, device: Device, check_interval: int = 2000, reboot_grace_period: int = 30):
        """Initialize the device watcher.
        
        Args:
            device: Device service instance
            check_interval: Interval in milliseconds to check for device changes (default: 2000ms)
            reboot_grace_period: Seconds to wait before treating reconnection as new device (default: 30s)
        """
        super().__init__()
        self.device = device
        self.check_interval = check_interval
        self.reboot_grace_period = reboot_grace_period
        self.current_serial = None
        self.is_monitoring = False
        self.is_paused = False
        self.disconnect_time = None  # Track when device was disconnected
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
        
        # Do initial check to set current_serial (without authorization check)
        # Authorization was already checked before watcher starts
        if self.device.is_connected():
            device_info = self.device.get_device_info(check_authorization=False)
            self.current_serial = device_info.get('SerialNumber')
            if self.current_serial:
                log(f"Watcher initialized with device: {self.current_serial}", "info")
    
    def stop(self):
        """Stop monitoring for device changes."""
        if not self.is_monitoring:
            return
        
        log("Stopping device watcher...", "info")
        self.is_monitoring = False
        self.is_paused = False
        self.timer.stop()
        self.current_serial = None
        self.disconnect_time = None
    
    def _check_device_change(self):
        """Check if the connected device has changed."""
        if not self.is_monitoring or self.is_paused:
            return
        
        # Check if device is connected
        if not self.device.is_connected():
            # Device was disconnected
            if self.current_serial is not None:
                if self.disconnect_time is None:
                    # Just disconnected - record time
                    log(f"Device {self.current_serial} disconnected", "info")
                    self.disconnect_time = time.time()
                else:
                    # Already disconnected - check if grace period expired
                    time_since_disconnect = time.time() - self.disconnect_time
                    if time_since_disconnect > self.reboot_grace_period:
                        # Device disconnected for too long - treat as permanent disconnect
                        log(f"Device {self.current_serial} disconnected for {time_since_disconnect:.1f}s - treating as permanent", "info")
                        self.current_serial = None
                        self.disconnect_time = None
                        self.device_disconnected.emit()
            return
        
        # Device is connected, get device info without authorization check first
        # (to check if serial number changed)
        device_info = self.device.get_device_info(check_authorization=False)
        new_serial = device_info.get('SerialNumber')
        
        # If no serial, skip (device might be in transition state)
        if not new_serial:
            return
        
        # Check if device has changed
        if self.current_serial is None:
            # First device detected by watcher (shouldn't happen if start() was called properly)
            log(f"First device detected by watcher: {new_serial}", "info")
            # Now perform authorization check for this new device
            device_info = self.device.detect()  # This includes authorization check
            self.current_serial = new_serial
            self.disconnect_time = None
            self.device_changed.emit(device_info)
        elif self.current_serial != new_serial:
            # Device changed! (e.g., Device 1 unplugged, Device 2 plugged)
            log(f"Device changed from {self.current_serial} to {new_serial}", "info")
            log("Performing new authorization check for new device...", "info")
            # Perform authorization check for the new device
            device_info = self.device.detect()  # This includes authorization check
            self.current_serial = new_serial
            self.disconnect_time = None
            # Emit signal with new device info (which includes fresh authorization)
            self.device_changed.emit(device_info)
        elif self.current_serial == new_serial and self.disconnect_time is not None:
            # Same device reconnected - check if it's within grace period (reboot) or after (disconnect)
            time_since_disconnect = time.time() - self.disconnect_time
            if time_since_disconnect <= self.reboot_grace_period:
                # Device rebooted (reconnected within grace period)
                log(f"Device {new_serial} reconnected after {time_since_disconnect:.1f}s - treating as reboot", "info")
                self.disconnect_time = None
                # Don't emit device_changed - it's the same device, just rebooted
                # No need to re-check authorization for reboot
            else:
                # Device was disconnected for too long, treat as new connection
                log(f"Device {new_serial} reconnected after {time_since_disconnect:.1f}s - treating as new connection", "info")
                # Re-check authorization since it was disconnected for a while
                device_info = self.device.detect()  # This includes authorization check
                self.disconnect_time = None
                # Re-emit device info to refresh UI
                self.device_changed.emit(device_info)
        # else: same device, no change needed - no authorization check needed
    
    def get_current_serial(self):
        """Get the currently tracked device serial number.
        
        Returns:
            str: Current device serial number, or None if no device is tracked
        """
        return self.current_serial
    
    def pause(self):
        """Pause the watcher (e.g., during activation process).
        The watcher will not check for device changes while paused.
        """
        if not self.is_monitoring:
            return
        
        log("Pausing device watcher...", "info")
        self.is_paused = True
    
    def resume(self):
        """Resume the watcher after being paused.
        The watcher will continue monitoring for device changes.
        """
        if not self.is_monitoring:
            return
        
        log("Resuming device watcher...", "info")
        self.is_paused = False
        
        # Check device status when resuming (device may have rebooted during pause)
        if self.device.is_connected():
            # First check serial without authorization
            device_info = self.device.get_device_info(check_authorization=False)
            new_serial = device_info.get('SerialNumber')
            
            if new_serial:
                if self.current_serial is None:
                    # Device connected while paused - need authorization check
                    device_info = self.device.detect()  # This includes authorization check
                    self.current_serial = new_serial
                    self.disconnect_time = None
                elif self.current_serial == new_serial:
                    # Same device still connected (may have rebooted, but that's OK)
                    log(f"Device {new_serial} still connected after resume", "info")
                    self.disconnect_time = None
                    # No need to re-check authorization for same device
                else:
                    # Different device connected while paused - need authorization check
                    log(f"Device changed from {self.current_serial} to {new_serial} while paused", "info")
                    device_info = self.device.detect()  # This includes authorization check
                    self.current_serial = new_serial
                    self.disconnect_time = None
                    self.device_changed.emit(device_info)
        else:
            # Device not connected - reset disconnect tracking
            self.disconnect_time = None
    
    def force_check(self):
        """Force an immediate device change check.
        Useful for manual refresh or after certain events.
        """
        if not self.is_paused:
            self._check_device_change()

