---
title: Bảng các phép biến đổi
source: content/F4-mathematical-methods-for-physics-ii/99-back/02-f4-transforms.md
source_hash: "2e53be94"
translator: agent
reviewed_by: ""
---

Trang này gom các phép biến đổi của Chương 3 đến Chương 5 vào một chỗ, cùng với các quy tắc biến một bài toán về tín hiệu thành đại số. Cột cuối ghi phương trình hay mục mà cuốn sách tìm ra mỗi dòng, để khi cần bạn có thể quay lại xem lí do. Mỗi sách đặt thừa số $2\pi$ và dấu trong số mũ ở những chỗ khác nhau. Trước khi lấy một dòng từ bảng của sách khác, hãy xem sách đó dùng quy ước nào.

## Biến đổi Fourier

Cuốn sách này viết phép biến đổi và phép biến đổi ngược là
$$ \tilde{f}(\omega) = \int_{-\infty}^{\infty} f(t)\,e^{-i\omega t}\,\mathrm{d}t , \qquad f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega t}\,\mathrm{d}\omega , $$
như ở @eq:ftr-transform và @eq:ftr-inverse. Cặp công thức này cũng dùng được trong không gian, với $x$ thay cho $t$ và $q$ thay cho $\omega$.

| $f(t)$ | $\tilde{f}(\omega)$ | Ở đâu |
| --- | --- | --- |
| $\delta(t)$ | $1$ | @eq:dlt-flat |
| $1$ | $2\pi\,\delta(\omega)$ | @sec:dlt-fourier |
| $e^{i\omega_0 t}$ | $2\pi\,\delta(\omega - \omega_0)$ | @sec:dlt-fourier |
| $\cos\omega_0 t$ | $\pi\,\delta(\omega - \omega_0) + \pi\,\delta(\omega + \omega_0)$ | @eq:dlt-cosine |
| $1$ khi $\lvert t\rvert < \tau/2$, $0$ ở ngoài | $\tau\operatorname{sinc}(\omega\tau/2)$, với $\operatorname{sinc}x = \sin x/x$ | @eq:ftr-rect |
| $e^{-t^2/2\sigma^2}$ | $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$ | @eq:ftr-gaussian |
| $e^{-\gamma t}e^{i\omega_0 t}$ khi $t \ge 0$, $0$ trước đó | $1/\bigl(\gamma + i(\omega - \omega_0)\bigr)$ | @eq:ftr-decay |
| $\sum_n\delta(t - nT_\mathrm{s})$ | $\omega_\mathrm{s}\sum_m\delta(\omega - m\omega_\mathrm{s})$, với $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$ | @eq:dlt-comb-transform |

| Tín hiệu | Biến đổi | Ở đâu |
| --- | --- | --- |
| $a f + b g$ | $a\tilde{f} + b\tilde{g}$ | @sec:ftr-rules |
| $f(t - t_0)$ | $e^{-i\omega t_0}\,\tilde{f}(\omega)$ | @eq:ftr-shift |
| $f(t)\cos\omega_0 t$ | $\tfrac{1}{2}\tilde{f}(\omega - \omega_0) + \tfrac{1}{2}\tilde{f}(\omega + \omega_0)$ | @eq:ftr-modulation |
| $f(at)$, với $a > 0$ | $\tilde{f}(\omega/a)/a$ | @eq:ftr-scaling |
| $f^{(n)}(t)$ | $(i\omega)^n\,\tilde{f}(\omega)$ | @eq:ftr-derivative |
| $(f * g)(t) = \int f(t')\,g(t - t')\,\mathrm{d}t'$ | $\tilde{f}(\omega)\,\tilde{g}(\omega)$ | @eq:ftr-convolution-rule |
| $f$ thực | $\tilde{f}(-\omega) = \overline{\tilde{f}(\omega)}$ | @eq:ftr-real |

Đi kèm các bảng là bốn điều cần nhớ.

- Năng lượng tính theo thời gian hay theo tần số đều như nhau: $\int\lvert f\rvert^2\,\mathrm{d}t = (1/2\pi)\int\lvert\tilde{f}\rvert^2\,\mathrm{d}\omega$ (@eq:ftr-parseval).
- Xung ngắn thì phổ rộng. Các độ rộng căn quân phương thỏa mãn $\Delta t\,\Delta\omega \ge \tfrac{1}{2}$, và dấu bằng xảy ra với hàm Gauss (@eq:ftr-width-rule). Với hàm Gauss, các độ rộng toàn phần ở nửa cực đại cho $\Delta t_{1/2}\,\Delta\nu_{1/2} = 0{,}441$ (@eq:ftr-fwhm-product).
- Ở xa màn chắn, biên độ của ánh sáng là biến đổi của phần mà màn cho đi qua, $\tilde{a}(k\sin\theta)$ (@eq:ftr-fraunhofer). Một khe rộng $d$ cho $I_0\operatorname{sinc}^2(\pi d\sin\theta/\lambda)$ (@eq:ftr-slit). Một lỗ tròn đường kính $D$ cho hình Airy $I_0\bigl(2J_1(v)/v\bigr)^2$ với $v = \pi D\sin\theta/\lambda$, và vòng tối đầu tiên của nó ở $\sin\theta_1 = 1{,}22\,\lambda/D$ (@eq:bsl-airy, @eq:bsl-rayleigh).
- Các mẫu lấy cách nhau $T_\mathrm{s}$ giữ được trọn tín hiệu khi phổ của nó bằng không với $\lvert\omega\rvert \ge \omega_\mathrm{max}$ và $\omega_\mathrm{s} > 2\omega_\mathrm{max}$ (@sec:ftr-sampling).

## Biến đổi Laplace

Biến đổi Laplace bắt đầu từ $0^-$, một khoảnh khắc trước $t = 0$, nên một hàm delta tại $t = 0$ cũng được tính trọn (@eq:lpl-definition):
$$ F(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t . $$
Với một tín hiệu bằng không trước $t = 0$, ta có $F(i\omega) = \tilde{f}(\omega)$, miễn là trục ảo nằm trong nửa mặt phẳng mà ở đó $F$ tồn tại (@sec:lpl-transform).

| $f(t)$ khi $t > 0$ | $F(s)$ | Tồn tại khi | Ở đâu |
| --- | --- | --- | --- |
| $\delta(t)$ | $1$ | mọi $s$ | @sec:lpl-transform |
| $\delta(t - d)$, với $d > 0$ | $e^{-sd}$ | mọi $s$ | @sec:lpl-shifts |
| $1$ | $1/s$ | $\operatorname{Re}s > 0$ | @eq:lpl-exp |
| $t^n$ | $n!/s^{n + 1}$ | $\operatorname{Re}s > 0$ | @eq:lpl-power |
| $e^{-at}$ | $1/(s + a)$ | $\operatorname{Re}s > -a$ | @eq:lpl-exp |
| $t\,e^{-at}$ | $1/(s + a)^2$ | $\operatorname{Re}s > -a$ | @eq:lpl-times-t |
| $\cos\omega t$ | $s/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ | @eq:lpl-trig |
| $\sin\omega t$ | $\omega/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ | @eq:lpl-trig |
| $e^{-at}\cos\omega t$ | $(s + a)/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ | @eq:lpl-s-shift |
| $e^{-at}\sin\omega t$ | $\omega/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ | @eq:lpl-s-shift |

| Tín hiệu | Biến đổi | Ở đâu |
| --- | --- | --- |
| $e^{-at}f(t)$ | $F(s + a)$ | @eq:lpl-s-shift |
| $f(t - d)\,\Theta(t - d)$, với $d \ge 0$ | $e^{-sd}\,F(s)$ | @eq:lpl-t-shift |
| $t\,f(t)$ | $-F'(s)$ | @eq:lpl-times-t |
| $f'(t)$ | $s\,F(s) - f(0^-)$ | @eq:lpl-derivative |
| $f''(t)$ | $s^2F(s) - s\,f(0^-) - f'(0^-)$ | @eq:lpl-second |
| $(h * x)(t) = \int_0^t h(t - u)\,x(u)\,\mathrm{d}u$ | $H(s)\,X(s)$ | @eq:lpl-convolution |

Các bảng này cũng đi kèm bốn điều cần nhớ.

- Một hệ đang đứng yên, nhận tín hiệu vào $X$, cho tín hiệu ra $Y = H(s)\,X(s)$. Hàm truyền $H$ là biến đổi của đáp ứng xung $h$ (@eq:lpl-h).
- Một phân thức có các cực đơn $p_k$ tách thành $\sum A_k/(s - p_k)$, với $A_k = P(p_k)/Q'(p_k)$ theo quy tắc che, nên mỗi cực cho một mode $A_k e^{p_k t}$ (@eq:lpl-fractions, @eq:lpl-cover-up).
- Giá trị cuối là $\lim_{s \to 0} s\,Y(s)$, nhưng chỉ khi mọi cực của $sY$ nằm ở nửa trái mặt phẳng. Giá trị tại $t = 0^+$, một khoảnh khắc sau khi bắt đầu, là $\lim_{s \to \infty} s\,Y(s)$ (@eq:lpl-final-value).
- Trong một mạch đang đứng yên, điện trở, cuộn cảm và tụ điện có tổng trở $R$, $sL$ và $1/(sC)$, và chúng ghép với nhau như các điện trở (@eq:lpl-impedance).
