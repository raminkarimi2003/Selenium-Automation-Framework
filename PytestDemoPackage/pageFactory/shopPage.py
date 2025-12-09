import time

from selenium.webdriver.common.by import By


class shopPage:


    def __init__(self,driver):
        self.driver=driver
        self.expectedItemList = ["iphoneX", "samsung note 8", "Nokia edge", "Blackberry"]
        self.actualItemList: list[str] = []
        self.products_list=(By.XPATH,"//div[@class='card h-100']")
        self.addCart=(By.CSS_SELECTOR,".nav-link.btn.btn-primary")

    def add_products_to_cart(self):
        List=self.driver.find_elements(*self.products_list)
        for item in List:
            itemTitle = item.find_element(By.CSS_SELECTOR, "div h4").text
            self.actualItemList.append(itemTitle)
            item.find_element(By.CSS_SELECTOR, "div[class='card-footer'] button").click()
        actualList_SpaceRemoved = [item.replace(" ", "").lower() for item in self.actualItemList]
        print(f"The list of items after space removed  in actual list is {actualList_SpaceRemoved}")
        expectedList_SpaceRemoved = [item.replace(" ", "").lower() for item in self.expectedItemList]
        print(f"The list of items after space removed in expected List is {actualList_SpaceRemoved}")
        assert actualList_SpaceRemoved == expectedList_SpaceRemoved  # assert two list are equalactualList_SpaceRemoved=[item.replace(" ","").lower() for item in actualItemList]

    def cartcheckOut(self):
        self.driver.find_element(*self.addCart).click()
        time.sleep(2)
