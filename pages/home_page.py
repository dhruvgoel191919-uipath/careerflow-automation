from playwright.sync_api import Page
class HomePage:
    def __init__(self, page:Page):
        self.page = page

    def click_signup(self):
        # Target top-right button specifically
        signup_btn = self.page.get_by_role("link", name = 'Sign up').first

        signup_btn.wait_for(timeout=10000)
        signup_btn.click()
