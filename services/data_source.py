import time
import os
from services.hubspot_api_service import HubSpotAPI, HubSpotAPIError

CHECKPOINT_PAGES = int(os.getenv("CHECKPOINT_PAGES", 5))

class DataSource:
    def __init__(self, access_token, db, properties=None):
        self.api = HubSpotAPI(access_token)
        self.db = db
        self.properties = properties or ["dealname", "amount", "dealstage", "closedate"]

    def extract_all_deals(self):
        after = None
        pages = 0
        extracted = 0

        while True:
            try:
                resp = self.api.get_deals_page(after=after, limit=100, properties=self.properties)
            except HubSpotAPIError as e:
                return {"error": str(e)}

            results = resp.get("results", [])
            for item in results:
                self._save(item)
                extracted += 1

            paging = resp.get('paging', {})
            next_cursor = paging.get("next", {}).get("after")

            pages += 1
            if pages % CHECKPOINT_PAGES == 0:
                self.db.save_checkpoint(next_cursor)

            if not next_cursor:
                break

            after = next_cursor
            time.sleep(0.05)

        return {"extracted": extracted}

    def _save(self, item):
        props = item.get("properties", {})

        record = {
            "id": item.get("id"),
            "dealname": props.get("dealname"),
            "amount": props.get("amount"),
            "dealstage": props.get("dealstage"),
            "closedate": props.get("closedate")
        }

        self.db.insert_deal(record)
