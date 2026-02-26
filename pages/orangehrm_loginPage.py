import re
from playwright.sync_api import Page
import json
from pathlib import Path


def get_json_data():
    base = Path(__file__).resolve().parent.parent
    data_path = base / "tests" /"ui" / "data.json"
    with open(data_path, "r", encoding="utf-8") as f:
        raw = json.load(f)
        return [(item["username"], item["password"]) for item in raw]


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_locator = page.get_by_text("Invalid credentials")

    def login(self, username, password):
        self.page.goto(self.url)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        self.page.wait_for_load_state("networkidle")

    def is_error_visible(self):
        return self.error_locator.is_visible()