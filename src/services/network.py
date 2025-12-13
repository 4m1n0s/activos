"""Network service for making API calls."""

import requests
from utils.helpers import log


class Network:
    """Responsible for making API calls."""
    
    API_URL = "http://127.0.0.1:5000"
    
    def authorize(self, serial: str):
        """Check if device is authorized for activation.
        
        Args:
            serial: Device serial number
            
        Returns:
            dict: Dictionary with keys:
                - 'authorized' (bool): True if device is authorized, False otherwise
                - 'status' (str): Status from API ('authorized' or 'not_authorized')
                - 'message' (str): Message from API
                - 'error' (str, optional): Error message if request failed
        """
        try:
            response = requests.post(
                f"{self.API_URL}/authorize",
                json={"serial": serial},
                timeout=10
            )
            
            # Parse JSON response
            data = response.json()
            
            # Check if authorized based on status code and response status
            is_authorized = response.status_code == 200 and data.get('status') == 'authorized'
            
            return {
                'authorized': is_authorized,
                'status': data.get('status', 'unknown'),
                'message': data.get('message', ''),
                'serial': data.get('serial', serial)
            }
        except requests.exceptions.Timeout:
            log("Authorization request timed out", "error")
            return {
                'authorized': False,
                'status': 'error',
                'message': 'Request timed out',
                'error': 'Connection timeout'
            }
        except requests.exceptions.RequestException as e:
            log(f"Authorization request failed: {e}", "error")
            return {
                'authorized': False,
                'status': 'error',
                'message': 'Failed to connect to authorization server',
                'error': str(e)
            }
        except Exception as e:
            log(f"Error parsing authorization response: {e}", "error")
            return {
                'authorized': False,
                'status': 'error',
                'message': 'Invalid response from server',
                'error': str(e)
            }

