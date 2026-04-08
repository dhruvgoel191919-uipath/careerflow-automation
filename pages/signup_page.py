import time
class SignupPage:
    def __init__(self, page):
        self.page = page

        # ✅ Scope everything inside signup panel
        self.container = page.locator("#rc-tabs-0-panel-register")

        self.first_name = self.container.locator("#fname")
        self.last_name = self.container.locator("#lname")
        self.email = self.container.locator("#email")
        self.password = self.container.locator("#password")
        self.signup_btn = self.container.locator("button[aria-label='Sign Up']")

    def fill_signup_form(self):
        email = "test" + str(int(time.time())) + "@mail.com"

        self.first_name.fill("Dhruv")
        self.last_name.fill("Goel")
        self.email.fill(email)
        self.password.fill("Test@1234")

        return email

    def submit(self):
        self.signup_btn.click()