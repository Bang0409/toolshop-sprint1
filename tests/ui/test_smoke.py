
import re
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.contact_page import ContactPage



@pytest.mark.smoke
def test_smoke_search_product(page):
    """Verify search completion and matching product names."""

    home = HomePage(page).open()

    keyword = "pliers"
    home.search(keyword)

    # Wait for search completion
    expect(home.search_completed).to_be_visible()

    # Ensure at least one matching product exists
    expect(home.product_names.first).to_be_visible()

    # Every displayed product must match the keyword
    expect(
        home.product_names.filter(
            has_not_text=re.compile(keyword, re.IGNORECASE)
        )
    ).to_have_count(0)




@pytest.mark.smoke
def test_smoke_add_to_cart(page):
    """Verify the success message and cart quantity."""

    home = HomePage(page).open()
    product = home.open_product("Claw Hammer")

    expect(product.name).to_have_text("Claw Hammer")
    expect(product.quantity).to_be_enabled()

    product.quantity.fill("3")
    expect(product.quantity).to_have_value("3")

    product.add_to_cart_button.click()

    # Verify the exact success notification
    expect(product.toast).to_have_text(
        "Product added to shopping cart."
    )

    # Verify the cart quantity
    expect(product.cart_quantity).to_have_text("3")



@pytest.mark.smoke
def test_smoke_invalid_login(page):
    """Mục tiêu: Kiểm tra đăng nhập bằng tài khoản không tồn tại.
    Điều kiện: Sử dụng email không tồn tại và mật khẩu bất kỳ.
    Mong đợi: Hiện lỗi Invalid email or password và vẫn ở trang login.
    """
    login = LoginPage(page).open()

    login.login(
        "nobody-here@example.com",
        "WrongPassword123!"
    )

    expect(login.login_error).to_have_text(
        "Invalid email or password"
    )

    expect(page).to_have_url(
        re.compile(r"/auth/login/?$")
    )


@pytest.mark.smoke
def test_smoke_empty_contact_form(page):
    """Mục tiêu: Kiểm tra validation khi gửi form Contact trống.
    Điều kiện: Không nhập bất kỳ thông tin nào vào form.
    Mong đợi: Hiện lỗi Subject is required và Message is required.
    """
    contact = ContactPage(page).open()

    contact.submit()

    expect(contact.subject_error).to_have_text(
        "Subject is required"
    )

    expect(contact.message_error).to_have_text(
        "Message is required"
    )
