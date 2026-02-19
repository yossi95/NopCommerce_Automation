import allure
import pytest
from tests.base_test import BaseTest


@allure.epic("Search Functionality")
@allure.feature("Search Results Page Logic")
class TestSearchResults(BaseTest):

    # --- 3 טסטים קריטיים (CRITICAL) ---

    @allure.story("Search Accuracy")
    @allure.title("TC-001: Search by Exact Product Name")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "Verify that searching for an exact product name returns the correct item as the primary result.")
    def test_search_by_exact_name(self):
        product_name = "Apple MacBook Pro"
        with allure.step(f"Search for exact name: {product_name}"):
            self.shopping_cart_page.search_product(product_name)

        with allure.step("Verify the first result matches the searched name"):
            actual_name = self.search_result_page.get_first_result_name()
            assert product_name in actual_name, f"Expected {product_name} but got {actual_name}"

    @allure.story("Search Relevance")
    @allure.title("TC-002: Search Results Relevance Check")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Ensure that all products returned in the search results contain the search keyword.")
    def test_search_results_relevance(self):
        keyword = "Laptop"
        with allure.step(f"Search for keyword: {keyword}"):
            self.shopping_cart_page.search_product(keyword)

        with allure.step("Verify all returned products contain the keyword"):
            results_list = self.search_result_page.get_all_product_names()
            for name in results_list:
                assert keyword.lower() in name.lower(), f"Product '{name}' does not contain keyword '{keyword}'"

    @allure.story("Filtering")
    @allure.title("TC-003: Price Range Filter - End to End")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_price_range_filter_best_practice(self):
        min_p, max_p = 500, 1500

        with allure.step(f"Filter products by URL: {min_p} - {max_p}"):
            self.shopping_cart_page.search_product("Computer")
            self.search_result_page.apply_price_filter(min_p, max_p)

        with allure.step("Verify products in results are within range"):
            prices = self.search_result_page.get_all_product_prices()
            for price in prices:
                assert min_p <= price <= max_p, f"Product price {price} is out of range!"

        with allure.step("Verify Slider UI is updated to reflect the URL parameters"):
            ui_min, ui_max = self.search_result_page.get_slider_ui_range()

            assert ui_min == min_p and ui_max == max_p, f"UI Slider shows {ui_min}-{ui_max} instead of {min_p}-{max_p}"
    # --- 2 טסטים נורמליים (NORMAL) ---

    @allure.story("Sorting")
    @allure.title("TC-004: Sort by Price: Low to High")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Verify that products are correctly sorted from lowest to highest price.")
    def test_sort_price_low_to_high(self):
        with allure.step("Search for products and apply 'Price: Low to High' sorting"):
            self.shopping_cart_page.search_product("Notebook")
            self.search_result_page.sort_by_text("Price: Low to High")

        with allure.step("Verify prices are in ascending order"):
            prices = self.search_result_page.get_all_product_prices()
            assert prices == sorted(prices), "Prices are not sorted correctly from low to high"

    @allure.story("Search Accuracy")
    @allure.title("TC-005: Search with No Results Found")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Verify that a proper 'No results' message is displayed for non-existent products.")
    def test_search_no_results(self):
        invalid_item = "XYZ123GIBBERISH"
        with allure.step(f"Search for a non-existent item: {invalid_item}"):
            self.shopping_cart_page.search_product(invalid_item)

        with allure.step("Verify the 'No products found' message is displayed"):
            msg = self.search_result_page.get_no_results_message()
            assert "No products were found" in msg, f"Expected error message not found. Got: {msg}"