from selenium.webdriver.common.by import By


class CartLocators(object):
    SEARCH_BOX = (By.CSS_SELECTOR, "#small-searchterms")
    SEARCH_BTN = (By.CSS_SELECTOR, ".button-1.search-box-button")
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product-title")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "#add-to-cart-button-4")
    BAR_NOTIFICATION = (By.CSS_SELECTOR, ".bar-notification.success")
    # לחיצה על "Apple MacBook Pro"
    PRODUCT_LINK = (By.CSS_SELECTOR, 'a[href="/apple-macbook-pro"]')

    QUANTITY_UP = (By.CSS_SELECTOR, ".quantity.up")
    PRODUCT_SUBTOTAL = (By.CSS_SELECTOR, ".product-subtotal")
    ICON_CART = (By.CSS_SELECTOR, "a.ico-cart")
    REMOVE_FROM_CART_BTN = (By.CSS_SELECTOR, "#removefromcart35")
    CHECKOUT_BTN = (By.CSS_SELECTOR, "#checkout")
    TERMS_CHECKBOX = (By.CSS_SELECTOR, "#termsofservice")
    CHECKOUT_GUEST_BTN = (By.CSS_SELECTOR, "[type='button']")

    # class CheckoutLocators:
    # --- שדות פרטיים ---
    FIRST_NAME = (By.CSS_SELECTOR, "input#BillingNewAddress_FirstName")
    LAST_NAME = (By.CSS_SELECTOR, "input#BillingNewAddress_LastName")
    EMAIL = (By.CSS_SELECTOR, "input#BillingNewAddress_Email")

    # --- שדות כתובת ---
    COUNTRY_DROPDOWN = (By.CSS_SELECTOR, "select#BillingNewAddress_CountryId")
    ADDRESS_1 = (By.CSS_SELECTOR, "input#BillingNewAddress_Address1")
    ZIP_CODE = (By.CSS_SELECTOR, "input#BillingNewAddress_ZipPostalCode")
    PHONE_NUMBER = (By.CSS_SELECTOR, "input#BillingNewAddress_PhoneNumber")
    CITY = (By.CSS_SELECTOR, "input#BillingNewAddress_City")
    STATE_DROPDOWN = (By.CSS_SELECTOR, "select#BillingNewAddress_StateProvinceId")

    # --- כפתורי ניווט ---
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "button.new-address-next-step-button")
    CART_EMPTY_MSG=(By.CSS_SELECTOR, ".no-data")
    QUANTITY_CART=(By.CSS_SELECTOR, ".cart-qty")
    REMOVE_CHECKBOXES = (By.CSS_SELECTOR, ".remove-btn")

    # כל שורות המוצרים בטבלה
    CART_ROWS = (By.CSS_SELECTOR, "table.cart tbody tr")
    # כפתורי ה-X להסרה
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button.remove-btn")
    # מספר המוצרים המופיע באייקון העגלה (למעלה)
    CART_QTY_ICON = (By.CSS_SELECTOR, "span.cart-qty")

    ORDER_TOTAL = (By.CSS_SELECTOR, "tr.order-total span.value-summary strong")

    # (אופציונלי) מחיר הביניים לפני מיסים ומשלוח
    ORDER_SUBTOTAL = (By.CSS_SELECTOR, "tr.order-subtotal span.value-summary")

    PRODUCT_SUBTOTALS = (By.CSS_SELECTOR, "td.subtotal span.product-subtotal")
    COMPUTERS_LINK=(By.CSS_SELECTOR, "a.menu__link")
    NOTEBOOKS_CATEGORY = (By.CSS_SELECTOR, "a[title='Show products in category Notebooks']")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.product-box-add-to-cart-button")
    PRODUCT_BOXES = (By.CSS_SELECTOR, "div.item-grid div.item-box")

    ESTIMATE_SHIPPING_BUTTON = (By.ID, "open-estimate-shipping-popup")
    COUNTRY_SELECT = (By.ID, "CountryId")
    ZIP_CODE_INPUT = (By.ID, "ZipPostalCode")
    APPLY_SHIPPING_BUTTON = (By.CSS_SELECTOR, "button.apply-shipping-button")
    SHIPPING_OPTIONS = (By.CSS_SELECTOR, "div.shipping-options-body")
    CURRENCY_SELECTOR = (By.ID, "customerCurrency")