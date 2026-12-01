from playwright.sync_api import Page, expect


def test_contact_without_subject_shows_error(page: Page):
    page.goto("https://practicesoftwaretesting.com/contact")
    page.locator("#first_name").fill("QA")
    page.locator("#last_name").fill("Bot")
    page.locator("#email").fill("qa-bot@example.com")
    page.locator("#message").fill("Hello, I need help with my order.")
    page.locator(".btnSubmit").click()
    page.wait_for_timeout(500)
    expect(page.locator(".alert-danger").first).to_be_visible()
