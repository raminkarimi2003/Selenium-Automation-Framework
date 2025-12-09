import json

import pytest
from selenium.webdriver.remote.utils import load_json

from .pageFactory.mainPage import mainPage
from .pageFactory.productCartAndValidationPage import productCartAndValidationPage
from .pageFactory.shopPage import shopPage

jason_path="data/angularPractice.json"
with open(jason_path) as f:
    test_data=json.load(f)  #load json file and assign it to a variable(holding dictionary)
    list_dict=test_data["data"]  #access the key in the (outer) dictionary

@pytest.mark.parametrize("list_item",list_dict)
def test_e2(driver_with_url,list_item):
    driver=driver_with_url("https://rahulshettyacademy.com/angularpractice/") # calling the inner function
    mp=mainPage(driver)
    mp.goto_shop()   # go to shopping page
    s=shopPage(driver)
    s.add_products_to_cart()
    s.cartcheckOut()
    p=productCartAndValidationPage(driver)
    p.clickOn_product_checkout()
    p.select_country(list_item["country"])
    p.purchase()
    p.validate()
