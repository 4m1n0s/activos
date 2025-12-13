import sys
from PyQt5 import QtWidgets
from gui.app_window import AppWindow

def main():
    app = QtWidgets.QApplication(sys.argv)
    main_window = QtWidgets.QMainWindow()
    app_window = AppWindow()
    app_window.setup_ui(main_window)
    
    main_window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
