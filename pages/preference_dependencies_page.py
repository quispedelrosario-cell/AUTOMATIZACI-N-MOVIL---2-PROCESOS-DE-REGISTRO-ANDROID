from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PreferenceDependenciesPage(BasePage):
    """Page Object de la pantalla Preference/11.Preference dependencies."""

    _WIFI_CHECKBOX = (AppiumBy.ID, "android:id/checkbox")
    _WIFI_SETTINGS = (AppiumBy.XPATH, "//android.widget.TextView[@text='WiFi settings']")
    _WIFI_NAME_INPUT = (AppiumBy.CLASS_NAME, "android.widget.EditText")
    _OK_BUTTON = (AppiumBy.ID, "android:id/button1")

    def is_displayed(self) -> bool:
        """Verifica que la pantalla Preference dependencies está visible."""
        return self.is_element_present(self._WIFI_CHECKBOX)

    def select_wifi_checkbox_if_unchecked(self) -> "PreferenceDependenciesPage":
        """Selecciona el checkbox de WiFi si no está marcado."""
        checkbox = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self._WIFI_CHECKBOX)
        )
        if not checkbox.is_selected():
            checkbox.click()
        return self

    def open_wifi_settings(self) -> "PreferenceDependenciesPage":
        """Abre la configuración de WiFi."""
        wifi_settings = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self._WIFI_SETTINGS)
        )
        wifi_settings.click()
        return self

    def enter_wifi_name_and_confirm(self, wifi_name: str) -> "PreferenceDependenciesPage":
        """Ingresa el nombre de WiFi y confirma."""
        wifi_name_input = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self._WIFI_NAME_INPUT)
        )
        wifi_name_input.send_keys(wifi_name)
        
        ok_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self._OK_BUTTON)
        )
        ok_button.click()
        
        return self

