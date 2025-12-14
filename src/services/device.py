import os
import json
from utils.helpers import log, base_path
from services.runner import Runner
from services.network import Network

class Device:
    _product_type_to_model_name = None
    _supported_ios_versions = None
    
    @classmethod
    def _load_device_data(cls):
        if cls._product_type_to_model_name is not None:
            return
        
        try:
            base_path_value = base_path()
            possible_paths = [
                os.path.join(base_path_value, "src", "data", "devices.json"),
                os.path.join(base_path_value, "data", "devices.json"),
                os.path.join(os.path.dirname(__file__), "..", "data", "devices.json"),
                os.path.join(os.path.dirname(__file__), "..", "..", "data", "devices.json")
            ]
            
            devices_json_path = None
            for path in possible_paths:
                if os.path.exists(path):
                    devices_json_path = path
                    break
            
            if devices_json_path is None:
                log("Failed to locate devices.json configuration file", "error")
                cls._product_type_to_model_name = {}
                cls._supported_ios_versions = []
                return
            
            with open(devices_json_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                cls._product_type_to_model_name = data.get('product_type_to_model_name', {})
                cls._supported_ios_versions = data.get('supported_ios_versions', [])
        except Exception as error:
            log(f"Failed to load device configuration: {error}", "error")
            cls._product_type_to_model_name = {}
            cls._supported_ios_versions = []
    
    def __init__(self):
        self._load_device_data()
        self.device_info = {}
        self.runner = Runner()
        self.network = Network()
        self._last_serial = None
    
    def get_model_name(self, product_type):
        if not product_type or product_type == "N/A":
            return "Unknown Device"
        return self._product_type_to_model_name.get(product_type, "Unknown Device")
    
    def is_supported(self, ios_version):
        if not ios_version or not self._supported_ios_versions:
            return False
        return ios_version in self._supported_ios_versions
    
    def _check_authorization(self, device_data):
        serial_number = device_data.get('SerialNumber', '')
        if not serial_number:
            log("Skipping authorization check: device serial number not available", "warning")
            device_data['IsAuthorized'] = False
            device_data['AuthorizationStatus'] = 'error'
            device_data['AuthorizationMessage'] = 'No serial number available'
            return device_data
        
        log(f"Checking authorization status for device {serial_number}", "info")
        authorization_result = self.network.authorize(serial_number)
        device_data['IsAuthorized'] = authorization_result.get('authorized', False)
        device_data['AuthorizationStatus'] = authorization_result.get('status', 'unknown')
        device_data['AuthorizationMessage'] = authorization_result.get('message', '')
        
        if authorization_result.get('authorized'):
            log(f"Device {serial_number} is authorized for activation", "success")
        else:
            error_message = authorization_result.get('message', 'Unknown error')
            log(f"Device {serial_number} authorization failed: {error_message}", "warning")
        
        return device_data
    
    def get_device_info(self, check_authorization=False):
        returncode, stdout, stderr = self.runner.run("ideviceinfo")
        log(f"Device info: {returncode}", "info")
        if returncode != 0:
            self._last_serial = None
            self.device_info = {}
            return {}
        try:
            device_info = json.loads(stdout)
            device_info = self._enrich_device_info(device_info)
            
            current_serial = device_info.get('SerialNumber', '')
            device_changed = self._last_serial is not None and self._last_serial != current_serial
            
            if check_authorization or device_changed or self._last_serial is None:
                device_info = self._check_authorization(device_info)
                self._last_serial = current_serial
            else:
                if self.device_info:
                    device_info['IsAuthorized'] = self.device_info.get('IsAuthorized', False)
                    device_info['AuthorizationStatus'] = self.device_info.get('AuthorizationStatus', 'unknown')
                    device_info['AuthorizationMessage'] = self.device_info.get('AuthorizationMessage', '')
            
            self.device_info = device_info
            return device_info
        except json.JSONDecodeError:
            self._last_serial = None
            self.device_info = {}
            return {}
    
    def _enrich_device_info(self, device_data):
        product_type = device_data.get('ProductType', '')
        model_name = self.get_model_name(product_type)
        device_data['DeviceName'] = model_name
        
        ios_version = device_data.get('ProductVersion', '')
        device_data['IsSupported'] = self.is_supported(ios_version)
        device_data['ActivationState'] = device_data.get('ActivationState', 'Unknown')
        return device_data
    
    def is_connected(self):
        device_info = self.get_device_info()
        return bool(device_info)