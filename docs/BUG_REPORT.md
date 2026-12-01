# BUG_REPORT - Toolshop BUGGY

Một lỗi chỉ được tính khi: xanh trên PROD, đỏ trên BUGGY, có bằng chứng đính kèm (trace hoặc ảnh chụp màn hình),
và nêu rõ được kết quả mong đợi lẫn kết quả thực tế. Nhiều test đỏ do cùng một lỗi chỉ tính là 1 lỗi.

Lần chạy: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html`, ngày 2026-12-01, commit `aeefdb5`

| Mã lỗi | Chức năng | Tiêu đề | Mức độ | Test phát hiện |
|---|---|---|---|---|
| BUG-001 | Sản phẩm / Giỏ hàng | Thêm vào giỏ hàng hiện toast lỗi màu đỏ `"Oeps, something went wrong."` thay vì thông báo thành công | Cao | `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge` |
| BUG-002 | Giỏ hàng | Thành tiền (`line-price`) trong giỏ hàng luôn hiển thị `$00.00` thay vì `unit_price * quantity` | Nghiêm trọng | `tests/ui/test_features_ui.py::test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-003 | Tìm kiếm sản phẩm | Tìm kiếm không có kết quả không hiển thị `"There are no products found."` (thiếu `data-test="no-results"`) | Trung bình | `tests/ui/test_features_ui.py::test_search_unknown_keyword_shows_no_results_message` |
| BUG-004 | Kiểm tra dữ liệu đăng nhập | Bỏ trống form đăng nhập lại báo `"Invalid email or password"` thay vì báo thiếu từng trường | Trung bình | `tests/ui/test_features_ui.py::test_login_empty_form_shows_required_errors` |
| BUG-005 | Giao diện trang chủ | Nút tìm kiếm bị viết sai chính tả thành `"Serch"` thay vì `"Search"` | Thấp | `tests/ui/test_smoke.py::test_search_keyword_shows_only_matching_products` |
| BUG-006 | API / Tìm kiếm sản phẩm | Tìm từ khóa `"wrench"` trả về cả sản phẩm không liên quan (`Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`) | Cao | `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]` |

---

## BUG-001 - Thêm vào giỏ hàng hiện toast lỗi `"Oeps, something went wrong."` thay vì thông báo thành công

- **Chức năng:** Chi tiết sản phẩm / Thêm vào giỏ hàng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Nhấn vào sản phẩm **Claw Hammer**.
  3. Nhập số lượng `3` rồi nhấn **Add to cart**.
- **Kết quả mong đợi:** Hiện toast thông báo thành công chứa `"Product added to shopping cart"` và huy hiệu giỏ hàng cập nhật thành `3`.
- **Kết quả thực tế:** Hiện toast lỗi màu đỏ (`bg-danger`) với nội dung `" Oeps, something went wrong. "` thay vì `"Product added to shopping cart"`, mặc dù số lượng trên huy hiệu giỏ hàng vẫn tăng lên `3`.
- **Test phát hiện:** `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge`
- **Bằng chứng:** [docs/screenshots/BUG-001.png](screenshots/BUG-001.png), trace nằm trong artifact `report-buggy`
- **Ghi chú:** Gây hiểu nhầm cho người dùng rằng thao tác thêm vào giỏ đã thất bại dù giỏ hàng vẫn cập nhật số lượng.

## BUG-002 - Thành tiền (`line-price`) trong giỏ hàng luôn hiển thị `$00.00` thay vì `unit_price * quantity`

- **Chức năng:** Giỏ hàng / Thanh toán
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Mở sản phẩm **Combination Pliers** (đơn giá `$14.15`).
  3. Nhập số lượng `2` và nhấn **Add to cart**.
  4. Nhấn biểu tượng giỏ hàng trên thanh điều hướng để mở `/#/checkout`.
- **Kết quả mong đợi:** Cột thành tiền (`data-test="line-price"`) hiển thị `$28.30` (`14.15 * 2`).
- **Kết quả thực tế:** Cột thành tiền hiển thị `$00.00` (`[0.0] != [28.3 ± 2.8e-05]`).
- **Test phát hiện:** `tests/ui/test_features_ui.py::test_cart_line_price_equals_unit_price_times_quantity`
- **Bằng chứng:** [docs/screenshots/BUG-002.png](screenshots/BUG-002.png), trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác do cùng lỗi này gây ra:
  - `tests/bdd/test_cart_bdd.py::test_adding_a_product_calculates_line_total_and_cart_total_correctly[Combination Pliers-1]` (`[0.0] != [14.15]`)
  - `tests/bdd/test_cart_bdd.py::test_adding_a_product_calculates_line_total_and_cart_total_correctly[Claw Hammer-3]` (`[0.0] != [34.44]`)

## BUG-003 - Tìm kiếm không có kết quả không hiển thị `"There are no products found."`

- **Chức năng:** Tìm kiếm sản phẩm / Trạng thái rỗng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Nhập `zzz-no-such-tool` vào ô tìm kiếm (`data-test="search-query"`).
  3. Nhấn nút tìm kiếm (`data-test="search-submit"`).
- **Kết quả mong đợi:** Phần tử trạng thái rỗng (`data-test="no-results"`) hiển thị đúng chữ `"There are no products found."` và có `0` thẻ sản phẩm.
- **Kết quả thực tế:** Không có phần tử `data-test="no-results"` trong DOM (`Actual value: None / element(s) not found`). Trang chỉ hiện dòng `0 products found for 'zzz-no-such-tool'`.
- **Test phát hiện:** `tests/ui/test_features_ui.py::test_search_unknown_keyword_shows_no_results_message`
- **Bằng chứng:** [docs/screenshots/BUG-003.png](screenshots/BUG-003.png), trace nằm trong artifact `report-buggy`
- **Ghi chú:** Test đỏ khác do cùng lỗi này gây ra:
  - `tests/ui/test_network.py::test_network_empty_product_list_shows_no_results` (khi giả lập API `/products` trả danh sách rỗng cũng không render `data-test="no-results"`).

## BUG-004 - Bỏ trống form đăng nhập lại báo `"Invalid email or password"` thay vì báo thiếu từng trường

- **Chức năng:** Đăng nhập / Kiểm tra dữ liệu đầu vào
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Để trống cả 2 ô **Your E-mail** và **Your password**.
  3. Nhấn nút **Login** (`data-test="login-submit"`).
- **Kết quả mong đợi:** Hiển thị thông báo bắt buộc nhập cho từng trường: `"Email is required"` (`data-test="email-error"`) và `"Password is required"` (`data-test="password-error"`).
- **Kết quả thực tế:** Cả `email-error` và `password-error` đều không xuất hiện (`element(s) not found`). Thay vào đó form hiển thị thông báo chung `"Invalid email or password"`.
- **Test phát hiện:** `tests/ui/test_features_ui.py::test_login_empty_form_shows_required_errors`
- **Bằng chứng:** [docs/screenshots/BUG-004.png](screenshots/BUG-004.png), trace nằm trong artifact `report-buggy`
- **Ghi chú:** Thiếu validation phía client khi để trống form, khiến yêu cầu rỗng vẫn đi kiểm tra sai thông tin đăng nhập.

## BUG-005 - Nút tìm kiếm bị viết sai chính tả thành `"Serch"` thay vì `"Search"`

- **Chức năng:** Trang chủ / Thanh tìm kiếm
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Quan sát nút bấm cạnh ô nhập tìm kiếm (`data-test="search-submit"`).
- **Kết quả mong đợi:** Nhãn nút tìm kiếm hiển thị đúng là `"Search"`.
- **Kết quả thực tế:** Nhãn nút hiển thị sai chính tả thành `"Serch"`.
- **Test phát hiện:** `tests/ui/test_smoke.py::test_search_keyword_shows_only_matching_products`
- **Bằng chứng:** [docs/screenshots/BUG-005.png](screenshots/BUG-005.png), trace nằm trong artifact `report-buggy`
- **Ghi chú:** Bắt được sau khi siết assertion bằng `expect(home.search_button).to_have_text("Search")`.

## BUG-006 - Tìm từ khóa `"wrench"` trả về cả các sản phẩm không liên quan

- **Chức năng:** API Tìm kiếm sản phẩm (`GET /products/search?q=wrench`)
- **Môi trường:** https://api-with-bugs.practicesoftwaretesting.com / https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Gửi `GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench` (hoặc mở `https://with-bugs.practicesoftwaretesting.com/#/`, gõ `wrench` vào ô tìm kiếm rồi bấm nút tìm).
  2. Kiểm tra tên tất cả sản phẩm được trả về.
- **Kết quả mong đợi:** Mọi sản phẩm trả về phải khớp từ khóa `"wrench"` (trong tên có chứa `"wrench"`).
- **Kết quả thực tế:** API và giao diện trả về 4 sản phẩm: `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` — trong đó 3 sản phẩm (`Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`) không chứa `"wrench"`.
- **Test phát hiện:** `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]`
- **Bằng chứng:** [docs/screenshots/BUG-006.png](screenshots/BUG-006.png), kết quả HTML report & log phản hồi trong artifact `report-buggy`
- **Ghi chú:** Nếu chỉ assert lỏng `len(names) > 0` thì sẽ bỏ sót lỗi này vì vẫn có `'Adjustable Wrench'` trong danh sách.

---

## Không tính (Phân loại các test đỏ không phải lỗi thật)

Các test đỏ dưới đây thuộc nhóm **Khác môi trường** hoặc **Site chậm**, không tính vào số lượng lỗi thật:

| Test đỏ | Phân loại | Lý do chi tiết |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | Khác môi trường | BUGGY API không hỗ trợ endpoint `POST /carts` (trả về `404 {"message":"Resource not found"}`); bản cũ xử lý giỏ hàng khác với PROD. |
| `tests/ui/test_features_ui.py::test_account_page_logged_in_shows_user_profile` | Khác môi trường | BUGGY lưu token đăng nhập trong `sessionStorage` thay vì `localStorage`, nên `context.storage_state()` của Playwright không giữ được phiên khi mở context mới và bị chuyển hướng về `/#/auth/login`. |
| `tests/ui/test_features_ui.py::test_cart_continue_shopping_returns_to_home` | Khác môi trường | Giao diện `/#/checkout` của BUGGY dùng template cũ không có nút `data-test="continue-shopping"` (chỉ có `proceed-1`, `proceed-3`, `finish`). |
| `tests/ui/test_smoke.py::test_login_wrong_password_shows_error`, `test_contact_empty_form_shows_required_errors` (trong lần chạy toàn bộ trên site công khai) | Site chậm | Khi chạy toàn bộ trên site công khai `with-bugs.practicesoftwaretesting.com`, thỉnh thoảng `page.goto()` vượt 30s do mạng/server công khai chậm; khi chạy lại riêng `test_smoke.py` cả 2 test này đều `PASSED`. |
