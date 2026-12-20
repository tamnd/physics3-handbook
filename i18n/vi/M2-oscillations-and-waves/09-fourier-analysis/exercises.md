---
title: Bài tập
source: content/M2-oscillations-and-waves/09-fourier-analysis/exercises.md
source_hash: "94b07b45"
translator: agent:e1ch03
reviewed_by: ""
---

## Chuỗi phức và đẳng thức Parseval

::: exercise exr:fou-pwm {level=1 kind=computation}
Một bộ điều chỉnh độ sáng cấp cho một bóng đèn một dãy xung điện áp chữ nhật ở $\qty{1.0}{kHz}$. Mỗi xung có độ cao $\qty{5.0}{V}$ và kéo dài một phần tư chu kì, còn giữa các xung điện áp bằng không. (a) Tìm điện áp trung bình. (b) Tìm biên độ của các hoạ âm ở $\qty{1}{kHz}$ và $\qty{2}{kHz}$. (c) Những hoạ âm nào bị thiếu?
:::

::: exercise exr:fou-rectifier {level=2 kind=derivation}
Một bộ chỉnh lưu biến điện áp lưới thành $x(t) = A\lvert\sin(\pi t/T)\rvert$, lặp lại với chu kì $T$. (a) Chứng minh rằng $c_n = 2A/(\pi(1 - 4n^2))$. (b) Tìm giá trị trung bình và biên độ của hai hoạ âm đầu tiên dưới dạng bội của $A$. (c) Giá trị trung bình bình phương của $x$ là $A^2/2$. Phần nào của nó nằm trong giá trị trung bình, và phần nào nằm trong hoạ âm thứ nhất? (d) Điện lưới có tần số $\qty{50}{Hz}$. Tiếng ù của một bộ sạc rẻ tiền nằm ở những tần số nào?
:::

::: exercise exr:fou-triangle-wave {level=2 kind=derivation}
Một sóng tam giác tăng đều từ $-A$ đến $A$ trong nửa chu kì và giảm trở lại trong nửa còn lại. (a) Độ dốc của nó là một sóng vuông. Dùng việc đạo hàm của $c_ne^{in\omega_1 t}$ là $in\omega_1c_ne^{in\omega_1 t}$, cùng các hệ số ở @ex:fou-square-wave, để chứng minh rằng các hoạ âm lẻ của sóng tam giác có biên độ $8A/(\pi^2n^2)$ và các hoạ âm chẵn bị thiếu. (b) Giá trị trung bình bình phương của sóng tam giác là $A^2/3$. Tìm phần công suất nằm trong âm cơ bản, và so sánh nó với $0{,}811$ của sóng vuông. (c) Vì sao sóng tam giác nghe êm hơn một sóng vuông có cùng độ cao?
:::

## Biến đổi và độ rộng

::: exercise exr:fou-triangle-pulse {level=2 kind=derivation}
Một xung tam giác là $x(t) = 1 - \lvert t\rvert/t_w$ khi $\lvert t\rvert < t_w$ và bằng không ở những chỗ khác. (a) Chứng minh rằng $X(f) = t_w\operatorname{sinc}^2(ft_w)$. (b) Các điểm không của $X$ nằm ở đâu? $\lvert X\rvert$ giảm nhanh đến đâu ở tần số cao, và điều này so với hình chữ nhật ở @eq:fou-rect thì thế nào? (c) $\sigma_f$ của xung này có hữu hạn không? Hãy giải thích.
:::

::: exercise exr:fou-wine-glass {level=1 kind=computation}
Một chiếc li rượu được gõ nhẹ và ngân lên. Phổ của một bản ghi âm cho thấy một vạch ở $\qty{880}{Hz}$, với độ rộng toàn phần $\qty{0.55}{Hz}$ ở nửa đỉnh của phổ công suất. (a) Tìm $Q$ của chiếc li. (b) Trong bao lâu thì biên độ của tiếng ngân giảm đi $e$ lần? (c) Bản ghi âm phải dài bao lâu để phổ cho thấy độ rộng này?
:::

::: exercise exr:fou-birdsong {level=1 kind=computation}
Một nốt hót của một con chim kéo dài $\qty{15}{ms}$ ở khoảng $\qty{4.00}{kHz}$. (a) Đỉnh của nó trong một phổ rộng khoảng bao nhiêu? (b) Một con chim khác hót một nốt dài như vậy ở $\qty{4.05}{kHz}$. Phổ của một nốt có phân biệt được hai con chim không? (c) Các nốt phải dài bao lâu để các đỉnh của chúng tách rời nhau?
:::

::: exercise exr:fou-laser-pulse {level=2 kind=context}
Một laser tạo ra các xung ánh sáng đỏ có bước sóng $\qty{800}{nm}$ với độ dài căn quân phương $\sigma_t = \qty{10}{fs}$. (a) Tìm độ rộng căn quân phương $\sigma_f$ nhỏ nhất của phổ của chúng. (b) So sánh nó với tần số của ánh sáng, và tìm độ trải của bước sóng. (c) Vì sao không thể tạo ra một xung như vậy bằng ánh sáng có một màu duy nhất?
:::

::: exercise exr:fou-gabor-bound {level=3 kind=derivation}
Chứng minh @eq:fou-uncertainty cho một xung thực $x(t)$ với $\bar{t} = 0$ và $\bar{f} = 0$, và chỉ ra khi nào dấu bằng xảy ra. Dùng bất đẳng thức Cauchy và Schwarz, $\left(\int uv\,\mathrm{d}t\right)^2 \le \int u^2\,\mathrm{d}t \int v^2\,\mathrm{d}t$, với $u = tx$ và $v = x'$.
:::

## DFT

::: exercise exr:fou-heart-rate {level=1 kind=computation}
Một chiếc điện thoại đọc nhịp mạch từ màu của đầu ngón tay đặt trên camera của nó, với 30 khung hình mỗi giây trong $\qty{20}{s}$. (a) Tìm số mẫu, độ rộng của một ô và tần số Nyquist. (b) Đỉnh cao nhất của DFT nằm ở ô 24. Tìm nhịp tim theo số nhịp mỗi phút. (c) Số đọc này chính xác đến đâu, và làm thế nào để nó chính xác hơn?
:::

::: exercise exr:fou-lamp-flicker {level=2 kind=context}
Ánh sáng của một bóng đèn LED dùng điện lưới $\qty{50}{Hz}$ nhấp nháy ở $\qty{100}{Hz}$. Một chiếc điện thoại quay phim bóng đèn. (a) Với 30 khung hình mỗi giây, đoạn phim cho thấy sự nhấp nháy ở tần số nào? (b) Với 25 khung hình mỗi giây, đoạn phim cho thấy gì? (c) Những tốc độ khung hình nào trong khoảng từ 20 đến 60 mỗi giây cho thấy một bóng đèn sáng đều?
:::

::: exercise exr:fou-hann-bins {level=2 kind=derivation}
(a) Chứng minh rằng cửa sổ Hann @eq:fou-hann là $w_n = \tfrac12 - \tfrac14\left(e^{i2\pi n/N} + e^{-i2\pi n/N}\right)$, và rằng $\sum_n w_n = N/2$. (b) Một âm đơn $A\cos(2\pi j_0n/N)$ nằm trên ô $j_0$. Chứng minh rằng với cửa sổ, nó cho $\lvert X_{j_0}\rvert = NA/4$ và $\lvert X_{j_0\pm1}\rvert = NA/8$, và bằng không ở các ô khác gần $j_0$. (c) Kiểm tra rằng công thức tính biên độ ở @sec:fou-leakage cho kết quả $A$.
:::

::: exercise exr:fou-tide-length {level=2 kind=context}
Bản ghi ở @ex:fou-tide-resolution dài một tháng. (a) Một bản ghi dài bao lâu thì tách được N2 khỏi M2 với cửa sổ Hann? Cho độ dài theo ngày và theo giờ. (b) Ở Boston, N2 vào khoảng một phần sáu M2. Bản ghi có nên dài hơn đáp số của câu (a) không? (c) Vạch K2 nằm ở $\qty{2.0055}{d^{-1}}$, gần S2. Cặp này cần một bản ghi dài bao lâu?
:::

::: exercise exr:fou-fft-time {level=1 kind=computation}
Một máy tính thực hiện $10^9$ phép nhân mỗi giây. Một bản ghi có $N = 2^{20}$ mẫu. (a) Tổng trực tiếp @eq:fou-dft mất bao lâu? (b) Một FFT, với $N\log_2 N$ phép nhân, mất bao lâu? (c) FFT nhanh hơn bao nhiêu lần?
:::

## Đọc phổ

::: exercise exr:fou-helium-voice {level=2 kind=context}
Một thợ lặn thở một hỗn hợp heli và ôxi, trong đó âm thanh đi nhanh gấp 1,8 lần trong không khí. (a) Dây thanh mở và đóng với cùng nhịp như trong không khí. Độ cao thay đổi thế nào? (b) Các formant của /a/, $\qty{730}{Hz}$, $\qty{1090}{Hz}$ và $\qty{2440}{Hz}$, thay đổi thế nào? (c) Vì sao giọng nói nghe cao và lạ, dù độ cao của nó không đổi?
:::

::: exercise exr:fou-chirp-window {level=2 kind=estimation}
Một tiếng kêu của dơi quét xuống từ $\qty{50}{kHz}$ đến $\qty{30}{kHz}$ trong $\qty{2}{ms}$. Một phổ đồ của nó dùng các cửa sổ có độ dài $t_w$. (a) Tần số thay đổi bao nhiêu trong một cửa sổ? (b) Phổ của một cửa sổ rộng khoảng $1/t_w$. Tìm $t_w$ mà tại đó hai độ rộng bằng nhau, và độ rộng của vệt khi đó. (c) Vì sao cả cửa sổ ngắn hơn lẫn cửa sổ dài hơn đều cho một vệt dày hơn?
:::
