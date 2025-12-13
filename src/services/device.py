"""Device service for communication with devices."""

from utils.helpers import run_binary, log


class Device:
    """Responsible for communication with device."""
    
    def __init__(self):
        self.device_info = {}
    
    def is_connected(self):
        """Check if a device is connected.
        
        Returns:
            bool: True if device is connected, False otherwise
        """
        code, out, err = run_binary("ideviceinfo")
        return code == 0
    
    def detect(self):
        """Detect and retrieve device information.
        
        Returns:
            dict: Dictionary containing device information, or empty dict if not found
        """
        code, out, err = run_binary("ideviceinfo")
        if code != 0:
            log(f"Device not found. Error: {err or 'Unknown'}", "error")
            return {}
        
        info = {}
        for line in out.splitlines():
            if ": " in line:
                key, val = line.split(": ", 1)
                info[key.strip()] = val.strip()
        
        self.device_info = info
        return info
    
    def get_info(self):
        """Get the cached device information.
        
        Returns:
            dict: Dictionary containing device information
        """
        return self.device_info

