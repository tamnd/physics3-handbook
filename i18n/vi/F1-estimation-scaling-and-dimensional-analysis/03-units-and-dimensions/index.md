---
title: Đơn vị và thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/index.md
source_hash: "a7f5bc27"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:dim-opening {fig=f1-03-opening width=1}
Các quãng đường dừng xe điển hình của một ô tô ở 30 mph và ở 70 mph, vẽ theo cùng một tỉ lệ, từ Bộ luật Giao thông Đường bộ Anh [@dft-highway-code]. Mỗi thanh gồm quãng đường phản xạ rồi đến quãng đường phanh. Hãy so sánh sự tăng của hai phần khi tốc độ tăng lên 2,3 lần.
:::

Một người học lái xe ở Anh học một quy tắc cho quãng đường dừng xe của một ô tô: tính bằng feet, nó bằng tốc độ tính bằng dặm trên giờ cộng với bình phương của tốc độ chia cho 20. Ở 30 mph quy tắc cho $30 + 900/20 = 75$ feet. Bộ luật Giao thông Đường bộ Anh in đúng 75 feet đó, và cả 23 m [@dft-highway-code]. Quy tắc ngắn gọn, nhưng nó giấu một điều. Bạn có thể cộng 3 m với 2 m, và bạn không thể cộng 3 m với 2 s. Vậy làm sao một tốc độ và bình phương của một tốc độ cộng lại thành một quãng đường?

Câu trả lời là số 1 trước số hạng thứ nhất và số 20 dưới số hạng thứ hai không phải là những số thuần túy. Chúng mang đơn vị, và cùng với đơn vị là một thời gian và một gia tốc của ô tô. Viết tốc độ bằng mét trên giây và quãng đường bằng mét, thì cùng quy tắc đó trở thành
$$ d = (0.682\ \mathrm{s})\, v + \frac{v^{2}}{13.1\ \mathrm{m/s^{2}}} . $$
Các con số thay đổi theo đơn vị, còn vật lí thì không. Chương này tách hai thứ đó ra. Các đơn vị là lựa chọn của con người, từ năm 2019 được cố định bằng bảy hằng số của tự nhiên. Các thứ nguyên là cái mà đơn vị đo: độ dài, khối lượng, thời gian và bốn đại lượng nữa. Mọi số hạng của một phương trình vật lí phải có cùng một thứ nguyên, và quy tắc đó tìm ra lỗi trong một công thức trước khi bạn biết chút vật lí nào.

Quy tắc của thứ nguyên là nền móng cho phần còn lại của tập sách này. Chương 4 dùng nó để tìm công thức, và Chương 5 biến nó thành một định lí. Math 3.0 cho các quy tắc của lũy thừa ở math3:N1, và vectơ cùng phép cộng của chúng ở math3:A1, Chương 1.

## Mục tiêu

Sau chương này, bạn có thể:

- kể tên bảy đại lượng cơ bản và bảy đơn vị cơ bản của SI, và nói hằng số nào định nghĩa chúng từ năm 2019;
- tìm thứ nguyên của một đại lượng dẫn xuất, như $\dim F = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$, và tách riêng con số và đơn vị của một đại lượng;
- kiểm tra tính đồng nhất thứ nguyên của một công thức, và tìm lỗi trong một công thức nhờ thứ nguyên của nó;
- nói đại lượng nào không có thứ nguyên, vì sao một góc là một trong số đó, và vì sao đối số của $\sin$, $\exp$ và $\ln$ phải không có thứ nguyên;
- tìm các đơn vị ẩn trong các hằng số của một quy tắc kinh nghiệm, và kiểm tra hai phần của một quãng đường dừng xe thay đổi theo tốc độ như thế nào.

## Bạn đã sẵn sàng chưa?

Chương này dùng các quy tắc của lũy thừa. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại @sec:oom-powers-of-ten, và phần về lũy thừa trong math3:N1.

::: check chk:dim-ready
1. Rút gọn $(x^{2} y^{-1})^{3} / (x y^{2})$.
2. 1 km là 1000 m và 1 h là 3600 s. Viết 1 km/h theo m/s.
3. Một hình vuông có cạnh 3 cm. Viết diện tích của nó theo m².
:::

## Dự đoán

Quy tắc $d = v + v^{2}/20$ cho quãng đường dừng xe tính bằng feet khi $v$ tính bằng dặm trên giờ. Hãy đặt $v = 100$ cho một ô tô chạy 100 km/h, không thay đổi gì khác. Quy tắc cho quãng đường đúng, quá dài hay quá ngắn? Hãy viết ra dự đoán của bạn. @sec:dim-stopping-lab cho câu trả lời.
