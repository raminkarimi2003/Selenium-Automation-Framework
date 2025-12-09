import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Invoke Chrome browser
driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.implicitly_wait(5)
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("Ber")
time.sleep(1)
expectedList=["Cucumber - 1 Kg","Raspberry - 1/4 Kg","Strawberry - 1/4 Kg"]
# make a list of web elements
List=driver.find_elements(By.XPATH,"//div[@class='products']/div")
actualList=[] # declare empty list

for item in List:
    item.find_element(By.CSS_SELECTOR,"Button").click()  # click on add to cart

    actualList.append(item.find_element(By.CSS_SELECTOR,"h4").text)  # push the extracted item to the list

actualList_SpaceRemoved=[item.replace(" ","").lower() for item in actualList]
expectedList_SpaceRemoved=[item.replace(" ","").lower() for item in expectedList]
print(f"List of actual items with the space removed is,{actualList_SpaceRemoved}")
print(f"List of expected items with the space removed is,{expectedList_SpaceRemoved}")
assert expectedList_SpaceRemoved==actualList_SpaceRemoved
# click the items to the cart
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
totalPrice=0
priceInCart=driver.find_elements(By.CSS_SELECTOR,"tbody tr td:nth-child(5)")
for i in range(len(priceInCart)):
    Price=int(priceInCart[i].text)  # extract each price in the column
    print(Price)
    totalPrice = totalPrice + Price               # add the price together

print(f"The sum of the price in the cart is, {totalPrice}")
# apply the coupon the item in the cart
driver.find_element(By.XPATH,"//input[@placeholder='Enter promo code']").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,"button[class='promoBtn']").click()
wait=WebDriverWait(driver,10)
wait.until(expected_conditions.visibility_of_all_elements_located((By.CSS_SELECTOR,".promoInfo")))
discountPrice=driver.find_element(By.CSS_SELECTOR,".discountAmt").text
assert float(discountPrice)<totalPrice,"Dicount price is not applied correctly"
print(f"Discounted price is applied to the cart and total price now is {discountPrice}")