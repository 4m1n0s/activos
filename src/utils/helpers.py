import os
import sys
import platform
import subprocess
import json
from colorama import Fore


def base_path():
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..")
    )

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
