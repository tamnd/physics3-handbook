---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/notes.md
source_hash: "508fe124"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Pierre-Simon Laplace dùng các tích phân dạng $\int f(t)\,e^{-st}\,\mathrm{d}t$ trong chuyên luận về xác suất năm 1812 [@laplace1812]. Với ông, chúng là hàm sinh, cách biến một dãy hay một hàm thành hàm của biến mới. Euler đã dùng những tích phân tương tự từ trước để giải phương trình tuyến tính. Cả hai đều chưa coi phép biến đổi là công cụ cho mạch điện, vì mạch điện khi đó chưa có.
:::

::: note {for=history}
Oliver Heaviside, một kĩ sư điện báo, giải các phương trình của cáp và mạch điện vào thập niên 1890 bằng phép tính riêng của ông [@heaviside1893]. Ông thay đạo hàm $\mathrm{d}/\mathrm{d}t$ bằng chữ $p$ và làm đại số với nó, gần như cách @sec:lpl-derivatives làm với $s$. Đáp số của ông cho khóa đóng tại $t = 0$ là đúng, nhưng ông không đưa ra chứng minh. Các nhà toán học của Hội Hoàng gia không tin phương pháp này, và họ từ chối phần thứ ba trong bài báo của ông.
:::

::: note {for=history}
Năm 1916, Thomas Bromwich chứng tỏ rằng các quy tắc của Heaviside suy ra từ một tích phân dọc theo đường thẳng đứng trong mặt phẳng phức [@bromwich1916]. Tích phân ấy là @eq:lpl-inverse, và khép nó quanh các cực cho các phân thức đơn giản ở @sec:lpl-partial-fractions. Từ năm 1937, Gustav Doetsch xây dựng lí thuyết trên tích phân của Laplace trong các cuốn sách tiếng Đức [@doetsch1974]. Sau đó các kĩ sư viết $s$ thay cho $p$ của Heaviside, và hàm truyền cùng mặt phẳng $s$ trở thành ngôn ngữ của điều khiển.
:::

## Đi tiếp đến đâu

Các độ trễ ở @sec:lpl-shifts trở lại trong điều khiển. Ở đó thời gian chết $e^{-sd}$ trong vòng hồi tiếp giới hạn tốc độ tác động của hồi tiếp. Tổng trở ở @sec:lpl-circuits mở rộng cho mọi mạng phần tử, và các cực của mạng suy ra từ mạch chia. Ở E1, đáp ứng bậc thang của các mạch RC, LR và RLC chính là các quá trình chuyển tiếp của chương này. Các kĩ sư thiết kế hồi tiếp, như ở @exr:lpl-inverted-control, bằng cách dời các cực của hàm truyền sang nửa mặt phẳng trái.

## Dữ liệu

Chương này không dùng tập dữ liệu nào. Mạch ở phần mở đầu, với \qty{200}{\Omega}, \qty{100}{mH} và \qty{1.0}{\mu F}, là mô hình với các giá trị đã nêu. Dòng điện cực đại \qty{10.4}{mA} của mạch vừa với đầu ra của vi điều khiển. Dòng nạp ở @ex:lpl-rc-charge, nhiều nhất \qty{0.4}{mA}, cũng vậy. Cây gậy ở @ex:lpl-unstable là chất điểm lí tưởng trên thanh nhẹ. Các số đọc ở @sec:lpl-rlc-lab là giá trị của mô hình ở @ex:lpl-rlc-step với các giá trị đã nêu, lấy sau mỗi \qty{110}{\mu s}. Chúng không có nhiễu, không làm tròn, và không phải phép đo. Tốc độ lấy mẫu ấy là của analogRead trên Arduino Uno với cài đặt thông thường, gần \qty{9}{kHz}. Xung ở @ex:lpl-rc-pulse và các mạch trong bài tập cũng là mô hình.

## Các sách khác

Boas [@boas2006, Chương 8] giải phương trình tuyến tính bằng biến đổi Laplace và bảng, ở mức của chương này. Riley, Hobson và Bence [@riley2006, Chương 13] trình bày phép biến đổi bên cạnh biến đổi Fourier, cùng các quy tắc và phép biến đổi ngược bằng phân thức đơn giản. Arfken, Weber và Harris [@arfken2013, Chương 20] cho tích phân Bromwich và cách tính nó bằng thặng dư. Oppenheim và Willsky [@oppenheim1997, Chương 9] trình bày miền hội tụ, hàm truyền, các cực, không điểm và tính ổn định, theo cách kĩ sư dùng chúng. Doetsch [@doetsch1974] cho các chứng minh về sự tồn tại và tính duy nhất, và math3:N4 cho chúng trong Math 3.0.
