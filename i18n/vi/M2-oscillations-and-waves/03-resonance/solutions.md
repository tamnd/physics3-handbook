---
title: Lời giải
source: content/M2-oscillations-and-waves/03-resonance/solutions.md
source_hash: "95ae7c83"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsn-ready
1. $Q = \omega_0/\gamma = (\qty{20}{rad/s})/(\qty{0.50}{1/s}) = 40$. Biên độ tự do giảm theo $e^{-\gamma t/2}$, nên nó giảm đi $e$ lần sau $2/\gamma = \qty{4.0}{s}$.
2. $r = \sqrt{3^2 + 4^2} = 5$ và $\theta = \arctan(4/3) = \qty{0.927}{rad} = 53{,}1^\circ$, nên $3 + 4i = 5e^{0{,}927i}$.
3. $2e^{-i\pi/2}e^{i\omega t} = 2e^{i(\omega t - \pi/2)}$, có phần thực là $2\cos(\omega t - \pi/2) = 2\sin\omega t$.
4. $Fv = F_0v_0\cos\omega t\left(\cos\omega t\cos\varphi + \sin\omega t\sin\varphi\right)$, và giá trị trung bình của nó là $\tfrac12F_0v_0\cos\varphi$.
:::

::: answer chk:rsn-bridges
1. $X = a/(2\pi f)^2 = (\qty{1.0}{m/s^2})/(2\pi \times \qty{0.49}{Hz})^2 = \qty{0.11}{m}$, khoảng 11 cm về mỗi bên.
2. Cơ thể dịch sang trái một lần và sang phải một lần trong hai bước, nên lực đẩy lặp lại ở $\qty{0.90}{Hz}$.
3. $Q = 1/(2 \times 0{,}007) = 71$. Biên độ giảm đi $e$ lần trong thời gian $2/\gamma = 2Q/\omega_0$, tức là $Q/\pi = 23$ chu kì.
:::

::: answer chk:rsn-driven
1. $\dot{z} = \tilde{x}\,i\omega e^{i\omega t} = i\omega z$. Trong @eq:rsn-complex-amplitude, $F_0/m$ có đơn vị $\unit{m/s^2}$ và mẫu số có đơn vị $\unit{1/s^2}$, nên $\tilde{x}$ có đơn vị m.
2. Ở $0{,}5\,\omega_0$: $A = 1{,}32\,F_0/k$, $\delta = 9{,}5^\circ$. Ở $\omega_0$: $A = 4{,}0\,F_0/k$, $\delta = 90^\circ$. Ở $2\omega_0$: $A = 0{,}33\,F_0/k$, $\delta = 170{,}5^\circ$.
3. Không. Lúc bắt đầu chỉ thêm vào một chuyển động tự do, và chuyển động này tắt đi. Trạng thái ổn định là như nhau với mọi điều kiện ban đầu.
:::

::: answer chk:rsn-response
1. Do khối lượng chi phối, vì $\qty{5}{kHz}$ gấp một trăm lần $f_0$. Biên độ giảm theo $1/\omega^2$, nên nó giảm còn một phần tư khi tần số tăng gấp đôi.
2. Đỉnh ở $\omega_0\sqrt{1 - 1/8} = 0{,}935\,\omega_0$, và độ cao của nó là $2/\sqrt{1 - 1/16} = 2{,}07$ lần $F_0/k$.
3. Không thay đổi. Tại $\omega_0$, biên độ là $F_0/b\omega_0$, và cả $F_0$ lẫn $b$ đều tăng gấp đôi.
:::

::: answer chk:rsn-power
1. $P_\mathrm{max} = F_0^2/2b$, nên nó giảm một nửa, còn $\qty{1.0}{W}$.
2. $\Delta f = f_0/Q = \qty{2.2}{Hz}$, nên từ khoảng $\qty{438.9}{Hz}$ tới $\qty{441.1}{Hz}$.
3. Công suất tỉ lệ với $\omega^2A^2$, và $\omega$ hầu như không đổi trên một đỉnh nhọn. Vậy $A$ bằng $1/\sqrt{2} = 0{,}71$ giá trị của nó ở $\omega_0$.
:::

::: answer chk:rsn-transients
1. $2Q/\omega_0 = 200/(2\pi \times \qty{50}{Hz}) = \qty{0.64}{s}$.
2. $1/(\qty{1.00}{Hz} - \qty{0.95}{Hz}) = \qty{20}{s}$.
3. Khoảng $1/\Delta f = \qty{0.5}{s}$.
:::

## Bài tập

::: answer exr:rsn-units
(a) m. (b) W. (c) W.
:::

::: solution exr:rsn-units
(a) Trong @eq:rsn-complex-amplitude, tử số $F_0/m$ có đơn vị $\unit{N/kg} = \unit{m/s^2}$. Mỗi số hạng của mẫu số, $\omega_0^2$, $\omega^2$ và $\gamma\omega$, có đơn vị $\unit{1/s^2}$. Thương có đơn vị m.

(b) Trong @eq:rsn-power, $F_0^2/m$ có đơn vị $\unit{N^2/kg} = \unit{kg\,m^2/s^4}$. Phân số có $\unit{1/s^3}$ trên $\unit{1/s^4}$, tức đơn vị s. Tích có đơn vị $\unit{kg\,m^2/s^3} = \unit{J/s} = \unit{W}$.

(c) $b$ có đơn vị kg/s, nên $F_0^2/b$ có đơn vị $\unit{kg^2\,m^2/s^4}$ chia cho $\unit{kg/s}$, tức là $\unit{kg\,m^2/s^3} = \unit{W}$.
:::

::: answer exr:rsn-speaker
(a) $k = \qty{758}{N/m}$, $F_0/k = \qty{0.66}{mm}$. (b) $\qty{0.80}{mm}$ ở $24^\circ$; $\qty{0.99}{mm}$ ở $90^\circ$; $\qty{6.6}{\mu m}$ ở $176^\circ$. (c) Vùng do khối lượng chi phối.
:::

::: solution exr:rsn-speaker
(a) $\omega_0 = 2\pi \times \qty{40}{Hz} = \qty{251}{rad/s}$, nên $k = m\omega_0^2 = \qty{0.012}{kg} \times (\qty{251}{rad/s})^2 = \qty{758}{N/m}$, và $F_0/k = \qty{0.50}{N}/\qty{758}{N/m} = \qty{0.66}{mm}$.

(b) Theo @eq:rsn-scaled với $Q = 1{,}5$. Ở $\qty{20}{Hz}$, $u = 0{,}5$: $A/(F_0/k) = 1/\sqrt{0{,}5625 + 0{,}111} = 1{,}22$, nên $A = \qty{0.80}{mm}$, và $\tan\delta = 0{,}333/0{,}75$, $\delta = 24^\circ$. Ở $\qty{40}{Hz}$, $u = 1$: $A = Q\,F_0/k = \qty{0.99}{mm}$ và $\delta = 90^\circ$. Ở $\qty{400}{Hz}$, $u = 10$: $A/(F_0/k) = 1/\sqrt{99^2 + 44} = 0{,}0101$, nên $A = \qty{6.6}{\mu m}$, và $\tan\delta = 6{,}67/(-99)$, $\delta = 176^\circ$.

(c) Ở tần số gấp mười lần $f_0$, số hạng quán tính lớn gấp $u^2 = 100$ lần số hạng lò xo. Màng loa chuyển động như một khối lượng tự do, trong vùng do khối lượng chi phối.
:::

::: answer exr:rsn-read-phasor
(a) $\omega = 1{,}2\,\omega_0$, $Q = 5{,}0$. (b) $\delta = 151^\circ$. (c) $A = 2{,}0\,F_0/k$.
:::

::: solution exr:rsn-read-phasor
(a) Mũi tên lò xo có độ dài 1,00 và mũi tên quán tính 1,44, nên $\omega^2/\omega_0^2 = 1{,}44$ và $\omega = 1{,}2\,\omega_0$. Mũi tên lực cản có độ dài 0,24, bằng $\gamma\omega/\omega_0^2 = u/Q$. Vậy $Q = 1{,}2/0{,}24 = 5{,}0$.

(b) Mũi tên lực kết thúc tại $(-0{,}44; 0{,}24)$. Góc của nó so với trục thực, là phương của $\tilde{x}$, bằng $180^\circ - \arctan(0{,}24/0{,}44) = 180^\circ - 28{,}6^\circ = 151^\circ$. Đây là độ trễ. Kiểm tra: $\tan\delta = (u/Q)/(1 - u^2) = 0{,}24/(-0{,}44)$.

(c) Mũi tên lực có độ dài $\sqrt{0{,}44^2 + 0{,}24^2} = 0{,}50$, nên $F_0/(mA) = 0{,}50\,\omega_0^2$ và $A = F_0/(0{,}50\,m\omega_0^2) = 2{,}0\,F_0/k$.
:::

::: answer exr:rsn-peak-height
(a) $Q = 0{,}93$. (b) Ở $0{,}65\,\omega_0$. (c) Xem lời giải.
:::

::: solution exr:rsn-peak-height
(a) Theo @eq:rsn-peak, đỉnh bằng $Q/\sqrt{1 - 1/4Q^2}$ lần $F_0/k$. Cho nó bằng 1,1 rồi bình phương: $Q^2 = 1{,}21(1 - 1/4Q^2)$, hay $Q^4 - 1{,}21Q^2 + 0{,}3025 = 0$. Các nghiệm là $Q^2 = 0{,}857$ và $0{,}353$. Nghiệm thứ hai cho $Q < 1/\sqrt{2}$, khi đó không có đỉnh, nên $Q = \sqrt{0{,}857} = 0{,}93$.

(b) $\omega_\mathrm{peak} = \omega_0\sqrt{1 - 1/(2 \times 0{,}857)} = 0{,}65\,\omega_0$.

(c) Với $s = u^2$, $D(s) = (1 - s)^2 + s/Q^2$ có hệ số góc $D'(s) = -2(1 - s) + 1/Q^2$, tăng theo $s$. Tại $s = 0$, nó bằng $1/Q^2 - 2$, bằng không hoặc dương khi $Q \le 1/\sqrt{2}$. Khi đó $D$ tăng với mọi $s > 0$, và biên độ giảm từ giá trị $F_0/k$ của nó tại $\omega = 0$, không có đỉnh.
:::

::: answer exr:rsn-velocity-peak
(a) Biên độ vận tốc lớn nhất là $F_0/b$, tại $\omega_0$. (b) Xem lời giải.
:::

::: solution exr:rsn-velocity-peak
(a) Theo @eq:rsn-amplitude,
$$ \omega A = \frac{(F_0/m)\,\omega}{\sqrt{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}} = \frac{F_0/m}{\sqrt{(\omega_0^2/\omega - \omega)^2 + \gamma^2}} . $$
Số hạng thứ nhất dưới căn bằng không tại $\omega = \omega_0$ và dương ở mọi nơi khác, nên $\omega A$ lớn nhất ở đó, với giá trị $F_0/(m\gamma) = F_0/b$.

(b) Biên độ vận tốc bằng $1/\sqrt{2}$ giá trị đỉnh của nó khi căn bằng $\sqrt{2}\,\gamma$, tức là khi $(\omega_0^2/\omega - \omega)^2 = \gamma^2$. Nhân với $\omega^2$: $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$. Đây là điều kiện của các điểm nửa công suất. Điều đó là tất yếu, vì $\langle P\rangle = \tfrac12b(\omega A)^2$.
:::

::: answer exr:rsn-amplitude-only
$Q \approx 24$.
:::

::: solution exr:rsn-amplitude-only
Công suất tỉ lệ với $\omega^2A^2$, nên tỉ số của nó với giá trị đỉnh là $1{,}02^2 \times (8{,}5/12)^2 = 0{,}522$. Theo @eq:rsn-lorentzian,
$$ \frac{(\gamma/2)^2}{(0.02\,\omega_0)^2 + (\gamma/2)^2} = 0.522 , $$
nên $(\gamma/2)^2 \times 0{,}478 = 0{,}522 \times (0{,}02\,\omega_0)^2$, và $\gamma/2 = 1{,}045 \times 0{,}02\,\omega_0 = 0{,}0209\,\omega_0$. Khi đó $\gamma = 0{,}042\,\omega_0$ và $Q = \omega_0/\gamma = 24$. @eq:rsn-scaled chính xác cho $Q = 24{,}2$.
:::

::: answer exr:rsn-read-curve
(a) Khoảng $\qty{40}{mW}$ ở $\qty{3.00}{Hz}$. (b) Khoảng $\qty{2.88}{Hz}$ và $\qty{3.13}{Hz}$. (c) $\Delta f = \qty{0.25}{Hz}$, $Q = 12$. (d) $\gamma = \qty{1.6}{1/s}$.
:::

::: solution exr:rsn-read-curve
(a) Các điểm đạt đỉnh khoảng $\qty{40}{mW}$, ở $\qty{3.00}{Hz}$.

(b) Nửa đỉnh là $\qty{20}{mW}$. Đường cong đi qua các điểm cắt mức này ở khoảng $\qty{2.88}{Hz}$ và $\qty{3.13}{Hz}$.

(c) $\Delta f = \qty{3.13}{Hz} - \qty{2.88}{Hz} = \qty{0.25}{Hz}$, và theo @eq:rsn-q-width $Q = f_0/\Delta f = 3{,}00/0{,}25 = 12$.

(d) $\gamma = \Delta\omega = 2\pi\Delta f = 2\pi \times \qty{0.25}{Hz} = \qty{1.6}{1/s}$.
:::

::: answer exr:rsn-half-power-roots
(a) $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2/4} \pm \gamma/2$. (b), (c) Xem lời giải. (d) $1{,}105 - 0{,}905 = 0{,}200 = 1/Q$ và $0{,}905 \times 1{,}105 = 1{,}000$.
:::

::: solution exr:rsn-half-power-roots
(a) Theo @eq:rsn-power, $\langle P\rangle/P_\mathrm{max} = \gamma^2\omega^2/((\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2)$. Nó bằng $\tfrac12$ khi $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$, nên $\omega_0^2 - \omega^2 = \mp\gamma\omega$ và $\omega^2 \mp \gamma\omega - \omega_0^2 = 0$. Tích hai nghiệm của mỗi phương trình bậc hai là $-\omega_0^2 < 0$, nên mỗi phương trình có một nghiệm dương:
$$ \omega_\pm = \pm\frac{\gamma}{2} + \sqrt{\frac{\gamma^2}{4} + \omega_0^2} . $$

(b) $\omega_+ - \omega_- = \gamma/2 + \gamma/2 = \gamma$. Các căn bậc hai triệt tiêu nhau.

(c) $\omega_+\omega_- = \left(\sqrt{\omega_0^2 + \gamma^2/4}\right)^2 - (\gamma/2)^2 = \omega_0^2$.

(d) Với $Q = 5$, $\gamma = 0{,}2\,\omega_0$. Các điểm của @fig:rsn-power cách nhau $0{,}200\,\omega_0$, và tích của chúng là $0{,}905 \times 1{,}105 = 1{,}000$ theo đơn vị $\omega_0^2$.
:::

::: answer exr:rsn-stored-energy
(a) $\langle K\rangle/\langle U\rangle = \omega^2/\omega_0^2$. (b) $2\pi E/\Delta E = k/(b\omega_0) = Q$.
:::

::: hint exr:rsn-stored-energy
Viết $x = A\cos(\omega t - \delta)$ và $v = -\omega A\sin(\omega t - \delta)$, và dùng $\langle\cos^2\rangle = \langle\sin^2\rangle = \tfrac12$. Với (b), lực cưỡng bức cung cấp công suất trung bình $\tfrac12b\omega_0^2A^2$ trong một chu kì $2\pi/\omega_0$.
:::

::: answer exr:rsn-buildup-count
(a) $\qty{50}{mm}$. (b) $\qty{8.0}{s}$, 16 chu kì. (c) $\qty{3.1}{mm}$.
:::

::: solution exr:rsn-buildup-count
(a) Tại $\omega_0$, biên độ ổn định là $Q\,F_0/k = 50 \times \qty{1.0}{mm} = \qty{50}{mm}$.

(b) Theo @eq:rsn-rise-time, $t = 2Q/\omega_0 = 100/(2\pi \times \qty{2.0}{Hz}) = \qty{8.0}{s}$. Đó là $8{,}0 \times 2{,}0 = 16$ chu kì, hay $Q/\pi$.

(c) Lúc đầu, đường bao của @eq:rsn-buildup tăng theo $Q(F_0/k)\gamma t/2$. Trong một chu kì $2\pi/\omega_0$, lượng này là $Q(F_0/k)\pi\gamma/\omega_0 = \pi F_0/k = \qty{3.1}{mm}$.
:::

::: answer exr:rsn-read-beats
(a) $\qty{5.0}{s}$, nên lực cưỡng bức cách $f_0$ một khoảng $\qty{0.20}{Hz}$. (b) Khoảng $2{,}8\,F_0/k$, nên lực cưỡng bức ở $\qty{0.80}{Hz}$. (c) 8 chu kì trong $\qty{10}{s}$.
:::

::: solution exr:rsn-read-beats
(a) Các dao động lớn nhất ở gần 2,5, 7,5 và $\qty{12.5}{s}$, nên chu kì phách là $\qty{5.0}{s}$. Tần số phách là $|f - f_\mathrm{d}| = \qty{0.20}{Hz}$, và $f_\mathrm{d} \approx f_0$ với $Q = 25$. Vậy lực cưỡng bức ở $\qty{0.80}{Hz}$ hoặc $\qty{1.20}{Hz}$.

(b) Biên độ ổn định ở cuối là khoảng 2,8. Theo @eq:rsn-scaled với $Q = 25$, $u = 0{,}8$ cho $1/\sqrt{0{,}36^2 + 0{,}032^2} = 2{,}77$, và $u = 1{,}2$ cho $1/\sqrt{0{,}44^2 + 0{,}048^2} = 2{,}26$. Vậy lực cưỡng bức ở $\qty{0.80}{Hz}$.

(c) Từ 20 tới $\qty{30}{s}$, bản ghi có 8 cực đại, nên chuyển động ổn định có tần số $\qty{0.80}{Hz}$.
:::

::: answer exr:rsn-sweep
(a) Tốc độ phải nhỏ hơn nhiều so với $\pi\Delta f^2$. (b) $\pi\Delta f^2 = \qty{2.0}{Hz/s}$; với tốc độ an toàn $\qty{0.2}{Hz/s}$, lần quét mất $\qty{100}{s}$.
:::

::: hint exr:rsn-sweep
Lần quét với tốc độ $r$ dành thời gian $\Delta f/r$ bên trong độ rộng của cộng hưởng. So sánh nó với thời gian $2Q/\omega_0 = 1/(\pi\Delta f)$ mà biên độ cần để lớn lên, @eq:rsn-rise-time.
:::
