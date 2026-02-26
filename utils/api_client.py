import json
from pathlib import Path

class BookingAPIClient:
    def __init__(self, playwright, base_url, headers):
        self.context = playwright.request.new_context(
            base_url=base_url,
            extra_http_headers=headers
        )