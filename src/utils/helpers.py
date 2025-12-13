import os
import sys
import platform
import subprocess
from colorama import Fore


def get_base_path():
    """
    Returns the base path for the app.
    Works both in development and PyInstaller onefile mode.
    """
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..")
    )


def get_platform_folder():
    system = platform.system().lower()

    if system == "darwin":
        return "macos"
    elif system == "windows":
        return "windows"
    elif system == "linux":
        return "linux"
    else:
        raise RuntimeError(f"Unsupported OS: {system}")


def get_binary_path(binary_name):
    """
    Dynamically resolve a binary inside /bin based on OS.

    Example:
        get_binary_path("ideviceinfo")
        get_binary_path("irecovery")
    """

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
    """
    Run any binary from the /bin directory.

    Example:
        run_binary("ideviceinfo")
        run_binary("ideviceinfo", ["-k", "ProductVersion"])
    """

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

        return result.returncode, result.stdout, result.stderr,

    except subprocess.TimeoutExpired:
        return -1, "", "Command timed out"

    except Exception as e:
        return -1, "", str(e)


def log(text: str, type: str = "info"):
    """Log a message with color formatting."""
    if type == "info":
        print(f"[{Fore.CYAN}i{Fore.RESET}]: {text}")
    elif type in ["warning", "warn"]:
        print(f"[{Fore.YELLOW}⚠{Fore.RESET}]: {text}")
    elif type == "error":
        print(f"[{Fore.RED}✗{Fore.RESET}]: {text}")    
    elif type == "success":
        print(f"[{Fore.GREEN}✓{Fore.RESET}]: {text}")    
    elif type == "progress":
        print(f"[⏳]: {text}")   
    else:
        print(text)


def detect_device():
    """Read device info and return it as a dictionary."""
    code, out, err = run_binary("ideviceinfo")
    if code != 0:
        log(f"Device not found. Error: {err or 'Unknown'}", "error")
        return {}
    
    info = {}
    for line in out.splitlines():
        if ": " in line:
            key, val = line.split(": ", 1)
            info[key.strip()] = val.strip()
    return info
