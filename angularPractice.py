import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
driver.implicitly_wait(5)
driver.find_element(By.CSS_SELECTOR,"li[class='nav-item']:nth-child(2)").click() # click on shop icon
time.sleep(2)
expectedItemList=["iphoneX","samsung note 8","Nokia edge","Blackberry"]
actualItemList:list[str]=[]
List=driver.find_elements(By.XPATH,"//div[@class='card h-100']")
for item in List:
    itemTitle=item.find_element(By.CSS_SELECTOR,"div h4").text
    actualItemList.append(itemTitle)
    item.find_element(By.CSS_SELECTOR,"div[class='card-footer'] button").click()
print(actualItemList)
driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").click()
time.sleep(2)
actualList_SpaceRemoved=[item.replace(" ","").lower() for item in actualItemList]
print(f"The list of items after space removed  in actual list is {actualList_SpaceRemoved}")
expectedList_SpaceRemoved=[item.replace(" ","").lower()  for item in expectedItemList]
print(f"The list of items after space removed in expected List is {actualList_SpaceRemoved}")
assert actualList_SpaceRemoved==expectedList_SpaceRemoved # assert two list are equal
driver.find_element(By.CSS_SELECTOR,".btn.btn-success").click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"#country").send_keys("Ir")
#time.sleep(5)
wait=WebDriverWait(driver,10)
wait.until(expected_conditions.visibility_of_all_elements_located((By.CSS_SELECTOR,"div[class='suggestions']")))

List=driver.find_elements(By.CSS_SELECTOR,"div[class='suggestions'] ul li a")

for item in List:
    if item.text=="Iran":
       item.click()
       break

time.sleep(5)
driver.find_element(By.CSS_SELECTOR,"label[for='checkbox2']").click()
driver.find_element(By.CSS_SELECTOR,".btn.btn-success.btn-lg").click()
alert_message=driver.find_element(By.CSS_SELECTOR, ".alert").text
print(alert_message)
assert"Success! Thank you!" in alert_message