from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SwitchPage(BasePage):
    """Page Object de la pantalla Preference/9.Switch."""

    _CHECK  = (AppiumBy.ID, "android:id/checkbox")
    _SWITCH = (AppiumBy.ID, "android:id/switch_widget")

    def is_displayed(self) -> bool:
        """Verifica que la pantalla Switch está visible."""
        return self.is_element_present(self._SWITCH)

    def select_check1_if_unchecked(self) -> "SwitchPage":
        """Selecciona el checkbox si no está marcado."""
        check = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self._CHECK)
        )
        if not check.is_selected():
            check.click()
        return self

    def turn_on_switch1_if_off(self) -> "SwitchPage":
        """Activa el primer switch si está apagado."""
        switches = self.driver.find_elements(*self._SWITCH)
        if switches[0].get_attribute("checked") == "false":
            switches[0].click()
        return self

    def turn_on_switch2_if_off(self) -> "SwitchPage":
        """Activa el segundo switch si está apagado."""
        switches = self.driver.find_elements(*self._SWITCH)
        if switches[1].get_attribute("checked") == "false":
            switches[1].click()
        return self

    def go_back(self):
        """Vuelve un nivel y retorna PreferencePage."""
        from pages.preference_page import PreferencePage
        self.driver.back()
        return PreferencePage(self.driver)