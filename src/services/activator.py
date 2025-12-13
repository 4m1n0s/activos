from PyQt5 import QtCore
from utils.helpers import log


class Activator:
    
    PROGRESS_UPDATE_INTERVAL_MS = 100
    INITIAL_PROGRESS_INCREMENT = 2.0
    MEDIUM_PROGRESS_INCREMENT = 1.5
    SLOW_PROGRESS_INCREMENT = 1.0
    FINAL_PROGRESS_INCREMENT = 0.5
    INITIAL_THRESHOLD = 20
    MEDIUM_THRESHOLD = 60
    FINAL_THRESHOLD = 90
    MAX_PROGRESS = 100
    
    def __init__(self):
        self.progress_timer = None
        self.current_progress = 0
        self.on_progress_update = None
        self.on_completion = None
        self.current_status = ""
    
    def run(self, progress_callback=None, completion_callback=None):
        self.current_progress = 0
        self.on_progress_update = progress_callback
        self.on_completion = completion_callback
        
        log("Starting device activation process", "info")
        
        self.progress_timer = QtCore.QTimer()
        self.progress_timer.timeout.connect(self._update_progress)
        self.progress_timer.start(self.PROGRESS_UPDATE_INTERVAL_MS)
    
    def _get_status_message(self, progress):
        """Get status message based on progress percentage"""
        if progress < 10:
            return "Initializing activation process..."
        elif progress < 20:
            return "Connecting to device..."
        elif progress < 40:
            return "Preparing activation files..."
        elif progress < 60:
            return "Uploading activation data..."
        elif progress < 80:
            return "Processing activation..."
        elif progress < 95:
            return "Finalizing activation..."
        else:
            return "Activation completed!"
    
    def _update_progress(self):
        if self.current_progress < self.INITIAL_THRESHOLD:
            self.current_progress += self.INITIAL_PROGRESS_INCREMENT
        elif self.current_progress < self.MEDIUM_THRESHOLD:
            self.current_progress += self.MEDIUM_PROGRESS_INCREMENT
        elif self.current_progress < self.FINAL_THRESHOLD:
            self.current_progress += self.SLOW_PROGRESS_INCREMENT
        else:
            self.current_progress += self.FINAL_PROGRESS_INCREMENT
        
        if self.current_progress >= self.MAX_PROGRESS:
            self.current_progress = self.MAX_PROGRESS
            self.progress_timer.stop()
            log("Device activation completed successfully", "success")
            
            if self.on_completion:
                self.on_completion()
        else:
            self.current_status = self._get_status_message(self.current_progress)
            if self.on_progress_update:
                self.on_progress_update(int(self.current_progress), self.current_status)
