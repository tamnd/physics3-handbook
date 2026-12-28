---
title: Lời giải
source: content/M3-analytical-mechanics/06-small-oscillations/solutions.md
source_hash: "061e0ae6"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sml-ready
1. $\cos\theta \approx 1 - \theta^2/2$, và $1/x \approx 1 - (x - 1) + (x - 1)^2$.
2. $K = \tfrac12 ml^2\dot\theta^2$ và $U = mgl(1 - \cos\theta)$, với $\omega = \sqrt{g/l}$.
3. Ma trận có các hàng $(2, 1)$ và $(1, 4)$.
4. Định thức là $(2 - \lambda)(2 - 2\lambda) - 1 = 2\lambda^2 - 6\lambda + 3$. Các nghiệm của nó là $\lambda = (3 \mp \sqrt3)/2$, tức 0,634 và 2,366.
5. $\sqrt{k/m}$ và $\sqrt{3k/m}$.
:::

::: answer chk:sml-linearize
1. Tại vị trí cân bằng, mọi đạo hàm bậc nhất của $U$ đều bằng không, và động năng không có số hạng bậc nhất, vì nó là tổng của các tích của hai tốc độ biến thiên.
2. $\mathsf{M} = ml^2/3$ và $\mathsf{K} = mgl/2$, từ $K = \tfrac12(ml^2/3)\dot\theta^2$ và $U = \tfrac12 mgl(1 - \cos\theta)$. Vậy $\omega = \sqrt{3g/(2l)}$.
3. Không. Ma trận $\mathsf{K}$ có các hàng $(2, 3)$ và $(3, 2)$. Dọc theo $x = -y$, năng lượng là $U = x^2 - 3x^2 + x^2 = -x^2$, nên $U$ giảm theo hướng đó, và vị trí cân bằng là một điểm yên ngựa.
4. $U''(0) = 0$, nên $\mathsf{K} = 0$. Phép gần đúng không cho lực nào cả, và cho chuyển động với tốc độ không đổi. Chuyển động thật là một dao động, nhưng lực hồi phục của nó là bậc ba theo $x$, và phép gần đúng bỏ mọi số hạng bậc cao hơn hai.
:::

::: answer chk:sml-modes
1. Với $\omega^2 = (2 - \sqrt2)\,g/l$, hàng thứ nhất của @eq:sml-mode cho $(3 - 2 + \sqrt2)\,a_1 - a_2 = 0$. Vậy dạng mode là $(1, 1 + \sqrt2) = (1, 2{,}414)$: quả lắc dưới dời xa gấp 2,4 lần quả lắc trên, theo cùng chiều.
2. $\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{a} = \omega^2\,\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a} = (\qty{9}{s^-2})(\qty{2}{kg.m^2}) = \qty{18}{J}$.
3. Khối lượng rút gọn tiến tới $m_1$, nên $\omega_2^2 \to g/l + k/m_1$. Dạng $(m_2, -m_1)$ tiến tới $(1, 0)$: quả lắc nặng đứng yên, còn quả lắc nhẹ dao động trên sợi dây của nó và trên một lò xo gắn cố định vào quả lắc nặng.
4. $\omega_1 \le \sqrt{0{,}80}\sqrt{g/l} = 0{,}894\sqrt{g/l}$. Thương là trung bình có trọng số của $\omega_1^2$ và $\omega_2^2$, nên nó cũng cho $\omega_2 \ge 0{,}894\sqrt{g/l}$.
:::

::: answer chk:sml-normal-coordinates
1. Trạng thái ban đầu $(0{,}040, 0{,}040)$, tính bằng mét, có dạng của mode thứ nhất. Vậy $\zeta_1 = (m_1 + m_2)(0{,}040)/\sqrt{0{,}50} = \qty{0.0283}{m.kg^{1/2}}$, và $\zeta_2 = (m_1m_2 - m_2m_1)(0{,}040)/\sqrt{0{,}030} = 0$.
2. Đạo hàm theo thời gian của nó là $\dot\zeta_\alpha(\ddot\zeta_\alpha + \omega_\alpha^2\zeta_\alpha) = 0$.
3. Trạng thái ban đầu trực giao với dạng thứ hai, với trọng số $\mathsf{M}$, cả về độ lệch lẫn về tốc độ biến thiên. Mode thứ hai không bao giờ được kích thích, và hệ chỉ chuyển động theo các mode còn lại.
4. Quả lắc nhẹ. Nó xuất phát từ không, nên hai hàm cosin của nó triệt tiêu nhau tại $t = 0$, và nó dừng lại ở mỗi nhịp phách. Với độ kéo \qty{4.0}{cm}, $x_1 = \qty{2.4}{cm}\,(\cos\omega_1 t - \cos\omega_2 t)$, trong khi $x_2 = \qty{2.4}{cm}\,\cos\omega_1 t + \qty{1.6}{cm}\,\cos\omega_2 t$ không bao giờ dao động với biên độ nhỏ hơn \qty{0.8}{cm}.
:::

::: answer chk:sml-molecule
1. $3 \times 3 - 5 = 4$.
2. Ma trận $\mathsf{K}$ bằng $\kappa/l^2$ nhân với ma trận cố định $\mathbf{v}\mathbf{v}^\mathsf{T}$. Thay đổi $\kappa$ làm co giãn toàn bộ $\mathsf{K}$, và do đó mọi giá trị của $\omega^2$, nhưng không làm thay đổi các dạng mode. Dạng của dao động uốn được xác định bởi tính trực giao của nó với hai mode không.
3. Có. Cacbon và ôxi dùng chung electron không đều nhau, nên mỗi nguyên tử mang một điện tích, và dao động co giãn đưa điện tích dọc theo liên kết.
4. Không. Phép phản xạ gương của phân tử gấp khúc đổi chỗ hai nguyên tử ở hai đầu, nhưng giữ nguyên đường thẳng nối đỉnh góc với trung điểm của hai đầu. Lưỡng cực dọc theo đường đó không đổi qua phép phản xạ, nên nó có thể thay đổi trong dao động co giãn.
:::

## Bài tập

::: answer exr:sml-lj
(a) $K = 72\,U_0/a^2$. (b) $U'''(a) = -1512\,U_0/a^3$. (c) Khi $|s| < a/700$.
:::

::: solution exr:sml-lj
(a) $U' = U_0\left[-12a^{12}/r^{13} + 12a^6/r^7\right]$ bằng không tại $r = a$. Khi đó $U'' = U_0\left[156a^{12}/r^{14} - 84a^6/r^8\right]$, bằng $72\,U_0/a^2$ tại $r = a$. (b) $U''' = U_0\left[-2184a^{12}/r^{15} + 672a^6/r^9\right]$, bằng $-1512\,U_0/a^3$ tại $r = a$. Số hạng bậc ba $\tfrac16U'''(a)\,s^3$ nhỏ hơn không khi cặp nguyên tử bị kéo giãn, $s > 0$, và lớn hơn không khi bị nén. Vậy $U$ tăng chậm hơn khi cặp nguyên tử bị kéo giãn, và lực kéo về yếu hơn. (c) Tỉ số giữa số hạng bậc ba và số hạng bậc hai là $\tfrac16U'''s^3/(\tfrac12Ks^2) = U'''s/(3K) = -7s/a$. Nó nhỏ hơn một phần trăm khi $|s| < a/700$.
:::

::: answer exr:sml-third-set
(a) $\mathsf{M} = ml^2$ nhân với ma trận có các hàng $(5, 2)$ và $(2, 1)$, và $\mathsf{K} = mgl$ nhân với ma trận có các hàng $(3, 1)$ và $(1, 1)$. Cả hai ma trận đều liên kết hai tọa độ. (b) $\omega^2 = (2 \mp \sqrt2)\,g/l$. (c) $\phi/\theta_1 = \sqrt2 - 1 = 0{,}414$.
:::

::: solution exr:sml-third-set
(a) Thế $\dot\theta_2 = \dot\theta_1 + \dot\phi$ vào $K = \tfrac12 ml^2(2\dot\theta_1^2 + \dot\theta_2^2 + 2\dot\theta_1\dot\theta_2)$, động năng ở vị trí cân bằng. Kết quả là $\tfrac12 ml^2(5\dot\theta_1^2 + 4\dot\theta_1\dot\phi + \dot\phi^2)$. Thế $\theta_2 = \theta_1 + \phi$ vào $U = mgl(\theta_1^2 + \tfrac12\theta_2^2)$. Kết quả là $mgl(\tfrac32\theta_1^2 + \theta_1\phi + \tfrac12\phi^2)$. Cả hai đều có số hạng chéo, nên cả hai ma trận đều liên kết. (b) Với $\beta = \omega^2 l/g$, định thức là $(3 - 5\beta)(1 - \beta) - (1 - 2\beta)^2 = \beta^2 - 4\beta + 2$, có các nghiệm $2 \mp \sqrt2$, như trước. (c) Hàng thứ nhất cho $(3 - 5\beta)\,\theta_1 + (1 - 2\beta)\,\phi = 0$. Với $\beta = 2 - \sqrt2$, phương trình này là $0{,}0711\,\theta_1 - 0{,}1716\,\phi = 0$, nên $\phi/\theta_1 = 0{,}414$. Kết quả này khớp với $\theta_2/\theta_1 = \sqrt2$ theo các góc của các thanh.
:::

::: answer exr:sml-pendulums-det
(b) $\omega^2 = g/l + k/\mu$.
:::

::: solution exr:sml-pendulums-det
$\mathsf{M}$ có $m_1$ và $m_2$ trên đường chéo, và $\mathsf{K}$ có các hàng $(m_1g/l + k, -k)$ và $(-k, m_2g/l + k)$. Đặt $u = g/l - \omega^2$. Khi đó định thức là $(m_1u + k)(m_2u + k) - k^2 = u\left[m_1m_2u + k(m_1 + m_2)\right]$. (a) Nó bằng không khi $u = 0$, tức $\omega^2 = g/l$, với mọi khối lượng và mọi $k$. (b) Nghiệm kia là $u = -k(m_1 + m_2)/(m_1m_2) = -k/\mu$, nên $\omega^2 = g/l + k/\mu$, như trong @eq:sml-pendulums.
:::

::: answer exr:sml-unequal-lengths
(a) \qty{4.67}{rad/s} và \qty{6.51}{rad/s}. (b) $x_2/x_1 = 0{,}784$ và $-1{,}275$. (c) $1 + 0{,}784 \times (-1{,}275) = 0{,}000$.
:::

::: solution exr:sml-unequal-lengths
(a) Với $g/l_1 = \qty{19.62}{s^-2}$, $g/l_2 = \qty{24.525}{s^-2}$ và $k/m = \qty{10}{s^-2}$, ma trận $\mathsf{M}^{-1}\mathsf{K}$ có các hàng $(29{,}62, -10)$ và $(-10, 34{,}525)$, tính bằng $\mathrm{s^{-2}}$. Các giá trị riêng của nó là $32{,}07 \mp \sqrt{2{,}4525^2 + 100} = 32{,}07 \mp 10{,}30$, tức 21,78 và \qty{42.37}{s^-2}. Vậy $\omega = \qty{4.67}{rad/s}$ và \qty{6.51}{rad/s}. (b) Hàng thứ nhất cho $x_2/x_1 = (29{,}62 - \omega^2)/10$, bằng 0,784 và $-1{,}275$. (c) Các khối lượng bằng nhau, nên tích có trọng số bằng $m$ nhân với tích thường, và $1 + 0{,}784 \times (-1{,}275) = 0{,}000$. Một con lắc đứng riêng dao động với \qty{4.43}{rad/s} trên sợi dây dài và với \qty{4.95}{rad/s} trên sợi dây ngắn. Nếu hai quả lắc dao động cùng pha, lò xo sẽ luôn chùng, và mỗi quả lắc sẽ giữ tần số riêng của nó, nên hai quả lắc sẽ dần lệch khỏi nhau.
:::

::: answer exr:sml-bounds
(a) $\omega_1 \le 0{,}775\sqrt{g/l}$. (b) $\omega_1 \le 1{,}000\sqrt{g/l}$. (c) $\omega_2 \ge 1{,}732\sqrt{g/l}$.
:::

::: solution exr:sml-bounds
Theo các độ lệch, $\mathsf{K} = (mg/l)$ nhân với ma trận có các hàng $(3, -1)$ và $(-1, 1)$, và $\mathsf{M} = m\mathsf{I}$. (a) Với $(1, 2)$, tử số là $3 - 4 + 4 = 3$ và mẫu số là 5, nên $\omega_1^2 \le 0{,}6\,g/l$, và $\omega_1 \le 0{,}775\sqrt{g/l}$. Giá trị đúng là $0{,}765\sqrt{g/l}$, nên cận này cao hơn \qty{1.2}{\%}. (b) Với $(1, 1)$, tử số là $3 - 2 + 1 = 2$ và mẫu số là 2, nên $\omega_1 \le \sqrt{g/l}$, một cận kém hơn: thanh dưới dựng thẳng đứng thì xa dạng thật hơn. (c) Thương không bao giờ vượt quá $\omega^2$ lớn nhất, nên $\omega_2^2 \ge 3g/l$, và $\omega_2 \ge 1{,}732\sqrt{g/l}$. Giá trị đúng là $1{,}848\sqrt{g/l}$.
:::

::: answer exr:sml-least
Thương là trung bình có trọng số của các giá trị $\omega_\alpha^2$, nên giá trị nhỏ nhất của nó là $\omega_1^2$ và giá trị lớn nhất là $\omega_n^2$. Khi có ràng buộc, giá trị nhỏ nhất được lấy trên ít dạng hơn, nên nó không thể thấp hơn.
:::

::: hint exr:sml-least
Viết dạng $\boldsymbol\eta = \sum_\alpha c_\alpha\mathbf{a}_\alpha$, với các dạng mode được chuẩn hóa như trong @eq:sml-diagonal. Chứng tỏ rằng thương bằng $\sum_\alpha c_\alpha^2\omega_\alpha^2 / \sum_\alpha c_\alpha^2$. Giá trị nhỏ nhất của một hàm trên một phần miền xác định không bao giờ nhỏ hơn giá trị nhỏ nhất của hàm đó trên toàn miền.
:::

::: answer exr:sml-tap
(a) $\dot\zeta_1 = 0{,}0283$ và $\dot\zeta_2 = \qty{0.0346}{m.kg^{1/2}/s}$; 40 phần trăm và 60 phần trăm của \qty{1.00}{mJ}. (b) $x_1 = \qty{0.90}{cm}\,\sin\omega_1 t + \qty{1.00}{cm}\,\sin\omega_2 t$, và $x_2 = \qty{0.90}{cm}\,\sin\omega_1 t - \qty{0.66}{cm}\,\sin\omega_2 t$.
:::

::: solution exr:sml-tap
(a) Với các dạng mode của @ex:sml-start và $\dot{\boldsymbol\eta} = (0{,}10, 0)$ tính bằng mét trên giây, $\dot\zeta_1 = m_1(0{,}10)/\sqrt{0{,}50} = 0{,}0283$ và $\dot\zeta_2 = m_1m_2(0{,}10)/\sqrt{0{,}030} = 0{,}0346$, tính bằng $\mathrm{m\,kg^{1/2}/s}$. Năng lượng là $\tfrac12\dot\zeta_1^2 = \qty{0.40}{mJ}$ và $\tfrac12\dot\zeta_2^2 = \qty{0.60}{mJ}$. Tổng của chúng bằng $\tfrac12m_1v^2 = \qty{1.00}{mJ}$. (b) Với mỗi mode, $\zeta_\alpha = (\dot\zeta_\alpha(0)/\omega_\alpha)\sin\omega_\alpha t$. Nhân trở lại với $\mathbf{a}_1\dot\zeta_1 = (0{,}040, 0{,}040)$ và $\mathbf{a}_2\dot\zeta_2 = (0{,}060, -0{,}040)$ tính bằng mét trên giây, rồi chia cho $\omega_1 = \qty{4.43}{rad/s}$ và $\omega_2 = \qty{6.02}{rad/s}$. (c) Cú gõ chỉ cho động năng, và phần của nó trong mỗi mode là $\tfrac12(\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta})^2$. Biểu thức đó chỉ dùng các dạng mode và các khối lượng, và ở đây các dạng mode chỉ phụ thuộc vào các khối lượng. Các phần là $m_1/(m_1 + m_2)$ và $m_2/(m_1 + m_2)$. Cú kéo cho thế năng, $\tfrac12\omega_\alpha^2\zeta_\alpha^2$, và thừa số $\omega_\alpha^2$ dời các phần về phía mode nhanh hơn.
:::

::: answer exr:sml-counts
3, 6, 9, 7 và 30.
:::

::: solution exr:sml-counts
Nước: $3 \times 3 - 6 = 3$. Amoniac: $3 \times 4 - 6 = 6$. Metan: $3 \times 5 - 6 = 9$. Axetilen có dạng thẳng: $3 \times 4 - 5 = 7$. Benzen: $3 \times 12 - 6 = 30$.
:::

::: answer exr:sml-isotope-bend
(a) \qty{648.7}{cm^-1}. (b) \qty{648.0}{cm^-1}.
:::

::: solution exr:sml-isotope-bend
(a) Tỉ số giữa dao động uốn và dao động co giãn phản đối xứng không phụ thuộc vào các khối lượng, nên dao động uốn của $^{13}$CO$_2$ ở $667 \times 2284{,}5/2349 = \qty{648.7}{cm^-1}$. (b) Cả hai tần số tỉ lệ với $\sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}}$. Hệ số là $\sqrt{3{,}4601/3{,}6658} = 0{,}97154$, nên dao động uốn ở $667 \times 0{,}97154 = \qty{648.0}{cm^-1}$. Cùng hệ số đó đặt dao động co giãn ở \qty{2282.1}{cm^-1}, thấp hơn giá trị của Nielsen \qty{2.4}{cm^-1}, và khoảng chênh đó truyền sang dao động uốn thành hiệu giữa (a) và (b). (c) Nó sẽ cho biết dao động uốn của $^{13}$CO$_2$ có dạng mode và độ cứng như trong @der:sml-bend, với cùng $\kappa$ như phân tử thông thường. Một dao động uốn nằm xa \qty{648}{cm^-1} sẽ có nghĩa là mô hình một lò xo góc duy nhất đã bỏ sót điều gì đó.
:::

::: answer exr:sml-gases
HCl, N$_2$O và H$_2$O có dao động như vậy. N$_2$ và Ar thì không.
:::

::: solution exr:sml-gases
N$_2$ có hai nguyên tử giống nhau, nên không nguyên tử nào mang điện tích, và dao động co giãn của nó không đưa điện tích đi đâu. Ar không có dao động. HCl có hai nguyên tử khác nhau, mang điện tích, nên dao động co giãn của nó đưa điện tích dọc theo liên kết. N$_2$O có dạng thẳng, nhưng hai đầu của nó khác nhau, nên không có phép phản xạ gương nào đổi chỗ chúng, và các dao động co giãn và dao động uốn của nó có thể đưa điện tích đi. H$_2$O có dạng gấp khúc, và cả ba dao động của nó đều đưa điện tích đi, như với ozon trong @chk:sml-molecule.
:::
