---
title: Bài tập
source: content/M2-oscillations-and-waves/09-fourier-analysis/exercises.md
source_hash: "a4a82205"
translator: agent:e1ch03
reviewed_by: ""
---

## Chuỗi phức và đẳng thức Parseval

::: exercise exr:fou-pwm {level=1 kind=computation}
Một bộ điều chỉnh độ sáng cấp cho một bóng đèn một dãy xung điện áp chữ nhật ở $\qty{1.0}{kHz}$. Mỗi xung có độ cao $\qty{5.0}{V}$ và kéo dài một phần tư chu kì, còn giữa các xung điện áp bằng không. (a) Tìm điện áp trung bình. (b) Tìm biên độ của các họa âm ở $\qty{1}{kHz}$ và $\qty{2}{kHz}$. (c) Những họa âm nào bị thiếu?
:::

::: exercise exr:fou-rectifier {level=2 kind=derivation}
Một bộ chỉnh lưu biến điện áp lưới thành $x(t) = A\lvert\sin(\pi t/T)\rvert$, lặp lại với chu kì $T$. (a) Chứng minh rằng $c_n = 2A/(\pi(1 - 4n^2))$. (b) Tìm giá trị trung bình và biên độ của hai họa âm đầu tiên dưới dạng bội của $A$. (c) Giá trị trung bình bình phương của $x$ là $A^2/2$. Phần nào của nó nằm trong giá trị trung bình, và phần nào nằm trong họa âm thứ nhất? (d) Điện lưới có tần số $\qty{50}{Hz}$. Tiếng ù của một bộ sạc rẻ tiền nằm ở những tần số nào?
:::

::: exercise exr:fou-triangle-wave {level=2 kind=derivation}
Một sóng tam giác tăng đều từ $-A$ đến $A$ trong nửa chu kì và giảm trở lại trong nửa còn lại. (a) Độ dốc của nó là một sóng vuông. Dùng việc đạo hàm của $c_ne^{in\omega_1 t}$ là $in\omega_1c_ne^{in\omega_1 t}$, cùng các hệ số ở @ex:fou-square-wave, để chứng minh rằng các họa âm lẻ của sóng tam giác có biên độ $8A/(\pi^2n^2)$ và các họa âm chẵn bị thiếu. (b) Giá trị trung bình bình phương của sóng tam giác là $A^2/3$. Tìm phần công suất nằm trong âm cơ bản, và so sánh nó với $0{,}811$ của sóng vuông. (c) Vì sao sóng tam giác nghe êm hơn một sóng vuông có cùng độ cao?
:::

::: exercise exr:fou-read-lines {level=1 kind=computation}
@fig:fou-exr-lines cho thấy phổ một phía của một điện áp tuần hoàn: giá trị trung bình và biên độ của các họa âm. (a) Tìm chu kì của điện áp. (b) Dùng đẳng thức Parseval @eq:fou-parseval để tìm bình phương trung bình và giá trị hiệu dụng của điện áp. (c) Phần nào của bình phương trung bình nằm ở âm cơ bản? (d) Điện áp này đặt vào một điện trở $\qty{10}{\Omega}$. Tìm công suất trung bình.
:::

::: figure fig:fou-exr-lines {fig=m2-09-exr-lines width=0.8}
Phổ một phía của điện áp của @exr:fou-read-lines: giá trị trung bình tại $f = 0$ và biên độ của các họa âm, tính bằng vôn.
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

::: exercise exr:fou-decay-db {level=1 kind=computation}
Một điện thoại ghi âm một nốt guitar ở $\qty{196}{Hz}$, và @fig:fou-exr-decay-db cho thấy mức của biên độ của nó tính bằng decibel theo thời gian. (a) Dùng hai điểm được đánh dấu để tìm tốc độ giảm của mức, tính bằng decibel trên giây. (b) Biên độ giảm đi $e$ lần, tức 8,69 dB, trong thời gian $2\tau$. Tìm $2\tau$ và $\tau$. (c) Tìm độ rộng của vạch của nốt theo @eq:fou-note-width, và $Q$ của nó. (d) Một phổ của $\qty{1}{s}$ đầu tiên của nốt với cửa sổ Hann cho các vạch rộng $2/t_w$, như trong @eq:fou-lab-width. Nó có cho thấy được độ rộng của (c) không?
:::

::: figure fig:fou-exr-decay-db {fig=m2-09-exr-decay-db width=0.9}
Mức của nốt guitar của @exr:fou-decay-db sau mỗi $\qty{0.1}{s}$ (các chấm), và đường thẳng khớp với chúng, với hai điểm được đánh dấu.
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

::: exercise exr:fou-samples {level=1 kind=computation}
Một cảm biến lấy mẫu một dao động 20 lần một giây trong $\qty{1}{s}$, và nhận được các chấm của @fig:fou-exr-samples. Hình sin chậm nhất đi qua các chấm, nét đứt, thực hiện ba chu kì trong một giây. (a) Theo @eq:fou-alias, hãy liệt kê mọi tần số dưới $\qty{60}{Hz}$ cho cùng các mẫu. (b) Nguồn dao động là một động cơ có tốc độ giữa 20 và 30 vòng một giây. Tần số của nó là bao nhiêu? (c) Tần số lấy mẫu nào sẽ cho thấy tần số của động cơ mà không còn nghi ngờ gì?
:::

::: figure fig:fou-exr-samples {fig=m2-09-exr-samples width=0.9}
21 mẫu của @exr:fou-samples (các chấm) và hình sin chậm nhất đi qua chúng (nét đứt).
:::

::: exercise exr:fou-two-bins {level=2 kind=derivation}
Một âm đơn $A\cos(2\pi(j_0 + d)n/N)$, với $0 < d < 1$, nằm giữa các ô $j_0$ và $j_0 + 1$. DFT được lấy không có cửa sổ. (a) Tính tổng của cấp số nhân trong @eq:fou-dft, chỉ giữ nửa của hàm côsin có tần số dương, và cho $N$ lớn. Chứng tỏ rằng biên độ $2\lvert X_j\rvert/N$ của hai ô là $A\operatorname{sinc}d$ và $A\operatorname{sinc}(1 - d)$, với hàm sinc của @eq:fou-rect. (b) Chứng tỏ rằng tỉ số của chúng là $d/(1 - d)$. (c) @fig:fou-exr-two-bins cho thấy DFT của $\qty{0.5}{s}$ của một âm đơn được lấy mẫu ở $\qty{8}{kHz}$. Dùng hai ô lớn nhất để tìm $d$, tần số và biên độ của âm đơn.
:::

::: figure fig:fou-exr-two-bins {fig=m2-09-exr-two-bins width=0.8}
Biên độ $2\lvert X_j\rvert/N$ của các ô gần âm đơn của @exr:fou-two-bins, không có cửa sổ, và giá trị của hai ô lớn nhất, tính bằng vôn.
:::

## Đọc phổ

::: exercise exr:fou-helium-voice {level=2 kind=context}
Một thợ lặn thở một hỗn hợp heli và ôxi, trong đó âm thanh đi nhanh gấp 1,8 lần trong không khí. (a) Dây thanh mở và đóng với cùng nhịp như trong không khí. Độ cao thay đổi thế nào? (b) Các formant của /a/, $\qty{730}{Hz}$, $\qty{1090}{Hz}$ và $\qty{2440}{Hz}$, thay đổi thế nào? (c) Vì sao giọng nói nghe cao và lạ, dù độ cao của nó không đổi?
:::

::: exercise exr:fou-chirp-window {level=2 kind=estimation}
Một tiếng kêu của dơi quét xuống từ $\qty{50}{kHz}$ đến $\qty{30}{kHz}$ trong $\qty{2}{ms}$. Một phổ đồ của nó dùng các cửa sổ có độ dài $t_w$. (a) Tần số thay đổi bao nhiêu trong một cửa sổ? (b) Phổ của một cửa sổ rộng khoảng $1/t_w$. Tìm $t_w$ mà tại đó hai độ rộng bằng nhau, và độ rộng của vệt khi đó. (c) Vì sao cả cửa sổ ngắn hơn lẫn cửa sổ dài hơn đều cho một vệt dày hơn?
:::

::: exercise exr:fou-melody {level=1 kind=context}
@fig:fou-exr-melody là phổ đồ của ba nốt thổi trên một cây sáo dọc, với các cửa sổ Hann $\qty{50}{ms}$. (a) Đọc thời điểm mỗi nốt bắt đầu và nó kéo dài bao lâu. (b) Đọc tần số của vạch thứ ba của mỗi nốt, và chia nó cho 3 để tìm độ cao. Gọi tên các nốt từ danh sách này: C5 $\qty{523.25}{Hz}$, D5 $\qty{587.33}{Hz}$, E5 $\qty{659.26}{Hz}$, F5 $\qty{698.46}{Hz}$, G5 $\qty{783.99}{Hz}$. (c) Các ô của mỗi cửa sổ cách nhau $1/t_w$, và hai vạch cần khoảng hai ô giữa chúng. Phổ đồ này có cho thấy C5 và $\mathrm{C}\sharp5$, $\qty{554.37}{Hz}$, chơi cùng lúc thành hai vạch không? (d) Độ dài cửa sổ nào làm được, và cái giá là gì?
:::

::: figure fig:fou-exr-melody {fig=m2-09-exr-melody width=1}
Phổ đồ của ba nốt của @exr:fou-melody, với các cửa sổ Hann $\qty{50}{ms}$. Càng đậm nghĩa là càng mạnh.
:::

::: exercise exr:fou-soprano {level=2 kind=context}
@fig:fou-exr-soprano cho thấy độ lợi của ống phát âm với nguyên âm của heed (nét đứt), với các formant $F_1 = \qty{270}{Hz}$ và $F_2 = \qty{2290}{Hz}$, và các vạch của nguyên âm ở hai độ cao. (a) Ở độ cao $\qty{125}{Hz}$, những vạch nào nằm gần $F_1$ và $F_2$ nhất, và cách chúng bao xa? (b) Một giọng nữ cao hát cùng nguyên âm ở $\qty{880}{Hz}$. Liệt kê các vạch dưới $\qty{3.6}{kHz}$. Người nghe có tìm được $F_1$ từ chúng không? (c) Vì sao lời của một giọng nữ cao khó nghe rõ ở các nốt cao? (d) Nhiều giọng nữ cao mở hàm rộng ở các nốt cao, điều này nâng $F_1$ lên. Vì sao điều đó làm cho nốt to hơn?
:::

::: figure fig:fou-exr-soprano {fig=m2-09-exr-soprano width=1}
Độ lợi của ống phát âm với nguyên âm của heed (nét đứt), và các vạch của nguyên âm ở độ cao (a) $\qty{125}{Hz}$ và (b) $\qty{880}{Hz}$, tính bằng decibel dưới vạch mạnh nhất.
:::

## Bài thực hành và dữ liệu

::: exercise exr:fou-lab-record-length {level=1 kind=computation}
Trong phần một của @lab:fou-voice-spectrum, mỗi đoạn dài $\qty{0.25}{s}$. (a) Tìm số mẫu và độ rộng ô ở $\qty{48}{kHz}$ và ở $\qty{44.1}{kHz}$. (b) Với cửa sổ Hann, hai vạch cần khoảng hai ô giữa chúng. Tìm đoạn ngắn nhất vẫn cho thấy các vạch của nguyên âm của heed, ở độ cao $\qty{129.2}{Hz}$ của số đọc mô phỏng, như các vạch riêng biệt. (c) Một học sinh muốn sai số của các formant nhỏ hơn $f_1/2$, và lấy một đoạn $\qty{1}{s}$. Việc này có giúp được không?
:::

::: exercise exr:fou-lab-pluck {level=2 kind=data}
Một học sinh gảy dây A của một cây guitar, dài $L = \qty{65}{cm}$, tại một điểm được đánh dấu bằng băng dính, và ghi âm nó như trong phần ba của @lab:fou-voice-spectrum. Mức của các vạch 1 đến 9, tính bằng decibel dưới vạch 1, là $0$, $-5{,}4$, $-26{,}1$, $-12{,}8$, $-13{,}0$, $-26{,}2$, $-18{,}7$, $-16{,}8$ và $-26{,}3$. (a) Những vạch nào yếu? Ước lượng $d/L$ từ chúng bằng @eq:fou-lab-pluck. (b) Dùng $\sin 3x = 3\sin x - 4\sin^3 x$ để chứng tỏ rằng tỉ số của vạch 3 với vạch 1 là $\lvert 1 - \tfrac43\sin^2(\pi d/L)\rvert$. Tìm hai giá trị của $d/L$ gần ước lượng của bạn cho ra mức của vạch 3, và hai khoảng cách $d$. (c) Băng dính cách ngựa đàn $\qty{21}{cm}$. Giá trị nào đúng?
:::
