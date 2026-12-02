# BUG REPORT – SPRINT 3

## 1. Thông tin kiểm thử

- **Project:** Practice Software Testing – Toolshop
- **Sprint:** Sprint 3
- **Branch:** `feature/sprint3-buggy`
- **Pull Request:** #4
- **Testing framework:** Python, Pytest, Playwright
- **Browser:** Chromium
- **Ngày kiểm thử:** 02/12/2026
- **PROD:** https://practicesoftwaretesting.com
- **BUGGY:** https://with-bugs.practicesoftwaretesting.com
- **PROD API:** https://api.practicesoftwaretesting.com
- **BUGGY API:** https://api-with-bugs.practicesoftwaretesting.com

## 2. Tổng hợp kết quả

Các test được thực thi trên hai môi trường PROD và BUGGY với cùng logic kiểm thử. Assertion được tăng cường nhằm kiểm tra hành vi nghiệp vụ thay vì chỉ kiểm tra sự tồn tại của phần tử hoặc HTTP status.

| Bug ID | Title | Severity đề xuất | PROD | BUGGY |
|---|---|---|---|---|
| BUG-001 | Incorrect cart line total | High | PASS | FAIL |
| BUG-002 | Search returns names not matching the keyword | Medium | PASS | FAIL |
| BUG-003 | Missing empty-results message | Low | PASS | FAIL |
| BUG-004 | Missing Continue Shopping button | Medium | PASS | FAIL |
| BUG-005 | Missing required-field validation on login | Medium | PASS | FAIL |
| BUG-007 | Incorrect Add to Cart notification | Medium | PASS | FAIL |

Tổng cộng có 6 phát hiện được đối chiếu bằng automation. Việc xác nhận lỗi nghiệp vụ, phạm vi tìm kiếm và tái hiện độc lập bởi thành viên nhóm cần được hoàn tất trước khi nghiệm thu.

---

## 3. Chi tiết bug

### BUG-001 – Incorrect cart line total

- **Feature:** Shopping Cart
- **Severity:** High
- **Priority:** High
- **Environment:** BUGGY
- **Status:** Automation reproduced
- **Precondition:** Sản phẩm Claw Hammer có sẵn.

**Steps to reproduce:**

1. Truy cập website BUGGY.
2. Chọn sản phẩm Claw Hammer.
3. Quan sát đơn giá sản phẩm là $11.48.
4. Nhập số lượng 2.
5. Nhấn Add to cart.
6. Mở giỏ hàng.
7. Quan sát thành tiền của sản phẩm.

**Expected result:**

Thành tiền phải bằng đơn giá nhân với số lượng:

$11.48 × 2 = $22.96.

**Actual result:**

Thành tiền sản phẩm hiển thị $0.00.

**Impact:**

Thông tin giá tiền trên giỏ hàng không chính xác, có thể khiến khách hàng hiểu sai số tiền cần thanh toán.

**Automation test:**

`tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`

**Test result:**

- PROD: PASS.
- BUGGY: FAIL.

**Evidence:**

- [Screenshot](screenshots/BUG-001.png)
- [Playwright trace](screenshots/BUG-001-trace.zip)

**Manual verification:**

- Verified by: Pending.
- Result: Pending independent reproduction.

---

### BUG-002 – Search returns names not matching the keyword

- **Feature:** Product Search API
- **Severity đề xuất:** Medium
- **Priority:** Medium
- **Environment:** BUGGY
- **Status:** Automation reproduced; search specification requires confirmation.

**Steps to reproduce:**

1. Gửi GET request đến API BUGGY.
2. Sử dụng endpoint `/products/search`.
3. Truyền query parameter `q=wrench`.
4. Kiểm tra HTTP status.
5. Kiểm tra tên các sản phẩm trong response.

**Request:**

`GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench`

**Expected result:**

Theo tiêu chí của test case, API trả về HTTP 200 và tên của mọi sản phẩm trong kết quả phải chứa từ khóa `wrench`, không phân biệt chữ hoa và chữ thường.

**Actual result:**

API trả về HTTP 200 với danh sách:

- Adjustable Wrench
- Angled Spanner
- Phillips Screwdriver
- Circular Saw

Ba tên sản phẩm không chứa từ khóa `wrench`, khiến assertion thất bại.

**Impact:**

Kết quả tìm kiếm không đáp ứng tiêu chí tìm kiếm theo tên sản phẩm của test case.

**Note:**

Angled Spanner là dụng cụ có liên quan đến wrench. Một số mô tả sản phẩm cũng có chứa từ khóa wrench. Cần xác minh đặc tả tìm kiếm theo tên hay cả mô tả trước khi kết luận đây là lỗi nghiệp vụ chính thức.

**Automation test:**

`tests/api/test_products_api.py::test_products_search_returns_matching_names[wrench]`

**Test result:**

- PROD: PASS (1.47s).
- BUGGY: FAIL (1.16s).

**Evidence:**

- [Screenshot](screenshots/BUG-002.png)
- [Playwright trace](screenshots/BUG-002-trace.zip)

**Manual verification:**

- API response inspected.
- Independent verifier: Pending.
- Search specification confirmation: Pending.

---

### BUG-003 – Missing empty-results message

- **Feature:** Product Search UI
- **Severity:** Low
- **Priority:** Low
- **Environment:** BUGGY
- **Status:** Automation reproduced.

**Steps to reproduce:**

1. Truy cập website BUGGY.
2. Nhập từ khóa `zzz-no-such-tool` vào ô tìm kiếm.
3. Nhấn nút tìm kiếm.
4. Quan sát danh sách sản phẩm và thông báo kết quả.

**Expected result:**

- Hiển thị 0 sản phẩm tìm thấy.
- Không hiển thị product card.
- Hiển thị thông báo `There are no products found.`

**Actual result:**

Website hiển thị:

`0 products found for 'zzz-no-such-tool'`

Không có product card, nhưng thiếu thông báo `There are no products found.`

**Impact:**

Giao diện không hiển thị đầy đủ thông báo trạng thái danh sách rỗng như trên PROD.

**Note:**

Chức năng tìm kiếm vẫn trả về đúng số lượng 0. Đây là khác biệt giao diện và chỉ nên được tính là defect nếu thông báo empty-results là hành vi được yêu cầu.

**Automation test:**

`tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results`

**Test result:**

- PROD: PASS (26.97s).
- BUGGY: FAIL (21.98s).

**Evidence:**

- [Screenshot](screenshots/BUG-003.png)
- [Playwright trace](screenshots/BUG-003-trace.zip)

**Manual verification:**

- Verified by: Pending.
- Result: Pending independent reproduction.

---

### BUG-004 – Missing Continue Shopping button

- **Feature:** Shopping Cart
- **Severity:** Medium
- **Priority:** Medium
- **Environment:** BUGGY
- **Status:** Automation reproduced.

**Steps to reproduce:**

1. Truy cập website BUGGY.
2. Chọn sản phẩm Claw Hammer.
3. Thêm một sản phẩm vào giỏ hàng.
4. Mở trang giỏ hàng.
5. Quan sát các nút điều hướng.

**Expected result:**

Nút Continue Shopping hiển thị và cho phép người dùng quay về trang chủ để tiếp tục mua sắm.

**Actual result:**

Không tìm thấy nút Continue Shopping. Trang giỏ hàng chỉ hiển thị nút Proceed to checkout trong khu vực thao tác được kiểm tra.

**Impact:**

Người dùng mất thao tác điều hướng trực tiếp từ giỏ hàng về trang mua sắm.

**Automation test:**

`tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_home`

**Test result:**

- PROD: PASS.
- BUGGY: FAIL (22.13s).

**Evidence:**

- [Screenshot](screenshots/BUG-004.png)
- [Playwright trace](screenshots/BUG-004-trace.zip)

**Manual verification:**

- Verified by: Pending.
- Result: Pending independent reproduction.

---

### BUG-005 – Missing required-field validation on login

- **Feature:** Authentication
- **Severity:** Medium
- **Priority:** Medium
- **Environment:** BUGGY
- **Status:** Automation reproduced.

**Steps to reproduce:**

1. Truy cập website BUGGY.
2. Chọn Sign in.
3. Để trống trường Email.
4. Để trống trường Password.
5. Nhấn Login.
6. Quan sát thông báo validation.

**Expected result:**

- Email is required.
- Password is required.

**Actual result:**

Ứng dụng hiển thị thông báo chung `Invalid email or password`.

Assertion kiểm tra thông báo `Email is required` thất bại do không tìm thấy phần tử tương ứng.

Assertion kiểm tra Password chưa được thực thi vì test đã thất bại ở assertion Email.

**Impact:**

Người dùng không nhận được hướng dẫn validation cụ thể về trường bắt buộc đang bị bỏ trống.

**Automation test:**

`tests/ui/test_login.py::test_login_empty_form_shows_required_errors`

**Test result:**

- PROD: PASS (11.83s).
- BUGGY: FAIL (28.39s).

**Evidence:**

- [Screenshot](screenshots/BUG-005.png)
- [Playwright trace](screenshots/BUG-005-trace.zip)

**Manual verification:**

- Verified by: Pending.
- Result: Pending independent reproduction.

---

### BUG-007 – Incorrect Add to Cart notification

- **Feature:** Shopping Cart
- **Severity:** Medium
- **Priority:** Medium
- **Environment:** BUGGY
- **Status:** Automation reproduced.

**Steps to reproduce:**

1. Truy cập website BUGGY.
2. Chọn sản phẩm Claw Hammer.
3. Nhập số lượng 3.
4. Nhấn Add to cart.
5. Quan sát thông báo toast.
6. Kiểm tra số lượng trên badge giỏ hàng.

**Expected result:**

Hiển thị thông báo thành công:

`Product added to shopping cart.`

Badge giỏ hàng hiển thị số lượng 3.

**Actual result:**

Ứng dụng hiển thị thông báo lỗi:

`Oeps, something went wrong.`

Trong khi đó, badge giỏ hàng hiển thị số lượng 3.

Playwright Trace Viewer ghi nhận toast có class `bg-danger` và nội dung không khớp với thông báo thành công.

**Impact:**

Thông báo không nhất quán với trạng thái badge giỏ hàng, khiến người dùng có thể hiểu nhầm rằng thao tác thêm sản phẩm thất bại và thực hiện lại.

**Automation test:**

`tests/ui/test_smoke.py::test_smoke_add_to_cart`

**Test result:**

- PROD: PASS.
- BUGGY: FAIL.

**Evidence:**

- [Trace Viewer log screenshot](screenshots/BUG-007.png)
- [Playwright trace](screenshots/BUG-007-trace.zip)

**Manual verification:**

- Verified by: Pending.
- Result: Pending independent reproduction.

---

## 4. Các lỗi không tính vào số lượng bug

| Failure | Phân loại | Lý do không tính |
|---|---|---|
| ERR_INTERNET_DISCONNECTED | Environment | Mất kết nối Internet trước khi thực hiện kiểm thử nghiệp vụ |
| ERR_CONNECTION_RESET | Environment | Kết nối bị ngắt trong quá trình tải website |
| ERR_NETWORK_CHANGED | Environment | Kết nối mạng thay đổi khi trình duyệt đang truy cập |
| ERR_NAME_NOT_RESOLVED | Environment | Không phân giải được tên miền |
| LoginPage sử dụng route không phù hợp | Test implementation | Page Object chưa sử dụng ROUTE_PREFIX; đã sửa |
| POST /carts trả về HTTP 404 | Environment/API compatibility | Chưa xác minh endpoint tương thích giữa hai phiên bản |
| Account test chuyển về Login | Unverified | Chưa xác định lỗi ứng dụng hay khác biệt cơ chế lưu authentication |
| BDD cart total failures | Duplicate | Cùng lỗi tính thành tiền với BUG-001 |
| Network mock empty-results failure | Duplicate candidate | Cùng biểu hiện thiếu thông báo empty-results với BUG-003 |

Các lỗi môi trường, lỗi test implementation và lỗi trùng lặp không được tính thành defect độc lập.

## 5. Hướng dẫn xem Playwright Trace

Ví dụ:

```powershell
python -m playwright show-trace docs/screenshots/BUG-001-trace.zip
```

Trace Viewer hỗ trợ kiểm tra:

- Actions.
- DOM snapshots.
- Network requests.
- Assertion errors.
- Call logs.

## 6. CI Evidence

Workflow CI bao gồm:

- PROD – Chromium.
- PROD – Firefox.
- PROD – WebKit.
- BUGGY – Chromium.

Job BUGGY được cấu hình `continue-on-error: true` để thu thập kết quả lỗi mà không làm thất bại toàn bộ workflow.

- [CI Sprint 3 screenshot](screenshots/ci-sprint3.png)
- [Pull Request #4](https://github.com/Bang0409/toolshop-sprint1/pull/4)
- Artifact: `report-buggy`

Ảnh CI hiện tại ghi nhận lần chạy trước khi hoàn thành toàn bộ thay đổi Sprint 3. Cần cập nhật hoặc bổ sung kết quả CI cuối cùng sau khi push.

## 7. Xác minh thủ công bởi thành viên nhóm

| Bug ID | Người xác minh | Ngày xác minh | Kết quả |
|---|---|---|---|
| BUG-001 | Pending | Pending | Pending |
| BUG-002 | Pending | Pending | Pending |
| BUG-003 | Pending | Pending | Pending |
| BUG-004 | Pending | Pending | Pending |
| BUG-005 | Pending | Pending | Pending |
| BUG-007 | Pending | Pending | Pending |

Chỉ cập nhật Reproduced khi thành viên nhóm đã thực sự tái hiện được lỗi.

## 8. Kết luận

Automation đã phát hiện 6 khác biệt hành vi giữa PROD và BUGGY. Các test được cải thiện bằng assertion kiểm tra nội dung, số lượng, trạng thái giao diện và giá trị nghiệp vụ.

Việc phân loại defect chính thức cần dựa trên hành vi mong đợi, đặc tả chức năng, bằng chứng kiểm thử và kết quả xác minh thủ công.

Các failure do môi trường, routing của test và lỗi trùng lặp được loại khỏi số lượng defect độc lập.