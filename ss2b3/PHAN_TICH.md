# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | Chọn cách xem 1, 2 hoặc 3 (str); nếu chọn 2 hoặc 3 nhập thêm số hành khách k (str chuyển sang int) | Cách 1: in toàn bộ danh sách kèm STT và dòng Tổng: n hành khách. Cách 2: in k hành khách đầu tiên. Cách 3: in k hành khách cuối cùng giữ nguyên thứ tự (k lớn hơn số khách thì in tất cả) | Danh sách trống: Danh sách hành khách đang trống. Nhập k không phải số nguyên dương (0, số âm, số thực, chữ, rỗng): Lỗi: Số hành khách phải là số nguyên dương |
| 2 | Mã đặt chỗ (str), họ tên (str), hành lý ký gửi kg (str chuyển sang int) | Chuẩn hóa mã in hoa, chèn vào đúng vị trí để danh sách vẫn tăng dần theo mã, in: Đã check-in MÃ ở vị trí i/n. | Mã không gồm đúng 2 chữ cái và 3 chữ số: Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số. Mã đã tồn tại: Lỗi: Mã đặt chỗ MÃ đã check-in. Họ tên trống: Lỗi: Họ tên không được để trống. Hành lý không phải số nguyên từ 0 đến 40: Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg |
| 3 (2 cách tìm) | Chọn cách tìm 1 hoặc 2 (str) và nhập mã đặt chỗ cần tìm (str) | Cách 1 (tìm tuần tự) hoặc Cách 2 (tìm có dừng sớm): nếu thấy in Tìm tuần tự (hoặc Tìm có dừng sớm): Mã | Họ tên | Hành lý kg (so sánh k mã). Nếu không thấy in: Tìm tuần tự (hoặc Tìm có dừng sớm): không có MÃ (so sánh k mã). | Mã nhập sai định dạng (không phải 2 chữ cái và 3 chữ số): Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số |
| 4 | Không cần nhập thêm (dùng danh sách passengers kiểu list) | Duyệt trực tiếp danh sách không tạo list phụ, in tổng số kg hành lý và số hành khách có hành lý vượt quá 20 kg | Danh sách rỗng thì tổng hành lý là 0 kg và số hành khách vượt 20 kg là 0 |
| Menu chính, menu phụ | Lựa chọn menu chính 1 đến 5 (str), lựa chọn menu phụ (str) | Menu chính 1 đến 4 mở chức năng tương ứng; chọn 5 in: Đóng quầy check-in. Chúc chuyến bay tốt đẹp! và kết thúc chương trình | Nhập sai ở menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại. Nhập sai ở menu phụ: Lựa chọn không hợp lệ. và quay lại menu chính |

## 2. Luồng chương trình

```text
Bước 1: Khởi tạo danh sách hành khách mẫu đã xếp tăng dần passengers = make_passengers()
Bước 2: Bắt đầu vòng lặp menu chính:
    - Hiển thị menu chính 5 chức năng và đọc lựa chọn từ người dùng
    - Nếu chọn "1":
        In menu phụ: 1. Toàn bộ  2. k người đầu  3. k người cuối
        Đọc cách xem:
            - "1": nếu rỗng in "Danh sách hành khách đang trống.", ngược lại in toàn bộ kèm STT và dòng "Tổng: n hành khách."
            - "2" hoặc "3": nhập k, kiểm tra bằng parse_count(k), lấy danh sách bằng first_k hoặc last_k và in kèm STT
            - Lựa chọn phụ sai in "Lựa chọn không hợp lệ."; k sai in "Lỗi: <thông báo>"
    - Nếu chọn "2":
        Nhập mã đặt chỗ, họ tên, số kg hành lý
        Gọi check_in(passengers, mã, họ tên, hành lý)
        Hợp lệ thì in "Đã check-in <MÃ> ở vị trí <vị trí>/<tổng>."
        Gặp ValueError thì in "Lỗi: <thông báo>" và giữ nguyên danh sách
    - Nếu chọn "3":
        In menu phụ: 1. Tìm tuần tự  2. Tìm có dừng sớm
        Đọc cách tìm (sai thì in "Lựa chọn không hợp lệ.")
        Nhập mã, chuẩn hóa bằng normalize_code(mã)
        Gọi find_linear (cách 1) hoặc find_early_stop (cách 2)
        In thông tin khách tìm thấy hoặc "không có <MÃ>" kèm số lần so sánh
    - Nếu chọn "4":
        Gọi baggage_stats(passengers) và in tổng kg hành lý cùng số khách vượt 20 kg
    - Nếu chọn "5":
        In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" và thoát vòng lặp
    - Trường hợp khác:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và lặp lại
```

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

- Khi nào dừng sớm có lợi: Khi mã không tồn tại trong danh sách và nhỏ hơn mã cuối cùng theo thứ tự từ điển (ví dụ AA000 chỉ mất 1 lần so sánh thay vì 6, CA000 mất 3 lần thay vì 6).
- Khi nào dừng sớm không có lợi: Khi mã có trong danh sách (DN452 đều mất 4 lần) hoặc không có trong danh sách nhưng lớn hơn toàn bộ mã hiện có (ZZ999 đều phải duyệt hết 6 phần tử).
- Big-O thời gian trường hợp xấu nhất: Cả hai cách đều là O(n), vì khi mã nằm cuối danh sách hoặc lớn hơn mọi mã hiện có thì đều phải duyệt qua đủ n hành khách.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- Chi phí check-in giữ thứ tự theo n: Để chèn khách mới mà danh sách vẫn tăng dần theo mã, hàm check_in thực hiện 2 việc: duyệt danh sách kiểm tra trùng mã và tìm vị trí chèn (tối đa n bước so sánh, O(n)), sau đó gọi lệnh insert làm dịch chuyển tối đa n phần tử đứng sau sang phải 1 vị trí (tối đa n bước dịch chuyển, O(n)). Tổng chi phí trường hợp xấu nhất tốn khoảng 2n bước, độ phức tạp thời gian là O(n).
- Vì sao chức năng 4 chỉ cần bộ nhớ phụ O(1): Hàm baggage_stats duyệt trực tiếp trên danh sách passengers có sẵn và chỉ dùng 2 biến đếm số nguyên (tổng kg và số khách vượt 20 kg), không tạo thêm list phụ hay bản sao nào nên bộ nhớ phụ luôn là hằng số O(1) bất kể kích thước n.