# 🚖 Automatización de Pruebas E2E (UI) — Urban Routes (Selenium + Pytest + POM)

- 📓 **Portafolio Visual:** [Notion · Portafolio de Sadoc Guevara ↗](https://n9.cl/5wa23)
- 💼 **LinkedIn:** [LinkedIn · Izanami Sadoc Guevara ↗](https://n9.cl/nc2s11)
- 📧 **Correo:** [izanamisadoc@gmail.com ↗](mailto:izanamisadoc@gmail.com)

---

## 🎫 Contexto Técnico e Historia de Usuario

**Motivo de la Solución:**

En la primera fase del proyecto Urban Routes, se construyó el esqueleto escalable en Python + Pytest junto con la verificación previa de disponibilidad de servidor (Health-Check).

En esta segunda fase completa, se implementó el patrón **Page Object Model (POM)** mediante **Selenium WebDriver** para automatizar de extremo a extremo el flujo crítico de solicitud de un viaje en tarifa Comfort, sustituyendo pausas estáticas por esperas explícitas (`WebDriverWait`) y validaciones funcionales (`assert`).

> **User Story:** "Como **QA Automation Engineer**, quiero **automatizar de extremo a extremo el flujo de solicitud de viaje en Urban Routes bajo el patrón Page Object Model**, para **validar de forma confiable y repetible la selección de ruta, tarifa Comfort, confirmación OTP por SMS, registro de tarjeta, requisitos adicionales y búsqueda de unidad sin falsos negativos**."

---

## ⚙️ Arquitectura Modular y Flujo de Validación (POM)

El proyecto está organizado bajo el principio **DRY (Don't Repeat Yourself)**, separación de responsabilidades (**Page Object Model**) y convenciones **PEP 8**, dividiendo la arquitectura en módulos independientes:

| Artefacto | Responsabilidad Técnica | Convenciones y Patrones Aplicados |
| :--- | :--- | :--- |
| **`data.py`** | Centraliza la URL del entorno y los datos de prueba (`ADDRESS_FROM`, `ADDRESS_TO`, `PHONE_NUMBER`, `CARD_NUMBER`, `CARD_CODE`, `MESSAGE_FOR_DRIVER`). | Constantes globales en **`UPPER_CASE`** según PEP 8. |
| **`helpers.py`** | Provee utilidades de soporte: verificación de conectividad HTTP/SSL (`is_url_reachable`) y extracción automática de códigos SMS mediante logs de red CDP (`retrieve_phone_code`). | Funciones puras reutilizables en **`snake_case`**. |
| **`pages.py`** | Define la clase `UrbanRoutesPage`, encapsulando todos los localizadores (`By.ID`, `By.CLASS_NAME`, `By.CSS_SELECTOR`, `By.XPATH`) y las acciones de interacción con esperas explícitas (`WebDriverWait`). | Patrón **Page Object Model (POM)**; localizadores en **`UPPER_CASE`** y métodos en **`snake_case`**. |
| **`main.py`** | Define la suite `TestUrbanRoutes`, el *hook* inicial `@classmethod def setup_class(cls)` (configuración de Chrome con logs de rendimiento y Health-Check) y los 8 escenarios E2E con aserciones. | Métodos de prueba prefijados con **`test_`**, compatibles con **Pytest**. |
| **`.gitignore`** | Excluye el entorno virtual local (`.venv/`), caché (`__pycache__/`, `.pytest_cache/`) y metadatos del IDE (`.idea/`) del control de versiones. | Higiene de repositorio y seguridad de entorno. |

---

## 🛡️ Enfoque de Calidad y Cobertura de Escenarios (8/8 passed)

<badge color="success">8/8 passed</badge>

La suite se encuentra completamente implementada y verificada con **Pytest**, cubriendo tanto la validación previa de infraestructura como el flujo funcional completo de usuario:

### 1. Precondición de Infraestructura (`setup_class`)

- Inicializa Google Chrome con `goog:loggingPrefs` para interceptar tráfico de red.
- Ejecuta `helpers.is_url_reachable(data.URBAN_ROUTES_URL)` una sola vez antes de toda la suite mediante `@classmethod`.

### 2. Cobertura Funcional E2E (8 Casos en Verde)

| # | Escenario | Validación Técnica |
| :---: | :--- | :--- |
| 1 | `test_set_route` | Configuración de puntos de origen y destino, validando mediante `assert` que ambos campos conserven las direcciones ingresadas. |
| 2 | `test_select_plan` | Despliegue de tarifas, selección del plan Comfort y verificación de que la tarjeta activa corresponda a dicha tarifa. |
| 3 | `test_fill_phone_number` | Registro telefónico, interceptación automática del código OTP/SMS desde los logs de red y comprobación del número guardado. |
| 4 | `test_fill_card` | Vinculación de método de pago con tarjeta (número, CVV de 3 dígitos y desenfoque con `Keys.TAB`), verificando el cambio de estado a "Tarjeta". |
| 5 | `test_comment_for_driver` | Envío de instrucciones personalizadas al conductor y validación de persistencia del texto en el campo de comentario. |
| 6 | `test_order_blanket_and_handkerchiefs` | Activación del interruptor de requisitos adicionales (manta y pañuelos) y verificación del estado seleccionado (`is_selected()`). |
| 7 | `test_order_2_ice_creams` | Iteración controlada (`for _ in range(2)`) sobre el contador + de helados, confirmando que el valor numérico alcance 2. |
| 8 | `test_car_search_model_appears` | Confirmación final de la orden y verificación del despliegue del modal de búsqueda de unidad (`order-body`). |

---

## 🚀 Ejecución Local

### 1. Clonar el repositorio y activar el entorno virtual

```bash
git clone https://github.com/Sadoc83/QA-Latam_Python_Automation.git

cd QA-Latam_Python_Automation

python3 -m venv .venv

source .venv/bin/activate  # macOS / Linux

pip install -r requirements.txt
```

### 2. Verificar el entorno y ejecutar la suite

Ejecutar la suite con salida estándar visible:

```bash
pytest main.py -v -s
```

### Resultado esperado

```text
8 passed
```

---

## 📂 Artefactos Relacionados

- 🧪 **[Suite Principal de Pruebas (`main.py`)](./main.py)**
- 🧭 **[Page Object Model (`pages.py`)](./pages.py)**
- 🗂️ **[Constantes y Datos de Prueba (`data.py`)](./data.py)**
- 🛠️ **[Funciones Auxiliares y Health-Check (`helpers.py`)](./helpers.py)**

---

## 📏 Convenciones para Nombrar el Código

1. [x] Los nombres de las variables se escriben en formato `snake_case` y describen claramente su propósito.
2. [x] Las constantes se escriben en mayúsculas (`UPPER_CASE`).
3. [x] Se utilizan comentarios para explicar bloques de código importantes.
4. [x] El código se organiza de forma modular bajo el patrón Page Object Model, importando bloques de código reutilizables cuando es necesario.
5. [x] No se utilizan funciones de espera innecesarias (`time.sleep`) que prolonguen la ejecución de las pruebas; se emplean esperas explícitas (`WebDriverWait`).
6. [x] Se sigue una convención para nombrar las pruebas: los nombres comienzan con `test_` y describen claramente el escenario que se está probando. Los títulos de las pruebas se proporcionan en las instrucciones de la tarea.