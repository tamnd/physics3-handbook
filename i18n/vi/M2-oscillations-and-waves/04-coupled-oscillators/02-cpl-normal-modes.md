---
title: Các mode chuẩn
source: content/M2-oscillations-and-waves/04-coupled-oscillators/02-cpl-normal-modes.md
source_hash: "0a42af12"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy đưa hình vẽ hai vật và ba lò xo ra trước gương. Hai vật đổi chỗ cho nhau, và bạn lại thấy đúng hệ đó. Với một hệ có tính đối xứng như vậy, chẳng hạn @mod:cpl-two-masses, ta đoán được những chuyển động đơn giản nhất. Ta tìm những chuyển động mà nhìn trong gương vẫn như cũ, hoặc chỉ đổi dấu. Có hai chuyển động như thế, và mọi chuyển động khác của hệ đều được tạo thành từ hai chuyển động này.

## Hai chuyển động chỉ có một tần số

*Mode 1: hai vật chuyển động cùng nhau.* Đưa hai vật ra xa vị trí cân bằng cùng một độ dịch chuyển, rồi thả nhẹ. Khi đó $x_1 = x_2$ lúc bắt đầu, và lò xo liên kết giữ nguyên chiều dài. Mỗi vật chỉ chịu lực $-kx$ của lò xo ngoài của nó, nên mỗi vật chuyển động như một dao động tử của @eq:oscillator với cùng điều kiện ban đầu. Hai chuyển động luôn bằng nhau:
$$ x_1 = x_2 = A\cos(\omega_1 t - \varphi_1), \qquad \omega_1 = \sqrt{\frac{k}{m}}. $$ {#eq:cpl-mode-1}

*Mode 2: hai vật chuyển động ngược chiều nhau.* Cho hai vật bắt đầu với $x_2 = -x_1$. Khi đó, theo tính đối xứng, điểm giữa của lò xo liên kết đứng yên, và mỗi nửa lò xo đóng vai một lò xo có một đầu cố định. Hai nửa mắc nối tiếp cho hằng số $k_\mathrm{c}$, nên theo @eq:springs-series mỗi nửa có hằng số $2k_\mathrm{c}$. Vật 1 chịu lực $-kx_1 - 2k_\mathrm{c}x_1$. Vật 2 chuyển động như ảnh đối xứng của vật 1, nên $x_2 = -x_1$ tại mọi thời điểm:
$$ x_1 = -x_2 = A\cos(\omega_2 t - \varphi_2), \qquad \omega_2 = \sqrt{\frac{k + 2k_\mathrm{c}}{m}}. $$ {#eq:cpl-mode-2}

Kết quả này cũng suy ra được từ @eq:cpl-equations. Thay $x_2 = -x_1$ vào phương trình thứ nhất: $m\ddot x_1 = -kx_1 - 2k_\mathrm{c}x_1$. Khi đó phương trình thứ hai cho đúng kết quả ấy, với dấu ngược lại. Mode 2 có tần số cao hơn, vì lò xo liên kết làm tăng lực hồi phục tác dụng lên mỗi vật. @fig:cpl-mode-arrows vẽ hai mode.

::: definition def:cpl-normal-mode (Mode chuẩn)
**Mode chuẩn** của một hệ dao động tử liên kết là một chuyển động trong đó mọi phần dao động với cùng một tần số góc và cùng một pha ban đầu, sai khác nhau tối đa một dấu. Tỉ số của các độ dịch chuyển không đổi trong suốt chuyển động. Tần số góc $\omega_n$ của mode $n$ là [tần số chuẩn]{.idx} của mode đó.
:::

::: figure fig:cpl-mode-arrows {fig=m2-04-mode-arrows width=1}
Hai mode chuẩn của hai vật và ba lò xo. Trong mode 1 (trên), hai vật chuyển động cùng nhau, và lò xo liên kết giữ nguyên chiều dài. Trong mode 2 (dưới), chúng chuyển động ngược chiều nhau, và điểm giữa của lò xo liên kết, đánh dấu bằng một chấm, đứng yên. Các mũi tên chỉ độ dịch chuyển tại một thời điểm; nửa chu kì sau, chúng chỉ theo chiều ngược lại.
:::

Trong một mode chuẩn, hệ hoạt động như một dao động tử duy nhất. Mỗi vật đi qua vị trí cân bằng tại cùng các thời điểm như vật kia, và đạt độ dịch chuyển lớn nhất tại cùng các thời điểm. Vì thế lần lắc nào cũng giống lần lắc trước. Trong mode 1, tỉ số $x_2/x_1$ bằng $+1$, và trong mode 2 nó bằng $-1$.

::: example ex:cpl-modes (Hai vật 0,5 kg)
Hai vật $m = \qty{0.50}{kg}$ được nối bằng các lò xo ngoài $k = \qty{50}{N/m}$ và một lò xo liên kết $k_\mathrm{c} = \qty{10}{N/m}$. Tìm các tần số chuẩn và chu kì của hai mode.

Mode 1 có $\omega_1 = \sqrt{k/m} = \qty{10.0}{rad/s}$, nên $f_1 = \omega_1/(2\pi) = \qty{1.59}{Hz}$ và $T_1 = 2\pi/\omega_1 = \qty{0.628}{s}$. Mode 2 có $\omega_2 = \sqrt{(k + 2k_\mathrm{c})/m} = \sqrt{(\qty{70}{N/m})/(\qty{0.50}{kg})} = \qty{11.8}{rad/s}$, nên $f_2 = \qty{1.88}{Hz}$ và $T_2 = \qty{0.531}{s}$. Liên kết làm tăng tần số của mode 2 thêm \qty{18}{\%}, và không làm thay đổi mode 1.
:::

@fig:cpl-mode-traces cho $x_1$ và $x_2$ theo thời gian đối với hai vật của @ex:cpl-modes trong mỗi mode. Trong mode 1, hai đồ thị là cùng một đường cong. Trong mode 2, đồ thị này là đồ thị kia lộn ngược, và chu kì ngắn hơn.

::: figure fig:cpl-mode-traces {fig=m2-04-mode-traces width=1 interactive=cpl-modes}
Các độ dịch chuyển $x_1$ (trên) và $x_2$ (dưới) của hai vật của @ex:cpl-modes theo thời gian, trong 3 s. (a) Mode 1, với biên độ \qty{2}{cm}. (b) Mode 2, với cùng biên độ. Hãy đếm số lần lắc của hai mode trong cùng một khoảng thời gian.
:::

::: check chk:cpl-mode-ratio
Với các lò xo ngoài của @ex:cpl-modes, tìm hằng số $k_\mathrm{c}$ của lò xo liên kết làm cho $\omega_2 = 2\omega_1$.
:::

## Tọa độ chuẩn

Hai mode gợi ý các biến mới. Trong mode 1, hiệu $x_1 - x_2$ luôn bằng không, và trong mode 2, tổng $x_1 + x_2$ luôn bằng không. Vậy hãy cộng và trừ hai phương trình của @eq:cpl-equations.

::: derivation der:cpl-normal-coordinates (Các phương trình của tọa độ chuẩn)
Cộng hai phương trình của @eq:cpl-equations. Các số hạng liên kết triệt tiêu nhau:
$$ m(\ddot x_1 + \ddot x_2) = -k(x_1 + x_2). $$
Trừ phương trình thứ hai khỏi phương trình thứ nhất. Các số hạng liên kết cộng lại:
$$ m(\ddot x_1 - \ddot x_2) = -k(x_1 - x_2) + 2k_\mathrm{c}(x_2 - x_1) = -(k + 2k_\mathrm{c})(x_1 - x_2). $$
Với $q_1 = x_1 + x_2$ và $q_2 = x_1 - x_2$, đây là hai phương trình không phụ thuộc vào nhau:
$$ m\ddot q_1 = -kq_1, \qquad m\ddot q_2 = -(k + 2k_\mathrm{c})\,q_2. $$ {#eq:cpl-normal-equations}
:::

::: definition def:cpl-normal-coordinate (Tọa độ chuẩn)
Các **tọa độ chuẩn** của một hệ dao động tử liên kết là các tổ hợp của các độ dịch chuyển sao cho phương trình chuyển động của mỗi tọa độ chỉ chứa chính tọa độ đó. Với hai vật giống nhau, chúng là
$$ q_1 = x_1 + x_2, \qquad q_2 = x_1 - x_2 . $$ {#eq:cpl-normal-coordinates}
Mỗi tọa độ chuẩn chuyển động như một dao động tử điều hòa đơn giản, với tần số của mode của nó.
:::

Mỗi phương trình của @eq:cpl-normal-equations lại là @eq:oscillator, nên Chương 1 giải được nó:
$$ q_1 = C_1\cos(\omega_1 t - \varphi_1), \qquad q_2 = C_2\cos(\omega_2 t - \varphi_2). $$
Giải @eq:cpl-normal-coordinates để tìm các độ dịch chuyển, ta được chuyển động tổng quát của hai vật:
$$ x_1 = \tfrac12(q_1 + q_2), \qquad x_2 = \tfrac12(q_1 - q_2). $$ {#eq:cpl-general}
Bốn hằng số $C_1$, $C_2$, $\varphi_1$ và $\varphi_2$ được xác định từ bốn giá trị $x_1(0)$, $x_2(0)$, $\dot x_1(0)$ và $\dot x_2(0)$. Mỗi chuyển động của hệ là tổng của hai mode chuẩn. Mode 1 thuần túy có $C_2 = 0$, và mode 2 thuần túy có $C_1 = 0$.

Ví dụ, cho vật 1 bắt đầu ở \qty{2}{cm} và vật 2 ở vị trí cân bằng, cả hai đứng yên. Khi đó $q_1(0) = q_2(0) = \qty{2}{cm}$, và cả hai vận tốc bằng không, nên $\varphi_1 = \varphi_2 = 0$. @eq:cpl-general cho
$$ x_1 = (\qty{1}{cm})(\cos\omega_1 t + \cos\omega_2 t), \qquad x_2 = (\qty{1}{cm})(\cos\omega_1 t - \cos\omega_2 t). $$
Điều kiện đầu này kích thích cả hai mode với cùng một biên độ. @sec:cpl-beats khảo sát chuyển động mà tổng này mô tả.

::: check chk:cpl-pure-start
Cả hai vật bắt đầu ở trạng thái đứng yên. Điều kiện đầu nào dưới đây cho một mode chuẩn thuần túy? Với các điều kiện đầu còn lại, tìm $q_1(0)$ và $q_2(0)$. (a) $x_1 = x_2 = \qty{1}{cm}$. (b) $x_1 = \qty{1}{cm}$, $x_2 = \qty{-1}{cm}$. (c) $x_1 = \qty{1.0}{cm}$, $x_2 = \qty{0.5}{cm}$.
:::

## Mặt phẳng của hai độ dịch chuyển

Mỗi chuyển động của hai vật ứng với một đường đi của điểm $(x_1, x_2)$ trong một mặt phẳng, [không gian cấu hình]{.idx} của hệ. Trong mặt phẳng này, mode 1 làm điểm chuyển động trên đường thẳng $x_2 = x_1$, và mode 2 làm nó chuyển động trên đường thẳng $x_2 = -x_1$. Hai đường thẳng này là trục của các tọa độ chuẩn, có được khi quay các trục $x_1$ và $x_2$ một góc $45^\circ$ (@fig:cpl-normal-axes). Khoảng cách của điểm dọc theo trục của mode 1 là $(x_1 + x_2)/\sqrt2 = q_1/\sqrt2$. Vậy các tọa độ chuẩn là các tọa độ dọc theo các trục đã quay, nhân với $\sqrt2$.

::: figure fig:cpl-normal-axes {fig=m2-04-normal-axes width=0.8}
Mặt phẳng của các độ dịch chuyển $x_1$ và $x_2$. Các trục của các tọa độ chuẩn là hai đường chéo. Một điểm $P$ có tọa độ $(x_1, x_2)$ trên các trục ban đầu, và $(q_1/\sqrt2, q_2/\sqrt2)$ trên các trục đã quay.
:::

@fig:cpl-config-space vẽ đường đi của điểm với điều kiện đầu của ví dụ vừa rồi. Điểm chuyển động trên một đường cong lấp đầy một hình vuông có các cạnh song song với các đường chéo đó. Dọc theo trục của mode 1, nó dao động với $\omega_1$, và dọc theo trục của mode 2, với $\omega_2$. Đường cong là một [hình Lissajous]{.idx}. Nó không bao giờ khép kín, trừ khi $\omega_2/\omega_1$ là tỉ số của hai số nguyên.

::: figure fig:cpl-config-space {fig=m2-04-config-space width=1 interactive=cpl-config-space}
Đường đi của điểm $(x_1, x_2)$ đối với hai vật của @ex:cpl-modes, khi vật 1 bắt đầu ở \qty{2}{cm} và vật 2 ở vị trí cân bằng, cả hai đứng yên. (a) \qty{1.7}{s} đầu tiên: điểm rời trục $x_1$ và quay dần về phía trục $x_2$. (b) \qty{20}{s} đầu tiên: đường đi lấp đầy hình vuông $|q_1| \le \qty{2}{cm}$, $|q_2| \le \qty{2}{cm}$, có các đỉnh nằm trên các trục.
:::

## Năng lượng của các mode

Năng lượng của hệ gồm động năng của cả hai vật và thế năng của ba lò xo. Trong các tọa độ chuẩn, nó tách thành hai phần, mỗi phần cho một mode.

::: derivation der:cpl-mode-energy (Năng lượng là tổng năng lượng của các mode)
Năng lượng của hệ là
$$ E = \tfrac12 m\dot x_1^2 + \tfrac12 m\dot x_2^2 + \tfrac12 kx_1^2 + \tfrac12 kx_2^2 + \tfrac12 k_\mathrm{c}(x_2 - x_1)^2 . $$
Từ @eq:cpl-general, $x_1^2 + x_2^2 = \tfrac12(q_1^2 + q_2^2)$, và tương tự $\dot x_1^2 + \dot x_2^2 = \tfrac12(\dot q_1^2 + \dot q_2^2)$. Ngoài ra $(x_2 - x_1)^2 = q_2^2$. Vậy
$$ E = \underbrace{\tfrac14 m\dot q_1^2 + \tfrac14 kq_1^2}_{E_{q_1}} + \underbrace{\tfrac14 m\dot q_2^2 + \tfrac14 (k + 2k_\mathrm{c})\,q_2^2}_{E_{q_2}} . $$ {#eq:cpl-mode-energy}
:::

::: lean der:cpl-mode-energy
Lean kiểm tra @eq:cpl-mode-energy với mọi $m$, $k$ và $k_\mathrm{c}$ thực, mọi vị trí $x_1$ và $x_2$ và mọi vận tốc $\dot x_1$ và $\dot x_2$, với $q_1 = x_1 + x_2$ và $q_2 = x_1 - x_2$. Nó không cần phương trình chuyển động, vì hai vế bằng nhau với mọi giá trị.
:::

Không có số hạng nào chứa tích $q_1 q_2$. Mỗi phần có dạng năng lượng của một dao động tử, với khối lượng $m/2$ và hằng số lò xo $k/2$ hoặc $(k + 2k_\mathrm{c})/2$. Theo @eq:cpl-normal-equations, mỗi phần không đổi theo thời gian. Vậy năng lượng của mỗi mode giữ không đổi, và năng lượng không truyền từ mode này sang mode kia. Năng lượng vẫn có thể truyền từ vật này sang vật kia, vì năng lượng của mỗi vật không phải là hằng số. @sec:cpl-beats dựa trên chính sự khác biệt này.
