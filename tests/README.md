# Pruebas automatizadas (Selenium + pytest)

Requisitos: Python 3.10+, Google Chrome, API y web corriendo con el perfil `https`.

    cd tests
    python -m pip install -r requirements.txt
    python -m pytest

- Usuario de prueba: `admin` / `Admin123!`
- Reporte HTML: `tests/reports/reporte.html`
- Capturas: `tests/reports/screenshots/`
- Ejecución más lenta (video): en PowerShell, `$env:PAUSA="0.7"`
