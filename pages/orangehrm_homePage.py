from playwright.sync_api import Page, expect

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.dashboard_link = page.get_by_role("link", name="Dashboard")
        self.performance_link = page.get_by_role("link", name="Performance")

    def buttons_are_visible(self):
        expect(self.dashboard_link).to_be_visible(timeout=10000)
        expect(self.performance_link).to_be_visible(timeout=10000)

    