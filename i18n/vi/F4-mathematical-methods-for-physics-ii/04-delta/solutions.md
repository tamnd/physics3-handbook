---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/04-delta/solutions.md
source_hash: "38aaccba"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dlt-ready
1. Động lượng đổi từ $\qty{0.057}{kg}\times\qty{20}{m/s}$ theo một chiều thành cùng độ lớn theo chiều kia, nên xung lượng là $2\times 0{,}057\times 20 = \qty{2.28}{N s}$, ngược với chiều ban đầu của bóng.
2. Thông lượng là $q/\varepsilon_0$, và không phụ thuộc vào $R$: trường giảm như $1/R^2$ còn diện tích tăng như $R^2$.
3. $\sigma\sqrt{2\pi}$, nên hàm Gauss có diện tích $1$ cao $1/(\sigma\sqrt{2\pi})$.
4. Biên độ giảm $e$ lần sau $2Q/\omega_0 = 100/(2\pi\times\qty{880}{Hz}) = \qty{18.1}{ms}$.
5. $\operatorname{sinc}(\omega\tau/2)$, tiến về $1$ tại mọi $\omega$ khi $\tau$ co lại.
:::

::: answer chk:dlt-impulse
1. Không cú nào. Cả hai có xung lượng \qty{2.0}{N s}, nên đều để lại cho vật động lượng \qty{2.0}{kg.m/s}.
2. $2^2 + 3 = 7$, và $0$, vì hàm delta nằm tại $x = -1$, ngoài khoảng từ $0$ đến $5$.
3. Culông trên mét. Đó là điện tích trên đơn vị dài của điện tích điểm tại $x = a$ trên đường thẳng.
:::

::: answer chk:dlt-rules
1. $\delta(3x - 6) = \delta(x - 2)/3$, nên tích phân bằng $2^2/3 = 4/3$.
2. Không điểm duy nhất trong khoảng là $x = \pi$, nơi $|\cos\pi| = 1$, nên $\delta(\sin x) = \delta(x - \pi)$.
3. $f' = \Theta(x)$, vì số hạng $x\,\delta(x)$ bằng không, và $f'' = \delta(x)$.
:::

::: answer chk:dlt-point-sources
1. $\rho(\mathbf{r}) = q\,\delta^3(\mathbf{r} - a\hat{\mathbf{z}}) - q\,\delta^3(\mathbf{r} + a\hat{\mathbf{z}})$.
2. Dây chạy \qty{10}{cm} trong khối, nên điện tích là $\qty{2.0}{nC/m}\times\qty{0.10}{m} = \qty{0.20}{nC}$.
3. $-4\pi$ trên quả cầu chứa $\mathbf{r}_0$, và $0$ trên quả cầu không chứa nó.
:::

::: answer chk:dlt-fourier
1. $e^{-i\omega\times\qty{2}{ms}}$, có độ lớn $1$ ở mọi tần số, kể cả \qty{1}{kHz}.
2. $\sin\omega_0 t = (e^{i\omega_0 t} - e^{-i\omega_0 t})/2i$ cho $-i\pi\,\delta(\omega - \omega_0) + i\pi\,\delta(\omega + \omega_0)$.
3. $1/\qty{0.50}{ms} = \qty{2.0}{kHz}$.
:::

## Bài tập

::: answer exr:dlt-predict-check
(a) Cả hai cú đẩy có xung lượng \qty{2.0}{N s}. (b) Mỗi cú cho tốc độ \qty{0.080}{m/s} và biên độ \qty{3.8}{cm}. (c) Hai dao động như nhau, vì xung lượng quyết định.
:::

::: solution exr:dlt-predict-check
(a) Hình chữ nhật có diện tích $\qty{40}{N}\times\qty{0.05}{s} = \qty{2.0}{N s}$. Hình tam giác có diện tích bằng nửa đáy nhân chiều cao, $\tfrac{1}{2}\times\qty{0.20}{s}\times\qty{20}{N} = \qty{2.0}{N s}$.

(b) Cả hai cú đẩy đều ngắn so với chu kì \qty{3.0}{s}, nên mỗi cú tác dụng như cú hích $J\,\delta(t)$. Xích đu rời vị trí nghỉ với tốc độ $J/m = \qty{2.0}{N s}/\qty{25}{kg} = \qty{0.080}{m/s}$. Sau đó xích đu chuyển động theo $x = (v/\omega_0)\sin\omega_0 t$, với $\omega_0 = 2\pi/\qty{3.0}{s} = \qty{2.094}{rad/s}$. Biên độ là $v/\omega_0 = \qty{0.0382}{m}$, khoảng \qty{3.8}{cm}.

(c) Hai biên độ bằng nhau, vì xích đu chỉ cảm nhận diện tích của mỗi cú đẩy chứ không cảm nhận hình dạng. Cú cao mà ngắn không thắng, cú dài mà nhẹ cũng không. Con số duy nhất quyết định là xung lượng.
:::

::: answer exr:dlt-sift-practice
(a) $1/2$. (b) $0$. (c) $0$. (d) $e^{-1/2}/2 = 0{,}303265$.
:::

::: solution exr:dlt-sift-practice
(a) Quy tắc chọn lọc @eq:dlt-sift cho $\sin(\pi/6) = 1/2$.

(b) Hàm delta nằm tại $x = 2$, ngoài khoảng từ $-1$ đến $1$. Hàm dưới dấu tích phân bằng không trên cả khoảng, nên tích phân bằng $0$.

(c) Quy tắc cho $(-1)^3 + 1 = 0$. Hàm delta nằm trong khoảng, nhưng hàm số tình cờ bằng không tại đó.

(d) Theo @eq:dlt-scale, $\delta(2x - 1) = \delta(2(x - 1/2)) = \delta(x - 1/2)/2$, nên tích phân bằng $e^{-1/2}/2 = 0{,}303265$.
:::

::: answer exr:dlt-units
(a) \unit{s^{-1}}, \unit{m^{-1}}, \unit{m^{-3}} và \unit{s/rad}. (b) $F(t) = \qty{3.0}{N s}\times\delta(t - \qty{2.0}{s})$. (c) $\qty{2.0}{g}\times\delta(x - \qty{0.30}{m})$, tính bằng gam trên mét.
:::

::: solution exr:dlt-units
(a) Tích phân $\int\delta(u)\,\mathrm{d}u = 1$ không có đơn vị, nên $\delta(u)$ có đơn vị của $1/u$. Từ đó $\delta(t)$ có đơn vị \unit{s^{-1}}, $\delta(x)$ có \unit{m^{-1}}, và $\delta^3(\mathbf{r})$, tích của ba hàm delta theo mét, có \unit{m^{-3}}. Với $\delta(\omega)$ đơn vị là \unit{s/rad}, hay giây khi bỏ radian.

(b) Lực là $F(t) = \qty{3.0}{N s}\times\delta(t - \qty{2.0}{s})$. Vế trái tính bằng niutơn, còn vế phải bằng niutơn giây nhân \unit{s^{-1}}, cũng là niutơn.

(c) Khối lượng trên đơn vị dài là $\mu(x) = \qty{2.0}{g}\times\delta(x - \qty{0.30}{m})$, tính bằng gam trên mét. Tích phân của nó dọc thanh là khối lượng \qty{2.0}{g} của hạt cườm.
:::

::: answer exr:dlt-rect-average
(b) $f(0) + f''(0)\,\varepsilon^2/24$. (c) $f(0) + f''(0)\,\varepsilon^2/2$, nên thừa số là $1/2$. (d) Với $\cos x$ và $\varepsilon = 0{,}3$, các ước lượng là $0{,}996250$ và $0{,}955$, so với $0{,}996254$ và $0{,}955997$. (e) Hàm Lorentz không có mômen bậc hai hữu hạn, và sai số là bậc một theo $\varepsilon$.
:::

::: solution exr:dlt-rect-average
(a) Hình chữ nhật bằng $1/\varepsilon$ trên $|x| < \varepsilon/2$ và bằng không bên ngoài, nên $\int f\,\delta_\varepsilon\,\mathrm{d}x = (1/\varepsilon)\int_{-\varepsilon/2}^{\varepsilon/2}f\,\mathrm{d}x$. Đây là tích phân của $f$ trên khoảng dài $\varepsilon$ chia cho độ dài ấy, tức trung bình của $f$ ở đó.

(b) Thay $f(x) = f(0) + f'(0)\,x + \tfrac{1}{2}f''(0)\,x^2 + \cdots$ vào trung bình. Xung là hàm chẵn, nên các lũy thừa lẻ có trung bình bằng không. Trung bình của $x^2$ trên khoảng là $(1/\varepsilon)\int_{-\varepsilon/2}^{\varepsilon/2}x^2\,\mathrm{d}x = \varepsilon^2/12$, và trung bình của $f$ là
$$ f(0) + \tfrac{1}{2}f''(0)\,\frac{\varepsilon^2}{12} = f(0) + f''(0)\,\frac{\varepsilon^2}{24} . $$

(c) Xung Gauss có trung bình của $x^2$ bằng $\varepsilon^2$, tức phương sai của nó, nên kết quả là $f(0) + f''(0)\,\varepsilon^2/2$. Thừa số là $1/2$, lớn gấp mười hai lần so với hình chữ nhật cùng $\varepsilon$, vì hàm Gauss trải diện tích ra xa hơn.

(d) Với $\cos x$, $f(0) = 1$ và $f''(0) = -1$. Với $\varepsilon = 0{,}3$ hình chữ nhật cho $1 - 0{,}09/24 = 0{,}996250$, so với giá trị đúng $0{,}996254$ của @ex:dlt-sift-three. Hàm Gauss cho $1 - 0{,}045 = 0{,}955$, so với $0{,}955997$. Phần còn lại là bậc bốn theo $\varepsilon$.

(e) Hàm Lorentz giảm như $1/x^2$, nên trung bình của $x^2$ dưới nó phân kì và (b) không có số hạng thứ hai hữu hạn. Thay vào đó, sai số là bậc một: với $\cos x$ kết quả đúng là $e^{-\varepsilon} = 1 - \varepsilon + \cdots$, và đó là lí do $0{,}740818$ nằm xa $1$ đến vậy.
:::

::: answer exr:dlt-scale-proof
(a) Việc đổi chỗ hai cận biến $1/a$ thành $1/|a|$. (b) $e^2/2 = 3{,}694528$. (c) Hàm $ax$ có một không điểm, tại $x = 0$, với $|g'| = |a|$.
:::

::: solution exr:dlt-scale-proof
(a) Đặt $u = ax$ với $a < 0$, nên $\mathrm{d}x = \mathrm{d}u/a$. Khi $x$ chạy từ $-\infty$ đến $\infty$, $u$ chạy từ $\infty$ đến $-\infty$:
$$ \int_{-\infty}^{\infty}f(x)\,\delta(ax)\,\mathrm{d}x = \frac{1}{a}\int_{\infty}^{-\infty}f(u/a)\,\delta(u)\,\mathrm{d}u = -\frac{1}{a}\int_{-\infty}^{\infty}f(u/a)\,\delta(u)\,\mathrm{d}u = \frac{f(0)}{|a|} . $$
Dấu của $a$ đi vào thứ tự hai cận, và đảo chúng lại cho dấu trừ làm $-1/a = 1/|a|$.

(b) $\delta(4 - 2x) = \delta(-2(x - 2)) = \delta(x - 2)/2$, nên tích phân bằng $e^2/2 = 3{,}694528$.

(c) Hàm $g(x) = ax$ có một không điểm đơn $x = 0$, tại đó $g' = a$. Tổng của @eq:dlt-composite có một số hạng, $\delta(x)/|a|$, chính là @eq:dlt-scale.
:::

::: answer exr:dlt-energy-shell
(b) $2m/p_0 = 2/v$. (c) Electron có $v = \qty{5.931e5}{m/s}$, và tích phân bằng \qty{3.372e-6}{s/m}.
:::

::: solution exr:dlt-energy-shell
(a) Theo $p$, hàm $g(p) = E - p^2/2m$ có các không điểm $p = \pm p_0$ với $p_0 = \sqrt{2mE}$. Độ dốc tại đó là $g'(\pm p_0) = \mp p_0/m$, có độ lớn $p_0/m$. Theo @eq:dlt-composite,
$$ \delta(E - p^2/2m) = \frac{m}{p_0}\bigl[\delta(p - p_0) + \delta(p + p_0)\bigr] , $$
và quy tắc chọn lọc cho $m[f(p_0) + f(-p_0)]/p_0$.

(b) Với $f = 1$ kết quả là $2m/p_0$. Vì $p_0 = mv$, nó bằng $2/v$. Công thức đếm các động lượng ứng với bước năng lượng nhỏ $\mathrm{d}E$. Vì $\mathrm{d}E = v\,\mathrm{d}p$, bước ấy phủ $\mathrm{d}p = \mathrm{d}E/v$ ở mỗi phía trong hai phía. Vậy với cùng bước năng lượng, hạt chậm có khoảng động lượng rộng hơn.

(c) Với electron \qty{1.0}{eV}, $v = \sqrt{2E/m_\mathrm{e}} = \sqrt{2\times\qty{1.602e-19}{J}/\const[4]{m_e}} = \qty{5.931e5}{m/s}$, và $2/v = \qty{3.372e-6}{s/m}$. Kiểm tra đơn vị: $\delta(E)$ tính bằng \unit{J^{-1}} còn $\mathrm{d}p$ bằng \unit{kg.m/s}, và \unit{kg.m/s} chia cho \unit{J} là \unit{s/m}.
:::

::: answer exr:dlt-kinks
(a) $|x| = x[2\Theta(x) - 1]$, với $|x|' = 2\Theta(x) - 1$ và $|x|'' = 2\delta(x)$. (b) $f' = \delta(x) - \Theta(x)\,e^{-x}$. (c) $1 - 1 = 0$, bằng $f(\infty) - f(-\infty)$.
:::

::: solution exr:dlt-kinks
(a) $|x|$ bằng $-x$ khi $x < 0$ và bằng $x$ khi $x > 0$, nên $|x| = x[2\Theta(x) - 1]$. Quy tắc tích cho $|x|' = 2\Theta(x) - 1 + 2x\,\delta(x)$, và $x\,\delta(x) = 0$, vì quy tắc chọn lọc cho nó giá trị $0$ tại $x = 0$. Đạo hàm là dấu của $x$, bậc thang cao $2$. Đạo hàm của nó là $|x|'' = 2\delta(x)$, hàm delta có trọng số bằng độ cao của bước nhảy.

(b) Quy tắc tích cho $f' = \delta(x)\,e^{-x} - \Theta(x)\,e^{-x}$. Thừa số $e^{-x}$ cạnh hàm delta có thể thay bằng giá trị $1$ của nó tại $x = 0$, nên $f' = \delta(x) - \Theta(x)\,e^{-x}$. Hàm delta ghi lại bước nhảy từ $0$ lên $1$ tại gốc, còn số hạng thứ hai ghi lại sự giảm sau đó.

(c) $\int_{-\infty}^{\infty}f'\,\mathrm{d}x = 1 - \int_0^{\infty}e^{-x}\,\mathrm{d}x = 1 - 1 = 0$, và $f(\infty) - f(-\infty) = 0 - 0 = 0$. Không có hàm delta thì tích phân sẽ là $-1$, và quy tắc $\int f' = f(\infty) - f(-\infty)$ sẽ sai.
:::

::: answer exr:dlt-shell-charge
(a) $\sigma = Q/4\pi R^2$. (b) $\sigma = \qty{3.183e-8}{C/m^2}$, tức \qty{31.8}{nC/m^2}. (c) Bước nhảy là \qty{3595}{V/m}, bằng toàn bộ trường bên ngoài, vì trường bên trong bằng không. (d) $\rho = \sigma\,\delta(z)$.
:::

::: solution exr:dlt-shell-charge
(a) Điện tích là tích phân thể tích của mật độ trong tọa độ cầu, $\int_0^{\infty}\sigma\,\delta(r - R)\,4\pi r^2\,\mathrm{d}r = 4\pi R^2\sigma$. Cho nó bằng $Q$ ta được $\sigma = Q/4\pi R^2$, điện tích trên đơn vị diện tích của vỏ. Hàm delta $\delta(r - R)$ có đơn vị \unit{m^{-1}}, nên $\sigma$ có đơn vị \unit{C/m^2}, đúng như phải có.

(b) $\sigma = \qty{1.0e-9}{C}/(4\pi\times(\qty{0.050}{m})^2) = \qty{3.183e-8}{C/m^2}$.

(c) $\sigma/\varepsilon_0 = \qty{3.183e-8}{C/m^2}/\const[4]{epsilon_0} = \qty{3595}{V/m}$. Trường ở mặt ngoài là $Q/4\pi\varepsilon_0 R^2 = \qty{1.0e-9}{C}/(4\pi\times\const[4]{epsilon_0}\times(\qty{0.050}{m})^2) = \qty{3595}{V/m}$, cũng bằng thế. Hai giá trị khớp nhau vì trường trong vỏ bằng không, nên toàn bộ trường bên ngoài là bước nhảy.

(d) Mặt phẳng chứa điện tích $\sigma$ trên mỗi đơn vị diện tích của mặt $z = 0$, nên $\rho = \sigma\,\delta(z)$. Tích phân của nó theo $z$ qua mặt cho lại $\sigma$.
:::

::: hint exr:dlt-yukawa
Ở (a), $r f = e^{-r/\lambda}$, và đạo hàm cấp hai dễ tính. Ở (b), thông lượng bằng $4\pi R^2$ nhân đạo hàm theo bán kính của $e^{-r/\lambda}/r$ tại $R$. Ở (c), so sánh tích phân thể tích trên quả cầu nhỏ của phần trơn tìm được ở (a) với thông lượng ở (b).
:::

::: answer exr:dlt-yukawa
(a) $e^{-r/\lambda}/(\lambda^2 r)$ với $r > 0$. (b) $-4\pi(1 + R/\lambda)\,e^{-R/\lambda}$, tiến về $-4\pi$. (d) Với $\lambda = 1$ và $R = 1$ hai vế đều cho $-8\pi/e = -9{,}2458$.
:::

::: solution exr:dlt-yukawa
(a) Với $f = e^{-r/\lambda}/r$, $rf = e^{-r/\lambda}$ và $\mathrm{d}^2(rf)/\mathrm{d}r^2 = e^{-r/\lambda}/\lambda^2$. Chia cho $r$ được $\nabla^2 f = e^{-r/\lambda}/(\lambda^2 r)$ với $r > 0$. Nó dương, trong khi $\nabla^2(1/r)$ bằng không ở đó.

(b) Đạo hàm theo bán kính là $\mathrm{d}f/\mathrm{d}r = -e^{-r/\lambda}(1/r^2 + 1/\lambda r)$. Nhân với diện tích $4\pi R^2$, thông lượng ra khỏi mặt cầu là
$$ \Phi(R) = -4\pi\Bigl(1 + \frac{R}{\lambda}\Bigr)e^{-R/\lambda} , $$
và khi $R$ co lại nó tiến về $-4\pi$, như với $1/r$. Gần gốc, hiệu ứng chắn chưa kịp tác dụng.

(c) Phần trơn ở (a) có tích phân $\int_0^R e^{-r/\lambda}/(\lambda^2 r)\,4\pi r^2\,\mathrm{d}r = 4\pi[1 - (1 + R/\lambda)e^{-R/\lambda}]$ trên quả cầu bán kính $R$. Tích phân này tiến về không khi $R$ co lại, trong khi theo định lí divergence, toàn bộ tích phân của $\nabla^2 f$ là thông lượng, tiến về $-4\pi$. Phải có thứ gì đó trọng số $-4\pi$ nằm tại gốc, như với $1/r$ trong @eq:dlt-laplacian, nên $\nabla^2 f = e^{-r/\lambda}/(\lambda^2 r) - 4\pi\,\delta^3(\mathbf{r})$.

(d) Với $\lambda = 1$, vế phải của (c) có tích phân thể tích $4\pi[1 - (1 + R)e^{-R}] - 4\pi = -4\pi(1 + R)\,e^{-R}$, chính là thông lượng ở (b). Với $R = 1$ cả hai bằng $-8\pi/e = -9{,}2458$, và @fig:dlt-exr-yukawa cho thấy thông lượng với mọi $R$.
:::

::: answer exr:dlt-rect-tap
(a) $|\sin(\omega\tau/2)/(\omega\tau/2)|$. (b) Tới \qty{78.1}{Hz}, so với \qty{103.6}{Hz} của nửa hình sin. (c) $0{,}133$ với hình chữ nhật và $0{,}443$ với nửa hình sin, nên nửa hình sin khởi nốt mạnh hơn.
:::

::: solution exr:dlt-rect-tap
(a) Hình chữ nhật cao $J/\tau$ và dài $\tau$ có biến đổi $J\operatorname{sinc}(\omega\tau/2)$ nhân một pha (Chương 3), nên $|\tilde{F}|/J = |\sin(\omega\tau/2)/(\omega\tau/2)|$.

(b) Hàm sinc bằng $0{,}99$ tại $x = \omega\tau/2 = 0{,}2453$, nên $\omega\tau = 0{,}4906$ và $\nu = 0{,}4906/(2\pi\times\qty{1.0}{ms}) = \qty{78.1}{Hz}$. Nửa hình sin giữ phẳng tới $\omega\tau = 0{,}6510$, tức \qty{103.6}{Hz}. Hình chữ nhật giữ nhiều lực hơn ở hai đầu, nên có bề rộng căn quân phương $\tau/\sqrt{12} = \qty{0.289}{ms}$, so với \qty{0.218}{ms} của nửa hình sin. Xung rộng hơn có phổ hẹp hơn.

(c) Tại \qty{880}{Hz}, $\omega\tau/2 = \pi\times 0{,}88 = 2{,}765$, và hình chữ nhật cho $\sin(2{,}765)/2{,}765 = 0{,}133$. Nửa hình sin cho $0{,}443$ (@ex:dlt-click). Hình chữ nhật có không điểm đầu tiên tại \qty{1.0}{kHz}, gần nốt. Vì thế nó đẩy nốt của chiếc ly yếu hơn nửa hình sin khoảng ba lần.
:::

::: answer exr:dlt-cos-squared
(a) $\pi\,\delta(\omega) + \tfrac{\pi}{2}\delta(\omega - 2\omega_0) + \tfrac{\pi}{2}\delta(\omega + 2\omega_0)$. (b) Tại $0$ với trọng số $\pi$, và tại $\pm 2\omega_0$ với trọng số $\pi/2$ mỗi vạch. (c) Tại \qty{100}{Hz}.
:::

::: solution exr:dlt-cos-squared
(a) $\cos^2\omega_0 t = \tfrac{1}{2} + \tfrac{1}{2}\cos 2\omega_0 t$. Hằng số $1/2$ có biến đổi $\tfrac{1}{2}\times 2\pi\,\delta(\omega) = \pi\,\delta(\omega)$. Theo @eq:dlt-cosine với $2\omega_0$, số hạng thứ hai cho $\tfrac{\pi}{2}\delta(\omega - 2\omega_0) + \tfrac{\pi}{2}\delta(\omega + 2\omega_0)$.

(b) Có ba vạch: một vạch tại tần số không với trọng số $\pi$, tức độ sáng trung bình, và hai vạch tại $\pm 2\omega_0$ với trọng số $\pi/2$ mỗi vạch.

(c) Độ sáng không có vạch tại chính $\omega_0$. Nó nhấp nháy ở $2\omega_0$, tức \qty{100}{Hz}, vì dòng điện mạnh như nhau ở nửa chu kì âm và nửa chu kì dương.
:::

::: hint exr:dlt-poisson
Ở (a), $\int f(t)\,e^{i\omega t}\,\mathrm{d}t = \tilde{f}(-\omega)$, và tổng theo $m$ chạy qua cả $m$ dương lẫn âm. Ở (c), chỉ các số hạng $m = \pm 1$ là đáng kể.
:::

::: answer exr:dlt-poisson
(c) Với $\sigma = 1$ tổng là $2{,}506628288$, lớn hơn $\sqrt{2\pi} = 2{,}506628275$ một lượng $1{,}3\times 10^{-8}$. Với $\sigma = 0{,}5$ tổng là $1{,}271342$, lớn hơn $1{,}253314$ một lượng $1{,}44\,\%$. (d) Tổng các mẫu lấy mỗi đơn vị một lần cho diện tích của hàm Gauss tốt khi $\sigma$ cỡ $1$ trở lên.
:::

::: solution exr:dlt-poisson
(a) Nhân @eq:dlt-comb, với $T_\mathrm{s} = 1$ và $\omega_\mathrm{s} = 2\pi$, với $f(t)$ rồi lấy tích phân. Ở vế trái, quy tắc chọn lọc cho $\sum_n f(n)$. Ở vế phải, mỗi số hạng cho $\int f(t)\,e^{2\pi imt}\,\mathrm{d}t = \tilde{f}(-2\pi m)$. Vì $m$ chạy qua mọi số nguyên, $\sum_m\tilde{f}(-2\pi m) = \sum_m\tilde{f}(2\pi m)$, và
$$ \sum_n f(n) = \sum_m\tilde{f}(2\pi m) . $$

(b) Hàm Gauss có $\tilde{f}(\omega) = \sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$ (Chương 3). Tại $\omega = 2\pi m$ nó bằng $\sigma\sqrt{2\pi}\,e^{-2\pi^2\sigma^2 m^2}$, cho đúng tổng đã nêu.

(c) Số hạng $m = 0$ là $\sigma\sqrt{2\pi}$, diện tích của hàm Gauss, còn các số hạng $m = \pm 1$ thêm vào $2\sigma\sqrt{2\pi}\,e^{-2\pi^2\sigma^2}$. Với $\sigma = 1$ chúng thêm $2\times 2{,}5066\times e^{-19{,}74} = 1{,}3\times 10^{-8}$, nên tổng $2{,}506628288$ lớn hơn $\sqrt{2\pi} = 2{,}506628275$ chừng ấy. Với $\sigma = 0{,}5$ chúng thêm $2\times 1{,}2533\times e^{-4{,}935} = 0{,}018027$, nên tổng là $1{,}271342$, lớn hơn $1{,}253314$ một lượng $1{,}44\,\%$.

(d) Tổng các mẫu là ước lượng của diện tích, còn các bản sao của phổ tại $2\pi m$ là sai số của nó. Đây là @eq:ftr-copies của Chương 3 tại $\omega = 0$. Lấy mẫu mỗi đơn vị một lần là tốt khi biến đổi nhỏ tại $2\pi$, nên với hàm Gauss có $\sigma$ gần $1$ sai số nhỏ không đáng kể. Với $\sigma = 0{,}5$ các mẫu quá thưa, và @fig:dlt-exr-poisson cho thấy các bản sao chồng lên nhau.
:::
