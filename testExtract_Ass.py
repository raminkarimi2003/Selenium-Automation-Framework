import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/loginpagePractise")
time.sleep(1)
driver.implicitly_wait(10)
driver.find_element(By.CSS_SELECTOR,".blinkingText").click()
time.sleep(3)
handles=driver.window_handles
child=driver._switch_to.window(handles[1])
emailText=driver.find_element(By.XPATH,"//p[@class='im-para red']").text
print(emailText) # print all string
#Extract=emailText.split("with")
#print(Extract[0])
emailExtract=emailText.split("with")[0].split("at")[1].strip()
#emailExtract=Extract[0].split("at")[1].strip()
#rint(emailExtract)
driver._switch_to.window(handles[0]) # back to main window
driver.find_element(By.NAME,"username").send_keys(emailExtract)
driver.find_element(By.ID,"password").send_keys("password")
driver.find_element(By.CSS_SELECTOR,"input[type=checkbox").click()
driver.find_element(By.ID,"signInBtn").click()
Wait = WebDriverWait(driver, 10)
warning = Wait.until(expected_conditions.visibility_of_all_elements_located((By.CSS_SELECTOR, ".alert")))
print(warning[0].text)
