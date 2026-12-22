---
title: Mô tả chuyển động
source: content/M1-mechanics/01-describing-motion/index.md
source_hash: "1e613ef6"
translator: agent:m1ch01
reviewed_by: ""
---

::: figure fig:opening-strobe {fig=m1-01-opening-strobe width=1.0}
Một quả bóng rơi từ trạng thái nghỉ, và một đèn chớp lóe sáng sau mỗi \qty{0.05}{s}. (a) Quả bóng ở mỗi lần chớp, bên cạnh một thước chia xentimét. Khoảng cách giữa các ảnh lớn dần. (b) Cũng mười vị trí đó, vẽ thành các điểm trên đồ thị quãng đường rơi theo thời gian. Hình được vẽ theo mô hình rơi tự do với $g = \qty{9.81}{m/s^2}$; đây không phải là ảnh chụp.
:::

Bạn làm rơi điện thoại từ mặt bàn. Khoảng nửa giây sau nó chạm sàn. Ở mỗi thời điểm trong nửa giây đó, điện thoại ở đâu, và nó chuyển động nhanh đến mức nào? Mắt bạn không trả lời được. Một máy ảnh và một đèn chớp trả lời được một phần. Trên @fig:opening-strobe, đèn chớp sau mỗi \qty{0.05}{s}, và mỗi lần chớp ghi lại một vị trí của quả bóng tại một thời điểm. Giữa hai lần chớp, hình không cho bạn biết gì.

Hãy nhìn các khoảng cách giữa các ảnh. Chúng là \qty{1.2}{cm}, \qty{3.7}{cm}, \qty{6.1}{cm}, \qty{8.6}{cm}, và cứ thế. Mỗi khoảng dài hơn khoảng trước nó \qty{2.4}{cm} hoặc \qty{2.5}{cm}, tức \qty{2.45}{cm} nếu giữ thêm một chữ số. Một quy luật đều đặn như vậy cần được giải thích, và chương này giải thích nó. Quả bóng không chuyển động đều. Độ nhanh của nó tăng thêm một lượng như nhau trong mỗi khoảng giữa hai lần chớp. Để nói điều này bằng con số, bạn cần ba đại lượng: vị trí, vận tốc và gia tốc. Bạn cũng cần công cụ toán học nối chúng với nhau, đó là đạo hàm và tích phân.

Chương này xuất phát từ các số liệu ghi lại những chuyển động thật: thời gian chạy từng đoạn của một vận động viên chạy ngắn, các lần chớp sáng trên một quả bóng rơi, và các mẫu đo của cảm biến trong điện thoại. Từ một danh sách vị trí và thời điểm, bạn tính vận tốc và gia tốc. Từ gia tốc, bạn tính ra chuyển động. Cuối chương, bạn đo gia tốc của một quả bóng rơi bằng điện thoại, và nêu kết quả cùng với độ bất định của nó.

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

Bạn ném một quả bóng thẳng lên. Nó chậm dần, dừng lại trong một khoảnh khắc ở điểm cao nhất rồi rơi xuống. Hãy viết câu trả lời của bạn cho câu hỏi sau trước khi đọc tiếp. Ở điểm cao nhất, nơi vận tốc của quả bóng bằng không, gia tốc của quả bóng bằng không, hướng lên hay hướng xuống? @sec:acceleration trả lời câu hỏi này, và @sec:free-fall đo câu trả lời.
