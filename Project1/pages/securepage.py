from asyncio import wait
from email import message

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SecurePage:
    LOGOUTBUTTON = "//a[contains(., 'Logout')]"
    HEADING = "//h2[contains(., 'Secure Area')]"
    FLASHMESSAGE="//div[@id='flash']"

    def __init__(self,driver):
        self.driver = driver

    def click_logout(self):
        self.driver.find_element(By.XPATH,self.LOGOUTBUTTON).click()

    def get_heading(self):
        return self.driver.find_element(By.XPATH,self.HEADING).text

    def get_message(self):
        wait = WebDriverWait(self.driver, 10)
        message = wait.until(EC.visibility_of_element_located((By.XPATH, self.FLASHMESSAGE)))
        return message.text

