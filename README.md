# toolshop-automation-KT

## Phân công công việc

| Thành viên | Công việc |
|---|---|
| Trương Phước Toàn | Thiết lập khung POM (`pages/`, `conftest.py`, `pytest.ini`), bộ Smoke UI (`tests/ui/test_smoke.py`), cấu hình CI/CD (`.github/workflows/ci.yml` — job `test` 3 trình duyệt và job `buggy`), tổng hợp `README.md`. |
| Phạm Duy Kha | Bộ test UI chức năng (`tests/ui/test_features_ui.py`), test Network/Mock (`tests/ui/test_network.py`), quy trình Sử dụng AI (`tests/ui/test_contact_ai.py`), thu thập bằng chứng lỗi `BUG-001` – `BUG-003`. |
| Trần Hữu Hoàng Châu | Bộ test API (`tests/api/test_products_api.py`, `test_carts_api.py`, `test_users_api.py`, `data/search_keywords.json`), test BDD (`tests/bdd/features/cart.feature`, `tests/bdd/test_cart_bdd.py`), kiểm chứng & hoàn thiện `docs/BUG_REPORT.md` (`BUG-004` – `BUG-006` và mục "Không tính"). |

## Hướng dẫn cài đặt và chạy

### Cài đặt (Python 3.12)

Windows (PowerShell):

```powershell
git clone https://github.com/PhuocToan180405/toolshop-automation-KT.git
cd toolshop-automation-KT
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

macOS / Linux:

```bash
git clone https://github.com/PhuocToan180405/toolshop-automation-KT.git
cd toolshop-automation-KT
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

### Chạy trên PROD

```bash
pytest -v
pytest -m smoke -v
pytest -n 2 -v
```

### Chạy trên BUGGY

Windows (PowerShell):

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

macOS / Linux:

```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

## Bảng Test Case

| ID | Chức năng | Mô tả | Các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-01 | Tìm kiếm UI (Smoke) | Kiểm tra nhãn nút Search và lọc sản phẩm theo từ khóa | Mở trang chủ → kiểm tra nút Search → tìm `pliers` | `keyword="pliers"` | Nút hiển thị `"Search"`, caption chứa `pliers`, mọi sản phẩm trả về chứa `pliers` |
| TC-02 | Giỏ hàng UI (Smoke) | Thêm sản phẩm số lượng 3 vào giỏ | Mở `Claw Hammer` → nhập `3` → bấm Add to cart | `Claw Hammer`, `qty=3` | Hiện toast `"Product added to shopping cart"`, badge giỏ hàng = `3` |
| TC-03 | Đăng nhập UI (Smoke) | Đăng nhập sai thông tin | Mở `/auth/login` → nhập email/mật khẩu không hợp lệ → Login | `nobody-here@example.com` | Hiện lỗi `"Invalid email or password"`, giữ nguyên `/auth/login` |
| TC-04 | Liên hệ UI (Smoke) | Validate form Contact khi bỏ trống | Mở `/contact` → bấm Send | Form trống | Hiện lỗi `"Subject is required"` và `"Message is required"` |
| TC-05 | Tìm kiếm UI (Empty) | Trạng thái không có kết quả tìm kiếm | Mở trang chủ → tìm từ khóa không tồn tại | `zzz-no-such-tool` | Hiện `"There are no products found."`, `0` thẻ sản phẩm |
| TC-06 | Sắp xếp UI (Giá tăng) | Sắp xếp sản phẩm theo giá tăng dần | Mở trang chủ → chọn Sort `Price (Low - High)` | `order="price,asc"` | Danh sách giá trang đầu đúng thứ tự tăng dần |
| TC-07 | Sắp xếp UI (Giá giảm) | Sắp xếp sản phẩm theo giá giảm dần | Mở trang chủ → chọn Sort `Price (High - Low)` | `order="price,desc"` | Danh sách giá trang đầu đúng thứ tự giảm dần |
| TC-08 | Lọc danh mục UI | Lọc theo danh mục Hammer | Mở trang chủ → tick checkbox `Hammer` | `category="Hammer"` | Mọi sản phẩm hiển thị đều chứa `"hammer"` trong tên |
| TC-09 | Chi tiết sản phẩm UI | Đối chiếu tên và giá giữa trang chủ và trang chi tiết | Lấy tên & giá thẻ đầu → mở trang chi tiết | Sản phẩm đầu trang chủ | Tên và đơn giá khớp với thẻ ở trang chủ |
| TC-10 | Tính tiền giỏ hàng UI | Kiểm tra công thức thành tiền và tổng giỏ | Thêm `Combination Pliers` SL `2` → vào giỏ | `qty=2` | `line_price = unit_price * 2`, `cart_total = sum(line_totals)` |
| TC-11 | Điều hướng giỏ hàng UI | Nút Continue Shopping quay về trang chủ | Thêm `Hammer` → vào giỏ → bấm Continue Shopping | `Hammer` | Quay lại trang chủ, lưới sản phẩm hiển thị |
| TC-12 | Đăng nhập UI (Empty) | Validate bỏ trống form Login | Mở `/auth/login` → bấm Login | Form trống | Hiện `"Email is required"` và `"Password is required"` |
| TC-13 | Tài khoản UI (Auth state) | Tái sử dụng phiên đăng nhập `auth_state` | Mở `/account` bằng fixture `logged_in_page` | Tài khoản `QA Bot` | Tiêu đề `"My account"`, menu hiển thị `"QA Bot"` |
| TC-14 | Network Route (Block ảnh) | Trang vẫn hiển thị sản phẩm khi chặn ảnh | Chặn request ảnh bằng `page.route` → mở trang chủ | Regex ảnh | Danh sách sản phẩm vẫn hiển thị, có ít nhất 1 ảnh bị chặn |
| TC-15 | Network Mock (Empty API) | Giả lập API `/products` trả danh sách rỗng | Mock `/products` trả `EMPTY_PAGE` → mở trang chủ | `total=0, data=[]` | Hiện `"There are no products found."`, `0` sản phẩm |
| TC-16 | Liên hệ UI (AI) | Kiểm tra chỉ báo lỗi Subject khi đủ các trường khác | Điền tên, email, message (>= 50 ký tự), bỏ trống Subject → Send | Message 76 ký tự | Chỉ hiển thị đúng 1 lỗi `"Subject is required"` |
| TC-17 | Sản phẩm API (Schema) | Kiểm tra cấu trúc phân trang và trường dữ liệu sản phẩm | `GET /products?page=1` | `page=1` | `200 OK`, đủ khóa phân trang, `0 < len(data) <= per_page`, giá > 0 |
| TC-18 | Tìm kiếm API (`pliers`) | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=pliers` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `pliers` |
| TC-19 | Tìm kiếm API (`hammer`) | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=hammer` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `hammer` |
| TC-20 | Tìm kiếm API (`saw`) | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=saw` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `saw` |
| TC-21 | Tìm kiếm API (`wrench`) | Tìm kiếm API theo JSON data-driven | `GET /products/search?q=wrench` | `search_keywords.json` | `200 OK`, có kết quả, mọi tên đều chứa `wrench` |
| TC-22 | Bảo mật API (401) | Truy cập endpoint cần xác thực khi chưa có token | `GET /users/me` không header token | Không token | Trả về HTTP `401` |
| TC-23 | Lỗi tài nguyên API (404) | Truy vấn ID sản phẩm không tồn tại | `GET /products/does-not-exist` | ID không tồn tại | Trả về HTTP `404` |
| TC-24 | Giỏ hàng API | Tạo giỏ và thêm sản phẩm qua API | `POST /carts` → `POST /carts/{id}` (`qty=2`) → `GET /carts/{id}` | `qty=2` | Lưu đúng `1` item với `quantity == 2` và đúng `product_id` |
| TC-25 | Đăng ký API (422) | Validate payload rỗng khi đăng ký | `POST /users/register` với `{}` | `{}` | Trả về `422` kèm lỗi trường `email` và `password` |
| TC-26 | Hồ sơ cá nhân API (200) | Lấy thông tin người dùng bằng Bearer token | `GET /users/me` với `auth_headers` | `test_user`, `auth_token` | `200 OK`, `email` khớp với tài khoản đã đăng ký |
| TC-27 | Giỏ hàng BDD (`1`) | Kịch bản Gherkin tính tiền giỏ hàng SL 1 | Tìm → mở sản phẩm → thêm SL `1` → vào giỏ | `Combination Pliers`, `1` | Thành tiền = đơn giá × `1`, tổng giỏ = thành tiền |
| TC-28 | Giỏ hàng BDD (`3`) | Kịch bản Gherkin tính tiền giỏ hàng SL 3 | Tìm → mở sản phẩm → thêm SL `3` → vào giỏ | `Claw Hammer`, `3` | Thành tiền = đơn giá × `3`, tổng giỏ = thành tiền |

## Kết quả CI và Trace Viewer

![CI](https://github.com/PhuocToan180405/toolshop-automation-KT/actions/workflows/ci.yml/badge.svg)

### Lượt CI xanh

![CI xanh](docs/screenshots/ci-green.png)

### Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

## Sử dụng AI

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | AI Assistant + Playwright | Sinh nháp `tests/ui/test_contact_ai.py` dùng CSS selector thô (`#first_name`, `.btnSubmit`, `.alert-danger`), hard-code URL PROD, `wait_for_timeout(500)`, message < 50 ký tự, chỉ kiểm `.first.to_be_visible()` | Hard-code URL PROD; không dùng `ContactPage` POM; dùng `wait_for_timeout`; message ngắn gây thêm lỗi validate; assertion lỏng không kiểm chữ `"Subject is required"` | Dùng `ContactPage(page).open()`, bỏ `wait_for_timeout`, message >= 50 ký tự, kiểm `expect(contact.errors.filter(has_text="Subject is required")).to_be_visible()` và `to_have_count(1)` | Draft: `5573fcf` / Fixed: `1da23b9` |

## Báo cáo lỗi

Xem chi tiết báo cáo lỗi trên bản BUGGY tại [docs/BUG_REPORT.md](docs/BUG_REPORT.md).
