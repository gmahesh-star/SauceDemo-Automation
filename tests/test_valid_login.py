from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import sys

options = Options()

driver = webdriver.Chrome(options=options)

try:
    print("Launching SauceDemo...")

    driver.get("https://www.saucedemo.com")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

    if "inventory" in driver.current_url:
        print("TC_001 Valid Login : PASS")
    else:
        print("TC_001 Valid Login : FAIL")
        sys.exit(1)

except Exception as e:
    print("TEST FAILED")
    print(e)
    sys.exit(1)

finally:
    driver.quit()