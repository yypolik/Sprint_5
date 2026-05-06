import random
from locators import Locators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestRegistration:

    def test_registration(self, driver):

        email = f"user_{random.randint(1000,9999)}@test.com"
        password = f"Pass{random.randint(1000,9999)}!"
        
        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*Locators.login_registration_button).click()
        driver.find_element(*Locators.no_account_button).click()
        driver.find_element(*Locators.registration_email_input).send_keys(email)
        driver.find_element(*Locators.registration_password_input).send_keys(password)
        driver.find_element(*Locators.registration_confirm_password_input).send_keys(password)
        driver.find_element(*Locators.create_account_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.user_avatar))

        assert "User" in driver.find_element(*Locators.user_name).text
        assert driver.find_element(*Locators.user_avatar).is_displayed()

    def test_registration_invalid_email(self, driver):
        
        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*Locators.login_registration_button).click()
        driver.find_element(*Locators.no_account_button).click()
        driver.find_element(*Locators.registration_email_input).send_keys("randommail")
        driver.find_element(*Locators.create_account_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.error_inputs))

        assert len(driver.find_elements(*Locators.error_inputs)) == 3
        assert "Ошибка" in driver.find_element(*Locators.registration_email_error_text).text

    def test_registration_existing_user(self, driver):

        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*Locators.login_registration_button).click()
        driver.find_element(*Locators.no_account_button).click()
        driver.find_element(*Locators.registration_email_input).send_keys("test1418@mail.ru")
        driver.find_element(*Locators.registration_password_input).send_keys("test1418")
        driver.find_element(*Locators.registration_confirm_password_input).send_keys("test1418")
        driver.find_element(*Locators.create_account_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.error_inputs))

        assert len(driver.find_elements(*Locators.error_inputs)) == 3
        assert "Ошибка" in driver.find_element(*Locators.registration_email_error_text).text
