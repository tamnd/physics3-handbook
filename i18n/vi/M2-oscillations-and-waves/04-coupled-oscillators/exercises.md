---
title: Bài tập
source: content/M2-oscillations-and-waves/04-coupled-oscillators/exercises.md
source_hash: "f2361937"
translator: agent:e1ch02
reviewed_by: ""
---

Lấy $g = \const{g}$, $c = \const{c}$ và $\qty{1}{u} = \const{m_u}$. Các lò xo tuân theo định luật Hooke, và không có ma sát trừ khi bài toán nói khác. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Mode chuẩn

::: exercise exr:cpl-modes-small {level=1 kind=computation}
Hai vật \qty{0.25}{kg} được nối bằng các lò xo ngoài \qty{40}{N/m} và một lò xo liên kết \qty{8.0}{N/m}, như trong @mod:cpl-two-masses. Tìm các tần số $f_1$ và $f_2$ của hai mode chuẩn, và chu kì phách khi chỉ một vật bắt đầu dao động.
:::

::: exercise exr:cpl-start-31 {level=2 kind=derivation}
Các vật của @ex:cpl-modes bắt đầu từ trạng thái nghỉ với $x_1 = \qty{3.0}{cm}$ và $x_2 = \qty{1.0}{cm}$. (a) Tìm $q_1(0)$ và $q_2(0)$, và viết $x_1(t)$ và $x_2(t)$ thành tổng của hai mode. (b) Độ dời lớn nhất mà vật 2 có thể đạt tới là bao nhiêu? (c) Vật 1 có thể đứng yên tại $x_1 = 0$ trong trọn một lần lắc không? Giải thích bằng biên độ của hai mode.
:::

::: exercise exr:cpl-trace {level=2 kind=data}
@fig:cpl-exr-trace là bản ghi độ dời của một trong hai con lắc liên kết giống nhau, khi chỉ con lắc này bắt đầu dao động. (a) Đọc chu kì của các dao động nhanh và chu kì phách từ bản ghi. (b) Tìm $\bar\omega$ và $\omega_2 - \omega_1$, rồi tìm $\omega_1$ và $\omega_2$. (c) Tìm tỉ số liên kết $\varepsilon$ và chiều dài của các con lắc.
:::

::: figure fig:cpl-exr-trace {fig=m2-04-exr-trace width=1}
Độ dời $x_1$ của một con lắc theo thời gian, trong \qty{90}{s} (@exr:cpl-trace).
:::

::: exercise exr:cpl-hanging {level=2 kind=derivation}
Hai vật khối lượng $m$ treo thành một hàng từ trần nhà: một lò xo $k$ giữ vật trên, và một lò xo $k$ thứ hai treo vật dưới vào vật trên (@fig:cpl-exr-hanging). Các vật chỉ chuyển động lên và xuống. (a) Giải thích tại sao trọng lực làm thay đổi các vị trí cân bằng mà không làm thay đổi chuyển động quanh chúng. (b) Viết $\mathsf{K}$, và tìm các tần số chuẩn dưới dạng bội số của $\sqrt{k/m}$. (c) Tìm dạng của mỗi mode, và vẽ nó.
:::

::: figure fig:cpl-exr-hanging {fig=m2-04-exr-hanging width=0.5}
Hai vật treo trên hai lò xo thành một hàng (@exr:cpl-hanging).
:::

## Bài toán trị riêng

::: exercise exr:cpl-unequal-springs {level=2 kind=derivation}
Hai vật khối lượng $m$ có các lò xo ngoài với độ cứng khác nhau $k_1$ và $k_2$, và một lò xo liên kết $k_\mathrm{c}$. (a) Chứng minh rằng các tần số chuẩn tuân theo
$$ \omega^2 = \frac{k_1 + k_2 + 2k_\mathrm{c} \pm \sqrt{(k_1 - k_2)^2 + 4k_\mathrm{c}^2}}{2m} . $$
(b) Kiểm tra rằng kết quả cho @eq:cpl-mode-1 và @eq:cpl-mode-2 khi $k_1 = k_2$. (c) Kết quả cho gì khi $k_\mathrm{c} = 0$?
:::

::: exercise exr:cpl-decompose {level=2 kind=computation}
Các vật của @ex:cpl-unequal bắt đầu từ trạng thái nghỉ với $x_1 = \qty{1.0}{cm}$ và $x_2 = 0$. (a) Dùng @eq:cpl-coefficients để tìm biên độ $c_1$ và $c_2$ của hai mode. (b) Viết $x_2(t)$, và tìm độ dời lớn nhất mà vật 2 có thể đạt tới.
:::

::: exercise exr:cpl-double-unequal {level=2 kind=derivation}
Một con lắc kép có hai sợi dây dài $L$. Quả nặng trên có khối lượng $2m$ và quả nặng dưới có khối lượng $m$. (a) Tìm lực căng của hai sợi dây khi hệ đứng yên. (b) Viết $\mathsf{K}$ và $\mathsf{M}$ cho các dao động nhỏ, như trong @der:cpl-double-pendulum. (c) Tìm các tần số chuẩn dưới dạng bội số của $\omega_0 = \sqrt{g/L}$, và tỉ số $x_2/x_1$ trong mỗi mode.
:::

::: exercise exr:cpl-three-blocks {level=3 kind=derivation}
Ba vật khối lượng $m$ được nối bằng bốn lò xo độ cứng $k$ giữa hai bức tường (@fig:cpl-exr-three-blocks). (a) Viết ma trận $3 \times 3$ $\mathsf{K}$. (b) Tìm ba tần số chuẩn. (c) Tìm dạng của ba mode, và kiểm tra rằng chúng trực giao. (d) Trong mode nào vật ở giữa đứng yên? Giải thích bằng tính đối xứng của hệ.
:::

::: figure fig:cpl-exr-three-blocks {fig=m2-04-exr-three-blocks width=1}
Ba vật giống nhau và bốn lò xo giống nhau giữa hai bức tường (@exr:cpl-three-blocks).
:::

## Phách và năng lượng

::: exercise exr:cpl-tuning-fork {level=1 kind=computation}
Một âm thoa \qty{440}{Hz} và một âm thoa thứ hai có tần số chưa biết cùng phát âm, và bạn đếm được 4 phách trong \qty{5.0}{s}. (a) Tìm hai tần số có thể có của âm thoa thứ hai. (b) Bạn gắn một ít sáp lên một nhánh của âm thoa thứ hai, làm giảm tần số của nó, và phách trở nên nhanh hơn. Tần số đó là tần số nào?
:::

::: exercise exr:cpl-piano {level=1 kind=estimation}
Mỗi nốt ở khoảng giữa đàn piano có ba dây, và người lên dây chỉnh chúng về một tần số bằng cách nghe phách. Một người lên dây giỏi nghe được phách chậm tới một phách trong \qty{5}{s}. Ước lượng phần nhỏ nhất của tần số mà các dây của nốt La \qty{440}{Hz} có thể lệch nhau sau khi lên dây.
:::

::: exercise exr:cpl-coupling-energy {level=2 kind=derivation}
(a) Với cách bắt đầu của @sec:cpl-beats, vật 1 tại $A$ và vật 2 đứng yên, chứng minh rằng năng lượng của lò xo liên kết không bao giờ lớn hơn phần $k_\mathrm{c}/(k + k_\mathrm{c})$ của năng lượng toàn phần. (b) Chứng minh rằng với mọi cách bắt đầu, phần này không bao giờ lớn hơn $2k_\mathrm{c}/(k + 2k_\mathrm{c})$. Chuyển động nào đạt tới giới hạn này?
:::

## Phân tử

::: exercise exr:cpl-co2-k {level=1 kind=computation}
Tìm độ cứng lò xo $k$ của các liên kết trong $\mathrm{CO_2}$ từ dao động co giãn phản đối xứng ở \qty{2349}{cm^-1} và @eq:cpl-co2, với $m_\mathrm{O} = \qty{16.0}{u}$ và $m_\mathrm{C} = \qty{12.0}{u}$. So sánh nó với giá trị từ dao động co giãn đối xứng trong @ex:cpl-co2. Sự chênh lệch cho bạn biết gì về mô hình?
:::
