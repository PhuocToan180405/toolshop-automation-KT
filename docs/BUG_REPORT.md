# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html`, 2026-12-01, commit `bcd4179`

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Product / Cart | Add-to-cart shows red error toast `"Oeps, something went wrong."` instead of confirmation | High | `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge` |
| BUG-002 | Shopping Cart | Cart item line price always displays `$0.00` instead of `unit_price * quantity` | Critical | `tests/ui/test_features_ui.py::test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-003 | Product Search | Empty search result does not display `"There are no products found."` (`data-test="no-results"` missing) | Medium | `tests/ui/test_features_ui.py::test_search_unknown_keyword_shows_no_results_message` |
| BUG-004 | Login Validation | Submitting empty login form shows `"Invalid email or password"` instead of field required errors | Medium | `tests/ui/test_features_ui.py::test_login_empty_form_shows_required_errors` |
| BUG-005 | Home Page UI | Search submit button is misspelled as `"Serch"` instead of `"Search"` | Low | `tests/ui/test_smoke.py::test_search_keyword_shows_only_matching_products` |
| BUG-006 | Search API / Filter | Searching `"wrench"` returns unrelated products (`Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`) | High | `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]` |

---

## BUG-001 - Add-to-cart shows error toast `"Oeps, something went wrong."` instead of confirmation

- **Feature:** Product Detail / Add to Cart
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Click on the product card **Claw Hammer**.
  3. Set quantity to `3` and click **Add to cart**.
- **Expected:** A success toast containing `"Product added to shopping cart"` appears, and the cart badge updates to `3`.
- **Actual:** A red error toast (`bg-danger`) appears with the text `" Oeps, something went wrong. "` instead of `"Product added to shopping cart"`, even though the cart badge changes to `3`.
- **Detected by:** `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge`
- **Evidence:** [docs/screenshots/BUG-001.png](screenshots/BUG-001.png), trace in CI artifact `report-buggy`
- **Notes:** Misleads the shopper into thinking the add-to-cart action failed when it actually updated the cart count.

## BUG-002 - Cart item line price always displays `$0.00` instead of `unit_price * quantity`

- **Feature:** Shopping Cart / Checkout
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Open **Combination Pliers** (unit price `$14.15`).
  3. Set quantity to `2` and click **Add to cart**.
  4. Click the cart icon in the navigation bar to open `/#/checkout`.
- **Expected:** The line price column (`data-test="line-price"`) displays `$28.30` (`14.15 * 2`).
- **Actual:** The line price column displays `$0.00` (`[0.0] != [28.3 ± 2.8e-05]`).
- **Detected by:** `tests/ui/test_features_ui.py::test_cart_line_price_equals_unit_price_times_quantity`
- **Evidence:** [docs/screenshots/BUG-002.png](screenshots/BUG-002.png), trace in CI artifact `report-buggy`
- **Notes:** Other red tests caused by the same defect:
  - `tests/bdd/test_cart_bdd.py::test_adding_a_product_calculates_line_total_and_cart_total_correctly[Combination Pliers-1]` (`[0.0] != [14.15]`)
  - `tests/bdd/test_cart_bdd.py::test_adding_a_product_calculates_line_total_and_cart_total_correctly[Claw Hammer-3]` (`[0.0] != [34.44]`)

## BUG-003 - Empty search result does not display `"There are no products found."`

- **Feature:** Product Search / Empty State
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Type `zzz-no-such-tool` into the search box (`data-test="search-query"`).
  3. Click the search button (`data-test="search-submit"`).
- **Expected:** The empty-state element (`data-test="no-results"`) is visible with exact text `"There are no products found."` and 0 product cards are shown.
- **Actual:** `data-test="no-results"` is not rendered in the DOM (`Actual value: None / element(s) not found`). The page only renders `0 products found for 'zzz-no-such-tool'`.
- **Detected by:** `tests/ui/test_features_ui.py::test_search_unknown_keyword_shows_no_results_message`
- **Evidence:** [docs/screenshots/BUG-003.png](screenshots/BUG-003.png), trace in CI artifact `report-buggy`
- **Notes:** Other red tests caused by the same defect:
  - `tests/ui/test_network.py::test_network_empty_product_list_shows_no_results` (mocked empty `/products` response also fails to render `data-test="no-results"`).

## BUG-004 - Submitting empty login form shows `"Invalid email or password"` instead of field required errors

- **Feature:** Authentication / Login Validation
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Leave both **Your E-mail** and **Your password** empty.
  3. Click **Login** (`data-test="login-submit"`).
- **Expected:** Field-level validation messages appear: `"Email is required"` (`data-test="email-error"`) and `"Password is required"` (`data-test="password-error"`).
- **Actual:** Neither `email-error` nor `password-error` is rendered (`element(s) not found`). Instead, the form displays the generic error `"Invalid email or password"`.
- **Detected by:** `tests/ui/test_features_ui.py::test_login_empty_form_shows_required_errors`
- **Evidence:** [docs/screenshots/BUG-004.png](screenshots/BUG-004.png), trace in CI artifact `report-buggy`
- **Notes:** Missing client-side required field validation allows an empty login submit and returns an incorrect credential error.

## BUG-005 - Search submit button is misspelled as `"Serch"` instead of `"Search"`

- **Feature:** Home Page / Search Bar UI
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Inspect the submit button next to the Search input field (`data-test="search-submit"`).
- **Expected:** The search submit button text is `"Search"`.
- **Actual:** The button text is misspelled as `"Serch"`.
- **Detected by:** `tests/ui/test_smoke.py::test_search_keyword_shows_only_matching_products`
- **Evidence:** [docs/screenshots/BUG-005.png](screenshots/BUG-005.png), trace in CI artifact `report-buggy`
- **Notes:** Caught after tightening the assertion with `expect(home.search_button).to_have_text("Search")`.

## BUG-006 - Searching `"wrench"` returns unrelated products

- **Feature:** Product Search API (`GET /products/search?q=wrench`)
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com / https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send `GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench` (or open `https://with-bugs.practicesoftwaretesting.com/#/`, type `wrench` into Search, and click the search button).
  2. Inspect all returned product names.
- **Expected:** Every returned product matches the search keyword `"wrench"` (contains `"wrench"` in its name).
- **Actual:** The API and UI return 4 products: `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` — 3 of which (`Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`) do not match `"wrench"`.
- **Detected by:** `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]`
- **Evidence:** [docs/screenshots/BUG-006.png](screenshots/BUG-006.png), HTML report & response log in CI artifact `report-buggy`
- **Notes:** A loose assertion checking only `len(names) > 0` would miss this defect because `'Adjustable Wrench'` is present among unrelated items.

---

## Không tính (Phân loại các test đỏ không phải lỗi thật)

Các test đỏ dưới đây thuộc cột **Khác môi trường** hoặc **Site chậm**, không tính vào số lượng lỗi thật:

| Test đỏ | Phân loại | Lý do chi tiết |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | Khác môi trường | BUGGY API không hỗ trợ endpoint `POST /carts` (trả về `404 {"message":"Resource not found"}`); trong bản sprint cũ giỏ hàng chỉ lưu phía frontend/cơ chế khác PROD. |
| `tests/ui/test_features_ui.py::test_account_page_logged_in_shows_user_profile` | Khác môi trường | BUGGY lưu token đăng nhập trong `sessionStorage` thay vì `localStorage`, nên `context.storage_state()` của Playwright không giữ được phiên khi mở context mới và bị chuyển hướng về `/#/auth/login`. |
| `tests/ui/test_features_ui.py::test_cart_continue_shopping_returns_to_home` | Khác môi trường | Giao diện `/#/checkout` của BUGGY dùng template cũ không có nút `data-test="continue-shopping"` (chỉ có `proceed-1`, `proceed-3`, `finish`). |
| `tests/ui/test_smoke.py::test_login_wrong_password_shows_error`, `test_contact_empty_form_shows_required_errors` (trong lần chạy full public) | Site chậm | Khi chạy trên site công khai `with-bugs.practicesoftwaretesting.com`, thỉnh thoảng `page.goto()` vượt 30s do mạng/server công khai chậm; khi chạy lại riêng `test_smoke.py` cả 2 test này đều `PASSED`. |
