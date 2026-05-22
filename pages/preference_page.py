from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class PreferencePage(BasePage):
    """Page Object del submenú Preference."""

    _SWITCH = (AppiumBy.ACCESSIBILITY_ID, "9. Switch")
    _PREFERENCE_DEPENDENCIES = (AppiumBy.ACCESSIBILITY_ID, "3. Preference dependencies")
    
    def is_displayed(self) -> bool:
        """Verifica que la opción Switch está visible."""
        # Se corrigió la indentación aquí
        return self.is_element_present(self._SWITCH)

    def go_to_switch(self):
        """Navega al submenú SWITCH y retorna SwitchPage."""
        from pages.switch_page import SwitchPage
        self.wait_and_click(self._SWITCH)
        
        # ERROR CORREGIDO: Debes retornar SwitchPage, no PreferencePage
        # porque el click te lleva a la nueva pantalla.
        return SwitchPage(self.driver)

    def go_to_preference_dependencies(self):
        """Navega al submenú Preference dependencies y retorna PreferenceDependenciesPage."""
        from pages.preference_dependencies_page import PreferenceDependenciesPage
        self.wait_and_click(self._PREFERENCE_DEPENDENCIES)
        return PreferenceDependenciesPage(self.driver)
