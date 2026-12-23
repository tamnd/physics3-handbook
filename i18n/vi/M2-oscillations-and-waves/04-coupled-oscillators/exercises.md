---
title: Bài tập
source: content/M2-oscillations-and-waves/04-coupled-oscillators/exercises.md
source_hash: "028debd2"
translator: agent:e1ch02
reviewed_by: ""
---

Lấy $g = \const{g}$, $c = \const{c}$ và $\qty{1}{u} = \const{m_u}$. Các lò xo tuân theo định luật Hooke, và không có ma sát trừ khi bài toán nói khác. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Mode chuẩn

::: exercise exr:cpl-modes-small {level=1 kind=computation}
Hai vật \qty{0.25}{kg} được nối bằng các lò xo ngoài \qty{40}{N/m} và một lò xo liên kết \qty{8.0}{N/m}, như trong @mod:cpl-two-masses. Tìm các tần số $f_1$ và $f_2$ của hai mode chuẩn, và chu kì phách khi chỉ một vật bắt đầu dao động.
:::

::: exercise exr:cpl-start-31 {level=2 kind=derivation}
Các vật của @ex:cpl-modes bắt đầu từ trạng thái nghỉ với $x_1 = \qty{3.0}{cm}$ và $x_2 = \qty{1.0}{cm}$. (a) Tìm $q_1(0)$ và $q_2(0)$, và viết $x_1(t)$ và $x_2(t)$ thành tổng của hai mode. (b) Độ dịch chuyển lớn nhất mà vật 2 có thể đạt tới là bao nhiêu? (c) Vật 1 có thể đứng yên tại $x_1 = 0$ trong trọn một lần lắc không? Giải thích bằng biên độ của hai mode.
:::

::: exercise exr:cpl-trace {level=2 kind=data}
@fig:cpl-exr-trace là bản ghi độ dịch chuyển của một trong hai con lắc liên kết giống nhau, khi chỉ con lắc này bắt đầu dao động. (a) Đọc chu kì của các dao động nhanh và chu kì phách từ bản ghi. (b) Tìm $\bar\omega$ và $\omega_2 - \omega_1$, rồi tìm $\omega_1$ và $\omega_2$. (c) Tìm tỉ số liên kết $\varepsilon$ và chiều dài của các con lắc.
:::

::: figure fig:cpl-exr-trace {fig=m2-04-exr-trace width=1}
Độ dịch chuyển $x_1$ của một con lắc theo thời gian, trong \qty{90}{s} (@exr:cpl-trace).
:::

::: exercise exr:cpl-hanging {level=2 kind=derivation}
Hai vật khối lượng $m$ treo thành một hàng từ trần nhà: một lò xo $k$ giữ vật trên, và một lò xo $k$ thứ hai treo vật dưới vào vật trên (@fig:cpl-exr-hanging). Các vật chỉ chuyển động lên và xuống. (a) Giải thích tại sao trọng lực làm thay đổi các vị trí cân bằng mà không làm thay đổi chuyển động quanh chúng. (b) Viết $\mathsf{K}$, và tìm các tần số chuẩn dưới dạng bội số của $\sqrt{k/m}$. (c) Tìm dạng của mỗi mode, và vẽ nó.
:::

::: figure fig:cpl-exr-hanging {fig=m2-04-exr-hanging width=0.5}
Hai vật treo trên hai lò xo thành một hàng (@exr:cpl-hanging).
:::

::: exercise exr:cpl-spring-pendulums {level=1 kind=computation}
Hai con lắc dài \qty{0.40}{m} với quả nặng \qty{0.25}{kg} được nối bằng một lò xo yếu có $k_\mathrm{c} = \qty{0.10}{N/m}$ giữa hai quả nặng. Tìm tỉ số liên kết $\varepsilon$, hai tần số góc chuẩn và chu kì phách. Một con lắc thực hiện bao nhiêu dao động trong một chu kì phách?
:::

::: exercise exr:cpl-config-read {level=1 kind=data}
@fig:cpl-exr-config cho ba đường đi của hai vật liên kết giống nhau trong mặt phẳng của $x_1$ và $x_2$, mỗi đường trong một thời gian dài. (a) Với mỗi đường đi, cho biết những mode chuẩn nào có mặt. (b) Với đường đi (c), đọc biên độ của $q_1$ và $q_2$. (c) Tỉ số liên kết là $\varepsilon = 0.20$. Phần năng lượng của đường đi (c) nằm trong mode 2 là bao nhiêu?
:::

::: figure fig:cpl-exr-config {fig=m2-04-exr-config width=1}
Ba đường đi trong mặt phẳng của $x_1$ và $x_2$, theo cm (@exr:cpl-config-read). Các đường nét đứt là các đường chéo.
:::

## Bài toán trị riêng

::: exercise exr:cpl-unequal-springs {level=2 kind=derivation}
Hai vật khối lượng $m$ có các lò xo ngoài với độ cứng khác nhau $k_1$ và $k_2$, và một lò xo liên kết $k_\mathrm{c}$. (a) Chứng minh rằng các tần số chuẩn tuân theo
$$ \omega^2 = \frac{k_1 + k_2 + 2k_\mathrm{c} \pm \sqrt{(k_1 - k_2)^2 + 4k_\mathrm{c}^2}}{2m} . $$
(b) Kiểm tra rằng kết quả cho @eq:cpl-mode-1 và @eq:cpl-mode-2 khi $k_1 = k_2$. (c) Kết quả cho gì khi $k_\mathrm{c} = 0$?
:::

::: exercise exr:cpl-decompose {level=2 kind=computation}
Các vật của @ex:cpl-unequal bắt đầu từ trạng thái nghỉ với $x_1 = \qty{1.0}{cm}$ và $x_2 = 0$. (a) Dùng @eq:cpl-coefficients để tìm biên độ $c_1$ và $c_2$ của hai mode. (b) Viết $x_2(t)$, và tìm độ dịch chuyển lớn nhất mà vật 2 có thể đạt tới.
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

::: exercise exr:cpl-damped-beats {level=2 kind=data}
@fig:cpl-exr-damped là bản ghi của một trong hai con lắc liên kết giống nhau trong không khí, khi chỉ con lắc này bắt đầu dao động. (a) Đọc chu kì phách, chu kì của các dao động nhanh, và dao động lớn nhất trong mỗi chu kì phách của ba chu kì phách đầu tiên. (b) Tìm hệ số phẩm chất $Q$ của các con lắc từ sự giảm của các dao động lớn nhất này. (c) Tìm tỉ số liên kết $\varepsilon$. (d) Sau bao nhiêu chu kì phách thì dao động giảm xuống còn $1/e$ so với lúc đầu?
:::

::: figure fig:cpl-exr-damped {fig=m2-04-exr-damped width=1}
Độ dịch chuyển $x_1$ của một con lắc trong không khí theo thời gian, trong \qty{120}{s} (@exr:cpl-damped-beats).
:::

## Phân tử

::: exercise exr:cpl-co2-k {level=1 kind=computation}
Tìm độ cứng lò xo $k$ của các liên kết trong $\mathrm{CO_2}$ từ dao động co giãn phản đối xứng ở \qty{2349}{cm^-1} và @eq:cpl-co2, với $m_\mathrm{O} = \qty{16.0}{u}$ và $m_\mathrm{C} = \qty{12.0}{u}$. So sánh nó với giá trị từ dao động co giãn đối xứng trong @ex:cpl-co2. Sự chênh lệch cho bạn biết gì về mô hình?
:::

## Tránh giao cắt

::: exercise exr:cpl-avoided-data {level=2 kind=data}
Con lắc a có chiều dài \qty{1.00}{m}. Con lắc b được nối với nó bằng một lò xo yếu, và chiều dài $L_\mathrm{b}$ của nó được thay đổi theo từng bước từ 0,80 tới \qty{1.20}{m}. @fig:cpl-exr-avoided cho hai tần số chuẩn $f_+$ và $f_-$ ở mỗi bước. (a) Đọc khe nhỏ nhất giữa $f_+$ và $f_-$, và chiều dài tại đó nó xảy ra. (b) Dùng @eq:cpl-avoided để tìm tần số liên kết $\Omega_\mathrm{c}$ từ hai tần số ở khe nhỏ nhất. (c) Tìm tỉ số liên kết $\varepsilon = k_\mathrm{c}/k$ của hai con lắc khi chúng có cùng chiều dài.
:::

::: figure fig:cpl-exr-avoided {fig=m2-04-exr-avoided width=0.8}
Hai tần số chuẩn $f_+$ và $f_-$ của hai con lắc theo chiều dài $L_\mathrm{b}$ của con lắc b (@exr:cpl-avoided-data).
:::

## Bài thực hành

::: exercise exr:cpl-lab-design {level=3 kind=context}
Trong bài thực hành của @sec:cpl-coupled-pendulums, với $L = \qty{0.50}{m}$ và $D = \qty{1.20}{m}$, bạn muốn có chu kì phách \qty{60}{s}. Lấy độ chùng là $h = \qty{7.0}{cm}$ cho mọi vị trí của các nút buộc. (a) Khoảng cách $d$ nào giữa hai sợi chỉ cho chu kì phách này? (b) Nêu hai lí do vì sao chu kì phách năm phút là một lựa chọn kém cho bài thực hành này.
:::
