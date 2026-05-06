from locators import Locators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestAdCreation:

    def test_creation_ad_without_auth(self, driver):
        
        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*Locators.post_ad_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.ad_requirement_text))

        assert driver.find_element(*Locators.ad_requirement_text).is_displayed()

    def test_creation_ad_with_auth(self, driver):
        
        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*Locators.login_registration_button).click()
        driver.find_element(*Locators.login_email_input).send_keys("test1418@mail.ru")
        driver.find_element(*Locators.login_password_input).send_keys("test1418")
        driver.find_element(*Locators.login_submit_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.user_avatar))

        driver.find_element(*Locators.post_ad_button).click()

        driver.find_element(*Locators.product_name_input).send_keys("Puzzle with a cat")
        driver.find_element(*Locators.product_description_input).send_keys("Size 50x40")
        driver.find_element(*Locators.product_price_input).send_keys("1000")
        driver.find_element(*Locators.category_dropdown).click()
        driver.find_element(*Locators.hobby_category_option).click()
        driver.find_element(*Locators.city_dropdown).click()
        driver.find_element(*Locators.ekaterinburg_city_option).click()
        driver.find_element(*Locators.used_condition_radio_button).click()
        driver.find_element(*Locators.publish_button).click()

        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(Locators.user_avatar))

        driver.find_element(*Locators.user_avatar).click()

        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(Locators.last_added_listing_title))

        assert "Puzzle with a cat" in driver.find_element(*Locators.last_added_listing_title).text