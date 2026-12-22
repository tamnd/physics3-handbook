---
title: Các định lí tích phân
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/index.md
source_hash: "e53ea2b5"
translator: agent
reviewed_by: ""
---

::: figure fig:ith-opening {fig=f3-08-opening width=1}
(a) Một mô hình của một thanh nam châm nhỏ, một lưỡng cực điểm có mômen \qty{0.25}{A.m^2} nghiêng 30° so với phương thẳng đứng, nằm lệch khỏi tâm của một hộp kín có cạnh \qty{10}{cm}. Các đường sức (nét mảnh) rời cực bắc rồi quay về cực nam, và một số đường cắt qua các mặt của hộp. (b) Từ thông ra ngoài qua mỗi mặt, tính bằng micrôvêbe, tìm được bằng cách cộng từ trường trên một lưới mịn phủ mặt đó. Nó dương khi ra khỏi mặt trên và mặt phải (màu nhấn), gần bằng không qua mặt trước và mặt sau, và âm qua mặt dưới và mặt trái, nơi từ trường đi vào. Sáu con số cộng lại bằng không.
:::

Hãy đặt một điện tích bên trong một mặt kín có hình dạng bất kì: một mặt cầu, một hình lập phương hay một củ khoai tây. Thông lượng điện trường ra khỏi mặt đó bằng điện tích chia cho $\varepsilon_0$, dù điện tích nằm ở đâu bên trong. Đưa điện tích ra ngoài, thông lượng bằng không. Làm sao một mặt có thể biết bên trong nó có gì?

Bây giờ hãy đặt một nam châm nhỏ bên trong một hộp kín, như trong @fig:ith-opening. Từ thông qua mỗi mặt phụ thuộc vào chỗ đặt nam châm và hướng của nó. Trong mô hình của hình vẽ, nó đi từ \qty{-1.4}{\mu Wb} ở mặt dưới đến \qty{1.0}{\mu Wb} ở mặt phải. Nhưng tổng trên sáu mặt bằng không, với mọi nam châm trong mọi hộp. Bạn có thể kiểm tra điều này bằng từ kế của điện thoại, một cảm biến đo từ trường.

Cả hai sự kiện đến từ định lí divergence: thông lượng ra khỏi một mặt kín bằng tích phân của divergence trên miền bên trong, với mọi trường có các đạo hàm trơn. Một điện tích là một nguồn của điện trường, nên thông lượng đếm điện tích. Từ trường không có nguồn ở bất kì đâu, kể cả gần các cực của nam châm, nên divergence của nó và từ thông của nó ra khỏi một mặt kín đều bằng không.

Định lí Stokes làm điều tương tự cho một vòng kín. Lưu số của một trường quanh một vòng kín bằng thông lượng của rôta của trường qua một mặt bất kì có biên là vòng đó. Định lí này nối lưu số của từ trường quanh một dây dẫn với dòng điện, và lưu số của điện trường trong một vòng dây với một từ trường biến thiên. Vậy mỗi định luật của trường có một dạng tích phân, cho một mặt hay một vòng có kích thước bất kì, và một dạng vi phân, tại từng điểm. Chương này chỉ cho bạn cách đi từ dạng này sang dạng kia.

Chương 6 và Chương 7 đã xây dựng divergence, rôta, thông lượng và lưu số; ở đây chúng gặp nhau. Math 3.0 cho các chứng minh. Định lí Green có trong math3:N2, Chương 13, các định lí trong không gian ở Chương 15, và định lí chung cho các dạng vi phân ở Chương 16 và trong math3:G4. Ở đây các định lí đến từ các hộp và các vòng cắt thành mảnh nhỏ. Các ứng dụng đến từ vật lí: điện tích, nam châm, dòng điện, dòng nước và từ trường Trái Đất.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định lí divergence và định lí Stokes cùng các điều kiện, và kiểm tra chúng trên hình lập phương, cái lon, mặt cầu, đĩa, cái bát hay hình chữ nhật;
- chuyển các định luật Gauss, Faraday và Ampère từ dạng tích phân sang dạng vi phân và ngược lại;
- suy ra phương trình liên tục, và dùng nó cho một dòng nước, một dòng khí và một dòng điện tích;
- chỉ ra chỗ mỗi định lí không áp dụng được: tại một điện tích điểm, trong một miền có lỗ thủng, hay trên một mặt không có phía ngoài;
- tìm ra từ Mô hình Từ trường Thế giới rằng từ thông của từ trường Trái Đất qua một mặt cầu bằng không;
- đo từ thông của một nam châm ra khỏi một hộp bằng một chiếc điện thoại, trong bài thực hành ở cuối chương.

## Bạn đã sẵn sàng chưa?

Chương này dùng divergence và rôta (Chương 6), thông lượng và lưu số (Chương 7) và tích phân bội ba trong tọa độ cầu (Chương 4). Nếu bạn trả lời sai một câu hỏi, hãy đọc phần được nêu sau câu hỏi đó.

::: check chk:ith-ready
1. Tìm divergence và rôta của trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. (Chương 6, divergence và rôta)
2. Tìm thông lượng của trường $\mathbf{F} = z\,\hat{\mathbf{z}}$ hướng lên qua hình vuông $0 \le x \le 1$, $0 \le y \le 1$ trong mặt phẳng $z = 2$. (Chương 7, thông lượng qua một mặt)
3. Tìm lưu số của trường $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ quanh đường tròn bán kính 2 có tâm ở gốc tọa độ, đi ngược chiều kim đồng hồ. (Chương 7, lưu số)
4. Tìm thể tích của một quả cầu bán kính $a$ dưới dạng một tích phân bội ba trong tọa độ cầu. (Chương 4, tọa độ cầu)
5. Tìm pháp tuyến đơn vị hướng ra ngoài của mặt cầu $x^2 + y^2 + z^2 = a^2$ tại điểm $(x, y, z)$. (Chương 7, pháp tuyến của một mặt)
:::

## Dự đoán

::: figure fig:ith-predict {fig=f3-08-predict width=0.8}
Bốn mặt kín. (A) Một mặt cầu nhỏ quanh một điện tích điểm $q$. (B) Một hình lập phương chứa cùng điện tích đó, lệch khỏi tâm của nó. (C) Một mặt hình củ khoai tây ở cạnh điện tích, không bao quanh nó. (D) Một hộp bao quanh cực bắc của một thanh nam châm, với cực nam ở ngoài hộp.
:::

Trước khi đọc tiếp, hãy trả lời các câu hỏi này về @fig:ith-predict. Hãy xếp thông lượng điện trường ra khỏi A, B và C, từ lớn nhất đến nhỏ nhất. Thông lượng ra khỏi hình lập phương có lớn hơn không, vì các góc của nó ở xa điện tích? Các đường sức của điện tích cắt qua củ khoai tây: thông lượng ra khỏi nó bằng không, dương hay âm? Phần lớn các đường sức từ cực bắc trong D đi ra khỏi hộp: từ thông ra khỏi D có dương không? @sec:ith-gauss-law cho câu trả lời với A, B và C, và @sec:ith-no-monopoles cho câu trả lời với D.
