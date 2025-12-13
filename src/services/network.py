"""Network service for making API calls."""

import requests


class Network:
    """Responsible for making API calls."""
    
    API_URL = "https://api.server.com"
    
    def authorize(self, serial: str):
        """Check if device is authorized for activation.
        
        Args:
            serial: Device serial number
            
        Returns:
            bool: True if device is authorized, False otherwise
        """
        try:
            response = requests.post(
                f"{self.API_URL}/authorize",
                json={"serial": serial},
                timeout=10
            )
            response.raise_for_status()
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False

