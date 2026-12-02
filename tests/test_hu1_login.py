"""HU1: Inicio de sesión."""


def test_login_camino_feliz(app):
    app.login()
    app.wait_url("/tools")
    assert app.el("#btn-logout").is_displayed()


def test_login_negativa_clave_incorrecta(app):
    app.login(password="incorrecta")
    assert "incorrectos" in app.el("#login-error").text
    assert app.d.current_url.endswith("/login")


def test_login_limite_longitud_maxima(app):
    app.login(user="u" * 21, password="c" * 31)
    assert len(app.el("#usuario").get_attribute("value")) == 20
    assert len(app.el("#clave").get_attribute("value")) == 30
    assert app.el("#login-error").is_displayed()
