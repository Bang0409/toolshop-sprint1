
"""Sprint 3 - Reviewed AI-generated Contact Form test."""

import re

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
@pytest.mark.regression
def test_contact_subject_required(page):
    """Verify subject validation when other required fields are valid."""

    contact = ContactPage(page).open()

    # Arrange
    contact.first_name.fill("Automation")
    contact.last_name.fill("Tester")
    contact.email.fill("tester@example.com")
    contact.message.fill(
        "This is an automated test for contact subject validation."
    )

    # Verify the precondition
    expect(contact.subject).to_have_value("")

    # Act
    contact.submit()

    # Assert the exact validation error
    expect(contact.subject_error).to_be_visible()
    expect(contact.subject_error).to_have_text(
        "Subject is required"
    )

    # Verify that the valid message has no error
    expect(contact.message_error).not_to_be_visible()

    # Verify that the user remains on the Contact page
    expect(page).to_have_url(
        re.compile(r"/contact/?$")
    )
