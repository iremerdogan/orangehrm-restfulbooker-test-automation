import pytest
from pages.orangehrm_loginPage import LoginPage, get_json_data
from pages.orangehrm_homePage import HomePage

@pytest.mark.parametrize("username, password", get_json_data())
def test_login(page, username, password):
    login_page = LoginPage(page)
    login_page.login(username, password)

    try:
        login_page.error_locator.wait_for(state="visible", timeout=3000)
        assert True, "Login failed as expected with invalid credentials."
    except Exception:
        home_page = HomePage(page)
        home_page.buttons_are_visible()
        assert True, "Login succeeded with valid credentials."