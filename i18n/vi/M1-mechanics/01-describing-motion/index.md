---
title: Mô tả chuyển động
source: content/M1-mechanics/01-describing-motion/index.md
source_hash: "ce577858"
translator: agent:m1ch01
reviewed_by: ""
---

::: figure fig:opening-strobe {fig=m1-01-opening-strobe width=1.0}
Một quả bóng rơi từ trạng thái nghỉ, và một đèn chớp lóe sáng sau mỗi \qty{0.05}{s}. (a) Quả bóng ở mỗi lần chớp, bên cạnh một thước chia xentimét. Khoảng cách giữa các ảnh lớn dần. (b) Cũng mười vị trí đó, vẽ thành các điểm trên đồ thị quãng đường rơi theo thời gian. Hình được vẽ theo mô hình rơi tự do với $g = \qty{9.81}{m/s^2}$; đây không phải là ảnh chụp.
:::

Bạn làm rơi điện thoại từ mặt bàn, và khoảng nửa giây sau nó chạm sàn. Trong nửa giây ấy, ở mỗi thời điểm điện thoại ở đâu và rơi nhanh đến mức nào? Mắt ta quá chậm để trả lời. Một máy ảnh và một đèn chớp thì trả lời được một phần. Trên @fig:opening-strobe, cứ \qty{0.05}{s} đèn lại chớp một lần, và mỗi lần chớp ghi lại một vị trí của quả bóng tại một thời điểm. Còn giữa hai lần chớp thì hình không cho ta biết gì.

Hãy nhìn khoảng cách giữa các ảnh liên tiếp: \qty{1.2}{cm}, \qty{3.7}{cm}, \qty{6.1}{cm}, \qty{8.6}{cm}, và cứ thế. Vậy là sau mỗi lần chớp, quả bóng lại đi được một đoạn dài hơn đoạn trước. Có thể bạn đã đoán được điều đó. Nhưng các khoảng cách này còn tăng rất đều: khoảng sau dài hơn khoảng trước \qty{2.4}{cm} hoặc \qty{2.5}{cm}, tức \qty{2.45}{cm} nếu giữ thêm một chữ số. Vì sao lần nào cũng tăng thêm chừng ấy? Vì giữa hai lần chớp, quả bóng luôn nhanh thêm một lượng như nhau, và chương này sẽ chỉ ra điều đó. Muốn nói bằng con số, ta cần biết vị trí, vận tốc và gia tốc của quả bóng. Ta cũng cần công cụ toán học nối ba đại lượng ấy với nhau, đó là đạo hàm và tích phân.

Ta bắt đầu từ số liệu của những chuyển động thật: thời gian chạy từng đoạn của một vận động viên chạy ngắn, các ảnh chớp của một quả bóng rơi, các mẫu đo của cảm biến trong điện thoại. Từ một danh sách vị trí và thời điểm, bạn tính được vận tốc và gia tốc. Sau đó ta đi ngược lại, từ gia tốc tìm ra chuyển động, và nhờ cách này điện thoại theo dõi được một chuyến đi thang máy. Cuối chương, bạn dùng điện thoại của mình để đo gia tốc của một quả bóng rơi, rồi nêu kết quả kèm độ bất định.

## Mục tiêu

Sau chương này, bạn có thể:

- tính vận tốc và gia tốc từ một bản ghi vị trí, và tính vị trí từ một bản ghi gia tốc;
- đọc và phác họa các đồ thị $x$-$t$, $v$-$t$ và $a$-$t$ của một chuyển động, và đi từ mỗi đồ thị sang các đồ thị kia;
- suy ra các phương trình của chuyển động có gia tốc không đổi theo hai cách, bằng đồ thị và bằng tích phân;
- kiểm tra một phương trình bằng thứ nguyên, và ước lượng một thời gian hay một quãng đường với sai lệch không quá một thừa số 2;
- tìm $g$ từ năm lần rơi có đo thời gian với sai số vài phần trăm, kèm độ bất định và một phép kiểm tra đường khớp;
- giải thích vì sao vị trí tính bằng cách lấy tích phân bản ghi của điện thoại bị trôi, và ước lượng độ trôi sau \qty{10}{s}.

## Bạn đã sẵn sàng chưa?

1. Một đường thẳng đi qua các điểm $(1, 3)$ và $(4, 12)$. Hệ số góc của nó bằng bao nhiêu? Nếu chưa chắc, hãy đọc lại chương về đồ thị chuyển động trong tập S14 của bậc phổ thông.
2. Một ô tô bắt đầu chuyển động từ trạng thái nghỉ và tăng tốc với gia tốc không đổi $\qty{2}{m/s^2}$. Sau \qty{5}{s} nó có vận tốc bao nhiêu, và đã đi được bao xa? Tập S14 có các phương trình của chuyển động có gia tốc không đổi.
3. Tìm đạo hàm của $f(t) = 3t^2 - 5t + 2$ và của $\sin t$. Đọc math3:N1, Chương 7, nếu cần.
4. Diện tích dưới đồ thị của $f(t) = 2t$ từ $t = 0$ đến $t = 3$ bằng bao nhiêu? Tính nó như diện tích tam giác và như một tích phân. math3:N1, Chương 10 và 11, trình bày tích phân.

Đáp số: 3; \qty{10}{m/s} và \qty{25}{m}; $6t - 5$ và $\cos t$; 9.

## Dự đoán

Bạn ném một quả bóng thẳng lên. Nó chậm dần, dừng lại trong khoảnh khắc ở điểm cao nhất rồi rơi xuống. Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi sau. Ở điểm cao nhất, khi vận tốc của quả bóng bằng không, gia tốc của nó bằng không, hướng lên hay hướng xuống? @sec:acceleration trả lời câu hỏi này, còn @sec:free-fall kiểm tra câu trả lời bằng phép đo.
