from pages.loginpage import LoginPage
#from pages.securepage import SecurePage
import pytest
from utils.testdata import LOGIN_DATA

@pytest.mark.parametrize("username, password, expected", LOGIN_DATA)
def test_valid_login(driver,username,password,expected):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()

   # secure_page = SecurePage(driver)
    #assert expected in secure_page.get_message()
    assert expected in login_page.get_message()
    # secure_page.click_logout()