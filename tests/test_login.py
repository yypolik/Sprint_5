from locators import Locators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestLogin:

    def test_login(self, driver):
        
        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*Locators.login_registration_button).click()
        driver.find_element(*Locators.login_email_input).send_keys("test1418@mail.ru")
        driver.find_element(*Locators.login_password_input).send_keys("test1418")
        driver.find_element(*Locators.login_submit_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.user_avatar))

        assert "User" in driver.find_element(*Locators.user_name).text
        assert driver.find_element(*Locators.user_avatar).is_displayed()