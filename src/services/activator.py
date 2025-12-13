"""Activator service for the activation process."""

from PyQt5 import QtCore
from utils.helpers import log


class Activator:
    """Responsible for the activation process."""
    
    def __init__(self):
        self.timer = None
        self.progress = 0
        self.progress_callback = None
        self.completion_callback = None
    
    def run(self, progress_callback=None, completion_callback=None):
        """Run the fake activation process.
        
        Args:
            progress_callback: Callback function that receives progress (0-100) as argument
            completion_callback: Callback function called when activation completes
        """
        self.progress = 0
        self.progress_callback = progress_callback
        self.completion_callback = completion_callback
        
        log("Starting activation process...", "info")
        
        # Create a timer to simulate activation progress
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self._update_progress)
        self.timer.start(100)  # Update every 100ms
    
    def _update_progress(self):
        """Update activation progress incrementally."""
        # Simulate activation steps with varying speeds
        if self.progress < 20:
            self.progress += 2  # Fast initial progress
        elif self.progress < 60:
            self.progress += 1.5  # Medium speed
        elif self.progress < 90:
            self.progress += 1  # Slower as we approach completion
        else:
            self.progress += 0.5  # Very slow near the end
        
        # Ensure progress doesn't exceed 100
        if self.progress >= 100:
            self.progress = 100
            self.timer.stop()
            log("Activation process completed!", "success")
            
            # Call completion callback if provided
            if self.completion_callback:
                self.completion_callback()
        else:
            # Call progress callback if provided
            if self.progress_callback:
                self.progress_callback(int(self.progress))

