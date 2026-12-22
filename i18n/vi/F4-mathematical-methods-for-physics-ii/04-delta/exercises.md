---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/04-delta/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Xung lượng và quy tắc chọn lọc

::: exercise exr:dlt-predict-check {level=1 kind=computation}
Quay lại @fig:dlt-predict và dự đoán của bạn. Xích đu cùng người ngồi có khối lượng \qty{25}{kg}, và chu kì là \qty{3.0}{s}. (a) Tìm xung lượng của mỗi cú đẩy. (b) Coi mỗi cú đẩy là một cú hích @eq:dlt-kick. Tìm tốc độ nó truyền cho xích đu đang đứng yên và biên độ dao động sau đó. (c) Cú đẩy nào cho dao động lớn hơn? Dự đoán của bạn có đúng không?
:::

::: exercise exr:dlt-sift-practice {level=1 kind=computation}
Tính (a) $\int_{-\infty}^{\infty}\sin x\,\delta(x - \pi/6)\,\mathrm{d}x$, (b) $\int_{-1}^{1}e^{x}\,\delta(x - 2)\,\mathrm{d}x$, (c) $\int_{-\infty}^{\infty}(x^3 + 1)\,\delta(x + 1)\,\mathrm{d}x$ và (d) $\int_{-\infty}^{\infty}e^{-x}\,\delta(2x - 1)\,\mathrm{d}x$.
:::

::: exercise exr:dlt-units {level=1 kind=computation}
(a) Cho biết đơn vị của $\delta(t)$ với $t$ tính bằng giây, của $\delta(x)$ với $x$ tính bằng mét, của $\delta^3(\mathbf{r})$ và của $\delta(\omega)$ với $\omega$ tính bằng \unit{rad/s}. (b) Búa truyền cho đinh xung lượng \qty{3.0}{N s} tại $t = \qty{2.0}{s}$. Viết lực dưới dạng hàm delta, và kiểm tra rằng hai vế đều tính bằng niutơn. (c) Hạt cườm \qty{2.0}{g} nằm tại $x = \qty{0.30}{m}$ trên một thanh mảnh. Viết khối lượng trên đơn vị dài của nó.
:::

::: exercise exr:dlt-rect-average {level=2 kind=derivation}
Xung bề rộng $\varepsilon$ tiến về hàm delta nhanh đến đâu? (a) Chứng tỏ rằng với hình chữ nhật của @eq:dlt-families, $\int f\,\delta_\varepsilon\,\mathrm{d}x$ bằng trung bình của $f$ trên $|x| < \varepsilon/2$. (b) Khai triển Taylor $f$ quanh $0$, và chứng tỏ rằng tới bậc hai, trung bình đó là $f(0) + f''(0)\,\varepsilon^2/24$. (c) Làm tương tự với hàm Gauss, và tìm thừa số thay cho $1/24$. (d) So sánh cả hai với các con số của @ex:dlt-sift-three cho $f = \cos x$ và $\varepsilon = 0{,}3$. (e) Vì sao hàm Lorentz không qua được phép thử này?
:::

## Các quy tắc của hàm delta

::: exercise exr:dlt-scale-proof {level=2 kind=derivation}
(a) Chứng minh @eq:dlt-scale với $a < 0$ bằng phép đổi biến $u = ax$, và chỉ ra dấu của $a$ đi đâu. (b) Tính $\int_{-\infty}^{\infty}e^{x}\,\delta(4 - 2x)\,\mathrm{d}x$. (c) Chứng tỏ @eq:dlt-scale là trường hợp $g(x) = ax$ của @eq:dlt-composite.
:::

::: exercise exr:dlt-energy-shell {level=2 kind=computation}
Đếm các trạng thái có năng lượng cố định cần $\delta(E - p^2/2m)$ cho hạt trên một đường thẳng. (a) Chứng tỏ $\int f(p)\,\delta(E - p^2/2m)\,\mathrm{d}p = m[f(p_0) + f(-p_0)]/p_0$, với $p_0 = \sqrt{2mE}$. (b) Chứng tỏ $\int\delta(E - p^2/2m)\,\mathrm{d}p = 2/v$, với $v$ là tốc độ ứng với năng lượng $E$. (c) Tính nó cho electron \qty{1.0}{eV}, và cho biết đơn vị.
:::

::: exercise exr:dlt-kinks {level=1 kind=computation}
(a) Viết $|x|$ bằng hàm bậc thang, và tìm đạo hàm cấp một và cấp hai của nó. (b) Làm tương tự với $f(x) = \Theta(x)\,e^{-x}$. (c) Kiểm tra (b) bằng cách lấy tích phân $f'$ trên cả đường thẳng. @fig:dlt-exr-kinks vẽ cả hai hàm và các đạo hàm của chúng.
:::

::: figure fig:dlt-exr-kinks {fig=f4-04-exr-kinks width=1}
Các hàm của @exr:dlt-kinks. (a) $|x|$ (màu mực), đạo hàm $2\Theta(x) - 1$ (màu nhấn) và đạo hàm cấp hai, hàm delta trọng số $2$ tại $0$ (mũi tên). (b) $\Theta(x)\,e^{-x}$ (màu mực) và đạo hàm (màu nhấn): $-e^{-x}$ với $x > 0$, kèm hàm delta trọng số $1$ tại bước nhảy (mũi tên).
:::

## Nguồn điểm

::: exercise exr:dlt-shell-charge {level=2 kind=computation}
Vỏ cầu mảnh bán kính $R$ mang điện tích $Q$ phân bố đều trên mặt. (a) Viết mật độ dưới dạng $\rho = \sigma\,\delta(r - R)$, và tìm $\sigma$ từ điện tích toàn phần. (b) Tính $\sigma$ với $Q = \qty{1.0}{nC}$ và $R = \qty{5.0}{cm}$. (c) Định luật Gauss làm trường nhảy một lượng $\sigma/\varepsilon_0$ khi đi qua vỏ. Tìm bước nhảy đó, và so sánh với trường $Q/4\pi\varepsilon_0 R^2$ ở mặt ngoài của vỏ. (d) Viết mật độ của mặt phẳng $z = 0$ mang điện tích $\sigma$ trên đơn vị diện tích.
:::

::: exercise exr:dlt-yukawa {level=3 kind=derivation}
Trong plasma hay dung dịch điện li, điện thế của điện tích điểm bị chắn: $\phi \propto e^{-r/\lambda}/r$, với độ dài chắn $\lambda$. (a) Ở xa gốc, dùng $\nabla^2 f = (1/r)\,\mathrm{d}^2(rf)/\mathrm{d}r^2$ để tìm $\nabla^2(e^{-r/\lambda}/r)$. (b) Tìm thông lượng của gradient của $e^{-r/\lambda}/r$ ra khỏi mặt cầu bán kính $R$, và giới hạn của nó khi $R$ co lại. (c) Suy ra $\nabla^2(e^{-r/\lambda}/r) = e^{-r/\lambda}/(\lambda^2 r) - 4\pi\,\delta^3(\mathbf{r})$. (d) Kiểm tra (c) bằng định lí divergence trên quả cầu bán kính $R$, với $\lambda = 1$. @fig:dlt-exr-yukawa so sánh điện thế bị chắn với $1/r$.
:::

::: figure fig:dlt-exr-yukawa {fig=f4-04-exr-yukawa width=1}
Điện thế bị chắn của @exr:dlt-yukawa với $\lambda = 1$. (a) $e^{-r}/r$ (màu nhấn) và $1/r$ (nét đứt) theo $r$: gần gốc hai hàm trùng nhau. (b) Thông lượng của gradient ra khỏi mặt cầu bán kính $R$, $-4\pi(1 + R)\,e^{-R}$ (màu nhấn). Khi $R$ co lại nó tiến về $-4\pi$ (nét đứt), trọng số của hàm delta.
:::

## Hàm delta và phép biến đổi

::: exercise exr:dlt-rect-tap {level=2 kind=computation}
Mô hình hóa cú gõ của @ex:dlt-click bằng hình chữ nhật \qty{10}{N} trong \qty{1.0}{ms}, với cùng xung lượng \qty{0.010}{N s} như nửa hình sin. (a) Viết $|\tilde{F}|/J$ của hình chữ nhật nhờ Chương 3. (b) Nó còn nằm trong phạm vi $1\,\%$ của $J$ tới tần số nào? So sánh với nửa hình sin của @ex:dlt-click. (c) Tính $|\tilde{F}|/J$ tại \qty{880}{Hz} cho cả hai dạng. Dạng nào khởi nốt của chiếc ly mạnh hơn? @fig:dlt-exr-rect-tap vẽ cả hai phổ.
:::

::: figure fig:dlt-exr-rect-tap {fig=f4-04-exr-rect-tap width=0.8}
Phổ của hai cú gõ \qty{1.0}{ms} có cùng xung lượng, $|\tilde{F}|/J$ theo tần số: hình chữ nhật (màu mực) và nửa hình sin (màu nhấn). Đường nét đứt đánh dấu \qty{880}{Hz}.
:::

::: exercise exr:dlt-cos-squared {level=1 kind=computation}
(a) Dùng @eq:dlt-cosine và một hằng số để tìm biến đổi của $\cos^2\omega_0 t$. (b) Các vạch nằm ở đâu, và trọng số bao nhiêu? (c) Đèn chạy điện lưới \qty{50}{Hz} có độ sáng $\propto\cos^2\omega_0 t$ với $\omega_0/2\pi = \qty{50}{Hz}$. Đèn nhấp nháy ở tần số nào?
:::

::: exercise exr:dlt-poisson {level=3 kind=derivation}
Hàm lược cho một quy tắc tổng, tổng Poisson. (a) Nhân hai vế của @eq:dlt-comb với $f(t)$, lấy $T_\mathrm{s} = 1$, rồi tích phân, và chứng tỏ $\sum_n f(n) = \sum_m\tilde{f}(2\pi m)$. (b) Áp dụng cho $f = e^{-t^2/2\sigma^2}$, và chứng tỏ $\sum_n e^{-n^2/2\sigma^2} = \sigma\sqrt{2\pi}\sum_m e^{-2\pi^2\sigma^2m^2}$. (c) Với $\sigma = 1$ và với $\sigma = 0{,}5$, tổng các mẫu cách $\sigma\sqrt{2\pi}$ bao xa? (d) Điều này nói gì về việc lấy mẫu hàm Gauss mỗi đơn vị một lần? @fig:dlt-exr-poisson vẽ trường hợp $\sigma = 0{,}5$.
:::

::: figure fig:dlt-exr-poisson {fig=f4-04-exr-poisson width=1}
Tổng Poisson của @exr:dlt-poisson với $\sigma = 0{,}5$. (a) Hàm Gauss $e^{-t^2/2\sigma^2}$ (màu mực) và các mẫu của nó tại các số nguyên (chấm), có tổng $1{,}271342$. (b) Biến đổi $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$ (nét đứt) và các bản sao cách nhau $2\pi$. Tổng của chúng (màu nhấn) bằng $1{,}271342$ tại $\omega = 0$, so với $\sigma\sqrt{2\pi} = 1{,}253314$ của một bản sao.
:::
