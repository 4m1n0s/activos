from colorama import Fore
from utils.helpers import run_binary
from PyQt5 import QtWidgets, QtGui, QtCore

class AppWindow:

    def __init__(self):
        # Widget references
        self.main_window = None
        self.stacked_widget = None
        self.intro_widget = None
        self.device_widget = None
        self.done_widget = None
        
        self.labels = {}
        self.activate_button = None
        self.output = None

        self.device_info = {}
        self.device_timer = None

    def setup_ui(self, main_window: QtWidgets.QMainWindow):
        self.main_window = main_window
        main_window.setWindowTitle("Activos A12+")
        main_window.setFixedSize(600, 400)

        # Central widget
        central_widget = QtWidgets.QWidget()
        main_window.setCentralWidget(central_widget)

        # Stacked widget for multiple screens
        self.stacked_widget = QtWidgets.QStackedWidget()
        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.stacked_widget)
        central_widget.setLayout(layout)

        # Build each screen
        self._build_intro_screen()
        self._build_device_screen()
        self._build_done_screen()

        # Show intro by default
        self.stacked_widget.setCurrentWidget(self.intro_widget)

        # Start periodic device detection
        self.device_timer = QtCore.QTimer()
        self.device_timer.timeout.connect(self.check_device)
        self.device_timer.start(4000)  # check every 4 seconds

    def log(self, text: str, type: str = "info"):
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

    # ---------------- Device Detection ---------------- #
    def check_device(self):
        """Check if a device is connected and switch to device screen if so."""
        self.log("Detecting Device...", "info")
        code, out, err = run_binary("ideviceinfo")
        if code == 0:
            self.log("Device Connected!", "success")
            self.detect_device()
            self.stacked_widget.setCurrentWidget(self.device_widget)
            # Stop timer once a device is found
            self.device_timer.stop()
        else:
            self.log(f"No device detected. Error: {err or 'Unknown'}", "warning")

    def detect_device(self):
        """Read device info and store it."""
        code, out, err = run_binary("ideviceinfo")
        if code != 0:
            self.log(f"Device not found. Error: {err or 'Unknown'}", "error")
            return
        
        info = {}
        for line in out.splitlines():
            if ": " in line:
                key, val = line.split(": ", 1)
                info[key.strip()] = val.strip()
        self.device_info = info

    # ---------------- Screen Builders ---------------- #
    def _build_intro_screen(self):
        self.intro_widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(QtCore.Qt.AlignCenter)

        title = QtWidgets.QLabel("Welcome to Activos A12+")
        title.setAlignment(QtCore.Qt.AlignCenter)
        title.setFont(QtGui.QFont("Arial", 14, QtGui.QFont.Bold))
        layout.addWidget(title)

        subtitle = QtWidgets.QLabel("To start, connect your iDevice")
        subtitle.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(subtitle)

        start_button = QtWidgets.QPushButton("Start")
        start_button.setFixedHeight(40)
        start_button.clicked.connect(lambda: self.stacked_widget.setCurrentWidget(self.device_widget))
        layout.addWidget(start_button)

        self.intro_widget.setLayout(layout)
        self.stacked_widget.addWidget(self.intro_widget)

    def _build_device_screen(self):
        self.device_widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(QtCore.Qt.AlignTop)

        # Device info labels
        info_fields = ["UDID", "Product Type", "iOS Version"]
        for field in info_fields:
            lbl = QtWidgets.QLabel(f"{field}: ")
            lbl.setFont(QtGui.QFont("Arial", 11))
            layout.addWidget(lbl)
            self.labels[field] = lbl

        # Activation button
        self.activate_button = QtWidgets.QPushButton("Get iPhone Info")
        self.activate_button.setFixedHeight(40)
        self.activate_button.clicked.connect(self.get_info)
        layout.addWidget(self.activate_button)

        # Output TextEdit
        self.output = QtWidgets.QTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)

        self.device_widget.setLayout(layout)
        self.stacked_widget.addWidget(self.device_widget)

    def _build_done_screen(self):
        self.done_widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(QtCore.Qt.AlignCenter)

        done_label = QtWidgets.QLabel("Done!")
        done_label.setFont(QtGui.QFont("Arial", 16, QtGui.QFont.Bold))
        done_label.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(done_label)

        back_button = QtWidgets.QPushButton("Back to Home")
        back_button.setFixedHeight(40)
        back_button.clicked.connect(lambda: self.stacked_widget.setCurrentWidget(self.intro_widget))
        layout.addWidget(back_button)

        self.done_widget.setLayout(layout)
        self.stacked_widget.addWidget(self.done_widget)

    # ---------------- Functionality ---------------- #
    def get_info(self):
        if self.output is None:
            return

        self.output.setText("Reading device info...\n")

        code, out, err = run_binary("ideviceinfo")

        if code != 0:
            self.output.setText(f"Error:\n{err}")
        else:
            self.output.setText(out)

            lines = out.splitlines()
            for line in lines:
                for field in self.labels:
                    if line.startswith(field):
                        value = line.split(":", 1)[1].strip()
                        self.labels[field].setText(f"{field}: {value}")

        # Optionally switch to done screen
        self.stacked_widget.setCurrentWidget(self.done_widget)
