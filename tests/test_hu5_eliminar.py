"""HU5: Eliminar herramienta."""


def test_eliminar_camino_feliz(logged, nombre):
    logged.create_tool(nombre)
    logged.row_button(nombre, "Eliminar")
    logged.click(".modal-box .btn-danger")
    logged.wait.until(lambda d: not logged.rows(nombre))


def test_eliminar_negativa_cancelar(logged, nombre):
    logged.create_tool(nombre)
    logged.row_button(nombre, "Eliminar")
    logged.click(".modal-box .btn-secondary")
    logged.open("/tools")
    assert logged.row(nombre)


def test_eliminar_limite_nombre_maximo(logged, nombre):
    largo = nombre.ljust(50, "x")
    logged.create_tool(largo)
    logged.row_button(largo, "Eliminar")
    assert largo in logged.el(".modal-box").text
    logged.click(".modal-box .btn-danger")
    logged.wait.until(lambda d: not logged.rows(largo))
    logged.open("/tools")
    logged.wait.until(lambda d: "Cargando..." not in d.find_element("tag name", "body").text)
    assert not logged.rows(largo)
