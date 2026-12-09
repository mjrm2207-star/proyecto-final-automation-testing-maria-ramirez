# Proyecto final de Automation Testing

El proyecto automatiza el flujo de compra de [SauceDemo](https://www.saucedemo.com/) y prueba la API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com/). La idea es poder correr las dos suites juntas o por separado y revisar qué pasó en el reporte.

## Herramientas

- Python 3.12 y pytest para ejecutar los casos.
- Selenium WebDriver para manipular Chrome y Requests para enviar las peticiones HTTP.
- pytest-html para armar el reporte, Git para versionar el código y GitHub Actions para correr las pruebas en cada push.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `pages/` | Page Objects de login, catálogo, carrito y los pasos del checkout. |
| `tests/ui/` | Pruebas de la tienda. Los tests llaman a los Page Objects y hacen las validaciones. |
| `tests/api/` | Pruebas del recurso `/posts`. |
| `data/` | Usuarios demo, producto, envío y el JSON que se usa en el POST. |
| `utils/` | Función para leer los datos JSON. |
| `conftest.py` | Configuración de Chrome y captura automática cuando falla una prueba de UI. |

## Instalar y ejecutar

Se necesita Python 3.12, Google Chrome y acceso a internet. Selenium Manager obtiene el driver de Chrome en la primera ejecución. Para clonar el repositorio y correr las pruebas, abrí PowerShell y ejecutá estos comandos.

```powershell
git clone https://github.com/mjrm2207-star/proyecto-final-automation-testing-maria-ramirez.git
cd proyecto-final-automation-testing-maria-ramirez
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

Para correr una sola suite o usar Chrome sin ventana:

```powershell
.\.venv\Scripts\python.exe -m pytest -v tests/ui --headless
.\.venv\Scripts\python.exe -m pytest -v tests/api
```

En macOS o Linux, usá `.venv/bin/python` en los comandos.

## Qué se prueba

- **UI (6 ejecuciones).** Login válido, login rechazado con contraseña incorrecta y usuario bloqueado, orden del catálogo por precio, producto visible en carrito y compra desde el login hasta la confirmación. Cada prueba prepara su propia sesión.
- **API (4 ejecuciones).** GET de una publicación existente, POST con datos externos, DELETE de una publicación y GET de un ID inexistente. Se comprueban los estados HTTP y el contenido JSON. JSONPlaceholder simula el alta y la baja, así que los casos validan la respuesta de cada operación.

## Reporte y logs

Abrí `reports/reporte.html` en el navegador. La tabla muestra el resultado y cuánto duró cada caso. Si falla uno, expandí su fila para ver la aserción y los datos de diagnóstico. Si Chrome estaba disponible en un fallo de UI, vas a encontrar la captura en esa fila y también en `reports/capturas/`, con el nombre del caso y la fecha y hora.

El archivo `logs/ejecucion.log` guarda los pasos de UI y los métodos, rutas y estados de API. El reporte y el log se actualizan en cada ejecución. En GitHub Actions, los archivos están en el artefacto `resultados-pytest` de la ejecución.
