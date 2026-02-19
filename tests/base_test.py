

import pytest

from pages.login_page import LoginPage
from pages.search_result_page import SearchResultsPage
from pages.shopping_cart_page import ShoppingCartPage


@pytest.mark.usefixtures("setup_driver")
class BaseTest:
    login_page: LoginPage
    shopping_cart_page:ShoppingCartPage
    # shopping_cart_locators:shoppingCartLocators
    search_result_page:SearchResultsPage



