
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()


# TC-14 : Navigation entre les pages

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    time.sleep(2)

    # Tester About Us

    driver.find_element(By.LINK_TEXT, "About Us").click()

    time.sleep(2)

    assert "about.htm" in driver.current_url, driver.current_url

    # Tester Register

    driver.find_element(By.LINK_TEXT, "Register").click()

    time.sleep(2)

    assert "register.htm" in driver.current_url, driver.current_url

    print("TC-14 : PASS")

except Exception as e:

    print("TC-14 : FAIL")

    print(e)

driver.save_screenshot("navigation_final.png")


# TC-16 : Navigation via le logo

try:

    driver.get("https://parabank.parasoft.com/parabank/register.htm")

    time.sleep(2)

    # Cliquer sur le logo

    driver.find_element(By.CSS_SELECTOR, "img.logo").click()

    time.sleep(3)

    # Verifier le retour a l'accueil

    assert "index.htm" in driver.current_url, driver.current_url

    print("TC-16 : PASS")

except Exception as e:

    print("TC-16 : FAIL")

    print(e)

driver.save_screenshot("logo_final.png")


# TC-17 : Verification du footer

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    time.sleep(2)

    footer = driver.find_element(By.ID, "footerPanel")

    # Verifier le contenu du footer

    assert "Home" in footer.text, footer.text

    assert "Contact Us" in footer.text, footer.text

    assert "All rights reserved" in footer.text, footer.text

    print("TC-17 : PASS")

except Exception as e:

    print("TC-17 : FAIL")

    print(e)

driver.save_screenshot("footer_final.png")


time.sleep(2)

driver.quit()
