# Toolshop Automation Testing

[![CI](https://github.com/Bang0409/toolshop-sprint1/actions/workflows/ci.yml/badge.svg)](https://github.com/Bang0409/toolshop-sprint1/actions/workflows/ci.yml)

## 1. Giới thiệu dự án

Dự án kiểm thử tự động website Practice Software Testing – Toolshop, được thực hiện trong môn Automation Testing.

Dự án áp dụng Page Object Model (POM), API Testing, UI Testing, Behavior-Driven Development (BDD), Network Mocking và Continuous Integration (CI).

### Mục tiêu

- Xây dựng bộ kiểm thử tự động có khả năng tái sử dụng và bảo trì.
- Kiểm thử giao diện và API.
- Kiểm thử trên Chromium, Firefox và WebKit.
- Áp dụng BDD với Gherkin và pytest-bdd.
- Sử dụng network interception để kiểm thử các tình huống đặc biệt.
- Tích hợp GitHub Actions để tự động thực thi test.
- Phát hiện lỗi bằng cách đối chiếu PROD và BUGGY.
- Sử dụng AI hỗ trợ viết test và đánh giá lại chất lượng code.

## 2. Thành viên và phân công công việc

| STT | Họ và tên | MSSV | Công việc phụ trách |
|---|---|---|---|
| 1 | [Điền họ tên] | [MSSV] | [Công việc thực tế] |
| 2 | [Điền họ tên] | [MSSV] | [Công việc thực tế] |
| 3 | [Điền họ tên] | [MSSV] | [Công việc thực tế] |

Thông tin thành viên và phân công cần được cập nhật theo đóng góp thực tế của nhóm.

## 3. Công nghệ sử dụng

| Công nghệ | Mục đích |
|---|---|
| Python 3.12 | Ngôn ngữ lập trình |
| Playwright | Browser automation và API testing |
| Pytest | Test framework |
| pytest-playwright | Tích hợp Playwright với Pytest |
| pytest-bdd | Behavior-Driven Development |
| pytest-xdist | Chạy test song song |
| pytest-rerunfailures | Hỗ trợ chạy lại test thất bại |
| pytest-html | Tạo báo cáo HTML |
| Docker Compose | Khởi tạo môi trường Toolshop |
| GitHub Actions | Continuous Integration |
| ChatGPT | Hỗ trợ sinh và review test |

## 4. Cấu trúc thư mục

```text
toolshop-sprint1/
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
├── docs/
│   ├── BUG_REPORT.md
│   └── screenshots/
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   ├── login_page.py
│   └── contact_page.py
├── tests/
│   ├── api/
│   ├── bdd/
│   │   └── features/
│   └── ui/
├── toolshop/
│   ├── docker-compose.yml
│   └── start.sh
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

Các thư mục chính:

- `pages/`: Chứa Page Object và locator.
- `tests/api/`: Kiểm thử REST API.
- `tests/ui/`: Kiểm thử giao diện.
- `tests/bdd/`: Kiểm thử theo kịch bản nghiệp vụ.
- `data/`: Dữ liệu kiểm thử.
- `docs/`: Báo cáo bug và bằng chứng.
- `toolshop/`: Cấu hình môi trường Docker.
- `.github/workflows/`: Cấu hình GitHub Actions.

## 5. Hướng dẫn cài đặt

### 5.1. Yêu cầu hệ thống

- Python 3.12.
- Git.
- Kết nối Internet.
- Docker và Docker Compose nếu chạy môi trường local bằng container.

### 5.2. Clone repository

```powershell
git clone https://github.com/Bang0409/toolshop-sprint1.git
cd toolshop-sprint1
```

### 5.3. Tạo môi trường ảo

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 5.4. Cài đặt thư viện

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5.5. Cài đặt trình duyệt Playwright

```powershell
python -m playwright install
```

### 5.6. Cấu hình môi trường

```powershell
Copy-Item .env.example .env
```

Có thể cấu hình biến môi trường trực tiếp bằng PowerShell theo hướng dẫn ở phần tiếp theo.

Không commit thông tin bí mật hoặc token cá nhân trong file `.env`.

## 6. Môi trường kiểm thử

| Environment | Website | API |
|---|---|---|
| PROD | https://practicesoftwaretesting.com | https://api.practicesoftwaretesting.com |
| BUGGY | https://with-bugs.practicesoftwaretesting.com | https://api-with-bugs.practicesoftwaretesting.com |
| Docker Local | http://localhost:4200 | http://localhost:8091 |

PROD được sử dụng làm môi trường đối chiếu hành vi mong đợi.

BUGGY chứa các lỗi được sử dụng để đánh giá khả năng phát hiện defect của bộ kiểm thử.

## 7. Hướng dẫn chạy test

### 7.1. Chạy toàn bộ test trên PROD

```powershell
$env:BASE_URL = "https://practicesoftwaretesting.com"
$env:API_URL = "https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = ""

python -m pytest --browser chromium -v
```

### 7.2. Chạy toàn bộ test trên BUGGY

```powershell
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"

python -m pytest --browser chromium -v --screenshot only-on-failure --tracing retain-on-failure --html=report-buggy.html --self-contained-html
```

Sử dụng cùng bộ test và logic assertion trên cả hai môi trường. Chỉ thay đổi cấu hình môi trường.

Một số test được kỳ vọng thất bại trên BUGGY. Không sử dụng rerun để che giấu các failure nghiệp vụ.

### 7.3. Chạy Smoke Test

```powershell
python -m pytest -m smoke --browser chromium -v
```

### 7.4. Chạy Regression Test

```powershell
python -m pytest -m regression --browser chromium -v
```

### 7.5. Chạy API Test

```powershell
python -m pytest tests/api -v
```

### 7.6. Chạy UI Test

```powershell
python -m pytest tests/ui --browser chromium -v
```

### 7.7. Chạy BDD Test

```powershell
python -m pytest tests/bdd --browser chromium -v
```

### 7.8. Chạy test trên nhiều trình duyệt

```powershell
python -m pytest --browser chromium --browser firefox --browser webkit -v
```

### 7.9. Chạy test song song

```powershell
python -m pytest --browser chromium -n 2 -v
```

### 7.10. Chạy test và xuất báo cáo HTML

```powershell
python -m pytest --browser chromium --html=report.html --self-contained-html --screenshot only-on-failure --tracing retain-on-failure
```

### 7.11. Kiểm tra danh sách test

```powershell
python -m pytest --collect-only -q
```

## 8. Danh sách Test Case

Tổng số test case thu thập được trên Chromium: **27**.

| Loại kiểm thử | Số lượng |
|---|---:|
| API Testing | 10 |
| BDD Testing | 2 |
| UI Testing | 15 |
| Tổng cộng | 27 |

### 8.1. API Test Cases

| ID | Feature | Test case | Steps | Test data | Expected result |
|---|---|---|---|---|---|
| API-01 | Cart | Kiểm tra lưu số lượng sản phẩm | Tạo giỏ hàng, thêm sản phẩm, đọc giỏ hàng | Quantity = 2 | Số lượng được lưu đúng |
| API-02 | Products | Kiểm tra cấu trúc danh sách sản phẩm | Gửi GET products, kiểm tra response | Trang đầu tiên | Response có cấu trúc hợp lệ |
| API-03 | Search | Tìm kiếm pliers | Gửi GET search | pliers | Tên sản phẩm khớp từ khóa |
| API-04 | Search | Tìm kiếm hammer | Gửi GET search | hammer | Tên sản phẩm khớp từ khóa |
| API-05 | Search | Tìm kiếm saw | Gửi GET search | saw | Tên sản phẩm khớp từ khóa |
| API-06 | Search | Tìm kiếm wrench | Gửi GET search | wrench | Tên sản phẩm khớp tiêu chí của test |
| API-07 | Authorization | Truy cập API không có token | Gửi GET users/me | Không có token | HTTP 401 |
| API-08 | Products | Truy cập sản phẩm không tồn tại | Gửi GET products/does-not-exist | ID không tồn tại | HTTP 404 |
| API-09 | Registration | Đăng ký với body rỗng | Gửi POST register | Empty body | HTTP 422 |
| API-10 | User Profile | Lấy thông tin người dùng | Đăng nhập, gửi GET users/me | Token hợp lệ | Trả về đúng thông tin tài khoản |

### 8.2. BDD Test Cases

| ID | Feature | Test case | Steps | Test data | Expected result |
|---|---|---|---|---|---|
| BDD-01 | Cart | Kiểm tra thành tiền với số lượng 1 | Chọn sản phẩm, thêm vào giỏ, kiểm tra giá | Claw Hammer, quantity 1 | Thành tiền bằng đơn giá |
| BDD-02 | Cart | Kiểm tra thành tiền với số lượng 2 | Chọn sản phẩm, thêm vào giỏ, kiểm tra giá | Claw Hammer, quantity 2 | Thành tiền bằng đơn giá nhân 2 |

### 8.3. UI Test Cases

| ID | Feature | Test case | Steps | Test data | Expected result |
|---|---|---|---|---|---|
| UI-01 | Account | Kiểm tra trang tài khoản | Đăng nhập, mở Account | Tài khoản hợp lệ | Hiển thị My account |
| UI-02 | Cart | Kiểm tra thành tiền sản phẩm | Thêm sản phẩm, mở giỏ, kiểm tra giá | Claw Hammer, quantity 2 | Thành tiền = đơn giá × số lượng |
| UI-03 | Cart | Continue Shopping | Thêm sản phẩm, mở giỏ, nhấn Continue Shopping | Claw Hammer | Quay về trang chủ |
| UI-04 | Contact | Kiểm tra Subject bắt buộc | Nhập các trường còn lại, bỏ trống Subject, submit | Subject rỗng | Subject is required |
| UI-05 | Filter | Lọc danh mục Hammer | Chọn bộ lọc Hammer | Hammer | Chỉ hiển thị sản phẩm phù hợp |
| UI-06 | Login | Đăng nhập với form trống | Bỏ trống email và password, submit | Empty fields | Hiển thị lỗi required |
| UI-07 | Network | Chặn tải hình ảnh | Chặn request hình ảnh, mở trang chủ | Image requests blocked | Danh sách sản phẩm vẫn hiển thị |
| UI-08 | Network | Mock danh sách sản phẩm rỗng | Mock API products, mở trang chủ | Empty product list | Hiển thị thông báo không có sản phẩm |
| UI-09 | Product Detail | Kiểm tra tên và giá | Chọn sản phẩm, mở chi tiết | Sản phẩm từ danh sách | Tên và giá chính xác |
| UI-10 | Search | Tìm kiếm từ khóa không tồn tại | Nhập từ khóa, tìm kiếm | zzz-no-such-tool | 0 sản phẩm và thông báo empty-results |
| UI-11 | Sort | Sắp xếp giá tăng dần | Chọn Price ascending | price,asc | Danh sách giá tăng dần |
| UI-12 | Smoke Search | Kiểm tra tìm kiếm | Tìm kiếm sản phẩm | pliers | Có kết quả và tên khớp từ khóa |
| UI-13 | Smoke Cart | Thêm sản phẩm vào giỏ | Chọn sản phẩm, nhập số lượng, thêm vào giỏ | Claw Hammer, quantity 3 | Toast thành công và badge bằng 3 |
| UI-14 | Smoke Login | Đăng nhập sai | Nhập thông tin không hợp lệ, submit | nobody-here@example.com | Invalid email or password |
| UI-15 | Smoke Contact | Gửi Contact Form trống | Không nhập dữ liệu, submit | Empty form | Subject is required và Message is required |

## 9. Page Object Model

Dự án áp dụng Page Object Model để tách locator và thao tác giao diện khỏi logic kiểm thử.

Ví dụ:

```python
home = HomePage(page).open()
product = home.open_product("Claw Hammer")
product.add_to_cart()
```

Lợi ích:

- Giảm trùng lặp code.
- Tăng khả năng tái sử dụng.
- Dễ bảo trì khi giao diện thay đổi.
- Tách thao tác giao diện khỏi assertion nghiệp vụ.

## 10. Chiến lược kiểm thử

### Sprint 1

- Xây dựng cấu trúc dự án.
- Áp dụng Page Object Model.
- Xây dựng các UI test cơ bản.

### Sprint 2

- Bổ sung API Testing.
- Bổ sung Network Mocking.
- Sử dụng fixture và parametrization.
- Bổ sung BDD với Gherkin.
- Tích hợp GitHub Actions.
- Chạy test trên ba trình duyệt.

### Sprint 3

- Đối chiếu kết quả PROD và BUGGY.
- Cải thiện assertion để phát hiện lỗi nghiệp vụ.
- Phân biệt defect với lỗi môi trường và lỗi test.
- Thu thập screenshot và Playwright trace.
- Viết báo cáo bug.
- Sử dụng AI để sinh test và thực hiện review.

## 11. Continuous Integration – GitHub Actions

Workflow CI được cấu hình tại:

`.github/workflows/ci.yml`

Workflow chạy khi:

- Push lên branch main.
- Tạo hoặc cập nhật Pull Request.
- Kích hoạt thủ công bằng workflow_dispatch.

### 11.1. PROD Matrix

| Job | Browser | Mục tiêu |
|---|---|---|
| test (chromium) | Chromium | PASS |
| test (firefox) | Firefox | PASS |
| test (webkit) | WebKit | PASS |

Kết quả CI thành công đã được ghi nhận ở các Sprint trước.

![CI xanh](docs/screenshots/ci-green.png)

### 11.2. BUGGY Regression Job

Sprint 3 bổ sung job regression chạy trên môi trường BUGGY.

Cấu hình:

- SPRINT: sprint5-with-bugs.
- ROUTE_PREFIX: /#.
- Browser: Chromium.
- continue-on-error: true.
- Không sử dụng rerun.
- Lưu HTML report, screenshot và trace khi test thất bại.

Job BUGGY có thể thất bại do phát hiện defect nhưng không làm thất bại toàn bộ workflow.

![CI Sprint 3](docs/screenshots/ci-sprint3.png)

Ảnh trên ghi nhận lần chạy CI Sprint 3 trước khi hoàn thiện toàn bộ thay đổi cuối cùng.

### 11.3. Artifacts

| Artifact | Nội dung |
|---|---|
| report-chromium | HTML report và test evidence |
| report-firefox | HTML report và test evidence |
| report-webkit | HTML report và test evidence |
| report-buggy | BUGGY report, screenshot và trace |

Xem workflow tại:

https://github.com/Bang0409/toolshop-sprint1/actions

## 12. Playwright Trace Viewer

Playwright Trace Viewer hỗ trợ phân tích bài kiểm thử thất bại thông qua:

- Lịch sử thao tác.
- DOM snapshot.
- Screenshot.
- Network request.
- Assertion error.
- Call log.

Ảnh dưới đây minh họa một bài kiểm thử thất bại có chủ đích nhằm kiểm tra khả năng lưu và phân tích trace. Bài kiểm thử minh họa không thuộc bộ kiểm thử chính thức.

![Trace Viewer](docs/screenshots/trace-viewer.png)

Ví dụ mở trace của BUG-001:

```powershell
python -m playwright show-trace docs/screenshots/BUG-001-trace.zip
```

## 13. Bug Report – Sprint 3

Bộ kiểm thử đã phát hiện 6 khác biệt hành vi khi đối chiếu PROD và BUGGY.

| Bug ID | Mô tả | Severity đề xuất |
|---|---|---|
| BUG-001 | Thành tiền sản phẩm trong giỏ hàng không chính xác | High |
| BUG-002 | Kết quả tìm kiếm không khớp tiêu chí tên sản phẩm | Medium |
| BUG-003 | Thiếu thông báo empty-results | Low |
| BUG-004 | Thiếu nút Continue Shopping | Medium |
| BUG-005 | Thiếu validation trường bắt buộc khi đăng nhập | Medium |
| BUG-007 | Thông báo Add to Cart không chính xác | Medium |

BUG-002 và BUG-003 cần xác nhận thêm đặc tả nghiệp vụ. Các phát hiện cần được thành viên nhóm tái hiện độc lập trước khi chốt số lượng defect chính thức.

Chi tiết các bước tái hiện, Expected Result, Actual Result, screenshot, trace và phân loại failure được lưu tại:

[BUG_REPORT.md](docs/BUG_REPORT.md)

Ví dụ bằng chứng BUG-001:

![BUG-001](docs/screenshots/BUG-001.png)

Ví dụ bằng chứng BUG-007:

![BUG-007](docs/screenshots/BUG-007.png)

## 14. Sử dụng AI trong quá trình kiểm thử

Công cụ sử dụng: ChatGPT.

AI được sử dụng để hỗ trợ sinh test kiểm tra validation trường Subject của Contact Form. Code AI ban đầu được commit riêng trước khi thực hiện review.

| Test | Công cụ | AI viết gì | Sai ở đâu hoặc hạn chế | Em sửa thành | Commit |
|---|---|---|---|---|---|
| test_contact_subject_required | ChatGPT | Nhập thông tin Contact Form, bỏ trống Subject, submit và kiểm tra thông báo lỗi | Locator lỗi chung; chưa xác nhận Subject trống; chỉ kiểm tra chuỗi chứa nội dung mong đợi; chưa kiểm tra lỗi Message và URL | Sử dụng subject_error; kiểm tra Subject rỗng; kiểm tra chính xác nội dung lỗi; xác nhận Message không báo lỗi và vẫn ở trang Contact | Draft: 4cff966; Review: 6c0ab08 |

### AI Draft

Commit: [4cff966](https://github.com/Bang0409/toolshop-sprint1/commit/4cff966)

Assertion ban đầu:

```python
expect(
    contact.errors.filter(
        has_text="Subject is required"
    )
).to_be_visible()
```

Kết quả thực thi trên PROD: 1 passed in 12.21s.

### AI Review

Commit: [6c0ab08](https://github.com/Bang0409/toolshop-sprint1/commit/6c0ab08)

Assertion được cải thiện:

```python
expect(contact.subject).to_have_value("")

contact.submit()

expect(contact.subject_error).to_be_visible()
expect(contact.subject_error).to_have_text(
    "Subject is required"
)

expect(contact.message_error).not_to_be_visible()

expect(page).to_have_url(
    re.compile(r"/contact/?$")
)
```

Phiên bản review tăng độ chính xác của locator và kiểm tra thêm điều kiện đầu vào cũng như trạng thái sau khi submit.

Kết quả thực thi phiên bản review trên PROD: 1 passed in 4.59s.

### Bài học khi sử dụng AI

- Code do AI sinh ra cần được kiểm tra trước khi sử dụng.
- Test chạy PASS không đồng nghĩa với assertion đã đủ mạnh.
- Locator cần phù hợp với Page Object hiện tại.
- Assertion cần kiểm tra hành vi nghiệp vụ.
- Cần xác minh điều kiện đầu vào và kết quả mong đợi.
- Lưu riêng commit AI draft và AI review để thể hiện quá trình cải thiện.

## 15. Nguyên tắc chất lượng test

- Không sử dụng hard-coded sleep trong test.
- Sử dụng Playwright auto-wait và web-first assertions.
- Tách locator khỏi logic kiểm thử.
- Không bỏ qua lỗi nghiệp vụ để làm test PASS.
- Phân biệt defect, lỗi dữ liệu, lỗi môi trường và lỗi test.
- Không commit thư mục môi trường ảo, cache hoặc báo cáo sinh tự động.
- Lưu bằng chứng có chọn lọc trong docs/screenshots.

## 16. Repository và Pull Request

- Repository: https://github.com/Bang0409/toolshop-sprint1
- Sprint 3 branch: feature/sprint3-buggy
- Sprint 3 Pull Request: https://github.com/Bang0409/toolshop-sprint1/pull/4

## 17. Kết luận

Dự án xây dựng bộ kiểm thử tự động kết hợp UI Testing, API Testing, BDD, Network Mocking và CI.

Bộ kiểm thử hiện có 27 test case được thu thập trên Chromium. Sprint 3 tập trung cải thiện assertion, đối chiếu PROD và BUGGY, phân loại defect, lưu bằng chứng và đánh giá code do AI hỗ trợ sinh ra.

Kết quả nghiệm thu cuối cùng sẽ được xác nhận sau khi chạy toàn bộ test suite trên PROD, xác minh bug thủ công và kiểm tra CI trên branch main.