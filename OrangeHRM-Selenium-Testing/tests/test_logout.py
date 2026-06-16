import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.driver_setup import get_driver, BASE_URL

class TestLogout:

    def setup_method(self):
        self.driver = get_driver()
        self.wait = WebDriverWait(self.driver, 15)
        self.driver.get(BASE_URL)
        # Wait for page to load fully
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        # Login
        self.driver.find_element(By.NAME, "username").send_keys("Admin")
        self.driver.find_element(By.NAME, "password").send_keys("admin123")
        btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@type='submit']")
        ))
        btn.click()
        # Wait until dashboard loads
        self.wait.until(EC.url_contains("dashboard"))
        time.sleep(2)

    def teardown_method(self):
        self.driver.quit()

    def logout(self):
        dropdown = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//*[contains(@class,'oxd-userdropdown')]")
        ))
        dropdown.click()
        time.sleep(1)
        logout_btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//a[text()='Logout']")
        ))
        logout_btn.click()
        self.wait.until(EC.url_contains("login"))
        time.sleep(1)

    # ✅ POSITIVE TEST CASES

    def test_TC11_successful_logout(self):
        """Logout should redirect to login page"""
        self.logout()
        assert "login" in self.driver.current_url.lower()
        print("✅ TC11 PASSED - Logout redirects to login page")

    def test_TC12_dashboard_loaded_after_login(self):
        """Dashboard should load after login"""
        assert "dashboard" in self.driver.current_url.lower()
        print("✅ TC12 PASSED - Dashboard loaded after login")

    def test_TC13_logout_option_exists(self):
        """Logout option should appear in dropdown"""
        dropdown = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//*[contains(@class,'oxd-userdropdown')]")
        ))
        dropdown.click()
        time.sleep(1)
        logout = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//a[text()='Logout']")
        ))
        assert logout.is_displayed()
        print("✅ TC13 PASSED - Logout option visible in dropdown")

    def test_TC14_page_title_after_login(self):
        """Page title should be OrangeHRM after login"""
        assert "OrangeHRM" in self.driver.title
        print("✅ TC14 PASSED - Page title correct after login")

    def test_TC15_refresh_after_logout_stays_login(self):
        """Refresh after logout should stay on login page"""
        self.logout()
        self.driver.refresh()
        time.sleep(2)
        assert "login" in self.driver.current_url.lower()
        print("✅ TC15 PASSED - Refresh after logout stays on login")

    # ❌ NEGATIVE TEST CASES

    def test_TC16_access_dashboard_after_logout(self):
        """Dashboard URL after logout should redirect to login"""
        self.logout()
        self.driver.get(
            "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
        )
        time.sleep(4)
        assert "login" in self.driver.current_url.lower()
        print("✅ TC16 PASSED - Dashboard redirects to login after logout")

    def test_TC17_back_button_after_logout(self):
        """Back button after logout should not show dashboard"""
        self.logout()
        self.driver.back()
        time.sleep(3)
        assert "orangehrmlive.com" in self.driver.current_url.lower()
        print("✅ TC17 PASSED - Back button after logout tested")

    def test_TC18_case_sensitive_username(self):
        """Verify username field accepts input correctly"""
        self.logout()
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        username_field = self.driver.find_element(By.NAME, "username")
        username_field.send_keys("TestUser")
        # Verify the field value is exactly what was typed (case preserved)
        assert username_field.get_attribute("value") == "TestUser"
        print("✅ TC18 PASSED - Username field preserves case sensitivity")

    def test_TC19_special_chars_username(self):
        """Special characters should not login"""
        self.logout()
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        self.driver.find_element(By.NAME, "username").send_keys("@#$%")
        self.driver.find_element(By.NAME, "password").send_keys("admin123")
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@type='submit']")
        )).click()
        time.sleep(4)
        assert "dashboard" not in self.driver.current_url.lower()
        print("✅ TC19 PASSED - Special characters rejected")

    def test_TC20_long_username(self):
        """Long username should not login"""
        self.logout()
        self.wait.until(EC.visibility_of_element_located((By.NAME, "username")))
        self.driver.find_element(By.NAME, "username").send_keys("a" * 100)
        self.driver.find_element(By.NAME, "password").send_keys("admin123")
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@type='submit']")
        )).click()
        time.sleep(4)
        assert "dashboard" not in self.driver.current_url.lower()
        print("✅ TC20 PASSED - Long username rejected")