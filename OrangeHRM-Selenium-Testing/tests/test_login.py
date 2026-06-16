import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.driver_setup import get_driver, BASE_URL

class TestLogin:

    def setup_method(self):
        self.driver = get_driver()
        self.wait = WebDriverWait(self.driver, 15)
        self.driver.get(BASE_URL)
        # Wait until username field is visible before doing anything
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))

    def teardown_method(self):
        self.driver.quit()

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        user_field = self.driver.find_element(By.NAME, "username")
        pass_field = self.driver.find_element(By.NAME, "password")
        user_field.clear()
        user_field.send_keys(username)
        pass_field.clear()
        pass_field.send_keys(password)
        btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@type='submit']")
        ))
        btn.click()
        time.sleep(4)

    # ✅ POSITIVE TEST CASES

    def test_TC01_valid_login(self):
        """Valid login with correct credentials"""
        self.login("Admin", "admin123")
        self.wait.until(EC.url_contains("dashboard"))
        assert "dashboard" in self.driver.current_url.lower()
        print("✅ TC01 PASSED - Valid login successful")

    def test_TC02_login_page_title(self):
        """Verify login page title"""
        assert "OrangeHRM" in self.driver.title
        print("✅ TC02 PASSED - Login page title correct")

    def test_TC03_forgot_password_link(self):
        """Forgot password link navigates correctly"""
        time.sleep(2)
        # Try multiple possible locators
        try:
            forgot = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(),'Forgot') or contains(text(),'forgot')]")
            ))
        except:
            forgot = self.wait.until(EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "p.orangehrm-login-forgot-header")
            ))
        forgot.click()
        time.sleep(3)
        assert "reset" in self.driver.current_url.lower() or "forgot" in self.driver.current_url.lower() or "password" in self.driver.current_url.lower()
        print("✅ TC03 PASSED - Forgot password link works")

    def test_TC04_password_field_masked(self):
        """Password field should be of type password"""
        pwd = self.wait.until(EC.visibility_of_element_located(
            (By.NAME, "password")
        ))
        assert pwd.get_attribute("type") == "password"
        print("✅ TC04 PASSED - Password is masked")

    def test_TC05_login_button_present(self):
        """Login button should be visible and enabled"""
        btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@type='submit']")
        ))
        assert btn.is_displayed() and btn.is_enabled()
        print("✅ TC05 PASSED - Login button visible and enabled")

    # ❌ NEGATIVE TEST CASES

    def test_TC06_invalid_password(self):
        """Invalid password should show error"""
        self.login("Admin", "wrongpass")
        error = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(@class,'alert') or contains(@class,'error')]")
        ))
        assert error.is_displayed()
        print("✅ TC06 PASSED - Error shown for invalid password")

    def test_TC07_invalid_username(self):
        """Invalid username should show error"""
        self.login("fakeuser123", "admin123")
        error = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(@class,'alert') or contains(@class,'error')]")
        ))
        assert error.is_displayed()
        print("✅ TC07 PASSED - Error shown for invalid username")

    def test_TC08_empty_username(self):
        """Empty username should show required error"""
        self.login("", "admin123")
        error = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//span[text()='Required']")
        ))
        assert error.is_displayed()
        print("✅ TC08 PASSED - Required error for empty username")

    def test_TC09_empty_password(self):
        """Empty password should show required error"""
        self.login("Admin", "")
        error = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//span[text()='Required']")
        ))
        assert error.is_displayed()
        print("✅ TC09 PASSED - Required error for empty password")

    def test_TC10_both_fields_empty(self):
        """Both empty should show required errors"""
        self.login("", "")
        errors = self.wait.until(EC.presence_of_all_elements_located(
            (By.XPATH, "//span[text()='Required']")
        ))
        assert len(errors) >= 1
        print("✅ TC10 PASSED - Required errors shown for empty fields")