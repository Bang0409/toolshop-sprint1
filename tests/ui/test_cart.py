
"""Sprint 2 - Shopping Cart UI Testing."""

import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.regression
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Verify product quantity, line price and cart total."""

    home = HomePage(page).open()
    product = home.open_product("Claw Hammer")

    expect(product.name).to_have_text("Claw Hammer")
    expect(product.unit_price).to_be_visible()

    unit_price = product.price()
    quantity = 2

    assert unit_price > 0

    expect(product.quantity).to_be_enabled(timeout=15000)

    product.add_to_cart(quantity=quantity)

    expect(product.cart_quantity).to_have_text(str(quantity))

    cart = product.go_to_cart()

    expect(cart.product_titles).to_have_count(1)
    expect(cart.product_titles.first).to_have_text("Claw Hammer")

    expect(cart.quantities.first).to_have_value(str(quantity))

    expect(cart.line_prices).to_have_count(1)
    expect(cart.line_prices.first).to_be_visible()

    line_totals = cart.line_totals()
    expected_line_total = round(unit_price * quantity, 2)

    assert line_totals[0] == pytest.approx(expected_line_total), (
        f"Expected line total: {expected_line_total:.2f}, "
        f"actual: {line_totals[0]:.2f}"
    )

    expect(cart.total).to_be_visible()

    assert cart.total_value() == pytest.approx(
        expected_line_total
    )


@pytest.mark.ui
@pytest.mark.regression
def test_cart_continue_shopping_returns_to_home(page):
    """Verify Continue Shopping button and homepage navigation."""

    home = HomePage(page).open()
    product = home.open_product("Claw Hammer")

    product.add_to_cart()

    expect(product.cart_quantity).to_have_text("1")

    cart = product.go_to_cart()

    expect(cart.product_titles).to_have_count(1)
    expect(cart.product_titles.first).to_have_text("Claw Hammer")

    # Verify Continue Shopping is available
    expect(cart.continue_shopping).to_be_visible()
    expect(cart.continue_shopping).to_be_enabled()

    cart.continue_shopping.click()

    # Verify navigation to homepage
    expect(page).to_have_url(
        re.compile(r"^https?://[^/]+/(?:#/)?$")
    )

    home = HomePage(page)

    expect(home.product_names.first).to_be_visible()
