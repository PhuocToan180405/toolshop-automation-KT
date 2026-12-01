# Toolshop Automation Testing (`toolshop-automation-KT`)

![CI](https://github.com/PhuocToan180405/toolshop-automation-KT/actions/workflows/ci.yml/badge.svg)

Dự án kiểm thử tự động (UI, API, Network Mock, BDD) cho hệ thống **Practice Software Testing — Toolshop** bằng **Python + Playwright + Pytest**.

- **PROD:** https://practicesoftwaretesting.com
- **BUGGY:** https://with-bugs.practicesoftwaretesting.com

---

## 1. Phân công công việc

| Thành viên | Vai trò | Nhiệm vụ chính |
|---|---|---|
| **Trương Phước Toàn** (`PhuocToan180405`) | Nhóm trưởng | Thiết lập khung POM (`pages/`, `conftest.py`, `pytest.ini`), viết bộ Smoke UI (`tests/ui/test_smoke.py`), cấu hình CI/CD GitHub Actions (`.github/workflows/ci.yml` — job `test` 3 trình duyệt và job `buggy`), review & merge PR, tổng hợp `README.md`. |
| **Phạm Duy Kha** | Thành viên | Viết bộ test UI chức năng (`tests/ui/test_features_ui.py`) và test Network/Mock (`tests/ui/test_network.py`), thực hiện quy trình Sử dụng AI có kiểm chứng (`tests/ui/test_contact_ai.py`), chạy kiểm thử & thu thập bằng chứng lỗi `BUG-001` – `BUG-003`. |
| **Trần Hữu Hoàng Châu** | Thành viên | Viết bộ test API (`tests/api/test_products_api.py`, `test_carts_api.py`, `test_users_api.py`, `data/search_keywords.json`), viết test BDD (`tests/bdd/features/cart.feature`, `tests/bdd/test_cart_bdd.py`), kiểm chứng & hoàn thiện `docs/BUG_REPORT.md` (`BUG-004` – `BUG-006` và mục phân loại "Không tính"). |

---

## 2. Hướng dẫn cài đặt và chạy test

### 2.1. Cài đặt môi trường (Python 3.12)

**Windows (PowerShell):**

```powershell
git clone https://github.com/PhuocToan180405/toolshop-automation-KT.git
cd toolshop-automation-KT
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

**macOS / Linux:**

```bash
git clone https://github.com/PhuocToan180405/toolshop-automation-KT.git
cd toolshop-automation-KT
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

> Lưu ý: Không commit tệp `.env`, token cá nhân, `test-results/`, hay `report*.html`.

### 2.2. Chạy trên bản PROD (mặc định từ `.env`)

```bash
pytest -v                                              # chạy toàn bộ 28 test (xanh 100%)
pytest -m smoke -v                                     # chỉ chạy nhóm smoke
pytest -n 2 -v                                         # chạy song song 2 worker
pytest --tracing retain-on-failure --screenshot only-on-failure -v
```

### 2.3. Chạy trên bản BUGGY (site công khai)

**Windows (PowerShell):**

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

**macOS / Linux:**

```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com \
API_URL=https://api-with-bugs.practicesoftwaretesting.com \
ROUTE_PREFIX=/# \
pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

### 2.4. Chạy với Toolshop Docker cục bộ (giống CI)

```bash
# Bản PROD
bash toolshop/start.sh

# Bản BUGGY
SPRINT=sprint5-with-bugs bash toolshop/start.sh
```

---

## 3. Bảng Test Case (28 cases)

| ID | Chức năng | Tên test | Mô tả | Các bước chính | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|---|
| TC-01 | Tìm kiếm UI (Smoke) | `test_search_keyword_shows_only_matching_products` | Kiểm tra nhãn nút Search và kết quả lọc theo từ khóa | Mở trang chủ → kiểm tra nút Search → tìm `pliers` | `keyword="pliers"` | Nút hiển thị `"Search"`, caption chứa `pliers`, mọi sản phẩm trả về chứa `pliers` |
| TC-02 | Giỏ hàng UI (Smoke) | `test_product_add_quantity_three_updates_cart_badge` | Thêm sản phẩm số lượng 3 vào giỏ | Mở `Claw Hammer` → nhập `3` → bấm Add to cart | `Claw Hammer`, `qty=3` | Hiện toast `"Product added to shopping cart"`, badge giỏ hàng = `3` |
| TC-03 | Đăng nhập UI (Smoke) | `test_login_wrong_password_shows_error` | Đăng nhập sai thông tin | Mở `/auth/login` → nhập email/mật khẩu không hợp lệ → Login | `nobody-here@example.com` | Hiện lỗi `"Invalid email or password"`, giữ nguyên `/auth/login` |
| TC-04 | Liên hệ UI (Smoke) | `test_contact_empty_form_shows_required_errors` | Validate form Contact khi bỏ trống | Mở `/contact` → bấm Send | Form trống | Hiện lỗi `"Subject is required"` và `"Message is required"` |
| TC-05 | Tìm kiếm UI (Empty) | `test_search_unknown_keyword_shows_no_results_message` | Trạng thái không có kết quả tìm kiếm | Mở trang chủ → tìm từ khóa không tồn tại | `zzz-no-such-tool` | Hiện `"There are no products found."`, `0` thẻ sản phẩm |
| TC-06 | Sắp xếp UI (Giá tăng) | `test_sort_by_price_orders_products[price,asc]` | Sắp xếp sản phẩm theo giá tăng dần | Mở trang chủ → chọn Sort `Price (Low - High)` | `order="price,asc"` | Danh sách giá trang đầu đúng thứ tự tăng dần |
| TC-07 | Sắp xếp UI (Giá giảm) | `test_sort_by_price_orders_products[price,desc]` | Sắp xếp sản phẩm theo giá giảm dần | Mở trang chủ → chọn Sort `Price (High - Low)` | `order="price,desc"` | Danh sách giá trang đầu đúng thứ tự giảm dần |
| TC-08 | Lọc danh mục UI | `test_filter_by_category_hammer_shows_matching_products` | Lọc theo danh mục Hammer | Mở trang chủ → tick checkbox `Hammer` | `category="Hammer"` | Mọi sản phẩm hiển thị đều chứa `"hammer"` trong tên |
| TC-09 | Chi tiết sản phẩm UI | `test_product_detail_shows_matching_name_and_price` | Đối chiếu tên và giá giữa trang chủ và trang chi tiết | Lấy tên & giá thẻ đầu → mở trang chi tiết | Sản phẩm đầu trang chủ | Tên và đơn giá khớp với thẻ ở trang chủ |
| TC-10 | Tính tiền giỏ hàng UI | `test_cart_line_price_equals_unit_price_times_quantity` | Kiểm tra công thức thành tiền và tổng giỏ | Thêm `Combination Pliers` SL `2` → vào giỏ | `qty=2` | `line_price = unit_price * 2`, `cart_total = sum(line_totals)` |
| TC-11 | Điều hướng giỏ hàng UI | `test_cart_continue_shopping_returns_to_home` | Nút Continue Shopping quay về trang chủ | Thêm `Hammer` → vào giỏ → bấm Continue Shopping | `Hammer` | Quay lại trang chủ, lưới sản phẩm hiển thị |
| TC-12 | Đăng nhập UI (Empty) | `test_login_empty_form_shows_required_errors` | Validate bỏ trống form Login | Mở `/auth/login` → bấm Login | Form trống | Hiện `"Email is required"` và `"Password is required"` |
| TC-13 | Tài khoản UI (Auth state) | `test_account_page_logged_in_shows_user_profile` | Tái sử dụng phiên đăng nhập `auth_state` | Mở `/account` bằng fixture `logged_in_page` | Tài khoản `QA Bot` | Tiêu đề `"My account"`, menu hiển thị `"QA Bot"` |
| TC-14 | Network Route (Block ảnh) | `test_network_block_images_page_still_lists_products` | Trang vẫn hiển thị sản phẩm khi chặn ảnh | Chặn request ảnh bằng `page.route` → mở trang chủ | Regex ảnh | Danh sách sản phẩm vẫn hiển thị, có ít nhất 1 ảnh bị chặn |
| TC-15 | Network Mock (Empty API) | `test_network_empty_product_list_shows_no_results` | Giả lập API `/products` trả danh sách rỗng | Mock `/products` trả `EMPTY_PAGE` → mở trang chủ | `total=0, data=[]` | Hiện `"There are no products found."`, `0` sản phẩm |
| TC-16 | Liên hệ UI (AI reviewed) | `test_contact_without_subject_shows_error` | Kiểm tra chỉ báo lỗi Subject khi đủ các trường khác | Điền tên, email, message (>= 50 ký tự), bỏ trống Subject → Send | Message 76 ký tự | Chỉ hiển thị đúng 1 lỗi `"Subject is required"` |
| TC-17 | Sản phẩm API (Schema) | `test_products_first_page_has_pagination_and_product_shape` | Kiểm tra cấu trúc phân trang và trường dữ liệu sản phẩm | `GET /products?page=1` | `page=1` | `200 OK`, đủ khóa phân trang, `0 < len(data) <= per_page`, giá > 0 |
| TC-18 | Tìm kiếm API (`pliers`) | `test_products_search_keyword_returns_only_matching_names[pliers]` | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=pliers` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `pliers` |
| TC-19 | Tìm kiếm API (`hammer`) | `test_products_search_keyword_returns_only_matching_names[hammer]` | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=hammer` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `hammer` |
| TC-20 | Tìm kiếm API (`saw`) | `test_products_search_keyword_returns_only_matching_names[saw]` | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=saw` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `saw` |
| TC-21 | Tìm kiếm API (`wrench`) | `test_products_search_keyword_returns_only_matching_names[wrench]` | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=wrench` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `wrench` |
| TC-22 | Bảo mật API (401) | `test_products_protected_or_missing_resource_returns_4xx[/users/me-401]` | Truy cập endpoint cần xác thực khi chưa có token | `GET /users/me` không header token | Không token | Trả về HTTP `401` |
| TC-23 | Lỗi tài nguyên API (404) | `test_products_protected_or_missing_resource_returns_4xx[/products/does-not-exist-404]` | Truy vấn ID sản phẩm không tồn tại | `GET /products/does-not-exist` | ID không tồn tại | Trả về HTTP `404` |
| TC-24 | Giỏ hàng API | `test_cart_add_product_quantity_two_is_stored` | Tạo giỏ và thêm sản phẩm qua API | `POST /carts` → `POST /carts/{id}` (`qty=2`) → `GET /carts/{id}` | `qty=2` | Lưu đúng `1` item với `quantity == 2` và đúng `product_id` |
| TC-25 | Đăng ký API (422) | `test_users_register_empty_body_returns_422_with_field_errors` | Validate payload rỗng khi đăng ký | `POST /users/register` với `{}` | `{}` | Trả về `422` kèm lỗi trường `email` và `password` |
| TC-26 | Hồ sơ cá nhân API (200) | `test_users_me_with_token_returns_own_profile` | Lấy thông tin người dùng bằng Bearer token | `GET /users/me` với `auth_headers` | `test_user`, `auth_token` | `200 OK`, `email` khớp với tài khoản đã đăng ký |
| TC-27 | Giỏ hàng BDD (`1`) | `test_adding_a_product_calculates_line_total_and_cart_total_correctly[Combination Pliers-1]` | Kịch bản Gherkin tính tiền giỏ hàng SL 1 | Tìm → mở sản phẩm → thêm SL `1` → vào giỏ | `Combination Pliers`, `1` | Thành tiền = đơn giá × `1`, tổng giỏ = thành tiền |
| TC-28 | Giỏ hàng BDD (`3`) | `test_adding_a_product_calculates_line_total_and_cart_total_correctly[Claw Hammer-3]` | Kịch bản Gherkin tính tiền giỏ hàng SL 3 | Tìm → mở sản phẩm → thêm SL `3` → vào giỏ | `Claw Hammer`, `3` | Thành tiền = đơn giá × `3`, tổng giỏ = thành tiền |

---

## 4. Kết quả CI và Trace Viewer

### Kết quả CI xanh (3 trình duyệt)

![CI xanh](docs/screenshots/ci-green.png)

### Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

---

## 5. Sử dụng AI

Nhóm áp dụng quy trình **AI viết nháp (commit nguyên vẹn) → Người soát & sửa (commit lần 2)**:

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | AI Assistant + Playwright | Sinh nháp [test_contact_ai.py](tests/ui/test_contact_ai.py) chạy thẳng trên `/contact` với CSS selector thô (`#first_name`, `.btnSubmit`, `.alert-danger`), hard-code URL PROD, gọi `wait_for_timeout(500)`, message ngắn (< 50 ký tự), chỉ assert `.first.to_be_visible()` | 1. Hard-code URL PROD (không chạy được trên BUGGY/Docker).<br>2. Không dùng `ContactPage` POM và dùng CSS locator dễ vỡ.<br>3. Dùng `wait_for_timeout(500)` (vi phạm quy tắc).<br>4. Message < 50 ký tự làm phát sinh lỗi message kèm theo.<br>5. Assertion lỏng, không kiểm tra đúng chữ `"Subject is required"`. | Dùng `ContactPage(page).open()`, xóa `wait_for_timeout`, điền message >= 50 ký tự, siết assertion `expect(contact.errors.filter(has_text="Subject is required")).to_be_visible()` và `expect(contact.errors).to_have_count(1)`, bổ sung `@pytest.mark.ui` và docstring 3 ý. | Draft: `50ce0ba`<br>Fixed: `bcd4179` |

---

## 6. Báo cáo lỗi trên BUGGY

Xem chi tiết 6 lỗi thật bắt được (đều xanh trên PROD, đỏ trên BUGGY, kèm các bước tái hiện bằng tay, ảnh chụp bằng chứng và phân loại các test không tính) tại:

👉 **[docs/BUG_REPORT.md](docs/BUG_REPORT.md)**
