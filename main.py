from selenium import webdriver
from selenium.webdriver import DesiredCapabilities

import helpers
import data

from pages import UrbanRoutesPage


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        # no modificar
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}

        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(5)
        cls.driver.maximize_window()

# Revisa que la URL no ha expirado
    def setup_class(cls):
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se puede conectar a Urban Routes, verifica que el servidor esté encendido.")

    # Configurar la dirección de origen y destino
    def test_set_route(self):
        # Agregar en S9
        pass

    # Configurar la tarifa Comfort
    def test_select_plan(self):
        # Agregar en S9
        pass

    # Rellenar el número de teléfono
    def test_fill_phone_number(self):
        # Agregar en S9
        pass

    # Agregar una tarjeta de crédito
    def test_fill_card(self):
        # Agregar en S9
        pass

    # Escribir un comentario para el controlador
    def test_comment_for_driver(self):
        # Agregar en S9
        pass

    # Pedir una manta y pañuelos
    def test_order_blanket_and_handkerchiefs(self):
        # Agregar en S9
        pass

    # Pedir 2 helados
    def test_order_2_ice_creams(self):
        for _ in range(2):
            # Bucle for, que se repite 2 veces
            # Agregar en S9
            pass

    # Verificar que aparece el modal para buscar un taxi
    def test_car_search_model_appears(self):
        # Agregar en S9
        pass

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()