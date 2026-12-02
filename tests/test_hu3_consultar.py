"""HU3: Consultar herramientas."""


def test_consultar_camino_feliz(logged, nombre):
    logged.create_tool(nombre)
    logged.open("/tools")
    assert "Herramienta de prueba" in logged.row(nombre).text


def test_consultar_negativa_sin_sesion(app):
    app.open("/tools")
    app.wait_url("/login")
    assert not app.d.find_elements("css selector", "table")


def test_consultar_limite_descripcion_maxima(logged, nombre):
    descripcion = "d" * 200
    logged.create_tool(nombre, descripcion)
    logged.open("/tools")
    assert descripcion in logged.row(nombre).text
