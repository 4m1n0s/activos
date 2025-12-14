# import json
# import os
# import time
# from utils.helpers import log, base_path, mobile_operation, get_device_info_with_fallback
# from services.network import Network


# class Device:
    
#     _product_type_to_model_name = None
#     _supported_ios_versions = None
    
#     @classmethod
#     def _load_device_data(cls):
#         if cls._product_type_to_model_name is not None:
#             return
        
#         try:
#             base_path = base_path()
#             possible_paths = [
#                 os.path.join(base_path, "src", "data", "devices.json"),
#                 os.path.join(base_path, "data", "devices.json"),
#                 os.path.join(os.path.dirname(__file__), "..", "data", "devices.json"),
#                 os.path.join(os.path.dirname(__file__), "..", "..", "data", "devices.json")
#             ]
            
#             devices_json_path = None
#             for path in possible_paths:
#                 if os.path.exists(path):
#                     devices_json_path = path
#                     break
            
#             if devices_json_path is None:
#                 log("Failed to locate devices.json configuration file", "error")
#                 cls._product_type_to_model_name = {}
#                 cls._supported_ios_versions = []
#                 return
            
#             with open(devices_json_path, 'r', encoding='utf-8') as file:
#                 data = json.load(file)
#                 cls._product_type_to_model_name = data.get('product_type_to_model_name', {})
#                 cls._supported_ios_versions = data.get('supported_ios_versions', [])
#         except Exception as error:
#             log(f"Failed to load device configuration: {error}", "error")
#             cls._product_type_to_model_name = {}
#             cls._supported_ios_versions = []
    
#     def __init__(self):
#         self._load_device_data()
#         self.cached_device_info = {}
#         self.network = Network()
#         self._last_connection_check = None
#         self._connection_cache_ttl = 1.0
    
#     def is_connected(self, use_cache=True):
#         if use_cache and self._last_connection_check:
#             time_since_check = time.time() - self._last_connection_check
#             if time_since_check < self._connection_cache_ttl and self.cached_device_info:
#                 return bool(self.cached_device_info.get('SerialNumber'))
        
#         try:
#             returncode, device_info, stderr = get_device_info_with_fallback()
#             is_connected = returncode == 0 and device_info is not None
#             if is_connected:
#                 self._last_connection_check = time.time()
#             return is_connected
#         except Exception:
#             return False
    
#     def get_model_name(self, product_type):
#         if not product_type or product_type == "N/A":
#             return "Unknown Device"
#         return self._product_type_to_model_name.get(product_type, "Unknown Device")
    
#     def _get_device_info_from_lockdown(self):
#         try:
#             returncode, device_info, stderr = get_device_info_with_fallback()
#             if returncode != 0 or device_info is None:
#                 log(f"Failed to connect to device: {stderr}", "error")
#                 return {}
#             return device_info
#         except Exception as e:
#             log(f"Failed to connect to device: {e}", "error")
#             return {}
    
#     def _enrich_device_info(self, device_data):
#         product_type = device_data.get('ProductType', '')
#         model_name = self.get_model_name(product_type)
#         device_data['DeviceName'] = model_name
        
#         ios_version = device_data.get('ProductVersion', '')
#         device_data['IsSupported'] = self.is_supported(ios_version)
#         return device_data
    
#     def _apply_authorization_info(self, device_data, authorization_result):
#         device_data['AuthorizationStatus'] = authorization_result.get('status', 'unknown')
#         device_data['IsAuthorized'] = authorization_result.get('authorized', False)
#         device_data['AuthorizationMessage'] = authorization_result.get('message', '')
#         return device_data
    
#     def _check_authorization(self, device_data):
#         serial_number = device_data.get('SerialNumber', '')
#         if not serial_number:
#             log("Skipping authorization check: device serial number not available", "warning")
#             device_data['IsAuthorized'] = False
#             device_data['AuthorizationStatus'] = 'error'
#             device_data['AuthorizationMessage'] = 'No serial number available'
#             return device_data
        
#         log(f"Checking authorization status for device {serial_number}", "info")
#         authorization_result = self.network.authorize(serial_number)
#         device_data = self._apply_authorization_info(device_data, authorization_result)
        
#         if authorization_result.get('authorized'):
#             log(f"Device {serial_number} is authorized for activation", "success")
#         else:
#             error_message = authorization_result.get('message', 'Unknown error')
#             log(f"Device {serial_number} authorization failed: {error_message}", "warning")
        
#         return device_data
    
#     def _preserve_authorization_info(self, device_data):
#         if self.cached_device_info:
#             device_data['IsAuthorized'] = self.cached_device_info.get('IsAuthorized', False)
#             device_data['AuthorizationStatus'] = self.cached_device_info.get('AuthorizationStatus', 'unknown')
#             device_data['AuthorizationMessage'] = self.cached_device_info.get('AuthorizationMessage', '')
#         else:
#             device_data['IsAuthorized'] = False
#             device_data['AuthorizationStatus'] = 'unknown'
#             device_data['AuthorizationMessage'] = ''
#         return device_data
    
#     def get_device_info(self, check_authorization=False):
#         device_data = self._get_device_info_from_lockdown()
#         if not device_data:
#             self._last_connection_check = time.time()
#             return {}
        
#         device_data = self._enrich_device_info(device_data)
        
#         if check_authorization:
#             device_data = self._check_authorization(device_data)
#         else:
#             device_data = self._preserve_authorization_info(device_data)
        
#         self.cached_device_info = device_data
#         self._last_connection_check = time.time()
#         return device_data
    
#     def get_serial_number_only(self):
#         try:
#             returncode, device_info, stderr = get_device_info_with_fallback()
#             if returncode != 0 or device_info is None:
#                 return None
            
#             serial = device_info.get('SerialNumber')
#             if serial:
#                 self._last_connection_check = time.time()
#             return serial
#         except Exception:
#             return None
    
#     def detect(self):
#         return self.get_device_info(check_authorization=True)
    
#     def get_info(self):
#         return self.cached_device_info
    
#     def get_udid(self):
#         if not self.cached_device_info:
#             self.get_device_info()
#         return self.cached_device_info.get('UniqueDeviceID', '')
    
#     def is_supported(self, ios_version=None):
#         if ios_version is None:
#             ios_version = self.cached_device_info.get('ProductVersion', '')
        
#         if not ios_version or ios_version == "Unknown":
#             return False
        
#         return ios_version in self._supported_ios_versions
    
#     def get_support_status(self, ios_version=None):
#         if ios_version is None:
#             ios_version = self.cached_device_info.get('ProductVersion', 'Unknown')
        
#         return {
#             'supported': self.is_supported(ios_version),
#             'ios_version': ios_version
#         }
    
#     def get_afc_service(self):
#         from services.afc import AfcService
#         return AfcService(self)

class Device:
    pass