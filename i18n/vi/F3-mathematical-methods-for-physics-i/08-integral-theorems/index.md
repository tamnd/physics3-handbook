---
title: Các định lí tích phân
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/index.md
source_hash: "6bd43e8e"
translator: agent
reviewed_by: ""
---

::: figure fig:ith-opening {fig=f3-08-opening width=1}
(a) Một mô hình của một thanh nam châm nhỏ, một lưỡng cực điểm có mômen \qty{0.25}{A.m^2}, nghiêng 30° so với phương thẳng đứng, nằm trong một hộp kín có cạnh \qty{10}{cm} và lệch khỏi tâm hộp. Các đường sức (nét mảnh) rời cực bắc rồi quay về cực nam, và một số đường cắt qua các mặt của hộp. (b) Từ thông ra ngoài qua mỗi mặt trong sáu mặt, tính bằng micrôvêbe, do một chương trình tìm ra bằng cách cộng từ trường trên một lưới mịn phủ mỗi mặt. Từ thông dương khi ra khỏi mặt trên và mặt phải (màu nhấn) và gần bằng không qua mặt trước và mặt sau. Nó âm qua mặt dưới và mặt trái, nơi từ trường đi vào. Sáu con số cộng lại bằng không.
:::

Hãy đặt một điện tích bên trong một mặt kín có hình dạng bất kì: một mặt cầu, một hình lập phương hay một củ khoai tây. Thông lượng điện trường ra khỏi mặt đó như nhau với mọi hình: bằng điện tích chia cho $\varepsilon_0$. Di chuyển điện tích bên trong mặt, thông lượng vẫn giữ nguyên. Đưa điện tích ra ngoài mặt, thông lượng bằng không. Mặt kín dường như đếm điện tích bên trong nó và không biết gì khác về điện tích đó. Làm sao một mặt có thể biết bên trong nó có gì?

Bây giờ hãy đặt một nam châm nhỏ bên trong một hộp kín, như trong @fig:ith-opening. Từ trường của nam châm đi ra qua một số mặt và đi vào qua các mặt khác. Từ thông qua mỗi mặt phụ thuộc vào chỗ đặt nam châm và hướng của nó. Trong mô hình của hình vẽ, từ thông đi từ \qty{-1.4}{\mu Wb} ở mặt dưới đến \qty{1.0}{\mu Wb} ở mặt phải. Nhưng tổng trên sáu mặt bằng không, và nó vẫn bằng không với mọi nam châm trong mọi hộp. Chiếc điện thoại trong túi bạn có một từ kế, một cảm biến đo từ trường. Bạn có thể đưa nó qua các mặt của một hộp có nam châm bên trong, đọc từ trường trên mỗi mặt, và tự cộng từ thông.

Cả hai sự kiện đến từ một định lí. Thông lượng ra khỏi một mặt kín bằng tổng của divergence của trường trên miền bên trong mặt đó. Một điện tích là một nguồn của điện trường, nên thông lượng đếm điện tích. Một nam châm có một cực bắc và một cực nam, nhưng từ trường không có nguồn ở bất kì đâu: divergence của nó bằng không, nên từ thông ra khỏi một mặt kín bằng không. Đây là định lí divergence. Nó biến một tích phân trên một mặt thành một tích phân trên miền mà mặt đó bao kín, và nó đúng với mọi trường có các đạo hàm trơn.

Định lí Stokes làm điều tương tự cho một vòng kín. Lưu số của một trường quanh một vòng kín bằng thông lượng của rôta của trường qua một mặt bất kì có biên là vòng đó. Định lí này nối lưu số của từ trường quanh một dây dẫn với dòng điện qua dây, và lưu số của điện trường trong một vòng dây với một từ trường biến thiên. Với hai định lí, mỗi định luật của trường có hai dạng. Một dạng nói về một mặt hay một vòng có kích thước bất kì. Dạng kia nói về từng điểm. Định luật Gauss trong E1 có cả hai dạng, và chương này chỉ cho bạn cách đi từ dạng này sang dạng kia và ngược lại.

Chương 6 đã xây dựng divergence và rôta, và Chương 7 đã xây dựng thông lượng qua một mặt và lưu số quanh một vòng. Ở đây hai phần đó gặp nhau. Math 3.0 cho các chứng minh. Định lí Green trong mặt phẳng có trong math3:N2, Chương 13, còn định lí Stokes và định lí divergence trong không gian có trong math3:N2, Chương 15. Dạng mà trong đó cả hai là một định lí, cho các dạng vi phân, có trong math3:N2, Chương 16, và trong math3:G4. Ở đây mỗi định lí đến từ các hộp và các vòng mà bạn cắt thành những mảnh nhỏ. Mỗi ứng dụng của nó đến từ một trường của vật lí: một điện tích, một nam châm, một dòng điện, một dòng nước hay từ trường của Trái Đất.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định lí divergence cùng các điều kiện của nó, và kiểm tra nó trên một hình lập phương, một cái lon hay một mặt cầu;
- phát biểu định lí Stokes cùng các điều kiện của nó, và kiểm tra nó trên một đĩa, một cái bát hay một hình chữ nhật trong mặt phẳng;
- chuyển một định luật vật lí từ dạng tích phân sang dạng vi phân và ngược lại, với định luật Gauss, định luật Faraday và định luật Ampère;
- suy ra phương trình liên tục từ định lí divergence, và dùng nó cho một dòng nước, một dòng khí và một dòng điện tích;
- chỉ ra chỗ mỗi định lí không áp dụng được: tại một điện tích điểm, trong một miền có lỗ thủng, hay trên một mặt không có phía ngoài;
- tìm từ thông của từ trường Trái Đất qua một mặt cầu từ Mô hình Từ trường Thế giới, và thấy rằng nó bằng không;
- đo từ thông của một nam châm ra khỏi một hộp bằng từ kế của một chiếc điện thoại, trong bài thực hành ở cuối chương.

## Bạn đã sẵn sàng chưa?

Chương này dùng divergence và rôta của Chương 6, thông lượng và lưu số của Chương 7, và tích phân bội ba trong tọa độ cầu của Chương 4. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của chương được nêu sau câu hỏi.

::: check chk:ith-ready
1. Tìm divergence và rôta của trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. (Chương 6, divergence và rôta)
2. Tìm thông lượng của trường $\mathbf{F} = z\,\hat{\mathbf{z}}$ hướng lên qua hình vuông $0 \le x \le 1$, $0 \le y \le 1$ trong mặt phẳng $z = 2$. (Chương 7, thông lượng qua một mặt)
3. Tìm lưu số của trường $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ quanh đường tròn bán kính 2 có tâm ở gốc tọa độ, đi ngược chiều kim đồng hồ. (Chương 7, lưu số)
4. Tìm thể tích của một quả cầu bán kính $a$ dưới dạng một tích phân bội ba trong tọa độ cầu. (Chương 4, tọa độ cầu)
5. Tìm pháp tuyến đơn vị hướng ra ngoài của mặt cầu $x^2 + y^2 + z^2 = a^2$ tại điểm $(x, y, z)$. (Chương 7, pháp tuyến của một mặt)
:::

## Dự đoán

::: figure fig:ith-predict {fig=f3-08-predict width=0.8}
Bốn mặt kín. (A) Một mặt cầu nhỏ quanh một điện tích điểm $q$. (B) Một hình lập phương chứa cùng điện tích đó, lệch khỏi tâm của nó. (C) Một mặt có hình củ khoai tây ở cạnh điện tích, không chứa điện tích. (D) Một hộp bao quanh cực bắc của một thanh nam châm, với cực nam ở ngoài hộp.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:ith-predict. Hãy xếp thông lượng điện trường ra khỏi các mặt A, B và C, từ lớn nhất đến nhỏ nhất. Thông lượng ra khỏi hình lập phương có lớn hơn thông lượng ra khỏi mặt cầu không, vì hình lập phương lớn hơn và các góc của nó ở xa điện tích? Các đường sức của điện tích cắt qua củ khoai tây. Thông lượng ra khỏi nó bằng không, dương hay âm? Các đường sức rời cực bắc của nam châm trong D, và phần lớn chúng đi ra khỏi hộp. Từ thông ra khỏi D có dương không? @sec:ith-gauss-law cho câu trả lời với A, B và C, và @sec:ith-no-monopoles cho câu trả lời với D.
