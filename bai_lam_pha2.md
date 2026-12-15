# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:** Trần Quang Long
- **Lớp:** CNTT7
- **Link repository:** https://github.com/ruymejj/HCM_KS25_CNTT7_TranQuangLong_002_IT301
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude AI
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
https://claude.ai/share/54a568c2-20ae-45a4-99c3-9dd1e65157d5

## 4.6. Bệnh nhân rời hàng chờ

> Chấm trực tiếp trên file smilecare/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file smilecare/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.00s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("HS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có HS-111, bệnh nhân đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng HS-111, HS-222, HS-333; bệnh nhân cuối rời hàng, sau đó thêm HS-444
   roi_hang trả True; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm HS-444: to_list() = ['HS-111', 'HS-222', 'HS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng HS-111, HS-222; gọi roi_hang("HS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 bệnh nhân, bệnh nhân đó rời hàng | Đúng | Không có |
| TH3. Bệnh nhân cuối rời hàng, sau đó thêm 1 bệnh nhân mới | Đúng | Không có |
| TH4. Mã hồ sơ không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Xấu nhất là giá trị nằm ở node cuối hoặc không có trong hàng, nên vòng `while` phải xét đủ n node. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ gán vài con trỏ (`prev.next` hoặc `head`, `tail`) và giảm `_size`, số lệnh cố định không phụ thuộc n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm. Danh sách liên kết đôi giúp bước gỡ gọn hơn vì không cần giữ `prev` khi duyệt, nhưng bước tìm node theo giá trị vẫn phải duyệt từ `head` nên vẫn O(n), vì vậy cả `roi_hang` vẫn là O(n).