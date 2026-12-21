---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/04-potential/summary.md
source_hash: "52c7f24b"
translator: agent
reviewed_by: ""
---

- Công mà lực điện của các điện tích đứng yên thực hiện lên một điện tích chỉ phụ thuộc vào điểm đầu và điểm cuối của đường đi, không phụ thuộc vào đường đi ở giữa. Trên mọi vòng kín, công đó bằng không: $\oint \mathbf{E}\cdot\mathrm{d}\mathbf{l} = 0$, hay $\nabla\times\mathbf{E} = \mathbf{0}$. Lực tĩnh điện là lực thế.
- Vì vậy hai điện tích có một thế năng điện, $U = kq_1q_2/r$, bằng không khi chúng ở rất xa nhau. Nó dương với hai điện tích cùng dấu, vốn đẩy nhau ra xa, và âm với hai điện tích trái dấu, vốn kéo nhau lại gần.
- Điện thế là thế năng trên một đơn vị điện tích, $V = U/q_0$, một tính chất của vị trí. Đơn vị của nó là vôn, $\qty{1}{V} = \qty{1}{J/C}$. Giữa hai điểm, $V_B - V_A = -\int_A^B \mathbf{E}\cdot\mathrm{d}\mathbf{l}$, và một điện tích $q$ đi từ $A$ tới $B$ có thế năng thay đổi một lượng $\Delta U = q(V_B - V_A)$.
- Khi chỉ có lực điện, $K + qV$ không đổi. Một điện tích $e$ đi qua hiệu điện thế $\qty{1}{V}$ nhận được một electronvôn, $\qty{1}{eV} = \qty{1.602176634e-19}{J}$, một giá trị chính xác.
- Một điện tích điểm có $V = kq/r$. Điện thế của nhiều điện tích cộng lại như những con số, không như các vectơ. Một lưỡng cực ở xa có $V \approx kp\cos\theta/r^2$.
- Trong không khí, một quả cầu kim loại bán kính $R$, ở xa các điện tích khác, giữ được nhiều nhất $V_\mathrm{max} = E_\mathrm{b}R$: khoảng $\qty{3e4}{V}$ với một khớp ngón tay, $\qty{450}{kV}$ với một máy phát Van de Graaff ở trường học. Một cơn giông giữ khoảng $\qty{100}{MV}$, và một tia sét giải phóng khoảng $\qty{2e9}{J}$.
- Một mặt đẳng thế là một mặt có cùng một điện thế. Điện trường vuông góc với nó và hướng về phía điện thế thấp hơn: $\mathbf{E} = -\nabla V$. Ở chỗ các mặt đẳng thế nằm sít nhau, điện trường mạnh.
- Giữa hai bản phẳng song song rộng, ở xa các mép của chúng, điện trường đều và $E = \Delta V/d$. Đó là lí do điện trường thường được cho theo vôn trên mét.
- Với một vật có điện tích phân bố, $V = k\int\mathrm{d}q/r$. Trên trục của một vòng, $V = kQ/\sqrt{z^2 + R^2}$, và trên trục của một đĩa, $V = (\sigma/2\varepsilon_0)\left(\sqrt{z^2 + R^2} - z\right)$. Điện trường dọc theo trục bằng trừ độ dốc.
- Một vỏ cầu có $V = kQ/R$ ở mọi điểm bên trong, nơi điện trường bằng không. Một quả cầu tích điện đều có $3kQ/2R$ ở tâm. Quanh một đường dài, $V_a - V_b = 2k\lambda\ln(b/a)$, và không thể đặt gốc điện thế ở rất xa. Trong một mặt phẳng chứa một thanh, các mặt đẳng thế của thanh là những elip.
- Một hệ điện tích điểm có năng lượng $U = \sum_\text{các cặp} kq_iq_j/r_{ij} = \tfrac12\sum_i q_iV_i$, với $V_i$ là điện thế tại $q_i$ do tất cả các điện tích khác gây ra. Một vỏ cầu tích điện có $kQ^2/2R = \tfrac12 QV$, và một quả cầu tích điện đều có $\tfrac35 kQ^2/R$.
- Cùng năng lượng đó có thể được tính trong điện trường, với mật độ năng lượng $u_E = \varepsilon_0E^2/2$. Năng lượng của một tia sét đã được tích trữ trong điện trường của đám mây.
- Với $\mathbf{E} = -\nabla V$, định luật Gauss trở thành phương trình Poisson, $\nabla^2 V = -\rho/\varepsilon_0$. Nơi không có điện tích, nó là phương trình Laplace, $\nabla^2 V = 0$.
- Trên một lưới vuông, phương trình Laplace nói rằng điện thế tại mỗi nút là trung bình của bốn điểm lân cận. Vậy trong khoảng không, $V$ không có cực đại hay cực tiểu, một điện tích không thể nằm yên ở đó ở cân bằng bền (định lí Earnshaw), và các giá trị trên biên của một vùng xác định $V$ bên trong.
- Phương pháp hồi phục giải phương trình Laplace: thay mỗi giá trị tự do bằng trung bình của các điểm lân cận, hết lượt quét này tới lượt quét khác. Hồi phục quá mức, $V_\text{new} = V_\text{old} + \omega(\bar V - V_\text{old})$ với $1 < \omega < 2$, giảm số lượt quét: trên một lưới $39 \times 39$ nút tự do, 90 lượt với $\omega = 1{,}854$ thay cho 1269 lượt với $\omega = 1$.
- Điện trường mạnh nhất ở các mũi nhọn của một vật dẫn. Ở đó không khí bị đánh thủng ở một điện áp thấp và phát sáng trong một phóng điện vầng quang, làm điện tích rò đi.
- Trong một lớp nước muối mỏng có độ sâu như nhau ở mọi chỗ, điện thế cũng tuân theo phương trình Laplace. Một pin 9 V và một đồng hồ vạn năng vẽ được bản đồ của nó. Khi đã đổi thang để loại bỏ độ sụt áp tại các điện cực, các số đọc có thể được so sánh với bản đồ tính được, bản đồ này cho khoảng \qty{0.75}{V/cm} ở tâm khay.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W$ | công của lực điện tác dụng lên một điện tích | @sec:pot-work |
| $U$ | thế năng điện của một hệ điện tích | @sec:pot-work |
| $V$ | điện thế | @sec:pot-potential |
| $\Delta V$ | hiệu điện thế, hay điện áp, giữa hai điểm | @sec:pot-potential |
| $E_\mathrm{b}$ | điện trường đánh thủng của không khí | @sec:pot-potential |
| $\nabla V$ | gradient của điện thế | @sec:pot-equipotentials |
| $u_E$ | mật độ năng lượng điện trường | @sec:pot-energy |
| $\nabla^2 V$ | toán tử Laplace của điện thế | @sec:pot-laplace |
| $\omega$ | hệ số hồi phục quá mức | @sec:pot-laplace |
