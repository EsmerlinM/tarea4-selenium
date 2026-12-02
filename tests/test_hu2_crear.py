"""HU2: Crear herramienta."""


def test_crear_camino_feliz(logged, nombre):
    logged.create_tool(nombre, "Taladro de percusion", 35)
    assert "Taladro de percusion" in logged.row(nombre).text


def test_crear_negativa_campos_vacios(logged):
    logged.click("#btn-nueva")
    logged.click("#btn-guardar")
    logged.wait_text("El nombre es obligatorio")
    logged.wait_text("La descripción es obligatoria")
    logged.wait_text("El precio debe estar entre 1 y 10000")
    assert logged.d.current_url.endswith("/tools/new")


def test_crear_limite_nombre_y_precio(logged, nombre):
    largo = nombre.ljust(50, "x")
    logged.click("#btn-nueva")
    logged.fill_tool(largo + "x", "Limite", 1)  # 51 caracteres: se rechaza
    logged.wait_text("El nombre debe tener entre 3 y 50 caracteres")
    logged.type("#nombre", largo)  # 50 caracteres y precio mínimo: se acepta
    logged.click("#btn-guardar")
    logged.wait_url("/tools")
    assert logged.row(largo)
