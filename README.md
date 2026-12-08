# 🚖 Arquitectura Base y Health-Check de Automatización UI — Urban Routes (Selenium + Pytest)

* 📓 **Portafolio Visual:** [` Notion · Portafolio de Sadoc Guevara ↗ `](https://n9.cl/34vyvx)
* 💼 **LinkedIn:** [` LinkedIn · Izanami Sadoc Guevara ↗ `](https://n9.cl/nc2s11)
* 📧 **Correo:** [` izanamisadoc@gmail.com ↗ `](mailto:izanamisadoc@gmail.com)
---

## 🎫 Contexto Técnico e Historia de Usuario

**Motivo de la Solución:**
Antes de automatizar interacciones complejas en el navegador con Selenium WebDriver, un framework de pruebas profesional requiere una arquitectura modular que separe los datos de prueba de la lógica de ejecución, aísle las dependencias del sistema y valide que el entorno bajo prueba (*SUT - System Under Test*) esté operativo antes de lanzar la suite. En esta primera fase del proyecto **Urban Routes**, se construyó el esqueleto escalable en **Python + Pytest** junto con una validación previa de disponibilidad de servidor (*Health-Check*).

> **User Story:** *"Como **QA Automation Engineer**, quiero **contar con una estructura modular de pruebas en Python/Pytest que valide automáticamente la disponibilidad del servidor de Urban Routes antes de ejecutar los escenarios**, para **garantizar entornos aislados, datos centralizados y evitar falsos negativos por caídas de infraestructura**."*

---

## ⚙️ Arquitectura Modular y Flujo de Validación

El proyecto está organizado bajo el principio **DRY (Don't Repeat Yourself)** y convenciones **PEP 8**, dividiendo responsabilidades en archivos independientes:

| Artefacto | Responsabilidad Técnica | Convenciones y Patrones Aplicados |
| :--- | :--- | :--- |
| **`data.py`** | Centraliza la URL del entorno y los datos de prueba (`ADDRESS_FROM`, `ADDRESS_TO`, `PHONE_NUMBER`, `CARD_NUMBER`, `CARD_CODE`, `MESSAGE_FOR_DRIVER`). | Constantes globales en **`UPPER_CASE`** según PEP 8. |
| **`helpers.py`** | Provee utilidades de soporte: verificación de conectividad HTTP/SSL (`is_url_reachable`) y extracción de códigos SMS mediante logs de red CDP (`retrieve_phone_code`). | Funciones puras reutilizables en **`snake_case`**. |
| **`main.py`** | Define la suite `TestUrbanRoutes`, el *hook* inicial `@classmethod def setup_class(cls)` y los 8 escenarios E2E del flujo de pedido de viaje. | Métodos de prueba prefijados con **`test_`** compatibles con **Pytest**. |
| **`.gitignore`** | Excluye el entorno virtual local (`.venv/`) y metadatos del IDE (`.idea/`) del control de versiones. | Higiene de repositorio y seguridad de entorno. |

---

## 🛡️ Enfoque de Calidad y Cobertura de Escenarios (Mentalidad QA)

Aunque la lógica de interacción con el DOM se implementará en la Fase 2 (Sprint 9), la arquitectura quedó diseñada y verificada con **Pytest** cubriendo los siguientes controles:

* **Pre-condición de Infraestructura (`setup_class`):** Ejecuta `helpers.is_url_reachable(data.URBAN_ROUTES_URL)` una sola vez antes de toda la suite mediante `@classmethod`. Si el servidor efímero está activo (`HTTP 200`), confirma conexión en consola; de lo contrario, alerta de inmediato sobre la indisponibilidad del entorno.
* **Trazabilidad del Flujo E2E (8 Escenarios Base):**
  1. `test_set_route`: Configuración de puntos de origen y destino.
  2. `test_select_plan`: Selección de tarifa *Comfort*.
  3. `test_fill_phone_number`: Registro telefónico y preparación para validación OTP/SMS.
  4. `test_fill_card`: Vinculación de método de pago con tarjeta.
  5. `test_comment_for_driver`: Envío de instrucciones personalizadas al conductor.
  6. `test_order_blanket_and_handkerchiefs`: Activación de requisitos adicionales (manta y pañuelos).
  7. `test_order_2_ice_creams`: Iteración controlada (`for i in range(2)`) para solicitud múltiple de artículos.
  8. `test_car_search_model_appears`: Verificación de despliegue del modal de búsqueda de unidad.

---

## 🚀 Ejecución Local

1. Clonar el repositorio y activar el entorno virtual:
   ```bash
   git clone https://github.com
   cd QA-Latam_Python_Automation
   python3 -m venv .venv
   source .venv/bin/activate  # macOS / Linux
   pip install -r requirements.txt
   ```
2. Ejecutar la suite con salida estándar visible (`-s`) para auditar el estado de conexión:
   ```bash
   pytest main.py -s
   ```

---

## 📂 Artefactos Relacionados
* 🧪 **[Suite Principal de Pruebas (`main.py`)](./main.py)**
* 🗂️ **[Constantes y Datos de Prueba (`data.py`)](./data.py)**
* 🛠️ **[Funciones Auxiliares y Health-Check (`helpers.py`)](./helpers.py)**

## Convenciones para nombrar el código

1. [✓] Los nombres de las variables se escriben en formato `snake_case` y describen claramente su propósito.
2. [✓] Las constantes se escriben en mayúsculas.
3. [✓] Se utilizan comentarios para explicar bloques de código importantes.
4. [✓] El código se organiza de forma modular, importando bloques de código reutilizables cuando sea necesario.
5. [✓] No se utilizan funciones de espera innecesarias que prolonguen la ejecución de las pruebas.
6. [✓] Se sigue una convención para nombrar las pruebas: los nombres comienzan con `test_` y describen claramente el escenario que se está probando. Los títulos de las pruebas se proporcionan en las instrucciones de la tarea.
