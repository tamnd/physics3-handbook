---
title: Các phương trình Maxwell
source: content/E1-electricity-and-magnetism/12-maxwell-equations/index.md
source_hash: "8010abfb"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:mxw-opening {fig=e1-12-opening width=1}
Một tụ điện có bản tròn trong khi một dòng điện $I$ nạp cho nó. Một vòng $C$ bao quanh dây dẫn. Hai mặt có $C$ làm bờ. $S_1$ là một đĩa phẳng, và dây đi xuyên qua nó. $S_2$ là một cái túi đi vào khe giữa hai bản, và không có dây nào đi qua nó. Định luật Ampère cho từ trường trên $C$ từ dòng điện qua một mặt có bờ $C$: qua $S_1$ dòng điện là $I$, qua $S_2$ nó bằng không.
:::

Hãy nối một tụ điện với pin. Trong khi tụ nạp, có dòng điện $I$ chạy trong dây, dù không có điện tích nào đi qua khe giữa hai bản. Đặt một vòng $C$ quanh dây, như trong @fig:mxw-opening. Định luật Ampère của Chương 8 nói rằng lưu số của từ trường quanh $C$ bằng $\mu_0$ nhân với dòng điện qua một mặt có bờ là $C$. Định luật không nói mặt nào, vì khi dòng điện không đổi, mặt nào cũng cho cùng một dòng điện. Nhưng ở đây hai mặt cho hai đáp số. Đĩa phẳng $S_1$ bị dây cắt qua, và dòng điện qua nó là $I$. Túi $S_2$ đi qua giữa hai bản, nơi không có điện tích nào chạy, và dòng điện qua nó bằng không. Từ trường trên $C$ không thể bằng cả hai.

Vậy định luật Ampère sai khi tụ điện đang nạp: nó còn thiếu một thứ gì đó. Hãy nhìn vào khe: ở đó không có điện tích nào chuyển động, nhưng điện trường tăng dần khi hai bản tích thêm điện. Vào những năm 1860, Maxwell nhận ra rằng điện trường biến thiên cũng phải sinh ra từ trường, giống như dòng điện. Với nguồn mới này của từ trường, các định luật của điện trường và từ trường ở Chương 1 đến 11 trở thành bốn phương trình, các phương trình Maxwell. Chúng đúng cho mọi trường trong chân không và, với hai trường mới, trong vật chất. Ở chương sau, chúng tiên đoán các sóng truyền với tốc độ ánh sáng.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng tỏ rằng định luật Ampère mâu thuẫn với sự bảo toàn điện tích ở một tụ điện đang nạp, và sửa nó bằng dòng điện dịch $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$;
- tính dòng điện dịch và từ trường giữa hai bản của một tụ điện đang nạp, và ước lượng độ lớn của dòng điện dịch trong một kim loại;
- viết bốn phương trình Maxwell ở dạng tích phân và dạng vi phân, cùng với lực Lorentz, và nêu một thí nghiệm kiểm tra mỗi phương trình;
- suy ra sự bảo toàn điện tích ở dạng $\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0$ từ các phương trình, và giải thích vì sao bốn phương trình không độc lập với nhau.
- viết các phương trình trong vật chất với các trường $\mathbf{D}$ và $\mathbf{H}$, tìm điện tích liên kết và dòng điện phân cực, và tìm thời gian để một vật liệu dẫn điện kém mất điện tích của nó;
- giải thích cách Weber và Kohlrausch tìm ra $1/\sqrt{\mu_0\varepsilon_0}$ từ một điện tích được đo bằng hai đơn vị, phân tích năm lần đo của họ, và tìm tốc độ ánh sáng cùng với độ bất định của nó từ hai bài thực hành của tập này.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Gauss của Chương 3, điện trường của một tụ điện của Chương 5 và sự bảo toàn điện tích của Chương 1. Nó cũng dùng định luật Ampère của Chương 8, định luật Faraday của Chương 10, và các định lí Stokes và Gauss của Math 3.0. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:mxw-ready
1. Một mặt kín chứa điện tích $Q = \qty{2.0}{nC}$. Thông lượng của $\mathbf{E}$ ra khỏi nó bằng bao nhiêu? (Chương 3, @law:gau-gauss)
2. Hai bản có diện tích $A = \qty{0.010}{m^2}$ mang $+Q$ và $-Q$ với $Q = \qty{1.0}{nC}$. Điện trường giữa hai bản, ở xa các mép, bằng bao nhiêu? (Chương 5, @eq:cap-plates)
3. Một dây dẫn thẳng dài mang dòng điện \qty{2.0}{A}. Từ trường cách nó \qty{5.0}{cm} bằng bao nhiêu? (Chương 8, định luật Ampère)
4. Từ thông qua một vòng dây giảm từ \qty{3.0}{mWb} về không trong \qty{0.10}{s}. Suất điện động trung bình quanh vòng bằng bao nhiêu? (Chương 10, định luật Faraday)
5. Tính divergence của $\mathbf{F} = (x, y, 0)$ và rôta của $\mathbf{G} = (-y, x, 0)$. (math3:N2, Chương 15)
:::

## Dự đoán

@fig:mxw-predict cho thấy một tụ điện có bản tròn bán kính $R$ trong khi một dòng điện không đổi $I$ nạp cho nó. Một từ kế nhỏ có thể đặt ở ba chỗ. $P_1$ ở giữa hai bản, cách trục một khoảng $R/2$. $P_2$ ở trong mặt phẳng của khe, cách trục một khoảng $2R$, và $P_3$ ở cạnh dây, cũng cách dây $2R$.

::: figure fig:mxw-predict {fig=e1-12-predict width=0.8}
Một tụ điện có bản tròn bán kính $R$ được nạp bởi một dòng điện $I$ trong một dây thẳng dài. $P_1$ ở giữa hai bản, cách trục một khoảng $R/2$. $P_2$ ở trong mặt phẳng của khe, cách trục $2R$. $P_3$ ở cạnh dây, cách dây $2R$.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Đặt ở $P_1$, nơi xung quanh không có điện tích nào chạy, từ kế có đo được từ trường không? Từ trường ở $P_2$ lớn hơn, nhỏ hơn hay bằng từ trường ở $P_3$? @sec:mxw-displacement trả lời cả hai câu hỏi.
