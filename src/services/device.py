"""Device service for communication with devices."""

from utils.helpers import run_binary, log
from services.network import Network


class Device:
    """Responsible for communication with device."""
    
    # Supported iOS versions for activation
    SUPPORTED_IOS_VERSIONS = ["26.1", "18.7.2"]
    
    # Cached device models mapping ProductType to device name
    CACHED_MODELS = {
        # --- iPhone 16 Series (2024) ---
        "iPhone17,4": "iPhone 16 Plus",
        "iPhone17,3": "iPhone 16 Pro Max",
        "iPhone17,2": "iPhone 16 Pro",
        "iPhone17,1": "iPhone 16 Plus",
        "iPhone16,4": "iPhone 16",
        "iPhone16,3": "iPhone 16",

        # --- iPhone 15 Series (2023) ---
        "iPhone16,2": "iPhone 15 Pro Max",
        "iPhone16,1": "iPhone 15 Pro",
        "iPhone15,7": "iPhone 15 Plus",
        "iPhone15,6": "iPhone 15",
        "iPhone15,4": "iPhone 15",
        "iPhone15,5": "iPhone 15 Plus",

        # --- iPhone 14 Series / 13 Refresh (2022) ---
        "iPhone14,8": "iPhone 14 Plus",
        "iPhone14,7": "iPhone 14",
        "iPhone14,6": "iPhone SE (3rd generation)",

        # --- iPhone 13 Series (2021) ---
        "iPhone14,5": "iPhone 13",
        "iPhone14,4": "iPhone 13 mini",
        "iPhone14,3": "iPhone 13 Pro Max",
        "iPhone14,2": "iPhone 13 Pro",

        # --- iPhone 12 Series (2020) ---
        "iPhone13,4": "iPhone 12 Pro Max",
        "iPhone13,3": "iPhone 12 Pro",
        "iPhone13,2": "iPhone 12",
        "iPhone13,1": "iPhone 12 mini",

        # --- iPhone 11 Series (2019) ---
        "iPhone12,5": "iPhone 11 Pro Max",
        "iPhone12,3": "iPhone 11 Pro",
        "iPhone12,1": "iPhone 11",
        "iPhone11,8": "iPhone XR",
        "iPhone11,6": "iPhone XS Max",
        "iPhone11,4": "iPhone XS Max (China)",
        "iPhone11,2": "iPhone XS",

        # --- iPhone X / 8 Series (2017) ---
        "iPhone10,6": "iPhone X",
        "iPhone10,3": "iPhone X",
        "iPhone10,5": "iPhone 8 Plus",
        "iPhone10,2": "iPhone 8 Plus",
        "iPhone10,4": "iPhone 8",
        "iPhone10,1": "iPhone 8",

        # --- iPhone 7 Series (2016) ---
        "iPhone9,4": "iPhone 7 Plus",
        "iPhone9,2": "iPhone 7 Plus",
        "iPhone9,3": "iPhone 7",
        "iPhone9,1": "iPhone 7",

        # --- iPhone SE 1 & 2 ---
        "iPhone12,8": "iPhone SE (2nd generation)",
        "iPhone8,4": "iPhone SE (1st generation)",

        # --- iPhone 6S / 6 Series ---
        "iPhone8,2": "iPhone 6s Plus",
        "iPhone8,1": "iPhone 6s",
        "iPhone7,2": "iPhone 6",
        "iPhone7,1": "iPhone 6 Plus",

        # --- iPhone 5 / 5S / 5C ---
        "iPhone6,2": "iPhone 5s",
        "iPhone6,1": "iPhone 5s",
        "iPhone5,4": "iPhone 5c",
        "iPhone5,3": "iPhone 5c",
        "iPhone5,2": "iPhone 5",
        "iPhone5,1": "iPhone 5",

        # --- iPhone 4 / 4S ---
        "iPhone4,1": "iPhone 4s",
        "iPhone3,3": "iPhone 4",
        "iPhone3,2": "iPhone 4 (GSM Rev A)",
        "iPhone3,1": "iPhone 4",

        # --- iPhone 3GS / 3G ---
        "iPhone2,1": "iPhone 3GS",
        "iPhone1,2": "iPhone 3G",

        # --- iPhone Original ---
        "iPhone1,1": "iPhone",

        # --- iPad Pro 13" / 11" (M4, 2024) ---
        "iPad16,6": "iPad Pro 13-inch (M4)",
        "iPad16,4": "iPad Pro 11-inch (M4)",
        "iPad16,5": "iPad Pro 13-inch (M4, Wi-Fi+Cellular)",
        "iPad16,3": "iPad Pro 11-inch (M4, Wi-Fi+Cellular)",

        # --- iPad Pro (M2, 2022) ---
        "iPad14,5": "iPad Pro 12.9-inch (6th generation, M2)",
        "iPad14,6": "iPad Pro 12.9-inch (6th generation, M2, Wi-Fi+Cellular)",
        "iPad14,3": "iPad Pro 11-inch (4th generation, M2)",
        "iPad14,4": "iPad Pro 11-inch (4th generation, M2, Wi-Fi+Cellular)",

        # --- iPad Pro (M1, 2021) ---
        "iPad13,8": "iPad Pro 12.9-inch (5th generation, M1)",
        "iPad13,9": "iPad Pro 12.9-inch (5th generation, M1, Wi-Fi+Cellular)",
        "iPad13,6": "iPad Pro 11-inch (3rd generation, M1)",
        "iPad13,7": "iPad Pro 11-inch (3rd generation, M1, Wi-Fi+Cellular)",

        # --- iPad Pro (2020) ---
        "iPad8,12": "iPad Pro 12.9-inch (4th generation)",
        "iPad8,11": "iPad Pro 12.9-inch (4th generation, Wi-Fi+Cellular)",
        "iPad8,10": "iPad Pro 11-inch (2nd generation)",
        "iPad8,9": "iPad Pro 11-inch (2nd generation, Wi-Fi+Cellular)",

        # --- iPad Pro (2018) ---
        "iPad8,8": "iPad Pro 12.9-inch (3rd generation)",
        "iPad8,7": "iPad Pro 12.9-inch (3rd generation, Wi-Fi+Cellular)",
        "iPad8,6": "iPad Pro 11-inch (1st generation)",
        "iPad8,5": "iPad Pro 11-inch (1st generation, Wi-Fi+Cellular)",

        # --- iPad Pro (2017) ---
        "iPad7,4": "iPad Pro 10.5-inch",
        "iPad7,3": "iPad Pro 10.5-inch (Wi-Fi+Cellular)",
        "iPad7,2": "iPad Pro 12.9-inch (2nd generation)",
        "iPad7,1": "iPad Pro 12.9-inch (2nd generation, Wi-Fi+Cellular)",

        # --- iPad Pro (2015) ---
        "iPad6,8": "iPad Pro 12.9-inch (1st generation)",
        "iPad6,7": "iPad Pro 12.9-inch (1st generation, Wi-Fi+Cellular)",
        "iPad6,4": "iPad Pro 9.7-inch",
        "iPad6,3": "iPad Pro 9.7-inch (Wi-Fi+Cellular)",

        # --- iPad Air 5 (2022) ---
        "iPad13,1": "iPad Air (5th generation)",
        "iPad13,2": "iPad Air (5th generation, Wi-Fi+Cellular)",

        # --- iPad Air 4 (2020) ---
        "iPad13,16": "iPad Air (4th generation)",
        "iPad13,17": "iPad Air (4th generation, Wi-Fi+Cellular)",

        # --- iPad Air 3 (2019) ---
        "iPad11,4": "iPad Air (3rd generation, Wi-Fi+Cellular)",
        "iPad11,3": "iPad Air (3rd generation)",

        # --- iPad Air 2 (2014) ---
        "iPad5,4": "iPad Air 2",
        "iPad5,3": "iPad Air 2",

        # --- iPad Air (2013) ---
        "iPad4,2": "iPad Air",
        "iPad4,3": "iPad Air",
        "iPad4,1": "iPad Air",
        
        # --- iPad mini 6 (2021) ---
        "iPad14,1": "iPad mini (6th generation)",
        "iPad14,2": "iPad mini (6th generation, Wi-Fi+Cellular)",
        
        # --- iPad mini 5 (2019) ---
        "iPad11,1": "iPad mini (5th generation)",
        "iPad11,2": "iPad mini (5th generation, Wi-Fi+Cellular)",
        
        # --- iPad mini 4 (2015) ---
        "iPad5,2": "iPad mini 4",
        "iPad5,1": "iPad mini 4",
        
        # --- iPad mini 3 (2014) ---
        "iPad4,9": "iPad mini 3",
        "iPad4,8": "iPad mini 3",
        "iPad4,7": "iPad mini 3",
        
        # --- iPad mini 2 (2013) ---
        "iPad4,6": "iPad mini 2",
        "iPad4,5": "iPad mini 2",
        "iPad4,4": "iPad mini 2",
        
        # --- iPad mini 1 (2012) ---
        "iPad2,7": "iPad mini",
        "iPad2,6": "iPad mini",
        "iPad2,5": "iPad mini",

        # --- iPad 10 (2022) ---
        "iPad13,18": "iPad (10th generation)",
        "iPad13,19": "iPad (10th generation, Wi-Fi+Cellular)",

        # --- iPad 9 (2021) ---
        "iPad12,1": "iPad (9th generation)",
        "iPad12,2": "iPad (9th generation, Wi-Fi+Cellular)",

        # --- iPad 8 (2020) ---
        "iPad11,6": "iPad (8th generation)",
        "iPad11,7": "iPad (8th generation, Wi-Fi+Cellular)",

        # --- iPad 7 (2019) ---
        "iPad7,12": "iPad (7th generation)",
        "iPad7,11": "iPad (7th generation, Wi-Fi+Cellular)",

        # --- iPad 6 (2018) ---
        "iPad7,6": "iPad (6th generation)",
        "iPad7,5": "iPad (6th generation, Wi-Fi+Cellular)",

        # --- iPad 5 (2017) ---
        "iPad6,12": "iPad (5th generation)",
        "iPad6,11": "iPad (5th generation, Wi-Fi+Cellular)",

        # --- iPad 4 (2012) ---
        "iPad3,6": "iPad (4th generation)",
        "iPad3,5": "iPad (4th generation, Wi-Fi+Cellular)",
        "iPad3,4": "iPad (4th generation)",

        # --- iPad 3 (2012) ---
        "iPad3,3": "iPad (3rd generation)",
        "iPad3,2": "iPad (3rd generation, Wi-Fi+Cellular)",
        "iPad3,1": "iPad (3rd generation)",

        # --- iPad 2 ---
        "iPad2,4": "iPad 2 (Rev A)",
        "iPad2,3": "iPad 2 (Wi-Fi+Cellular)",
        "iPad2,2": "iPad 2 (GSM)",
        "iPad2,1": "iPad 2",

        # --- iPad 1 ---
        "iPad1,1": "iPad"
    }
    
    def __init__(self):
        self.device_info = {}
        self.network = Network()
    
    def is_connected(self):
        """Check if a device is connected.
        
        Returns:
            bool: True if device is connected, False otherwise
        """
        code, out, err = run_binary("ideviceinfo")
        return code == 0
    
    def get_model_name(self, product_type):
        """Get device model name from ProductType.
        
        Args:
            product_type: ProductType string (e.g., "iPhone14,2")
            
        Returns:
            str: Device model name, or "Unknown Device" if not found
        """
        if not product_type or product_type == "N/A":
            return "Unknown Device"
        
        return self.CACHED_MODELS.get(product_type, "Unknown Device")
    
    def get_device_info(self, check_authorization: bool = False):
        """Get device information without authorization check.
        
        Args:
            check_authorization: If True, also perform authorization check
            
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
        
        # Determine device model name from ProductType
        product_type = info.get('ProductType', '')
        model_name = self.get_model_name(product_type)
        
        # Set DeviceName to the model name (overriding if it exists)
        info['DeviceName'] = model_name
        
        # Determine support status
        ios_version = info.get('ProductVersion', '')
        info['IsSupported'] = self.is_supported(ios_version)
        
        # Check device authorization only if requested
        if check_authorization:
            serial = info.get('SerialNumber', '')
            if serial:
                log(f"Checking authorization for device: {serial}", "info")
                auth_result = self.network.authorize(serial)
                info['AuthorizationStatus'] = auth_result.get('status', 'unknown')
                info['IsAuthorized'] = auth_result.get('authorized', False)
                info['AuthorizationMessage'] = auth_result.get('message', '')
                
                if auth_result.get('authorized'):
                    log(f"Device {serial} is authorized", "success")
                else:
                    log(f"Device {serial} is not authorized: {auth_result.get('message', 'Unknown error')}", "warning")
            else:
                log("No serial number found, skipping authorization check", "warning")
                info['IsAuthorized'] = False
                info['AuthorizationStatus'] = 'error'
                info['AuthorizationMessage'] = 'No serial number available'
        else:
            # Preserve existing authorization info if available
            if self.device_info:
                info['IsAuthorized'] = self.device_info.get('IsAuthorized', False)
                info['AuthorizationStatus'] = self.device_info.get('AuthorizationStatus', 'unknown')
                info['AuthorizationMessage'] = self.device_info.get('AuthorizationMessage', '')
            else:
                info['IsAuthorized'] = False
                info['AuthorizationStatus'] = 'unknown'
                info['AuthorizationMessage'] = ''
        
        self.device_info = info
        return info
    
    def detect(self):
        """Detect and retrieve device information with authorization check.
        
        Returns:
            dict: Dictionary containing device information, or empty dict if not found
        """
        return self.get_device_info(check_authorization=True)
    
    def get_info(self):
        """Get the cached device information.
        
        Returns:
            dict: Dictionary containing device information
        """
        return self.device_info
    
    def is_supported(self, ios_version=None):
        """Check if device is supported for activation.
        
        Args:
            ios_version: iOS version string (e.g., "18.7.2"). If None, uses device_info.
            
        Returns:
            bool: True if device is supported, False otherwise
        """
        if ios_version is None:
            ios_version = self.device_info.get('ProductVersion', '')
        
        if not ios_version or ios_version == "Unknown":
            return False
        
        return ios_version in self.SUPPORTED_IOS_VERSIONS
    
    def get_support_status(self, ios_version=None):
        """Get support status information.
        
        Args:
            ios_version: iOS version string. If None, uses device_info.
            
        Returns:
            dict: Dictionary with 'supported' (bool) and 'ios_version' (str)
        """
        if ios_version is None:
            ios_version = self.device_info.get('ProductVersion', 'Unknown')
        
        return {
            'supported': self.is_supported(ios_version),
            'ios_version': ios_version
        }

