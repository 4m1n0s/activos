import os
import sys
import platform
import subprocess
from colorama import Fore


def get_base_path():
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..")
    )


def get_platform_folder():
    system_name = platform.system().lower()

    if system_name == "darwin":
        return "macos"
    elif system_name == "windows":
        return "windows"
    elif system_name == "linux":
        return "linux"
    else:
        raise RuntimeError(f"Unsupported OS: {system_name}")


def get_binary_path(binary_name):
    platform_folder = get_platform_folder()

    if platform_folder == "windows" and not binary_name.endswith(".exe"):
        binary_name += ".exe"

    base_path = get_base_path()
    binary_path = os.path.join(
        base_path,
        "bin",
        platform_folder,
        binary_name
    )

    if not os.path.exists(binary_path):
        raise FileNotFoundError(f"Binary not found: {binary_path}")

    return binary_path


def run_binary(binary_name, args=None, timeout=10):
    if args is None:
        args = []

    binary_path = get_binary_path(binary_name)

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


def log(text: str, log_type: str = "info"):
    if log_type == "info":
        print(f"[{Fore.CYAN}i{Fore.RESET}]: {text}")
    elif log_type in ["warning", "warn"]:
        print(f"[{Fore.YELLOW}W{Fore.RESET}]: {text}")
    elif log_type == "error":
        print(f"[{Fore.RED}E{Fore.RESET}]: {text}")    
    elif log_type == "success":
        print(f"[{Fore.GREEN}S{Fore.RESET}]: {text}")    
    elif log_type == "progress":
        print(f"[P]: {text}")   
    else:
        print(text)


def detect_device():
    return_code, stdout, stderr = run_binary("ideviceinfo")
    if return_code != 0:
        error_message = (stderr or 'Unknown error').strip()
        log(f"Device detection failed: {error_message}", "error")
        return {}
    
    device_info = {}
    for line in stdout.splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            device_info[key.strip()] = value.strip()
    return device_info
