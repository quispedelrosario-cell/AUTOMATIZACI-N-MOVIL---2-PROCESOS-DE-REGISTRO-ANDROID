"""
Escenarios de prueba compartidos entre entornos local y Sauce Labs.
Cada función recibe un driver ya inicializado y ejecuta el flujo completo.
"""
import allure
from pages.home_page import HomePage


def scenario_invoke_search_and_back_home(driver):
    """Navega App → Search → Invoke Search, introduce texto y verifica Home."""
    home = HomePage(driver)

    with allure.step("Navegar a App > Search > Invoke Search"):
        invoke_search = (
            home
            .go_to_app()
            .go_to_search()
            .go_to_invoke_search()
        )

    with allure.step("Introducir texto en el campo de búsqueda"):
        invoke_search.enter_query("hola")

    with allure.step("Volver 3 niveles hasta Home"):
        driver.back()
        driver.back()
        driver.back()

    with allure.step("Verificar que la pantalla Home está visible"):
        assert home.is_displayed(), "La pantalla Home no está visible tras volver"


def scenario_select_checks_and_back(driver):
    """Navega App → Fragment → Nesting Tabs, selecciona checkboxes y verifica Fragment."""
    home = HomePage(driver)

    with allure.step("Navegar a App > Fragment"):
        fragment_page = (
            home
            .go_to_app()
            .go_to_fragment()
        )

    with allure.step("Navegar a Nesting Tabs y seleccionar ambos checkboxes"):
        nesting = fragment_page.go_to_nesting_tabs()
        nesting.select_check1_if_unchecked().select_check2_if_unchecked()

    with allure.step("Volver a Fragment"):
        returned_fragment = nesting.go_back()

    with allure.step("Verificar que la pantalla Fragment está visible"):
        assert returned_fragment.is_displayed(
        ), "La pantalla Fragment no está visible tras volver"

# Ejercicio PRACTICO 1: Navega Home → Preference → Switch, marca checkbox, activa switches y verifica Preference.


def scenario_switch_check_back(driver):
    """Navega Home → Preference → Switch, marca checkbox, activa switches y verifica Preference."""
    home = HomePage(driver)
    preference_page = home.go_to_preference()
    switch_page = preference_page.go_to_switch()

    with allure.step("Navegar a Home > Preference > Switch"):
        pass

    with allure.step("Seleccionar el checkbox si no está marcado"):
        switch_page.select_check1_if_unchecked()

    with allure.step("Activar el primer switch si está apagado"):
        switch_page.turn_on_switch1_if_off()

    with allure.step("Activar el segundo switch si está apagado"):
        switch_page.turn_on_switch2_if_off()

    with allure.step("Volver a Preference"):
        returned_preference = switch_page.go_back()

    with allure.step("Verificar que la pantalla Preference está visible"):
        assert returned_preference.is_displayed(), "La pantalla Preference no está visible"
# Ejercicio PRACTICO 2: Navega Home → Preference → Preference dependencies, marca checkbox, abre WiFi settings, introduce texto y verifica Preference dependencies.

def scenario_preference_dependencies_check_back(driver):
    """Navega Home → Preference → Preference dependencies, marca checkbox, abre WiFi settings, introduce texto y verifica Preference dependencies."""
    home = HomePage(driver)
    preference_page = home.go_to_preference()
    dependencies_page = preference_page.go_to_preference_dependencies()

    with allure.step("Navegar a Home > Preference > Preference dependencies"):
        pass

    with allure.step("Seleccionar el checkbox de WiFi si no está marcado"):
        dependencies_page.select_wifi_checkbox_if_unchecked()

    with allure.step("Abrir la configuración de WiFi"):
        dependencies_page.open_wifi_settings()

    with allure.step("Ingresar el nombre de WiFi y confirmar"):
        dependencies_page.enter_wifi_name_and_confirm("MiWiFi")

    with allure.step("Verificar que la pantalla Preference dependencies sigue visible"):
        assert dependencies_page.is_displayed(), "La pantalla Preference dependencies no está visible"