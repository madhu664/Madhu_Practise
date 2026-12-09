from pages.loginpage import LoginPage
from utils.testdata import LOGIN_DATA
import pytest

@pytest.mark.parametrize("username, password, expected", LOGIN_DATA)
def test_invalid_password(driver,username,password,expected):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()

    assert expected in login_page.get_message()
