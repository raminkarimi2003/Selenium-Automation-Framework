import time

from selenium.webdriver.common.by import By


class mainPage:


    def __init__(self,driver):
        self.driver=driver
        self.userName_input=(By.CSS_SELECTOR, "li[class='nav-item']:nth-child(2)") # shop icon

    def goto_shop(self):
        self.driver.find_element(*self.userName_input).click() # use star to unpack tuple to 2 arguments
        time.sleep(2)
