import sys
from PyQt5 import QtWidgets
from gui.app_window import AppWindow

def main():
    app = QtWidgets.QApplication(sys.argv)
    mainWindow = QtWidgets.QMainWindow()
    appWindow = AppWindow()
    appWindow.setup_ui(mainWindow)
    
    mainWindow.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
