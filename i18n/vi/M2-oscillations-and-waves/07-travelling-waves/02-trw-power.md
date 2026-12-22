---
title: Công suất và cường độ
source: content/M2-oscillations-and-waves/07-travelling-waves/02-trw-power.md
source_hash: "a228ab8e"
translator: agent:m1ch10
reviewed_by: ""
---

Khi không có vòi chữa cháy, người ta đứng thành hàng và chuyền tay nhau những xô nước tới đám cháy. Không ai phải đi, mà nước vẫn tới nơi. Một sợi dây cũng chuyền năng lượng của @sec:trw-energy như vậy. Mỗi đoạn dây thực hiện công lên đoạn tiếp theo, nên giữa chúng phải có một lực. Trong mục này, ta tìm lực đó và tốc độ thực hiện công của nó, tức là công suất của sóng. Sau đó ta áp dụng ý tưởng này cho các sóng trong không gian.

## Lực mang năng lượng

Hãy nhìn một điểm $x$ của một sợi dây đang mang một sóng. Phần dây bên trái điểm đó kéo phần dây bên phải với lực căng $F_\mathrm{T}$, dọc theo sợi dây. Lực kéo này là lực duy nhất giữa hai phần, nên toàn bộ năng lượng chảy qua $x$ là công do nó thực hiện.

::: derivation der:trw-power (Công suất đi qua một điểm)
Tại $x$, sợi dây có độ dốc $\partial y/\partial x$. Lực kéo của phần bên trái tác dụng lên phần bên phải hướng dọc theo sợi dây, về phía bên trái. Thành phần của nó theo $x$ là $-F_\mathrm{T}$, và thành phần của nó theo $y$ là $-F_\mathrm{T}\,\partial y/\partial x$ với các độ dốc nhỏ (@fig:trw-end-force). Điểm đó chỉ chuyển động theo $y$, với vận tốc $\partial y/\partial t$. Công suất là lực nhân với vận tốc (@eq:power-force-velocity), nên phần bên trái thực hiện công lên phần bên phải với tốc độ
$$ P = -F_\mathrm{T}\,\frac{\partial y}{\partial x}\,\frac{\partial y}{\partial t} . $$ {#eq:trw-power}
Thành phần $-F_\mathrm{T}$ theo $x$ không thực hiện công, vì điểm đó không chuyển động theo $x$.
:::

::: lean der:trw-power
Lean lấy @eq:trw-power làm định nghĩa của $P$. Với $v \ne 0$, $F_\mathrm{T} = \mu v^2$ và một sóng $y = f(x - vt)$ có $f$ khả vi, nó chỉ ra rằng $P = v(u_K + u_U)$, tức là @eq:trw-power-u. Với $\omega \ne 0$ và sóng điều hòa $y = A\cos(\omega x/v - \omega t)$, nó tìm hai đạo hàm riêng. Với tích phân của Mathlib trong một chu kì từ một thời điểm đầu bất kì, nó chỉ ra @eq:trw-power-harmonic.
:::

**Công suất của sóng** $P$ tại một điểm là năng lượng mà sóng mang qua điểm đó trong mỗi giây.

::: figure fig:trw-end-force {fig=m2-07-end-force width=0.45}
Một xung chuyển động sang phải. Tại một điểm ở sườn trước của nó, phần dây bên trái kéo phần dây bên phải với lực căng, dọc theo sợi dây. Hãy so sánh hướng của thành phần thẳng đứng của lực kéo với hướng mà điểm đó chuyển động.
:::

Ở sườn trước của một xung chuyển động sang phải, sợi dây dốc xuống, nên $\partial y/\partial x < 0$, và lực kéo thẳng đứng $-F_\mathrm{T}\,\partial y/\partial x$ hướng lên. Điểm đó cũng chuyển động lên, vì xung sắp tới. Lực và vận tốc cùng hướng, nên $P > 0$ và [năng lượng chảy]{.idx key="dòng năng lượng trong sóng"} sang phải, cùng với xung. Ở sườn sau của xung, cả hai dấu đều đổi, và $P$ lại dương.

Với một sóng $y = f(x - vt)$ chuyển động sang phải, $\partial y/\partial t = -v\,\partial y/\partial x$, và @eq:trw-power trở thành $P = F_\mathrm{T}v\,(\partial y/\partial x)^2$. Theo @eq:trw-energy-equal, đó là
$$ P = v\,u . $$ {#eq:trw-power-u}
Có thể hình dung kết quả này một cách đơn giản. Năng lượng chuyển động cùng hình dạng, với tốc độ $v$. Trong thời gian $\mathrm{d}t$, năng lượng trên đoạn dài $v\,\mathrm{d}t$ đi qua điểm đó, và năng lượng này là $u\,v\,\mathrm{d}t$.

Với một sóng điều hòa, @eq:trw-energy-harmonic cho công suất trung bình
$$ \langle P \rangle = \frac12\,\mu v\,\omega^2 A^2 . $$ {#eq:trw-power-harmonic}
Công suất tăng theo bình phương của biên độ và theo bình phương của tần số.

::: example ex:trw-rope-power (Công suất của một sóng trên một sợi dây thừng)
Một sợi dây thừng có $\mu = \qty{0.20}{kg/m}$ được kéo với $F_\mathrm{T} = \qty{40}{N}$. Bạn rung đầu của nó lên xuống ở $f = \qty{5.0}{Hz}$ với biên độ $A = \qty{1.0}{cm}$. Sợi dây thừng dài, nên không có sóng nào quay lại. Tìm tốc độ truyền sóng, mật độ năng lượng dài trung bình và công suất trung bình mà bạn đưa vào sợi dây thừng.

*Lời giải.* Tốc độ truyền sóng là
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} = \sqrt{\frac{\qty{40}{N}}{\qty{0.20}{kg/m}}} = \qty{14.1}{m/s} . $$
Tần số góc là $\omega = 2\pi f = \qty{31.4}{rad/s}$. Theo @eq:trw-energy-harmonic,
$$ \langle u \rangle = \frac12\,(\qty{0.20}{kg/m})\,(\qty{31.4}{rad/s})^2\,(\qty{0.010}{m})^2 = \qty{9.86e-3}{J/m} . $$
Theo @eq:trw-power-u, công suất trung bình là
$$ \langle P \rangle = v\,\langle u \rangle = (\qty{14.1}{m/s})\,(\qty{9.86e-3}{J/m}) = \qty{0.139}{W} . $$
Tay bạn thực hiện công với tốc độ này. Sóng mang năng lượng ra xa tay bạn với tốc độ của sóng, và sợi dây thừng tích trữ \qty{9.86e-3}{J} trên mỗi mét mà sóng đã tới.
:::

@fig:trw-power-scaling cho thấy hai bình phương đó. Để gửi công suất gấp đôi dọc theo cùng sợi dây thừng, bạn có thể làm biên độ lớn hơn $\sqrt{2}$ lần, hoặc rung với tần số lớn hơn $\sqrt{2}$ lần. Một sợi dây thừng có lực căng lớn hơn hoặc mật độ khối lượng dài lớn hơn cũng nhận nhiều công suất hơn với cùng chuyển động, vì $\mu v = \sqrt{F_\mathrm{T}\mu}$. @sec:trw-impedance đặt tên cho tích này.

::: figure fig:trw-power-scaling {fig=m2-07-power-scaling width=1}
Công suất trung bình của sóng của @ex:trw-rope-power. (a) Theo biên độ, ở tần số của ví dụ. (b) Theo tần số, ở biên độ của ví dụ. Dấu chấm là ví dụ trong cả hai hình.
:::

## Cường độ

Một sóng trong không gian trải công suất của nó trên một diện tích. Âm thanh trong một ống trải nó trên mặt cắt của ống. **Cường độ sóng** là công suất đi qua một mặt vuông góc với sóng, trên một đơn vị diện tích của mặt đó:
$$ I = \frac{P}{S} . $$ {#eq:trw-intensity}
Đơn vị của nó là $\mathrm{W/m^2}$.

Một [sóng dọc trong một thanh]{.idx key="thanh!sóng dọc trong"} có diện tích mặt cắt $A_\mathrm{c}$ suy ra được từ sợi dây bằng hai thay đổi. Mật độ khối lượng dài $\mu$ trở thành $\rho A_\mathrm{c}$, và lực căng $F_\mathrm{T}$ trở thành $YA_\mathrm{c}$, sao cho tốc độ là $\sqrt{Y/\rho}$ như trong @eq:weq-rod-speed. Độ dịch chuyển bây giờ là đoạn $s$ mà mỗi lát dịch đi dọc theo thanh. Với các thay đổi này, @eq:trw-power-harmonic cho $\langle P \rangle = \tfrac12\rho A_\mathrm{c} v\,\omega^2 s_0^2$, trong đó $s_0$ là biên độ của độ dịch chuyển này. Chia cho $A_\mathrm{c}$:
$$ \langle I \rangle = \frac12\,\rho v\,\omega^2 s_0^2 . $$
Diện tích không còn trong công thức. Âm thanh trong không khí có cùng dạng, với khối lượng riêng của không khí và tốc độ âm thanh trong không khí. Một nguồn nhỏ trải công suất của nó trên [các mặt cầu ngày càng lớn]{.idx key="cường độ sóng!của một nguồn nhỏ"}, nên cường độ của nó giảm theo khoảng cách. Chương 11 tìm xem nó giảm như thế nào.

::: check chk:trw-power
1. Một sóng chuyển động sang trái, $y = g(x + vt)$. Chứng tỏ rằng @eq:trw-power cho $P < 0$, và nói dấu đó có nghĩa là gì.
2. Trong @ex:trw-rope-power, bạn tăng gấp đôi biên độ và giảm một nửa tần số. Tìm công suất trung bình mới.
3. Một sợi dây mang một xung sang phải. Ở đỉnh của xung, công suất đi qua sợi dây ở đó là bao nhiêu?
4. Một thanh thép mang một sóng dọc \qty{1.0}{kHz} với biên độ $s_0 = \qty{1.0e-9}{m}$. Thép có $\rho = \qty{7.85e3}{kg/m^3}$ và $v = \qty{5.05e3}{m/s}$. Tìm cường độ trung bình.
:::
