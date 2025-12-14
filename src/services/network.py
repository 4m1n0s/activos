# import requests
# from utils.helpers import log


# class Network:
    
#     BASE_API_URL = "http://127.0.0.1:5000"
#     REQUEST_TIMEOUT_SECONDS = 10
    
#     def authorize(self, serial_number):
#         try:
#             response = requests.post(
#                 f"{self.BASE_API_URL}/authorize",
#                 json={"serial": serial_number},
#                 timeout=self.REQUEST_TIMEOUT_SECONDS
#             )
            
#             response_data = response.json()
#             is_authorized = response.status_code == 200 and response_data.get('status') == 'authorized'
            
#             return {
#                 'authorized': is_authorized,
#                 'status': response_data.get('status', 'unknown'),
#                 'message': response_data.get('message', ''),
#                 'serial': response_data.get('serial', serial_number)
#             }
#         except requests.exceptions.Timeout:
#             log("Authorization server request timed out", "error")
#             return {
#                 'authorized': False,
#                 'status': 'error',
#                 'message': 'Request timed out',
#                 'error': 'Connection timeout'
#             }
#         except requests.exceptions.RequestException as error:
#             log(f"Failed to connect to authorization server: {error}", "error")
#             return {
#                 'authorized': False,
#                 'status': 'error',
#                 'message': 'Failed to connect to authorization server',
#                 'error': str(error)
#             }
#         except Exception as error:
#             log(f"Invalid response from authorization server: {error}", "error")
#             return {
#                 'authorized': False,
#                 'status': 'error',
#                 'message': 'Invalid response from server',
#                 'error': str(error)
#             }

class Network:
    pass