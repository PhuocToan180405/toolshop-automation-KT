import pytest
from playwright.sync_api import Page, expect

from pages.contact_page import ContactPage

pytestmark = [pytest.mark.ui]


def test_contact_without_subject_shows_error(page: Page):
    """Goal: contact form requires a subject before submission.
    Precondition: fill valid first name, last name, email, and message (>= 50 chars) without selecting Subject.
    Expected: only 'Subject is required' validation error is displayed."""
    contact = ContactPage(page).open()
    contact.first_name.fill("QA")
    contact.last_name.fill("Bot")
    contact.email.fill("qa-bot@example.com")
    contact.message.fill(
        "This is a valid contact message with more than fifty characters for testing."
    )
    contact.submit()
    expect(contact.errors.filter(has_text="Subject is required")).to_be_visible()
    expect(contact.errors).to_have_count(1)
