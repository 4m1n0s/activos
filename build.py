import os
import sys
import platform
import subprocess
import shutil

# ---------------- Configuration ---------------- #
APP_NAME = "Activos"
ENTRY_FILE = "src/main.py"
ICON_FILE = ""
FOLDERS_TO_INCLUDE = [
    "bin"
]
FILES_TO_INCLUDE = [
    # "config.py"
]
HIDDEN_IMPORTS = [
    "PyQt5",
    "requests"
]
COLLECT_ALL_PACKAGES = [
    # "pymobiledevice3"
]
# ------------------------------------------------ #

def get_platform():
    system = platform.system().lower()
    if system == "darwin":
        return "macos"
    elif system == "windows":
        return "windows"
    elif system == "linux":
        return "linux"
    else:
        raise RuntimeError(f"Unsupported platform: {system}")


def clean():
    """Remove build/dist folders and spec file"""
    for folder in ("build", "dist", f"{APP_NAME}.spec"):
        if os.path.exists(folder):
            print(f"[+] Removing {folder}")
            if os.path.isdir(folder):
                shutil.rmtree(folder, ignore_errors=True)
            elif os.path.isfile(folder):
                os.remove(folder)


def build():
    platform_name = get_platform()
    print(f"[+] Building for platform: {platform_name}")

    # ---------------- Prepare --add-binary ---------------- #
    binaries_path = os.path.join("bin", platform_name)
    if not os.path.exists(binaries_path):
        raise RuntimeError(f"Missing binaries folder: {binaries_path}")

    add_binary = f"{binaries_path}{os.pathsep}bin/{platform_name}"

    # ---------------- Prepare --add-data ---------------- #
    add_data_args = []
    for folder in FOLDERS_TO_INCLUDE:
        if os.path.exists(folder):
            add_data_args.extend(["--add-data", f"{folder}{os.pathsep}{folder}"])
        else:
            print(f"[!] Warning: folder not found: {folder}")

    for file in FILES_TO_INCLUDE:
        if os.path.exists(file):
            add_data_args.extend(["--add-data", f"{file}{os.pathsep}."])
        else:
            print(f"[!] Warning: file not found: {file}")

    # ---------------- Prepare --hidden-import ---------------- #
    hidden_import_args = []
    for mod in HIDDEN_IMPORTS:
        hidden_import_args.extend(["--hidden-import", mod])

    # ---------------- Prepare --collect-all ---------------- #
    collect_all_args = []
    for pkg in COLLECT_ALL_PACKAGES:
        collect_all_args.extend(["--collect-all", pkg])

    # ---------------- Build command ---------------- #
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--name", APP_NAME,
        "--onefile",
        "--windowed",
        f"--icon={ICON_FILE}" if ICON_FILE else "",
        "--noupx",
        "--add-binary", add_binary,
        ENTRY_FILE
    ]

    # Combine all optional args
    cmd += add_data_args + hidden_import_args + collect_all_args
    # Remove empty strings (if ICON_FILE is None)
    cmd = [c for c in cmd if c]

    print("[+] Running PyInstaller command:")
    print(" ".join(cmd))
    subprocess.check_call(cmd)


if __name__ == "__main__":
    clean()
    build()
