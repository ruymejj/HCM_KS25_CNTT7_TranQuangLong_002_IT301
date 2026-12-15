# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:** Tran Quang Long
- **Lớp:** CNTT7
- **Link repository:**  https://github.com/ruymejj/HCM_KS25_CNTT7_TranQuangLong_002_IT301
- **Hệ điều hành (Windows/macOS):** MacOS
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
# - `tim_benh_nhan`: O(n). Vòng lặp `for i in range(len(ds_benh_nhan))` duyệt tối đa toàn bộ n phần tử trong danh sách khi không tìm thấy hoặc phần tử nằm ở cuối.
# - `loc_trung`: O(n^2). Vòng lặp `for` duyệt n bệnh nhân và mỗi lần kiểm tra `benh_nhan["ma_ho_so"] not in ket_qua` phải duyệt tuyến tính qua danh sách `ket_qua` có thể dài tới O(n).
# - `goi_het`: O(n^2). Vòng lặp `while len(ds_cho) > 0` chạy n lần và mỗi lần gọi `ds_cho.pop(0)` tốn O(n) để dồn các phần tử còn lại của list.


## 4.2. Hàng bệnh nhân chờ khám

> Chấm trực tiếp trên file smilecare/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ ] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ] size

## 4.3. Lịch khám có nút Hoàn tác

> Chấm trực tiếp trên file smilecare/lich_kham.py.

- [ ] huy_kham
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file smilecare/lich_kham.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_kham, huy_kham xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file smilecare/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
"" chuỗi rỗng
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

len(ma) == 1 mà bỏ qua len(ma) == 0