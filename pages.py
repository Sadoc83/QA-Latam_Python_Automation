from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UrbanRoutesPage:
    # 1. Direcciones
    FROM_FIELD = (By.ID, 'from')
    TO_FIELD = (By.ID, 'to')

    # 2. Tarifa Comfort
    CALL_TAXI_BUTTON = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    COMFORT_TARIF_CARD = (By.XPATH, '//div[contains(text(), "Comfort")]')
    ACTIVE_TARIFF_TITTLE = (By.XPATH, '//div[@class = "tcard active"]//div[@class= "tcard-tittle"]')

    # 3. Número de teléfono
    PHONE_NUMBER_BUTTON = (By.XPATH, '//div[@class = "np-button"]//div[contains(text(), "Número de teléfono]')
    PHONE_INPUT = (By.ID, 'phone')
    PHONE_NEXT_BUTTON = (By.CSS_SELECTOR, '.full')
    SMS_CODE_INPUT = (By.ID, 'code')
    SMS_CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    SAVED_PHONE_TEXT = (By.CLASS_NAME, 'np-text')

    # 4. Método de pago (tarjeta)
    PAYMENT_METHOD_BUTTON =  (By.XPATH, '//div[@class = "pp-button filled"]//div[contains(text(), "Método de pago")]')
    ADD_CARD_BUTTON = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    CARD_NUMBER_INPUT = (By.ID, 'number')
    CARD_CODE_INPUT = (By.XPATH, '//input[@class = "card-input" and @id="code"]')
    ADD_CARD_CONFIRM_BUTTON = (By.XPATH, '//button[contains(text(), "Agregar")]')
    CLOSE_PAYMENT_MODAL_BUTTON = (By.XPATH, '//div[@class= "payment-picker open"]//button[@class="close-button section-close"]')
    SAVED_PAYMENT_METHOD_TEXT = (By.CLASS_NAME, 'pp-value-text')

    # 5. Comentario para el condutor
    COMMENT_INPUT = (By.ID, 'comment')

    # 6. Manta y Pañuelos
    BLANKET_AND_HANDKERCHIEFS_SWITCH = (By.CLASS_NAME, 'switch')
    BLANKET_AND_HANDKERCHIEFS_INPUT = (By.CLASS_NAME, 'switch-input')

    # 7. Helados
    ICE_CREAM_PLUS_BUTTON = (By.CLASS_NAME, 'counter-plus')
    ICE_CREAM_COUNTER_VALUE = (By.CLASS_NAME, 'counter-counter')

    # 8. Ordenar taxi y modal de búsqueda
    ORDER_TAXI_BUTTOM = (By.CLASS_NAME, 'smart-button-wrapper')
    CAR_SEARCH_MODAL = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # --- 1. Direcciones ---

    def enter_from_location(self, from_address):
        from_field = self.wait.until(EC.visibility_of_element_located(self.FROM_FIELD))
        from_field.clear()
        from_field.send_keys(from_address)

    def enter_to_location(self, to_address):
        to_field = self.wait.until(EC.visibility_of_element_located(self.TO_FIELD))
        to_field.clear()
        to_field.send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.enter_from_location(from_address)
        self.enter_to_location(to_address)

    def get_from_location(self):
        return self.wait.until(EC.visibility_of_element_located(self.FROM_FIELD)).get_property('value')

    def get_to_location(self):
        return self.wait.until(EC.visibility_of_element_located(self.TO_FIELD)).get_property('value')

        # --- 2. Tarifa Comfort ---

    def click_call_taxi_button(self):
        self.wait.until(EC.element_to_be_clickable(self.CALL_TAXI_BUTTON)).click()

    def select_comfort_tariff(self):
        self.wait.until(EC.element_to_be_clickable(self.COMFORT_TARIFF_CARD)).click()

    def get_selected_tariff(self):
        return self.wait.until(EC.visibility_of_element_located(self.ACTIVE_TARIFF_TITLE)).text

        # --- 3. Número de teléfono ---

    def click_phone_number_button(self):
        self.wait.until(EC.element_to_be_clickable(self.PHONE_NUMBER_BUTTON)).click()

    def enter_phone_number(self, phone_number):
        phone_field = self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT))
        phone_field.clear()
        phone_field.send_keys(phone_number)

    def click_phone_next_button(self):
        self.wait.until(EC.element_to_be_clickable(self.PHONE_NEXT_BUTTON)).click()

    def enter_sms_code(self, code):
        code_field = self.wait.until(EC.visibility_of_element_located(self.SMS_CODE_INPUT))
        code_field.clear()
        code_field.send_keys(code)

    def click_sms_confirm_button(self):
        self.wait.until(EC.element_to_be_clickable(self.SMS_CONFIRM_BUTTON)).click()

    def get_saved_phone_number(self):
        return self.wait.until(EC.visibility_of_element_located(self.SAVED_PHONE_TEXT)).text

        # --- 4. Método de pago (tarjeta) ---

    def click_payment_method_button(self):
        self.wait.until(EC.element_to_be_clickable(self.PAYMENT_METHOD_BUTTON)).click()

    def click_add_card_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_BUTTON)).click()

    def enter_card_details(self, card_number, card_code):
        number_field = self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER_INPUT))
        number_field.clear()
        number_field.send_keys(card_number)

        code_field = self.wait.until(EC.visibility_of_element_located(self.CARD_CODE_INPUT))
        code_field.clear()
        code_field.send_keys(card_code)
        code_field.send_keys(Keys.TAB)

    def click_add_card_confirm_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_CONFIRM_BUTTON)).click()

    def click_close_payment_modal_button(self):
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_PAYMENT_MODAL_BUTTON)).click()

    def add_credit_card(self, card_number, card_code):
        self.click_payment_method_button()
        self.click_add_card_button()
        self.enter_card_details(card_number, card_code)
        self.click_add_card_confirm_button()
        self.click_close_payment_modal_button()

    def get_saved_payment_method(self):
        return self.wait.until(EC.visibility_of_element_located(self.SAVED_PAYMENT_METHOD_TEXT)).text

        # --- 5. Comentario para el conductor ---

    def enter_comment_for_driver(self, message):
        comment_field = self.wait.until(EC.visibility_of_element_located(self.COMMENT_INPUT))
        comment_field.clear()
        comment_field.send_keys(message)

    def get_comment_for_driver(self):
        return self.wait.until(EC.visibility_of_element_located(self.COMMENT_INPUT)).get_property('value')

        # --- 6. Manta y pañuelos ---

    def click_blanket_and_handkerchiefs_switch(self):
        self.wait.until(EC.element_to_be_clickable(self.BLANKET_AND_HANDKERCHIEFS_SWITCH)).click()

    def is_blanket_and_handkerchiefs_selected(self):
        return self.wait.until(EC.presence_of_element_located(self.BLANKET_AND_HANDKERCHIEFS_INPUT)).is_selected()

        # --- 7. Helados (bucle movido aquí desde main.py) ---

    def order_ice_creams(self, count=2):
        plus_button = self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS_BUTTON))
        for _ in range(count):
            plus_button.click()

    def get_ice_cream_count(self):
        return int(self.wait.until(EC.visibility_of_element_located(self.ICE_CREAM_COUNTER_VALUE)).text)

        # --- 8. Ordenar taxi y modal de búsqueda ---

    def click_order_taxi_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_TAXI_BUTTON)).click()

    def is_car_search_modal_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(self.CAR_SEARCH_MODAL)).is_displayed()
