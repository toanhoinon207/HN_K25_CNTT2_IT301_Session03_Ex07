# Phân tích và thiết kế: đối soát VNPAY

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem tóm tắt hai sổ | Hai danh sách giao dịch (list) | Số giao dịch và tổng tiền từng sổ | Sổ rỗng: 0 giao dịch, tổng 0đ |
| Thêm giao dịch | Lựa chọn sổ (str), mã giao dịch (str), số tiền (int) | Thông báo thêm giao dịch thành công | Mã sai định dạng, mã đã tồn tại, số tiền không hợp lệ |
| Đối soát | Hai danh sách giao dịch (list), lựa chọn giải pháp (str) | Ba nhóm giao dịch sai lệch | Nhóm rỗng in `(không có)` |
| Đo so sánh hai giải pháp | Kích thước n = 1000, 2000, 4000 (int) | Bảng thời gian và tỉ lệ tăng | Không có |
| Thoát | Lựa chọn 5 (str) | Đã lưu biên bản đối soát. Tạm biệt! | Không có |
| Menu chính | Lựa chọn (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
| Menu phụ | Lựa chọn (str) | Chọn sổ hoặc giải pháp | Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

1. Khởi tạo hai sổ giao dịch bằng hàm `make_books()`.
2. Hiển thị menu chính.
3. Nhập lựa chọn của người dùng.
4. Xử lý lựa chọn:
   - Chọn 1: Hiển thị số giao dịch và tổng tiền của hai sổ.
   - Chọn 2: Chọn sổ, nhập và kiểm tra thông tin giao dịch.
   - Chọn 3: Chọn giải pháp đối soát và hiển thị kết quả.
   - Chọn 4: Đo thời gian thực thi bằng `timeit`.
   - Chọn 5: In thông báo và kết thúc chương trình.
   - Lựa chọn khác: In thông báo lỗi.
5. Quay lại menu chính nếu chưa chọn thoát.

## 3. Hai giải pháp đối soát

### Giải pháp 1: Tìm kiếm tuần tự

#### Ý tưởng

- Duyệt từng giao dịch trong sổ hệ thống.
- Tìm kiếm tuần tự giao dịch có cùng mã trong sổ ngân hàng.
- Nếu không tìm thấy, thêm vào nhóm chỉ có ở hệ thống.
- Nếu tìm thấy nhưng số tiền khác nhau, thêm vào nhóm lệch số tiền.
- Duyệt sổ ngân hàng và tìm kiếm trong sổ hệ thống để xác định các giao dịch chỉ có ở ngân hàng.
- Sắp xếp ba nhóm kết quả theo mã tăng dần.

#### Minh họa

Dữ liệu minh họa phù hợp với kết quả mẫu:

| Mã giao dịch | Hệ thống | Ngân hàng | Kết quả |
|---|---|---|---|
| VP1001 | Có | Có | Khớp |
| VP1002 | Có | Có | Khớp |
| VP1003 | 89.000đ | 98.000đ | Lệch số tiền |
| VP1004 | Không | Có | Chỉ có ở ngân hàng |
| VP1005 | Có | Không | Chỉ có ở hệ thống |
| VP1006 | Có | Có | Khớp |

#### Mã giả

```text
Khởi tạo only_system = []
Khởi tạo only_bank = []
Khởi tạo mismatches = []

FOR mỗi giao dịch trong system:
    Tìm kiếm tuần tự mã giao dịch trong bank

    IF không tìm thấy:
        Thêm mã vào only_system
    ELSE IF số tiền khác nhau:
        Thêm thông tin vào mismatches

FOR mỗi giao dịch trong bank:
    Tìm kiếm tuần tự mã giao dịch trong system

    IF không tìm thấy:
        Thêm mã vào only_bank

Sắp xếp ba nhóm kết quả theo mã tăng dần

RETURN only_system, only_bank, mismatches
```

#### Độ phức tạp

Giả sử mỗi sổ có n giao dịch.

- Duyệt sổ hệ thống và tìm kiếm trong sổ ngân hàng: O(n²).
- Duyệt sổ ngân hàng và tìm kiếm trong sổ hệ thống: O(n²).
- Sắp xếp ba nhóm kết quả: O(n log n).

Tổng độ phức tạp thời gian:

$$
T(n) = O(n^2 + n^2 + n\log n) = O(n^2)
$$

- Thời gian xấu nhất: **O(n²)**.
- Bộ nhớ phụ: **O(n)**, tính cả danh sách kết quả và vùng nhớ tạm khi sắp xếp.

### Giải pháp 2: Sắp xếp kết hợp hai con trỏ (Two Pointers)

#### Ý tưởng

- Sử dụng `sorted()` để tạo hai danh sách được sắp xếp theo mã giao dịch tăng dần.
- Khởi tạo hai con trỏ i và j bằng 0.
- Nếu hai mã bằng nhau, kiểm tra số tiền rồi tăng cả i và j.
- Nếu mã hệ thống nhỏ hơn mã ngân hàng, thêm mã vào nhóm chỉ có ở hệ thống và tăng i.
- Nếu mã hệ thống lớn hơn mã ngân hàng, thêm mã vào nhóm chỉ có ở ngân hàng và tăng j.
- Khi một sổ đã duyệt hết, đưa các giao dịch còn lại của sổ kia vào nhóm tương ứng.

#### Minh họa

Hai sổ sau khi sắp xếp:

```text
Hệ thống:  VP1001  VP1002  VP1003  VP1005  VP1006
Ngân hàng: VP1001  VP1002  VP1003  VP1004  VP1006
              i
              j
```

| Bước | i | j | Mã hệ thống | Mã ngân hàng | Xử lý |
|---|---|---|---|---|---|
| 1 | 0 | 0 | VP1001 | VP1001 | Khớp, tăng i và j |
| 2 | 1 | 1 | VP1002 | VP1002 | Khớp, tăng i và j |
| 3 | 2 | 2 | VP1003 | VP1003 | Lệch số tiền, tăng i và j |
| 4 | 3 | 3 | VP1005 | VP1004 | Chỉ có ở ngân hàng, tăng j |
| 5 | 3 | 4 | VP1005 | VP1006 | Chỉ có ở hệ thống, tăng i |
| 6 | 4 | 4 | VP1006 | VP1006 | Khớp, tăng i và j |
| 7 | 5 | 5 | Hết | Hết | Kết thúc |

Kết quả của cả hai giải pháp:

```text
Chỉ có ở hệ thống: VP1005
Chỉ có ở ngân hàng: VP1004
Lệch số tiền: VP1003 hệ thống 89.000đ, ngân hàng 98.000đ
```

#### Mã giả

```text
system_sorted = sorted(system)
bank_sorted = sorted(bank)

Khởi tạo only_system = []
Khởi tạo only_bank = []
Khởi tạo mismatches = []

i = 0
j = 0

WHILE i < len(system_sorted) AND j < len(bank_sorted):

    IF mã hệ thống == mã ngân hàng:
        IF số tiền khác nhau:
            Thêm thông tin vào mismatches

        i = i + 1
        j = j + 1

    ELSE IF mã hệ thống < mã ngân hàng:
        Thêm mã vào only_system
        i = i + 1

    ELSE:
        Thêm mã vào only_bank
        j = j + 1

WHILE i < len(system_sorted):
    Thêm mã vào only_system
    i = i + 1

WHILE j < len(bank_sorted):
    Thêm mã vào only_bank
    j = j + 1

RETURN only_system, only_bank, mismatches
```

#### Độ phức tạp

- Sắp xếp sổ hệ thống: O(n log n).
- Sắp xếp sổ ngân hàng: O(n log n).
- Duyệt hai sổ bằng hai con trỏ: O(n).
- Thời gian xấu nhất: **O(n log n)**.
- Bộ nhớ phụ: **O(n)**, do tạo hai danh sách đã sắp xếp và các danh sách kết quả.

#### Xử lý các trường hợp ngoại lệ

- Hai sổ khác thứ tự: sử dụng `sorted()` trước khi đối soát.
- Sổ hệ thống rỗng: tất cả giao dịch ngân hàng thuộc nhóm chỉ có ở ngân hàng.
- Sổ ngân hàng rỗng: tất cả giao dịch hệ thống thuộc nhóm chỉ có ở hệ thống.
- Cả hai sổ rỗng: trả về ba danh sách rỗng.
- Không thay đổi dữ liệu gốc vì sử dụng `sorted()` thay cho `sort()` trên hai sổ đầu vào.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2), 313.8 ms với n = 4000 | O(n log n), 2.4 ms với n = 4000 |
| Bộ nhớ phụ | O(n), tính cả kết quả và vùng nhớ sắp xếp | O(n), lưu hai danh sách đã sắp xếp và kết quả |
| Độ dễ đọc | Cao, thuật toán đơn giản | Trung bình, cần hiểu hai con trỏ |
| Dễ bảo trì | Logic đơn giản, dễ sửa đổi | Cần kiểm soát vị trí và điều kiện dừng của hai con trỏ |
| Phù hợp ngày sale | Không phù hợp với dữ liệu lớn | Phù hợp, khả năng mở rộng tốt |

**Phiên bản Python, máy đo:** Python 3.14, Windows 11,
ASUS Vivobook 15 X1504VAP_X1504VA

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 24.6 | 0.4 |
| 2.000 | 111.4 (x4.5) | 0.9 (x2.0) |
| 4.000 | 419.2 (x3.8) | 2.0 (x2.3) |

### Nhận xét

- Khi n tăng gấp đôi, thời gian thực thi của giải pháp 1
  tăng khoảng 4 lần, phù hợp với O(n²).
- Giải pháp 2 có thời gian tăng khoảng 2 lần trong số liệu
  mẫu, phù hợp với xu hướng tăng chậm hơn của O(n log n).

### Lựa chọn và lý do

Chọn **giải pháp 2 — Sắp xếp kết hợp hai con trỏ**
để sử dụng trong ngày sale.

Lý do:

- Độ phức tạp O(n log n) thấp hơn O(n²).
- Có khả năng xử lý dữ liệu lớn hiệu quả hơn.
- Không sử dụng dict, set hay collections.
- Không làm thay đổi dữ liệu đầu vào.
- Đảm bảo kết quả giống giải pháp 1.
- Ba nhóm kết quả tự nhiên có thứ tự mã tăng dần.
- Chi phí bộ nhớ O(n) là hợp lý để đổi lấy tốc độ xử lý.

Giải pháp 2 phù hợp hơn với yêu cầu đối soát hơn
100.000 giao dịch trong ngày sale. Cần kiểm thử thực tế
để xác nhận thời gian xử lý dưới 2 giây.