# Proyecto Final - Automation QA

Proyecto de automatización de pruebas funcionales de UI y API REST, desarrollado como parte del curso **Automation QA de Talento Lab**.

## 1. Objetivo

El objetivo del proyecto es implementar pruebas automatizadas utilizando Python, Pytest, Selenium WebDriver y Requests, aplicando buenas prácticas de organización, reutilización de código, parametrización, generación de reportes y registro de ejecución.

## 2. Aplicaciones utilizadas

**Pruebas web:** [SauceDemo](https://www.saucedemo.com/)

**Pruebas API:** [JSONPlaceholder](https://jsonplaceholder.typicode.com/)

## 3. Pruebas automatizadas

### Pruebas de interfaz web (UI)

Se implementaron **17 pruebas automatizadas**, organizadas por funcionalidad:

- **Login:** autenticación válida, inválida y escenarios parametrizados.
- **Inventario:** visualización del catálogo, elementos de interfaz y ordenamiento.
- **Carrito:** agregado de productos, navegación y verificación de productos.
- **Checkout:** proceso de compra exitoso y validación de campos obligatorios.

Las pruebas utilizan el patrón **Page Object Model (POM)** para separar la lógica de interacción con las páginas de los casos de prueba.

Se utilizan archivos JSON para ejecutar escenarios con diferentes datos.

### Pruebas de API REST

Se implementaron **3 pruebas automatizadas** sobre JSONPlaceholder:

- **GET:** consulta de una publicación, validando el código HTTP 200 y el contenido JSON.
- **POST:** creación simulada de una publicación, validando el código HTTP 201 y los datos de respuesta.
- **DELETE:** eliminación simulada de una publicación, validando el código HTTP 200 y la respuesta recibida.

JSONPlaceholder simula las operaciones de escritura; los cambios no persisten permanentemente.

## 4. Tecnologías utilizadas

- Python 3.13
- Pytest
- Selenium WebDriver
- Requests
- pytest-html
- Google Chrome
- Git y GitHub

## 5. Estructura del proyecto

```text
proyecto-final-automation-testing-natalia-coronel/
├── data/
│   ├── login.json
│   └── checkout.json
├── pages/
│   └── cart_page.py
│   └── checkout_page.py
│   └── inventory_page.py
│   └── login_page.py
├── tests/
│   ├── conftest.py
│   ├── test_login.py
│   ├── test_inventario.py
│   ├── test_carrito.py
│   └── test_checkout.py
├── tests_api/
│   ├── test_get_posts.py
│   ├── test_post_posts.py
│   └── test_delete_posts.py
├── reportes/
│   └── capturas/
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## 6. Instalación y configuración

Clonar el repositorio:

```bash
git clone https://github.com/solesBlue/proyecto-final-automation-testing-natalia-coronel.git
```

Ingresar a la carpeta del proyecto e instalar las dependencias.

En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Para las pruebas UI, se requiere Google Chrome instalado.

## 7. Ejecución de pruebas

**Ejecutar todas las pruebas:**

```powershell
python -m pytest tests/ tests_api/
```

**Ejecutar solamente las pruebas UI:**

```powershell
python -m pytest tests/
```

**Ejecutar solamente las pruebas API:**

```powershell
python -m pytest tests_api/
```

La configuración `pytest.ini` permite generar automáticamente el reporte HTML y los registros de logging.

## 8. Reportes y evidencias

Las ejecuciones generan:

- `reportes/reporte.html`: reporte HTML con resultados y duración de las pruebas.
- `reportes/ejecucion.log`: registro de ejecución mediante el módulo `logging` de Python.
- `reportes/capturas/`: capturas de pantalla generadas automáticamente cuando falla una prueba UI.

Las capturas de fallos se incorporan también al reporte HTML.

Los reportes, logs y capturas generados durante la ejecución no se versionan en Git.

## 9. Control de versiones

El proyecto utiliza Git y GitHub para registrar los cambios en el código fuente.

Repositorio: https://github.com/solesBlue/proyecto-final-automation-testing-natalia-coronel

## 10. Estado del proyecto

Se encuentran implementadas las pruebas UI y API, la parametrización de datos, los reportes HTML, las capturas de fallos y el logging.

Se encuentra pendiente la validación final de regresión y la revisión integral de la entrega.
