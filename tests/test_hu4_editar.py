"""HU4: Editar herramienta."""


def test_editar_camino_feliz(logged, nombre):
    logged.create_tool(nombre)
    logged.open_edit(nombre)
    logged.type("#descripcion", "Descripcion actualizada")
    logged.click("#btn-guardar")
    logged.wait_url("/tools")
    assert "Descripcion actualizada" in logged.row(nombre).text


def test_editar_negativa_precio_negativo(logged, nombre):
    logged.create_tool(nombre)
    logged.open_edit(nombre)
    logged.type("#precio", -5)
    logged.click("#btn-guardar")
    logged.wait_text("El precio debe estar entre 1 y 10000")
    assert "/tools/edit/" in logged.d.current_url


def test_editar_limite_precio_maximo(logged, nombre):
    logged.create_tool(nombre)
    logged.open_edit(nombre)
    logged.type("#precio", 10001)  # sobre el máximo: se rechaza
    logged.click("#btn-guardar")
    logged.wait_text("El precio debe estar entre 1 y 10000")
    logged.type("#precio", 10000)  # máximo exacto: se acepta
    logged.click("#btn-guardar")
    logged.wait_url("/tools")
    assert "10" in logged.row(nombre).text
    logged.open_edit(nombre)
    assert float(logged.el("#precio").get_attribute("value")) == 10000
