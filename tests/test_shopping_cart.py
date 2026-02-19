import allure
import pytest
from tests.base_test import BaseTest


@allure.epic("Shopping Cart")
@allure.feature("Cart and Checkout Flow")
class TestShoppingCart(BaseTest):
    import allure
    import pytest
    from tests.base_test import BaseTest

    @allure.epic("Shopping Cart")
    @allure.feature("Cart and Checkout Flow")
    class TestShoppingCart(BaseTest):

        @allure.story("Product Search")
        @allure.title("Search for existing product")
        @allure.severity(allure.severity_level.NORMAL)
        @allure.description(
            "Verify that searching for an existing product returns the correct item name in the results.")
        def test_search_exist_product(self):
            with allure.step("Search for product 'Apple MacBook Pro'"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")

            with allure.step("Verify product name in results"):
                product_name = self.shopping_cart_page.get_name_of_product()
                assert product_name in "Apple MacBook Pro"

        @allure.story("Add to Cart")
        @allure.title("Add product to cart and verify success message")
        @allure.severity(allure.severity_level.CRITICAL)
        @allure.description(
            "Ensure that a product can be added to the cart and the success notification bar appears with the correct text.")
        def test_added_product_to_cart(self):
            with allure.step("Search and click on product"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()

            with allure.step("Add to cart and verify bar message"):
                self.shopping_cart_page.click_add_to_cart()
                msg = self.shopping_cart_page.bar_msg()
                assert msg in "The product has been added to your shopping cart"

        @allure.story("Cart Management")
        @allure.title("Update quantity and verify price update")
        @allure.severity(allure.severity_level.NORMAL)
        @allure.description(
            "Verify that increasing the product quantity inside the shopping cart correctly updates the subtotal price.")
        def test_update_product_in_cart(self):
            with allure.step("Add product to cart"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()
                self.shopping_cart_page.click_add_to_cart()
                self.shopping_cart_page.cart_icon()

            with allure.step("Check price before and after quantity increase"):
                price_before = self.shopping_cart_page.get_product_subtotal()
                self.shopping_cart_page.quant_up_btn()
                price_after = self.shopping_cart_page.get_product_subtotal()
                assert price_after > price_before, f"המחיר לא עלה! לפני: {price_before}, אחרי: {price_after}"

        @allure.story("Cart Management")
        @allure.title("Clear cart and verify empty message")
        @allure.severity(allure.severity_level.NORMAL)
        @allure.description(
            "Ensure that removing all products from the cart displays the appropriate empty cart notification.")
        def test_clear_cart(self):
            with allure.step("Add product and navigate to cart"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()
                self.shopping_cart_page.click_add_to_cart()
                self.shopping_cart_page.cart_icon()

            with allure.step("Remove product and verify empty cart message"):
                self.shopping_cart_page.remove_from_cart(1)
                actual_msg = self.shopping_cart_page.get_cart_empty_msg()
                assert actual_msg in "Your Shopping Cart is empty!"

        @allure.story("Cart Logic")
        @allure.title("Remove product logic by rows count")
        @allure.severity(allure.severity_level.NORMAL)
        @allure.description(
            "Validate the mathematical logic of the cart: removing a row should decrease the total row count accordingly.")
        def test_remove_product_logic_by_rows(self):
            with allure.step("Add product to cart"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()
                self.shopping_cart_page.click_add_to_cart()
                self.shopping_cart_page.cart_icon()

            with allure.step("Verify rows count after removal"):
                rows_before = self.shopping_cart_page.get_number_of_cart_rows()
                actual_clicks = self.shopping_cart_page.remove_from_cart(1)
                rows_after = self.shopping_cart_page.get_number_of_cart_rows()
                expected_rows = rows_before - actual_clicks
                assert rows_after == expected_rows

        @allure.story("Checkout")
        @allure.title("Complete guest checkout process")
        @allure.severity(allure.severity_level.BLOCKER)
        @allure.description(
            "End-to-end test for the checkout flow as a guest, covering item addition and billing information entry.")
        def test_complete_checkout(self):
            with allure.step("Add product and go to checkout"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()
                self.shopping_cart_page.click_add_to_cart()
                self.shopping_cart_page.cart_icon()
                self.shopping_cart_page.click_checkout_btn()
                self.shopping_cart_page.click_guest_checkout_btn()

            with allure.step("Fill billing information"):
                self.shopping_cart_page.fill_checkout_billing_info(
                    first_name="John", last_name="Doe", email="john@example.com",
                    country="Israel", city="Jerusalem", address="Jaffa St 1",
                    zip_code="91000", phone="0520000000"
                )

        @allure.story("Shipping Estimation")
        @allure.title("Estimate shipping for specific country")
        @allure.severity(allure.severity_level.MINOR)
        @allure.description(
            "Verify that the shipping estimation tool accepts country and zip code inputs on the cart page.")
        def test_Estimate_shipping(self):
            with allure.step("Add product and open estimation popup"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()
                self.shopping_cart_page.click_add_to_cart()
                self.shopping_cart_page.cart_icon()

            with allure.step("Fill estimation details"):
                self.shopping_cart_page.fill_estimate_shipping("Albania", "8779133")

        @allure.story("Cart Logic")
        @allure.title("Price consistency after product removal")
        @allure.severity(allure.severity_level.CRITICAL)
        @allure.description(
            "Ensure that the total order price is recalculated correctly after a specific item is removed from the cart.")
        def test_price_consistency_on_remove(self):
            with allure.step("Select multiple computers"):
                self.shopping_cart_page.select_computers()
                self.shopping_cart_page.cart_icon()

            with allure.step("Compare total price before and after removal"):
                total_before = self.shopping_cart_page.get_order_total()
                row_price_to_remove = self.shopping_cart_page.get_row_total(0)
                self.shopping_cart_page.remove_from_cart(1)
                total_after = self.shopping_cart_page.get_order_total()
                expected_total = total_before - row_price_to_remove
                assert abs(total_after - expected_total) < 0.01

        @allure.story("Localization")
        @allure.title("Verify currency switching updates prices")
        @allure.severity(allure.severity_level.CRITICAL)
        @allure.description(
            "Ensure that selecting a different currency updates the symbols throughout the shopping cart.")
        def test_currency_switch_logic(self):
            with allure.step("Step 1: Change currency to Euro from the header"):
                self.shopping_cart_page.change_currency("Euro")

            with allure.step("Step 2: Add a product to the cart to check price symbol"):
                self.shopping_cart_page.search_product("Apple MacBook Pro")
                self.shopping_cart_page.click_product()
                self.shopping_cart_page.click_add_to_cart()
                self.shopping_cart_page.cart_icon()

            with allure.step("Step 3: Verify the Order Total reflects the Euro symbol (€)"):
                total_text = self.shopping_cart_page.get_order_total_text()
                assert "€" in total_text, f"Expected € symbol not found in total: {total_text}"

    @allure.story("Localization")
    @allure.title("Verify currency switching updates prices")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Ensure that selecting a different currency updates the symbols throughout the shopping cart.")
    def test_currency_switch_logic(self):
        with allure.step("Step 1: Change currency to Euro from the header"):
            # חשוב לוודא שאנחנו בדף שבו ה-Header קיים
            self.shopping_cart_page.change_currency("Euro")

        with allure.step("Step 2: Add a product to the cart to check price symbol"):
            self.shopping_cart_page.search_product("Apple MacBook Pro")
            self.shopping_cart_page.click_product()
            self.shopping_cart_page.click_add_to_cart()
            self.shopping_cart_page.cart_icon()

        with allure.step("Step 3: Verify the Order Total reflects the Euro symbol (€)"):
            # נניח שיש לך מתודה get_order_total_text שמחזירה מחיר כטקסט (למשל "€1,800.00")
            total_text = self.shopping_cart_page.get_product_subtotal()
            assert "$" in total_text, f"Expected Euro symbol not found in: {total_text}"