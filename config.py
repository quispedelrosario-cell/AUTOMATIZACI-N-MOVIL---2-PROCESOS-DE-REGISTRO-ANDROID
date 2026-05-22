import os
from pathlib import Path
from dotenv import load_dotenv
from appium.options.android import UiAutomator2Options

# Carga el archivo .env
load_dotenv()

VALID_MODES = {"local", "saucelabs"}
LOCAL_SERVER_URL = "http://127.0.0.1:4723"

APK_LOCAL_PATH = str(Path(__file__).parent / "apps" / "ApiDemos-debug.apk")

class Config:
    def __init__(self):
        # Detectar el entorno (por defecto local)
        mode = os.environ.get("APPIUM_ENV", "local")

        if mode not in VALID_MODES:
            raise ValueError(f"Modo no reconocido: '{mode}'. Usa 'local' o 'saucelabs'.")

        self.mode = mode

        if mode == "saucelabs":
            # 1. Construir opciones primero
            self.options = self._build_saucelabs_options()
            
            # 2. Configurar URL de Sauce Labs (US-WEST-1)
            user = os.environ.get("SAUCE_USERNAME")
            key = os.environ.get("SAUCE_ACCESS_KEY")
            self.server_url = f"https://{user}:{key}@ondemand.us-west-1.saucelabs.com:443/wd/hub"
        else:
            self.options = self._build_local_options()
            self.server_url = LOCAL_SERVER_URL

    def _build_common_options(self) -> UiAutomator2Options:
        """Configuración compartida para local y nube."""
        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.app_package = "io.appium.android.apis"
        options.app_activity = ".ApiDemos"
        options.no_reset = False
        return options

    def _build_local_options(self) -> UiAutomator2Options:
        """Configuración específica para tu emulador local."""
        options = self._build_common_options()
        options.device_name = "Pixel_9"
        options.avd = "Pixel_9"
        options.avd_launch_timeout = 120000
        options.app = APK_LOCAL_PATH
        options.load_capabilities({
            "appium:uiautomator2ServerLaunchTimeout": 60000,
            "appium:uiautomator2ServerInstallTimeout": 60000,
            "appium:avdArgs": "-no-snapshot-load -gpu swiftshader_indirect",
            "appium:isHeadless": False,
        })
        return options

    def _build_saucelabs_options(self) -> UiAutomator2Options:
        """Configuración específica para Sauce Labs."""
        username = os.environ.get("SAUCE_USERNAME")
        access_key = os.environ.get("SAUCE_ACCESS_KEY")

        # Validaciones de seguridad para evitar enviar strings vacíos
        if not username or "tu_usuario" in username:
            raise ValueError("Error: SAUCE_USERNAME no configurado en .env")
        if not access_key or "tu_access" in access_key:
            raise ValueError("Error: SAUCE_ACCESS_KEY no configurado en .env")

        options = self._build_common_options()
        # En Sauce Labs, la app debe estar subida a su almacenamiento
        options.app = "sauce-storage:ApiDemos-debug.apk"
        
        options.load_capabilities({
            "sauce:options": {
                "username": username,
                "accessKey": access_key,
                "name": "ApiDemos - Appium POM",
                "build": "appium-pom-saucelabs",
                "deviceOrientation": "portrait"
            }
        })
        return options