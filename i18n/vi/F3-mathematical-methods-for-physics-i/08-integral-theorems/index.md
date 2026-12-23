---
title: Các định lí tích phân
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/index.md
source_hash: "8083ac74"
translator: agent
reviewed_by: ""
---

::: figure fig:ith-opening {fig=f3-08-opening width=1}
(a) Mô hình một thanh nam châm nhỏ đặt lệch tâm trong một hộp kín cạnh \qty{10}{cm}: một lưỡng cực điểm có mômen \qty{0.25}{A.m^2}, nghiêng 30° so với phương thẳng đứng. Các đường sức (nét mảnh) rời cực bắc rồi quay về cực nam, và một số đường cắt qua các mặt của hộp. (b) Từ thông ra ngoài qua mỗi mặt, tính bằng micrôvêbe, tìm được bằng cách cộng từ trường trên một lưới mịn phủ mặt đó. Từ thông dương ở mặt trên và mặt phải (màu nhấn), gần bằng không ở mặt trước và mặt sau, và âm ở mặt dưới và mặt trái, nơi từ trường đi vào. Sáu con số cộng lại bằng không.
:::

Hãy đặt một điện tích bên trong một mặt kín có hình dạng bất kì: một mặt cầu, một hình lập phương hay một củ khoai tây. Thông lượng điện trường ra khỏi mặt đó bằng điện tích chia cho $\varepsilon_0$, dù bạn đặt điện tích ở chỗ nào bên trong. Đưa điện tích ra ngoài thì thông lượng bằng không. Làm sao một cái mặt lại biết được bên trong có gì?

Bây giờ hãy đặt một nam châm nhỏ bên trong một hộp kín, như trong @fig:ith-opening. Từ thông qua mỗi mặt phụ thuộc vào vị trí và hướng của nam châm. Trong mô hình của hình vẽ, các giá trị nằm từ \qty{-1.4}{\mu Wb} ở mặt dưới đến \qty{1.0}{\mu Wb} ở mặt phải. Nhưng sáu con số cộng lại bằng không, với mọi nam châm trong mọi hộp. Bạn có thể tự kiểm tra điều này bằng điện thoại, vì trong máy có cảm biến đo từ trường.

Cả hai điều trên đều là hệ quả của định lí divergence. Với mọi trường có các đạo hàm trơn, thông lượng ra khỏi một mặt kín bằng tích phân của divergence trên miền bên trong. Điện tích là nguồn của điện trường, nên thông lượng đếm điện tích. Từ trường thì không có nguồn ở bất kì đâu, kể cả gần các cực của nam châm. Vì thế divergence của từ trường bằng không, và từ thông ra khỏi một mặt kín cũng bằng không.

Định lí Stokes làm điều tương tự cho một vòng kín. Lưu số của một trường quanh một vòng kín bằng thông lượng của rôta qua một mặt bất kì có biên là vòng đó. Nhờ vậy, từ trường quanh một dây dẫn gắn với dòng điện, còn điện trường trong một vòng dây gắn với một từ trường biến thiên.

Vậy mỗi định luật của trường có hai dạng. Dạng tích phân nói về một mặt hay một vòng có kích thước bất kì, dạng vi phân nói về từng điểm. Bạn cần cả hai: một dụng cụ đo trên một mặt hay quanh một vòng, còn một phương trình trường thì đúng tại từng điểm. Chương này chỉ cho bạn cách đi từ dạng này sang dạng kia.

Chương 6 và Chương 7 đã xây dựng divergence, rôta, thông lượng và lưu số; ở đây chúng gặp nhau. Ta tìm ra các định lí bằng cách cắt miền và mặt thành nhiều mảnh nhỏ, rồi áp dụng chúng cho điện tích, nam châm, dòng điện, dòng nước và từ trường Trái Đất. Phần chứng minh có trong Math 3.0. Định lí Green ở math3:N2, Chương 13, và các định lí trong không gian ở Chương 15. Định lí chung cho các dạng vi phân ở Chương 16 và ở math3:G4.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định lí divergence và định lí Stokes cùng các điều kiện, và kiểm tra chúng trên hình lập phương, cái lon, mặt cầu, cái đĩa, cái bát hay hình chữ nhật;
- chuyển các định luật Gauss, Faraday và Ampère từ dạng tích phân sang dạng vi phân và ngược lại;
- suy ra phương trình liên tục, và dùng nó cho một dòng nước, một dòng khí và một dòng điện tích;
- chỉ ra chỗ mỗi định lí không áp dụng được: tại một điện tích điểm, trong một miền có lỗ, hay trên một mặt không có phía ngoài;
- dùng Mô hình Từ trường Thế giới để thấy rằng từ thông của Trái Đất qua một mặt cầu bằng không;
- dùng điện thoại đo từ thông của một nam châm ra khỏi một cái hộp, trong bài thực hành ở cuối chương.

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
Bốn mặt kín. (A) Một mặt cầu nhỏ quanh một điện tích điểm $q$. (B) Một hình lập phương chứa cùng điện tích đó, đặt lệch tâm. (C) Một mặt hình củ khoai tây ở cạnh điện tích, không bao quanh nó. (D) Một hộp bao quanh cực bắc của một thanh nam châm, còn cực nam ở ngoài hộp.
:::

Trước khi đọc tiếp, hãy trả lời các câu hỏi này về @fig:ith-predict. Hãy xếp thông lượng điện trường ra khỏi A, B và C theo thứ tự từ lớn nhất đến nhỏ nhất. Các góc của hình lập phương ở xa điện tích: điều đó có ảnh hưởng gì không? Tiếp theo, hãy xét củ khoai tây, có các đường sức của điện tích xuyên qua, và cho biết thông lượng ra khỏi nó bằng không, dương hay âm. Ở D, phần lớn đường sức từ cực bắc đi ra khỏi hộp, vậy từ thông ra khỏi D có dương không? Bạn sẽ tìm thấy câu trả lời cho A, B và C ở @sec:ith-gauss-law, và cho D ở @sec:ith-no-monopoles.
