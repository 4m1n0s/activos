import os
from utils.helpers import log
from pymobiledevice3.lockdown import create_using_usbmux
from pymobiledevice3.services.afc import AfcClient
from pymobiledevice3.exceptions import LockdownError, NoDeviceConnectedError


class AfcService:
    
    def __init__(self, device_or_udid):
        self.device = None
        self.unique_device_id = None
        
        if hasattr(device_or_udid, 'get_info'):
            self.device = device_or_udid
            device_info = self.device.get_info()
            self.unique_device_id = device_info.get('UniqueDeviceID', '')
            
            if not self.unique_device_id:
                device_info = self.device.get_device_info()
                self.unique_device_id = device_info.get('UniqueDeviceID', '')
            
            if not self.unique_device_id:
                log("Device UniqueDeviceID not found. Make sure device is detected first.", "error")
        else:
            self.unique_device_id = device_or_udid
        
        if not self.unique_device_id:
            raise ValueError("UniqueDeviceID is required. Provide a Device instance or UDID string.")
        
        self.lockdown = None
        self.afc_client = None
    
    def _connect(self):
        try:
            if self.lockdown is None:
                log(f"Connecting to device {self.unique_device_id}", "info")
                self.lockdown = create_using_usbmux(udid=self.unique_device_id)
            
            if self.afc_client is None:
                log("Initializing AFC client", "info")
                self.afc_client = AfcClient(self.lockdown)
            
            return True
        except (LockdownError, NoDeviceConnectedError) as e:
            log(f"Failed to connect to device {self.unique_device_id}: {e}", "error")
            self._disconnect()
            return False
        except Exception as e:
            log(f"Unexpected error connecting to device: {e}", "error")
            self._disconnect()
            return False
    
    def _disconnect(self):
        try:
            if self.afc_client is not None:
                self.afc_client.close()
                self.afc_client = None
            
            if self.lockdown is not None:
                self.lockdown.close()
                self.lockdown = None
        except Exception as e:
            log(f"Error during disconnection: {e}", "warning")
    
    def push_file(self, local_path, remote_path):
        if not os.path.exists(local_path):
            log(f"Local file not found: {local_path}", "error")
            return False
        
        if not os.path.isfile(local_path):
            log(f"Path is not a file: {local_path}", "error")
            return False
        
        if not self._connect():
            return False
        
        try:
            log(f"Pushing file: {local_path} -> {remote_path}", "info")
            self.afc_client.push_file(local_path, remote_path)
            log(f"Successfully pushed file to {remote_path}", "success")
            return True
        except (ConnectionError, OSError) as e:
            log(f"Connection error while pushing file: {e}", "error")
            return False
        except Exception as e:
            log(f"Error pushing file: {e}", "error")
            return False
        finally:
            self._disconnect()
    
    def pull_file(self, remote_path, local_path):
        if not self._connect():
            return False
        
        try:
            local_dir = os.path.dirname(local_path)
            if local_dir and not os.path.exists(local_dir):
                os.makedirs(local_dir, exist_ok=True)
                log(f"Created local directory: {local_dir}", "info")
            
            log(f"Pulling file: {remote_path} -> {local_path}", "info")
            self.afc_client.pull_file(remote_path, local_path)
            log(f"Successfully pulled file to {local_path}", "success")
            return True
        except (ConnectionError, OSError) as e:
            log(f"Connection error while pulling file: {e}", "error")
            return False
        except Exception as e:
            log(f"Error pulling file: {e}", "error")
            return False
        finally:
            self._disconnect()
    
    def remove_file(self, remote_path, force=False):
        if not self._connect():
            return False
        
        try:
            log(f"Removing file: {remote_path}", "info")
            self.afc_client.remove(remote_path, force=force)
            log(f"Successfully removed {remote_path}", "success")
            return True
        except (ConnectionError, OSError) as e:
            log(f"Connection error while removing file: {e}", "error")
            return False
        except Exception as e:
            log(f"Error removing file: {e}", "error")
            return False
        finally:
            self._disconnect()
    
    def __enter__(self):
        self._connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self._disconnect()
