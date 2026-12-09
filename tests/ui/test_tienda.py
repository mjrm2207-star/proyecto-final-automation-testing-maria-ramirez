import pytest

from pages.cart_page import CartPage
from pages.checkout_page import (
    CheckoutCompletePage,
    CheckoutInformationPage,
    CheckoutOverviewPage,
)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.test_data import load_json


DATA = load_json("saucedemo.json")


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def inventory(login_page):
    login_page.login(**DATA["valid_user"])
    return InventoryPage(login_page.driver)


def test_login_valido(inventory):
    assert inventory.heading() == "Products"


@pytest.mark.parametrize(
    "case", DATA["invalid_logins"], ids=[case["id"] for case in DATA["invalid_logins"]]
)
def test_login_rechazado(login_page, case):
    login_page.login(case["username"], case["password"])
    assert case["message"] in login_page.error_message()


def test_catalogo_ordenado_por_precio(inventory):
    inventory.sort_by_price_ascending()
    prices = inventory.prices()

    assert len(set(prices)) > 1
    assert prices == sorted(prices)


def test_producto_visible_en_carrito(driver, inventory):
    product = DATA["product"]
    inventory.add_product(product["slug"])
    inventory.open_cart()

    assert CartPage(driver).product_name() == product["name"]


def test_compra_completa(driver, inventory):
    product = DATA["product"]
    inventory.add_product(product["slug"])
    inventory.open_cart()

    CartPage(driver).start_checkout()
    CheckoutInformationPage(driver).enter_shipping_data(**DATA["shipping"])
    overview = CheckoutOverviewPage(driver)

    assert overview.product_name() == product["name"]
    overview.finish_order()
    assert CheckoutCompletePage(driver).confirmation_message() == "Thank you for your order!"
