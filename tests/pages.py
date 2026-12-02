"""Page Object de la aplicación."""
import os
import time
from selenium.webdriver.common.keys import Keys

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.getenv("BASE_URL", "https://localhost:7189")
API_URL = os.getenv("API_URL", "https://localhost:7280")
PAUSA = float(os.getenv("PAUSA", "0"))  # segundos entre acciones, útil para el video


class App:
    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(driver, 30, ignored_exceptions=[StaleElementReferenceException])

    # --- utilidades ---
    def open(self, path):
        self.d.get(BASE_URL + path)

    def el(self, css):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, css)))

    def click(self, css):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, css))).click()
        time.sleep(PAUSA)

    def type(self, css, text):
        field = self.el(css)
        field.send_keys(Keys.CONTROL, "a")  # reemplaza sin dejar el campo vacío
        field.send_keys(str(text))
        field.send_keys(Keys.TAB)  # aplica el valor antes de hacer clic
        time.sleep(0.3 + PAUSA)

    def wait_url(self, path):
        self.wait.until(EC.url_to_be(BASE_URL + path))

    def wait_text(self, text):
        self.wait.until(lambda d: text in d.find_element(By.TAG_NAME, "body").text)

    # --- login ---
    def login(self, user="admin", password="Admin123!"):
        self.open("/login")
        self.type("#usuario", user)
        self.type("#clave", password)
        self.click("#btn-login")

    # --- herramientas ---
    def fill_tool(self, name, description, price):
        self.type("#nombre", name)
        self.type("#descripcion", description)
        self.type("#precio", price)
        self.click("#btn-guardar")

    def create_tool(self, name, description="Herramienta de prueba", price=25):
        self.click("#btn-nueva")
        self.fill_tool(name, description, price)
        self.wait_url("/tools")
        self.row(name)

    def row(self, name):
        xpath = f"//tbody/tr[td[2][normalize-space()='{name}']]"
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))

    def rows(self, name):
        return self.d.find_elements(By.XPATH, f"//tbody/tr[td[2][normalize-space()='{name}']]")

    def row_button(self, name, text):
        self.row(name).find_element(By.XPATH, f".//button[contains(., '{text}')]").click()
        time.sleep(PAUSA)

    def open_edit(self, name):
        self.row_button(name, "Editar")
        # esperar a que el formulario cargue los datos existentes
        self.wait.until(lambda d: d.find_element(By.ID, "nombre").get_attribute("value") == name)

    def cleanup(self, prefix):
        """Borra por la API (desde el navegador) las herramientas creadas por la prueba."""
        self.d.execute_async_script(
            """
            const [api, prefix, done] = arguments;
            fetch(api + '/api/Tools').then(r => r.json())
              .then(list => Promise.all(list.filter(t => t.name.startsWith(prefix))
                .map(t => fetch(api + '/api/Tools/' + t.id, {method: 'DELETE'}))))
              .then(() => done(), () => done());
            """,
            API_URL, prefix)
