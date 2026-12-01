import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:

    # 1. LOCATORS
    _TITLE = (By.CLASS_NAME, "title")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price") 
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _SORT_FILTER = (By.CLASS_NAME, "product_sort_container")  
    _REMOVE_BUTTONS = (By.CLASS_NAME, "btn_inventory")    

    # 2. CONSTRUCTOR
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 3. METODOS DE CONSULTA
    def obtener_titulo(self):
        """Obtiene el titulo de la pagina de inventario."""
        titulo = self.wait.until(
            EC.visibility_of_element_located(self._TITLE)
        )

        logging.info("Título del inventario obtenido: %s", titulo.text)

        return titulo.text

    def obtener_titulo_navegador(self):
        """Obtiene el titulo de la pestaña del navegador."""
        return self.driver.title

    def obtener_productos(self):
        """Obtiene la lista de productos disponibles."""
        productos = self.wait.until(
            EC.presence_of_all_elements_located(self._PRODUCTS)
        )
        logging.info("Se encontraron %s productos en el inventario", len(productos))

        return productos

    # 4. METODOS DE ACCION
    def agregar_primer_producto(self):
        """Agrega el primer producto disponible al carrito."""
        primer_boton = self.wait.until(
            EC.element_to_be_clickable(self._ADD_BUTTONS)
        )        
        primer_boton.click()

        logging.info("Se agregó el primer producto al carrito")

        return self

    def obtener_contador_carrito(self):
        """Obtiene la cantidad de productos agregados al carrito."""
        badge = self.wait.until(
            EC.visibility_of_element_located(self._CART_BADGE)
        )
        return int(badge.text)

    def obtener_nombres_productos(self):
        """Obtiene los nombres de los productos."""
        nombres = self.wait.until(
            EC.presence_of_all_elements_located(self._PRODUCT_NAMES)
        )

        logging.info("Se encontraron %s nombres de productos", len(nombres))

        return nombres

    def obtener_precios_productos(self):
        """Obtiene los precios de los productos."""
        precios = self.wait.until(
            EC.presence_of_all_elements_located(self._PRODUCT_PRICES)
        )

        logging.info("Se encontraron %s precios de productos", len(precios))

        return precios

    #clase 9: Indica que esperamos que el método devuelva un valor booleano
    # def esta_menu_visible(self) -> bool:
    #     """Verifica si el boton de menu esta visible."""
    #     return self.driver.find_element(
    #         *self._MENU_BUTTON
    #     ).is_displayed()

    def esta_menu_visible(self) -> bool:
        """Verifica si el boton de menu esta visible."""

        boton_menu = self.wait.until(
            EC.visibility_of_element_located(self._MENU_BUTTON)
        )
        return boton_menu.is_displayed()

    def esta_filtro_visible(self) -> bool:
        """Verifica si el filtro de ordenamiento esta visible."""
        filtro = self.wait.until(
            EC.visibility_of_element_located(self._SORT_FILTER)
        )

        return filtro.is_displayed()


    def ordenar_precio_ascendente(self):
        """Ordena los productos de menor a mayor precio."""

        filtros = self.wait.until(
            EC.element_to_be_clickable(self._SORT_FILTER)
        )

        filtros.find_element(
            By.CSS_SELECTOR, "option[value='lohi']"   #lohi	Abreviatura de low to high (menor a mayor).
        ).click()

        logging.info("Se ordenaron los productos por precio ascendente")

        return self

    def obtener_texto_primer_boton(self):
        """Obtiene el texto del primer boton de producto."""
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CLASS_NAME, "btn_inventory"),
                "Remove"
            )
        )

        return self.driver.find_elements(*self._REMOVE_BUTTONS)[0].text

    def ir_al_carrito(self):
        """Navega a la pagina del carrito."""

        boton_carrito = self.wait.until(
                EC.element_to_be_clickable(self._CART_LINK)
            )

        boton_carrito.click()

        logging.info("Se navegó a la página del carrito")
        
        from pages.cart_page import CartPage
        return CartPage(self.driver)