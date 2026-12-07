from selenium import webdriver
from selenium.webdriver.common.by import By
import time


# TC-REGISTER-01 : Inscription valide

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/register.htm")

    time.sleep(2)

    driver.find_element(By.ID, "customer.firstName").send_keys("Test")
    driver.find_element(By.ID, "customer.lastName").send_keys("BIS")
    driver.find_element(By.ID, "customer.address.street").send_keys("10 Test Street")
    driver.find_element(By.ID, "customer.address.city").send_keys("Tunis")
    driver.find_element(By.ID, "customer.address.state").send_keys("Tunis")
    driver.find_element(By.ID, "customer.address.zipCode").send_keys("1000")
    driver.find_element(By.ID, "customer.phoneNumber").send_keys("20000000")
    driver.find_element(By.ID, "customer.ssn").send_keys("987654321")

    username = "bis_test_" + str(int(time.time()))

    driver.find_element(By.ID, "customer.username").send_keys(username)
    driver.find_element(By.ID, "customer.password").send_keys("Test123456")
    driver.find_element(By.ID, "repeatedPassword").send_keys("Test123456")

    driver.find_element(By.CSS_SELECTOR, "input[value='Register']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "rightPanel")

    assert "Your account was created successfully" in message.text, message.text

    print("TC-REGISTER-01 : PASS")

except Exception as erreur:

    print("TC-REGISTER-01 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("inscription_valide_final.png")

    time.sleep(2)

    driver.quit()


# TC-12 : Inscription avec champs vides

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    driver.find_element(By.LINK_TEXT, "Register").click()

    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, "input[value='Register']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "rightPanel")

    assert "First name is required" in message.text, message.text

    print("TC-12 : PASS")

except Exception as erreur:

    print("TC-12 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("inscription_vide_final.png")

    time.sleep(2)

    driver.quit()


# TC-13 : Mots de passe differents

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    driver.find_element(By.LINK_TEXT, "Register").click()

    time.sleep(2)

    driver.find_element(By.ID, "customer.firstName").send_keys("Test")
    driver.find_element(By.ID, "customer.lastName").send_keys("BIS")
    driver.find_element(By.ID, "customer.address.street").send_keys("10 Test Street")
    driver.find_element(By.ID, "customer.address.city").send_keys("Tunis")
    driver.find_element(By.ID, "customer.address.state").send_keys("Tunis")
    driver.find_element(By.ID, "customer.address.zipCode").send_keys("1000")
    driver.find_element(By.ID, "customer.phoneNumber").send_keys("20000000")
    driver.find_element(By.ID, "customer.ssn").send_keys("123456789")

    username = "bis_mismatch_" + str(int(time.time()))

    driver.find_element(By.ID, "customer.username").send_keys(username)

    driver.find_element(By.ID, "customer.password").send_keys("Test123456")
    driver.find_element(By.ID, "repeatedPassword").send_keys("Test654321")

    driver.find_element(By.CSS_SELECTOR, "input[value='Register']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "rightPanel")

    assert "Passwords did not match" in message.text, message.text

    print("TC-13 : PASS")

except Exception as erreur:

    print("TC-13 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("inscription_mismatch_final.png")

    time.sleep(2)

    driver.quit()