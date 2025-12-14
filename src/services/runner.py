import os
import sys
import json
import platform
import subprocess
from utils.helpers import base_path


class Runner:
    def platform(self):
        system_name = platform.system().lower()

        if system_name == "darwin":
            return "macos"
        elif system_name == "windows":
            return "windows"
        elif system_name == "linux":
            return "linux"
        else:
            raise RuntimeError(f"Unsupported OS: {system_name}")

    def run(self, binary_name, args=None, timeout=10, operation=None):
        if args is None:
            args = []
        
        if binary_name == "ideviceinfo":
            if operation is None:
                operation = binary_name
            return self.run_mobile(operation, args, timeout)
        
        returncode, stdout, stderr = self.run_binary(binary_name, args, timeout)
        
        if returncode == 0:
            return returncode, stdout, stderr
        
        if operation is None:
            operation = binary_name
        
        return self.run_mobile(operation, args, timeout)

    def run_binary(self, binary_name, args=None, timeout=10):
        if args is None:
            args = []
        
        platform_name = self.platform()
        
        if platform_name == "windows" and not binary_name.endswith(".exe"):
            binary_name += ".exe"
        
        base_path_value = base_path()
        binary_path = os.path.join(
            base_path_value,
            "bin",
            platform_name,
            binary_name
        )
        
        if not os.path.exists(binary_path):
            raise FileNotFoundError(f"Binary not found: {binary_path}")
        
        try:
            result = subprocess.run(
                [binary_path] + args,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout
            )
            
            return result.returncode, result.stdout, result.stderr
        
        except subprocess.TimeoutExpired:
            return -1, "", "Command timed out"
        
        except Exception as error:
            return -1, "", str(error)

    def run_mobile(self, operation, args=None, timeout=10):
        if args is None:
            args = []
        
        if operation == "ideviceinfo":
            return self._ideviceinfo(args, timeout)
        
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pymobiledevice3", operation] + args,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout
            )
            
            return result.returncode, result.stdout, result.stderr
        
        except subprocess.TimeoutExpired:
            return -1, "", "Command timed out"
        
        except Exception as error:
            return -1, "", str(error)
    
    
    def _ideviceinfo(self, args=None, timeout=10):
        if args is None:
            args = []
        
        mobile_args = []
        udid = None
        
        i = 0
        while i < len(args):
            if args[i] == "-u" and i + 1 < len(args):
                udid = args[i + 1]
                i += 2
            else:
                i += 1
        
        if udid:
            mobile_args = ["--udid", udid]
        
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pymobiledevice3", "lockdown", "info"] + mobile_args,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout
            )
            
            if result.returncode != 0:
                return result.returncode, result.stdout, result.stderr
            
            try:
                device_info = json.loads(result.stdout)
                return result.returncode, result.stdout, result.stderr
            except json.JSONDecodeError:
                return -1, "", f"Failed to parse device info: {result.stdout}"
        
        except subprocess.TimeoutExpired:
            return -1, "", "Command timed out"
        
        except Exception as error:
            return -1, "", str(error)
    