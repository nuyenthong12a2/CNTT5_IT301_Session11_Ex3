# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (chuỗi) | Thực hiện chức năng 1-4, rồi in lại menu | Nhập khác 1-4 (kể cả rỗng, chữ): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| 1. Xem mẫu | Không | Mỗi mẫu một dòng `<số>. <mẫu>` | Không có lỗi |
| 2. Thêm mẫu | Mẫu in (chuỗi) | `Đã thêm mẫu <n>.` (n = số mẫu sau khi thêm) | Mẫu lỗi ngoặc/nháy: `Lỗi: Vị trí 6: dấu '{' chưa được đóng`; rỗng, toàn khoảng trắng hoặc > 200 ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`. Danh sách không đổi |
| 3. Kiểm tra mẫu | Cách kiểm tra (1/2), rồi mẫu in | Cách 1: `Hợp lệ`; cách 2: `Hợp lệ` | Cách 1 mẫu sai: `Không hợp lệ`. Cách 2 mẫu sai: một trong 4 thông báo lỗi (`([)]` -> vị trí 3; `a)(` -> vị trí 2; `{[(` -> vị trí 3; `"{" "}"` hợp lệ; nháy chưa đóng -> vị trí dấu nháy). Cách kiểm tra khác 1/2: `Lựa chọn không hợp lệ.`; mẫu rỗng hoặc > 200: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| 4. Thoát | Không | `Đã lưu các mẫu in. Tạm biệt!` rồi kết thúc | Không có lỗi |

## 2. Luồng chương trình

```
templates = make_templates()
lặp mãi:
    in menu chính; đọc choice
    nếu choice = "1": in các mẫu
    nếu choice = "2": đọc mẫu -> add_template
                      thành công: in "Đã thêm mẫu n."; ValueError: in "Lỗi: <thông báo>"
    nếu choice = "3": đọc cách kiểm tra
                      khác "1"/"2": in "Lựa chọn không hợp lệ." rồi quay lại menu chính
                      đọc mẫu -> clean (ValueError: in "Lỗi: ...")
                      cách 1: in "Hợp lệ" / "Không hợp lệ"
                      cách 2: in "Hợp lệ" hoặc thông báo của check_template
    nếu choice = "4": in lời chào, thoát vòng lặp
    còn lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
    mọi ngoại lệ khác: in "Lỗi: ..." và tiếp tục vòng lặp
```

Thuật toán `check_template` (mỗi ký tự được xử lý một lần, vị trí đếm từ 1):

1. Gặp `"`: đảo cờ `in_quote`; nếu vừa mở thì nhớ `quote_pos`. Khi đang trong nháy, bỏ qua mọi ký tự khác.
2. Gặp ngoặc mở: push (ký tự, vị trí).
3. Gặp ngoặc đóng: ngăn xếp rỗng -> lỗi "không có dấu mở"; đỉnh khác loại -> lỗi "không khớp" kèm vị trí ngoặc ở đỉnh; khớp -> pop.
4. Trả về ngay lỗi đầu tiên. Hết chuỗi: còn nháy mở -> lỗi nháy chưa đóng; còn ngoặc trong ngăn xếp -> lỗi ngoặc ở đỉnh (mở gần cuối nhất); không thì hợp lệ.

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (6) | `('(',6)` | push |
| | `]` (10) | `('(',6)` | đỉnh là `(`, không khớp `]` -> lỗi: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6` |
| `([)]` | `(` (1) | `('(',1)` | push |
| | `[` (2) | `('(',1) ('[',2)` | push |
| | `)` (3) | `('(',1) ('[',2)` | đỉnh là `[`, không khớp `)` -> lỗi: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |

## 4. Big-O, bộ nhớ

- Vì sao chỉ đếm số ngoặc là không đủ: đếm chỉ cho biết số lượng, không cho biết thứ tự lồng nhau. `([)]` có đủ 2 ngoặc tròn và 2 ngoặc vuông nhưng sai, vì `)` xuất hiện khi ngoặc mở gần nhất là `[`. Ngăn xếp (vào sau, ra trước) giữ đúng thứ tự mở nên biết ngoặc nào phải đóng trước. Đếm cũng không cho biết vị trí lỗi và không xử lý được ngoặc trong nháy kép.
- Thời gian: O(n) với n là độ dài mẫu; mỗi ký tự xử lý một lần, push/pop/peek đều O(1) vì thao tác ở head.
- Bộ nhớ: O(n). Ngăn xếp lớn nhất khi mẫu chỉ gồm ngoặc mở chưa đóng (như `{[(`), tối đa 200 nút theo giới hạn đề. Mẫu cân bằng như `(((...)))` cũng đạt đỉnh n/2 nút.
- `size()` là O(1) nhờ biến đếm `_size`, không duyệt danh sách.