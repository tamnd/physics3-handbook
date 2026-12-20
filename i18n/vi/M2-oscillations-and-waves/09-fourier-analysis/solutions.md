---
title: Lời giải
source: content/M2-oscillations-and-waves/09-fourier-analysis/solutions.md
source_hash: "69b85a31"
translator: agent:e1ch03
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fou-ready
1. $\operatorname{Re}\left((a + ib)(\cos\omega t + i\sin\omega t)\right) = a\cos\omega t - b\sin\omega t$, nên $\tilde{x} = 3 + 4i$ và $\lvert\tilde{x}\rvert = \sqrt{9 + 16} = 5$.
2. Tích phân thứ nhất là $\left[e^{i3\theta}/(3i)\right]_0^{2\pi} = 0$, vì $e^{i6\pi} = 1$. Tích phân thứ hai có hàm dưới dấu tích phân bằng $1$, nên nó bằng $2\pi$.
3. Biên độ giảm theo $e^{-\gamma t/2}$, nên nó cần $2/\gamma = 2Q/\omega_0 = 2(200)/(2\pi \times \qty{50}{Hz}) = \qty{1.27}{s}$.
4. $\Delta\omega = \gamma$: độ rộng toàn phần của đường công suất ở nửa độ cao của nó bằng tốc độ tắt dần.
5. Số hạng thứ nhất có giá trị trung bình bình phương $\tfrac12(4h/\pi)^2 = 8h^2/\pi^2$, còn sóng có giá trị trung bình bình phương $h^2$. Phần của số hạng đó là $8/\pi^2 = 0{,}811$.
:::

::: answer chk:fou-complex-series
1. $c_0 = 2$. Hàm côsin là $\tfrac32 e^{i\omega_1 t} + \tfrac32 e^{-i\omega_1 t}$, nên $c_1 = c_{-1} = 1{,}5$. Hàm sin là $4(e^{i2\omega_1 t} - e^{-i2\omega_1 t})/(2i)$, nên $c_2 = -2i$ và $c_{-2} = 2i$.
2. $\sum\lvert c_n\rvert^2 = 4 + 2(1{,}5)^2 + 2(2)^2 = 4 + 4{,}5 + 8 = 16{,}5$.
3. Theo @eq:fou-conjugate, $c_{-3} = \overline{c_3} = \qty{1.0}{mV} + i\,\qty{1.0}{mV}$. Biên độ là $2\lvert c_3\rvert = 2\sqrt{2}\,\qty{1.0}{mV} = \qty{2.83}{mV}$, ở tần số $3/T = \qty{600}{Hz}$.
:::

::: answer chk:fou-transform
1. Theo @eq:fou-rect, biến đổi bằng không khi $ft_w$ là một số nguyên khác không: ở $\pm\qty{500}{Hz}$, $\pm\qty{1000}{Hz}$, $\pm\qty{1500}{Hz}$ và cứ thế.
2. Theo @eq:fou-gaussian, biến đổi giảm xuống $e^{-\pi} = 0{,}043$ giá trị đỉnh của nó tại $f = 1/t_0$. Vậy $t_0 = 1/\qty{250}{Hz} = \qty{4}{ms}$.
3. Biên độ cần $2\tau$ để giảm đi $e$ lần, nên $\tau = \qty{4.0}{s}$. Theo @eq:fou-note-width, độ rộng là $1/(2\pi \times \qty{4.0}{s}) = \qty{0.0398}{Hz}$, và $Q = f_0/\text{độ rộng} = \qty{440}{Hz}/\qty{0.0398}{Hz} = 1{,}1 \times 10^4$. Kết quả này cũng có được từ $Q = \omega_0\tau = 2\pi(\qty{440}{Hz})(\qty{4.0}{s})$.
:::

::: answer chk:fou-uncertainty
1. Theo quy tắc thô @eq:fou-rough-rule, khoảng $1/\qty{20}{ms} = \qty{50}{Hz}$ (một độ rộng toàn phần). Từ điểm không tới điểm không, nó là $\qty{100}{Hz}$.
2. Theo @eq:fou-uncertainty, $\sigma_t \ge 1/(4\pi \times \qty{50}{Hz}) = \qty{1.59}{ms}$. Chỉ một xung Gauss đạt được giá trị này.
3. Biến đổi của hình chữ nhật giảm theo $1/f$, nên $f^2\lvert X\rvert^2$ hoàn toàn không giảm: tính trung bình nó ở gần $1/(2\pi^2)$. Khi đó tích phân của $\sigma_f^2$ tăng lên không giới hạn. Các cánh xa thì nhỏ, nhưng chúng trải tới mọi tần số; chúng đến từ hai bước nhảy.
:::

::: answer chk:fou-dft
1. Độ dài là $N/f_\mathrm{s} = \qty{5.0}{s}$, độ rộng của một ô là $1/\qty{5.0}{s} = \qty{0.2}{Hz}$, và tần số Nyquist là $f_\mathrm{s}/2 = \qty{100}{Hz}$.
2. $\qty{1300}{Hz} - \qty{1000}{Hz} = \qty{300}{Hz}$, và $\qty{1000}{Hz} - \qty{700}{Hz} = \qty{300}{Hz}$ theo @eq:fou-alias. Cả hai âm đơn đều được thấy ở $\qty{300}{Hz}$.
3. Giữa chúng cần khoảng hai ô, nên mỗi ô phải là $\qty{0.25}{Hz}$ và bản ghi phải dài $1/\qty{0.25}{Hz} = \qty{4}{s}$.
:::

::: answer chk:fou-spectra
1. Độ cao khác nhau: các hoạ âm của người đàn ông gần nhau hơn. Các formant, tức là các ngọn đồi của đường bao, gần như giống nhau, vì chúng thuộc về nguyên âm; với người phụ nữ chúng cao hơn một chút, vì ống phát âm của cô ấy ngắn hơn.
2. Các đỉnh bằng $2$, $3$ và $4$ lần $\qty{225}{Hz}$, nên độ cao là $\qty{225}{Hz}$, dù ở đó không có đỉnh nào.
3. Hai ô của cửa sổ Hann trong $\qty{50}{Hz}$ nghĩa là các ô rộng $\qty{25}{Hz}$, nên các cửa sổ dài $1/\qty{25}{Hz} = \qty{40}{ms}$.
:::

## Bài tập

::: answer exr:fou-pwm
(a) $\qty{1.25}{V}$. (b) $\qty{2.25}{V}$ ở $\qty{1}{kHz}$ và $\qty{1.59}{V}$ ở $\qty{2}{kHz}$. (c) Các hoạ âm 4, 8, 12 và cứ thế: $\qty{4}{kHz}$, $\qty{8}{kHz}$, $\qty{12}{kHz}$.
:::

::: solution exr:fou-pwm
(a) Giá trị trung bình là $c_0 = (\qty{5.0}{V})(1/4) = \qty{1.25}{V}$. (b) Theo @sec:fou-pulse-train, $Tc_n$ là biến đổi của một xung tại $f = n/T$. Một xung có độ cao $h$ và độ rộng $t_w$ có biến đổi $ht_w\operatorname{sinc}(ft_w)$ theo @eq:fou-rect, nên $c_n = (h/4)\operatorname{sinc}(n/4)$. Biên độ của hoạ âm $n$ là $2\lvert c_n\rvert = 2(\qty{1.25}{V})\lvert\operatorname{sinc}(n/4)\rvert$. Với $n = 1$, $\operatorname{sinc}(1/4) = \sin(\pi/4)/(\pi/4) = 0{,}900$ và biên độ là $\qty{2.25}{V}$. Với $n = 2$, $\operatorname{sinc}(1/2) = 2/\pi = 0{,}637$ và biên độ là $\qty{1.59}{V}$. (c) $\operatorname{sinc}(n/4) = 0$ khi $n/4$ là một số nguyên, nên các hoạ âm 4, 8, 12 và cứ thế bị thiếu.
:::

::: answer exr:fou-rectifier
(b) Giá trị trung bình là $2A/\pi = 0{,}637A$, và hai hoạ âm đầu tiên có $4A/(3\pi) = 0{,}424A$ và $4A/(15\pi) = 0{,}0849A$. (c) $8/\pi^2 = 0{,}811$ trong giá trị trung bình và $16/(9\pi^2) = 0{,}180$ trong hoạ âm thứ nhất. (d) Ở $\qty{100}{Hz}$, $\qty{200}{Hz}$, $\qty{300}{Hz}$ và cứ thế.
:::

::: solution exr:fou-rectifier
(a) Trong một chu kì $x = A\sin(\pi t/T)$. Đặt $u = \pi t/T$ vào @eq:fou-coefficients:
$$ c_n = \frac{A}{\pi}\int_0^{\pi}\sin u\,e^{-i2nu}\,\mathrm{d}u = \frac{A}{2\pi i}\int_0^{\pi}\left(e^{i(1 - 2n)u} - e^{-i(1 + 2n)u}\right)\mathrm{d}u . $$
Cả $1 - 2n$ và $1 + 2n$ đều lẻ, nên $e^{\pm i(1 \mp 2n)\pi} = -1$, và hai tích phân là $-2/(i(1 - 2n))$ và $2/(i(1 + 2n))$. Khi đó
$$ c_n = \frac{A}{2\pi i}\cdot\frac{-2}{i}\left(\frac{1}{1 - 2n} + \frac{1}{1 + 2n}\right) = \frac{A}{\pi}\cdot\frac{2}{1 - 4n^2} = \frac{2A}{\pi(1 - 4n^2)} . $$
(b) $c_0 = 2A/\pi = 0{,}637A$. Biên độ của hoạ âm $n$ là $2\lvert c_n\rvert = 4A/(\pi(4n^2 - 1))$: $4A/(3\pi) = 0{,}424A$ với $n = 1$ và $4A/(15\pi) = 0{,}0849A$ với $n = 2$. (c) Giá trị trung bình giữ $c_0^2/(A^2/2) = (4A^2/\pi^2)/(A^2/2) = 8/\pi^2 = 0{,}811$. Hoạ âm thứ nhất giữ $2\lvert c_1\rvert^2/(A^2/2) = 16/(9\pi^2) = 0{,}180$. Cộng lại chúng giữ 99,1 phần trăm. (d) Sóng đã chỉnh lưu lặp lại sau mỗi nửa chu kì của điện lưới, $T = \qty{10}{ms}$, nên các hoạ âm của nó nằm ở $n/T = \qty{100}{Hz}$, $\qty{200}{Hz}$ và cứ thế. Tiếng ù nằm ở $\qty{100}{Hz}$ và các bội của nó, không phải ở $\qty{50}{Hz}$.
:::

::: answer exr:fou-triangle-wave
(a) $8A/(\pi^2n^2)$ với $n$ lẻ. (b) $96/\pi^4 = 0{,}986$, so với $0{,}811$. (c) Các hoạ âm của nó giảm theo $1/n^2$, không phải $1/n$.
:::

::: solution exr:fou-triangle-wave
(a) Sóng tăng thêm $2A$ trong $T/2$, nên độ dốc của nó là một sóng vuông có độ cao $B = 4A/T$. Theo @ex:fou-square-wave, độ dốc có $\lvert c_n\rvert = 2B/(\pi n)$ với $n$ lẻ và bằng không với $n$ chẵn. Độ dốc của số hạng $c_ne^{in\omega_1 t}$ của sóng tam giác là $in\omega_1c_ne^{in\omega_1 t}$, nên sóng tam giác có
$$ \lvert c_n\rvert = \frac{2B}{\pi n}\cdot\frac{1}{n\omega_1} = \frac{2(4A/T)}{\pi n}\cdot\frac{T}{2\pi n} = \frac{4A}{\pi^2n^2} $$
với $n$ lẻ, và các hoạ âm của nó có biên độ $2\lvert c_n\rvert = 8A/(\pi^2n^2)$. Với $n \ne 0$ chẵn, độ dốc có $c_n = 0$, nên sóng tam giác cũng không có các hoạ âm đó, và giá trị trung bình của nó bằng không. (b) Âm cơ bản có giá trị trung bình bình phương $\tfrac12(8A/\pi^2)^2 = 32A^2/\pi^4$. Chia cho $A^2/3$, ta được $96/\pi^4 = 0{,}986$. Âm cơ bản giữ 98,6 phần trăm công suất, so với 81,1 phần trăm của sóng vuông. (c) Hoạ âm thứ ba của sóng tam giác bằng $1/9$ âm cơ bản, còn của sóng vuông bằng $1/3$. Sóng tam giác có ít công suất hơn nhiều ở các hoạ âm cao, nên nó nghe êm và tròn hơn, gần với một âm đơn hơn. Nó có các góc gãy và không có bước nhảy, và @rem:stw-convergence nói rằng các góc gãy cho các hệ số giảm theo $1/n^2$.
:::

::: answer exr:fou-read-lines
(a) $\qty{2.5}{ms}$. (b) $\qty{2.875}{V^2}$ và $\qty{1.70}{V}$. (c) $0{,}70$. (d) $\qty{0.29}{W}$.
:::

::: solution exr:fou-read-lines
(a) Các vạch nằm tại các bội của $\qty{400}{Hz}$, nên $f_1 = \qty{400}{Hz}$ và $T = 1/f_1 = \qty{2.5}{ms}$. (b) Một hoạ âm biên độ $a$ có $\lvert c_n\rvert = \lvert c_{-n}\rvert = a/2$, nên nó đóng góp $a^2/2$ vào tổng trong @eq:fou-parseval, và giá trị trung bình đóng góp bình phương của nó. Bình phương trung bình là $(\qty{0.5}{V})^2 + \tfrac12\left((\qty{2.0}{V})^2 + (\qty{1.0}{V})^2 + (\qty{0.5}{V})^2\right) = \qty{0.25}{V^2} + \qty{2.625}{V^2} = \qty{2.875}{V^2}$. Giá trị hiệu dụng là $\sqrt{\qty{2.875}{V^2}} = \qty{1.70}{V}$. (c) Âm cơ bản đóng góp $\qty{2.0}{V^2}$, và $2{,}0/2{,}875 = 0{,}70$. (d) Công suất trung bình là trung bình của $V^2/R$, $\qty{2.875}{V^2}/\qty{10}{\Omega} = \qty{0.29}{W}$.
:::

::: answer exr:fou-triangle-pulse
(b) Tại $f = k/t_w$ với mọi số nguyên $k \ne 0$. $\lvert X\rvert$ giảm theo $1/f^2$, so với $1/f$ của hình chữ nhật. (c) Có: $\sigma_f = \sqrt{3}/(2\pi t_w) = 0{,}276/t_w$.
:::

::: solution exr:fou-triangle-pulse
(a) Xung là hàm chẵn, nên phần ảo của @eq:fou-transform triệt tiêu và
$$ X(f) = 2\int_0^{t_w}\left(1 - \frac{t}{t_w}\right)\cos 2\pi ft\,\mathrm{d}t . $$
Tích phân từng phần cho $\int_0^{t_w}t\cos 2\pi ft\,\mathrm{d}t = t_w\sin(2\pi ft_w)/(2\pi f) + (\cos 2\pi ft_w - 1)/(2\pi f)^2$. Các số hạng chứa hàm sin triệt tiêu nhau, và
$$ X(f) = \frac{2(1 - \cos 2\pi ft_w)}{t_w(2\pi f)^2} = \frac{4\sin^2\pi ft_w}{4\pi^2f^2t_w} = t_w\left(\frac{\sin\pi ft_w}{\pi ft_w}\right)^2 = t_w\operatorname{sinc}^2(ft_w) . $$
(b) $X$ bằng không khi $\sin\pi ft_w = 0$ và $f \ne 0$: tại $f = k/t_w$. Giữa các điểm không, $\lvert X\rvert$ không vượt quá $1/(\pi^2f^2t_w)$, nên nó giảm theo $1/f^2$. Hình chữ nhật ở @eq:fou-rect giảm theo $1/f$. Hình tam giác có các góc gãy nhưng không có bước nhảy. (c) Bây giờ $f^2\lvert X\rvert^2$ giảm theo $1/f^2$, nên tích phân của $\sigma_f^2$ hữu hạn. Có thể tìm nó mà không cần biến đổi. Biến đổi của $x'$ là $i2\pi fX$ (tích phân từng phần), nên theo @eq:fou-plancherel $\int f^2\lvert X\rvert^2\,\mathrm{d}f = \int x'^2\,\mathrm{d}t/(4\pi^2)$. Độ dốc bằng $\pm 1/t_w$ trên độ dài $2t_w$, nên giá trị này là $1/(2\pi^2t_w)$. Năng lượng là $E = 2\int_0^{t_w}(1 - t/t_w)^2\,\mathrm{d}t = 2t_w/3$. Vậy $\sigma_f^2 = 3/(4\pi^2t_w^2)$ và $\sigma_f = 0{,}276/t_w$. Với $\sigma_t = t_w/\sqrt{10} = 0{,}316t_w$, tích của chúng là $0{,}0872$, lớn hơn giới hạn $1/(4\pi) = 0{,}0796$.
:::

::: answer exr:fou-wine-glass
(a) $Q = 1600$. (b) $\qty{0.579}{s}$. (c) Vài giây, dài so với $1/\qty{0.55}{Hz} = \qty{1.8}{s}$.
:::

::: solution exr:fou-wine-glass
(a) Theo @eq:fou-note-width, $Q = f_0/\text{độ rộng} = \qty{880}{Hz}/\qty{0.55}{Hz} = 1600$. (b) Cùng phương trình đó cho $\tau = 1/(2\pi \times \qty{0.55}{Hz}) = \qty{0.289}{s}$, là thời gian tắt dần của năng lượng. Biên độ giảm đi $e$ lần trong $2\tau = \qty{0.579}{s}$. (c) Một bản ghi có độ dài $T$ có các ô rộng $1/T$, và với cửa sổ Hann ngay cả một âm đơn thuần cũng tạo một đỉnh rộng khoảng hai ô ở mỗi bên. Để cho thấy một vạch rộng $\qty{0.55}{Hz}$ với đúng hình dạng của nó, các ô phải hẹp hơn $\qty{0.55}{Hz}$ vài lần. Vậy bản ghi phải dài so với $1/\qty{0.55}{Hz} = \qty{1.8}{s}$: khoảng 5 đến $\qty{10}{s}$, đủ chứa cả tiếng ngân.
:::

::: answer exr:fou-birdsong
(a) Khoảng $\qty{67}{Hz}$. (b) Không, không chắc chắn: các đỉnh chồng lên nhau. (c) Khoảng $\qty{40}{ms}$.
:::

::: solution exr:fou-birdsong
(a) Theo @eq:fou-rough-rule, độ rộng vào khoảng $1/\qty{15}{ms} = \qty{67}{Hz}$; từ điểm không tới điểm không nó là $\qty{133}{Hz}$. (b) Các nốt cách nhau $\qty{50}{Hz}$, ít hơn độ rộng của mỗi đỉnh. Nếu cả hai con chim hót cùng lúc, phổ cho thấy một đỉnh rộng. Một nốt riêng lẻ cho một đỉnh có tâm lệch $\qty{50}{Hz}$, nhưng độ lệch này nhỏ hơn độ rộng của nó, và nhiễu dễ dàng làm tâm dịch đi. (c) Với cửa sổ Hann, hai đỉnh cần khoảng hai ô giữa chúng, nên các ô rộng $\qty{25}{Hz}$ và các nốt dài $1/\qty{25}{Hz} = \qty{40}{ms}$. Đây là một độ dài thô, như chính quy tắc đó.
:::

::: answer exr:fou-laser-pulse
(a) $\sigma_f \ge \qty{7.96e12}{Hz}$. (b) $0{,}0212$ lần tần số $\qty{3.75e14}{Hz}$, và $\sigma_\lambda \approx \qty{17}{nm}$. (c) Một màu duy nhất có một tần số duy nhất, và một sóng có một tần số duy nhất thì không bao giờ kết thúc.
:::

::: solution exr:fou-laser-pulse
(a) Theo @eq:fou-uncertainty, $\sigma_f \ge 1/(4\pi \times \qty{10e-15}{s}) = \qty{7.96e12}{Hz}$. (b) Ánh sáng có $f = \const{c}/\lambda = \const{c}/(\qty{800e-9}{m}) = \qty{3.75e14}{Hz}$, nên $\sigma_f/f = 0{,}0212$. Vì $\lambda = \const{c}/f$, một thay đổi nhỏ của $f$ làm $\lambda$ thay đổi theo cùng tỉ lệ, và $\sigma_\lambda = 0{,}0212 \times \qty{800}{nm} = \qty{17}{nm}$. (c) Xung dài khoảng $(\qty{10e-15}{s})(\qty{3.75e14}{Hz}) = 3{,}75$ chu kì tính theo căn quân phương. Một sóng có một tần số kéo dài mãi mãi, và theo @eq:fou-uncertainty một xung dài vài chu kì phải chứa một dải tần số rộng ít nhất 2 phần trăm. Một xung như vậy được tạo bởi một laser phát ra nhiều màu cùng lúc, với pha của chúng được khoá với nhau.
:::

::: answer exr:fou-gabor-bound
$\sigma_t\sigma_f \ge 1/(4\pi)$, với dấu bằng chỉ khi $x' = -kt\,x$ với một hằng số $k > 0$, tức là với hàm Gauss $x = Ce^{-kt^2/2}$.
:::

::: hint exr:fou-gabor-bound
Vì $xx' = \tfrac12(x^2)'$, tích phân từng phần cho $\int tx\,x'\,\mathrm{d}t = -\tfrac12\int x^2\,\mathrm{d}t = -E/2$. Biến đổi của $x'$ là $i2\pi fX$, nên theo @eq:fou-plancherel $\int x'^2\,\mathrm{d}t = 4\pi^2\int f^2\lvert X\rvert^2\,\mathrm{d}f = 4\pi^2E\sigma_f^2$. Ngoài ra $\int t^2x^2\,\mathrm{d}t = E\sigma_t^2$. Đưa các kết quả này vào bất đẳng thức và lấy căn bậc hai. Bất đẳng thức Cauchy và Schwarz chỉ thành đẳng thức khi $v$ bằng một hằng số nhân với $u$.
:::

::: answer exr:fou-decay-db
(a) 20 dB/s. (b) $2\tau = \qty{0.434}{s}$, $\tau = \qty{0.217}{s}$. (c) $\qty{0.733}{Hz}$ và $Q = 267$. (d) Không: cửa sổ cho các vạch rộng ít nhất $\qty{2}{Hz}$.
:::

::: solution exr:fou-decay-db
(a) Mức giảm từ $-10$ dB tại $\qty{0.5}{s}$ xuống $-50$ dB tại $\qty{2.5}{s}$: 40 dB trong $\qty{2.0}{s}$, tức 20 dB/s. (b) Biên độ mất 8,69 dB trong $2\tau$, nên $2\tau$ bằng 8,69 dB chia cho 20 dB/s, tức $\qty{0.434}{s}$, và $\tau = \qty{0.217}{s}$. (c) Theo @eq:fou-note-width, độ rộng là $1/(2\pi \times \qty{0.217}{s}) = \qty{0.733}{Hz}$, và $Q = f_0/\text{độ rộng} = \qty{196}{Hz}/\qty{0.733}{Hz} = 267$. Cùng kết quả đó đến từ $Q = \pi f_0 \cdot 2\tau = \pi(\qty{196}{Hz})(\qty{0.434}{s})$. (d) Độ rộng của (c) là độ rộng của $\lvert X\rvert^2$. Độ rộng của $\lvert X\rvert$ lớn hơn $\sqrt{3}$ lần, $\qty{1.27}{Hz}$. Riêng một cửa sổ Hann $\qty{1}{s}$ đã làm vạch rộng $2/t_w = \qty{2}{Hz}$, lớn hơn độ rộng của nốt, nên cửa sổ quyết định độ rộng. Để thấy độ rộng của nốt, đoạn phải dài hơn nhiều so với $2/\qty{0.733}{Hz} = \qty{2.7}{s}$. Đến lúc đó nốt đã giảm hơn 50 dB, chìm vào tiếng ồn của phòng.
:::

::: answer exr:fou-heart-rate
(a) $N = 600$, $\delta f = \qty{0.05}{Hz}$ và $f_\mathrm{s}/2 = \qty{15}{Hz}$. (b) 72 nhịp mỗi phút. (c) Đến khoảng nửa ô, $\pm 1{,}5$ nhịp mỗi phút; một bản ghi dài hơn làm nó chính xác hơn.
:::

::: solution exr:fou-heart-rate
(a) $N = 30 \times 20 = 600$ mẫu. Theo @eq:fou-bin, độ rộng của một ô là $1/\qty{20}{s} = \qty{0.05}{Hz}$, và tần số Nyquist là $\qty{15}{Hz}$. (b) Ô 24 nằm ở $24 \times \qty{0.05}{Hz} = \qty{1.20}{Hz}$, tức là $1{,}20 \times 60 = 72$ nhịp mỗi phút. (c) Nhịp thật có thể nằm ở bất kì đâu trong khoảng nửa ô quanh đỉnh, $\pm\qty{0.025}{Hz}$, tức là $\pm 1{,}5$ nhịp mỗi phút. Một bản ghi $\qty{60}{s}$ có các ô rộng $\qty{0.0167}{Hz}$ và cho $\pm 0{,}5$ nhịp mỗi phút, nếu tim giữ nhịp đều lâu như vậy. Cũng có thể dùng độ cao của hai ô bên cạnh đỉnh để đặt đỉnh vào giữa các ô.
:::

::: answer exr:fou-lamp-flicker
(a) Ở $\qty{10}{Hz}$. (b) Một bóng đèn sáng đều. (c) 20, 25, 33,3 và 50 khung hình mỗi giây.
:::

::: solution exr:fou-lamp-flicker
(a) Theo @sec:fou-nyquist, các mẫu không phân biệt được $f$ với $f$ trừ đi một bội nguyên của $f_\mathrm{s}$. Với $f_\mathrm{s} = 30$ mỗi giây, sự nhấp nháy ở $\qty{100}{Hz}$ được thấy ở $\lvert\qty{100}{Hz} - 3 \times \qty{30}{Hz}\rvert = \qty{10}{Hz}$, một sự nhấp nháy chậm của bóng đèn trong phim. (b) Với 25 khung hình mỗi giây, $\qty{100}{Hz} - 4 \times \qty{25}{Hz} = 0$. Mỗi khung hình bắt sự nhấp nháy ở cùng một pha, nên bóng đèn trông sáng đều. Độ sáng của nó trong phim phụ thuộc vào pha đó. (c) Phim trông đều khi tần số nhấp nháy là một bội nguyên của tốc độ khung hình, $f_\mathrm{s} = \qty{100}{Hz}/k$. Trong khoảng từ 20 đến 60 mỗi giây, điều này cho $k = 2, 3, 4, 5$: 50; 33,3; 25 và 20 khung hình mỗi giây.
:::

::: answer exr:fou-hann-bins
(b) $\lvert X_{j_0}\rvert = NA/4$ và $\lvert X_{j_0\pm1}\rvert = NA/8$. (c) $2(NA/4)/(N/2) = A$.
:::

::: solution exr:fou-hann-bins
(a) $\sin^2\theta = \tfrac12(1 - \cos 2\theta)$ và $\cos 2\theta = \tfrac12(e^{i2\theta} + e^{-i2\theta})$, cho dạng cần tìm với $\theta = \pi n/N$. Tổng của $e^{\pm i2\pi n/N}$ theo $n = 0, \dots, N - 1$ là tổng của $N$ điểm cách đều nhau trên đường tròn đơn vị, nên bằng không. Vậy $\sum_n w_n = N/2$. (b) Viết âm đơn thành $\tfrac{A}{2}\left(e^{i2\pi j_0n/N} + e^{-i2\pi j_0n/N}\right)$. Nhân với cửa sổ, nửa thứ nhất là
$$ \frac{A}{4}e^{i2\pi j_0n/N} - \frac{A}{8}e^{i2\pi(j_0 + 1)n/N} - \frac{A}{8}e^{i2\pi(j_0 - 1)n/N} . $$
Trong @eq:fou-dft, $\sum_n e^{i2\pi kn/N}e^{-i2\pi jn/N}$ bằng $N$ khi $j = k$ và bằng không ở các ô khác, cũng nhờ tổng trên đường tròn đó. Vậy nửa này cho $X_{j_0} = NA/4$, $X_{j_0\pm1} = -NA/8$, và bằng không ở các ô khác. Nửa thứ hai của âm đơn cho các ô gần $N - j_0$, xa $j_0$, trừ khi âm đơn ở gần không hoặc gần tần số Nyquist. (c) Biên độ là $2\lvert X_{j_0}\rvert/\sum_n w_n = 2(NA/4)/(N/2) = A$.
:::

::: answer exr:fou-tide-length
(a) Khoảng $\qty{55}{d}$, $\qty{1322}{h}$. (b) Có, khoảng ba ô: $\qty{83}{d}$. (c) Khoảng $\qty{364}{d}$, một năm.
:::

::: solution exr:fou-tide-length
(a) N2 cách M2 một khoảng $\qty{1.9323}{d^{-1}} - \qty{1.8960}{d^{-1}} = \qty{0.0363}{d^{-1}}$. Hai ô trong khoảng này cần các ô rộng $\qty{0.0182}{d^{-1}}$, và một bản ghi dài $2/\qty{0.0363}{d^{-1}} = \qty{55.1}{d}$, tức là $\qty{1322}{h}$. (b) Quy tắc hai ô dành cho các vạch có độ lớn gần nhau. Một vạch yếu hơn vạch bên cạnh khoảng $20\log_{10}6 = 16$ dB chỉ cho một đỉnh nhỏ ở $2{,}1$ ô và nổi lên rõ ở $3{,}1$ ô trong @fig:fou-resolution. Vậy bản ghi nên cho khoảng ba ô: $3/\qty{0.0363}{d^{-1}} = \qty{83}{d}$, gần ba tháng. (c) K2 và S2 cách nhau $\qty{0.0055}{d^{-1}}$, nên hai ô cần $2/\qty{0.0055}{d^{-1}} = \qty{364}{d}$, khoảng một năm. K2 cũng yếu hơn S2 nhiều, nên một năm là tối thiểu. Đây là lí do bảng thủy triều được lập từ một bản ghi một năm hoặc dài hơn.
:::

::: answer exr:fou-fft-time
(a) $\qty{1100}{s}$, khoảng 18 phút. (b) $\qty{0.021}{s}$. (c) Khoảng $52\,000$ lần.
:::

::: solution exr:fou-fft-time
(a) $N^2 = 2^{40} = 1{,}10 \times 10^{12}$ phép nhân, với $10^9$ phép mỗi giây: $\qty{1100}{s}$, tức là $\qty{18.3}{min}$. (b) $N\log_2 N = 2^{20} \times 20 = 2{,}10 \times 10^7$ phép nhân: $\qty{0.021}{s}$. (c) Tỉ số là $N/\log_2 N = 2^{20}/20 = 52\,429$.
:::

::: answer exr:fou-samples
(a) $\qty{3}{Hz}$, $\qty{17}{Hz}$, $\qty{23}{Hz}$, $\qty{37}{Hz}$, $\qty{43}{Hz}$ và $\qty{57}{Hz}$. (b) $\qty{23}{Hz}$. (c) Bất kì tần số nào trên 60 mẫu một giây.
:::

::: solution exr:fou-samples
(a) Hình sin nét đứt có $\qty{3}{Hz}$. Theo @eq:fou-alias, một hàm cosin tại $f$ và một hàm tại $f_\mathrm{s} - f$ cho cùng các mẫu, và cộng $f_\mathrm{s}$ vào một tần số không làm thay đổi mẫu nào, vì $\cos(2\pi(f + f_\mathrm{s})n\Delta t) = \cos(2\pi fn\Delta t + 2\pi n)$. Vậy mọi $kf_\mathrm{s} \pm \qty{3}{Hz}$ đều khớp: $\qty{3}{Hz}$, $\qty{17}{Hz}$, $\qty{23}{Hz}$, $\qty{37}{Hz}$, $\qty{43}{Hz}$ và $\qty{57}{Hz}$. (b) Tần số duy nhất giữa $\qty{20}{Hz}$ và $\qty{30}{Hz}$ là $\qty{23}{Hz}$. (c) Tần số Nyquist phải cao hơn động cơ nhanh nhất, $\qty{30}{Hz}$, nên tần số lấy mẫu phải trên 60 mẫu một giây. Khi đó mọi tần số mà động cơ có thể có đều dưới $f_\mathrm{s}/2$ và không có ảnh chồng phổ nào trong khoảng đó.
:::

::: answer exr:fou-two-bins
(c) $d = 0{,}30$, $f = \qty{440.6}{Hz}$ và $A = \qty{0.80}{V}$.
:::

::: solution exr:fou-two-bins
(a) Nửa của hàm cosin có tần số dương là $\tfrac{A}{2}e^{i2\pi(j_0 + d)n/N}$. Với $u = j_0 + d - j$, @eq:fou-dft cho cấp số nhân
$$ X_j = \frac{A}{2}\sum_{n=0}^{N-1} e^{i2\pi un/N} = \frac{A}{2}\,\frac{1 - e^{i2\pi u}}{1 - e^{i2\pi u/N}} . $$
Tử số có độ lớn $2\lvert\sin\pi u\rvert$. Với $N$ lớn, mẫu số có độ lớn gần bằng $2\pi\lvert u\rvert/N$. Vậy $\lvert X_j\rvert = (NA/2)\lvert\sin\pi u\rvert/(\pi\lvert u\rvert)$, và $2\lvert X_j\rvert/N = A\lvert\operatorname{sinc}u\rvert$. Ô $j_0$ có $u = d$, và ô $j_0 + 1$ có $u = d - 1$, cho ra $A\operatorname{sinc}(1 - d)$, vì hàm sinc là hàm chẵn. (b) $\sin\pi(1 - d) = \sin\pi d$, nên tỉ số là $\dfrac{\sin\pi d/(\pi(1 - d))}{\sin\pi d/(\pi d)} = \dfrac{d}{1 - d}$. (c) Tỉ số là $0{,}294/0{,}687 = 0{,}428$, nên $d = 0{,}428/1{,}428 = 0{,}300$. Các ô cách nhau $1/\qty{0.5}{s} = \qty{2}{Hz}$, nên âm đơn ở $\qty{440}{Hz} + 0{,}300 \times \qty{2}{Hz} = \qty{440.6}{Hz}$. Với $\operatorname{sinc}0{,}3 = \sin(0{,}3\pi)/(0{,}3\pi) = 0{,}858$, biên độ là $\qty{0.687}{V}/0{,}858 = \qty{0.80}{V}$. Riêng ô ở $\qty{440}{Hz}$ sẽ đọc được $\qty{0.69}{V}$, thấp 14 phần trăm, đó là lí do người ta dùng một cửa sổ như cửa sổ Hann.
:::

::: answer exr:fou-helium-voice
(a) Nó giữ nguyên. (b) Chúng tăng lên 1,8 lần: $\qty{1314}{Hz}$, $\qty{1962}{Hz}$ và $\qty{4392}{Hz}$. (c) Đường bao của các hoạ âm dịch lên, trong khi khoảng cách giữa chúng giữ nguyên.
:::

::: solution exr:fou-helium-voice
(a) Độ cao là nhịp mà dây thanh mở và đóng (@sec:fou-voice). Nó không phụ thuộc vào chất khí, nên các hoạ âm ở nguyên chỗ cũ. (b) Các formant là các cộng hưởng của ống phát âm. Tần số của chúng tỉ lệ với tốc độ âm chia cho một chiều dài, giống như tần số của ống ở Chương 8. Với tốc độ gấp 1,8 lần, chúng cao hơn 1,8 lần: $1{,}8 \times \qty{730}{Hz} = \qty{1314}{Hz}$, $1{,}8 \times \qty{1090}{Hz} = \qty{1962}{Hz}$ và $1{,}8 \times \qty{2440}{Hz} = \qty{4392}{Hz}$. (c) Tai nghe khoảng cách giữa các hoạ âm là độ cao, và hình dạng của đường bao là nguyên âm và kích thước của người nói. Trong heli, các hoạ âm mạnh nhất nằm cao hơn trong dãy so với trong không khí. Đường bao thuộc về một người có ống phát âm ngắn hơn 1,8 lần, nên giọng nghe nhỏ và lạ ở cùng một độ cao.
:::

::: answer exr:fou-chirp-window
(a) $(\qty{1e7}{Hz/s})\,t_w$. (b) $t_w = \qty{0.32}{ms}$, và vệt rộng khoảng $\qty{3.2}{kHz}$. (c) Một cửa sổ ngắn làm nhoè tần số, còn một cửa sổ dài để tần số dịch đi trong lúc cửa sổ kéo dài.
:::

::: solution exr:fou-chirp-window
(a) Tiếng kêu giảm $\qty{20}{kHz}$ trong $\qty{2}{ms}$, với tốc độ $r = \qty{1e7}{Hz/s}$. Trong một cửa sổ nó dịch đi $rt_w$. (b) $rt_w = 1/t_w$ cho $t_w = 1/\sqrt{r} = \qty{3.2e-4}{s}$, và khi đó cả hai độ rộng đều bằng $\sqrt{r} = \qty{3.2}{kHz}$. Vệt rộng khoảng chừng đó, hoặc hơn một chút, vì hai độ rộng cộng lại. (c) Độ dày vào khoảng $rt_w + 1/t_w$. Một cửa sổ ngắn hơn làm $1/t_w$ lớn hơn, và một cửa sổ dài hơn làm $rt_w$ lớn hơn. Tổng nhỏ nhất khi hai số hạng bằng nhau, tức là tại $t_w$ ở câu (b). Đây là sự đánh đổi ở @sec:fou-spectrogram.
:::

::: answer exr:fou-melody
(a) Các nốt bắt đầu tại $\qty{0}{s}$, $\qty{0.40}{s}$ và $\qty{0.80}{s}$, và mỗi nốt kéo dài $\qty{0.35}{s}$. (b) C5, E5 và G5. (c) Không. (d) Một cửa sổ ít nhất $\qty{64}{ms}$, làm thời gian nhoè hơn.
:::

::: solution exr:fou-melody
(a) Mỗi nốt là một chồng ba vạch, từ $\qty{0}{s}$ đến $\qty{0.35}{s}$, từ $\qty{0.40}{s}$ đến $\qty{0.75}{s}$ và từ $\qty{0.80}{s}$ đến $\qty{1.15}{s}$. (b) Các vạch thứ ba nằm gần $\qty{1.57}{kHz}$, $\qty{1.98}{kHz}$ và $\qty{2.35}{kHz}$, nên các độ cao gần $\qty{523}{Hz}$, $\qty{660}{Hz}$ và $\qty{783}{Hz}$. Một sai số $\qty{30}{Hz}$ khi đọc một vạch thứ ba là một sai số $\qty{10}{Hz}$ của độ cao, như với vạch 10 trong @ex:fou-pitch. Các nốt của danh sách cách nhau ít nhất $\qty{39}{Hz}$, nên các nốt là C5, E5 và G5. (c) Các ô cách nhau $1/\qty{50}{ms} = \qty{20}{Hz}$. C5 và $\mathrm{C}\sharp5$ cách nhau $\qty{554.37}{Hz} - \qty{523.25}{Hz} = \qty{31.1}{Hz}$, tức $1{,}6$ ô, ít hơn hai, nên chúng tạo thành một đỉnh rộng (@sec:fou-resolution). (d) Hai ô cần $1/t_w \le \qty{31.1}{Hz}/2$, nên $t_w \ge 2/\qty{31.1}{Hz} = \qty{64}{ms}$. Khi đó lúc bắt đầu và lúc kết thúc của mỗi nốt bị nhoè trên $\qty{64}{ms}$ thay vì $\qty{50}{ms}$. Đây là sự đánh đổi của @sec:fou-spectrogram.
:::

::: answer exr:fou-soprano
(a) Vạch 2, cách $F_1$ $\qty{20}{Hz}$, và vạch 18, cách $F_2$ $\qty{40}{Hz}$. (b) $\qty{880}{Hz}$, $\qty{1760}{Hz}$, $\qty{2640}{Hz}$ và $\qty{3520}{Hz}$; không. (c) Các vạch cách nhau quá xa để cho thấy các formant. (d) Khi đó một vạch nằm gần đỉnh của $F_1$.
:::

::: solution exr:fou-soprano
(a) Các vạch nằm tại $n \times \qty{125}{Hz}$. Vạch 2, tại $\qty{250}{Hz}$, cách $F_1$ $\qty{20}{Hz}$. Vạch 18, tại $\qty{2250}{Hz}$, cách $F_2$ $\qty{40}{Hz}$. Các vạch bám sát đường cong nét đứt, nên dễ thấy các cái bướu của nguyên âm. (b) Các vạch nằm tại $\qty{880}{Hz}$, $\qty{1760}{Hz}$, $\qty{2640}{Hz}$ và $\qty{3520}{Hz}$. $F_1 = \qty{270}{Hz}$ nằm thấp hơn vạch thấp nhất rất nhiều, nên không vạch nào cho thấy nó, và bốn vạch không thể cho biết đỉnh của đường cong ở đâu. Nguyên âm của who'd, với $F_1 = \qty{300}{Hz}$, cho gần như cùng bốn vạch. (c) Một phổ chỉ cho thấy đường bao tại các vạch, như trong @lab:fou-voice-spectrum. Ở $\qty{880}{Hz}$, các vạch cách nhau xa hơn khoảng cách giữa các formant thứ nhất của hầu hết các nguyên âm, nên nhiều nguyên âm nghe giống nhau. (d) Nếu $F_1$ dịch lên gần $\qty{880}{Hz}$, vạch 1 nằm gần đỉnh của độ lợi. Ống phát âm cho nó qua với độ lợi lớn, nên nốt to hơn với cùng một sự gắng sức của dây thanh.
:::

## Bài thực hành và dữ liệu

::: answer exr:fou-lab-record-length
(a) 12000 mẫu và 11025 mẫu, cả hai có các ô cách nhau $\qty{4.00}{Hz}$. (b) $\qty{15.5}{ms}$. (c) Không.
:::

::: solution exr:fou-lab-record-length
(a) $N = f_\mathrm{s}t_w$: $\qty{48000}{Hz} \times \qty{0.25}{s} = 12000$ và $\qty{44100}{Hz} \times \qty{0.25}{s} = 11025$. Theo @eq:fou-bin, các ô cách nhau $1/t_w = \qty{4.00}{Hz}$ trong cả hai trường hợp, vì chỉ độ dài là quan trọng. (b) Các vạch cách nhau $\qty{129.2}{Hz}$, và hai ô phải vừa trong khoảng này, nên $1/t_w \le \qty{64.6}{Hz}$ và $t_w \ge \qty{15.5}{ms}$. (c) Không. Một đoạn $\qty{1}{s}$ cho các ô cách nhau $\qty{1}{Hz}$, nhưng các vạch vẫn cách nhau $\qty{129}{Hz}$. Formant nằm đâu đó giữa hai vạch, và không độ dài đoạn nào đặt được một vạch vào đó. Sai số $f_1/2$ do khoảng cách giữa các vạch quyết định, không do các ô (@mis:fou-more-samples). Một đoạn dài cũng làm nhoè các vạch cao, vì một nốt được giữ vẫn dao động.
:::

::: answer exr:fou-lab-pluck
(a) Các vạch 3, 6 và 9, nên $d/L$ gần $1/3$. (b) $d/L = 0{,}320$ hoặc $0{,}347$, nên $d = \qty{20.8}{cm}$ hoặc $\qty{22.6}{cm}$. (c) $d = \qty{20.8}{cm}$.
:::

::: solution exr:fou-lab-pluck
(a) Các vạch 3, 6 và 9 đều gần $-26$ dB, thấp hơn các vạch bên cạnh ít nhất 8 dB. Theo @eq:fou-lab-pluck, vạch $n$ vắng mặt khi $nd/L$ là một số nguyên, nên $3d/L$ gần 1 và $d/L$ gần $1/3$, $d$ chừng $\qty{22}{cm}$. (b) Với $x = \pi d/L$, tỉ số của vạch 3 với vạch 1 là $\lvert\sin 3x\rvert/(3\sin x) = \lvert 3\sin x - 4\sin^3 x\rvert/(3\sin x) = \lvert 1 - \tfrac43\sin^2 x\rvert$. Mức $-26{,}1$ dB là tỉ số $10^{-26{,}1/20} = 0{,}0495$. Vậy $1 - \tfrac43\sin^2 x = \pm 0{,}0495$, và $\sin^2 x = \tfrac34(1 \mp 0{,}0495) = 0{,}7129$ hoặc $0{,}7871$. Khi đó $\sin x = 0{,}8443$ hoặc $0{,}8872$, $x = 57{,}60^\circ$ hoặc $62{,}53^\circ$, và $d/L = x/180^\circ = 0{,}320$ hoặc $0{,}347$. Với $L = \qty{65}{cm}$, $d = \qty{20.8}{cm}$ hoặc $\qty{22.6}{cm}$. Hai giá trị nằm ở hai bên của $L/3 = \qty{21.7}{cm}$. (c) Băng dính ở $\qty{21}{cm}$ cách $\qty{20.8}{cm}$ $\qty{0.2}{cm}$ và cách $\qty{22.6}{cm}$ $\qty{1.6}{cm}$, nên $d = \qty{20.8}{cm}$ và $d/L = 0{,}320$. Mức của vạch 2 cũng khớp: $\lvert\sin 2x\rvert/(2\sin x) = \cos x = 0{,}536$ là $-5{,}4$ dB, còn $d/L = 0{,}347$ sẽ cho $\cos x = 0{,}461$, tức $-6{,}7$ dB.
:::
