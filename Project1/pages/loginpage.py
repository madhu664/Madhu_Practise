from concurrent.futures import wait
from email.mime import message

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)
class LoginPage:
    URL = "https://the-internet.herokuapp.com/login"
    USERNAME="//input[@id='username']"
    PASSWORD="//input[@id='password']"
    LOGINBUTTON="//button[@type='submit']"
    FLASHMESSAGE="//div[@id='flash']"
    HEADING="//h2[contains(., 'Login Page')]"

    def __init__(self,driver):
        self.driver = driver


    def open(self):
        logger.info("Opening login page")
        self.driver.get(self.URL)

    def enter_username(self,username):
        logger.info("Typing username: %s", username)
        self.driver.find_element(By.XPATH,self.USERNAME).send_keys(username)

    def enter_password(self,password):
        logger.info("Typing password: %s", password)
        self.driver.find_element(By.XPATH,self.PASSWORD).send_keys(password)

    def get_heading(self):
        logger.info("Getting heading")
        return self.driver.find_element(By.XPATH,self.HEADING).text

    def click_login(self):
        logger.info("Clicking login button")
        self.driver.find_element(By.XPATH,self.LOGINBUTTON).click()

    def get_message(self):
        wait = WebDriverWait(self.driver, 10)
        logger.info("Getting flash message")
        message = wait.until(EC.visibility_of_element_located((By.XPATH, self.FLASHMESSAGE)))
        return message.text
    



