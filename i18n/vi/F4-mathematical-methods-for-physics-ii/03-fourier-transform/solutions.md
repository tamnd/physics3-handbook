---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/solutions.md
source_hash: "eaf2126f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ftr-ready
1. $\cos\omega_0 t = \tfrac{1}{2}e^{i\omega_0 t} + \tfrac{1}{2}e^{-i\omega_0 t}$.
2. $\bigl(e^{-i\omega a} - e^{i\omega a}\bigr)/(-i\omega) = 2\sin(\omega a)/\omega$.
3. Tại các bội của $1/\qty{4.0}{ms} = \qty{250}{Hz}$, nên các vạch cách nhau \qty{250}{Hz}. Một sóng vuông có nửa cao và nửa thấp bằng nhau chỉ có các họa âm lẻ, \qty{250}{Hz}, \qty{750}{Hz}, \qty{1250}{Hz} và cứ thế.
4. $1/(\gamma + i\omega)$.
5. $\pi e^{-2} = 0{,}425168$.
:::

::: answer chk:ftr-series-to-transform
1. Tại các bội của \qty{500}{Hz}; với chu kì \qty{20}{ms}, tại các bội của \qty{50}{Hz}.
2. Theo @ex:ftr-pulse-train, $c_n = \tfrac{1}{3}\sin(n\pi/3)/(n\pi/3)$, bằng không với $n = \pm 3$, $\pm 6$ và mọi bội khác không khác của $3$.
3. Theo @eq:ftr-real nó là liên hợp phức: $2/(1 - i) = 1 + i$, trong khi $2/(1 + i) = 1 - i$ tại \qty{1}{rad/s}.
4. $\tilde{g}(\nu)$ là biến đổi của cuốn sách này tại $\omega = 2\pi\nu$, nên $\tilde{f}(\omega) = \tilde{g}(\omega/2\pi)$.
:::

::: answer chk:ftr-pulses
1. $\tilde{f}(0) = \qty{2.0}{V} \times \qty{0.50}{ms} = \qty{1.0e-3}{V s}$, và không điểm đầu tiên nằm tại $1/\tau = \qty{2.0}{kHz}$.
2. Các bề rộng biến thiên như $1/\sigma$: khoảng \qty{1e9}{rad/s} và \qty{2.5e8}{rad/s}. Xung \qty{1}{ns} có phổ rộng gấp bốn lần.
3. $1/(\gamma + i\gamma) = (1 - i)/(2\gamma)$, có độ lớn $1/(\gamma\sqrt{2})$.
4. $1/\qty{3.2}{ns} = \qty{3.125e8}{rad/s}$, và theo tần số $\qty{3.125e8}{s^{-1}}/2\pi = \qty{49.7}{MHz}$.
:::

::: answer chk:ftr-rules
1. $e^{-i\omega\times\qty{2}{ms}}\,\tilde{f}(\omega)$; và $\tfrac{1}{2}\tilde{f}(\omega/2)$ với xung được phát nhanh gấp đôi, $f(2t)$.
2. $(i\omega)^2\tilde{f} = -\omega^2\tilde{f}$.
3. Tam giác có đáy \qty{2}{ms}. Biến đổi của nó là bình phương hàm sinc của xung chữ nhật, bằng không lần đầu tại \qty{1}{kHz}.
4. $2\pi \times \qty{2.0e-3}{V^2 s} = \qty{1.26e-2}{V^2 s}$, theo @eq:ftr-parseval, với $\omega$ tính bằng \unit{rad/s}.
:::

::: answer chk:ftr-widths
1. $\Delta\omega \ge 1/(2\Delta t) = \qty{2.5e11}{rad/s}$, và một xung Gauss đạt tới cận này.
2. Không: tích bằng $0{,}3$, dưới cận $0{,}5$.
3. Phổ của nó chỉ giảm như $1/\omega$, nên $\omega^2|\tilde{f}|^2$ không giảm khi $\omega$ lớn, và tích phân định nghĩa $\Delta\omega$ tăng không giới hạn.
4. Theo @eq:ftr-fwhm-product, $0{,}441/\qty{10}{THz} = \qty{44.1}{fs}$.
:::

::: answer chk:ftr-diffraction
1. Khoảng cách là $\lambda L/d$, nên tăng gấp đôi thành \qty{24}{mm}.
2. Sợi tóc để lại chùm tia trừ đi một khe. Chùm tia rộng, nên biến đổi của chùm hẹp và chỉ chiếu sáng phần giữa. Ở chỗ khác chỉ còn khe, và dấu trừ không làm đổi $|\tilde{a}|^2$.
3. Các bậc $\pm 3$, $\pm 6$ và mọi bội số khác không của 3.
4. Góc giảm một nửa, vì $\theta \approx \lambda/(\pi w)$.
:::

::: answer chk:ftr-sampling
1. $1/\qty{0.10}{ms} = \qty{10}{kHz}$.
2. Mọi tốc độ trên \qty{6}{kHz}.
3. $\qty{10}{kHz}/1000 = \qty{10}{Hz}$, tức nghịch đảo độ dài \qty{0.1}{s} của bản ghi.
4. Sai số là tổng các bản sao tại $\omega = 0$, và ở đó phổ Gauss gần như bằng không: $2e^{-2\pi^2} = 5{,}35 \times 10^{-9}$ với $T_\mathrm{s} = \sigma$.
:::

::: answer chk:ftr-hair-lab
1. Đặt sai tâm thì mọi $y_n$ cùng cộng thêm một lượng như nhau. Điều đó đổi tung độ gốc $a$ của đường khớp và giữ nguyên độ dốc.
2. $d = \lambda L/b$ tỉ lệ với $\lambda$, nên thành $\qty{71.8}{\mu m} \times 635/650 = \qty{70.2}{\mu m}$.
3. $\qty{650e-9}{m} \times \qty{4.0}{m}/\qty{71.8e-6}{m} = \qty{36.2}{mm}$.
:::

## Bài tập

::: answer exr:ftr-predict-check
(a) $\tilde{f}(\omega) = \tfrac{\tau}{2}\operatorname{sinc}\bigl((\omega - \omega_0)\tau/2\bigr) + \tfrac{\tau}{2}\operatorname{sinc}\bigl((\omega + \omega_0)\tau/2\bigr)$. (b) Tại \qty{0.5}{kHz} và \qty{1.5}{kHz} với đoạn âm \qty{2.0}{ms}; tại \qty{0.95}{kHz} và \qty{1.05}{kHz} với đoạn âm \qty{20}{ms}. (c) Đoạn âm ngắn, rộng gấp mười lần.
:::

::: solution exr:ftr-predict-check
(a) Đoạn âm là xung chữ nhật độ dài $\tau$ nhân với $\cos\omega_0 t$. Theo @eq:ftr-modulation biến đổi của nó là một nửa biến đổi @eq:ftr-rect của xung chữ nhật dời tới $+\omega_0$, cộng một nửa của nó dời tới $-\omega_0$:
$$ \tilde{f}(\omega) = \frac{\tau}{2}\operatorname{sinc}\frac{(\omega - \omega_0)\tau}{2} + \frac{\tau}{2}\operatorname{sinc}\frac{(\omega + \omega_0)\tau}{2} . $$

(b) Gần $+\omega_0$ số hạng thứ nhất chiếm ưu thế. Các không điểm đầu tiên của nó nằm tại $(\omega - \omega_0)\tau/2 = \pm\pi$, tức tại các tần số $\nu_0 \pm 1/\tau$. Với $\tau = \qty{2.0}{ms}$ đó là $\qty{1.0}{kHz} \pm \qty{0.5}{kHz}$, tức \qty{0.5}{kHz} và \qty{1.5}{kHz}; với $\tau = \qty{20}{ms}$, $\qty{1.0}{kHz} \pm \qty{0.05}{kHz}$, tức \qty{0.95}{kHz} và \qty{1.05}{kHz}. Mỗi đoạn âm chứa một số nguyên chu kì, $2\nu_0\tau$ là một số nguyên, và số hạng thứ hai bằng không tại cùng các điểm đó, nên đây là các không điểm chính xác của tổng.

(c) Không đoạn âm nào chỉ chứa \qty{1.0}{kHz}: bật một âm lên rồi tắt đi làm nó trải ra trên một dải. Thùy chính giữa của đoạn âm ngắn rộng \qty{1.0}{kHz} và của đoạn âm dài rộng \qty{0.1}{kHz}: đoạn âm ngắn hơn mười lần có dải rộng hơn mười lần. Chỉ một âm kéo dài mãi mãi mới có một tần số duy nhất.
:::

::: answer exr:ftr-train-lines
(a) \qty{100}{kHz}, $c_0 = \qty{1.0}{V}$ và $|c_1| = \qty{0.935}{V}$. (b) Các vạch tại các bội khác không của \qty{500}{kHz}. (c) \qty{50}{kHz} và $c_0 = \qty{0.50}{V}$.
:::

::: solution exr:ftr-train-lines
(a) Các vạch nằm tại các bội của $1/T = 1/\qty{10}{\mu s} = \qty{100}{kHz}$. Như trong @ex:ftr-pulse-train, với độ cao $\qty{5.0}{V}$ và $\tau/T = 0{,}2$,
$$ c_n = \qty{5.0}{V} \times 0.2 \times \frac{\sin(0.2n\pi)}{0.2n\pi} , $$
nên $c_0 = \qty{1.0}{V}$, trung bình của tín hiệu, và $c_1 = \qty{1.0}{V} \times \sin(\pi/5)/(\pi/5) = \qty{1.0}{V} \times 0{,}935489 = \qty{0.935}{V}$.

(b) $c_n = 0$ khi $0{,}2n\pi$ là một bội khác không của $\pi$, tức với $n = 5$, $10$ và cứ thế: các vạch tại \qty{500}{kHz}, \qty{1}{MHz}, \qty{1.5}{MHz} và các bội tiếp theo của \qty{500}{kHz}, những tần số mà một số nguyên chu kì của chúng vừa khít trong xung.

(c) Với $T = \qty{20}{\mu s}$ các vạch cách nhau \qty{50}{kHz}, và trung bình giảm một nửa còn $c_0 = \qty{0.50}{V}$. $Tc_n$ tại mỗi tần số vẫn giữ nguyên, theo @eq:ftr-lines.
:::

::: answer exr:ftr-two-sided
(a) $\tilde{f}(\omega) = 2\tau/(1 + \omega^2\tau^2)$. (b) Phép nghịch đảo trả lại $e^{-|t|/\tau}$. (c) Tại $\omega = \pm 1/\tau$.
:::

::: solution exr:ftr-two-sided
(a) Tách tích phân tại $0$:
$$ \tilde{f}(\omega) = \int_{-\infty}^{0} e^{t/\tau - i\omega t}\,\mathrm{d}t + \int_0^\infty e^{-t/\tau - i\omega t}\,\mathrm{d}t = \frac{1}{1/\tau - i\omega} + \frac{1}{1/\tau + i\omega} = \frac{2/\tau}{1/\tau^2 + \omega^2} = \frac{2\tau}{1 + \omega^2\tau^2} . $$
Nó là số thực và là hàm chẵn, như xung.

(b) Phép nghịch đảo @eq:ftr-inverse là $(1/2\pi)\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$. Phần lẻ $i\sin\omega t$ của hàm mũ cho không, vì $\tilde{f}$ là hàm chẵn. Viết $\tilde{f} = (2/\tau)/(\omega^2 + a^2)$ với $a = 1/\tau$, và dùng @eq:ctr-cos-integral với $\omega$ thay cho $x$ và $t$ thay cho $k$:
$$ \frac{1}{2\pi}\,\frac{2}{\tau}\int_{-\infty}^{\infty}\frac{\cos\omega t}{\omega^2 + a^2}\,\mathrm{d}\omega = \frac{1}{\pi\tau}\,\frac{\pi}{a}\,e^{-|t|a} = e^{-|t|/\tau} . $$

(c) $\tilde{f}$ bằng một nửa đỉnh $2\tau$ của nó khi $\omega^2\tau^2 = 1$, tại $\omega = \pm 1/\tau$.
:::

::: answer exr:ftr-sinc-integral
$\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$.
:::

::: solution exr:ftr-sinc-integral
(a) Hàm $e^{iz}/z$ giải tích ở mọi nơi trừ tại $0$, và đường đi vòng quanh $0$ ở phía trên, nên $0$ nằm ngoài miền mà nó bao quanh. Theo định lí Cauchy, tích phân khép kín bằng không.

(b) Trên nửa đường tròn lớn $z = Re^{i\theta}$, $|e^{iz}| = e^{-R\sin\theta}$, $|1/z| = 1/R$ và $|\mathrm{d}z| = R\,\mathrm{d}\theta$. Theo bổ đề Jordan @eq:ctr-jordan với $k = 1$, phần của nó không quá $R \times (1/R) \times \pi/R = \pi/R$, tiến về không.

(c) Trên nửa đường tròn nhỏ, $z = re^{i\theta}$ với $\theta$ từ $\pi$ tới $0$, và $e^{iz} \to 1$ khi $r$ co lại. Tích phân bằng $\int_\pi^0 (1/re^{i\theta})\,ire^{i\theta}\,\mathrm{d}\theta = i(0 - \pi) = -i\pi$.

(d) Hai đoạn của trục thực cho, khi $r$ co lại và $R$ tăng, $\int(\cos x + i\sin x)/x\,\mathrm{d}x$ trên trục bỏ đi điểm $0$. Phần cosin là hàm lẻ và hai đoạn của nó triệt tiêu nhau. Phần sin là $i\int\sin x/x\,\mathrm{d}x$. Vậy $i\int\sin x/x\,\mathrm{d}x - i\pi + 0 = 0$, và $\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$.
:::

::: answer exr:ftr-doppler
(a) \qty{425}{m/s} và \qty{0.722}{GHz}. (b) \qty{1.70}{GHz}, gấp 173 lần bề rộng tự nhiên \qty{9.80}{MHz}. (c) Hàm Gauss của @fig:ftr-gauss-path, không phải hàm Lorentz.
:::

::: solution exr:ftr-doppler
(a) Khối lượng là $22{,}99 \times \qty{1.6605e-27}{kg} = \qty{3.818e-26}{kg}$, và
$$ \sqrt{\frac{k_\mathrm{B}T}{m}} = \sqrt{\frac{\qty{1.381e-23}{J/K} \times \qty{500}{K}}{\qty{3.818e-26}{kg}}} = \qty{425}{m/s} . $$
Với $\nu_0 = \qty{5.0899e14}{Hz}$ từ @ex:ftr-sodium, độ dịch căn quân phương là $\nu_0 v/\const{c} = \qty{5.0899e14}{Hz} \times \qty{425.2}{m/s}/\qty{2.998e8}{m/s} = \qty{0.722}{GHz}$.

(b) Bề rộng toàn phần bằng $2\sqrt{2\ln 2} = 2{,}354820$ lần giá trị căn quân phương: $2{,}354820 \times \qty{0.722}{GHz} = \qty{1.70}{GHz}$. Bề rộng tự nhiên là \qty{9.80}{MHz}, nên bề rộng Doppler lớn hơn $1{,}700/0{,}00980 = 173$ lần. Trong một đèn, vạch tự nhiên bị che khuất; nó chỉ hiện ra ở các nguyên tử được làm lạnh hoặc chuyển động ngang qua hướng nhìn trong một chùm.

(c) Độ tản mát của các tốc độ là một phân bố Gauss, nên vạch là một hàm Gauss, giống như biến đổi trong hình (b) của @fig:ftr-gauss-path, với đuôi giảm nhanh hơn nhiều so với đuôi của hàm Lorentz của @fig:ftr-exp-lorentz.
:::

::: hint exr:ftr-gauss-ode
Ở (a), đạo hàm của $e^{-i\omega t}$ theo $\omega$ là $-it\,e^{-i\omega t}$. Ở (b), vế trái có biến đổi $i\omega\tilde{f}$ theo @eq:ftr-derivative, và vế phải có biến đổi $-(i/\sigma^2)\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$ theo (a).
:::

::: answer exr:ftr-gauss-ode
(b) $\mathrm{d}\tilde{f}/\mathrm{d}\omega = -\sigma^2\omega\tilde{f}$. (c) $\tilde{f} = \sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$, giống như @eq:ftr-gaussian.
:::

::: solution exr:ftr-gauss-ode
(a) Lấy đạo hàm dưới dấu tích phân:
$$ \frac{\mathrm{d}\tilde{f}}{\mathrm{d}\omega} = \int f(t)\,(-it)\,e^{-i\omega t}\,\mathrm{d}t = -i\int t f(t)\,e^{-i\omega t}\,\mathrm{d}t , $$
nên biến đổi của $tf$ là $\mathrm{d}\tilde{f}/\mathrm{d}\omega$ chia cho $-i$, tức $i\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$.

(b) Biến đổi của $f' = -tf/\sigma^2$ là
$$ i\omega\tilde{f} = -\frac{i}{\sigma^2}\,\frac{\mathrm{d}\tilde{f}}{\mathrm{d}\omega} , \qquad \frac{\mathrm{d}\tilde{f}}{\mathrm{d}\omega} = -\sigma^2\omega\,\tilde{f} . $$

(c) Phương trình tách biến được: $\mathrm{d}\tilde{f}/\tilde{f} = -\sigma^2\omega\,\mathrm{d}\omega$, nên $\ln\tilde{f} = -\sigma^2\omega^2/2 + C$, và $\tilde{f} = \tilde{f}(0)\,e^{-\sigma^2\omega^2/2}$. Giá trị $\tilde{f}(0) = \int e^{-t^2/2\sigma^2}\,\mathrm{d}t = \sigma\sqrt{2\pi}$ là tích phân Gauss, và kết quả là @eq:ftr-gaussian. Hàm Gauss giữ nguyên dạng của nó vì phương trình $f' = -tf/\sigma^2$ của nó có cùng dạng sau phép biến đổi: một đạo hàm trở thành một thừa số của biến, và một thừa số của biến trở thành một đạo hàm.
:::

::: answer exr:ftr-rules-practice
(a) $\sqrt{2\pi}\,e^{-\omega^2/2}e^{-3i\omega}$. (b) $\tfrac{1}{2}\sqrt{2\pi}\,e^{-\omega^2/8}$. (c) $\tfrac{1}{2}\sqrt{2\pi}\bigl(e^{-(\omega - 10)^2/2} + e^{-(\omega + 10)^2/2}\bigr)$. (d) $-i\omega\sqrt{2\pi}\,e^{-\omega^2/2}$.
:::

::: solution exr:ftr-rules-practice
(a) Theo phép dịch @eq:ftr-shift với $t_0 = 3$: $e^{-3i\omega}\tilde{g}(\omega)$. Độ lớn của nó bằng độ lớn của $\tilde{g}$, và pha của nó là $-3\omega$.

(b) Theo phép co giãn @eq:ftr-scaling với $a = 2$: $\tfrac{1}{2}\tilde{g}(\omega/2) = \tfrac{1}{2}\sqrt{2\pi}\,e^{-\omega^2/8}$, cao bằng một nửa và rộng gấp đôi.

(c) Theo quy tắc điều biến @eq:ftr-modulation với $\omega_0 = 10$: $\tfrac{1}{2}\tilde{g}(\omega - 10) + \tfrac{1}{2}\tilde{g}(\omega + 10)$, hai quả chuông cao bằng một nửa tại $\pm 10$.

(d) $tg = -g'$, vì $g' = -tg$. Theo @eq:ftr-derivative biến đổi của nó là $-i\omega\tilde{g} = -i\omega\sqrt{2\pi}\,e^{-\omega^2/2}$. Quy tắc của @exr:ftr-gauss-ode cho cùng kết quả: $i\,\mathrm{d}\tilde{g}/\mathrm{d}\omega = i(-\omega)\tilde{g}$.
:::

::: answer exr:ftr-mains-filter
(a) \qty{50}{Hz}, \qty{100}{Hz}, \qty{150}{Hz} và \qty{200}{Hz}, các bội của \qty{50}{Hz}. (b) $0{,}983632$, $0{,}935489$ và $0{,}636620$. (c) Nó lấy trung bình trong $1/\qty{60}{Hz} = \qty{16.7}{ms}$, hoặc trong một thời gian như \qty{100}{ms} chứa một số nguyên chu kì của cả hai.
:::

::: solution exr:ftr-mains-filter
(a) Hình bằng không tại \qty{50}{Hz}, \qty{100}{Hz}, \qty{150}{Hz} và \qty{200}{Hz}. Theo @ex:ftr-running-mean thừa số là $\operatorname{sinc}(\pi\nu\tau)$, bằng không khi $\nu\tau$ là một số nguyên khác không, tức tại các bội của $1/\tau = \qty{50}{Hz}$: điện lưới và mọi họa âm của nó. Trung bình trên một chu kì của một hàm sin bằng không, và trong một chu kì của điện lưới mỗi họa âm vừa khít một số nguyên lần.

(b) Với $\tau = \qty{0.020}{s}$, $\pi\nu\tau$ bằng $0{,}1\pi$, $0{,}2\pi$ và $0{,}5\pi$:
$$ \operatorname{sinc}(0.1\pi) = 0.983632 , \qquad \operatorname{sinc}(0.2\pi) = 0.935489 , \qquad \operatorname{sinc}(0.5\pi) = \frac{2}{\pi} = 0.636620 . $$
Hình cho $0{,}98$, $0{,}94$ và $0{,}64$ tại các tần số này. Một tín hiệu chậm đi qua gần như nguyên vẹn, và thừa số giảm khi tần số tiến gần tần số của điện lưới.

(c) Một phép lấy trung bình trong \qty{20}{ms} chứa $1{,}2$ chu kì của \qty{60}{Hz}, và thừa số ở đó là $|\operatorname{sinc}(1{,}2\pi)| = 0{,}156$, xa không. Một vôn kế cho \qty{60}{Hz} lấy trung bình trong \qty{16.7}{ms}, và một vôn kế làm cho cả hai lấy trung bình trong \qty{100}{ms}, khoảng thời gian chứa 5 chu kì của \qty{50}{Hz} và 6 chu kì của \qty{60}{Hz}.
:::

::: answer exr:ftr-main-lobe
(a) Phần năng lượng là $(2/\pi)\int_0^\pi(\sin x/x)^2\,\mathrm{d}x$. (b) $0{,}902711$, thiếu $1{,}1 \times 10^{-4}$ so với $0{,}902823$. (c) $a = 6{,}50$.
:::

::: solution exr:ftr-main-lobe
(a) Năng lượng là $\int|f|^2\,\mathrm{d}t = \tau$ với xung chữ nhật độ cao $1$. Trong thùy, theo @eq:ftr-parseval và @eq:ftr-rect, với $x = \omega\tau/2$ và $\mathrm{d}\omega = 2\,\mathrm{d}x/\tau$,
$$ \frac{1}{2\pi}\int_{-2\pi/\tau}^{2\pi/\tau}\tau^2\operatorname{sinc}^2\frac{\omega\tau}{2}\,\mathrm{d}\omega = \frac{\tau^2}{2\pi}\,\frac{2}{\tau}\int_{-\pi}^{\pi}\operatorname{sinc}^2x\,\mathrm{d}x = \frac{2\tau}{\pi}\int_0^\pi\operatorname{sinc}^2x\,\mathrm{d}x . $$
Chia cho $\tau$, phần năng lượng không phụ thuộc $\tau$.

(b) Với bước $h = \pi/6$, các giá trị của $\operatorname{sinc}^2x$ tại $x = 0$, $h$, $\ldots$, $6h$ là $1$, $0{,}911891$, $0{,}683918$, $0{,}405285$, $0{,}170979$, $0{,}036476$ và $0$. Quy tắc Simpson cho
$$ \frac{h}{3}\bigl(1 + 4(0.911891 + 0.405285 + 0.036476) + 2(0.683918 + 0.170979) + 0\bigr) = \frac{\pi}{18} \times 8.124399 = 1.417975 , $$
và phần năng lượng là $(2/\pi) \times 1{,}417975 = 0{,}902711$, sai khác tổng mịn không quá $1{,}1 \times 10^{-4}$.

(c) Theo @ex:ftr-parseval dải $|\omega - \omega_0| < a\gamma$ chứa phần $(2/\pi)\arctan a$ của năng lượng của sự phân rã. Đặt nó bằng $0{,}902823$ cho $a = \tan(0{,}902823 \times \pi/2) = 6{,}50$. Hàm Lorentz cần một dải $\pm 6{,}5$ nửa bề rộng để có phần năng lượng mà xung chữ nhật giữ trong thùy thứ nhất của nó.
:::

::: answer exr:ftr-two-pulses
(a) Cặp xung có biến đổi $\tilde{f}(1 + e^{-i\omega t_0})$, và $|1 + e^{-i\omega t_0}|^2 = 4\cos^2(\omega t_0/2)$. (b) \qty{1.0}{THz}, nên $t_0 = \qty{1.0}{ps}$. (c) Đường bao rộng \qty{2.65}{THz}, nên mỗi xung kéo dài \qty{0.166}{ps} tại nửa cực đại.
:::

::: solution exr:ftr-two-pulses
(a) Cặp xung là $f(t) + f(t - t_0)$. Theo @eq:ftr-shift biến đổi của nó là $\tilde{f}(\omega)(1 + e^{-i\omega t_0})$, và
$$ |1 + e^{-i\omega t_0}|^2 = (1 + \cos\omega t_0)^2 + \sin^2\omega t_0 = 2 + 2\cos\omega t_0 = 4\cos^2\frac{\omega t_0}{2} . $$
Phổ năng lượng của cặp xung là phổ của một xung nhân với các vân, đi từ $0$ tới $4$.

(b) Các vân có các đỉnh kề nhau ở nơi $\omega t_0/2$ tăng thêm $\pi$, tức ở nơi $\nu = \omega/2\pi$ tăng thêm $1/t_0$. Các vân chạm đường bao nét đứt tại $-2$, $-1$, $0$, $1$ và \qty{2}{THz}, và về không ở giữa hai điểm đó, nên khoảng cách giữa chúng là \qty{1.0}{THz} và $t_0 = 1/\qty{1.0}{THz} = \qty{1.0}{ps}$. Vị trí các đỉnh phụ thuộc pha $\omega_0 t_0$ của sóng mang; khoảng cách giữa chúng thì không.

(c) Đường bao nét đứt giảm còn một nửa đỉnh tại khoảng $\pm\qty{1.33}{THz}$, nên bề rộng toàn phần của nó là $\Delta\nu_{1/2} = \qty{2.65}{THz}$. Theo @eq:ftr-fwhm-product, $\Delta t_{1/2} = 0{,}441/\qty{2.65e12}{Hz} = \qty{0.166}{ps}$. Độ trễ bằng sáu lần độ dài của một xung, nên hai xung không chồng lên nhau.
:::

::: answer exr:ftr-width-estimate
(a) \qty{5e8}{rad/s}, hay \qty{80}{MHz}. (b) \qty{1e6}{rad/s}, hay \qty{159}{kHz}. (c) Nhỏ: khoảng \qty{3}{\%} của \qty{5}{MHz}.
:::

::: solution exr:ftr-width-estimate
(a) Theo @eq:ftr-width-rule, $\Delta\omega \ge 1/(2\Delta t) = 1/(\qty{2e-9}{s}) = \qty{5e8}{rad/s}$, tức $\qty{5e8}{s^{-1}}/2\pi = \qty{79.6}{MHz}$ theo tần số. Một đường truyền gửi một tỉ xung như vậy mỗi giây cần một dải cỡ đó.

(b) $\Delta\omega \ge 1/(\qty{1e-6}{s}) = \qty{1e6}{rad/s}$, hay $\qty{1e6}{s^{-1}}/2\pi = \qty{159}{kHz}$.

(c) Dải bằng $\qty{159}{kHz}/\qty{5}{MHz} = 0{,}032$ của sóng mang. Một xung với $\Delta t = \qty{0.5}{\mu s}$ chứa nhiều chu kì của \qty{5}{MHz}. Để thấy các chi tiết nhỏ, một đầu dò tạo ra các xung ngắn hơn gồm vài chu kì, có dải bằng một phần lớn của sóng mang, như với laser của @ex:ftr-laser-pulse.
:::

::: answer exr:ftr-triangle-width
(a) $\Delta t = a/\sqrt{10}$. (b) $\Delta\omega = \sqrt{3}/a$. (c) $\Delta t\,\Delta\omega = \sqrt{3/10} = 0{,}548$, lớn hơn $0{,}5$.
:::

::: solution exr:ftr-triangle-width
(a) Do đối xứng, $\bar{t} = 0$. Với $u = |t|$ và cả hai nửa,
$$ \int f^2\,\mathrm{d}t = 2\int_0^a\Bigl(1 - \frac{u}{a}\Bigr)^2\mathrm{d}u = \frac{2a}{3} , \qquad \int t^2 f^2\,\mathrm{d}t = 2\int_0^a u^2\Bigl(1 - \frac{u}{a}\Bigr)^2\mathrm{d}u = 2a^3\Bigl(\frac{1}{3} - \frac{2}{4} + \frac{1}{5}\Bigr) = \frac{a^3}{15} . $$
Vậy $\Delta t^2 = (a^3/15)/(2a/3) = a^2/10$, và $\Delta t = a/\sqrt{10} = 0{,}316228\,a$.

(b) Đạo hàm bằng $\mp 1/a$ ở hai phía và bằng không bên ngoài; $f$ liên tục, nên @eq:ftr-width-from-derivative áp dụng được. $\int f'^2\,\mathrm{d}t = 2a/a^2 = 2/a$, và $\Delta\omega^2 = (2/a)/(2a/3) = 3/a^2$, nên $\Delta\omega = \sqrt{3}/a$.

(c) $\Delta t\,\Delta\omega = \sqrt{3}/\sqrt{10} = \sqrt{0{,}3} = 0{,}547723$, với mọi $a$, vì $a$ triệt tiêu. Nó cao hơn khoảng $10\,\%$ so với cận $1/2$ mà hàm Gauss đạt tới: các góc của tam giác tốn băng thông.
:::

::: hint exr:ftr-wave-packet
Ở (a), so sánh $|\psi|^2 = e^{-x^2/2s^2}$ với $|f|^2$ của một hàm Gauss. Ở (b), $e^{-x^2/4s^2}$ là hàm Gauss của @eq:ftr-gaussian với $\sigma^2 = 2s^2$, và thừa số $e^{ik_0x}$ dời biến đổi của nó tới $k_0$, theo quy tắc điều biến.
:::

::: answer exr:ftr-wave-packet
(a) $\Delta x = s$. (b) $\tilde{\psi}(k) = 2s\sqrt{\pi}\,e^{-s^2(k - k_0)^2}$, và $\Delta k = 1/(2s)$. (c) $\Delta p = \hbar/(2s) = \qty{5.27e-25}{kg.m/s}$, và độ tản mát tốc độ là \qty{5.79e5}{m/s}.
:::

::: solution exr:ftr-wave-packet
(a) $|\psi|^2 = e^{-x^2/2s^2}$ là một phân bố Gauss có độ tản mát căn quân phương $s$, nên $\Delta x = s$.

(b) Đường bao $e^{-x^2/4s^2}$ là $e^{-x^2/2\sigma^2}$ với $\sigma = s\sqrt{2}$, có biến đổi theo @eq:ftr-gaussian, theo $k$ thay cho $\omega$, là $s\sqrt{2}\sqrt{2\pi}\,e^{-2s^2k^2/2} = 2s\sqrt{\pi}\,e^{-s^2k^2}$. Thừa số $e^{ik_0x}$ dời nó tới $k_0$:
$$ \tilde{\psi}(k) = 2s\sqrt{\pi}\,e^{-s^2(k - k_0)^2} . $$
Khi đó $|\tilde{\psi}|^2 \propto e^{-2s^2(k - k_0)^2}$, một hàm Gauss có phương sai $1/(4s^2)$, nên $\Delta k = 1/(2s)$ và $\Delta x\,\Delta k = 1/2$: bó sóng đạt tới cận.

(c) $\Delta p = \hbar\,\Delta k = \hbar/(2s) = \qty{1.0546e-34}{J.s}/(\qty{2.0e-10}{m}) = \qty{5.27e-25}{kg.m/s}$. Chia cho khối lượng của electron, \qty{9.109e-31}{kg}, độ tản mát tốc độ là \qty{5.79e5}{m/s}, khoảng $0{,}2\,\%$ tốc độ ánh sáng: một electron bị giữ trong một nguyên tử chuyển động nhanh chính vì nó bị giữ.
:::

::: answer exr:ftr-slit-width
(a) \qty{81.8}{\mu m}. (b) $d^2/\lambda = \qty{12.6}{mm}$, nhỏ hơn nhiều so với \qty{2.0}{m}. (c) \qty{15.9}{mm}.
:::

::: solution exr:ftr-slit-width
(a) Hai vết tối đầu tiên nằm tại $\pm\lambda L/d$, nên $\lambda L/d = \qty{26.0}{mm}/2 = \qty{13.0}{mm}$ và
$$ d = \frac{\qty{532e-9}{m} \times \qty{2.0}{m}}{\qty{0.0130}{m}} = \qty{81.8}{\mu m} . $$
(b) $d^2/\lambda = (\qty{81.8e-6}{m})^2/\qty{532e-9}{m} = \qty{12.6}{mm}$, và bức tường xa hơn 160 lần.

(c) Khoảng cách tăng theo $\lambda$: $\qty{13.0}{mm} \times 650/532 = \qty{15.9}{mm}$.
:::

::: answer exr:ftr-far-field
(a) \qty{0.385}{m} và \qty{6.15}{m}. (b) Khe \qty{0.5}{mm}. (c) Một thấu kính, với bức tường đặt ở mặt phẳng tiêu.
:::

::: solution exr:ftr-far-field
(a) $(\qty{0.5e-3}{m})^2/\qty{650e-9}{m} = \qty{0.385}{m}$, và $(\qty{2e-3}{m})^2/\qty{650e-9}{m} = \qty{6.15}{m}$.

(b) Căn phòng dài gấp 21 lần \qty{0.385}{m}, nên khe hẹp cho thấy trường xa. Với khe rộng, \qty{8}{m} chỉ bằng 1,3 lần $d^2/\lambda$. Hình nhiễu xạ ở đó còn thay đổi theo khoảng cách và chưa có các không điểm của @eq:ftr-slit.

(c) Thấu kính hội tụ các tia song song về một điểm trên mặt phẳng tiêu. Vì thế mỗi hướng $\theta$ của trường xa rơi vào một chỗ ở đó. E3, Chương 11 xây dựng tiếp trên điều này.
:::

::: answer exr:ftr-grating
(b) Các đỉnh tại $\sin\theta = m\lambda/s$, gấp $N^2$ lần đỉnh của một khe. (c) Không điểm đầu tiên cách đỉnh $\lambda/(Ns)$, tức \qty{0.65}{mm} trên tường của @fig:ftr-exr-grating.
:::

::: solution exr:ftr-grating
(a) Độ mở là $\sum_{n=0}^{N-1} r(x - ns)$, tức khe $r$ tích chập với $N$ điểm cách nhau $s$. Theo quy tắc dịch, mỗi bản sao mang thừa số $e^{-iqns}$, nên
$$ \tilde{a}(q) = d\operatorname{sinc}\frac{qd}{2}\sum_{n=0}^{N-1} e^{-iqns} = d\operatorname{sinc}\frac{qd}{2}\,\frac{1 - e^{-iNqs}}{1 - e^{-iqs}} . $$
Dùng $|1 - e^{-i\alpha}| = 2|\sin(\alpha/2)|$ cho từng thừa số, $|\tilde{a}|^2$ bằng $d^2\operatorname{sinc}^2(qd/2)$ nhân với $\sin^2(Nqs/2)/\sin^2(qs/2)$.

(b) Khi $qs = 2\pi m$, mọi số hạng của tổng bằng $1$, nên tổng bằng $N$ và bình phương bằng $N^2$. Với $q = k\sin\theta = 2\pi\sin\theta/\lambda$, điều kiện thành $\sin\theta = m\lambda/s$.

(c) Tử số bằng không khi $Nqs/2$ là bội số của $\pi$, nên các không điểm cách nhau $2\pi/(Ns)$ theo $q$, hay $\lambda/(Ns)$ theo $\sin\theta$. Không điểm đầu tiên cạnh một đỉnh cách đỉnh đúng khoảng ấy. Giữa hai đỉnh, tử số có $N - 1$ không điểm, và giữa hai không điểm liền nhau có một đỉnh yếu, tổng cộng $N - 2$ đỉnh. Với $N = 5$ có ba đỉnh yếu, và các không điểm cách nhau $\lambda L/(Ns) = \qty{0.65}{mm}$ trên tường.
:::

::: answer exr:ftr-two-slit-orders
(a) \qty{2.66}{mm} và \qty{7.98}{mm}. (b) Các bậc $\pm 3$, $\pm 6$, v.v. (c) Năm.
:::

::: solution exr:ftr-two-slit-orders
(a) Theo @eq:ftr-two-slits, các vân cách nhau $\lambda L/s = \qty{532e-9}{m} \times \qty{1.5}{m}/\qty{0.30e-3}{m} = \qty{2.66}{mm}$. Đường bao có không điểm đầu tiên tại $\lambda L/d = \qty{7.98}{mm}$.

(b) $s/d = 3$, nên vân bậc 3 rơi đúng vào không điểm đầu tiên của đường bao. Mọi bậc là bội số của 3 đều rơi vào một không điểm.

(c) Búp giữa trải từ \qty{-7.98}{mm} tới \qty{7.98}{mm} và chứa các bậc từ $-2$ tới $2$, tức năm vân sáng.
:::

::: answer exr:ftr-beam-moon
(a) Khoảng \qty{160}{km}. (b) Khoảng \qty{130}{m}. (c) Khoảng \qty{1.9}{km}, do không khí quyết định.
:::

::: solution exr:ftr-beam-moon
(a) $\theta = \qty{650e-9}{m}/(\pi \times \qty{0.5e-3}{m}) = \qty{4.14e-4}{rad}$. Ở khoảng cách \qty{3.844e8}{m}, bán kính là $\theta L = \qty{1.59e5}{m}$, cỡ \qty{160}{km}.

(b) $\theta = \qty{532e-9}{m}/(\pi \times \qty{0.5}{m}) = \qty{3.39e-7}{rad}$, và $\theta L = \qty{130}{m}$. Chùm tia rộng gấp nghìn lần và ánh sáng xanh hơn, nên nó loe ra ít hơn 1220 lần.

(c) Một giây cung bằng $\pi/(180 \times 3600) = \qty{4.85e-6}{rad}$, và ở Mặt Trăng góc ấy ứng với \qty{1.86}{km}. Không khí làm chùm loe ra gấp 14 lần so với kính thiên văn, nên không khí quyết định kích thước vệt sáng.
:::

::: answer exr:ftr-lab-green
(a) \qty{2.73}{m}. (b) \qty{18.52}{mm}. (c) $d = \qty{72.3}{\mu m}$, và bút đỏ có bước sóng \qty{654}{nm}.
:::

::: solution exr:ftr-lab-green
(a) Từ $n = -6$ tới $n = 6$ có mười hai bước, nên mỗi bước nhiều nhất là $\qty{297}{mm}/12 = \qty{24.75}{mm}$. Với $b = \lambda L/d$,
$$ L \le \frac{\qty{24.75e-3}{m} \times \qty{71.8e-6}{m}}{\qty{650e-9}{m}} = \qty{2.73}{m} . $$
(b) $b = \qty{532e-9}{m} \times \qty{2.500}{m}/\qty{71.8e-6}{m} = \qty{18.52}{mm}$.

(c) Độ dốc với ánh sáng xanh cho $d = \qty{532e-9}{m} \times \qty{2.500}{m}/\qty{18.40e-3}{m} = \qty{72.3}{\mu m}$. Khi đó độ dốc với ánh sáng đỏ cho $\lambda = bd/L = \qty{22.626e-3}{m} \times \qty{72.28e-6}{m}/\qty{2.500}{m} = \qty{654}{nm}$. Bề rộng sợi tóc bị triệt tiêu trong $\lambda_\text{red} = \qty{532}{nm} \times 22.626/18.40$, nên bút xanh hiệu chuẩn bút đỏ. Giờ bề rộng chỉ còn sai số của các đường khớp và của $L$, không còn sai số của nhãn bút đỏ.
:::

::: answer exr:ftr-alias-tone
(a) Tại $\mp\qty{14.1}{kHz}$. (b) Một âm \qty{14.1}{kHz}. (c) Mọi tốc độ trên \qty{60}{kHz}.
:::

::: solution exr:ftr-alias-tone
(a) Theo @eq:ftr-copies, các mẫu mang mọi vạch dời đi những bội số của $\nu_\mathrm{s} = \qty{44.1}{kHz}$. Vạch tại \qty{30}{kHz} có bản sao tại $\qty{30}{kHz} - \qty{44.1}{kHz} = \qty{-14.1}{kHz}$, và vạch tại \qty{-30}{kHz} có bản sao tại \qty{14.1}{kHz}. Không bản sao nào khác rơi vào giữa $\pm\qty{22.05}{kHz}$.

(b) Khi phát lại, tín hiệu được dựng từ dải giữa $\pm\qty{22.05}{kHz}$, nên người nghe nghe thấy âm \qty{14.1}{kHz} chưa từng được phát.

(c) Các vạch phải nằm trong $\pm\nu_\mathrm{s}/2$, nên $\nu_\mathrm{s} > \qty{60}{kHz}$. Máy ghi ở \qty{44.1}{kHz} thì thay vào đó lọc bỏ âm này trước khi lấy mẫu.
:::

::: answer exr:ftr-dft-decay
(a) $\gamma T_\mathrm{s}F_0 = 1{,}0508332$, cao hơn $5{,}1\,\%$. (b) $1{,}0008332$, cao hơn $0{,}083\,\%$. (c) Phần còn lại là các bản sao của đuôi giảm chậm $1/(\gamma + i\omega)$: $\gamma^2T_\mathrm{s}^2/12 = 8{,}33 \times 10^{-4}$.
:::

::: solution exr:ftr-dft-decay
(a) Các mẫu là $e^{-\gamma nT_\mathrm{s}}$, một cấp số nhân:
$$ T_\mathrm{s}F_0 = T_\mathrm{s}\sum_{n=0}^{\infty} e^{-\gamma nT_\mathrm{s}} = \frac{T_\mathrm{s}}{1 - e^{-\gamma T_\mathrm{s}}} , \qquad \gamma T_\mathrm{s}F_0 = \frac{0.1}{1 - e^{-0.1}} = 1.0508332 . $$
(b) Bớt đi nửa mẫu đầu là trừ $\gamma T_\mathrm{s}/2 = 0{,}05$, còn lại $1{,}0008332$. Khi suy ra @eq:ftr-copies, ta dùng biến đổi ngược tại các thời điểm lấy mẫu. Tại chỗ nhảy $t = 0$, biến đổi ngược cho trung bình hai phía, $1/2$, chứ không phải $1$.

(c) Với nửa mẫu, @eq:ftr-copies tại $\omega = 0$ nói rằng $\gamma T_\mathrm{s}F_0 - 1$ bằng tổng các bản sao, $\sum_{m \ne 0}\gamma/(\gamma + im\omega_\mathrm{s})$. Hai số hạng $m$ và $-m$ cộng lại thành $2\gamma^2/(\gamma^2 + m^2\omega_\mathrm{s}^2)$, gần bằng $2\gamma^2/(m^2\omega_\mathrm{s}^2)$. Với $\sum 1/m^2 = \pi^2/6$, tổng bằng $\gamma^2T_\mathrm{s}^2/12 = 8{,}33 \times 10^{-4}$, đúng phần còn lại thấy ở (b). Chỗ nhảy làm phổ chỉ giảm như $1/\omega$, nên các bản sao còn ở mức này. Hàm Gauss không có đuôi như vậy.
:::

::: answer exr:ftr-fft-cost
(a) Khoảng \qty{1100}{s}, cỡ 18 phút. (b) \qty{0.021}{s}. (c) Khoảng $52\,000$ lần.
:::

::: solution exr:ftr-fft-cost
(a) $N^2 = 2^{40} = 1{,}10 \times 10^{12}$ phép nhân mất \qty{1100}{s}.

(b) $N\log_2 N = 2^{20} \times 20 = 2{,}10 \times 10^{7}$ phép nhân mất \qty{0.021}{s}.

(c) $N/\log_2 N = 2^{20}/20 = 52\,428{,}8$. Biến đổi nhanh biến một phần tư giờ chờ đợi thành một thoáng.
:::

::: hint exr:ftr-sinc-energy
Với (a), đọc ngược @eq:ftr-reconstruction: hàm sinc là biến đổi ngược của một hình chữ nhật. Với (b), áp dụng @eq:ftr-parseval cho $s_n + s_m$ và cho $s_n + is_m$; từ đó có $\int f\bar{g}\,\mathrm{d}t = (1/2\pi)\int\tilde{f}\,\overline{\tilde{g}}\,\mathrm{d}\omega$.
:::

::: answer exr:ftr-sinc-energy
(a) $\tilde{s}_n(\omega) = T_\mathrm{s}e^{-i\omega nT_\mathrm{s}}$ khi $|\omega| < \omega_\mathrm{s}/2$, bằng không bên ngoài. (b) $T_\mathrm{s}$ khi $n = m$, $0$ trong các trường hợp khác. (c) Khai triển $f$ theo các hàm sinc.
:::

::: solution exr:ftr-sinc-energy
(a) Trong @eq:ftr-reconstruction, $(T_\mathrm{s}/2\pi)\int_{-\omega_\mathrm{s}/2}^{\omega_\mathrm{s}/2} e^{i\omega(t - nT_\mathrm{s})}\,\mathrm{d}\omega = s_n(t)$. Đó là phép nghịch đảo @eq:ftr-inverse của hàm $T_\mathrm{s}e^{-i\omega nT_\mathrm{s}}$ trên $|\omega| < \omega_\mathrm{s}/2$, bằng không bên ngoài, nên hàm này chính là $\tilde{s}_n$.

(b) Đẳng thức Parseval dưới dạng của gợi ý cho
$$ \int s_n s_m\,\mathrm{d}t = \frac{T_\mathrm{s}^2}{2\pi}\int_{-\pi/T_\mathrm{s}}^{\pi/T_\mathrm{s}} e^{-i\omega(n - m)T_\mathrm{s}}\,\mathrm{d}\omega . $$
Khi $n = m$, tích phân bằng $2\pi/T_\mathrm{s}$ và kết quả là $T_\mathrm{s}$. Khi $n \ne m$, hàm dưới dấu tích phân quay trọn $n - m$ vòng, nên tích phân bằng không.

(c) Theo @eq:ftr-reconstruction, $f = \sum_n f_n s_n$. Khi đó $\int|f|^2\,\mathrm{d}t = \sum_n\sum_m f_n\bar{f}_m\int s_n s_m\,\mathrm{d}t$, và chỉ còn các số hạng có $n = m$, mỗi số hạng mang $T_\mathrm{s}$. Vậy $\int|f|^2\,\mathrm{d}t = T_\mathrm{s}\sum_n|f_n|^2$. Các hàm sinc là một cơ sở trực giao cho tín hiệu có dải giới hạn, và các mẫu là tọa độ.
:::
