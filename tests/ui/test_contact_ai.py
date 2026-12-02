
"""Sprint 3 - AI-generated Contact Form test."""

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
@pytest.mark.regression
def test_contact_subject_required(page):
    """Verify that the contact form requires a subject."""

    contact = ContactPage(page).open()

    contact.first_name.fill("Automation")
    contact.last_name.fill("Tester")
    contact.email.fill("tester@example.com")
    contact.message.fill(
        "This is an automated test for contact subject validation."
    )

    contact.submit()

    expect(
        contact.errors.filter(
            has_text="Subject is required"
        )
    ).to_be_visible()
