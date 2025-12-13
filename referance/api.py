from urllib.parse import quote_plus
from config import BASE_API_URL, CHECK_MODEL_URL, CHECK_AUTH_URL,CONTACT_URL,SQL_URL
class Api:
    # For model checking
    def get_api_url(model):
        encoded_model = quote_plus(model)
        return f"{CHECK_MODEL_URL}{encoded_model}"
    
    # For authorization check
    def get_authorization_url(model, serial):
        encoded_model = quote_plus(model)
        encoded_serial = quote_plus(serial)
        return f"{CHECK_AUTH_URL}{encoded_model}&serial={encoded_serial}"

    # For GUID submission
    def get_guid_api_url(model, guid):
        encoded_model = quote_plus(model)
        encoded_guid = quote_plus(guid)
        return f"{BASE_API_URL}registerGuid.php?model={encoded_model}&guid={encoded_guid}"
    
    # For Compatible device folder URL
    def get_device_folder_url(model):
        encoded_model = quote_plus(model)
        return f"{BASE_API_URL}devices/{encoded_model}/"