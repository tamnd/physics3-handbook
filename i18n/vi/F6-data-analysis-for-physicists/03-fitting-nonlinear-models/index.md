---
title: Khớp các mô hình phi tuyến
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/index.md
source_hash: "d48be0b5"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:nlf-opening {fig=f6-03-opening width=1}
Ba mươi lăm độ truyền qua của bài toán Eckerle4 của NIST: phần ánh sáng đi qua một kính lọc giao thoa hình tròn, ở các bước sóng từ 400 đến 500 nm. Đường liền là một vạch Gauss được khớp từ điểm xuất phát thứ hai của NIST, với tâm ở 451,54 nm. Đường nét đứt là chỗ cùng chương trình ấy dừng lại sau 1000 bước từ điểm xuất phát thứ nhất: một vạch rộng 5265 nm, gần như phẳng. Cả hai lần chạy khớp cùng một mô hình vào cùng các điểm. Vì sao chúng kết thúc xa nhau đến thế?
:::

Một kính lọc giao thoa cho một dải màu hẹp đi qua và chặn phần còn lại. NIST đã đo ánh sáng đi qua một kính lọc như vậy ở 35 bước sóng, và @fig:nlf-opening vẽ các số đọc. Chúng tăng từ gần như không lên đỉnh 0,37 gần 451 nm rồi lại giảm. Một vạch Gauss có ba tham số mô tả được chúng:
$$ y = \frac{b_1}{b_2} \exp\!\left[ -\frac{(x - b_3)^2}{2 b_2^2} \right] . $$ {#eq:nlf-eckerle}
Ở đây $x$ là bước sóng, $b_3$ là tâm của vạch và $b_2$ là độ rộng của nó. Diện tích dưới vạch là $b_1\sqrt{2\pi}$.

NIST giữ các số đọc này làm phép thử cho các chương trình khớp, dưới tên Eckerle4 [@nist-strd-nonlinear]. Họ cho hai điểm xuất phát và đáp số được chứng nhận, tính tới 11 chữ số. Chương trình của chương này xuất phát từ $(b_1, b_2, b_3) = (1.5, 5, 450)$ và tìm ra các giá trị được chứng nhận tới 8 chữ số. Từ $(1, 10, 500)$, cùng chương trình ấy chạy 1000 bước rồi dừng gần một đường phẳng. Tổng bình phương phần dư của nó là 0,4982, gấp khoảng 340 lần giá trị được chứng nhận 0,0014636.

Vậy câu hỏi của chương này có hai phần. Làm sao khớp một đường cong như một cái đỉnh, khi các tham số của nó không đi vào như trong một đường thẳng? Và làm sao biết phép khớp đã tìm ra đáp số tốt nhất?

Bạn đã gặp ba mảnh của câu trả lời. F2 khớp đường thẳng bằng bình phương tối thiểu, và đường tốt nhất đến từ hai phương trình tuyến tính (@sec:lsq-least-squares). Chương 2 cho thấy bình phương tối thiểu là hợp lí cực đại với sai số Gauss, và đọc ra độ bất định từ độ cong của $\ln L$ (@sec:lik-least-squares, @sec:lik-intervals). F5 tìm cực tiểu của một hàm và cho thấy vị trí của nó chỉ biết được tới một nửa số chữ số của phép tính (@sec:rts-minima). Chương này ghép ba mảnh ấy lại.

@sec:nlf-models cho thấy vì sao các phương trình của F2 không có công thức cho một đường cong như đường ở trên. @sec:nlf-gauss-newton cải thiện một phỏng đoán từng bước và thêm một hệ số hãm để các bước được an toàn. @sec:nlf-covariance đọc ra độ bất định và tương quan của các tham số đã khớp từ hình dạng của khi bình phương tại cực tiểu. @sec:nlf-traps tìm những cực tiểu giả và những thung lũng dài và phẳng. @sec:nlf-nist thử chương trình trên ba bài toán nữa của NIST. Thí nghiệm của @sec:nlf-resonance-lab khớp đỉnh trong phổ của một chiếc ly đang ngân, từ những số đọc mô phỏng mà điện thoại của bạn có thể thay thế. Mã nguồn là gói Go `examples/F6/nlfit`, chỉ dùng thư viện chuẩn. Nó được kiểm thử trước hết trên dữ liệu mô phỏng có đáp số đã biết, rồi trên Eckerle4 đối chiếu với các giá trị được chứng nhận.

## Mục tiêu

Sau chương này bạn có thể:

- nói khi nào một mô hình tuyến tính theo các tham số, và vì sao một sự tắt dần hay một cái đỉnh thì không;
- tính tay một bước của phương pháp Gauss-Newton, và nói khi nào bước ấy rơi gần cực tiểu;
- khớp một mô hình bằng phương pháp Levenberg-Marquardt, và nói khi nào phép khớp nên dừng;
- cho độ bất định và tương quan của các tham số đã khớp từ độ cong của khi bình phương;
- quyết định có nên nhân các độ bất định ấy theo khi bình phương trên mỗi bậc tự do hay không;
- nhận ra một cực tiểu giả, và đề phòng nó bằng điểm xuất phát lấy từ vật lí và bằng nhiều điểm xuất phát;
- thử một chương trình khớp với các đáp số được chứng nhận của NIST, và đếm số chữ số nó đạt được;
- tìm hệ số phẩm chất của một cộng hưởng từ đỉnh trong phổ của nó, và nói khi nào phổ không phân giải được đỉnh.

## Bạn đã sẵn sàng chưa?

Chương này dùng phép khớp đường thẳng (@sec:lsq-least-squares), độ bất định của một logarit (@sec:lsq-linear-laws), bình phương tối thiểu như một hàm hợp lí (@sec:lik-least-squares) và hệ số tương quan (@sec:cov-covariance). Hãy thử các câu hỏi.

::: check chk:nlf-ready
1. Một đường thẳng $y = A + Bx$ được khớp với trọng số bằng nhau vào các điểm $(0, 1)$, $(1, 3)$ và $(2, 4)$. $A$ và $B$ bằng bao nhiêu? (@sec:lsq-least-squares)
2. Một số đọc là $y = 0.05$ với $u(y) = 0.02$. Theo quy tắc bậc nhất, $u(\ln y)$ bằng bao nhiêu? (@sec:lsq-linear-laws)
3. Với các số đọc có sai số Gauss, $-2\ln L$ liên hệ thế nào với $\chi^2$? (@sec:lik-least-squares)
4. Hai ước lượng có $u(x_1) = 0.1$, $u(x_2) = 0.2$ và hiệp phương sai $u(x_1, x_2) = -0.01$. Hệ số tương quan của chúng bằng bao nhiêu? (@sec:cov-covariance)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Các số đọc của một sự tắt dần được khớp bằng một đường thẳng qua các điểm $(t, \ln y)$. Thời gian tắt dần ra có tốt bằng phép khớp chính đường cong không, tốt hơn, hay kém hơn? (2) Một chương trình khớp dừng lại và báo rằng nó đã hội tụ. Nó đã tìm ra khi bình phương nhỏ nhất chưa? (3) Một đỉnh cộng hưởng được khớp, và chiều cao khớp được ra hơi cao hơn giá trị thật. Khi đó độ rộng khớp được có xu hướng ra quá lớn, quá nhỏ, hay không bên nào? @sec:nlf-models, @sec:nlf-gauss-newton và @sec:nlf-covariance cho câu trả lời, và @exr:nlf-predict-check yêu cầu bạn đối chiếu.
