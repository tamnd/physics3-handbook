---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/solutions.md
source_hash: "5d357e3b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fsr-ready
1. $\int_0^{2\pi} (1 + \cos 2x)/2\,\mathrm{d}x = \pi$, vì hàm côsin có giá trị trung bình bằng không trên hai chu kì của nó.
2. $\cos(a - b) = \cos a\cos b + \sin a\sin b$ và $\cos(a + b) = \cos a\cos b - \sin a\sin b$. Trừ đẳng thức thứ hai khỏi đẳng thức thứ nhất: $\cos(a - b) - \cos(a + b) = 2\sin a\sin b$.
3. $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$.
4. $T = 1/\qty{50}{Hz} = \qty{20}{ms}$ và $\omega = 2\pi \times \qty{50}{Hz} = \qty{314}{rad/s}$.
5. Một cấp số nhân với công bội $1/4$: $1/(1 - 1/4) = 4/3$.
:::

::: answer chk:fsr-periodic
1. $f = 1/\qty{2.5}{ms} = \qty{400}{Hz}$, và hoạ âm bậc ba ở \qty{1200}{Hz}.
2. Có: cả hai số hạng lặp lại sau $2\pi/\omega$. Không: các tần số có tỉ số $\pi$, không phải là tỉ số của hai số nguyên, nên hai số hạng không bao giờ cùng lặp lại.
3. $A_1 = \sqrt{3^2 + 4^2} = 5$ và $\tan\varphi_1 = 4/3$, nên $\varphi_1 = 53{,}1^\circ$: $5\cos(\omega t - 53{,}1^\circ)$.
:::

::: answer chk:fsr-coefficients
1. $a_0$ bằng hai lần giá trị trung bình: $2 \times \qty{5}{V} \times 1/4 = \qty{2.5}{V}$.
2. Chẵn, vì $(-t)^2 = t^2$. Mọi $b_n$ đều bằng không.
3. $c_3 = (a_3 - ib_3)/2$, nên $a_3 = 0{,}4$ và $b_3 = 0{,}2$. $A_3 = \sqrt{0{,}16 + 0{,}04} = 0{,}447$.
:::

::: answer chk:fsr-three-waves
1. $S_3(0) = (8/\pi^2)(1 + 1/9) = 0{,}901$, nên sai số là $0{,}099$. Đây là sai số lớn nhất của $S_3$, tại góc nhọn.
2. Không có bước nhảy, vì một bước nhảy cho $1/n$. Cũng không có góc nhọn, vì một góc nhọn cho $1/n^2$. Độ dốc biến thiên trơn, nhưng độ cong nhảy.
3. Chỉ số hạng hằng số: $a_0/2$ đi từ 0 tới $-A$. Các hoạ âm giữ nguyên.
:::

::: answer chk:fsr-gibbs
1. Bước nhảy là \qty{4}{V}, nên độ vọt lố là $0{,}0895 \times \qty{4}{V} = \qty{0.36}{V}$, và đỉnh vào khoảng \qty{2.36}{V}.
2. $t = T/(2 \times 100) = \qty{10}{ms}/200 = \qty{50}{\micro s}$.
3. Không. Sóng tam giác không có bước nhảy, nên sai số của các tổng riêng của nó nhỏ đi ở mọi nơi khi $N$ tăng. Sai số lớn nhất của nó, tại các góc nhọn, tiến tới không.
:::

::: answer chk:fsr-power
1. $\overline{s^2} = 3^2 + 4^2/2 = \qty{17}{V^2}$, và công suất trung bình là $\qty{17}{V^2}/\qty{2}{\ohm} = \qty{8.5}{W}$.
2. $A_7/A_1 = 10^{-26/20} = 0{,}050$, vào khoảng $1/20$.
3. Tổng bỏ đi 1 phần trăm công suất, nên sai số hiệu dụng của nó bằng $\sqrt{0{,}01} = 0{,}10$ lần giá trị hiệu dụng của tín hiệu.
:::

::: answer chk:fsr-seasons
1. $A_1\cos(\omega t - \varphi_1)$ với $\tan\varphi_1 = 2{,}80/(-0{,}86)$ và $\cos\varphi_1 < 0$, nên $\varphi_1 = 107^\circ$. Đỉnh ở $107/360$ của một năm, 3,6 tháng sau đầu năm, vào giữa tháng Tư.
2. Chỉ hoạ âm bậc 1. Với hoạ âm bậc 2, hàm côsin bằng không tại cả 4 mẫu, nên bạn tìm được $b_2$ nhưng không tìm được $a_2$. Mỗi hoạ âm bậc cao hơn có các mẫu trùng với các mẫu của một hoạ âm bậc thấp hơn.
3. Mức tăng không tuần hoàn. Trong mỗi năm nó là một đoạn dốc cao khoảng \qty{2.5}{µmol/mol}, và với các hoạ âm có chu kì một năm, nó giống một sóng răng cưa. Nó sẽ làm $b_1$ thay đổi khoảng \qty{0.8}{µmol/mol}, và góp một phần nhỏ vào mỗi hoạ âm.
:::

## Tín hiệu và các hệ số

::: answer exr:fsr-harmonics
(a) $T = \qty{20}{ms}$ và $f = \qty{50}{Hz}$. (b) Hoạ âm bậc 1 với $A_1 = \qty{3}{V}$, $\varphi_1 = 0$, và hoạ âm bậc 3 với $A_3 = \qty{4}{V}$, $\varphi_3 = 90^\circ$. (c) $\overline{s^2} = \qty{16.5}{V^2}$ và \qty{1.65}{W}.
:::

::: solution exr:fsr-harmonics
(a) $100\pi t = \omega t$ cho $\omega = \qty{314}{rad/s}$, $f = \qty{50}{Hz}$ và $T = \qty{20}{ms}$. Số hạng $300\pi t$ là $3\omega t$.

(b) Hằng số là $a_0/2 = \qty{2}{V}$. Hoạ âm bậc 1 có $a_1 = 3$ và $b_1 = 0$, nên $A_1 = \qty{3}{V}$ và $\varphi_1 = 0$. Hoạ âm bậc 3 có $a_3 = 0$ và $b_3 = 4$, nên $A_3 = \qty{4}{V}$ và $\varphi_3 = 90^\circ$: $4\sin 3\omega t = 4\cos(3\omega t - 90^\circ)$. Hoạ âm bậc 2 vắng mặt.

(c) Theo @eq:fsr-parseval, $\overline{s^2} = 2^2 + 3^2/2 + 4^2/2 = \qty{16.5}{V^2}$. Công suất trung bình là $\overline{s^2}/R = \qty{1.65}{W}$.
:::

::: answer exr:fsr-missing-fundamental
(a) \qty{10}{ms}. (b) Các hoạ âm bậc 2, 3 và 4 của \qty{100}{Hz}. (c) Chu kì.
:::

::: solution exr:fsr-missing-fundamental
(a) Các sóng sin lặp lại sau \qty{5}{ms}, \qty{3.33}{ms} và \qty{2.5}{ms}. Lần đầu tiên cả ba cùng lặp lại là sau \qty{10}{ms}, bằng 2, 3 và 4 chu kì của chúng.

(b) Tổng có chu kì \qty{10}{ms}, nên tần số cơ bản của nó là \qty{100}{Hz}, và ba sóng sin là các hoạ âm bậc 2, 3 và 4 của nó. Hoạ âm bậc 1 có biên độ bằng không.

(c) Tai cảm nhận chu kì \qty{10}{ms} của âm thành độ cao \qty{100}{Hz}. Độ cao không phải là thành phần thấp nhất, ở đây là \qty{200}{Hz}, và cũng không phải thành phần cao nhất. Loa nhỏ trong điện thoại dựa vào điều này: nó không phát được tần số cơ bản thấp của giọng nam, nhưng bạn vẫn nghe giọng nói ở đúng độ cao của nó.
:::

::: answer exr:fsr-full-wave
(a) $T = \qty{10}{ms}$, $f = \qty{100}{Hz}$. (b) Chẵn, nên mọi $b_n = 0$. (c) $a_1 = -0{,}424\,V_0$, $a_2 = -0{,}085\,V_0$. (d) $8/\pi^2 = 81$ phần trăm.
:::

::: solution exr:fsr-full-wave
(a) Các vòm lặp lại sau mỗi nửa chu kì của điện lưới: $T = \qty{10}{ms}$, nên tần số cơ bản của điện áp ra là \qty{100}{Hz}.

(b) $\lvert\sin(-x)\rvert = \lvert\sin x\rvert$, nên điện áp ra là hàm chẵn, và mọi $b_n$ đều bằng không.

(c) Với $x = \omega_0 t$ và $\omega_0 = 2\pi \times \qty{50}{Hz}$, một chu kì của điện áp ra là $0 < x < \pi$, và ở đó $\lvert\sin x\rvert = \sin x$. Giá trị trung bình là $(1/\pi)\int_0^\pi V_0\sin x\,\mathrm{d}x = 2V_0/\pi = 0{,}637\,V_0$. Hoạ âm bậc $n$ của điện áp ra là $\cos 2nx$, nên
$$ a_n = \frac{2}{\pi}\int_0^\pi V_0\sin x\cos 2nx\,\mathrm{d}x = \frac{V_0}{\pi}\int_0^\pi \left[\sin(1 + 2n)x + \sin(1 - 2n)x\right]\mathrm{d}x = \frac{V_0}{\pi}\left(\frac{2}{1 + 2n} + \frac{2}{1 - 2n}\right) = -\frac{4V_0}{\pi(4n^2 - 1)} . $$
Vậy $a_1 = -4V_0/(3\pi) = -0{,}424\,V_0$ ở \qty{100}{Hz} và $a_2 = -4V_0/(15\pi) = -0{,}085\,V_0$ ở \qty{200}{Hz}.

(d) $\overline{s^2} = V_0^2/2$, và hằng số cho $(2V_0/\pi)^2 = 0{,}405\,V_0^2$. Đó là $8/\pi^2 = 81$ phần trăm. Phần còn lại là độ gợn; một tụ điện đặt sau bộ chỉnh lưu làm nó nhỏ đi.
:::

::: answer exr:fsr-pulse
(b) $a_1 = 0{,}450\,A$, $a_2 = 0{,}318\,A$, $a_3 = 0{,}150\,A$, $a_4 = 0$. Các hoạ âm bậc 4, 8, 12, v.v. vắng mặt. (c) Chúng đều tiến gần tới $2A\tau/T$.
:::

::: solution exr:fsr-pulse
(a) Giá trị trung bình là $A\tau/T$, nên $a_0/2 = A\tau/T$. Tín hiệu là hàm chẵn, nên $b_n = 0$. Theo @eq:fsr-coefficients,
$$ a_n = \frac{2}{T}\int_{-\tau/2}^{\tau/2} A\cos n\omega t\,\mathrm{d}t = \frac{4A}{n\omega T}\sin\frac{n\omega\tau}{2} = \frac{2A}{n\pi}\sin\frac{n\pi\tau}{T} . $$

(b) Với $\tau/T = 1/4$: $a_1 = (2A/\pi)\sin 45^\circ = 0{,}450\,A$, $a_2 = (A/\pi)\sin 90^\circ = 0{,}318\,A$, $a_3 = (2A/(3\pi))\sin 135^\circ = 0{,}150\,A$, và $a_4 = (A/(2\pi))\sin 180^\circ = 0$. Mọi hoạ âm có bậc $n$ là bội của 4 đều vắng mặt.

(c) Khi $n\pi\tau/T$ nhỏ hơn 1 rất nhiều, $\sin(n\pi\tau/T)$ gần bằng $n\pi\tau/T$, nên $a_n$ gần bằng $2A\tau/T$ với các hoạ âm đầu tiên. Một xung hẹp có phổ phẳng tới khoảng hoạ âm bậc $T/\tau$. Vì thế một tiếng tách ngắn và gọn chứa mọi tần số.
:::

::: answer exr:fsr-shifted-square
(b) $u(t) = (4A/\pi)(\cos\omega t - \tfrac{1}{3}\cos 3\omega t + \tfrac{1}{5}\cos 5\omega t - \dots)$. (c) Cùng các biên độ $4A/(n\pi)$; các pha thay đổi.
:::

::: solution exr:fsr-shifted-square
(a) $u$ bằng $+A$ với $-T/4 < t < T/4$ và bằng $-A$ với $T/4 < t < 3T/4$, nên nó đối xứng qua $t = 0$.

(b) $\sin n\omega(t + T/4) = \sin(n\omega t + n\pi/2)$. Với $n$ lẻ, biểu thức này là $\cos n\omega t$ nếu $n = 1, 5, 9, \dots$ và là $-\cos n\omega t$ nếu $n = 3, 7, 11, \dots$ Vậy
$$ u(t) = \frac{4A}{\pi}\left(\cos\omega t - \frac{1}{3}\cos 3\omega t + \frac{1}{5}\cos 5\omega t - \dots\right) . $$

(c) Các biên độ như nhau, $4A/(n\pi)$, nên phổ vạch và công suất như nhau. Mỗi pha dời đi $n\pi/2$: khi tín hiệu dời theo thời gian một lượng $\Delta t$, pha của hoạ âm bậc $n$ dời đi $n\omega\,\Delta t$.
:::

::: answer exr:fsr-triangle-direct
$a_n = 8A/(n\pi)^2$ với $n$ lẻ và bằng 0 với $n \ge 2$ chẵn, như trong @eq:fsr-triangle-series.
:::

::: solution exr:fsr-triangle-direct
Sóng là hàm chẵn, nên $a_n = (4/T)\int_0^{T/2} s(t)\cos n\omega t\,\mathrm{d}t$, với $s = A(1 - 4t/T)$. Tích phân từng phần,
$$ \int_0^{T/2} A\left(1 - \frac{4t}{T}\right)\cos n\omega t\,\mathrm{d}t = \left[A\left(1 - \frac{4t}{T}\right)\frac{\sin n\omega t}{n\omega}\right]_0^{T/2} + \frac{4A}{T}\int_0^{T/2}\frac{\sin n\omega t}{n\omega}\,\mathrm{d}t . $$
Biểu thức trong ngoặc bằng không ở cả hai đầu. Tích phân bằng $(1 - \cos n\pi)/(n\omega)^2$. Với $\omega T = 2\pi$,
$$ a_n = \frac{4}{T} \times \frac{4A}{T} \times \frac{1 - \cos n\pi}{n^2\omega^2} = \frac{4A\,(1 - \cos n\pi)}{n^2\pi^2} . $$
Với $n$ lẻ, $1 - \cos n\pi = 2$ và $a_n = 8A/(n\pi)^2$. Với $n$ chẵn, nó bằng 0. Giá trị trung bình của sóng bằng không, nên $a_0 = 0$.
:::

::: answer exr:fsr-sawtooth
(a) $b_n = (-1)^{n+1}\,2A/(n\pi)$. (b) $\pi/4$. (c) Đó là trung bình của $A$ và $-A$ tại bước nhảy.
:::

::: solution exr:fsr-sawtooth
(a) Sóng là hàm lẻ, nên $b_n = (4/T)\int_0^{T/2}(2At/T)\sin n\omega t\,\mathrm{d}t$. Tích phân từng phần,
$$ \int_0^{T/2} t\sin n\omega t\,\mathrm{d}t = \left[-\frac{t\cos n\omega t}{n\omega}\right]_0^{T/2} + \int_0^{T/2}\frac{\cos n\omega t}{n\omega}\,\mathrm{d}t = -\frac{T\cos n\pi}{2n\omega} + 0 . $$
Vậy $b_n = (8A/T^2)(-T\cos n\pi)/(2n\omega) = -2A\cos n\pi/(n\pi) = (-1)^{n+1}\,2A/(n\pi)$.

(b) Tại $t = T/4$ sóng bằng $A/2$, và $\sin(n\pi/2)$ là $1, 0, -1, 0, \dots$ Chuỗi cho $A/2 = (2A/\pi)(1 - 1/3 + 1/5 - \dots)$, nên tổng là $\pi/4$, đúng như kết quả từ sóng vuông ở @sec:fsr-three-waves.

(c) Tại $t = T/2$ mỗi $\sin n\pi$ đều bằng không. Sóng nhảy ở đó từ $A$ xuống $-A$, và chuỗi cho trung bình của hai phía.
:::

## Sự hội tụ, độ vọt lố và công suất

::: answer exr:fsr-parabola
(b) $\pi^2/6 = 1{,}645$. (c) $\pi^4/90 = 1{,}0823$. (d) Các góc nhọn tại $t = \pm\pi$.
:::

::: solution exr:fsr-parabola
(a) Giá trị trung bình của $t^2$ trên $-\pi < t < \pi$ là $\pi^2/3$, nên $a_0/2 = \pi^2/3$. Tín hiệu là hàm chẵn, nên $b_n = 0$, và $a_n = (2/\pi)\int_0^\pi t^2\cos nt\,\mathrm{d}t$. Tích phân từng phần hai lần:
$$ \int_0^\pi t^2\cos nt\,\mathrm{d}t = \left[\frac{t^2\sin nt}{n}\right]_0^\pi - \frac{2}{n}\int_0^\pi t\sin nt\,\mathrm{d}t = 0 - \frac{2}{n} \times \left(-\frac{\pi\cos n\pi}{n}\right) = \frac{2\pi(-1)^n}{n^2} . $$
Vậy $a_n = 4(-1)^n/n^2$.

(b) Tại $t = \pi$, $\cos n\pi = (-1)^n$, nên mỗi số hạng là $4/n^2$: $\pi^2 = \pi^2/3 + 4\sum 1/n^2$, và $\sum 1/n^2 = \pi^2/6 = 1{,}645$.

(c) Giá trị trung bình của $s^2 = t^4$ là $\pi^4/5$. Theo @eq:fsr-parseval, $\pi^4/5 = \pi^4/9 + \tfrac{1}{2}\sum 16/n^4$, nên $\sum 1/n^4 = (\pi^4/5 - \pi^4/9)/8 = \pi^4/90 = 1{,}0823$.

(d) Tín hiệu không có bước nhảy, vì nó bằng $\pi^2$ ở cả hai phía của $t = \pi$. Nhưng độ dốc của nó nhảy ở đó từ $2\pi$ xuống $-2\pi$. Góc nhọn này cho tốc độ $1/n^2$.
:::

::: hint exr:fsr-parabola
Tín hiệu là hàm chẵn, nên chỉ còn các $a_n$. Với $a_n$, tích phân từng phần $t^2\cos nt$ hai lần, và dùng $\sin n\pi = 0$ và $\cos n\pi = (-1)^n$. Với (c), giá trị trung bình của $t^4$ trên một chu kì là $\pi^4/5$.
:::

::: answer exr:fsr-clipped
(a) Chỉ các hoạ âm sin bậc lẻ. (b) $-16{,}5$ dB. (c) Việc xén tạo ra những hoạ âm mà tín hiệu vào không có.
:::

::: solution exr:fsr-clipped
(a) Tín hiệu ra là hàm lẻ, $v(-t) = -v(t)$, nên nó chỉ có các hàm sin. Nó cũng có đối xứng nửa sóng, $v(t + T/2) = -v(t)$, nên nó chỉ có các hoạ âm bậc lẻ.

(b) $L_3 = 20\log_{10}(0{,}176/1{,}171) = 20\log_{10}0{,}150 = -16{,}5$ dB.

(c) Tín hiệu vào là một sóng sin thuần và không có hoạ âm nào khác. Tín hiệu ra bị xén có thêm các hoạ âm bậc 3, 5, 7 và cao hơn, mà một âm thuần không có. Với các đỉnh phẳng, nó gần với một sóng vuông hơn, nên nghe rè. Nếu đánh một hợp âm, nhiều hoạ âm của các nốt còn nghịch nhau.
:::

::: answer exr:fsr-phase
(a) $5/9 = 0{,}556$ cho cả hai. (b) $2\sqrt{2}/3 = 0{,}943$ cho $s_1$ và $4/3$ cho $s_2$. (c) $s_2$, lớn hơn $\sqrt{2} = 1{,}41$ lần. $s_1$ trông giống sóng vuông hơn.
:::

::: solution exr:fsr-phase
(a) Theo @eq:fsr-parseval, $\overline{s^2} = 1/2 + (1/3)^2/2 = 5/9$ cho cả hai. Dấu của một hoạ âm không làm thay đổi công suất của nó.

(b) Với $s_1$, đạo hàm là $\cos x + \cos 3x = 2\cos 2x\cos x$. Nó bằng không tại $x = \pi/4$ và $x = \pi/2$. $s_1(\pi/4) = (\sqrt{2}/2)(1 + 1/3) = 2\sqrt{2}/3 = 0{,}943$, và $s_1(\pi/2) = 1 - 1/3 = 2/3$, một chỗ trũng giữa hai đỉnh. Với $s_2$, cả hai hoạ âm đều có cực đại tại $x = \pi/2$, nên $s_2(\pi/2) = 1 + 1/3 = 4/3$.

(c) $s_2$ cần dải lớn gấp $(4/3)/(2\sqrt{2}/3) = \sqrt{2} = 1{,}41$ lần dải của $s_1$. $s_1$ có các dấu của @eq:fsr-square-series, nên nó là phần đầu của chuỗi sóng vuông. Hoạ âm bậc 3 của nó hạ phần giữa của đỉnh xuống và nâng hai bên của đỉnh lên, nên đỉnh phẳng hơn.
:::

::: answer exr:fsr-scope
(a) Các hoạ âm bậc 1 đến 9, ở 2 đến \qty{18}{MHz}. (b) Khoảng \qty{5.46}{V}, \qty{25}{ns} sau bước nhảy. (c) Đỉnh gần như không đổi, khoảng \qty{5.45}{V}, nhưng ở \qty{2.5}{ns} sau bước nhảy.
:::

::: solution exr:fsr-scope
(a) Các hoạ âm ở $2n$ MHz, và chỉ có các hoạ âm bậc lẻ. Dưới \qty{20}{MHz} là các bậc 1, 3, 5, 7 và 9.

(b) Với $N = 9$, độ vọt lố là 0,091 của bước nhảy, như trong @sec:fsr-gibbs: $0{,}091 \times \qty{5}{V} = \qty{0.46}{V}$, nên màn hình hiển thị khoảng \qty{5.46}{V}. Chu kì là \qty{0.5}{\micro s}, và đỉnh đầu tiên ở $T/(2 \times 10) = \qty{25}{ns}$ sau bước nhảy.

(c) Các hoạ âm tới bậc 99 đi qua. Độ vọt lố tiến gần tới giới hạn của nó, $0{,}0895 \times \qty{5}{V} = \qty{0.45}{V}$, nên đỉnh gần như không đổi. Nó ở $T/200 = \qty{2.5}{ns}$, gần bước nhảy hơn mười lần. Một máy hiện sóng thật không cắt dứt khoát như vậy, nên độ vọt lố trên màn hình nhỏ hơn trong mô hình này.
:::

::: answer exr:fsr-rms-error
(b) $N = 41$. (c) $N = 3$.
:::

::: solution exr:fsr-rms-error
(a) Giá trị trung bình của $s^2$ là $A^2$, và $s - S_N$ chỉ có các hoạ âm trên $N$. Theo @eq:fsr-parseval, trung bình bình phương của nó là tổng của $b_n^2/2 = 8A^2/(n\pi)^2$ trên các $n > N$ lẻ.

(b) Sai số hiệu dụng 10 phần trăm bỏ đi 1 phần trăm công suất: $4/(\pi^2 N) = 0{,}01$ cho $N = 40{,}5$, nên bạn cần các hoạ âm tới bậc 41. Tổng chính xác cho 0,098 với $N = 41$ và 0,101 với $N = 39$.

(c) Sóng tam giác có sai số 0,120 với $N = 1$ và 0,048 với $N = 3$. Vậy các hoạ âm bậc 1 và 3 là đủ. Các góc nhọn của sóng tam giác gây ra sai số nhỏ hơn nhiều so với các bước nhảy của sóng vuông.
:::

::: answer exr:fsr-decibel-spectrum
(a) $1/9$, $1/25$ và $1/49$: một sóng tam giác. (b) $A_2/A_1 = 0{,}01$: sóng đã mất một chút đối xứng nửa sóng.
:::

::: solution exr:fsr-decibel-spectrum
(a) $A_n/A_1 = 10^{L_n/20}$: $10^{-19{,}1/20} = 0{,}111 = 1/9$, $10^{-28{,}0/20} = 0{,}040 = 1/25$ và $10^{-33{,}8/20} = 0{,}020 = 1/49$. Chỉ có các hoạ âm bậc lẻ với $1/n^2$: đây là sóng tam giác.

(b) $A_2/A_1 = 10^{-40/20} = 0{,}01$. Một hoạ âm bậc chẵn có nghĩa là $s(t + T/2)$ không còn bằng $-s(t)$. Nửa sau của mỗi chu kì không còn đúng là nửa đầu lật ngược, chẳng hạn nếu sóng đi lên nhanh hơn đi xuống một chút.
:::

## Dữ liệu lấy mẫu

::: answer exr:fsr-sampled-orthogonality
(c) Với 12 mẫu mỗi năm, hoạ âm bậc 7 trông giống hoạ âm bậc 5 với dấu ngược lại, nên các tổng không phân biệt được chúng.
:::

::: solution exr:fsr-sampled-orthogonality
(a) Đặt $z = e^{2\pi i m/12}$. Khi đó $e^{2\pi i m t_k} = z^{k - 1/2}$, và tổng là $z^{1/2}(1 + z + \dots + z^{11}) = z^{1/2}(z^{12} - 1)/(z - 1)$. Ở đây $z^{12} = e^{2\pi i m} = 1$, và $z$ khác 1 với $m = 1, \dots, 11$, nên tổng bằng không. Phần thực của nó cho $\sum_k \cos(2\pi m t_k) = 0$, và phần ảo của nó cho $\sum_k \sin(2\pi m t_k) = 0$.

(b) $\cos A\cos B = \tfrac{1}{2}\left[\cos(A - B) + \cos(A + B)\right]$. Với $m \ne n$, các số $\lvert m - n\rvert$ và $m + n$ nằm từ 1 đến 9, nên theo (a) cả hai tổng đều bằng không. Với $m = n$, số hạng thứ nhất bằng $\tfrac{1}{2}$ tại mỗi mẫu, tổng cộng là 6, và tổng thứ hai bằng không vì $2n \le 10$.

(c) $2\pi \times 7t_k = 2\pi \times 12t_k - 2\pi \times 5t_k$, và $2\pi \times 12t_k = 2\pi k - \pi$. Vậy $\cos(2\pi \times 7t_k) = \cos(-\pi - 2\pi \times 5t_k) = -\cos(2\pi \times 5t_k)$. Một chuỗi số liệu có 12 mẫu mỗi năm không phân biệt được hoạ âm bậc 7 với hoạ âm bậc 5. Mọi hoạ âm bậc 7 trong không khí sẽ hiện ra trong $a_5$. Đây là hiện tượng chồng phổ, mà bạn sẽ gặp ở M2, Chương 9.
:::

::: answer exr:fsr-co2-quadratic
(a) $a = \qty{412.71}{µmol/mol}$, $b = \qty{2.458}{µmol/mol}$ mỗi năm và $c = \qty{0.0036}{µmol/mol}$ trên bình phương năm. (b) $A_1 = \qty{2.93}{µmol/mol}$ và $A_2 = \qty{0.96}{µmol/mol}$, như trước. (c) \qty{0.524}{µmol/mol}, so với \qty{0.525}{µmol/mol} với đường thẳng. (d) Không.
:::

::: solution exr:fsr-co2-quadratic
(a) Với $x$ từ $-4{,}96$ đến $4{,}96$, các phương trình chuẩn của @eq:mtx-normal, thêm một hàng và một cột cho $x^2$, có nghiệm $a = \qty{412.71}{µmol/mol}$, $b = \qty{2.458}{µmol/mol}$ mỗi năm và $c = \qty{0.0036}{µmol/mol}$ trên bình phương năm. Độ dốc tăng từ 2,42 lên 2,49 mỗi năm qua mười năm.

(b) Parabol khác đường thẳng ít hơn \qty{0.06}{µmol/mol}, và đây không phải là một chu kì hằng năm. Vậy $a_1 = -0{,}86$, $b_1 = 2{,}80$, $a_2 = 0{,}73$ và $b_2 = -0{,}63$ không đổi ở hai chữ số đầu: $A_1 = \qty{2.93}{µmol/mol}$ và $A_2 = \qty{0.96}{µmol/mol}$.

(c) Giá trị hiệu dụng của các phần dư là \qty{0.524}{µmol/mol}, so với \qty{0.525}{µmol/mol} với đường thẳng. Các phần dư trung bình của các năm là $-0{,}71$, $0{,}26$, $0{,}17$, $-0{,}32$, $0{,}17$, $0{,}27$, $0{,}01$, $-0{,}35$, $-0{,}27$ và $0{,}76$, tính bằng µmol/mol.

(d) Không. Trong ba mươi năm, mức tăng nhanh dần làm chuỗi số liệu cong lên thấy rõ, nhưng trong mười năm độ cong còn nhỏ. Các phần dư nhảy lên vào năm 2016 và năm 2024, và chúng giảm trong các năm ở giữa. Chúng cho thấy sự tăng nhanh hơn ở một số năm so với các năm khác.
:::

::: hint exr:fsr-co2-quadratic
Thêm cột thứ ba $x_i^2$ vào ma trận của phép khớp ở @eq:mtx-normal, và giải ba phương trình chuẩn. Với $x$ có tâm tại 2020, các tổng của các lũy thừa bậc lẻ của $x$ bằng không, nên $b$ là độ dốc của đường thẳng. Sau đó làm các bước của @ex:fsr-co2-cycle trên các phần dư mới.
:::

## Bài thực hành

::: answer exr:fsr-lab-predict
(a) $P_3/P_1 = 3{,}26$, tức là 10,3 dB. (b) Hoạ âm 3, ở \qty{600}{Hz}. (c) Cao hơn tỉ số đo được 1,8 phần trăm.
:::

::: solution exr:fsr-lab-predict
(a) Sóng vuông có $A_3/A_1 = 1/3$, và chuỗi đo nhân hoạ âm $n$ với $H_n$. Vậy $P_3/P_1 = (1/3)(H_3/H_1) = (1/3)(89{,}7/9{,}16) = 3{,}26$, và $20\log_{10} 3{,}26 = 10{,}3$ dB theo @eq:fsr-decibels.

(b) Các vạch đi theo $H_n/n$: 9,16; 29,9; 21,2 và 13,8 với $n = 1$, 3, 5 và 7. Hoạ âm 3 cao nhất, và hoạ âm cơ bản thấp nhất.

(c) Giá trị đo được $3{,}207(5)$ thấp hơn 3,26 là 1,8 phần trăm. Dự đoán dùng $H_3/H_1$, có sai số 2,0 phần trăm do độ tản mạn của các sóng sin, nên hai giá trị phù hợp nhau trong phạm vi một độ bất định.
:::

::: answer exr:fsr-lab-sawtooth
(a) Các vạch ở mọi bội của \qty{200}{Hz}. (b) $P_1 = 5{,}83$ và $P_3 = 19{,}0$, bằng một nửa các giá trị của sóng vuông. (c) Tỉ số bằng $H_3/(3H_1)$ cho cả hai. Ta phân biệt được chúng nhờ các vạch ở 400, 800 và \qty{1200}{Hz}, và nhờ độ cao chỉ bằng một nửa.
:::

::: solution exr:fsr-lab-sawtooth
(a) Sóng răng cưa không có đối xứng nửa sóng, nên nó có mọi hoạ âm, cả các hoạ âm chẵn. Các vạch ở 400, 800 và \qty{1200}{Hz} bây giờ mạnh bằng $1/n$ nhân với chuỗi đo, không thấp hơn 36 dB.

(b) $P_1 = (2/\pi) \times 9{,}16 = 5{,}83$ và $P_3 = 2/(3\pi) \times 89{,}7 = 19{,}0$. Sóng vuông cho $(4/\pi) \times 9{,}16 = 11{,}7$ và $4/(3\pi) \times 89{,}7 = 38{,}1$, gấp đôi, vì $4A/(n\pi)$ bằng hai lần $2A/(n\pi)$.

(c) Với cả hai sóng $\lvert b_3\rvert/\lvert b_1\rvert = 1/3$, nên $P_3/P_1 = H_3/(3H_1) = 3{,}26$. Chỉ với các vạch lẻ, bạn không phân biệt được hai sóng. Các vạch chẵn phân biệt được, và độ cao của hoạ âm cơ bản cũng vậy, nếu âm lượng giữ nguyên.
:::

::: answer exr:fsr-lab-bins
(a) \qty{85.3}{ms}, 17,07 chu kì. (b) 17,07; 51,2; 85,33 và 119,47 bước. (c) 0,997 và 0,867; số đọc của $P_7/P_1$ thấp đi 13 phần trăm. (d) Sóng sin ở mỗi tần số rơi vào cùng một chỗ giữa các điểm. (e) \qty{199.2}{Hz}.
:::

::: solution exr:fsr-lab-bins
(a) $4096/48000 = \qty{85.33}{ms}$, và $\qty{85.33}{ms} \times \qty{200}{Hz} = 17{,}07$ chu kì.

(b) Bước là $48000/4096 = \qty{11.71875}{Hz}$. Vậy \qty{200}{Hz} rơi vào $200 \times 4096/48000 = 17{,}07$ bước, và 600, 1000 và \qty{1400}{Hz} rơi vào 51,2; 85,33 và 119,47 bước.

(c) Ở \qty{200}{Hz}, $\delta = 0{,}07$ và thừa số là $0{,}997$. Ở \qty{1400}{Hz}, $\delta = 0{,}47$ và thừa số là $0{,}867$. Vậy số đọc của $P_7/P_1$ bằng $0{,}867/0{,}997 = 0{,}870$ lần giá trị đúng, tức là thấp đi 13 phần trăm.

(d) Sóng sin \qty{1400}{Hz} rơi vào cùng một chỗ, nên số đọc $H_7$ cũng thấp đi 13 phần trăm. Trong @eq:fsr-lab-ratio thừa số xuất hiện trong $P_7$ và trong $H_7$, nên nó bị triệt tiêu. Đáp ứng của loa, micro và căn phòng cũng triệt tiêu như vậy.

(e) Một âm đúng 17 bước, $17 \times 48000/4096 = \qty{199.2}{Hz}$, đặt hoạ âm $n$ lên điểm $17n$, nên $\delta = 0$ với mọi hoạ âm.
:::
