---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/solutions.md
source_hash: "f1222edc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lpl-ready
1. Hằng số thời gian là $RC = \qty{10}{k\Omega}\times\qty{1.0}{\mu F} = \qty{10}{ms}$. Sau một hằng số thời gian, điện áp bằng $5(1 - 1/e) = \qty{3.16}{V}$.
2. Phương trình đặc trưng $r^2 + 2r + 10 = 0$ có các nghiệm $-1 \pm 3i$. Chúng mô tả tiếng ngân ở tần số góc $3$, tắt dần theo $e^{-t}$.
3. Với $u = t$ và $\mathrm{d}v = e^{-2t}\,\mathrm{d}t$, tích phân bằng $\int_0^\infty e^{-2t}\,\mathrm{d}t/2 = 1/4$.
4. Che thừa số $z + 1$ và đặt $z = -1$ vào phần còn lại: $1/(-1 + 3) = 1/2$.
5. $\tilde{f}(\omega) = 1/(\gamma + i\omega)$, tức @eq:ftr-decay với $\omega_0 = 0$.
:::

::: answer chk:lpl-transform
1. $F(s) = 3/s - 2/(s + 4)$. Số hạng đầu cần $\operatorname{Re}s > 0$ và số hạng sau cần $\operatorname{Re}s > -4$, nên biến đổi tồn tại khi $\operatorname{Re}s > 0$.
2. Theo quy tắc dịch, biến đổi là $(s - 5)/\bigl((s - 5)^2 + 1\bigr)$, với các cực $5 \pm i$. Nó tồn tại khi $\operatorname{Re}s > 5$.
3. $6/s^4 = 3!/s^{3 + 1}$, nên tín hiệu là $t^3$.
:::

::: answer chk:lpl-derivatives
1. $F = s/(s^2 + 4)$ và $f(0) = 1$, nên $sF - f(0) = s^2/(s^2 + 4) - 1 = -4/(s^2 + 4)$. Biến đổi của $-2\sin 2t$ là $-2 \times 2/(s^2 + 4)$, trùng với kết quả trên.
2. $sY - 2 + 3Y = 0$, nên $Y = 2/(s + 3)$ và $y = 2e^{-3t}$.
3. Giá trị ban đầu đi vào tử số của @eq:lpl-rc dưới dạng $\tau v_0$. Nó đổi độ lớn của phần tắt dần từ $V_0$ thành $V_0 - v_0$. Với tụ chưa tích điện, $V(s) = \qty{5}{V}/s - \qty{5}{V}/(s + 1/\tau)$.
:::

::: answer chk:lpl-partial-fractions
1. Phép che cho $1/3$ tại $s = -2$ và $-1/3$ tại $s = -5$, nên tín hiệu là $\bigl(e^{-2t} - e^{-5t}\bigr)/3$.
2. Theo @ex:lpl-t-exp, tín hiệu là $3t\,e^{-4t}$.
3. Cặp $-1 \pm 5i$, các cực xa nhất về bên phải. Chuyển động muộn là tiếng ngân ở tần số góc $5$, tắt dần theo $e^{-t}$. Các mode khác tắt nhanh hơn, theo $e^{-2t}$ và $e^{-6t}$.
:::

::: answer chk:lpl-transfer
1. Đáp ứng xung là $h = 3e^{-3t}$. Đáp ứng bậc thang có $Y = 3/\bigl(s(s + 3)\bigr) = 1/s - 1/(s + 3)$, nên nó là $1 - e^{-3t}$, với giá trị cuối $H(0) = 1$.
2. Chỉ hệ đầu tiên. Các cực $-\tfrac{1}{2} \pm \tfrac{\sqrt{3}}{2}i$ của nó nằm bên trái. Hệ thứ hai có các cực tại $\tfrac{1}{2} \pm \tfrac{\sqrt{3}}{2}i$, bên phải. Hệ thứ ba có các cực tại $\pm 2i$ trên trục, và lực kích thích ở $\omega = 2$ làm nó tăng dần.
3. $Y$ có cực tại $s = 1$, ở nửa mặt phẳng phải, nên $y = e^{t} - 1$ không có giới hạn. Quy tắc sẽ cho $\lim_{s \to 0} sY = -1$, giá trị mà $y$ không bao giờ tiến tới.
:::

::: answer chk:lpl-shifts
1. Theo @eq:lpl-t-shift, $e^{-3s}/(s + 2)$. Biến đổi $1/s^2$ thuộc về $t$, nên $e^{-2s}/s^2$ thuộc về $(t - 2)\,\Theta(t - 2)$, tức hàm dốc bắt đầu tại $t = 2$.
2. Theo @eq:lpl-pulse với $d = 0$, $2(1 - e^{-4s})/s$.
3. $\mathcal{L}\{\Theta * \Theta\} = (1/s)(1/s) = 1/s^2$, nên $\Theta * \Theta = t\,\Theta(t)$, tức hàm dốc.
:::

::: answer chk:lpl-circuits
1. $Z = sL + 1/(sC) = (LC\,s^2 + 1)/(sC)$. Tổng trở bằng không tại $s = \pm i/\sqrt{LC} = \pm\qty{10000}{s^{-1}}\,i$, nơi cuộn cảm và tụ triệt tiêu nhau khi kích thích ổn định.
2. $\alpha = \qty{5000}{s^{-1}}$ và $\sqrt{\alpha^2 - \omega_0^2} = \qty{3873.0}{s^{-1}}$, nên các cực là \qty{-1127.0}{s^{-1}} và \qty{-8873.0}{s^{-1}}. Mạch tắt dần mạnh, vì \qty{1000}{\Omega} lớn hơn $R_\mathrm{c} = \qty{632}{\Omega}$.
3. Tích hai nghiệm của $s^2 + 2\alpha s + \omega_0^2$ là $\omega_0^2$. Nghiệm phức là liên hợp của nhau, nên $|p|^2 = p\,\bar{p} = \omega_0^2$.
:::

::: answer chk:lpl-rlc-lab
1. $2L\alpha = 2 \times \qty{0.100}{H} \times \qty{1500}{s^{-1}} = \qty{300}{\Omega}$.
2. Gần đỉnh, đường cong phẳng và uốn, nên đường thẳng bỏ sót đỉnh, còn parabol có độ uốn đúng. Gần điểm cắt, đường cong dốc và gần như thẳng, nên đường thẳng tìm thời điểm khá chính xác.
3. Chu kì \qty{0.50}{ms} chứa $0{,}50/0{,}110 = 4{,}5$ mẫu. Mẫu cao nhất có thể cách đỉnh nửa khoảng lấy mẫu, tức \qty{55}{\mu s}. Đó là một phần chín chu kì, nên biên độ đọc được có thể thấp hơn thật tới \qty{23}{\%}, và câu trả lời là không.
:::

## Bài tập

::: answer exr:lpl-predict-check
(b) A đạt đỉnh tại $\qty{1.047}{ms}$ với độ cao $1{,}3509$. B đạt đỉnh tại \qty{3.14}{ms} với độ cao $1{,}0000807$. C đạt đỉnh tại \qty{0.997}{ms} với độ cao $1{,}7795$. (c) Đường 1 là C, đường 2 là B và đường 3 là A. (d) Tiếng ngân tắt theo $e^{\sigma t}$, nên kéo dài cỡ $1/|\sigma|$: \qty{4}{ms} với C, \qty{1}{ms} với A và \qty{0.33}{ms} với B.
:::

::: solution exr:lpl-predict-check
(a) Độ dốc của đáp ứng bậc thang là $y' = \bigl((\sigma^2 + \omega^2)/\omega\bigr)\,e^{\sigma t}\sin\omega t$, bằng không lần đầu sau lúc bắt đầu tại $\omega t = \pi$. Ở đó $\cos\omega t = -1$ và $\sin\omega t = 0$, nên $y = 1 + e^{\sigma\pi/\omega}$.

(b) Với A, $\sigma = -1$ và $\omega = 3$, nên đỉnh đến tại $\pi/3 = \qty{1.047}{ms}$ với độ vượt $e^{-\pi/3} = 0{,}3509$. Với B, $\sigma = -3$ và $\omega = 1$, nên đỉnh đến tại $\pi = \qty{3.14}{ms}$ với độ vượt $e^{-3\pi} = 0{,}0000807$, quá nhỏ để thấy. Với C, $\omega = \sqrt{10 - 0{,}0625} = 3{,}1524$, nên đỉnh đến tại \qty{0.997}{ms} với độ vượt $e^{-0{,}25\pi/3{,}1524} = 0{,}7795$.

(c) Đường 1 vượt nhiều nhất và ngân lâu nhất, nên là C. Đường 2 không vượt thấy được, nên là B. Đường 3 vượt một lần cỡ một phần ba, nên là A.

(d) Độ vượt phụ thuộc vào góc của cặp cực, qua tỉ số $\sigma/\omega$. Cặp cực gần trục ảo vượt nhiều nhất. Tiếng ngân kéo dài bao lâu chỉ phụ thuộc vào $\sigma$, khoảng cách đến trục: cỡ $1/|\sigma|$. Cả ba cặp đều cách gốc cùng một khoảng $\sqrt{10}$, nên khoảng cách đến gốc không quyết định điều nào cả.
:::

::: answer exr:lpl-table-practice
(a) $4/s - 3/s^2 + 2/s^3$, khi $\operatorname{Re}s > 0$. (b) $3/\bigl((s + 2)^2 + 9\bigr)$, khi $\operatorname{Re}s > -2$. (c) $(s^2 + 2)/\bigl(s(s^2 + 4)\bigr)$, khi $\operatorname{Re}s > 0$. (d) $a/(s^2 - a^2)$, khi $\operatorname{Re}s > a$.
:::

::: solution exr:lpl-table-practice
(a) Phép biến đổi là tuyến tính, và @eq:lpl-power cho $1/s$, $1/s^2$ và $2/s^3$ ứng với $1$, $t$ và $t^2$. Vậy đáp số là $4/s - 3/s^2 + 2/s^3$.

(b) Bảng cho $3/(s^2 + 9)$ ứng với $\sin 3t$, và quy tắc dịch @eq:lpl-s-shift thay $s$ bằng $s + 2$.

(c) Viết $\cos^2 t = \tfrac{1}{2}(1 + \cos 2t)$. Biến đổi là $1/(2s) + s/\bigl(2(s^2 + 4)\bigr)$. Quy đồng mẫu số, ta được $(2s^2 + 4)/\bigl(2s(s^2 + 4)\bigr) = (s^2 + 2)/\bigl(s(s^2 + 4)\bigr)$.

(d) Viết $\sinh at = \tfrac{1}{2}(e^{at} - e^{-at})$. Biến đổi là $\tfrac{1}{2}\bigl(1/(s - a) - 1/(s + a)\bigr) = a/(s^2 - a^2)$. Phần tăng dần đòi hỏi $\operatorname{Re}s > a$.
:::

::: answer exr:lpl-converge
(a) $\operatorname{Re}s > 3$, biên tại cực $3$. (b) $\operatorname{Re}s > -3$, biên tại cực $-3$. (c) $\operatorname{Re}s > 2$, biên tại cực $2$. (d) Không có $s$ nào.
:::

::: solution exr:lpl-converge
(a) Tín hiệu nhân trọng số là $e^{(3 - s)t}$, chỉ tắt dần khi $\operatorname{Re}s > 3$. Biến đổi $1/(s - 3)$ có cực nằm trên biên.

(b) Tương tự với $-3$: biến đổi $1/(s + 3)$ tồn tại khi $\operatorname{Re}s > -3$. Tín hiệu tắt dần có biến đổi trên cả một phần nửa mặt phẳng trái.

(c) Tín hiệu $\cosh 2t = \tfrac{1}{2}(e^{2t} + e^{-2t})$ cần cả hai nửa cùng hội tụ, nên $\operatorname{Re}s > 2$. Biến đổi $s/(s^2 - 4)$ có các cực tại $\pm 2$, và cực xa hơn về bên phải nằm trên biên.

(d) Với mọi $s$, số mũ $t^2 - st$ tăng mãi khi $t$ lớn. Vậy $e^{t^2}$ thắng mọi trọng số, và nó không có biến đổi.
:::

::: answer exr:lpl-powers
(b) $\sqrt{\pi/s}$. (c) $\mathcal{L}\{t^{1/2}\} = \sqrt{\pi}/(2s^{3/2})$. (d) Cả hai đều cho $6$.
:::

::: solution exr:lpl-powers
(a) Với $u = t^n$ và $\mathrm{d}v = e^{-st}\,\mathrm{d}t$, các số hạng biên bằng không khi $\operatorname{Re}s > 0$ và $n \ge 1$, và
$$ \int_0^\infty t^n e^{-st}\,\mathrm{d}t = \frac{n}{s}\int_0^\infty t^{n - 1}e^{-st}\,\mathrm{d}t . $$
Bắt đầu từ $\mathcal{L}\{1\} = 1/s$, mỗi bước nhân thêm $n/s$. Sau $n$ bước, tích bằng $n!/s^{n + 1}$.

(b) Với $t = x^2$, ta có $\mathrm{d}t = 2x\,\mathrm{d}x$ và $t^{-1/2} = 1/x$. Vậy
$$ \int_0^\infty t^{-1/2}e^{-st}\,\mathrm{d}t = 2\int_0^\infty e^{-sx^2}\,\mathrm{d}x = 2\times\frac{1}{2}\sqrt{\frac{\pi}{s}} = \sqrt{\frac{\pi}{s}} . $$
Tín hiệu vô hạn tại $t = 0$, nhưng diện tích gần không của nó hữu hạn, và biến đổi cũng vậy.

(c) Theo @eq:lpl-times-t, $\mathcal{L}\{t \cdot t^{-1/2}\} = -\frac{\mathrm{d}}{\mathrm{d}s}\sqrt{\pi}\,s^{-1/2} = \tfrac{1}{2}\sqrt{\pi}\,s^{-3/2}$.

(d) Tại $s = 1$, @eq:lpl-power cho $3!/1 = 6$. Lấy tích phân từng phần ba lần, $\int_0^\infty t^3 e^{-t}\,\mathrm{d}t = 3 \times 2 \times 1 \times \int_0^\infty e^{-t}\,\mathrm{d}t = 6$.
:::

::: answer exr:lpl-rl-switch
(a) $I(s) = V_0/\bigl(s(Ls + R)\bigr)$. (b) $i(t) = \qty{0.10}{A}\,\bigl(1 - e^{-t/\tau}\bigr)$. (c) $\tau = \qty{2.0}{ms}$, dòng điện cuối là \qty{100}{mA}, và dòng điện đạt \qty{90}{mA} tại $\tau\ln 10 = \qty{4.605}{ms}$.
:::

::: solution exr:lpl-rl-switch
(a) Với $i(0) = 0$, @eq:lpl-derivative cho $L\,sI + R\,I = V_0/s$, nên $I(s) = V_0/\bigl(s(Ls + R)\bigr)$.

(b) Viết $I = (V_0/L)/\bigl(s(s + R/L)\bigr)$. Phép che cho $V_0/R$ tại $s = 0$ và $-V_0/R$ tại $s = -R/L$. Vậy $I = (V_0/R)\bigl(1/s - 1/(s + 1/\tau)\bigr)$, với $\tau = L/R$, và $i = (V_0/R)(1 - e^{-t/\tau})$.

(c) $\tau = \qty{0.10}{H}/\qty{50}{\Omega} = \qty{2.0}{ms}$, và $V_0/R = \qty{5.0}{V}/\qty{50}{\Omega} = \qty{100}{mA}$. Dòng điện đạt \qty{90}{\%} khi $e^{-t/\tau} = 0{,}1$, tại $t = \tau\ln 10 = \qty{4.605}{ms}$, như @fig:lpl-exr-rl cho thấy.
:::

::: answer exr:lpl-thermometer
(a) $T(s) = \qty{80}{°C}/s - \qty{60}{°C}/(s + 1/\tau)$, nên $T = 80 - 60e^{-t/\tau}$ tính bằng \unit{°C}. (b) Sau $\tau\ln 100 = \qty{92.1}{s}$.
:::

::: solution exr:lpl-thermometer
(a) Đây là @eq:lpl-rc với $V_0 = \qty{80}{°C}$ và $v_0 = \qty{20}{°C}$. Vậy $T(s) = 80/s - 60/(s + 1/\tau)$ và $T(t) = 80 - 60e^{-t/\tau}$, tính bằng độ C.

(b) Khoảng chênh là $60e^{-t/\tau}$, và nó giảm còn \qty{0.6}{°C} khi $e^{-t/\tau} = 0{,}01$. Điều đó xảy ra tại $t = \tau\ln 100 = 20 \times 4{,}6052 = \qty{92.1}{s}$, hơn bốn hằng số thời gian.
:::

::: answer exr:lpl-free-oscillator
(a) $x = \cos 2t + \sin 2t$, với biên độ $\sqrt{2}$. (b) $x = e^{-t}\bigl(\cos\sqrt{3}t + \sqrt{3}\sin\sqrt{3}t\bigr)$.
:::

::: solution exr:lpl-free-oscillator
(a) Theo @eq:lpl-second, $s^2 X - s - 2 + 4X = 0$, nên $X = (s + 2)/(s^2 + 4) = s/(s^2 + 4) + 2/(s^2 + 4)$. Bảng cho $x = \cos 2t + \sin 2t$. Biểu thức này bằng $\sqrt{2}\cos(2t - \pi/4)$, với biên độ $\sqrt{2} = 1{,}4142$.

(b) Bây giờ $s^2 X - s - 2 + 2(sX - 1) + 4X = 0$, nên $X = (s + 4)/(s^2 + 2s + 4)$. Đưa về bình phương đủ: $s^2 + 2s + 4 = (s + 1)^2 + 3$, và $s + 4 = (s + 1) + 3$. Với $\omega = \sqrt{3}$, các hàng tắt dần của bảng cho $x = e^{-t}\bigl(\cos\sqrt{3}t + (3/\sqrt{3})\sin\sqrt{3}t\bigr) = e^{-t}\bigl(\cos\sqrt{3}t + \sqrt{3}\sin\sqrt{3}t\bigr)$.

(c) Ở (a), $x(0) = 1$ và $x'(0) = 2\cos 0 = 2$. Ở (b), $x(0) = 1$ và $x'(0) = -1 + \sqrt{3}\times\sqrt{3} = 2$. Cả hai đều khớp điều kiện ban đầu.
:::

::: answer exr:lpl-fractions-practice
(a) $2e^{-t} - e^{-2t}$. (b) $t - 1 + e^{-t}$. (c) $e^{-t}\bigl(2\cos 2t + \tfrac{1}{2}\sin 2t\bigr)$.
:::

::: solution exr:lpl-fractions-practice
(a) Phép che cho $(-1 + 3)/(-1 + 2) = 2$ tại $s = -1$ và $(-2 + 3)/(-2 + 1) = -1$ tại $s = -2$. Vậy $f = 2e^{-t} - e^{-2t}$. Tại $t = 0$ nó bằng $1$, và $\lim sF = 1$ khi $s$ tăng.

(b) Viết $1/\bigl(s^2(s + 1)\bigr) = A/s + B/s^2 + C/(s + 1)$. Phép che cho $C = 1$ tại $s = -1$ và $B = 1$ ứng với cực kép tại $s = 0$. Đạo hàm của $1/(s + 1)$ tại $s = 0$ cho $A = -1$. Vậy $f = t - 1 + e^{-t}$, bằng $0$ tại $t = 0$, và $sF \to 0$ khi $s$ tăng.

(c) Đưa về bình phương đủ: $s^2 + 2s + 5 = (s + 1)^2 + 4$, và $2s + 3 = 2(s + 1) + 1$. Các hàng tắt dần với $\omega = 2$ cho $f = 2e^{-t}\cos 2t + \tfrac{1}{2}e^{-t}\sin 2t$. Tại $t = 0$ nó bằng $2$, và $sF \to 2$ khi $s$ tăng.
:::

::: answer exr:lpl-residue
(b) và (c) $f(t) = \tfrac{1}{2}e^{-t} - e^{-2t} + \tfrac{1}{2}e^{-3t}$. (d) $f''(0) = 1$.
:::

::: solution exr:lpl-residue
(a) Viết $Q(s) = (s - p_k)\,R(s)$ với $R(p_k) \ne 0$. Khi đó $Q'(p_k) = R(p_k)$, và $(s - p_k)F = P/R \to P(p_k)/Q'(p_k)$.

(b) Phép che cho $1/\bigl((1)(2)\bigr) = 1/2$ tại $s = -1$, $1/\bigl((-1)(1)\bigr) = -1$ tại $s = -2$ và $1/\bigl((-2)(-1)\bigr) = 1/2$ tại $s = -3$. Vậy $f = \tfrac{1}{2}e^{-t} - e^{-2t} + \tfrac{1}{2}e^{-3t}$.

(c) Hàm $F(s)\,e^{st}$ có các cực đơn tại $-1$, $-2$ và $-3$. Theo quy tắc $g/h'$ ở Chương 2, các thặng dư của nó là các hệ số ở (b) nhân với $e^{-t}$, $e^{-2t}$ và $e^{-3t}$. Tổng của chúng là cùng hàm $f$, như @eq:lpl-inverse khẳng định.

(d) $f(0) = \tfrac{1}{2} - 1 + \tfrac{1}{2} = 0$, $f'(0) = -\tfrac{1}{2} + 2 - \tfrac{3}{2} = 0$ và $f''(0) = \tfrac{1}{2} - 4 + \tfrac{9}{2} = 1$. Biến đổi giảm như $1/s^3$ khi $s$ lớn. Theo quy tắc giá trị đầu, $f(0) = \lim sF = 0$. Biến đổi của $f'$ là $sF - f(0) = sF$, nên cùng quy tắc ấy cho $f'(0) = \lim s^2 F = 0$. Với $f''$, nó cho $\lim s^3 F = 1$.
:::

::: answer exr:lpl-critical
(a) $R = 2\sqrt{L/C} = \qty{632.46}{\Omega}$. (b) $v_C = V_0\bigl[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\bigr]$, với $\omega_0 = \qty{3162.3}{s^{-1}}$. (c) Sau \qty{1.8448}{ms}. (d) Các cực tại \qty{-513.17}{s^{-1}} và \qty{-19486.83}{s^{-1}}, và \qty{7.675}{ms}. Điện trở tới hạn ổn định trước nhất; \qty{200}{\Omega} cần \qty{3.536}{ms}.
:::

::: solution exr:lpl-critical
(a) Các cực là nghiệm của $s^2 + (R/L)s + 1/(LC) = 0$. Chúng gặp nhau khi $(R/2L)^2 = 1/(LC)$, tức tại $R = 2\sqrt{L/C} = 2\sqrt{0{,}1/10^{-6}} = \qty{632.46}{\Omega}$. Khi đó cả hai nằm tại $-\omega_0 = \qty{-3162.3}{s^{-1}}$.

(b) Bây giờ $V = V_0\,\omega_0^2/\bigl(s(s + \omega_0)^2\bigr)$. Đặt $s = \omega_0 u$: biểu thức thành $(V_0/\omega_0)/\bigl(u(u + 1)^2\bigr)$, mà @sec:lpl-partial-fractions đã tách thành $1/u - 1/(u + 1) - 1/(u + 1)^2$. Trở lại biến $s$, $V = V_0\bigl[1/s - 1/(s + \omega_0) - \omega_0/(s + \omega_0)^2\bigr]$, và do đó $v_C = V_0\bigl[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\bigr]$.

(c) Không có độ vượt, nên $v_C$ ở yên trong khoảng \qty{2}{\%} khi $(1 + x)\,e^{-x} = 0{,}02$, với $x = \omega_0 t$. Chia đôi khoảng liên tiếp cho $x = 5{,}83392$, nên $t = 5{,}83392/\omega_0 = \qty{1.8448}{ms}$.

(d) Ở \qty{2000}{\Omega}, $\alpha = R/2L = \qty{10000}{s^{-1}}$. Các cực là $-\alpha \pm \sqrt{\alpha^2 - \omega_0^2} = -10000 \pm 9486{,}83$, tại \qty{-513.17}{s^{-1}} và \qty{-19486.83}{s^{-1}}. Phép che tại cực chậm cho hệ số $V_0\omega_0^2/\bigl(p_1(p_1 - p_2)\bigr) = \qty{-5.1353}{V}$. Khoảng chênh $5{,}1353\,e^{-513{,}17t}$ vôn giảm còn \qty{0.1}{V} tại $t = \ln(51{,}353)/513{,}17 = \qty{7.675}{ms}$. Mode nhanh đã mất từ lâu trước đó. Ở \qty{200}{\Omega}, tiếng ngân rời dải lần cuối tại \qty{3.536}{ms}. Vậy mạch tới hạn ổn định trước nhất, như @fig:lpl-exr-critical cho thấy. Tắt dần ít hơn thì mạch ngân, tắt dần nhiều hơn thì điện áp bò lên chậm.
:::

::: hint exr:lpl-inverted-control
Biến đổi phương trình khi hệ đứng yên cho (a), và với giá trị ban đầu $\theta_0$ cho (d). Đa thức bậc hai $s^2 + Ds + c$ có cả hai nghiệm bên trái khi và chỉ khi $D > 0$ và $c > 0$. Ở (d), đưa về bình phương đủ, rồi tìm giá trị nhỏ nhất tại nơi $\theta' = 0$.
:::

::: answer exr:lpl-inverted-control
(a) $H(s) = 1/\bigl(s^2 + Ds + (K - 4)\bigr)$. (b) Khi $K > \qty{4}{s^{-2}}$ và $D > 0$. (c) $(-2 \pm 2i)\,\unit{s^{-1}}$. (d) $\theta = \theta_0 e^{-2t}(\cos 2t + \sin 2t)$, với giá trị nhỏ nhất $-\theta_0 e^{-\pi} = \qty{-0.0432}{mrad}$ tại $t = \pi/2 = \qty{1.571}{s}$.
:::

::: solution exr:lpl-inverted-control
(a) Ở đây $\Theta(s)$ là biến đổi của góc nghiêng, không phải hàm bậc thang $\Theta(t)$ ở Chương 4. Khi đứng yên, $s^2\Theta = (4 - K)\Theta - Ds\,\Theta + U$, nên $\Theta = U/\bigl(s^2 + Ds + (K - 4)\bigr)$.

(b) Các nghiệm là $-D/2 \pm \sqrt{D^2/4 - (K - 4)}$. Nếu $K - 4 < 0$, nghiệm ứng với dấu cộng là dương. Nếu $K - 4 > 0$, phần thực của cả hai nghiệm âm đúng khi $D > 0$. Vậy gậy ổn định khi $K > 4$ và $D > 0$. Số hạng lò xo $K$ phải thắng trọng lực, và số hạng tắt dần $D$ phải chặn dao động.

(c) $s^2 + 4s + 8 = (s + 2)^2 + 4$, với các nghiệm $-2 \pm 2i$. @fig:lpl-exr-control cho thấy hồi tiếp đã dời các cực khỏi $\pm 2$ thế nào.

(d) Với $\theta(0) = \theta_0$ và $\theta'(0) = 0$, phép biến đổi cho $s^2\Theta - s\theta_0 + 4(s\Theta - \theta_0) + 8\Theta = 0$. Vậy $\Theta = \theta_0(s + 4)/\bigl((s + 2)^2 + 4\bigr)$, và $s + 4 = (s + 2) + 2$. Các hàng tắt dần của bảng cho $\theta = \theta_0 e^{-2t}(\cos 2t + \sin 2t)$. Độ dốc là $-4\theta_0 e^{-2t}\sin 2t$, bằng không lần đầu sau lúc bắt đầu tại $t = \pi/2$. Ở đó $\theta = -\theta_0 e^{-\pi} = \qty{-0.0432}{mrad}$, tức gậy lệch qua phương thẳng đứng \qty{4.3}{\%} của góc ban đầu.
:::

::: hint exr:lpl-resonance
Ở (a), $X = s/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$; tách $1/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$ thành các phân thức theo $s^2$. Ở (b), lấy đạo hàm $1/(s^2 + 1)$ theo $s$. Ở (c), chặn mỗi hàm cos bởi $1$.
:::

::: answer exr:lpl-resonance
(a) $X = s/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$. (b) $x = \tfrac{1}{2}t\sin t$. (c) $|x| \le 2/(\omega^2 - 1) = 2/0{,}44 = 4{,}545$, trong khi đường bao ở $\omega = 1$ đạt $t/2 = 20$ tại $t = 40$, lớn hơn bốn lần.
:::

::: solution exr:lpl-resonance
(a) Từ trạng thái nghỉ, $s^2X + X = s/(s^2 + \omega^2)$, nên $X = s/\bigl((s^2 + 1)(s^2 + \omega^2)\bigr)$. Tách thành các phân thức theo $s^2$,
$$ \frac{1}{(s^2 + 1)(s^2 + \omega^2)} = \frac{1}{\omega^2 - 1}\Bigl(\frac{1}{s^2 + 1} - \frac{1}{s^2 + \omega^2}\Bigr) . $$
Nhân với $s$ và dùng bảng: $x = (\cos t - \cos\omega t)/(\omega^2 - 1)$.

(b) Tại $\omega = 1$, $X = s/(s^2 + 1)^2$. Mà $-\frac{\mathrm{d}}{\mathrm{d}s}(s^2 + 1)^{-1} = 2s/(s^2 + 1)^2$, và theo @eq:lpl-times-t đây là biến đổi của $t\sin t$. Vậy $x = \tfrac{1}{2}t\sin t$. Đây cũng là giới hạn của (a) khi $\omega \to 1$.

(c) Mỗi hàm cos nằm giữa $-1$ và $1$, nên $|\cos t - \cos\omega t| \le 2$. Với $\omega = 1{,}2$, $\omega^2 - 1 = 0{,}44$, nên $|x| \le 4{,}545$ với mọi thời điểm. Ở $\omega = 1$, đường bao tại $t = 40$ bằng $20$, và $20/4{,}545 = 4{,}4$.

(d) Ở (a), các cực của $X$ là các cặp đơn $\pm i$ và $\pm i\omega$ trên trục ảo. Mỗi cặp cho một hàm cos không tăng cũng không tắt. Tại $\omega = 1$, lực kích thích đặt các cực của nó chồng lên các cực của hệ, và cực kép cho thừa số $t$ của @eq:lpl-times-t. @fig:lpl-exr-resonance cho thấy sự tăng đều và các phách bị chặn.
:::

::: answer exr:lpl-delay-practice
(a) $3e^{-2s}/s$. (b) $e^{-s}/s^2$. (c) $e^{-(t - 3)}\,\Theta(t - 3)$. (d) $2(e^{-s} - e^{-4s})/s$.
:::

::: solution exr:lpl-delay-practice
(a) Bậc thang $\Theta(t)$ có biến đổi $1/s$, và độ trễ \qty{2}{s} nhân nó với $e^{-2s}$ (@eq:lpl-t-shift). (b) Hàm dốc $t$ có biến đổi $1/s^2$, và $(t - 1)\,\Theta(t - 1)$ là hàm dốc ấy trễ \qty{1}{s}. Lưu ý $t\,\Theta(t - 1)$ thì khác: hàm này nhảy lên $1$ tại $t = 1$. (c) $1/(s + 1)$ thuộc về $e^{-t}$, và thừa số $e^{-3s}$ làm tín hiệu trễ tới khi bắt đầu tại $t = 3$. (d) Theo @eq:lpl-pulse với $V_0 = 2$, $d = 1$ và $T = 3$.
:::

::: answer exr:lpl-convolution-check
(a) $e^{-t} - e^{-2t}$. (b) $(1 - e^{-at})/a$, từ $\frac{1}{s(s + a)} = \frac{1}{a}\bigl(\frac{1}{s} - \frac{1}{s + a}\bigr)$.
:::

::: solution exr:lpl-convolution-check
(a) Theo thời gian, $\int_0^t e^{-(t - u)}\,e^{-2u}\,\mathrm{d}u = e^{-t}\int_0^t e^{-u}\,\mathrm{d}u = e^{-t}(1 - e^{-t}) = e^{-t} - e^{-2t}$. Trong miền $s$, tích là $1/\bigl((s + 1)(s + 2)\bigr)$. Quy tắc che cho $1$ tại $s = -1$ và $-1$ tại $s = -2$, nên tích bằng $1/(s + 1) - 1/(s + 2)$, tức biến đổi của $e^{-t} - e^{-2t}$.

(b) Theo thời gian, $\int_0^t \Theta(t - u)\,e^{-au}\,\mathrm{d}u = \int_0^t e^{-au}\,\mathrm{d}u = (1 - e^{-at})/a$. Trong miền $s$, $\frac{1}{s}\cdot\frac{1}{s + a} = \frac{1}{a}\bigl(\frac{1}{s} - \frac{1}{s + a}\bigr)$, và biến đổi ngược cho cùng kết quả. Đây là đáp ứng bậc thang của hệ có $h = e^{-at}$: tích phân của $h$ tới thời điểm $t$.
:::

::: answer exr:lpl-ramp
(a) $v_C = k\bigl(t - \tau + \tau e^{-t/\tau}\bigr)$. (b) $v_C = \qty{4.0067}{V}$ tại \qty{5}{ms}, so với \qty{5}{V} ở đầu vào. Khoảng cách tiến tới $k\tau = \qty{1}{V}$, tức độ trễ $\tau = \qty{1}{ms}$.
:::

::: solution exr:lpl-ramp
(a) Hàm dốc có $X = k/s^2$, nên $V_C = k/\bigl(s^2(1 + \tau s)\bigr)$. Tách thành phân thức,
$$ \frac{1}{s^2(1 + \tau s)} = \frac{1}{s^2} - \frac{\tau}{s} + \frac{\tau}{s + 1/\tau} , $$
và quy đồng mẫu số sẽ xác nhận đẳng thức này. Vậy $v_C = k\bigl(t - \tau + \tau e^{-t/\tau}\bigr)$.

(b) Tại \qty{5}{ms}, $v_C = \qty{1}{V/ms} \times (5 - 1 + e^{-5})\,\unit{ms} = \qty{4.0067}{V}$. Khi $e^{-t/\tau}$ đã tắt, $v_C = k(t - \tau)$: đầu ra lặp lại đầu vào sau $\tau$, như @fig:lpl-exr-ramp cho thấy. Gần $s = 0$, $1/(1 + \tau s) \approx e^{-\tau s}$, tức độ trễ $\tau$ tới bậc nhất.
:::

::: answer exr:lpl-two-pulses
(a) $V_C = V_0\bigl(e^{-sd_1} - e^{-s(d_1 + T)} + e^{-sd_2} - e^{-s(d_2 + T)}\bigr)/\bigl(s(1 + \tau s)\bigr)$, với $d_1 = \qty{1}{ms}$, $d_2 = \qty{3}{ms}$ và $T = \qty{1}{ms}$. (b) \qty{3.5883}{V}, cao hơn đỉnh \qty{3.1606}{V} của xung đơn là \qty{0.4277}{V}.
:::

::: solution exr:lpl-two-pulses
(a) Đầu vào là tổng hai xung dạng @eq:lpl-pulse, nên biến đổi là tổng hai số hạng như thế. Mỗi số hạng được nhân với $H = 1/(1 + \tau s)$.

(b) Mạch tuyến tính, nên $v_C$ là tổng hai bản sao của @eq:lpl-rc-pulse. Tại $t = \qty{4}{ms}$, xung thứ nhất đã tắt dần \qty{2}{ms} kể từ đỉnh, nên còn lại $3{,}1606\,e^{-2} = \qty{0.4277}{V}$. Xung thứ hai kết thúc đúng lúc ấy và cho đỉnh riêng, \qty{3.1606}{V}. Tổng là \qty{3.5883}{V}. Chuỗi xung như thế leo dần qua từng đỉnh tới một dạng ổn định, như @fig:lpl-exr-two-pulses cho thấy.
:::

::: answer exr:lpl-rl-divider
(a) $H_R = 1/(1 + sL/R)$, với cực tại $-R/L = \qty{-10000}{s^{-1}}$. (b) $v_R = 2{,}0\bigl(1 - e^{-t/\tau}\bigr)$ vôn, với $\tau = L/R = \qty{0.1}{ms}$. (c) $H_L = sL/(R + sL)$. Hàm này có không điểm tại $s = 0$, nên $H_L(0) = 0$ và điện áp trên cuộn cảm dừng ở không.
:::

::: solution exr:lpl-rl-divider
(a) Các tổng trở $R$ và $sL$ mắc nối tiếp, và điện trở nhận phần $R/(R + sL) = 1/(1 + sL/R)$. Cực nằm tại $s = -R/L = -100/0{,}010 = \qty{-10000}{s^{-1}}$, ứng với hằng số thời gian $L/R = \qty{0.1}{ms}$.

(b) $V_R = 2/\bigl(s(1 + s L/R)\bigr) = 2/s - 2/(s + R/L)$, nên $v_R = 2(1 - e^{-Rt/L})$ vôn.

(c) Cuộn cảm nhận phần $sL/(R + sL)$. Với dòng không đổi, cuộn cảm chỉ là sợi dây, không có điện áp. Đáp ứng bậc thang trên cuộn cảm là $2e^{-Rt/L}$ vôn, bắt đầu ở trọn \qty{2.0}{V} và dừng ở không.
:::

::: answer exr:lpl-charged-start
(a) $V_C = v_0(s + 2\alpha)/(s^2 + 2\alpha s + \omega_0^2)$. (b) $v_C = v_0\,e^{-\alpha t}\bigl(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t\bigr)$. (c) Bằng không tại \qty{0.63085}{ms}; thấp nhất $-5e^{-\pi/3} = \qty{-1.7546}{V}$ tại \qty{1.0472}{ms}. (d) $V_C = v_0/s - v_0 H_C/s$.
:::

::: solution exr:lpl-charged-start
(a) Vòng mạch gồm $R$, $sL$, $1/(sC)$ và nguồn $v_0/s$. Gọi $I$ là dòng chạy về phía bản lúc đầu tích điện dương. Tổng điện áp quanh vòng cho $(R + sL)I + I/(sC) + v_0/s = 0$. Vậy $I = -v_0 C/(LC\,s^2 + RC\,s + 1)$, và
$$ V_C = \frac{I}{sC} + \frac{v_0}{s} = \frac{v_0}{s}\Bigl(1 - \frac{1}{LC\,s^2 + RC\,s + 1}\Bigr) = \frac{v_0\,(s + 2\alpha)}{s^2 + 2\alpha s + \omega_0^2} . $$
Đây là @eq:lpl-free với $v'(0) = 0$.

(b) Viết $s + 2\alpha = (s + \alpha) + \alpha$ trên mẫu $(s + \alpha)^2 + \omega_\mathrm{d}^2$. Các hàng tắt dần của bảng cho $v_C = v_0\,e^{-\alpha t}\bigl(\cos\omega_\mathrm{d}t + (\alpha/\omega_\mathrm{d})\sin\omega_\mathrm{d}t\bigr)$, với $\alpha/\omega_\mathrm{d} = 1/3$.

(c) $v_C = 0$ khi $\tan\omega_\mathrm{d}t = -3$, lần đầu tại $\omega_\mathrm{d}t = \pi - \arctan 3 = 1{,}8925$, nên $t = \qty{0.63085}{ms}$. Độ dốc là $-v_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$, triệt tiêu lần tiếp theo tại $t = \pi/\omega_\mathrm{d} = \qty{1.0472}{ms}$. Ở đó $v_C = -5\,e^{-\pi/3} = \qty{-1.7546}{V}$, và điện tích trên hai bản đã đổi dấu.

(d) Từ (a), $V_C = v_0/s - v_0 H_C(s)/s$. Số hạng thứ hai là đáp ứng bậc thang của @ex:lpl-rlc-step với $V_0 = v_0$. Vậy dao động tự do bằng \qty{5}{V} trừ bậc thang ấy, và điểm thấp nhất đối xứng với đỉnh \qty{6.7546}{V} qua mức \qty{5}{V}.
:::

::: hint exr:lpl-overshoot-design
Ở (a), độ dốc của đáp ứng bậc thang là đáp ứng xung, triệt tiêu lần đầu tại $t = \pi/\omega_\mathrm{d}$. Ở (b), chia $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \alpha^2}$ cho $\alpha$. Ở (c), giải $Q$ trước, rồi dùng $R = \sqrt{L/C}/Q$.
:::

::: answer exr:lpl-overshoot-design
(a) Đỉnh tại $t = \pi/\omega_\mathrm{d}$ là $V_0(1 + e^{-\pi\alpha/\omega_\mathrm{d}})$. (b) $e^{-\pi/\sqrt{4Q^2 - 1}}$. (c) $Q = 0{,}84580$, nên $R = \qty{373.88}{\Omega}$, với đỉnh tại \qty{1.2317}{ms}.
:::

::: solution exr:lpl-overshoot-design
(a) Theo @ex:lpl-rlc-step, $v_C = V_0\bigl[1 - e^{-\alpha t}(\cos\omega_\mathrm{d}t + (\alpha/\omega_\mathrm{d})\sin\omega_\mathrm{d}t)\bigr]$. Độ dốc là $V_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$, triệt tiêu lần đầu sau lúc bắt đầu tại $t = \pi/\omega_\mathrm{d}$. Ở đó cos bằng $-1$ và sin bằng $0$, nên $v_C = V_0(1 + e^{-\pi\alpha/\omega_\mathrm{d}})$.

(b) $\omega_\mathrm{d}/\alpha = \sqrt{\omega_0^2/\alpha^2 - 1} = \sqrt{4Q^2 - 1}$, nên tỉ lệ là $e^{-\pi/\sqrt{4Q^2 - 1}}$. Ở \qty{200}{\Omega}, $Q = 1{,}5811$ và $\sqrt{4Q^2 - 1} = 3$, cho $e^{-\pi/3} = 0{,}351$, như trong @ex:lpl-rlc-step.

(c) Đặt tỉ lệ bằng $0{,}1$: $\sqrt{4Q^2 - 1} = \pi/\ln 10 = 1{,}3644$, nên $4Q^2 = 2{,}8615$ và $Q = 0{,}84580$. Vì $Q = \omega_0 L/R = \sqrt{L/C}/R$, ta có $R = \qty{316.23}{\Omega}/0{,}84580 = \qty{373.88}{\Omega}$. Khi đó $\alpha = R/2L = \qty{1869.4}{s^{-1}}$ và $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \alpha^2} = \qty{2550.6}{s^{-1}}$. Đỉnh đến tại $\pi/\omega_\mathrm{d} = \qty{1.2317}{ms}$. @fig:lpl-exr-overshoot cho thấy độ vượt giảm nhanh gần \qty{374}{\Omega} và mất hẳn tại $R_\mathrm{c}$.
:::

::: answer exr:lpl-lab-poles
(a) $\alpha = \qty{1000.1}{s^{-1}}$, $\omega_\mathrm{d} = \qty{3000.4}{s^{-1}}$, các cực $(-1000{,}1 \pm 3000{,}4i)\,\unit{s^{-1}}$ và $Q = 1{,}581$. (b) $R = \qty{245.3}{\Omega}$ và $C = \qty{0.972}{\mu F}$.
:::

::: solution exr:lpl-lab-poles
(a) Theo @eq:lpl-decrement, $\alpha = \Lambda/T_\mathrm{d} = 2{,}0943/\qty{2.0941}{ms} = \qty{1000.1}{s^{-1}}$, và $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{3000.4}{s^{-1}}$. Khi đó $\omega_0 = \sqrt{\alpha^2 + \omega_\mathrm{d}^2} = \qty{3162.7}{s^{-1}}$ và $Q = \omega_0/2\alpha = 1{,}581$.

(b) Lúc này $\alpha = 2{,}6/\qty{2.12}{ms} = \qty{1226.4}{s^{-1}}$ và $\omega_\mathrm{d} = 2\pi/\qty{2.12}{ms} = \qty{2963.8}{s^{-1}}$. Điện trở tổng là $2L\alpha = \qty{245.3}{\Omega}$. Ngoài ra $\omega_0 = \sqrt{\alpha^2 + \omega_\mathrm{d}^2} = \qty{3207.5}{s^{-1}}$, nên $C = 1/(L\omega_0^2) = \qty{0.972}{\mu F}$. Tụ ấy thấp hơn giá trị ghi \qty{2.8}{\%}, nằm trong dung sai thông thường. Phần \qty{45}{\Omega} dư ra có thể đến từ lõi hoặc dây quấn của cuộn cảm.
:::

::: hint exr:lpl-lab-sampling
Ở (a), $v_C' = I/C$, với dòng của @ex:lpl-rlc-current. Lấy đạo hàm thêm lần nữa rồi đặt $t = \pi/\omega_\mathrm{d}$. Ở (b), đặt $|t - t_\mathrm{p}| = \Delta/2$.
:::

::: answer exr:lpl-lab-sampling
(a) $v_C''(t_\mathrm{p}) = -\omega_0^2 A_1$. (b) Tới $\omega_0^2\Delta^2/8 = 0{,}0151$, tức \qty{1.5}{\%} của $A_1$. (c) $\Delta \le \sqrt{0{,}008}/\omega_0 = \qty{28.3}{\mu s}$, khoảng \qty{35}{kHz}.
:::

::: solution exr:lpl-lab-sampling
(a) Theo @ex:lpl-rlc-current, $v_C' = I/C = V_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$. Đạo hàm tiếp theo là $V_0(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}(\omega_\mathrm{d}\cos\omega_\mathrm{d}t - \alpha\sin\omega_\mathrm{d}t)$. Tại $t_\mathrm{p}$, cos bằng $-1$ và sin bằng $0$, nên $v_C'' = -\omega_0^2 V_0 e^{-\pi\alpha/\omega_\mathrm{d}} = -\omega_0^2 A_1$. Độ dốc tại đó bằng không, nên chuỗi Taylor cho độ vượt $A_1\bigl[1 - \tfrac{1}{2}\omega_0^2(t - t_\mathrm{p})^2\bigr]$.

(b) Mẫu cao nhất nằm trong khoảng $\Delta/2$ quanh đỉnh. Vậy mẫu ấy đọc thấp nhiều nhất $\tfrac{1}{2}\omega_0^2(\Delta/2)^2 = \omega_0^2\Delta^2/8 = (3162{,}3 \times 110 \times 10^{-6})^2/8 = 0{,}0151$ của $A_1$. Trong bài thực hành, mẫu tại \qty{1.10}{ms} cách đỉnh \qty{52.8}{\mu s}, và công thức cho $1{,}7546 \times 0{,}9861 = \qty{1.7301}{V}$, so với \qty{1.7310}{V} trong mô hình.

(c) $\omega_0^2\Delta^2/8 \le 0{,}001$ cho $\Delta \le \sqrt{0{,}008}/\omega_0 = \qty{28.3}{\mu s}$, nhanh gấp khoảng bốn lần analogRead. Parabol qua ba mẫu, như ở @fig:lpl-exr-sampling, chỉ lệch \qty{0.2}{\%} dù lấy mẫu ở tốc độ chậm hơn.
:::
