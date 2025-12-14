# import traceback
# from PyQt5 import QtCore
# from utils.helpers import log
# from services.device import Device
# from services.extractor import Extractor


# class ActivationWorker(QtCore.QThread):
#     progress_updated = QtCore.pyqtSignal(int, str)
#     activation_finished = QtCore.pyqtSignal(bool, str)
#     guid_extracted = QtCore.pyqtSignal(str)
    
#     def __init__(self, device_service: Device):
#         super().__init__()
#         self.device_service = device_service
#         self.is_running = True
#         self.extractor = Extractor(device_service, lambda: self.is_running)
    
#     def run(self):
#         try:
#             log("Starting PHASE 1: Extract GUID", "info")
#             self.progress_updated.emit(0, "Starting GUID extraction...")
            
#             guid = self.extractor.extract(
#                 max_attempts=4,
#                 progress_callback=self._on_progress
#             )
            
#             if guid:
#                 log(f"Successfully extracted GUID: {guid}", "success")
#                 self.guid_extracted.emit(guid)
#                 self.progress_updated.emit(100, "GUID extracted successfully")
#                 self.activation_finished.emit(True, "GUID extraction completed")
#             else:
#                 log("Failed to extract GUID", "error")
#                 self.activation_finished.emit(False, "Failed to extract GUID")
                
#         except Exception as e:
#             error_message = str(e)
#             log(f"GUID extraction error: {error_message}", "error")
#             traceback.print_exc()
#             self.activation_finished.emit(False, error_message)
    
#     def _on_progress(self, progress, message):
#         self.progress_updated.emit(progress, message)
    
#     def stop(self):
#         self.is_running = False


# class Activator:
    
#     def __init__(self):
#         self.worker = None
#         self.device_service = None
    
#     def run(self, device_service: Device, progress_callback=None, completion_callback=None):
#         self.device_service = device_service
        
#         self.worker = ActivationWorker(device_service)
        
#         if progress_callback:
#             self.worker.progress_updated.connect(progress_callback)
        
#         if completion_callback:
#             self.worker.activation_finished.connect(lambda success, message: completion_callback(success, message))
        
#         log("Starting device activation process", "info")
#         self.worker.start()
    
#     def stop(self):
#         if self.worker:
#             self.worker.stop()
#             self.worker.wait()

class Activator:
    pass