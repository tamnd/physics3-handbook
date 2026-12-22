---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/exercises.md
source_hash: "7f3a2b99"
translator: agent
reviewed_by: ""
---

## Biến đổi của các xung

::: exercise exr:ftr-predict-check {level=1 kind=computation}
Quay lại @fig:ftr-predict và dự đoán của bạn. Mỗi đoạn âm là $f(t) = \cos(\omega_0 t)$ khi $|t| < \tau/2$ và bằng không bên ngoài, với $\omega_0/2\pi = \qty{1.0}{kHz}$. (a) Dùng @eq:ftr-rect và quy tắc điều biến @eq:ftr-modulation để viết biến đổi của một đoạn âm. (b) Tìm các không điểm đầu tiên ở mỗi phía của \qty{1.0}{kHz} với $\tau = \qty{2.0}{ms}$ và với $\tau = \qty{20}{ms}$. (c) Đoạn âm nào chứa dải rộng hơn, và rộng hơn theo thừa số nào? Dự đoán của bạn có đúng không?
:::

::: exercise exr:ftr-train-lines {level=1 kind=computation}
Một máy phát cho các xung \qty{5.0}{V} kéo dài \qty{2.0}{\mu s}, cứ mỗi \qty{10}{\mu s} một xung. (a) Tìm khoảng cách giữa các vạch, trung bình $c_0$ và độ lớn của $c_1$. (b) Những vạch nào bị khuyết? (c) Khoảng cách giữa các vạch và $c_0$ trở thành bao nhiêu khi chu kì là \qty{20}{\mu s}?
:::

::: exercise exr:ftr-two-sided {level=1 kind=computation}
(a) Tính biến đổi của $f(t) = e^{-|t|/\tau}$. (b) Kiểm tra kết quả của bạn bằng phép biến đổi ngược, với @eq:ctr-cos-integral. (c) Tại $\omega$ nào thì $\tilde{f}$ đã giảm còn một nửa đỉnh của nó?
:::

::: exercise exr:ftr-sinc-integral {level=2 kind=derivation}
Chứng tỏ rằng $\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$, tích phân đã dùng trong @ex:ftr-rectangle. Lấy tích phân $e^{iz}/z$ dọc trục thực từ $-R$ tới $-r$, quanh nửa đường tròn nhỏ bán kính $r$ phía trên $0$, dọc trục từ $r$ tới $R$, và quay về dọc nửa đường tròn lớn bán kính $R$. (a) Vì sao tích phân quanh đường đi khép kín này bằng không? (b) Chứng tỏ rằng nửa đường tròn lớn không đóng góp gì khi $R$ tăng, theo bổ đề Jordan @eq:ctr-jordan. (c) Chứng tỏ rằng nửa đường tròn nhỏ, đi từ $-r$ tới $r$ theo chiều kim đồng hồ, cho $-i\pi$ khi $r$ co lại. (d) Kết luận. @fig:ftr-exr-sinc-path cho thấy đường đi.
:::

::: figure fig:ftr-exr-sinc-path {fig=f4-03-exr-sinc-path width=0.8}
Đường đi của @exr:ftr-sinc-integral trong mặt phẳng $z$, vẽ với $r = 0{,}5$ và $R = 3$: trục thực từ $-R$ tới $-r$ và từ $r$ tới $R$, nửa đường tròn nhỏ $C_r$ phía trên $0$, đi theo chiều kim đồng hồ, và nửa đường tròn lớn $C_R$, đi ngược chiều kim đồng hồ (màu mực, có mũi tên). Điểm $0$ (vòng tròn rỗng), nơi $e^{iz}/z$ không giải tích, nằm bên ngoài miền mà đường đi bao quanh.
:::

::: exercise exr:ftr-doppler {level=2 kind=estimation}
Trong một đèn natri các nguyên tử chuyển động ngẫu nhiên, và mỗi nguyên tử thấy tần số của nó bị dịch một lượng $\nu_0 v/\const{c}$, với $v$ là tốc độ của nó dọc theo hướng nhìn. Độ tản mát của $v$ là một phân bố Gauss với giá trị căn quân phương $\sqrt{k_\mathrm{B}T/m}$, nên vạch cũng trở thành một hàm Gauss. (a) Ước lượng tốc độ căn quân phương của một nguyên tử natri, khối lượng \qty{22.99}{u}, ở \qty{500}{K}, và độ dịch tần số của vạch D2 đi kèm với nó. (b) Bề rộng toàn phần tại nửa cực đại của một hàm Gauss bằng $2\sqrt{2\ln 2}$ lần giá trị căn quân phương của nó. Tìm bề rộng của vạch và so sánh nó với bề rộng tự nhiên của @ex:ftr-sodium. (c) Vạch của đèn trông giống vạch nào trong hai vạch của @fig:ftr-exp-lorentz và @fig:ftr-gauss-path?
:::

::: exercise exr:ftr-gauss-ode {level=3 kind=derivation}
Suy ra biến đổi của một hàm Gauss theo cách thứ hai. (a) Lấy đạo hàm @eq:ftr-transform dưới dấu tích phân để chứng tỏ rằng $t f(t)$ có biến đổi $i\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$. (b) Hàm Gauss $f = e^{-t^2/2\sigma^2}$ thỏa mãn $f' = -tf/\sigma^2$. Lấy biến đổi của cả hai vế, và tìm một phương trình bậc nhất cho $\tilde{f}(\omega)$. (c) Giải nó với $\tilde{f}(0) = \sigma\sqrt{2\pi}$, và so sánh với @eq:ftr-gaussian.
:::

## Các quy tắc

::: exercise exr:ftr-rules-practice {level=1 kind=computation}
Xung $g(t) = e^{-t^2/2}$, với $t$ tính bằng giây, có biến đổi $\tilde{g}(\omega) = \sqrt{2\pi}\,e^{-\omega^2/2}$. Dùng các quy tắc của @sec:ftr-rules để tìm biến đổi của (a) $g(t - 3)$, (b) $g(2t)$, (c) $g(t)\cos 10t$ và (d) $t\,g(t)$.
:::

::: exercise exr:ftr-mains-filter {level=2 kind=data}
Một vôn kế số lấy trung bình tín hiệu vào của nó trong $\tau = \qty{20}{ms}$, một chu kì của điện lưới. @fig:ftr-exr-filter cho thấy độ lớn $|\tilde{g}|$ của thừa số mà phép lấy trung bình này đặt lên mỗi tần số. (a) Đọc từ hình các tần số mà vôn kế loại bỏ. (b) Tính thừa số tại \qty{5}{Hz}, \qty{10}{Hz} và \qty{25}{Hz} theo @ex:ftr-running-mean, và kiểm tra các giá trị của bạn trên hình. (c) Vì sao một vôn kế ở một nước có điện lưới \qty{60}{Hz} lấy trung bình trong một thời gian khác, và trong thời gian nào?
:::

::: figure fig:ftr-exr-filter {fig=f4-03-exr-filter width=0.8}
Vôn kế của @exr:ftr-mains-filter. Độ lớn $|\operatorname{sinc}(\pi\nu\tau)|$ của thừa số của một phép lấy trung bình trong $\tau = \qty{20}{ms}$ theo tần số $\nu$ từ $0$ tới \qty{200}{Hz} (màu mực), với lưới cách nhau \qty{10}{Hz} và $0{,}1$ của chiều cao.
:::

::: exercise exr:ftr-main-lobe {level=2 kind=computation}
(a) Chứng tỏ bằng @eq:ftr-parseval rằng phần năng lượng của một xung chữ nhật nằm trong thùy chính giữa của phổ của nó, $|\omega| < 2\pi/\tau$, là $(2/\pi)\int_0^\pi(\sin x/x)^2\,\mathrm{d}x$, bất kể $\tau$. (b) Tính nó bằng quy tắc Simpson trên sáu khoảng chia, và so sánh với giá trị $0{,}902823$ của một tổng mịn. (c) Một hàm mũ tắt dần có cùng phần năng lượng đó bên trong $|\omega - \omega_0| < a\gamma$ với $a$ bằng bao nhiêu? @fig:ftr-exr-main-lobe cho thấy hàm dưới dấu tích phân.
:::

::: figure fig:ftr-exr-main-lobe {fig=f4-03-exr-main-lobe width=0.8}
Hàm dưới dấu tích phân của @exr:ftr-main-lobe. $\operatorname{sinc}^2x$ theo $x/\pi$ từ $0$ tới $3$ (màu mực), với thùy chính giữa $0 < x < \pi$ được tô bóng và bảy điểm của quy tắc Simpson trên sáu khoảng chia (các chấm). Các thùy bên, ở ngoài $x = \pi$, có đỉnh bằng $0{,}047$ và $0{,}016$.
:::

::: exercise exr:ftr-two-pulses {level=2 kind=data}
Hai xung ánh sáng bằng nhau, xung này trễ hơn xung kia một khoảng $t_0$, đi vào một máy quang phổ. @fig:ftr-exr-two-pulses cho thấy phổ mà máy ghi được, theo độ lệch $\nu - \nu_0$ so với sóng mang. (a) Dùng @eq:ftr-shift để chứng tỏ rằng cặp xung có phổ năng lượng bằng $4\cos^2(\omega t_0/2)$ lần phổ năng lượng của một xung. (b) Đọc khoảng cách giữa các vân, và tìm $t_0$. (c) Đọc bề rộng toàn phần tại nửa cực đại của đường bao, và tìm bề rộng toàn phần tại nửa cực đại của cường độ của mỗi xung, nếu các xung là xung Gauss và bị giới hạn bởi biến đổi của chúng.
:::

::: figure fig:ftr-exr-two-pulses {fig=f4-03-exr-two-pulses width=1}
Máy quang phổ của @exr:ftr-two-pulses. Phổ năng lượng của cặp xung (màu nhấn), chia cho bốn lần đỉnh của một xung, và bốn lần phổ của một xung trên cùng thang đo, đường bao của các vân (nét đứt), theo độ lệch $\nu - \nu_0$ từ \qty{-4}{THz} tới \qty{4}{THz}, với lưới cách nhau \qty{0.5}{THz} và $0{,}1$ của chiều cao.
:::

## Độ rộng

::: exercise exr:ftr-width-estimate {level=1 kind=estimation}
Dùng quy tắc độ rộng @eq:ftr-width-rule để tìm băng thông căn quân phương nhỏ nhất, tính bằng \unit{rad/s} và bằng \unit{Hz}, của (a) một xung của một đường truyền tốc độ cao với $\Delta t = \qty{1}{ns}$, (b) một xung của một đầu dò siêu âm y tế với $\Delta t = \qty{0.5}{\mu s}$. (c) Đầu dò hoạt động gần \qty{5}{MHz}. Dải của (b) nhỏ hay lớn so với tần số đó?
:::

::: exercise exr:ftr-triangle-width {level=2 kind=derivation}
Xung tam giác $f(t) = 1 - |t|/a$ khi $|t| < a$, bằng không bên ngoài, là dạng của @fig:ftr-convolution. (a) Tính $\Delta t$ từ @eq:ftr-rms-widths. (b) Tính $\Delta\omega$ từ @eq:ftr-width-from-derivative. (c) Chứng tỏ rằng $\Delta t\,\Delta\omega = \sqrt{3/10}$ với mọi $a$, và so sánh với hàm Gauss. @fig:ftr-exr-triangle cho thấy xung tam giác và đạo hàm của nó.
:::

::: figure fig:ftr-exr-triangle {fig=f4-03-exr-triangle width=1}
Xung tam giác của @exr:ftr-triangle-width. (a) $f(t) = 1 - |t|/a$ theo $t/a$ (màu mực). (b) Đạo hàm $af'$ của nó (màu nhấn), bằng $+1$ khi $-a < t < 0$ và $-1$ khi $0 < t < a$, nhảy bậc tại $-a$, $0$ và $a$.
:::

::: exercise exr:ftr-wave-packet {level=3 kind=derivation}
Một hạt trên một đường thẳng ở trạng thái $\psi(x) = e^{-x^2/4s^2}e^{ik_0 x}$. (a) Chứng tỏ rằng $|\psi|^2$ có bề rộng căn quân phương $\Delta x = s$. (b) Tìm $\tilde{\psi}(k)$ bằng các quy tắc của @sec:ftr-rules, và chứng tỏ rằng $\Delta k = 1/(2s)$. (c) Với $p = \hbar k$, tìm $\Delta p$, và độ tản mát tốc độ của một electron bị giữ trong một bó sóng với $s = \qty{0.10}{nm}$, cỡ kích thước của một nguyên tử. @fig:ftr-exr-wave-packet vẽ bó sóng.
:::

::: figure fig:ftr-exr-wave-packet {fig=f4-03-exr-wave-packet width=1}
Bó sóng của @exr:ftr-wave-packet, vẽ với $k_0 s = 8$. (a) Phần thực của $\psi$ (màu mực) và đường bao $\pm e^{-x^2/4s^2}$ của nó (nét đứt), theo $x/s$. (b) $|\tilde{\psi}|^2$, chia cho đỉnh của nó, theo $(k - k_0)s$ (màu nhấn), với bề rộng căn quân phương $\Delta k\,s = 1/2$ được đánh dấu ở mỗi phía của tâm (các chấm, tại $e^{-1/2} = 0{,}607$).
:::
