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

    # 1. Configurar la dirección de origen y destino
    def test_set_route(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.ADDRESS_FROM, data.ADDRESS_TO)

        assert routes_page.get_from_location() == data.ADDRESS_FROM
        assert routes_page.get_to_location() == data.ADDRESS_TO

    # 2. Configurar la tarifa Comfort
    def test_select_plan(self):
        routes_page = UrbanroutesPage(self.driver)
        routes_page.click_call_taxi_button()
        routes_page.select_confort_tariff()

        assert routes_page.get_selected_tariff() == "Confort"

    # 3. Rellenar el número de teléfono
    def test_fill_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_phone_number_button()
        routes_page.enter_phone_number(data.PHONE_NUMBER)
        routes_page.click_phone_next_button()

        sms_code = helpers.retrieve_phone_code(self.driver)
        routes_page.enter_sms_code(sms_code)
        routes_page.click_sms_confirm_button()

        assert routes_page.get_saved_phone_number() == data.PHONE_NUMBER

    # 4. Agregar una tarjeta de crédito
    def test_fill_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_credit_card(data.CARD_NUMBER, data.CARD_CODE)

        assert routes_page.get_saved_payment_method() == 'Tarjeta'

    # 5. Escribir un comentario para el controlador
    def test_comment_for_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.enter_comment_for_driver(data.MESSAGE_FOR_DRIVER)

        assert routes_page.get_comment_for_driver () == data.MESSAGE_FOR_DRIVER

    # 6. Pedir una manta y pañuelos
    def test_order_blanket_and_handkerchiefs(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_blanket_and_handkerchiefs_switch()

        assert routes_page.is_blanket_and_handkerchiefs_selected() is True

    # 7. Pedir 2 helados
    def test_order_2_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.order_ice_creams(2)

        assert routes_page.get_ice_cream_count() == 2

    # 8. Verificar que aparece el modal para buscar un taxi
    def test_car_search_model_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_order_taxi_button()

        assert routes_page.is_car_search_modal_displayed() is True
            
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()