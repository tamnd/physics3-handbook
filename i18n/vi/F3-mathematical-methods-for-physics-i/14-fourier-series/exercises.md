---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/exercises.md
source_hash: "a83e0d48"
translator: agent
reviewed_by: ""
---

## Tín hiệu và các hệ số

::: exercise exr:fsr-harmonics {level=1 kind=computation}
Một điện áp là $s(t) = 2 + 3\cos(100\pi t) + 4\sin(300\pi t)$ tính bằng vôn, với $t$ tính bằng giây. (a) Tìm chu kì và tần số cơ bản của nó. (b) Nó có những hoạ âm nào? Tìm biên độ $A_n$ và pha $\varphi_n$ của mỗi hoạ âm. (c) Tìm giá trị trung bình của $s^2$, và công suất trung bình mà điện áp này cấp cho một điện trở \qty{10}{\ohm}.
:::

::: exercise exr:fsr-missing-fundamental {level=1 kind=context}
Một loa phát ba sóng sin có cùng biên độ, ở \qty{200}{Hz}, \qty{300}{Hz} và \qty{400}{Hz}. (a) Tìm chu kì của tổng. (b) Ba sóng sin là các hoạ âm của tần số cơ bản nào, và chúng là những hoạ âm bậc nào? (c) Người ta nghe được một âm có độ cao \qty{100}{Hz}, dù không có thành phần nào ở \qty{100}{Hz}. Điều gì quyết định độ cao của một nốt: thành phần thấp nhất, thành phần cao nhất hay chu kì của nó?
:::

::: exercise exr:fsr-full-wave {level=2 kind=computation}
Một bộ chỉnh lưu toàn sóng biến điện áp lưới $V_0\sin(2\pi \times \qty{50}{Hz} \times t)$ thành $V_0\lvert\sin(2\pi \times \qty{50}{Hz} \times t)\rvert$, như trong @fig:fsr-exr-full-wave. (a) Tìm chu kì và tần số cơ bản của điện áp ra. (b) Điện áp ra là chẵn hay lẻ quanh $t = 0$? Những hệ số nào bằng không? (c) Chứng tỏ rằng giá trị trung bình của nó là $2V_0/\pi$, và hoạ âm bậc $n$ của nó có $a_n = -4V_0/\left(\pi(4n^2 - 1)\right)$. Dùng $2\sin x\cos y = \sin(x + y) + \sin(x - y)$. (d) Số hạng hằng số chiếm bao nhiêu phần giá trị trung bình của $s^2$?
:::

::: figure fig:fsr-exr-full-wave {fig=f3-14-exr-full-wave width=0.7}
Sóng sin của lưới điện (nét đứt) và điện áp ra của một bộ chỉnh lưu toàn sóng (màu nhấn) của @exr:fsr-full-wave. Đường màu xám là giá trị trung bình của điện áp ra.
:::

::: exercise exr:fsr-pulse {level=2 kind=computation}
Một chuỗi xung có độ cao $A$, độ rộng $\tau$ và chu kì $T$, với một xung có tâm tại $t = 0$, như trong @fig:fsr-exr-pulse. (a) Chứng tỏ rằng $a_0/2 = A\tau/T$, rằng $b_n = 0$, và rằng $a_n = \left(2A/(n\pi)\right)\sin(n\pi\tau/T)$. (b) Tìm $a_1$ đến $a_4$ với $\tau = T/4$. Những hoạ âm nào vắng mặt? (c) Các hệ số của những hoạ âm đầu tiên thay đổi thế nào khi các xung hẹp hơn chu kì rất nhiều?
:::

::: figure fig:fsr-exr-pulse {fig=f3-14-exr-pulse width=0.7}
Chuỗi xung của @exr:fsr-pulse, với các xung rộng một phần tư chu kì.
:::

::: exercise exr:fsr-shifted-square {level=1 kind=derivation}
Sóng vuông $s(t)$ của @eq:fsr-square-series được dời sớm hơn một phần tư chu kì: $u(t) = s(t + T/4)$, như trong @fig:fsr-exr-shifted-square. (a) Chứng tỏ rằng $u$ là hàm chẵn. (b) Thay $t + T/4$ vào @eq:fsr-square-series và tìm chuỗi của $u$. (c) So sánh các biên độ và các pha của hai chuỗi.
:::

::: figure fig:fsr-exr-shifted-square {fig=f3-14-exr-shifted-square width=0.7}
Sóng vuông của @eq:fsr-square-series (nét đứt) và cùng sóng đó dời sớm hơn một phần tư chu kì (màu nhấn), cho @exr:fsr-shifted-square.
:::

::: exercise exr:fsr-triangle-direct {level=2 kind=derivation}
Tìm các hệ số của sóng tam giác của @ex:fsr-triangle trực tiếp từ @eq:fsr-coefficients. Dùng tính đối xứng để viết $a_n$ thành một tích phân trên $0 < t < T/2$, và tích phân từng phần. Kiểm tra kết quả của bạn với @eq:fsr-triangle-series.
:::

::: exercise exr:fsr-sawtooth {level=2 kind=derivation}
(a) Tìm $b_n$ của sóng răng cưa $s = 2At/T$ trên $-T/2 < t < T/2$ bằng tích phân từng phần, và kiểm tra @eq:fsr-sawtooth-series. (b) Thay $t = T/4$ vào chuỗi, và tìm tổng $1 - 1/3 + 1/5 - 1/7 + \dots$ (c) Tại $t = T/2$ chuỗi có tổng bằng 0. Giải thích tại sao.
:::

## Sự hội tụ, độ vọt lố và công suất

::: exercise exr:fsr-parabola {level=3 kind=derivation}
Tín hiệu $s(t) = t^2$ trên $-\pi < t < \pi$ lặp lại với chu kì $2\pi$, nên $\omega = 1$, như trong @fig:fsr-exr-parabola. (a) Chứng tỏ rằng $a_0/2 = \pi^2/3$ và $a_n = 4(-1)^n/n^2$. (b) Thay $t = \pi$ vào chuỗi, và tìm $1 + 1/4 + 1/9 + \dots$ (c) Dùng đẳng thức Parseval @eq:fsr-parseval để tìm $1 + 1/2^4 + 1/3^4 + \dots$ (d) Các hệ số giảm như $1/n^2$. Đặc điểm nào của tín hiệu quyết định tốc độ này?
:::

::: figure fig:fsr-exr-parabola {fig=f3-14-exr-parabola width=0.7}
Parabol tuần hoàn của @exr:fsr-parabola. Các chấm đánh dấu $t = 0$ và $t = \pi$.
:::

::: exercise exr:fsr-clipped {level=2 kind=context}
Điện áp ra của một bộ khuếch đại có độ lớn nhiều nhất là \qty{1}{V}, dù dương hay âm. Tín hiệu vào là một sóng sin biên độ \qty{1.5}{V}, nên các đỉnh trên và đỉnh dưới của tín hiệu ra bị cắt bỏ, như trong @fig:fsr-exr-clipped. (a) Tín hiệu ra có thể có những hoạ âm nào? Dùng tính đối xứng của nó. (b) Tính bằng máy, ta được $b_1 = \qty{1.171}{V}$ và $b_3 = \qty{0.176}{V}$. Tìm mức của hoạ âm bậc 3 theo đêxiben. (c) Một người chơi guitar tăng tín hiệu vào cho tới khi tín hiệu ra bị xén. Tại sao âm nghe chói hơn?
:::

::: figure fig:fsr-exr-clipped {fig=f3-14-exr-clipped width=0.7}
Một sóng sin biên độ \qty{1.5}{V} (nét đứt) và dạng bị xén của nó (màu nhấn), cho @exr:fsr-clipped.
:::

::: exercise exr:fsr-phase {level=2 kind=computation}
@fig:fsr-exr-phase cho thấy $s_1 = \sin x + \tfrac{1}{3}\sin 3x$ và $s_2 = \sin x - \tfrac{1}{3}\sin 3x$. (a) Tìm giá trị trung bình của $s^2$ với mỗi tín hiệu. (b) Tìm đỉnh của mỗi tín hiệu. Với $s_1$, cho đạo hàm bằng không, và dùng $\cos x + \cos 3x = 2\cos 2x\cos x$. (c) Tín hiệu nào cần một dải lớn hơn của bộ khuếch đại, và lớn hơn bao nhiêu lần? Tín hiệu nào trông giống sóng vuông hơn, và tại sao?
:::

::: figure fig:fsr-exr-phase {fig=f3-14-exr-phase width=1}
Hai tín hiệu của @exr:fsr-phase, mỗi tín hiệu với hai hoạ âm của nó (nét đứt). Chúng có cùng các biên độ hoạ âm.
:::

::: exercise exr:fsr-scope {level=1 kind=estimation}
Một máy hiện sóng có dải thông \qty{20}{MHz} hiển thị một sóng vuông từ 0 đến \qty{5}{V} ở \qty{2}{MHz}. Coi máy hiện sóng là một bộ lọc cắt dứt khoát: nó cho qua mọi hoạ âm dưới \qty{20}{MHz} và chặn mọi hoạ âm cao hơn. (a) Nó cho qua những hoạ âm nào? (b) Ước lượng điện áp cao nhất trên màn hình, và cho biết nó xuất hiện bao lâu sau bước nhảy. (c) Điều gì thay đổi với dải thông \qty{200}{MHz}?
:::

::: exercise exr:fsr-rms-error {level=2 kind=computation}
(a) Dùng @eq:fsr-parseval để chứng tỏ rằng sai số hiệu dụng của $S_N$ của sóng vuông, chia cho $A$, là căn bậc hai của tổng các $8/(n\pi)^2$ với mọi $n > N$ lẻ. (b) Với $N$ lớn, tổng đó gần bằng $4/(\pi^2 N)$. Bạn cần bao nhiêu hoạ âm để có sai số hiệu dụng 10 phần trăm? (c) Sóng tam giác cần bao nhiêu hoạ âm cho cùng sai số đó? Dùng @fig:fsr-decay b.
:::

::: exercise exr:fsr-decibel-spectrum {level=1 kind=computation}
Một máy phân tích phổ hiển thị một tín hiệu tuần hoàn ở \qty{1}{kHz} với các vạch ở \qty{1}{kHz}, \qty{3}{kHz}, \qty{5}{kHz} và \qty{7}{kHz}, ở các mức 0, $-19{,}1$, $-28{,}0$ và $-33{,}8$ dB. (a) Tìm $A_3/A_1$, $A_5/A_1$ và $A_7/A_1$. Đó là sóng nào của @sec:fsr-three-waves? (b) Một tín hiệu thứ hai có cùng các vạch đó và thêm một vạch ở \qty{2}{kHz} ở mức $-40$ dB. Vạch này cho bạn biết gì về hình dạng của sóng?
:::

## Dữ liệu lấy mẫu

::: exercise exr:fsr-sampled-orthogonality {level=2 kind=derivation}
Lấy 12 mẫu mỗi năm vào giữa các tháng, $t_k = (k - 1/2)/12$ tính bằng năm, $k = 1, \dots, 12$. (a) Chứng tỏ rằng $\sum_k e^{2\pi i m t_k} = 0$ với $m = 1, \dots, 11$. Dùng tổng của một cấp số nhân. (b) Chứng tỏ rằng $\sum_k \cos(2\pi m t_k)\cos(2\pi n t_k) = 6\,\delta_{mn}$ với $1 \le m, n \le 5$, trong đó $\delta_{mn}$ bằng 1 nếu $m = n$ và bằng 0 nếu không. (c) Chứng tỏ rằng các mẫu của $\cos(2\pi \times 7t)$ là các mẫu của $-\cos(2\pi \times 5t)$. Điều này có nghĩa gì đối với hoạ âm bậc 7 của một chuỗi số liệu có 12 mẫu mỗi năm?
:::

::: exercise exr:fsr-co2-quadratic {level=3 kind=data}
Dùng 120 giá trị trung bình hằng tháng của `mauna-loa-co2` từ 2015 đến 2024. (a) Khớp parabol $a + bx + cx^2$, với $x = t - 2020$ tính bằng năm, bằng phương pháp bình phương tối thiểu. (b) Bỏ parabol đi, và tìm $A_1$ và $A_2$ bằng @eq:fsr-sampled-coefficients. So sánh chúng với @ex:fsr-co2-cycle. (c) Tìm giá trị hiệu dụng của các phần dư sau hai hoạ âm, và phần dư trung bình của mỗi năm. (d) Ở Chương 10 ta đã thấy các giá trị trung bình hằng năm từ 1990 đến 2020 cong lên rõ rệt. Trong mười năm này, độ cong có rõ rệt không? Nếu không, các phần dư cho thấy điều gì?
:::

## Bài thực hành

::: exercise exr:fsr-lab-predict {level=1 kind=computation}
Trước khi bạn phát sóng vuông của @lab:fsr-square-wave, bạn đo các sóng sin và được các độ cao trung bình $H_1 = 9{,}16$, $H_3 = 89{,}7$, $H_5 = 106{,}0$ và $H_7 = 96{,}9$. (a) Dự đoán tỉ số $P_3/P_1$ của các vạch của sóng vuông, và đổi nó ra đêxiben. (b) Vạch nào của phổ cao nhất? (c) So sánh (a) với giá trị đo được $3{,}207(5)$.
:::

::: exercise exr:fsr-lab-sawtooth {level=2 kind=computation}
Điện thoại A của @lab:fsr-square-wave phát một sóng răng cưa \qty{200}{Hz} có cùng đỉnh và ở cùng âm lượng. Các hệ số của nó là $\lvert b_n\rvert = 2A/(n\pi)$ với mọi $n$. (a) Những vạch nào xuất hiện trong phổ? (b) Một sóng sin có đỉnh $A$ cho độ cao $H_n$, nên hoạ âm $n$ cho $P_n = (\lvert b_n\rvert/A)\,H_n$. Dự đoán $P_1$ và $P_3$ với các độ cao của @exr:fsr-lab-predict, và so sánh chúng với các giá trị của sóng vuông. (c) Chứng tỏ rằng hai sóng có cùng $P_3/P_1$. Nhìn vào đâu trên màn hình thì phân biệt được hai sóng?
:::

::: exercise exr:fsr-lab-bins {level=2 kind=context}
Điện thoại B của @lab:fsr-square-wave lấy 4096 mẫu với 48000 mẫu mỗi giây, và phổ của nó có các điểm cách nhau \qty{11.72}{Hz}. (a) Một bản ghi dài bao lâu, và nó chứa bao nhiêu chu kì của \qty{200}{Hz}? (b) Các tần số 200, 600, 1000 và \qty{1400}{Hz} rơi vào đâu, tính theo các bước \qty{11.72}{Hz}? (c) Với một cửa sổ Hann, như trong @fig:fsr-lab-spectrum, một vạch nằm cách điểm gần nhất $\delta$ bước có số đọc thấp hơn giá trị đúng: nó bị nhân với thừa số $\operatorname{sinc}\delta/(1 - \delta^2)$, trong đó $\operatorname{sinc}\delta = \sin(\pi\delta)/(\pi\delta)$. Tìm thừa số này ở \qty{200}{Hz} và ở \qty{1400}{Hz}, và ảnh hưởng của nó lên $P_7/P_1$. (d) Vì sao @eq:fsr-lab-ratio loại bỏ được sai số này? (e) Âm nào gần \qty{200}{Hz} có mọi hoạ âm rơi đúng vào một điểm của phổ?
:::
