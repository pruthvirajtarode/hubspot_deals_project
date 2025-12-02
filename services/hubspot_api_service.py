import requests

class HubSpotAPIError(Exception):
    pass

class HubSpotAPI:
    def __init__(self, access_token):
        self.base = "https://api.hubapi.com/crm/v3/objects/deals"
        self.token = access_token

    def _headers(self):
        return {"Authorization": f"Bearer {self.token}"}

    def validate_token(self):
        url = f"{self.base}?limit=1"
        r = requests.get(url, headers=self._headers())
        
        return r.status_code == 200

    def get_deals_page(self, after=None, limit=100, properties=None):
        params = {
            "limit": limit,
            "properties": ",".join(properties)
        }
        if after:
            params["after"] = after

        r = requests.get(self.base, headers=self._headers(), params=params)

        if r.status_code != 200:
            raise HubSpotAPIError(r.text)

        return r.json()
