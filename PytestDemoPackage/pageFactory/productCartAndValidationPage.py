import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class productCartAndValidationPage:

    def __init__(self,driver):
        self.alert_message: str=""
        self.driver=driver
        self.product_checkout=(By.CSS_SELECTOR,".btn.btn-success")
        self.country=(By.CSS_SELECTOR, "#country")
        self.visibilityOfElement=(By.CSS_SELECTOR, "div[class='suggestions']")
        self.country_list=(By.CSS_SELECTOR,"div[class='suggestions'] ul li a")
        self.checkBox=(By.CSS_SELECTOR,"label[for='checkbox2']")
        self.purchase_button=(By.CSS_SELECTOR,".btn.btn-success.btn-lg")

    def clickOn_product_checkout(self):
        self.driver.find_element(*self.product_checkout).click()


    def select_country(self,state):
         self.driver.find_element(*self.country).send_keys(state)
         wait=WebDriverWait(self.driver,20)
         wait.until(expected_conditions.visibility_of_all_elements_located(self.visibilityOfElement))
         List=self.driver.find_elements(*self.country_list)
         for item in List:
           if item.text in state:
               item.click()
               break


    def purchase(self):
        Wait=WebDriverWait(self.driver,20)
        Wait.until(expected_conditions.element_to_be_clickable(self.checkBox)).click()
        Wait.until(expected_conditions.element_to_be_clickable(self.purchase_button)).click()


    def validate(self):
        self.alert_message=self.driver.find_element(By.CSS_SELECTOR, ".alert").text
        print(self.alert_message)
        assert"Success! Thank you!" in self.alert_message