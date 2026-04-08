from pages.base_page import BasePage
from pages.home_page import HomePage
from pages.signup_page import SignupPage
import re
from playwright.sync_api import expect

#With this following flow i able to explain the steps to everbody, i also kept my locators and data seprately so that the script becomes reusable and easily editable with disrupting the flow on the tests

def test_signup_flow(page):
    base = BasePage(page)
    home = HomePage(page)
    signup = SignupPage(page)

    # Step 1
    base.open()
    expect(page).to_have_url(re.compile("careerflow"))

    # Step 2
    home.click_signup()

    # Step 3
    expect(page.locator("#fname").first).to_be_visible(timeout=10000)

    # Step 4
    email = signup.fill_signup_form()
    assert "@" in email

    # Step 5
    signup.submit()
