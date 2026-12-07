
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


# Identifiants du compte de test

username = "bis_test_0612_v2"
password = "123456"


# TC-LOGIN-01 : Connexion invalide

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    driver.find_element(By.NAME, "username").send_keys("wronguser")

    driver.find_element(By.NAME, "password").send_keys("wrongpassword")

    driver.find_element(By.CSS_SELECTOR, "input[value='Log In']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "rightPanel")

    assert "The username and password could not be verified." in message.text, message.text

    print("TC-LOGIN-01 : PASS")

except Exception as erreur:

    print("TC-LOGIN-01 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("auth_login_invalid_final.png")

    time.sleep(2)

    driver.quit()


# TC-LOGIN-02 : Connexion valide

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "username")
        )
    )

    driver.find_element(By.NAME, "username").send_keys(username)

    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(By.CSS_SELECTOR, "input[value='Log In']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "leftPanel")

    resultat = driver.find_element(By.ID, "rightPanel")

    assert "Account Services" in message.text, resultat.text

    assert "An internal error" not in resultat.text, resultat.text

    print("TC-LOGIN-02 : PASS")

except Exception as erreur:

    print("TC-LOGIN-02 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("auth_login_valid_final.png")

    time.sleep(2)

    driver.quit()


# TC-11 : Connexion avec champs vides

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    driver.find_element(By.NAME, "username").clear()

    driver.find_element(By.NAME, "password").clear()

    driver.find_element(By.CSS_SELECTOR, "input[value='Log In']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "rightPanel")

    assert "Please enter a username and password" in message.text, message.text

    print("TC-11 : PASS")

except Exception as erreur:

    print("TC-11 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("auth_login_empty_final.png")

    time.sleep(2)

    driver.quit()


# TC-LOGOUT-01 : Deconnexion

driver = webdriver.Chrome()
driver.maximize_window()

try:

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    driver.find_element(By.NAME, "username").send_keys(username)

    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(By.CSS_SELECTOR, "input[value='Log In']").click()

    time.sleep(3)

    message = driver.find_element(By.ID, "leftPanel")

    if "Account Services" in message.text:

        driver.find_element(By.LINK_TEXT, "Log Out").click()

        time.sleep(3)

        message = driver.find_element(By.ID, "leftPanel")

        assert "Customer Login" in message.text, message.text

        print("TC-LOGOUT-01 : PASS")

    else:

        print("TC-LOGOUT-01 : BLOCKED")
        print("Connexion impossible")

except Exception as erreur:

    print("TC-LOGOUT-01 : FAIL")
    print(erreur)

finally:

    driver.save_screenshot("auth_logout_final.png")

    time.sleep(2)

    driver.quit()
