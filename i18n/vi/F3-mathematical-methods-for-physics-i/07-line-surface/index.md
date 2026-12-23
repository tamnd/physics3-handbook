---
title: Tích phân đường và tích phân mặt
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/index.md
source_hash: "2f49ab73"
translator: agent
reviewed_by: ""
---

::: figure fig:lsi-opening {fig=f3-07-opening width=1}
Hai lối lên một ngọn đồi. (a) Mô hình một ngọn đồi tròn, cao \qty{120}{m}, vẽ bằng các sắc xám với các đường đồng mức cách nhau \qty{20}{m}. Lối dốc (màu mực) đi thẳng từ chân đồi S lên đỉnh T. Lối thoải (màu nhấn) vòng quanh ngọn đồi một lần và một phần tư. (b) Công của trọng lực lên một người đi bộ \qty{70}{kg}, cộng dần theo từng bước, vẽ theo quãng đường đã đi. Cả hai lối đều kết thúc ở cùng một giá trị, $-mgH_0 = \qty{-82.4}{kJ}$.
:::

Bạn đeo một chiếc ba lô nặng và leo một ngọn đồi cao \qty{120}{m}. Một lối đi thẳng lên sườn dốc, dài \qty{0.81}{km}. Lối kia vòng quanh ngọn đồi với độ dốc thoải, dài \qty{3.31}{km}. Đi lối thoải, mỗi bước đỡ mệt hơn, nhưng bạn phải đi xa gấp bốn lần. Lối nào tốn nhiều công chống lại trọng lực hơn? Và lối nào tốn nhiều công chống lại ma sát trong đôi giày hơn?

@fig:lsi-opening b trả lời câu hỏi thứ nhất. Ở mỗi bước, trọng lực thực hiện công bằng $-mg$ nhân với độ lên cao của bước đó, và trên cả hai lối, các độ lên cao cộng lại đều bằng chiều cao ngọn đồi. Vì vậy tổng công của trọng lực là như nhau: \qty{-82.4}{kJ} với một người đi bộ \qty{70}{kg}. Trên lối dốc, một phần lớn của trọng lực kéo bạn lùi lại, nhưng chỉ trên một quãng ngắn. Trên lối thoải, một phần nhỏ kéo bạn lùi lại trên một quãng dài. Ma sát thì khác. Nó cản mọi bước đi, nên lối dài hơn tốn nhiều công hơn. Vậy có hai loại lực: với một số lực, công phụ thuộc vào đường đi, còn với các lực khác thì không.

Công cụ là tích phân đường: chia đường đi thành các bước nhỏ, lấy tích vô hướng của lực với mỗi bước, rồi cộng lại. Trước hết, bạn tính nó dọc theo các đường đi cho bởi công thức. Với một lực có thế, bạn không cần đường đi nào cả, vì tích phân đường bằng độ giảm của thế năng giữa hai đầu. Một phép thử ngắn cho biết một trường có thế hay không. Có một trường qua được phép thử tại mọi điểm mà nó xác định, vậy mà tích phân của nó quanh một vòng kín lại khác không. Cũng tổng đó, lấy quanh một vòng kín, là lưu số, đại lượng cho biết một dòng chảy xoay mạnh đến đâu. Sau đó, bạn cộng các tích trên một mặt thay cho một đường đi. Thông lượng của một trường qua một mặt cho biết bao nhiêu phần của trường đi qua mặt đó, như nước qua một tấm lưới hay mưa rơi lên một chiếc ô.

Các chứng minh có trong Toán 3.0. Đường cong và tham số của chúng ở math3:N2, Chương 3, tích phân đường và trường có thế ở Chương 12, và tích phân mặt ở Chương 14. Ở đây mỗi tích phân gắn với một người đi bộ, một dòng sông, một dây dẫn hay một điện tích. Trong @sec:lsi-paths-data, đường đi là một danh sách các điểm chứ không phải một công thức: một chuyến đi bộ mô phỏng lên Núi Bà Đen, với các điểm định vị GPS và các số đọc của khí áp kế, trên độ cao thật của ngọn núi. Trong bài thực hành, bạn leo một ngọn đồi hai lần với khí áp kế của điện thoại, một lần theo các bậc thang và một lần theo một lối đi dài. Bạn kiểm tra xem công của trọng lực có phụ thuộc vào tuyến đường không.

## Mục tiêu

Sau chương này bạn có thể:

- tính công của một lực dọc theo một đường đi, bằng tổng trên các bước nhỏ và bằng tích phân đường theo một tham số;
- nói khi nào công phụ thuộc vào đường đi, tìm thế của một trường có thế, và dùng độ giảm của thế để tìm công;
- thử xem một trường trong mặt phẳng có thế hay không, và giải thích vì sao phép thử có thể không đủ khi miền có lỗ;
- tính lưu số của một trường quanh một vòng kín, và hiểu nó như mức xoay của một dòng chảy;
- tính thông lượng của một trường qua một mặt phẳng hay một mặt cong, với pháp tuyến đúng chiều;
- dùng các phần tử diện tích của mặt trụ và mặt cầu, và tìm thông lượng của một điện tích điểm qua một mặt kín;
- tính độ dài và công dọc theo một vết đường đi gồm các điểm đo, và ước lượng sai số do nhiễu của các điểm gây ra.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích vô hướng từ Chương 1, tích phân từ Chương 3, các phần tử diện tích trong tọa độ cong từ Chương 4, và gradient cùng lực có thế từ Chương 5. Hãy thử các câu hỏi sau. Nếu trả lời sai câu nào, hãy đọc lại phần của chương ghi trong câu hỏi đó.

::: check chk:lsi-ready
1. Một lực $\mathbf{F} = (\qty{3.0}{N})\,\hat{\mathbf{x}} + (\qty{4.0}{N})\,\hat{\mathbf{y}}$ tác dụng lên một vật khi vật dời một đoạn $\Delta\mathbf{r} = (\qty{2.0}{m})\,\hat{\mathbf{x}} - (\qty{1.0}{m})\,\hat{\mathbf{y}}$. Tìm công. (Chương 1, tích vô hướng)
2. Tìm $\int_0^1 (3t^2 + 2t)\,\mathrm{d}t$ và $\int_0^{2\pi} \sin^2 t\,\mathrm{d}t$. (Chương 3, tích phân)
3. Viết phần tử diện tích của một hình tròn trong tọa độ cực, và dùng nó để tìm diện tích của một hình tròn bán kính $a$. (Chương 4, tọa độ cực)
4. Tìm gradient của $\varphi = x^2 y$ tại điểm $(1, 2)$. (Chương 5, gradient)
5. Cho lực $\mathbf{F} = -\nabla U$ với $U = \tfrac12 k (x^2 + y^2)$. Tại điểm $(x, y)$, lực hướng về phía nào? (Chương 5, lực có thế)
:::

## Dự đoán

::: figure fig:lsi-predict {fig=f3-07-predict width=1}
Hai trường trong mặt phẳng, mỗi trường với đường tròn bán kính 1 quanh gốc tọa độ, đi ngược chiều kim đồng hồ từ điểm A. (a) Trường xoáy $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$. (b) Trường nguồn $\mathbf{F} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi sau về @fig:lsi-predict. Một hạt cườm nhỏ đi một vòng quanh mỗi đường tròn, từ A trở lại A, trong khi trường tác dụng lực lên nó. Tổng công của trường là dương, âm hay bằng không ở hình (a), và ở hình (b)? Nếu hạt cườm đi theo chiều kim đồng hồ, câu trả lời của bạn có thay đổi không? Một học sinh nói rằng công trên mọi vòng kín đều bằng không, vì hạt cườm trở về đúng chỗ xuất phát. Học sinh đó có đúng không? Bạn sẽ thấy câu trả lời ở @sec:lsi-circulation, và @exr:lsi-predict-check yêu cầu bạn kiểm tra lại bằng số.
