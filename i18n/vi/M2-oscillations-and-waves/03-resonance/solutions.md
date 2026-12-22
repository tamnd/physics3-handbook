---
title: Lời giải
source: content/M2-oscillations-and-waves/03-resonance/solutions.md
source_hash: "cc5af1b6"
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

::: answer chk:rsn-applications
1. Độ dời: $u = 5$, và @eq:rsn-seismometer cho $Z/X_\mathrm{g} = 0{,}9995$.
2. Không. Với $u = \qty{25}{Hz}/\qty{20}{Hz} = 1{,}25$, nhỏ hơn $\sqrt2$, @eq:rsn-transmissibility cho $T > 1$: 1,78 khi tắt dần yếu, 1,17 ngay cả với $Q = 1$. Các giá đỡ truyền đi lực lớn hơn lực mà máy bơm tạo ra.
3. Nó tách cộng hưởng thành hai đỉnh ở hai phía của $\omega_0$, cao như đỉnh cũ (@eq:rsn-tmd-split). Một lực cưỡng bức lệch khỏi $\omega_0$ vài phần trăm sẽ gặp một trong hai đỉnh. Cần một bộ giảm chấn nhớt trong bộ giảm chấn khối lượng để làm cả hai đỉnh thấp xuống.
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

::: answer exr:rsn-seismometer
(a) $Z = \qty{1.00}{\mu m}$. (b) $Z = \qty{0.193}{\mu m}$. (c) $\qty{1.58e-4}{m/s^2}$; $a/\omega_0^2 = \qty{0.198}{\mu m}$.
:::

::: solution exr:rsn-seismometer
(a) $u = \qty{20}{Hz}/\qty{4.5}{Hz} = 4{,}44$. Theo @eq:rsn-seismometer với $Q = 0{,}70$, $Z/X_\mathrm{g} = 19{,}75/\sqrt{18{,}75^2 + 40{,}3} = 0{,}998$, nên $Z = \qty{1.00}{\mu m}$. Máy thu địa chấn ghi lại độ dời của mặt đất.

(b) $u = \qty{2.0}{Hz}/\qty{4.5}{Hz} = 0{,}444$, nên $u^2 = 0{,}198$, và $Z/X_\mathrm{g} = 0{,}198/\sqrt{0{,}802^2 + 0{,}403} = 0{,}193$. Vậy $Z = \qty{0.193}{\mu m}$.

(c) Mặt đất có gia tốc $\omega^2X_\mathrm{g} = (2\pi\times\qty{2.0}{Hz})^2\times\qty{1.0e-6}{m} = \qty{1.58e-4}{m/s^2}$. Chia cho $\omega_0^2 = (2\pi\times\qty{4.5}{Hz})^2 = \qty{799}{1/s^2}$, nó cho $\qty{0.198}{\mu m}$, sai khác với (b) không quá 3 %. Dưới cộng hưởng, máy thu địa chấn làm việc như một gia tốc kế.
:::

::: answer exr:rsn-quartz-drift
(a) $9{,}26\times10^{-8}$; $\qty{0.24}{s}$. (b) $3{,}29\times10^{-7}$; $\qty{0.85}{s}$.
:::

::: solution exr:rsn-quartz-drift
(a) Theo @eq:rsn-quartz-phase, phần lệch là $u - 1 = 0{,}005/(2\times2{,}7\times10^4) = 9{,}26\times10^{-8}$. Trong 30 ngày, tức $\qty{2.59e6}{s}$, đồng hồ lệch $9{,}26\times10^{-8}\times\qty{2.59e6}{s} = \qty{0.24}{s}$.

(b) Với $Q = 7600$, phần lệch là $0{,}005/(2\times7600) = 3{,}29\times10^{-7}$, và đồng hồ lệch $\qty{0.85}{s}$ trong 30 ngày, gấp ba lần rưỡi. Một chiếc đồng hồ trong không khí sẽ cần một mạch điện tốt hơn.
:::

::: answer exr:rsn-mount
(a) $u = 4{,}82$, nên $f_0 = \qty{5.19}{Hz}$. (b) $\qty{3.19e3}{N/m}$ mỗi chân; độ lún $\qty{0.92}{cm}$. (c) $u = \sqrt{21}$, nên $f_0 = \qty{5.46}{Hz}$. (d) $T = 10{,}05$, gấp mười lần lực.
:::

::: solution exr:rsn-mount
(a) Cái quạt chạy ở $\qty{25}{Hz}$. Ta cần $T \le 0{,}05$ trong @eq:rsn-transmissibility với $Q = 10$. $T$ giảm khi $u$ tăng, và giải $T = 0{,}05$ bằng cách thử dần cho $u = 4{,}82$. Vậy $f_0 \le \qty{25}{Hz}/4{,}82 = \qty{5.19}{Hz}$.

(b) Độ cứng tổng là $k = m(2\pi f_0)^2 = \qty{12}{kg}\times(2\pi\times\qty{5.19}{Hz})^2 = \qty{1.28e4}{N/m}$, hay $\qty{3.19e3}{N/m}$ cho mỗi chân trong bốn chân. Độ lún là $m\const{g}/k = \qty{0.92}{cm}$.

(c) Khi không có tắt dần, $T = 1/(u^2 - 1) = 0{,}05$ cho $u^2 = 21$, $u = 4{,}58$ và $f_0 = \qty{5.46}{Hz}$. Sự tắt dần của cao su đòi hỏi một giá đỡ mềm hơn một chút.

(d) Ở $u = 1$, @eq:rsn-transmissibility cho $T = Q\sqrt{1 + 1/Q^2} = 10{,}05$. Khi cái quạt đi qua $\qty{5.19}{Hz}$, sàn chịu gấp mười lần lực của nó, nhưng lực của sự mất cân bằng ở tốc độ thấp đó chỉ bằng $(5{,}19/25)^2 = 4$ % lực ở tốc độ tối đa.
:::

::: answer exr:rsn-read-split
(a) $f_- = \qty{1.79}{Hz}$, $f_+ = \qty{2.24}{Hz}$; $f_-f_+ = \qty{4.01}{Hz^2}$. (b) $r = 0{,}05$. (c) $\qty{1.0}{t}$.
:::

::: solution exr:rsn-read-split
(a) Các đỉnh ở $\qty{1.79}{Hz}$ và $\qty{2.24}{Hz}$. Tích của chúng là $\qty{4.01}{Hz^2}$, so với $f_\mathrm{s}^2 = \qty{4.00}{Hz^2}$. Đây là $u_+^2u_-^2 = 1$ của @eq:rsn-tmd-split.

(b) Theo @eq:rsn-tmd-split, $u_+^2 - u_-^2 = 2\sqrt{r + r^2/4}$. Từ các số đọc, $(2{,}24^2 - 1{,}79^2)/2{,}00^2 = 0{,}453$, nên $\sqrt{r + r^2/4} = 0{,}227$ và $r + r^2/4 = 0{,}0514$. Vì $r^2/4$ nhỏ, $r \approx 0{,}051$, khoảng 0,05. Hình được vẽ với $r = 0{,}05$, cho các đỉnh ở 1,789 và $\qty{2.236}{Hz}$.

(c) $m_\mathrm{d} = rM = 0{,}05\times\qty{20}{t} = \qty{1.0}{t}$.
:::

::: answer exr:rsn-footbridge
(a) 22 người đi bộ. (b) $b/b_\mathrm{c} = 0{,}13$. (c) $Q = 3{,}8$.
:::

::: solution exr:rsn-footbridge
(a) Hệ số tắt dần là $\gamma = 4\pi f(b/b_\mathrm{c}) = 4\pi\times\qty{0.9}{Hz}\times0{,}005 = \qty{0.0565}{1/s}$. Theo @eq:rsn-walkers-limit, $N_\mathrm{L} = 2M\gamma/b_\mathrm{w} = 2\times\qty{6.0e4}{kg}\times\qty{0.0565}{1/s}/\qty{300}{N\,s/m} = 22{,}6$. Vậy 22 người đi bộ là an toàn, và người thứ 23 làm mode mất ổn định.

(b) Giải @eq:rsn-walkers-limit để tìm tỉ số tắt dần với $N_\mathrm{L} = 600$: $b/b_\mathrm{c} = N_\mathrm{L}b_\mathrm{w}/8\pi fM = 600\times\qty{300}{N\,s/m}/(8\pi\times\qty{0.9}{Hz}\times\qty{6.0e4}{kg}) = 0{,}133$, bằng 13 % của tắt dần tới hạn, gấp 27 lần cây cầu trần.

(c) $Q = 1/(2\times0{,}133) = 3{,}8$. Cây cầu phải trở thành một dao động tử kém, như Cầu Thiên niên kỉ với các bộ giảm chấn của nó.
:::

::: answer exr:rsn-flutter
(a) Khoảng $\qty{0.012}{1/s}$, 6 % mỗi chu kì. (b) $\gamma_\mathrm{eff} \approx \qty{-0.024}{1/s}$. (c) $\qty{0.030}{1/s}$, 16 % mỗi chu kì, $\gamma_\mathrm{eff} \approx \qty{-0.06}{1/s}$.
:::

::: hint exr:rsn-flutter
Một chuyển động tự do có biên độ $e^{-\gamma_\mathrm{eff}t/2}$, nên một chuyển động lớn dần có $\gamma_\mathrm{eff}$ âm. Sự lớn lên của nó từ $1^\circ$ tới $35^\circ$ trong thời gian $t$ cho tốc độ $\ln35/t$. Một chu kì ở $\qty{0.20}{Hz}$ kéo dài $\qty{5}{s}$.
:::

::: answer exr:rsn-glass-data
(a) Hệ số góc khoảng $\qty{-5.5}{1/s}$. (b) $Q \approx 700$ và $\Delta f \approx \qty{1.8}{Hz}$. (c) Chậm hơn nhiều so với $\pi\Delta f^2 \approx \qty{10}{Hz/s}$.
:::

::: solution exr:rsn-glass-data
(a) Các giá trị của $\ln a$ là $-0{,}025$, $-0{,}565$, $-1{,}106$, $-1{,}711$, $-2{,}241$, $-2{,}781$ và $-3{,}347$, và chúng nằm trên một đường thẳng. Đường thẳng khớp tốt nhất qua bảy điểm này có hệ số góc $\qty{-5.55}{1/s}$. Riêng hai điểm đầu cuối cho $(-3{,}347 + 0{,}025)/\qty{0.6}{s} = \qty{-5.54}{1/s}$.

(b) Hệ số góc bằng $-\gamma/2$, nên, như trong bài thực hành, $Q = \pi f_0/|\text{slope}| = \pi\times\qty{1240}{Hz}/\qty{5.55}{1/s} = 702$, trong đó slope là hệ số góc. Độ rộng là $\Delta f = f_0/Q = \qty{1.77}{Hz}$. 13 số đọc của bộ dữ liệu cho hệ số góc $\qty{-5.53}{1/s}$ và $Q = 704$. Mô hình tạo ra các số đọc đã đặt vào $Q = 700$.

(c) Theo @exr:rsn-sweep, lần quét phải chậm hơn nhiều so với $\pi\Delta f^2 = \pi\times(\qty{1.77}{Hz})^2 = \qty{9.8}{Hz/s}$. Chiếc li này có cộng hưởng rộng hơn chiếc li của bài thực hành và có thể được quét nhanh gấp bốn lần.
:::
