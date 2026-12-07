
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


# Ouverture du navigateur

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://parabank.parasoft.com/parabank/index.htm")

wait = WebDriverWait(driver, 15)


# Preparation du compte fictif

username = "esb_tf_" + str(time.time_ns())
password = "Test123456"

session_prete = False

try:

    driver.find_element(By.LINK_TEXT, "Register").click()

    driver.find_element(By.ID, "customer.firstName").send_keys("Test")

    driver.find_element(By.ID, "customer.lastName").send_keys("BIS")

    driver.find_element(By.ID, "customer.address.street").send_keys("Test Address")

    driver.find_element(By.ID, "customer.address.city").send_keys("Tunis")

    driver.find_element(By.ID, "customer.address.state").send_keys("Tunis")

    driver.find_element(By.ID, "customer.address.zipCode").send_keys("1000")

    driver.find_element(By.ID, "customer.phoneNumber").send_keys("20000000")

    driver.find_element(By.ID, "customer.ssn").send_keys("123456789")

    driver.find_element(By.ID, "customer.username").send_keys(username)

    driver.find_element(By.ID, "customer.password").send_keys(password)

    driver.find_element(By.ID, "repeatedPassword").send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR, "input[value='Register']"
    ).click()

    wait.until(
        EC.text_to_be_present_in_element(
            (By.ID, "leftPanel"),
            "Account Services"
        )
    )

    session_prete = True

    print("Inscription et ouverture de session reussies")

except Exception as erreur:

    print("Preparation de la session impossible")
    print(type(erreur).__name__)
    print(erreur)

    resultat = driver.find_element(By.ID, "rightPanel")

    print("Message du site :")
    print(resultat.text)

    driver.save_screenshot("transfer_login_blocked.png")


# Verification de la session

if session_prete:

    # Preparation des comptes

    comptes_prets = False

    try:

        driver.find_element(
            By.LINK_TEXT, "Transfer Funds"
        ).click()

        wait.until(
            EC.visibility_of_element_located(
                (By.ID, "fromAccountId")
            )
        )

        time.sleep(3)

        compte = Select(
            driver.find_element(By.ID, "fromAccountId")
        )

        # Creer un deuxieme compte si necessaire

        if len(compte.options) == 1:

            driver.find_element(
                By.LINK_TEXT, "Open New Account"
            ).click()

            time.sleep(3)

            type_compte = Select(
                driver.find_element(By.ID, "type")
            )

            type_compte.select_by_visible_text("SAVINGS")

            compte = Select(
                driver.find_element(By.ID, "fromAccountId")
            )

            compte.select_by_index(0)

            driver.find_element(
                By.CSS_SELECTOR,
                "input[value='Open New Account']"
            ).click()

            time.sleep(3)

            resultat = driver.find_element(By.ID, "rightPanel")

            assert "Account Opened!" in resultat.text, resultat.text

            print("Deuxieme compte cree avec succes")


        driver.find_element(
            By.LINK_TEXT, "Transfer Funds"
        ).click()

        time.sleep(3)

        compte_depart = Select(
            driver.find_element(By.ID, "fromAccountId")
        )

        compte_arrivee = Select(
            driver.find_element(By.ID, "toAccountId")
        )

        if len(compte_depart.options) >= 2 and len(compte_arrivee.options) >= 2:

            comptes_prets = True

            print("Comptes disponibles pour les tests")

    except Exception as erreur:

        print("Preparation des comptes impossible")
        print(erreur)


    if comptes_prets:

        # TC-TRANSFER-01 : Montant valide

        try:

            driver.find_element(By.ID, "amount").clear()

            driver.find_element(By.ID, "amount").send_keys("10")

            compte_depart.select_by_index(0)

            compte_arrivee.select_by_index(1)

            assert compte_depart.first_selected_option.text != compte_arrivee.first_selected_option.text

            driver.find_element(
                By.CSS_SELECTOR,
                "input[value='Transfer']"
            ).click()

            time.sleep(3)

            resultat = driver.find_element(By.ID, "rightPanel")

            assert "Transfer Complete!" in resultat.text, resultat.text

            print("TC-TRANSFER-01 : PASS")

        except Exception as erreur:

            print("TC-TRANSFER-01 : FAIL")
            print(erreur)

        driver.save_screenshot("transfer_valid_v2.png")


        # TC-TRANSFER-02 : Montant vide

        try:

            driver.find_element(
                By.LINK_TEXT, "Transfer Funds"
            ).click()

            time.sleep(3)

            driver.find_element(By.ID, "amount").clear()

            compte_depart = Select(
                driver.find_element(By.ID, "fromAccountId")
            )

            compte_arrivee = Select(
                driver.find_element(By.ID, "toAccountId")
            )

            compte_depart.select_by_index(0)

            compte_arrivee.select_by_index(1)

            driver.find_element(
                By.CSS_SELECTOR,
                "input[value='Transfer']"
            ).click()

            time.sleep(3)

            resultat = driver.find_element(By.ID, "rightPanel")

            assert "The amount cannot be empty" in resultat.text, resultat.text

            print("TC-TRANSFER-02 : PASS")

        except Exception as erreur:

            print("TC-TRANSFER-02 : FAIL")
            print(erreur)

        driver.save_screenshot("transfer_empty_v2.png")


        # TC-TRANSFER-03 : Montant non numerique

        try:

            driver.find_element(
                By.LINK_TEXT, "Transfer Funds"
            ).click()

            time.sleep(3)

            driver.find_element(By.ID, "amount").clear()

            driver.find_element(By.ID, "amount").send_keys("abc")

            compte_depart = Select(
                driver.find_element(By.ID, "fromAccountId")
            )

            compte_arrivee = Select(
                driver.find_element(By.ID, "toAccountId")
            )

            compte_depart.select_by_index(0)

            compte_arrivee.select_by_index(1)

            driver.find_element(
                By.CSS_SELECTOR,
                "input[value='Transfer']"
            ).click()

            time.sleep(3)

            resultat = driver.find_element(By.ID, "rightPanel")

            assert "Please enter a valid amount" in resultat.text, resultat.text

            print("TC-TRANSFER-03 : PASS")

        except Exception as erreur:

            print("TC-TRANSFER-03 : FAIL")
            print(erreur)

        driver.save_screenshot("transfer_invalid_v2.png")


        # TC-TRANSFER-04 : Montant negatif

        try:

            driver.find_element(
                By.LINK_TEXT, "Transfer Funds"
            ).click()

            time.sleep(3)

            driver.find_element(By.ID, "amount").clear()

            driver.find_element(By.ID, "amount").send_keys("-5")

            compte_depart = Select(
                driver.find_element(By.ID, "fromAccountId")
            )

            compte_arrivee = Select(
                driver.find_element(By.ID, "toAccountId")
            )

            compte_depart.select_by_index(0)

            compte_arrivee.select_by_index(1)

            assert compte_depart.first_selected_option.text != compte_arrivee.first_selected_option.text

            driver.find_element(
                By.CSS_SELECTOR,
                "input[value='Transfer']"
            ).click()

            time.sleep(3)

            resultat = driver.find_element(By.ID, "rightPanel")

            assert "Transfer Complete!" not in resultat.text, resultat.text

            assert "An internal error" not in resultat.text, resultat.text

            assert "Please enter a valid amount" in resultat.text, resultat.text

            print("TC-TRANSFER-04 : PASS")

        except Exception as erreur:

            print("TC-TRANSFER-04 : FAIL")
            print(erreur)

        driver.save_screenshot("transfer_negative_v2.png")


        # TC-TRANSFER-05 : Meme compte
        # Regle metier a confirmer

        try:

            driver.find_element(
                By.LINK_TEXT, "Transfer Funds"
            ).click()

            time.sleep(3)

            driver.find_element(By.ID, "amount").clear()

            driver.find_element(By.ID, "amount").send_keys("10")

            compte_depart = Select(
                driver.find_element(By.ID, "fromAccountId")
            )

            compte_arrivee = Select(
                driver.find_element(By.ID, "toAccountId")
            )

            compte_depart.select_by_index(0)

            compte_arrivee.select_by_visible_text(
                compte_depart.first_selected_option.text
            )

            driver.find_element(
                By.CSS_SELECTOR,
                "input[value='Transfer']"
            ).click()

            time.sleep(3)

            resultat = driver.find_element(By.ID, "rightPanel")

            assert "Transfer Complete!" not in resultat.text, resultat.text

            assert "An internal error" not in resultat.text, resultat.text

            assert "different accounts" in resultat.text.lower(), resultat.text

            print("TC-TRANSFER-05 : PASS")

        except Exception as erreur:

            print("TC-TRANSFER-05 : FAIL")
            print(erreur)

        driver.save_screenshot("transfer_same_account_v2.png")


    else:

        print("TC-TRANSFER-01 : BLOCKED")
        print("TC-TRANSFER-02 : BLOCKED")
        print("TC-TRANSFER-03 : BLOCKED")
        print("TC-TRANSFER-04 : BLOCKED")
        print("TC-TRANSFER-05 : BLOCKED")

        print("Comptes necessaires indisponibles")

        driver.save_screenshot("transfer_accounts_blocked.png")


else:

    print("TC-TRANSFER-01 : BLOCKED")
    print("TC-TRANSFER-02 : BLOCKED")
    print("TC-TRANSFER-03 : BLOCKED")
    print("TC-TRANSFER-04 : BLOCKED")
    print("TC-TRANSFER-05 : BLOCKED")

    print("Ouverture de session impossible")

    driver.save_screenshot("transfer_login_blocked.png")


# Fermeture du navigateur

time.sleep(2)
driver.quit()
