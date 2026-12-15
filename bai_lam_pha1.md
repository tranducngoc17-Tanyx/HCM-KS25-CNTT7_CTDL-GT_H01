# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:** Trần Đức Ngọc
- **Lớp:** CNTT7
- **Link repository:**
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):** 3.14.6

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_benh_nhan | O(n) | Vòng lặp duyệt từng phần tử tối đa n lần khi không tìm thấy hoặc mã hồ sơ nằm ở cuối danh sách |
| loc_trung | O(n^2) | Vòng lặp chạy n lần và bên trong có phép kiểm tra 'not in ket_qua' duyệt qua danh sách ket_qua nên tốn O(n^2) |
| goi_het | O(n^2) | Vòng lặp While chạy n lần và mỗi lần gọi ds_cho.pop(0) phải dịch chuyển các phần tử còn lại sang trái tốn cổng O(n^2) |

## 4.2. Hàng bệnh nhân chờ khám

> Chấm trực tiếp trên file smilecare/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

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
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
