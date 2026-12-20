---
title: Lời giải
source: content/M2-oscillations-and-waves/04-coupled-oscillators/solutions.md
source_hash: "8a86dd05"
translator: agent:e1ch02
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpl-ready
1. $\omega = \sqrt{k/m} = \sqrt{(\qty{20}{N/m})/(\qty{0.20}{kg})} = \qty{10}{rad/s}$, và $T = 2\pi/\omega = \qty{0.63}{s}$.
2. Với góc nhỏ, con lắc có $\omega = \sqrt{g/L} = \sqrt{\const{g}/\qty{0.50}{m}} = \qty{4.4}{rad/s}$.
3. $\det\begin{pmatrix} 3 - \lambda & 1 \\ 1 & 3 - \lambda \end{pmatrix} = (3 - \lambda)^2 - 1 = 0$, nên $\lambda = 2$ và $\lambda = 4$. Các vectơ riêng là $(1, -1)$ ứng với 2 và $(1, 1)$ ứng với 4.
4. $\cos\alpha + \cos\beta = 2\cos\frac{\alpha + \beta}{2}\cos\frac{\alpha - \beta}{2}$.
:::

::: answer chk:cpl-forces
(a) Lò xo ngoài của vật 2 có chiều dài tự nhiên. Lò xo ở giữa có $x_2 - x_1 = \qty{-2.0}{cm}$: vật 1 đã dịch về phía vật 2, nên lò xo bị nén. @eq:cpl-equations cho lực $-k_\mathrm{c}(x_2 - x_1) = \qty{5.0}{N/m} \times \qty{0.020}{m} = \qty{0.10}{N}$ tác dụng lên vật 2, hướng sang phải: lò xo bị nén đẩy vật 2 ra xa vật 1. (b) Bằng không. Lò xo ở giữa giữ nguyên chiều dài, nên nó không kéo vật nào.
:::

::: answer chk:cpl-pendulum-k
$mg/L = \qty{0.30}{kg} \times \const{g}/\qty{0.80}{m} = \qty{3.7}{N/m}$, và $\omega = \sqrt{g/L} = \qty{3.5}{rad/s}$. Khối lượng không có mặt trong $\omega$.
:::

::: answer chk:cpl-mode-ratio
$\omega_2 = 2\omega_1$ cần $k + 2k_\mathrm{c} = 4k$, nên $k_\mathrm{c} = 1.5k = \qty{75}{N/m}$, cứng hơn các lò xo ngoài.
:::

::: answer chk:cpl-pure-start
(a) Chỉ có mode 1, với $q_1(0) = \qty{2}{cm}$ và $q_2(0) = 0$. (b) Chỉ có mode 2, với $q_1(0) = 0$ và $q_2(0) = \qty{2}{cm}$. (c) Không phải một mode thuần: $q_1(0) = \qty{1.5}{cm}$ và $q_2(0) = \qty{0.5}{cm}$, nên mode 1 có biên độ gấp ba lần mode 2.
:::

::: answer chk:cpl-matrix
$\mathsf{K} = \begin{pmatrix} 15 & -5 \\ -5 & 25 \end{pmatrix}\,\mathrm{N/m}$ và $\mathsf{M} = \begin{pmatrix} 0.20 & 0 \\ 0 & 0.30 \end{pmatrix}\,\mathrm{kg}$.
:::

::: answer chk:cpl-coefficients
Với $\mathbf{a} = (1, 1.366)$ và $\mathbf{b} = (1, -0.366)$: $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a} = 1 + 2(1.366)^2 = 4.732$ và $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0) = 2 \times 1.366 \times \qty{1.0}{cm}$, nên $c_1 = \qty{0.577}{cm}$. Tương tự, $\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{b} = 1.268$ và $c_2 = \qty{-0.577}{cm}$. Kiểm tra: $c_1 + c_2 = 0 = x_1(0)$, và $(0.577)(1.366) + (-0.577)(-0.366) = 1.000$, nên $x_2(0) = \qty{1.0}{cm}$. Các giá trị chính xác là $c_{1,2} = \pm(\qty{1}{cm})/\sqrt3$.
:::

::: answer chk:cpl-coupling-from-beats
Theo @eq:cpl-weak, $\varepsilon \approx T_0/T_\mathrm{b} = \qty{1.5}{s}/\qty{60}{s} = 0.025$.
:::

::: answer chk:cpl-sound-beats
$f_\mathrm{b} = \qty{3}{Hz}$, nên $T_\mathrm{b} = \qty{0.33}{s}$. Bạn nghe một âm ở tần số trung bình, \qty{257.5}{Hz}, có độ to tăng giảm ba lần mỗi giây.
:::

::: answer chk:cpl-double-pendulum
Một con lắc dài \qty{0.50}{m} có $\omega_0 = \qty{4.43}{rad/s}$ và $T_0 = \qty{1.42}{s}$. Theo @eq:cpl-double-pendulum, $T_1 = T_0/0.765 = \qty{1.85}{s}$ và $T_2 = T_0/1.848 = \qty{0.768}{s}$. Mode chậm chậm hơn một con lắc đơn, và mode nhanh nhanh hơn.
:::

## Bài tập

::: answer exr:cpl-modes-small
$f_1 = \qty{2.01}{Hz}$, $f_2 = \qty{2.38}{Hz}$, và $T_\mathrm{b} = \qty{2.7}{s}$.
:::

::: solution exr:cpl-modes-small
$\omega_1 = \sqrt{k/m} = \sqrt{(\qty{40}{N/m})/(\qty{0.25}{kg})} = \qty{12.6}{rad/s}$, nên $f_1 = \omega_1/(2\pi) = \qty{2.01}{Hz}$. $\omega_2 = \sqrt{(k + 2k_\mathrm{c})/m} = \sqrt{(\qty{56}{N/m})/(\qty{0.25}{kg})} = \qty{15.0}{rad/s}$, nên $f_2 = \qty{2.38}{Hz}$. Theo @eq:cpl-beat-period, $T_\mathrm{b} = 1/(f_2 - f_1) = 1/(\qty{0.369}{Hz}) = \qty{2.7}{s}$.
:::

::: answer exr:cpl-start-31
(a) $q_1(0) = \qty{4.0}{cm}$, $q_2(0) = \qty{2.0}{cm}$; $x_1 = (\qty{2.0}{cm})\cos\omega_1 t + (\qty{1.0}{cm})\cos\omega_2 t$ và $x_2 = (\qty{2.0}{cm})\cos\omega_1 t - (\qty{1.0}{cm})\cos\omega_2 t$. (b) Gần \qty{3.0}{cm}. (c) Không.
:::

::: solution exr:cpl-start-31
(a) $q_1(0) = x_1(0) + x_2(0) = \qty{4.0}{cm}$ và $q_2(0) = x_1(0) - x_2(0) = \qty{2.0}{cm}$. Các vật bắt đầu từ trạng thái nghỉ, nên cả hai hằng số pha bằng không, và @eq:cpl-general cho hai tổng trong đáp số.

(b) $x_2$ lớn nhất khi $\cos\omega_1 t$ và $\cos\omega_2 t$ trái dấu và cả hai gần $\pm1$. Hai mode trở nên ngược pha một lần trong mỗi chu kì phách, nên vật 2 đến gần $\qty{2.0}{cm} + \qty{1.0}{cm} = \qty{3.0}{cm}$. Nó chỉ đạt đủ \qty{3.0}{cm} nếu hai côsin cùng đạt $\pm1$ tại một thời điểm, và điều này cần tỉ số $\omega_2/\omega_1$ là tỉ số của hai số nguyên.

(c) Dao động của vật 1 có một đường bao biến thiên giữa $\qty{2.0}{cm} - \qty{1.0}{cm} = \qty{1.0}{cm}$ và \qty{3.0}{cm}. Đường bao không bao giờ về không, vì hai mode có biên độ khác nhau và không thể triệt tiêu nhau. Chỉ một cách bắt đầu với biên độ bằng nhau ở hai mode, như trong @sec:cpl-beats, mới đưa một vật về trạng thái đứng yên.
:::

::: answer exr:cpl-trace
(a) Khoảng \qty{1.57}{s} và \qty{41}{s}. (b) $\bar\omega = \qty{4.00}{rad/s}$, $\omega_2 - \omega_1 = \qty{0.154}{rad/s}$, $\omega_1 = \qty{3.93}{rad/s}$, $\omega_2 = \qty{4.08}{rad/s}$. (c) $\varepsilon = 0.04$ và $L = \qty{0.64}{m}$.
:::

::: solution exr:cpl-trace
(a) Đếm số lần lắc giữa hai điểm không của đường bao: khoảng 26 lần lắc trong \qty{40.8}{s}, nên một lần lắc mất \qty{1.57}{s}. Đường bao có các điểm không ở khoảng \qty{20}{s}, \qty{61}{s} và tiếp tục như vậy, nên $T_\mathrm{b} \approx \qty{41}{s}$.

(b) $\bar\omega = 2\pi/\qty{1.57}{s} = \qty{4.00}{rad/s}$, và theo @eq:cpl-beat-period, $\omega_2 - \omega_1 = 2\pi/T_\mathrm{b} = \qty{0.154}{rad/s}$. Vậy $\omega_1 = \bar\omega - \qty{0.077}{rad/s} = \qty{3.93}{rad/s}$ và $\omega_2 = \qty{4.08}{rad/s}$.

(c) $\omega_2^2/\omega_1^2 = 1 + 2\varepsilon$ cho $\varepsilon = 0.039$, hay 0,04 theo độ chính xác của các số đọc. @eq:cpl-weak cho cùng kết quả: $\varepsilon \approx (\omega_2 - \omega_1)/\omega_1 = 0.039$. Mode 1 là dao động của một con lắc đơn, nên $L = g/\omega_1^2 = \qty{0.64}{m}$.
:::

::: answer exr:cpl-hanging
(b) $\mathsf{K} = k\begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$; $\omega = 0.618\sqrt{k/m}$ và $1.618\sqrt{k/m}$. (c) $x_2/x_1 = 1.618$ trong mode chậm, và $-0.618$ trong mode nhanh.
:::

::: solution exr:cpl-hanging
(a) Ở trạng thái cân bằng, mỗi lò xo bị giãn sao cho lực của nó giữ trọng lượng ở bên dưới. Đo $x_1$ và $x_2$ hướng xuống từ các vị trí này. Khi đó lực thêm của mỗi lò xo bằng $k$ nhân với độ giãn thêm của nó, và các trọng lượng triệt tiêu với các độ giãn ở trạng thái cân bằng, như với một vật treo trên một lò xo. Vậy trọng lực không có mặt trong các phương trình chuyển động.

(b) Lò xo trên giãn $x_1$, và lò xo dưới giãn $x_2 - x_1$. Vậy $m\ddot x_1 = -kx_1 + k(x_2 - x_1)$ và $m\ddot x_2 = -k(x_2 - x_1)$, cho ma trận trong đáp số. Với $\lambda = m\omega^2/k$, $(2 - \lambda)(1 - \lambda) - 1 = \lambda^2 - 3\lambda + 1 = 0$, nên $\lambda = (3 \mp \sqrt5)/2 = 0.382$ và $2.618$, và $\omega = 0.618\sqrt{k/m}$ và $1.618\sqrt{k/m}$.

(c) Hàng thứ hai cho $-a_1 + (1 - \lambda)a_2 = 0$, nên $a_2/a_1 = 1/(1 - \lambda)$: bằng $1.618$ với mode chậm, khi hai vật chuyển động cùng chiều và vật dưới chuyển động nhiều hơn, và bằng $-0.618$ với mode nhanh, khi chúng chuyển động ngược chiều. Các số này là tỉ lệ vàng và nghịch đảo của nó.
:::

::: answer exr:cpl-unequal-springs
(b) $\omega^2 = k/m$ và $(k + 2k_\mathrm{c})/m$. (c) $\omega^2 = k_1/m$ và $k_2/m$, của từng vật riêng rẽ.
:::

::: solution exr:cpl-unequal-springs
(a) Với $\lambda = m\omega^2$, $\det(\mathsf{K} - \lambda\mathsf{I}) = (k_1 + k_\mathrm{c} - \lambda)(k_2 + k_\mathrm{c} - \lambda) - k_\mathrm{c}^2 = 0$. Đây là $\lambda^2 - (k_1 + k_2 + 2k_\mathrm{c})\lambda + (k_1 + k_\mathrm{c})(k_2 + k_\mathrm{c}) - k_\mathrm{c}^2 = 0$. Biệt thức của nó là
$$ (k_1 + k_2 + 2k_\mathrm{c})^2 - 4(k_1 + k_\mathrm{c})(k_2 + k_\mathrm{c}) + 4k_\mathrm{c}^2 = (k_1 - k_2)^2 + 4k_\mathrm{c}^2 , $$
vì $(u + v)^2 - 4uv = (u - v)^2$ với $u = k_1 + k_\mathrm{c}$ và $v = k_2 + k_\mathrm{c}$. Công thức nghiệm của phương trình bậc hai cho kết quả.

(b) Với $k_1 = k_2 = k$, căn bậc hai bằng $2k_\mathrm{c}$, và $m\omega^2 = (2k + 2k_\mathrm{c} \pm 2k_\mathrm{c})/2 = k + 2k_\mathrm{c}$ hoặc $k$.

(c) Với $k_\mathrm{c} = 0$, căn bậc hai bằng $|k_1 - k_2|$, và $m\omega^2 = k_1$ hoặc $k_2$. Mỗi vật dao động trên lò xo của riêng nó, và hai chuyển động không ảnh hưởng đến nhau.
:::

::: answer exr:cpl-decompose
(a) $c_1 = \qty{0.211}{cm}$ và $c_2 = \qty{0.789}{cm}$. (b) $x_2 = (\qty{0.289}{cm})(\cos\omega_1 t - \cos\omega_2 t)$, đến gần \qty{0.58}{cm}.
:::

::: solution exr:cpl-decompose
(a) Với $\mathbf{a} = (1, 1.366)$, $\mathbf{b} = (1, -0.366)$ và $\mathbf{x}(0) = (\qty{1.0}{cm}, 0)$: $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0) = \qty{1.0}{cm}$ và $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a} = 4.732$, nên $c_1 = \qty{0.211}{cm}$. Ngoài ra $\mathbf{b}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0) = \qty{1.0}{cm}$ và $\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{b} = 1.268$, nên $c_2 = \qty{0.789}{cm}$. Kiểm tra: $c_1 + c_2 = \qty{1.000}{cm}$.

(b) $x_2 = c_1(1.366)\cos\omega_1 t + c_2(-0.366)\cos\omega_2 t$. Cả hai tích đều bằng \qty{0.289}{cm}, nên $x_2 = (\qty{0.289}{cm})(\cos\omega_1 t - \cos\omega_2 t)$. Khi hai côsin trái dấu và gần $\pm1$, $x_2$ đến gần \qty{0.58}{cm}. Vật nặng không bao giờ nhận toàn bộ chuyển động: dao động lớn nhất của nó là \qty{0.58}{cm}, và vật nhẹ luôn giữ một dao động ít nhất $c_2 - c_1 = \qty{0.58}{cm}$.
:::

::: answer exr:cpl-double-unequal
(a) $3mg$ ở sợi dây trên và $mg$ ở sợi dây dưới. (b) $\mathsf{K} = \frac{mg}{L}\begin{pmatrix} 4 & -1 \\ -1 & 1 \end{pmatrix}$, $\mathsf{M} = m\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$. (c) $\omega = 0.796\,\omega_0$ với $x_2/x_1 = 2.73$, và $\omega = 1.538\,\omega_0$ với $x_2/x_1 = -0.73$.
:::

::: solution exr:cpl-double-unequal
(a) Sợi dây trên giữ cả hai quả nặng, $3mg$, và sợi dây dưới giữ quả nặng dưới, $mg$.

(b) Trên quả nặng 1, sợi dây trên kéo sang ngang với $-3mg\,x_1/L$, và sợi dây dưới với $mg(x_2 - x_1)/L$. Trên quả nặng 2, sợi dây dưới kéo với $-mg(x_2 - x_1)/L$. Điều này cho các ma trận trong đáp số.

(c) Với $\lambda = \omega^2/\omega_0^2$, $\det\begin{pmatrix} 4 - 2\lambda & -1 \\ -1 & 1 - \lambda \end{pmatrix} = 2\lambda^2 - 6\lambda + 3 = 0$, nên $\lambda = (3 \mp \sqrt3)/2 = 0.634$ và $2.366$, và $\omega = 0.796\,\omega_0$ và $1.538\,\omega_0$. Hàng thứ hai cho $x_2/x_1 = 1/(1 - \lambda) = 1 + \sqrt3 = 2.73$ và $1 - \sqrt3 = -0.73$. Quả nặng trên nặng hơn làm mode chậm nhanh hơn và mode nhanh chậm hơn so với @der:cpl-double-pendulum.
:::

::: answer exr:cpl-three-blocks
(b) $\omega = \sqrt{2 - \sqrt2}\,\omega_0$, $\sqrt2\,\omega_0$ và $\sqrt{2 + \sqrt2}\,\omega_0$, với $\omega_0 = \sqrt{k/m}$. (c) $(1, \sqrt2, 1)$, $(1, 0, -1)$ và $(1, -\sqrt2, 1)$. (d) Mode ở giữa.
:::

::: hint exr:cpl-three-blocks
Ma trận có 2 trên đường chéo và $-1$ ở hai bên đường chéo, nhân với $k$. Khai triển định thức theo hàng thứ nhất, và tìm một thừa số chung $2 - \lambda$. Để tìm các dạng, hãy thử các chuyển động đối xứng hoặc phản đối xứng qua phép phản xạ đổi chỗ vật 1 và vật 3.
:::

::: answer exr:cpl-tuning-fork
(a) \qty{439.2}{Hz} hoặc \qty{440.8}{Hz}. (b) \qty{439.2}{Hz}.
:::

::: solution exr:cpl-tuning-fork
(a) $f_\mathrm{b} = 4/\qty{5.0}{s} = \qty{0.80}{Hz}$, nên âm thoa thứ hai có $\qty{440}{Hz} \pm \qty{0.80}{Hz}$. (b) Sáp làm giảm tần số. Nếu âm thoa ở \qty{440.8}{Hz}, tần số của nó sẽ dịch về phía \qty{440}{Hz}, và phách sẽ chậm đi. Phách nhanh lên, nên tần số của âm thoa dịch ra xa \qty{440}{Hz}, và nó đã ở \qty{439.2}{Hz}.
:::

::: answer exr:cpl-piano
Khoảng $5 \times 10^{-4}$, hay \qty{0.05}{\%}.
:::

::: solution exr:cpl-piano
Một phách trong \qty{5}{s} là $f_\mathrm{b} = \qty{0.2}{Hz}$. Người lên dây nghe được mọi chênh lệch lớn hơn và sửa nó. Vậy các dây lệch nhau nhiều nhất khoảng $\qty{0.2}{Hz}/\qty{440}{Hz} = 5 \times 10^{-4}$ của tần số.
:::

::: answer exr:cpl-coupling-energy
(b) Một mode 2 thuần, tại các điểm dừng của nó.
:::

::: solution exr:cpl-coupling-energy
(a) Năng lượng của lò xo liên kết là $U_\mathrm{c} = \tfrac12 k_\mathrm{c}(x_2 - x_1)^2 = \tfrac12 k_\mathrm{c}q_2^2$, và với cách bắt đầu này $q_2 = A\cos\omega_2 t$, nên $U_\mathrm{c} \le \tfrac12 k_\mathrm{c}A^2$. Lúc bắt đầu, lò xo ngoài của vật 1 và lò xo liên kết đều giãn $A$, và không có gì chuyển động, nên $E = \tfrac12(k + k_\mathrm{c})A^2$. Năng lượng không đổi, nên $U_\mathrm{c}/E \le k_\mathrm{c}/(k + k_\mathrm{c})$.

(b) Theo @eq:cpl-mode-energy, $E \ge E_{q_2} \ge \tfrac14(k + 2k_\mathrm{c})q_2^2$. Vậy $U_\mathrm{c}/E \le \tfrac12 k_\mathrm{c}q_2^2/(\tfrac14(k + 2k_\mathrm{c})q_2^2) = 2k_\mathrm{c}/(k + 2k_\mathrm{c})$. Hai bất đẳng thức trở thành đẳng thức khi $E_{q_1} = 0$ và $\dot q_2 = 0$: một mode 2 thuần tại các thời điểm các vật ở độ dời lớn nhất.
:::

::: answer exr:cpl-co2-k
$k = \qty{1.42e3}{N/m}$, nhỏ hơn \qty{15}{\%} so với \qty{1.68e3}{N/m} của dao động co giãn đối xứng.
:::

::: solution exr:cpl-co2-k
$f_\mathrm{a} = c\tilde\nu_\mathrm{a} = \qty{70.4}{THz}$. Theo @eq:cpl-co2, $k = m_\mathrm{O}(2\pi f_\mathrm{a})^2/(1 + 2m_\mathrm{O}/m_\mathrm{C})$, với $m_\mathrm{O} = \qty{2.66e-26}{kg}$ và $1 + 2m_\mathrm{O}/m_\mathrm{C} = 3.667$. Kết quả là $k = \qty{1.42e3}{N/m}$. Một độ cứng lò xo duy nhất không thể khớp cả hai dao động co giãn, nên mô hình bỏ sót một phần vật lí: liên kết trực tiếp giữa hai liên kết hóa học, và sự pha trộn của dao động co giãn đối xứng với dao động uốn.
:::
