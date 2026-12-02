# Phân tích và thiết kế: đối soát VNPAY

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem tóm tắt | không | Hệ thống: <số> giao dịch, tổng <tiền> và Ngân hàng: <số> giao dịch, tổng <tiền> | Sổ rỗng in 0 giao dịch, tổng 0đ |
| 2. Thêm giao dịch | chọn sổ (str), mã (str), số tiền (str) | Đã thêm <mã> <tiền>. Sổ có <n> giao dịch. | Mã sai dạng: Lỗi: Mã giao dịch phải gồm VP và 4 chữ số trở lên; mã trùng: Lỗi: Mã <MÃ> đã có trong sổ; tiền sai: Lỗi: Số tiền phải là số nguyên dương; chọn sổ sai: Lựa chọn không hợp lệ. |
| 3. Đối soát | chọn giải pháp (str) | Ba dòng: Chỉ có ở hệ thống: ..., Chỉ có ở ngân hàng: ..., Lệch số tiền: <mã> hệ thống <tiền>, ngân hàng <tiền> (mã tăng dần) | Nhóm rỗng in (không có); hai sổ khác thứ tự vẫn đúng; sổ rỗng thì toàn bộ sổ kia vào nhóm "chỉ có ở"; chọn giải pháp sai: Lựa chọn không hợp lệ. |
| 4. Đo so sánh | không (n = 1.000, 2.000, 4.000) | Bảng thời gian (ms) hai giải pháp và tỉ lệ so với n trước | Không có |
| 5. Thoát | không | Đã lưu biên bản đối soát. Tạm biệt! | Không có |
| Menu chính | lựa chọn (str) | Chạy chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Bẫy "không làm đổi sổ": cả hai giải pháp chỉ đọc system, bank (giải pháp 2 sắp xếp trên bản sao bằng sorted), nên thứ tự hai sổ giữ nguyên sau khi đối soát.

## 2. Luồng chương trình


system, bank = make_books()
lặp mãi:
    in menu chính, đọc lựa chọn
    nếu 1: in số giao dịch và tổng tiền của từng sổ
    nếu 2: chọn sổ -> nhập mã, tiền -> add_tx; ValueError thì in "Lỗi: ..."; đúng thì in tổng số giao dịch của sổ
    nếu 3: chọn giải pháp -> reconcile_v1 hoặc reconcile_v2 -> in ba dòng (nhóm rỗng in "(không có)")
    nếu 4: benchmark(SIZES) -> in bảng, tính tỉ lệ so với dòng trước
    nếu 5: in lời chào, thoát vòng lặp
    khác: báo lựa chọn không hợp lệ, hỏi lại


Các hàm trong doi_soat.py không gọi input()/print(); lỗi nghiệp vụ báo bằng ValueError, main.py bắt lại và in ra nên chương trình không bị dừng.

## 3. Hai giải pháp đối soát

### Giải pháp 1: so từng giao dịch với cả sổ bên kia

**Ý tưởng:** với mỗi giao dịch của hệ thống, duyệt hết sổ ngân hàng để tìm mã trùng: không thấy thì "chỉ có ở hệ thống", thấy mà tiền khác thì "lệch". Làm ngược lại để tìm "chỉ có ở ngân hàng". Cuối cùng sắp xếp ba kết quả.

**Minh họa trên dữ liệu mẫu:**
- VP1001: tìm thấy ở ngân hàng, 150.000 = 150.000 nên khớp.
- VP1003: tìm thấy, 89.000 khác 98.000 nên lệch.
- VP1005: duyệt hết sổ ngân hàng không thấy nên chỉ có ở hệ thống.
- Chiều ngược lại: VP1004 duyệt hết sổ hệ thống không thấy nên chỉ có ở ngân hàng.

**Mã giả:**

với mỗi tx_h trong hệ thống:
    tìm tx_n trong ngân hàng có cùng mã
    không thấy -> thêm vào chỉ_hệ_thống
    thấy mà tiền khác -> thêm vào lệch
với mỗi tx_n trong ngân hàng:
    tìm trong hệ thống; không thấy -> thêm vào chỉ_ngân_hàng
sắp xếp ba list theo mã


### Giải pháp 2: sắp xếp rồi duyệt hai con trỏ

**Ý tưởng:** sắp xếp bản sao của hai sổ theo mã, rồi dùng hai con trỏ i, j chạy từ đầu. Hai sổ đã tăng dần nên nếu mã bên này nhỏ hơn mã bên kia thì bên kia chắc chắn không có mã đó, không cần tìm lại từ đầu.

**Minh họa trên dữ liệu mẫu** (sau khi sắp xếp):