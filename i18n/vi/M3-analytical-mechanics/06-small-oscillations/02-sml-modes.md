---
title: Các mode chuẩn
source: content/M3-analytical-mechanics/06-small-oscillations/02-sml-modes.md
source_hash: "db1901a6"
translator: agent:m1ch12
reviewed_by: ""
---

Các phương trình @eq:sml-linear buộc mỗi độ lệch vào mọi độ lệch khác, qua $\mathsf{M}$, qua $\mathsf{K}$, hoặc qua cả hai. Thế nhưng một hệ ở gần vị trí cân bằng vẫn có thể chuyển động theo những kiểu đơn giản, trong đó mọi phần của hệ dao động với cùng một tần số và cùng lúc đi qua vị trí cân bằng. M2 gọi chúng là các mode chuẩn và đã tìm chúng cho các khối và lò xo. Mục này tìm chúng cho ma trận khối lượng bất kì. Mục này cũng chỉ ra rằng tại vị trí cân bằng bền các tần số của chúng là số thực, và rằng ma trận khối lượng có số hạng chéo làm thay đổi nghĩa của chữ "trực giao".

## Điều kiện để có một mode

[[normal-mode]] là chuyển động trong đó mọi độ lệch đều là hàm cosin với cùng tần số và cùng pha,

$$ \boldsymbol\eta(t) = \mathbf{a}\cos(\omega t - \varphi) . $$

Cột $\mathbf{a}$ là dạng của mode. Thế nghiệm thử này vào @eq:sml-linear. Đạo hàm bậc hai cho $-\omega^2$ nhân với nghiệm thử, và hàm cosin là thừa số chung:

$$ (\mathsf{K} - \omega^2\mathsf{M})\,\mathbf{a} = \mathbf{0} . $$ {#eq:sml-mode}

Đây là bài toán giá trị riêng @eq:eig-generalized của F3, cho hai ma trận đối xứng (math3:A2). Nó chỉ có dạng $\mathbf{a} \neq \mathbf{0}$ khi ma trận trong ngoặc không có nghịch đảo, nên

$$ \det(\mathsf{K} - \omega^2\mathsf{M}) = 0 . $$ {#eq:sml-det}

Với $n$ tọa độ, đây là đa thức bậc $n$ theo $\omega^2$, có $n$ nghiệm. Mỗi nghiệm xác định một dạng, sai khác một thừa số. M2 đã dùng đúng các bước này với các khối lượng nằm trên đường chéo. Không bước nào trong đó cần $\mathsf{M}$ là ma trận chéo, nên chúng dùng được cho các thước, cho phân tử và cho mọi hệ trong chương này.

## Tần số thực tại vị trí cân bằng bền

Một đa thức có thể có nghiệm phức. Một mode có $\omega^2$ phức sẽ tự lớn dần hoặc tự tắt dần, dù mô hình không hề có ma sát. Các năng lượng loại trừ khả năng đó.

::: derivation der:sml-real-frequencies (Các tần số là số thực tại vị trí cân bằng bền)
Cho $\mathbf{a}$ là nghiệm của @eq:sml-mode, và cho $\mathbf{a}^*$ là liên hợp phức của nó, phòng khi $\mathbf{a}$ có thành phần phức. Nhân bên trái @eq:sml-mode với hàng $\mathbf{a}^{*\mathsf{T}}$:
$$ \mathbf{a}^{*\mathsf{T}}\mathsf{K}\,\mathbf{a} = \omega^2\,\mathbf{a}^{*\mathsf{T}}\mathsf{M}\,\mathbf{a} . $$
Với ma trận đối xứng thực $\mathsf{S}$, số $\mathbf{a}^{*\mathsf{T}}\mathsf{S}\,\mathbf{a}$ bằng liên hợp của chính nó, nên nó là số thực. Viết $\mathbf{a} = \mathbf{u} + \mathrm{i}\mathbf{v}$ với $\mathbf{u}$ và $\mathbf{v}$ thực. Khi đó số ấy bằng $\mathbf{u}^\mathsf{T}\mathsf{S}\,\mathbf{u} + \mathbf{v}^\mathsf{T}\mathsf{S}\,\mathbf{v}$. Với $\mathsf{M}$, số này lớn hơn không, vì $\mathsf{M}$ xác định dương. Vậy
$$ \omega^2 = \frac{\mathbf{u}^\mathsf{T}\mathsf{K}\,\mathbf{u} + \mathbf{v}^\mathsf{T}\mathsf{K}\,\mathbf{v}}{\mathbf{u}^\mathsf{T}\mathsf{M}\,\mathbf{u} + \mathbf{v}^\mathsf{T}\mathsf{M}\,\mathbf{v}} $$
là số thực. Nếu $\mathsf{K}$ cũng xác định dương thì tử số lớn hơn không, và $\omega^2$ cũng vậy.
:::

Vậy tại vị trí cân bằng bền, cả $n$ giá trị của $\omega^2$ đều thực và dương, và mỗi mode là một dao động thực sự. Khi đó có thể chọn các dạng là thực. Với dạng thực, kết quả trên viết thành

$$ \omega^2 = \frac{\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{a}}{\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a}} , $$ {#eq:sml-quotient}

tức là hai lần thế năng chia cho hai lần động năng trên một đơn vị $\omega^2$, cả hai đều tính cho dạng $\mathbf{a}$. Nếu $\mathsf{K}$ có một hướng mà theo đó $U$ giảm, ít nhất một $\omega^2$ là số âm. Khi đó $\omega$ là số ảo, và độ lệch theo mode đó tăng theo hàm mũ. Nửa sau của chương này gặp một vị trí cân bằng như vậy trên một vòng quay.

## Trực giao có trọng số

Trong @der:cpl-orthogonal, M2 đã chỉ ra rằng hai mode có tần số khác nhau thỏa mãn $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{b} = 0$. Chứng minh đó chỉ dùng việc $\mathsf{K}$ và $\mathsf{M}$ đối xứng. Vậy nó đúng với mọi ma trận khối lượng, và khi đó @eq:sml-mode cho cả $\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{b} = \omega_b^2\,\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{b} = 0$. Hai mode trực giao với trọng số $\mathsf{M}$, và cũng trực giao với trọng số $\mathsf{K}$.

Với các khối lượng trên đường chéo, M2 đã vẽ các dạng trong mặt phẳng của $\sqrt{m_1}\,x_1$ và $\sqrt{m_2}\,x_2$, nơi chúng vuông góc với nhau. Khi $\mathsf{M}$ có số hạng chéo, không có cách co giãn từng trục nào như vậy, và phải dùng trọng số đúng như nó vốn có.

::: example ex:sml-ruler-shapes (Các mode của các thước có trực giao không?)
*Bài toán.* @ex:lag-ruler-modes đã tìm được các dạng $\mathbf{a} = (1, 1{,}43)$ và $\mathbf{b} = (1, -2{,}10)$ cho con lắc kép bằng thước, theo các góc $(\theta_1, \theta_2)$. Tìm tích thông thường $\mathbf{a}^\mathsf{T}\mathbf{b}$ của chúng và tích của chúng với trọng số $\mathsf{M}$ của @ex:sml-rulers-matrices.

*Lời giải.* Tích thông thường là $1 + 1{,}43 \times (-2{,}10) = -2{,}00$, khác xa không. Hai mũi tên hợp với nhau góc $119{,}6^\circ$ trong mặt phẳng của hai góc. Với trọng số, dùng $6\mathsf{M}/(ml^2)$, ma trận có các hàng $(8, 3)$ và $(3, 2)$:
$$ \mathbf{a}^\mathsf{T}\begin{pmatrix} 8 & 3 \\ 3 & 2 \end{pmatrix}\mathbf{b} = 8 + 3(-2.10) + 3(1.43) + 2(1.43)(-2.10) = 8 - 6.30 + 4.29 - 6.01 = -0.02 . $$
Mỗi số hạng cỡ 5, nên $-0{,}02$ bằng không trong phạm vi ba chữ số của các dạng. Với các dạng chính xác $1{,}4305$ và $-2{,}0972$, nó bằng $-0{,}0002$.

*Kiểm tra.* Trọng số $\mathsf{K}$, viết thành $6\mathsf{K}/(mgl)$ với 9 và 3 trên đường chéo, cho $9 + 3(1{,}43)(-2{,}10) = -0{,}01$, cũng bằng không trong phạm vi sai số làm tròn.
:::

Tích thông thường của hai dạng khác không, và không có gì sai cả. Hai góc không mang cùng khối lượng. Trong không gian cấu hình, thước đo của "vuông góc" là động năng, chứ không phải tích thông thường.

## Tìm một mode nhờ tính trực giao

Tính trực giao không chỉ là một phép kiểm tra. Nếu đã biết $n - 1$ dạng, dạng cuối cùng được xác định bởi điều kiện trực giao với tất cả các dạng đó. Khi đó một hệ có một mode hiển nhiên sẽ cho luôn mode thứ hai mà không tốn công.

::: example ex:sml-pendulums (Hai con lắc không bằng nhau)
*Bài toán.* Hai con lắc cùng chiều dài $l = \qty{0.50}{m}$ treo cạnh nhau, với các quả lắc $m_1 = \qty{0.20}{kg}$ và $m_2 = \qty{0.30}{kg}$. Một lò xo nhẹ có $k = \qty{2.0}{N/m}$ nối hai quả lắc, và lò xo không biến dạng khi cả hai treo thẳng đứng. Tìm hai mode, với $g = \qty{9.81}{m/s^2}$.

*Lời giải.* Dùng các độ lệch ngang $x_1$ và $x_2$ của các quả lắc. Với dao động nhỏ
$$ K = \tfrac12 m_1\dot x_1^2 + \tfrac12 m_2\dot x_2^2 , \qquad U = \frac{m_1 g}{2l}\,x_1^2 + \frac{m_2 g}{2l}\,x_2^2 + \tfrac12 k\,(x_2 - x_1)^2 , $$
nên $\mathsf{M}$ có $m_1$ và $m_2$ trên đường chéo. Cho cả hai quả lắc dao động cùng nhau, với $\mathbf{a} = (1, 1)$. Lò xo giữ nguyên chiều dài, và mỗi quả lắc dao động như một con lắc đơn lẻ với $\omega_1 = \sqrt{g/l} = \qty{4.43}{rad/s}$. Cả hai quả lắc có tần số này, nên đây là một mode, với hai khối lượng bất kì.

Dạng thứ hai $\mathbf{b}$ thỏa mãn $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{b} = m_1 b_1 + m_2 b_2 = 0$, nên $\mathbf{b} = (m_2, -m_1)$. Hai quả lắc dao động ngược nhau, với $x_2/x_1 = -m_1/m_2 = -0{,}667$, và $m_1x_1 + m_2x_2 = 0$: khối tâm của chúng đứng yên. @eq:sml-quotient cho tần số của mode này. Tử số là $(g/l)(m_1m_2^2 + m_2m_1^2) + k(m_1 + m_2)^2$, mẫu số là $m_1m_2^2 + m_2m_1^2 = m_1m_2(m_1 + m_2)$, nên
$$ \omega_2^2 = \frac{g}{l} + \frac{k}{\mu} , \qquad \mu = \frac{m_1m_2}{m_1 + m_2} . $$ {#eq:sml-pendulums}
Ở đây $\mu = \qty{0.12}{kg}$, $k/\mu = \qty{16.67}{s^-2}$ và $g/l = \qty{19.62}{s^-2}$. Vậy $\omega_2^2 = \qty{36.29}{s^-2}$ và $\omega_2 = \qty{6.02}{rad/s}$.

*Kiểm tra.* Với hai khối lượng bằng nhau, $\mu = m/2$, và $\omega_2^2 = g/l + 2k/m$, như trong @eq:eig-pendulums. Khi bỏ các con lắc đi, $g \to 0$, đây là dao động của hai khối lượng trên một lò xo, với khối lượng rút gọn của @sec:orb-two-body.
:::

::: figure fig:sml-pendulums {fig=m3-06-pendulums width=1}
Hai con lắc không bằng nhau của @ex:sml-pendulums. (a) Hai mode: cả hai quả lắc cùng pha ở \qty{4.43}{rad/s}, và hai quả lắc ngược pha ở \qty{6.02}{rad/s}, với quả lắc nặng lệch xa bằng hai phần ba quả nhẹ. (b) Hai tần số góc theo hằng số lò xo. Tần số thứ nhất giữ nguyên ở $\sqrt{g/l}$, còn tần số thứ hai tăng dần lên từ giá trị đó.
:::

@fig:sml-pendulums (b) cho thấy các tần số khi thay đổi lò xo. Tại $k = 0$, cả hai mode có tần số của một con lắc đơn lẻ. Khi đó hai dạng bất kì đều là mode, và tính trực giao không chọn ra dạng nào. Một lò xo, dù yếu đến đâu, cũng chọn ra cặp dạng trong hình.

## Một cận từ một dạng đoán

Thương @eq:sml-quotient cho $\omega^2$ chính xác với dạng của một mode. F3 gọi nó là thương Rayleigh, @eq:eig-rayleigh, và dùng nó cho dạng bất kì. Với một dạng không phải là mode, nó vẫn cho một con số, và con số đó không bao giờ nhỏ hơn $\omega^2$ thấp nhất. Viết dạng đoán thành tổng của các mode. Các trọng số $\mathsf{M}$ và $\mathsf{K}$ loại bỏ mọi số hạng chéo, và thương trở thành trung bình có trọng số của các giá trị $\omega_\alpha^2$. Một giá trị trung bình không bao giờ nhỏ hơn số hạng nhỏ nhất của nó, và không bao giờ lớn hơn số hạng lớn nhất. F3 đã kiểm tra các mode của một tòa tháp theo cách này, với các khối lượng trên đường chéo của $\mathsf{M}$.

Hãy thử với các thước. Hàn chặt chốt, để hai thước dao động như một, với dạng $(1, 1)$. Với các ma trận của @ex:sml-rulers-matrices nhân sáu, tử số là $(g/l)(9 + 3) = 12\,g/l$. Mẫu số là $8 + 3 + 3 + 2 = 16$. Vậy $\omega^2 \le \tfrac34\,g/l$, và $\omega_1 \le 0{,}866\sqrt{g/l}$. Giá trị chính xác là $0{,}856\sqrt{g/l}$, nên một dạng đoán sai vẫn cho tần số với sai lệch trong phạm vi \qty{1.2}{\%}. Sai số của $\omega^2$ là bậc hai theo sai số của dạng. Chốt hàn chặt là một liên kết, và một liên kết chỉ có thể làm tăng tần số thấp nhất.

::: check chk:sml-modes
1. Với con lắc kép gồm hai chất điểm, theo các độ lệch $x_1$ và $x_2$ của @sec:sml-linearize, tìm dạng của mode chậm hơn từ @eq:sml-mode.
2. Một mode có $\omega = \qty{3}{rad/s}$, và dạng $\mathbf{a}$ của nó, tính bằng mét, cho $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a} = \qty{2}{kg.m^2}$. $\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{a}$ bằng bao nhiêu?
3. Trong @ex:sml-pendulums, mode thứ hai thay đổi thế nào khi $m_2$ lớn hơn $m_1$ rất nhiều?
4. Một dạng đoán cho thương $0{,}80\,g/l$ đối với các thước. Điều đó cho biết gì về $\omega_1$, và cho biết gì về $\omega_2$?
:::
