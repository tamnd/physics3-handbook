---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/03-integrals/summary.md
source_hash: "ee9df241"
translator: agent
reviewed_by: ""
---

- Một đại lượng vật lí toàn phần, như công của một lực thay đổi, khối lượng của một thanh hay điện tích trên một sợi dây, là tổng của các mảnh nhỏ. Cắt khoảng thành các dải có độ rộng $\Delta x$, lấy giá trị của hàm trong mỗi dải, và cộng lại: $\sum f(x_i)\,\Delta x$. Khi các dải hẹp dần, tổng tiến tới tích phân xác định $\int_a^b f(x)\,\mathrm{d}x$.
- Tích phân là diện tích dưới đường cong, có dấu: các phần dưới trục được tính là âm. Đơn vị của tích phân là đơn vị của hàm nhân với đơn vị của biến.
- Diện tích tăng với tốc độ bằng chiều cao: $\frac{\mathrm{d}}{\mathrm{d}x}\int_a^x f = f(x)$. Vậy $\int_a^b f\,\mathrm{d}x = G(b) - G(a)$ với mọi $G$ có $G' = f$. Công để kéo giãn một lò xo thêm $x$ là $\tfrac12 kx^2$. Hãy kiểm tra mỗi nguyên hàm bằng cách lấy đạo hàm.
- Hãy lập tích phân bằng lời trước. Chọn một trục, và cắt vật thành các mẩu nhỏ đến mức mật độ như nhau trên toàn mỗi mẩu. Viết đại lượng của một mẩu, tức phần tử, như $\mathrm{d}m = \lambda\,\mathrm{d}x$. Sau đó tìm các cận. Khối tâm là $\int x\,\mathrm{d}m/M$; với một hình nón đồng chất, nó nằm ở $\tfrac34$ quãng đường từ đỉnh.
- Phép đổi biến là quy tắc đạo hàm hàm hợp đọc ngược: đổi biến, phần tử và các cận cùng một lúc. Tích phân từng phần là quy tắc đạo hàm của một tích đọc ngược: $\int u\,\mathrm{d}v = [uv] - \int v\,\mathrm{d}u$. Phần lớn các tích phân khác của vật lí có thể tra trong bảng hay tính bằng một chương trình đại số máy tính.
- Một tích phân suy rộng chạy ra vô cùng, hoặc qua một điểm mà hàm dưới dấu tích phân tăng không giới hạn; nó là giới hạn của các tích phân trên các khoảng hữu hạn. $\int_1^\infty x^{-p}\,\mathrm{d}x$ hữu hạn chỉ khi $p > 1$. Lực hấp dẫn giảm theo $1/r^2$, nên công để thoát khỏi Trái Đất là hữu hạn, $GMm/R$, và tốc độ thoát là \qty{11.19}{km/s}. Trong vật lí, một tích phân phân kì thường có nghĩa là mô hình đã bỏ sót một điều gì đó.
- Tích phân Gauss $\int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}$ tìm được bằng cách bình phương tích phân rồi cắt mặt phẳng thành các vành. Trong phân bố chuẩn, 68,27; 95,45 và 99,73 phần trăm số đọc nằm trong phạm vi một, hai và ba độ lệch chuẩn quanh giá trị trung bình. Phân bố Maxwell cho biết tốc độ của các phân tử: \qty{422}{m/s} là tốc độ có xác suất lớn nhất của nitơ ở \qty{300}{K}.
- Các quy tắc điểm giữa, hình thang và Simpson tính được tích phân của mọi hàm và của mọi bảng số liệu. Sai số của hai quy tắc đầu giảm theo $h^2$, và sai số của quy tắc Simpson giảm theo $h^4$. Hãy chia đôi bước và so sánh, để ước lượng sai số. Tính từ khối lượng riêng của Khí quyển chuẩn Hoa Kì, phía trên mỗi mét vuông ở mực nước biển có \qty{10356}{kg} không khí. Con số này lớn hơn $p_0/g$ 0,23 phần trăm, vì trên cao trọng trường yếu hơn.
- Tính công của một dây chun không cần công thức nào cho lực. Từ chín cặp số đọc, quy tắc hình thang cho \qty{1.723}{J} khi tăng tải và \qty{1.360}{J} khi giảm tải. Độ bất định của mỗi giá trị là \qty{0.016}{J} khi đọc tới milimét. Diện tích của vòng giữa hai đường cong, \qty{0.363}{J}, là năng lượng mà mỗi chu trình để lại trong cao su dưới dạng nhiệt.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\int_a^b f(x)\,\mathrm{d}x$ | tích phân xác định của $f$ từ $a$ đến $b$ | @sec:itg-sums |
| $\Delta x$ | độ rộng của một dải | @sec:itg-sums |
| $\mathrm{d}x$ | độ rộng của một dải ở giới hạn | @sec:itg-sums |
| $W$ | công | @sec:itg-sums |
| $G$ | một nguyên hàm của $f$, với $G' = f$ | @sec:itg-sums |
| $\bar{f}$ | giá trị trung bình của $f$ trên một khoảng | @sec:itg-sums |
| $\lambda$ | khối lượng, hoặc điện tích, trên một đơn vị chiều dài | @sec:itg-elements |
| $\mathrm{d}m$ | phần tử khối lượng | @sec:itg-elements |
| $\mathrm{d}q$ | phần tử điện tích | @sec:itg-elements |
| $\rho$ | khối lượng riêng, khối lượng trên một đơn vị thể tích | @sec:itg-elements |
| $x_\text{cm}$ | vị trí của khối tâm | @sec:itg-elements |
| $\tau$ | thời gian sống trung bình của một phân rã | @sec:itg-techniques |
| $v_\text{esc}$ | tốc độ thoát | @sec:itg-improper |
| $p$ | số mũ trong $x^{-p}$ | @sec:itg-improper |
| $\mu$ | giá trị trung bình của một phân bố | @sec:itg-gaussian |
| $\sigma$ | độ lệch chuẩn của một phân bố | @sec:itg-gaussian |
| $p(x)$ | phân bố chuẩn | @sec:itg-gaussian |
| $\operatorname{erf}$ | hàm sai số | @sec:itg-gaussian |
| $f(v)$ | phân bố tốc độ của các phân tử | @sec:itg-gaussian |
| $v_\text{p}$ | tốc độ có xác suất lớn nhất | @sec:itg-gaussian |
| $\bar{v}$ | tốc độ trung bình | @sec:itg-gaussian |
| $v_\text{rms}$ | tốc độ căn quân phương | @sec:itg-gaussian |
| $h$ | bước của một quy tắc tính số | @sec:itg-numerical |
| $M$ | tổng điểm giữa | @sec:itg-numerical |
| $T$ | tổng hình thang | @sec:itg-numerical |
| $S$ | tổng Simpson | @sec:itg-numerical |
