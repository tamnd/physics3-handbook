---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/04-delta/exercises.md
source_hash: "936bb2c8"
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

## Đáp ứng xung

::: exercise exr:dlt-kick-spring {level=1 kind=computation}
Xe đẩy \qty{0.50}{kg} gắn lò xo \qty{200}{N/m}, không ma sát, đứng yên ở vị trí cân bằng. Một búa truyền cho nó cú hích \qty{0.30}{N s}. (a) Tìm tốc độ ngay sau cú hích. (b) Viết đáp ứng xung $h(t)$ của xe bằng số. (c) Tìm biên độ của chuyển động sau đó.
:::

::: exercise exr:dlt-half-sine-ring {level=3 kind=derivation}
Cú đẩy phải ngắn đến đâu thì mới coi được là cú hích? Lấy mode của @ex:dlt-kick-ring và nửa hình sin có độ dài $\tau$, xung lượng $J$. (a) Dùng @eq:dlt-convolution để chứng tỏ sau cú đẩy, tiếng ngân bằng tiếng ngân của cú hích $J$ tại $t = \tau/2$ nhân với thừa số $\lvert\int F(t')\,e^{(\gamma - i\omega_\mathrm{d})(t' - \tau/2)}\,\mathrm{d}t'\rvert/J$. (b) Khi tắt dần yếu, chứng tỏ thừa số này bằng $\lvert\tilde{F}(\omega_0)\rvert/J = \lvert\cos(\omega_0\tau/2)\rvert/\lvert 1 - (\omega_0\tau/\pi)^2\rvert$. (c) Tính nó với $\tau = \qty{0.10}{ms}$, \qty{0.30}{ms} và \qty{1.0}{ms}. (d) Cú đẩy dài bao nhiêu thì không để lại tiếng ngân nào? @fig:dlt-exr-half-sine vẽ thừa số này.
:::

::: figure fig:dlt-exr-half-sine {fig=f4-04-exr-half-sine width=0.8}
Tiếng ngân sau nửa hình sin có độ dài $\tau$ trên mode \qty{880}{Hz} (màu mực), vẽ theo tỉ lệ với tiếng ngân sau cú hích cùng xung lượng. Các chấm đánh dấu các cú gõ \qty{0.10}{ms}, \qty{0.30}{ms} và \qty{1.0}{ms}, còn cú đẩy \qty{1.705}{ms} không để lại tiếng ngân nào.
:::

::: exercise exr:dlt-swing-kicks {level=2 kind=computation}
Xích đu của @exr:dlt-predict-check, khối lượng \qty{25}{kg} và chu kì \qty{3.0}{s}, có $Q = 30$. Mỗi chu kì, cha mẹ hích nó \qty{2.0}{N s} một lần, mỗi khi nó qua điểm thấp nhất theo chiều tiến. (a) Tìm biên độ sau cú hích đầu. (b) Dùng tổng các tiếng ngân để chứng tỏ sau $n$ cú hích biên độ bằng $A_1(1 - e^{-n\gamma T})/(1 - e^{-\gamma T})$, với $T$ là chu kì. (c) Biên độ của xích đu tiến tới giá trị nào? (d) Sau bao nhiêu cú hích thì nó đạt $90\,\%$ giá trị đó? @fig:dlt-exr-swing vẽ các biên độ.
:::

::: figure fig:dlt-exr-swing {fig=f4-04-exr-swing width=0.8}
Biên độ của xích đu trong @exr:dlt-swing-kicks ngay sau mỗi cú hích trong 40 cú đầu (chấm), với giới hạn \qty{38.4}{cm} (nét đứt). Cú hích đầu cho \qty{3.82}{cm}, và xích đu vượt $90\,\%$ giới hạn ở cú thứ 22.
:::

::: exercise exr:dlt-step-response {level=2 kind=derivation}
(a) Tích phân @eq:dlt-impulse-response từ $0$ đến $t$, và chứng tỏ đáp ứng với bậc thang lực đơn vị là hàm $s(t)$ của @ex:dlt-square-push. (b) Chứng tỏ $s(t) \to 1/m\omega_0^2$, độ giãn của lò xo dưới lực không đổi \qty{1}{N}. (c) Kiểm tra $s(0) = 0$ và $s'(0) = 0$, và giải thích vì sao bậc thang lực, khác với cú hích, không làm vận tốc nhảy.
:::

::: exercise exr:dlt-transfer-peak {level=2 kind=computation}
(a) Từ @eq:dlt-transfer, chứng tỏ $\lvert\tilde{h}(\omega_0)\rvert = Q/m\omega_0^2$. (b) Khi tắt dần yếu, chứng tỏ $\lvert\tilde{h}\rvert^2$ giảm còn nửa đỉnh tại $\omega \approx \omega_0 \pm \gamma$. (c) Tính đỉnh và toàn bề rộng tính bằng hertz cho mode của @ex:dlt-kick-ring. (d) Lực điều hòa biên độ \qty{1.0}{N} ở \qty{880}{Hz} kích thích mode này. Biên độ đạt tới bao nhiêu?
:::

::: exercise exr:dlt-rc-pulse {level=2 kind=computation}
Mạch lọc gồm điện trở và tụ điện có hằng số thời gian $\tau = \qty{1.0}{ms}$. Cú hích điện áp đơn vị cho lối ra $h(t) = \Theta(t)\,e^{-t/\tau}/\tau$, đáp ứng xung của mạch. Lối vào là xung \qty{1.0}{V} kéo dài \qty{2.0}{ms} từ $t = 0$. (a) Tìm lối ra theo @eq:dlt-convolution, trong lúc có xung và sau đó. (b) Lối ra bằng bao nhiêu ở \qty{2.0}{ms} và ở \qty{4.0}{ms}? (c) Chứng tỏ lối ra có cùng diện tích với lối vào. @fig:dlt-exr-rc vẽ cả hai.
:::

::: figure fig:dlt-exr-rc {fig=f4-04-exr-rc width=0.8}
Xung của @exr:dlt-rc-pulse, \qty{1.0}{V} trong \qty{2.0}{ms} (màu mực), và lối ra của mạch lọc (màu nhấn). Lối ra leo tới \qty{0.865}{V} khi xung kết thúc và giảm còn \qty{0.117}{V} ở \qty{4.0}{ms}.
:::

## Hàm delta là gì

::: exercise exr:dlt-distribution-rules {level=1 kind=computation}
Dùng $\langle\delta', \varphi\rangle = -\varphi'(0)$ và $\langle\delta'', \varphi\rangle = \varphi''(0)$. (a) Tính $\int_{-\infty}^{\infty}\delta'(x)\,e^{x}\cos x\,\mathrm{d}x$. (b) Tính $\int_{-\infty}^{\infty}\delta''(x)\,(x^2 + 3x)\,\mathrm{d}x$. (c) Chứng tỏ $\delta'(-x) = -\delta'(x)$, tức đạo hàm của hàm delta là hàm lẻ.
:::

::: exercise exr:dlt-bump-smooth {level=2 kind=derivation}
Vì sao hàm bướu @eq:dlt-bump là hàm thử? Đặt $g(x) = e^{-1/x}$ khi $x > 0$ và $g(x) = 0$ khi $x \le 0$. (a) Chứng tỏ khi $x > 0$ mỗi đạo hàm của $g$ có dạng $P_n(1/x)\,e^{-1/x}$, với $P_n$ là đa thức. (b) Chứng tỏ mỗi đạo hàm đó tiến về $0$ khi $x \to 0^+$, nên mọi đạo hàm của $g$ tồn tại tại $0$ và bằng $0$. (c) Viết hàm bướu qua $g$, và giải thích vì sao nó trơn và bằng không ngoài $(-1, 1)$.
:::

::: exercise exr:dlt-quadrupole {level=2 kind=computation}
Các điện tích $q$ tại $x = \pm d$ và $-2q$ tại $x = 0$ có tổng điện tích và tổng mômen lưỡng cực đều bằng không. (a) Chứng tỏ mật độ của chúng tiến tới $q d^2\,\delta''(x)$ khi $d$ co lại mà $qd^2$ giữ nguyên. (b) Chứng tỏ khi đó năng lượng trong thế $V$ tiến tới $qd^2\,V''(0)$. (c) Lấy $q = \qty{1.0}{nC}$, $d = \qty{2.0}{mm}$ và $V = V_0\cos(x/a)$, với $V_0 = \qty{100}{V}$ và $a = \qty{1.0}{cm}$. So sánh năng lượng chính xác với kết quả của (b). @fig:dlt-exr-quadrupole vẽ ba điện tích.
:::

::: figure fig:dlt-exr-quadrupole {fig=f4-04-exr-quadrupole width=1}
Các điện tích của @exr:dlt-quadrupole. (a) Ba điện tích $q$, $-2q$ và $q$ vẽ thành các xung Gauss rộng $0{,}05$, với $qd^2 = 1$ và $d = 0{,}5$ (nét đứt), $d = 0{,}25$ (màu mực). (b) Giới hạn $qd^2\,\delta_\varepsilon''$ với $\varepsilon = 0{,}1$ (màu nhấn): một gai chúc xuống ở giữa, kẹp giữa hai bướu hướng lên.
:::

## Thực hành

::: exercise exr:dlt-glass-lab-q {level=2 kind=computation}
Dùng kết quả của bài thực hành ở @sec:dlt-tap-lab, $Q_1 = 1100$ tại \qty{880.4}{Hz}. (a) Mode mạnh nhất ngân bao nhiêu chu kì trước khi biên độ giảm còn $1\,\%$? (b) Tìm toàn bề rộng vạch của nó tính bằng hertz, và độ dài bản ghi để biến đổi có bốn điểm trên bề rộng đó. (c) Rót nước vào ly làm mode này hạ xuống \qty{700}{Hz} với cùng $Q$. Thời gian tắt dần của nó bây giờ là bao nhiêu?
:::
