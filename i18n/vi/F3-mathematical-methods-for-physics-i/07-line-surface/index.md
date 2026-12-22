---
title: Tích phân đường và tích phân mặt
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/index.md
source_hash: "7e39b192"
translator: agent
reviewed_by: ""
---

::: figure fig:lsi-opening {fig=f3-07-opening width=1}
Hai lối lên một ngọn đồi. (a) Một ngọn đồi mô hình tròn, cao \qty{120}{m}, vẽ bằng bóng xám với các đường đồng mức cách nhau \qty{20}{m}. Lối dốc (màu mực) đi thẳng từ chân đồi S lên đỉnh T. Lối thoải (màu nhấn) vòng quanh ngọn đồi một lần và một phần tư. (b) Công của trọng lực lên một người đi bộ \qty{70}{kg}, cộng dần từng bước, theo quãng đường đã đi. Cả hai lối kết thúc ở cùng một giá trị, $-mgH_0 = \qty{-82.4}{kJ}$.
:::

Bạn leo một ngọn đồi cao \qty{120}{m} với một chiếc ba lô nặng. Một lối đi thẳng lên sườn dốc, dài \qty{0.81}{km}. Lối kia vòng quanh ngọn đồi trên một độ dốc thoải và dài \qty{3.31}{km}. Lối thoải làm bạn ít mệt hơn ở mỗi bước, và bạn đi xa gấp bốn lần. Lối nào tốn nhiều công chống lại trọng lực hơn? Còn công của ma sát trong đôi giày của bạn, hay công của một cơn gió luôn thổi từ phía tây thì sao?

@fig:lsi-opening b trả lời câu hỏi thứ nhất. Ở mỗi bước, trọng lực thực hiện công bằng $-mg$ nhân với độ nâng của bước đó, và các độ nâng cộng lại thành chiều cao của ngọn đồi trên cả hai lối. Vì vậy tổng công của trọng lực là như nhau, \qty{-82.4}{kJ} với một người đi bộ \qty{70}{kg}, trên cả hai lối. Lối dốc cho công đó trên một quãng ngắn với một lực lớn dọc theo đường đi, và lối thoải cho nó trên một quãng dài với một lực nhỏ. Ma sát thì khác: nó chống lại mỗi bước, và lối dài hơn tốn nhiều hơn. Câu hỏi "công có phụ thuộc vào đường đi không?" chia các lực của vật lí thành hai loại.

Công cụ là tích phân đường: cắt một đường đi thành các bước nhỏ, lấy tích vô hướng của lực với mỗi bước, rồi cộng lại. Chương này xây dựng nó, tính nó dọc theo các đường đi cho bởi công thức, và chỉ ra rằng với một lực suy ra từ thế năng, tích phân đường là độ giảm của thế năng giữa hai đầu. Chương cho một phép thử cho một trường như vậy, và chỉ ra một trường qua được phép thử trên mỗi mảnh nhỏ nhưng vẫn không qua được quanh một vòng kín. Cũng tổng đó quanh một vòng kín là lưu số, đại lượng đo mức xoay của một dòng chảy. Sau đó chương cộng các tích trên một mặt thay cho một đường đi. Thông lượng của một trường qua một mặt đo lượng trường đi qua mặt, như nước qua một tấm lưới hay mưa qua một chiếc ô.

Toán 3.0 cho các chứng minh. Đường cong và tham số của chúng ở math3:N2, Chương 3, tích phân đường và trường có thế ở Chương 12, và tích phân mặt ở Chương 14. Ở đây mỗi tích phân đến từ một người đi bộ, một dòng sông, một dây dẫn hay một điện tích. Trong @sec:lsi-paths-data bạn lấy một tích phân đường của dữ liệu đo. Dữ liệu đến từ một chuyến đi bộ mô phỏng lên Núi Bà Đen, với các điểm định vị của một máy GPS và các số đọc của một khí áp kế, trên độ cao thật của ngọn núi. Trong bài thực hành, bạn leo một ngọn đồi hai lần với khí áp kế của một điện thoại, theo các bậc thang và theo một lối đi dài. Bạn kiểm tra rằng công của trọng lực không phụ thuộc vào tuyến đường.

## Mục tiêu

Sau chương này bạn có thể:

- tính công của một lực dọc theo một đường đi, như một tổng của các bước nhỏ và như một tích phân đường dọc theo một đường đi cho bởi một tham số;
- nói khi nào công phụ thuộc vào đường đi, tìm thế của một trường có thế, và dùng độ giảm của thế để tìm công;
- thử xem một trường trong mặt phẳng có thế hay không, và giải thích vì sao phép thử có thể sai quanh một lỗ;
- tính lưu số của một trường quanh một vòng kín, và đọc nó như mức xoay của một dòng chảy;
- tính thông lượng của một trường qua một mặt phẳng hay một mặt cong, với dấu đúng của pháp tuyến;
- dùng các yếu tố diện tích của một mặt trụ và một mặt cầu, và tìm thông lượng của một điện tích điểm qua một mặt kín;
- tính độ dài và công dọc theo một vết của các điểm đo, và ước lượng sai số mà nhiễu của các điểm thêm vào.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích vô hướng từ Chương 1, tích phân từ Chương 3, các yếu tố diện tích của tọa độ cong từ Chương 4, và gradient cùng lực suy ra từ thế năng từ Chương 5. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của chương mà câu hỏi nêu tên.

::: check chk:lsi-ready
1. Một lực $\mathbf{F} = (\qty{3.0}{N})\,\hat{\mathbf{x}} + (\qty{4.0}{N})\,\hat{\mathbf{y}}$ dời một vật một đoạn $\Delta\mathbf{r} = (\qty{2.0}{m})\,\hat{\mathbf{x}} - (\qty{1.0}{m})\,\hat{\mathbf{y}}$. Tìm công. (Chương 1, tích vô hướng)
2. Tìm $\int_0^1 (3t^2 + 2t)\,\mathrm{d}t$ và $\int_0^{2\pi} \sin^2 t\,\mathrm{d}t$. (Chương 3, tích phân)
3. Viết yếu tố diện tích của một hình tròn trong tọa độ cực, và dùng nó để tìm diện tích của một hình tròn bán kính $a$. (Chương 4, tọa độ cực)
4. Tìm gradient của $\varphi = x^2 y$ tại điểm $(1, 2)$. (Chương 5, gradient)
5. Một lực là $\mathbf{F} = -\nabla U$ với $U = \tfrac12 k (x^2 + y^2)$. Tại điểm $(x, y)$ nó hướng về phía nào? (Chương 5, lực suy ra từ thế năng)
:::

## Dự đoán

::: figure fig:lsi-predict {fig=f3-07-predict width=1}
Hai trường trong mặt phẳng, mỗi trường với đường tròn bán kính 1 quanh gốc tọa độ, đi ngược chiều kim đồng hồ từ điểm A. (a) Trường xoáy $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$. (b) Trường nguồn $\mathbf{F} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:lsi-predict. Một hạt cườm nhỏ đi một vòng quanh mỗi đường tròn, từ A trở lại A, được trường đẩy đi. Tổng công của trường là dương, âm hay bằng không trong (a), và trong (b)? Câu trả lời của bạn có thay đổi không nếu hạt cườm đi theo chiều kim đồng hồ? Một học sinh nói rằng công quanh mọi vòng kín đều bằng không, vì hạt cườm kết thúc ở nơi nó bắt đầu. Học sinh đó có đúng không? @sec:lsi-circulation cho các câu trả lời, và @exr:lsi-predict-check yêu cầu bạn kiểm tra chúng bằng số.
