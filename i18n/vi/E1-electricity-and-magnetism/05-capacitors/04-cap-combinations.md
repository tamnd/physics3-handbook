---
title: Tụ điện trong mạch điện
source: content/E1-electricity-and-magnetism/05-capacitors/04-cap-combinations.md
source_hash: "e326860f"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy lấy hai tụ điện và vài đoạn dây. Bạn có thể nối chúng theo hai cách, và một cách cho điện dung lớn hơn cách kia. Nếu đặt hai tụ cạnh nhau và nối mỗi tụ vào cùng hai điểm, ta có cách [ghép song song]{.idx key="tụ điện!ghép song song"}. Nếu nối tụ này liền sau tụ kia, và dây giữa chúng không nối với gì khác, ta có cách [ghép nối tiếp]{.idx key="tụ điện!ghép nối tiếp"} (@fig:cap-series-parallel). Trong mỗi trường hợp, có thể thay cặp tụ bằng một tụ điện, gọi là [tụ điện tương đương]{.idx key="điện dung tương đương"}: ở cùng một hiệu điện thế, nó nhận cùng một điện tích từ nguồn.

::: figure fig:cap-series-parallel {fig=e1-05-series-parallel width=1}
Bên trái: $C_1$ và $C_2$ ghép song song vào hiệu điện thế $V$. Mỗi tụ có hiệu điện thế $V$, và các điện tích cộng lại. Bên phải: $C_1$ và $C_2$ ghép nối tiếp. Các bản bên trong khung nét đứt tạo thành một vật dẫn cô lập không có điện tích tổng, nên hai tụ mang cùng điện tích $Q$, và các hiệu điện thế cộng lại. Bên dưới mỗi mạch là quy tắc tính điện dung tương đương của nó.
:::

::: derivation der:cap-parallel (Tụ điện ghép song song)
Khi ghép song song, mỗi tụ điện có hiệu điện thế $V$ của nguồn, nên $Q_1 = C_1 V$ và $Q_2 = C_2 V$. Nguồn cung cấp tổng điện tích $Q = Q_1 + Q_2 = (C_1 + C_2)V$. Vậy
$$ C_\text{eq} = C_1 + C_2 + \cdots . $$ {#eq:cap-parallel}
:::

::: lean der:cap-parallel
Lean kiểm tra phép suy ra này với một số hữu hạn tụ điện bất kì và $V \ne 0$: tổng các điện tích $C_iV$, chia cho $V$, bằng tổng các $C_i$, tức là @eq:cap-parallel. Lean cũng kiểm tra @der:cap-series với $Q \ne 0$. Với các hiệu điện thế $Q/C_i$, nghịch đảo của $Q/V$ bằng tổng các $1/C_i$, tức là @eq:cap-series.
:::

::: derivation der:cap-series (Tụ điện ghép nối tiếp)
Khi ghép nối tiếp, bản bên phải của $C_1$ và bản bên trái của $C_2$, cùng với dây dẫn giữa chúng, tạo thành một vật dẫn không nối với gì khác. Lúc đầu nó không mang điện, và điện tích được bảo toàn, nên hai bản của nó mang $-Q$ và $+Q$. Cả hai tụ điện mang cùng điện tích $Q$. Các hiệu điện thế cộng lại dọc theo đường đi: $V = V_1 + V_2 = Q/C_1 + Q/C_2$. Vậy
$$ \frac{1}{C_\text{eq}} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots . $$ {#eq:cap-series}
:::

Khi ghép song song, các điện dung cộng lại, giống như diện tích của các bản đặt cạnh nhau: $C_\text{eq}$ lớn hơn mỗi $C$. Các tụ điện ghép nối tiếp tác dụng như một khe hở lớn hơn: $C_\text{eq}$ nhỏ hơn $C$ nhỏ nhất. Khi ghép nối tiếp, tụ điện nhỏ hơn nhận hiệu điện thế lớn hơn, $V_i = Q/C_i$. Điện trở (Chương 6) tuân theo quy tắc ngược lại: chúng cộng lại khi ghép nối tiếp.

::: example ex:cap-network (Một mạng gồm ba tụ điện)
Trong @fig:cap-network, $C_1 = \qty{2.0}{µF}$ và $C_2 = \qty{4.0}{µF}$ ghép song song, và cặp này ghép nối tiếp với $C_3 = \qty{3.0}{µF}$ vào một nguồn \qty{12}{V}. Tìm điện tích và hiệu điện thế của mỗi tụ điện.

Cặp song song cho $C_{12} = \qty{6.0}{µF}$. Nối tiếp với $C_3$, $1/C_\text{eq} = 1/(\qty{6.0}{µF}) + 1/(\qty{3.0}{µF})$, nên $C_\text{eq} = \qty{2.0}{µF}$. Nguồn cung cấp $Q = C_\text{eq}V = \qty{24}{µC}$. Điện tích này có trên $C_3$ và trên cặp tụ: $V_3 = Q/C_3 = \qty{8.0}{V}$ và $V_{12} = Q/C_{12} = \qty{4.0}{V}$, và $\qty{8.0}{V} + \qty{4.0}{V} = \qty{12}{V}$. Trong cặp tụ, $Q_1 = C_1 V_{12} = \qty{8.0}{µC}$ và $Q_2 = \qty{16}{µC}$, cộng lại bằng \qty{24}{µC}.
:::

::: figure fig:cap-network {fig=e1-05-network width=1}
Mạng của @ex:cap-network, được rút gọn qua hai bước. Trước hết cặp song song $C_1$, $C_2$ trở thành $C_{12} = \qty{6.0}{µF}$. Sau đó $C_{12}$ nối tiếp với $C_3$ trở thành $C_\text{eq} = \qty{2.0}{µF}$.
:::

::: check chk:cap-combinations
1. Tìm điện dung tương đương của \qty{3.0}{µF} và \qty{6.0}{µF} khi ghép song song, và khi ghép nối tiếp.
2. Ba tụ điện giống nhau, có điện dung $C$, ghép nối tiếp. Điện dung tương đương bằng bao nhiêu?
3. Hai tụ điện \qty{1.0}{µF} và \qty{2.0}{µF} ghép nối tiếp vào \qty{9.0}{V}. Tụ nào có hiệu điện thế lớn hơn, và hiệu điện thế đó bằng bao nhiêu?
4. Vì sao hai tụ điện ghép nối tiếp mang cùng điện tích, dù chúng không bằng nhau?
:::
