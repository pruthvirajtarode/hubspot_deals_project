from services.data_source import DataSource
from services.db import Database

class ExtractionService:
    def __init__(self):
        self.db = Database()

    def run_scan(self, access_token, params):
        ds = DataSource(access_token, self.db)

        # validate token
        if not ds.api.validate_token():
            return {"error": "Invalid HubSpot token"}

        result = ds.extract_all_deals()

        # ➤ return deals list to UI
        result["deals"] = self.db.fetch_deals()

        return result
