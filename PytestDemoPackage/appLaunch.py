import time

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.appium_service import AppiumService
import os
print("JAVA_HOME =", os.environ.get("JAVA_HOME"))
print("PATH =", os.environ.get("PATH"))
print("java.exe exists:", os.path.exists(os.path.join(os.environ.get("JAVA_HOME", ""), "bin", "java.exe")))

#os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-21"
#os.environ["PATH"] = r"C:\Program Files\Java\jdk-21\bin;C:\Program Files\nodejs;" + os.environ["PATH"]
appium_server=AppiumService()
appium_server.start()
#time.sleep(3)
opts = UiAutomator2Options()
opts.platform_name  = "Android"
opts.platform_version = "12"
opts.device_name    = "LM_G820"      # from `adb devices -l` or Settings > About
opts.app            = "C:\\Users\\shabnam\\Downloads\\Android_Demo_App.apk"
opts.set_capability("noSign", True)
driver = webdriver.Remote("http://127.0.0.1:4723", options=opts)
appium_server.stop()