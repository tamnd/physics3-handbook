---
title: Lời giải
source: content/E2-electronics/07-noise/solutions.md
source_hash: 67a0e2cd
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nse-ready
1. Giá trị hiệu dụng là $\qty{1.0}{V}/\sqrt{2} = \qty{0.71}{V}$, và công suất trung bình là $(\qty{0.71}{V})^2/\qty{10}{kΩ} = \qty{50}{\mu W}$.
2. $f_\mathrm{c} = 1/(2\pi \times \qty{10}{kΩ} \times \qty{10}{nF}) = \qty{1.59}{kHz}$. Ở tần số gấp mười lần tần số gãy, độ lớn giảm còn $1/\sqrt{101} = 0{,}0995$, cỡ một phần mười.
3. Tới một nửa tốc độ lấy mẫu, $\qty{24}{kHz}$. Một bản ghi $\qty{2}{s}$ chứa 96 000 mẫu.
4. Hệ số khuếch đại là $1 + R_2/R_1 = 101$, và đầu ra là $101 \times \qty{18}{\mu V} = \qty{1.8}{mV}$.
:::

::: answer chk:nse-describing
1. Vết nhiễu cao cỡ $6\sigma$, nên $\sigma \approx \qty{30}{mV}/6 = \qty{5}{mV}$.
2. Các bình phương trung bình cộng lại thành $4 + 9 + 36 = 49$ tính bằng micrôvôn bình phương, nên tổng là $\qty{7.0}{\mu V}$. Không có nguồn $\qty{6}{\mu V}$, $\sqrt{13} = 3{,}6$ cho $\qty{3.6}{\mu V}$.
3. Băng thông nhiễu là $(\pi/2) \times \qty{1}{kHz} = \qty{1.57}{kHz}$, nên nhiễu là $\qty{20}{nV/Hz^{1/2}} \times \sqrt{\qty{1571}{Hz}} = \qty{0.79}{\mu V}$.
:::

::: answer chk:nse-johnson
1. $\sqrt{\qty{1.62e-20}{J} \times \qty{4700}{Ω}} = \qty{8.7}{nV/Hz^{1/2}}$, và trong $\qty{20}{kHz}$ nó cho $\qty{1.23}{\mu V}$.
2. Cặp điện trở là $\qty{50}{kΩ}$, và $\sqrt{4k_\mathrm{B}T/R} = \qty{0.57}{pA/Hz^{1/2}}$.
3. $\sqrt{k_\mathrm{B}T/C} = \sqrt{\qty{4.05e-21}{J}/\qty{1}{pF}} = \qty{64}{\mu V}$.
:::

::: answer chk:nse-shot
1. $\sqrt{2e \times \qty{10}{nA} \times \qty{1}{kHz}} = \qty{1.8}{pA}$, bằng 0,018 % của dòng điện.
2. Trên $2k_\mathrm{B}T/(eR) = \qty{50.5}{mV}/\qty{100}{kΩ} = \qty{0.51}{\mu A}$.
3. Bình phương trung bình tăng gấp đôi, nên nhiễu hiệu dụng tăng $\sqrt{2} = 1{,}41$ lần.
:::

::: answer chk:nse-flicker
1. Theo @eq:nse-flicker, $\qty{10}{nV/Hz^{1/2}} \times \sqrt{11} = \qty{33}{nV/Hz^{1/2}}$ ở $\qty{1}{Hz}$, và $\qty{10}{nV/Hz^{1/2}} \times \sqrt{1{,}01} = \qty{10.05}{nV/Hz^{1/2}}$ ở $\qty{1}{kHz}$.
2. Nó giữ nguyên. Trung bình trong thời gian $T$ cắt bỏ những gì thay đổi nhanh hơn cỡ $1/T$, và phép so sánh các trung bình kề nhau cắt bỏ những gì thay đổi chậm hơn nhiều. Dải ấy có tỉ số hai mép cố định, nên nó chứa cùng một phần nhiễu $1/f$ với $\qty{10}{s}$ và với $\qty{100}{s}$. Cái tăng lên là độ trải của các giá trị bên trong bản ghi dài hơn.
3. Tiếng ù. Nhiễu trong mỗi khoảng tần số sẽ giảm còn một nửa bình phương trung bình, và căn của nó chỉ còn $1/\sqrt{2}$.
:::


## Bài tập

::: answer exr:nse-budget
(a) 12,7; 8,0 và $\qty{10.0}{nV/Hz^{1/2}}$; tổng là $\qty{18.1}{nV/Hz^{1/2}}$. (b) $\qty{2.55}{\mu V}$. (c) Điện trở: $\qty{14.3}{nV/Hz^{1/2}}$.
:::

::: solution exr:nse-budget
(a) Điện trở cho $\sqrt{\qty{1.62e-20}{J} \times \qty{10}{kΩ}} = \qty{12.7}{nV/Hz^{1/2}}$. Nhiễu dòng điện cho $\qty{1.0}{pA/Hz^{1/2}} \times \qty{10}{kΩ} = \qty{10.0}{nV/Hz^{1/2}}$. Ba nguồn độc lập, nên các mật độ của chúng cộng lại: $12{,}7^2 + 8{,}0^2 + 10{,}0^2 = 326$, và căn là $\qty{18.1}{nV/Hz^{1/2}}$.

(b) $\qty{18.1}{nV/Hz^{1/2}} \times \sqrt{\qty{20000}{Hz}} = \qty{2.55}{\mu V}$.

(c) Giảm một nửa nguồn lớn nhất giúp ích nhiều nhất. Khi nhiễu của điện trở giảm một nửa, tổng là $\qty{14.3}{nV/Hz^{1/2}}$. Giảm một nửa nhiễu dòng điện cho 15,8, và giảm một nửa nhiễu hiệu điện thế cho 16,7. Muốn giảm một nửa nhiễu của điện trở, nguồn phải có điện trở bằng một phần tư. Điều đó cũng giảm phần của nhiễu dòng điện còn một phần tư.
:::

::: answer exr:nse-two-rc
(a) Xem lời giải. (b) $f_3 = 0{,}644f_\mathrm{c}$. (c) $B_\mathrm{n}/f_3 = 1{,}22$, so với 1,57 của một tầng.
:::

::: solution exr:nse-two-rc
(a) Đỉnh của $|H|^2$ bằng 1 tại $f = 0$. Với $x = f/f_\mathrm{c}$, @eq:nse-bandwidth cho $B_\mathrm{n} = f_\mathrm{c}\int_0^\infty \mathrm{d}x/(1 + x^2)^2 = (\pi/4)f_\mathrm{c} = 0{,}785f_\mathrm{c}$.

(b) $(1 + x^2)^2 = 2$ cho $x^2 = \sqrt{2} - 1$, nên $f_3 = f_\mathrm{c}\sqrt{\sqrt{2} - 1} = 0{,}644f_\mathrm{c}$.

(c) $B_\mathrm{n}/f_3 = 0{,}785/0{,}644 = 1{,}22$. Một tầng có $f_3 = f_\mathrm{c}$ và $B_\mathrm{n}/f_3 = \pi/2 = 1{,}57$. Cặp tầng giảm nhanh hơn ở trên tần số gãy, nên phần đuôi của nó cho qua ít nhiễu hơn. Một bộ lọc có sườn dốc hơn có băng thông nhiễu gần tần số gãy của nó hơn.
:::

::: answer exr:nse-welch-time
(a) 2500 đoạn, $\qty{250}{s}$. (b) $\qty{2500}{s}$. (c) Xem lời giải.
:::

::: solution exr:nse-welch-time
(a) $1/\sqrt{M} = 0{,}02$ cho $M = 2500$. Với các đoạn $\qty{0.1}{s}$, bản ghi kéo dài $\qty{250}{s}$, cỡ bốn phút.

(b) Các khoảng tần số $\qty{1}{Hz}$ cần các đoạn $\qty{1}{s}$. Khi đó cùng 2500 đoạn kéo dài $\qty{2500}{s}$, cỡ 42 phút.

(c) Một đoạn dài $1/\delta f$ cho các khoảng tần số rộng $\delta f$. Một bản ghi dài $T$ chứa $M = T\,\delta f$ đoạn như thế, và độ tản mát là $1/\sqrt{M} = 1/\sqrt{T\,\delta f}$. Một khoảng tần số hẹp bằng một phần mười cần một bản ghi dài gấp mười lần để có cùng độ tản mát.
:::

::: answer exr:nse-snr-band
(a) 1, tức 0 dB. (b) $\qty{200}{Hz}$.
:::

::: solution exr:nse-snr-band
(a) Hàm sin có giá trị hiệu dụng $\qty{10}{\mu V}/\sqrt{2} = \qty{7.07}{\mu V}$. Nhiễu trong $\qty{20}{kHz}$ là $\qty{50}{nV/Hz^{1/2}} \times 141 = \qty{7.07}{\mu V}$. Tỉ số các bình phương trung bình là 1, tức 0 dB.

(b) Tỉ số 100 cần nhiễu bằng một phần mười, $\qty{0.707}{\mu V}$. Đó là $\qty{50}{nV/Hz^{1/2}} \times \sqrt{\Delta f}$ với $\Delta f = (0{,}707/0{,}050)^2 = \qty{200}{Hz}$, một dải chỉ bằng một phần trăm.
:::

::: answer exr:nse-ice
(a) $\qty{40.2}{nV/Hz^{1/2}}$ và $\qty{5.69}{\mu V}$; $\qty{38.8}{nV/Hz^{1/2}}$ và $\qty{5.49}{\mu V}$. (b) 6,8 %. (c) 0,7 %; có.
:::

::: solution exr:nse-ice
(a) Ở $\qty{293.15}{K}$, $S_V = 4k_\mathrm{B}TR = \qty{1.62e-15}{V^2/Hz}$, với căn là $\qty{40.2}{nV/Hz^{1/2}}$. Trong $\qty{20}{kHz}$ nó cho $\qty{5.69}{\mu V}$. Ở $\qty{273.15}{K}$, căn là $\qty{38.8}{nV/Hz^{1/2}}$, và nhiễu là $\qty{5.49}{\mu V}$.

(b) Bình phương trung bình tỉ lệ với $T$, nên nó giảm theo tỉ số $273{,}15/293{,}15 = 0{,}932$, tức giảm 6,8 %.

(c) Các khoảng tần số của một phổ tản mát độc lập với nhau, nên trung bình của 1000 khoảng tản mát $22\,\%/\sqrt{1000} = 0{,}7\,\%$. Độ giảm 6,8 % gấp mười lần con số đó, và hai phổ như thế cho thấy nó.
:::

::: answer exr:nse-divider
(a) $\qty{1.16}{nV/Hz^{1/2}}$ từ $R_1$ và $\qty{3.66}{nV/Hz^{1/2}}$ từ $R_2$. (b) Xem lời giải. (c) $\qty{3.84}{nV/Hz^{1/2}}$, phần lớn từ $R_2$.
:::

::: solution exr:nse-divider
(a) Nguồn của $R_1$, $\qty{12.7}{nV/Hz^{1/2}}$, tới đầu ra qua mạch chia với hệ số $R_2/(R_1 + R_2) = 1/11$, cho $\qty{1.16}{nV/Hz^{1/2}}$. Nguồn của $R_2$, $\qty{4.02}{nV/Hz^{1/2}}$, tới với hệ số $R_1/(R_1 + R_2) = 10/11$, cho $\qty{3.66}{nV/Hz^{1/2}}$.

(b) Các bình phương trung bình cộng lại:
$$ \frac{4k_\mathrm{B}T\,R_1R_2^2 + 4k_\mathrm{B}T\,R_2R_1^2}{(R_1 + R_2)^2} = \frac{4k_\mathrm{B}T\,R_1R_2(R_2 + R_1)}{(R_1 + R_2)^2} = 4k_\mathrm{B}T\,\frac{R_1R_2}{R_1 + R_2} . $$

(c) $\sqrt{1{,}16^2 + 3{,}66^2} = \qty{3.84}{nV/Hz^{1/2}}$, bằng nhiễu của $\qty{909}{Ω}$. Phần lớn đến từ $R_2$, vì mạch chia làm nhiễu của $R_1$ chỉ còn 1/11. Chỉ điện trở nhìn từ đầu ra là đáng kể.
:::

::: answer exr:nse-receiver
(a) $\qty{4.0e-17}{W}$ tức $-134$ dBm; $\qty{8.0e-14}{W}$ tức $-101$ dBm. (b) $\qty{89}{nV}$. (c) $\qty{45}{nV}$ và $\qty{4.0e-17}{W}$, bằng công suất ở câu (a).
:::

::: solution exr:nse-receiver
(a) $k_\mathrm{B}T = \qty{4.0e-21}{J}$ ở $\qty{290}{K}$. Trong $\qty{10}{kHz}$ công suất là $\qty{4.0e-17}{W}$, tức $10\log_{10}(\qty{4.0e-17}{W}/\qty{1}{mW}) = -134$ dBm. Trong $\qty{20}{MHz}$ nó là $\qty{8.0e-14}{W}$, tức $-101$ dBm. Một tín hiệu phải vượt mức nền này thì mới thu được.

(b) $\sqrt{4k_\mathrm{B}TR\,\Delta f} = \sqrt{4 \times \qty{4.0e-21}{J} \times \qty{50}{Ω} \times \qty{10}{kHz}} = \qty{89}{nV}$.

(c) Nguồn và tải tạo thành một mạch chia một nửa, nên tải nhận $\qty{45}{nV}$. Công suất của nó là $(\qty{45}{nV})^2/\qty{50}{Ω} = \qty{4.0e-17}{W}$, bằng công suất $k_\mathrm{B}T\,\Delta f$ ở câu (a). Một tải phối hợp nhận công suất lớn nhất mà nguồn có thể cho.
:::

::: answer exr:nse-ktc-adc
(a) $\qty{32}{\mu V}$. (b) Một bước là $\qty{30.5}{\mu V}$. (c) $\qty{70}{pF}$. (d) $\qty{0.28}{\mu F}$.
:::

::: solution exr:nse-ktc-adc
(a) $k_\mathrm{B}T = \qty{4.05e-21}{J}$, nên $\sqrt{k_\mathrm{B}T/C} = \sqrt{\qty{4.05e-21}{J}/\qty{4}{pF}} = \qty{32}{\mu V}$.

(b) Một bước là $\qty{2}{V}/65\,536 = \qty{30.5}{\mu V}$, cỡ bằng nhiễu.

(c) Một phần tư bước là $\qty{7.6}{\mu V}$, nên $C = k_\mathrm{B}T/(\qty{7.6}{\mu V})^2 = \qty{70}{pF}$.

(d) Một bước của 24 bit là $\qty{2}{V}/2^{24} = \qty{0.12}{\mu V}$, và $C = k_\mathrm{B}T/(\qty{0.12}{\mu V})^2 = \qty{0.28}{\mu F}$. Một tụ điện trên vi mạch chỉ cỡ vài picôfara, chỉ bằng khoảng một phần một trăm nghìn. Các bit cuối của một bộ chuyển đổi như thế chứa nhiễu, dù số bit là bao nhiêu. Thay vào đó, một bộ chuyển đổi 24 bit lấy trung bình nhiều mẫu cho mỗi con số.
:::

::: answer exr:nse-average-band
(a) và (b) Xem lời giải. (c) Tại $f = 1/\tau$, $2/\tau$, $3/\tau$ và cứ thế.
:::

::: hint exr:nse-average-band
Với câu (a), hãy lấy tích phân hàm côsin và viết hiệu của hai hàm sin thành một tích. Với câu (b), đỉnh của hệ số khuếch đại công suất bằng 1 tại $f = 0$; đặt $x = \pi f\tau$.
:::

::: solution exr:nse-average-band
(a) Giá trị trung bình là
$$ \frac{1}{\tau}\int_t^{t + \tau}\cos 2\pi ft'\,\mathrm{d}t' = \frac{\sin 2\pi f(t + \tau) - \sin 2\pi ft}{2\pi f\tau} = \frac{\sin \pi f\tau}{\pi f\tau}\cos 2\pi f\left(t + \frac{\tau}{2}\right) . $$
Đó là một hàm sin cùng tần số, có độ lớn $\lvert\sin(\pi f\tau)/(\pi f\tau)\rvert$.

(b) Hệ số khuếch đại công suất là $(\sin x/x)^2$ với $x = \pi f\tau$, và đỉnh của nó bằng 1 tại $f = 0$. Với $\mathrm{d}f = \mathrm{d}x/(\pi\tau)$,
$$ B_\mathrm{n} = \frac{1}{\pi\tau}\int_0^\infty \left(\frac{\sin x}{x}\right)^2\mathrm{d}x = \frac{1}{\pi\tau}\cdot\frac{\pi}{2} = \frac{1}{2\tau} . $$
Một phép lấy trung bình trong $\qty{1}{ms}$ có băng thông nhiễu $\qty{500}{Hz}$.

(c) Ở những chỗ $\sin \pi f\tau = 0$ và $f \neq 0$: $f = 1/\tau$, $2/\tau$ và cứ thế. Khi đó một số nguyên chu kì vừa khít trong cửa sổ, và các nửa dương và nửa âm triệt tiêu nhau.
:::

::: answer exr:nse-photons
(a) $3{,}3 \times 10^9$ photon và $2{,}5 \times 10^9$ electron mỗi giây. (b) $2{,}5 \times 10^6$, tản mát 1580, tức một tỉ lệ $6{,}3 \times 10^{-4}$. (c) $\qty{0.25}{pA}$, tức một tỉ lệ $6{,}3 \times 10^{-4}$.
:::

::: solution exr:nse-photons
(a) Một photon bước sóng $\qty{650}{nm}$ mang $hc/\lambda = \qty{3.06e-19}{J}$, nên $\qty{1.0}{nW}$ là $3{,}3 \times 10^9$ photon mỗi giây. Dòng điện là $\qty{0.40}{nA}$, và $I/e = 2{,}5 \times 10^9$ electron đi qua mỗi giây. Cứ bốn photon thì khoảng ba photon giải phóng được một electron.

(b) Trong $\qty{1}{ms}$, $N = 2{,}5 \times 10^6$. Theo phân bố Poisson, số đếm tản mát $\sqrt{N} = 1580$, tức một tỉ lệ $1/\sqrt{N} = 6{,}3 \times 10^{-4}$.

(c) $\sqrt{2eI\,\Delta f} = \sqrt{2 \times \qty{1.602e-19}{C} \times \qty{0.40}{nA} \times \qty{500}{Hz}} = \qty{0.25}{pA}$. Tính theo tỉ lệ của $\qty{0.40}{nA}$, đó là $6{,}3 \times 10^{-4}$, đúng bằng số đếm ở câu (b). Công thức và phép đếm nói cùng một điều.
:::

::: answer exr:nse-shot-tia
(a) Nhiễu bắn, với tỉ số 40 về bình phương trung bình. (b) $\qty{5.1}{nA}$.
:::

::: solution exr:nse-shot-tia
(a) Dòng điện là $\qty{2.0}{V}/\qty{1.0}{MΩ} = \qty{2.0}{\mu A}$. Tỉ số các bình phương trung bình là $2eI/(4k_\mathrm{B}T/R) = IR/(2k_\mathrm{B}T/e) = \qty{2.0}{V}/\qty{50.5}{mV} = 40$, tức 6,3 về giá trị hiệu dụng. Nhiễu bắn chiếm ưu thế, như mọi khi đầu ra vượt quá $\qty{50}{mV}$.

(b) Điểm cắt nằm ở chỗ $IR = \qty{50.5}{mV}$: $I = \qty{50.5}{mV}/\qty{10}{MΩ} = \qty{5.1}{nA}$. Dưới dòng ấy, điện trở chiếm ưu thế.
:::

::: answer exr:nse-flicker-band
(a) $\qty{16}{nV}$ và $\qty{152}{nV}$; tổng là $\qty{153}{nV}$. (b) Cỡ $\qty{0.9}{\mu V}$. (c) $\qty{215}{nV}$, nhiều hơn 41 %.
:::

::: solution exr:nse-flicker-band
(a) Phần trắng là $\qty{5.0}{nV/Hz^{1/2}} \times \sqrt{\qty{9.9}{Hz}} = \qty{16}{nV}$. Phần $1/f$ là $\sqrt{S_\mathrm{w}f_\mathrm{c}\ln(f_2/f_1)} = \qty{5.0}{nV/Hz^{1/2}} \times \sqrt{\qty{200}{Hz} \times \ln 100} = \qty{152}{nV}$. Cộng theo căn bậc hai của tổng bình phương, tổng là $\qty{153}{nV}$, gần như toàn bộ là nhiễu $1/f$.

(b) Một vết nhiễu cao cỡ $6\sigma$, nên từ đỉnh xuống đáy là $6 \times \qty{153}{nV} = \qty{0.9}{\mu V}$.

(c) Phần $1/f$ giờ có $\ln 10^4$ thay cho $\ln 100$, gấp đôi bình phương trung bình, và cho $\qty{215}{nV}$. Phần trắng hầu như không đổi. Tổng là $\qty{215}{nV}$: một bản ghi dài gấp một trăm lần thì nhiễu hơn 41 %.
:::

::: answer exr:nse-hum-loop
(a) Giá trị đỉnh $\qty{1.57}{\mu V}$, giá trị hiệu dụng $\qty{1.11}{\mu V}$. (b) Giá trị đỉnh $\qty{0.016}{\mu V}$. (c) $\qty{7.2}{mV}$; không.
:::

::: solution exr:nse-hum-loop
(a) Vòng có $A = \qty{100}{cm^2} = \qty{0.01}{m^2}$. Suất điện động có giá trị đỉnh $2\pi fBA = 2\pi \times \qty{50}{Hz} \times \qty{0.5}{\mu T} \times \qty{0.01}{m^2} = \qty{1.57}{\mu V}$, tức giá trị hiệu dụng $\qty{1.11}{\mu V}$. Điện trở cho $\qty{1.80}{\mu V}$ trên toàn bộ $\qty{20}{kHz}$. Tuy vậy, tiếng ù nằm trong một vạch, gấp 87 lần nhiễu của một khoảng tần số $\qty{1}{Hz}$.

(b) Suất điện động tỉ lệ với diện tích: $\qty{1}{cm^2}$ là một phần trăm, nên giá trị đỉnh còn $\qty{0.016}{\mu V}$.

(c) Dòng điện là $2\pi fCV = 2\pi \times \qty{50}{Hz} \times \qty{0.1}{pF} \times \qty{230}{V} = \qty{7.2}{nA}$, và vào $\qty{1}{MΩ}$ nó cho $\qty{7.2}{mV}$. Xoắn dây không giúp gì, vì đường này không cần vòng nào. Một màn chắn hoặc một tổng trở thấp hơn thì giúp được.
:::

::: answer exr:nse-feedback-noise
(a), (b) và (c) Xem lời giải. (d) $\qty{8.0}{nV/Hz^{1/2}}$ từ vi mạch, $\qty{4.0}{nV/Hz^{1/2}}$ từ các điện trở, $\qty{3.0}{pV/Hz^{1/2}}$ từ nhiễu dòng điện; tổng cộng $\qty{8.9}{nV/Hz^{1/2}}$.
:::

::: solution exr:nse-feedback-noise
(a) Khi đầu vào nối đất, hồi tiếp giữ đầu vào đảo ở 0 V. Khi đó cả hai đầu của $R_\mathrm{g}$ đều ở 0 V, nên không có dòng điện nào chạy trong nó. Cũng không có dòng điện nào chạy trong $R_\mathrm{f}$, vì đầu vào không nhận dòng nào. Khi đó một nguồn nối tiếp với $R_\mathrm{f}$ hiện ra nguyên vẹn ở đầu ra: hệ số khuếch đại bằng 1.

(b) Nguồn $e_\mathrm{g}$ nối tiếp với $R_\mathrm{g}$ đẩy một dòng điện $e_\mathrm{g}/R_\mathrm{g}$ qua nó. Dòng điện ấy chạy tiếp qua $R_\mathrm{f}$, và đầu ra dịch đi $e_\mathrm{g}R_\mathrm{f}/R_\mathrm{g}$.

(c) Quy về đầu vào, hai nguồn trở thành $e_\mathrm{f}/G = e_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$ và $e_\mathrm{g}R_\mathrm{f}/(R_\mathrm{g}G) = e_\mathrm{g}R_\mathrm{f}/(R_\mathrm{f} + R_\mathrm{g})$. Với $e_\mathrm{f}^2 = 4k_\mathrm{B}TR_\mathrm{f}$ và $e_\mathrm{g}^2 = 4k_\mathrm{B}TR_\mathrm{g}$ trong mỗi héc, các bình phương trung bình cộng lại thành
$$ 4k_\mathrm{B}T\,\frac{R_\mathrm{f}R_\mathrm{g}^2 + R_\mathrm{g}R_\mathrm{f}^2}{(R_\mathrm{f} + R_\mathrm{g})^2} = 4k_\mathrm{B}T\,\frac{R_\mathrm{f}R_\mathrm{g}}{R_\mathrm{f} + R_\mathrm{g}} , $$
nhiễu Johnson của hai điện trở mắc song song.

(d) Dòng điện $i_\mathrm{n}$ không thể chạy trong $R_\mathrm{g}$, vốn có 0 V giữa hai đầu, nên nó chạy trong $R_\mathrm{f}$. Đầu ra dịch đi $i_\mathrm{n}R_\mathrm{f}$, và quy về đầu vào thì đó là $i_\mathrm{n}R_\mathrm{f}/G = i_\mathrm{n}R_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$. Với tầng này, $R_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g}) = \qty{990}{Ω}$. Các điện trở cho $\sqrt{\qty{1.62e-20}{J} \times \qty{990}{Ω}} = \qty{4.0}{nV/Hz^{1/2}}$, còn nhiễu dòng điện cho $\qty{3}{fA/Hz^{1/2}} \times \qty{990}{Ω} = \qty{3.0}{pV/Hz^{1/2}}$, quá nhỏ để tính đến. Cùng với $\qty{8.0}{nV/Hz^{1/2}}$ của vi mạch, $\sqrt{64 + 16} = \qty{8.9}{nV/Hz^{1/2}}$.
:::

::: answer exr:nse-ropt-chip
(a) $\qty{667}{Ω}$; $F_\mathrm{min} = 1{,}19$, tức 0,75 dB. (b) 1,27 dB ở $\qty{200}{Ω}$, 2,34 dB ở $\qty{5}{kΩ}$. (c) Tốt hơn 5,5 dB.
:::

::: solution exr:nse-ropt-chip
(a) Theo @eq:nse-ropt, $R_\mathrm{opt} = \qty{1.0}{nV/Hz^{1/2}}/\qty{1.5}{pA/Hz^{1/2}} = \qty{667}{Ω}$. Với $2k_\mathrm{B}T_0 = \qty{8.01e-21}{J}$, $F_\mathrm{min} = 1 + \qty{1.5e-21}{W/Hz}/\qty{8.01e-21}{J} = 1{,}19$, và $10\log_{10}1{,}19 = 0{,}75$ dB.

(b) Ở $\qty{200}{Ω}$, $4k_\mathrm{B}T_0R_\mathrm{s} = \qty{3.20}{nV^2/Hz}$. Vi mạch cho $1{,}0^2 + 0{,}30^2 = 1{,}09$ theo cùng đơn vị, nên $F = 1 + 1{,}09/3{,}20 = 1{,}34$, tức 1,27 dB. Ở $\qty{5}{kΩ}$, nguồn cho $\qty{80.1}{nV^2/Hz}$, còn vi mạch cho $1{,}0 + 7{,}5^2 = 57{,}3$. Vậy $F = 1{,}72$, tức 2,34 dB.

(c) NE5534A có nhiễu hiệu điện thế $\qty{3.5}{nV/Hz^{1/2}}$, cao hơn nhiều so với $\qty{1.8}{nV/Hz^{1/2}}$ của nguồn. Vi mạch mới, với $\qty{1.0}{nV/Hz^{1/2}}$, tốt hơn 5,5 dB ở đó. Nó trả giá cho điều ấy bằng nhiễu dòng điện, và ở $\qty{5}{kΩ}$ nó là vi mạch kém hơn trong hai vi mạch: NE5534A có 0,80 dB ở đó.
:::

::: answer exr:nse-microphone
(a) $\qty{8.20}{nV/Hz^{1/2}}$ và $\qty{1.16}{\mu V}$ với OPA2134; $\qty{3.94}{nV/Hz^{1/2}}$ và $\qty{0.56}{\mu V}$ với NE5534A. (b) 13,2 dB và 6,8 dB. (c) $n = 6{,}6$; 0,70 dB.
:::

::: solution exr:nse-microphone
(a) Nguồn cho $\qty{1.62e-20}{J} \times \qty{200}{Ω} = \qty{3.24}{nV^2/Hz}$, tức $\qty{1.80}{nV/Hz^{1/2}}$. Với OPA2134, $64 + 3{,}24 = 67{,}2$, có căn là $\qty{8.20}{nV/Hz^{1/2}}$; nhiễu dòng điện của nó cho ít hơn một picôvôn. Trong $\qty{20}{kHz}$, đó là $\qty{8.20}{nV/Hz^{1/2}} \times 141 = \qty{1.16}{\mu V}$. Với NE5534A, $i_\mathrm{n}R_\mathrm{s} = \qty{0.08}{nV/Hz^{1/2}}$, và $12{,}25 + 0{,}01 + 3{,}24 = 15{,}5$ cho $\qty{3.94}{nV/Hz^{1/2}}$ và $\qty{0.56}{\mu V}$.

(b) Ở $T_0$, nguồn cho $\qty{3.20}{nV^2/Hz}$. Vậy $F = 1 + 64/3{,}20 = 21{,}0$ với OPA2134, tức 13,2 dB. Với NE5534A, $F = 1 + 12{,}26/3{,}20 = 4{,}83$, tức 6,8 dB.

(c) Nguồn tốt nhất là $R_\mathrm{opt} = \qty{8.75}{kΩ}$, nên $n^2 = 8750/200 = 43{,}75$ và $n = 6{,}6$. Biến áp nâng tín hiệu và nhiễu Johnson của nguồn lên cùng một hệ số, nên tỉ số tín hiệu trên nhiễu của nguồn giữ nguyên. Nhưng giờ bộ khuếch đại thấy nguồn tốt nhất của nó, và @eq:nse-ropt cho $F_\mathrm{min} = 1{,}175$, tức 0,70 dB. Một biến áp thật thêm một ít tổn hao và một ít nhiễu của riêng nó.
:::

::: answer exr:nse-friis
(a) 1,18 dB. (b) 8,0 dB. (c) 2,53 dB.
:::

::: solution exr:nse-friis
(a) Theo tỉ số, $F_1 = 10^{0{,}1} = 1{,}259$, $G_1 = 100$ và $F_2 = 10^{0{,}8} = 6{,}31$. Vậy $F = 1{,}259 + 5{,}31/100 = 1{,}312$, tức 1,18 dB.

(b) Giờ $F = 6{,}31 + 0{,}259/100 = 6{,}31$, tức 8,0 dB. Tầng ít nhiễu đến quá muộn để giúp được.

(c) $F = 1{,}259 + 5{,}31/10 = 1{,}79$, tức 2,53 dB. Tầng thứ nhất chỉ quyết định nhiễu của chuỗi nếu nó ít nhiễu và hệ số khuếch đại của nó lớn. Với 20 dB, máy thu thêm 0,18 dB; với 10 dB, nó thêm 1,5 dB.
:::

::: answer exr:nse-record-length
(a) $\qty{242}{s}$, khoảng 4 phút. (b) 0,70 %; $\qty{180}{s}$. (c) Xem lời giải.
:::

::: solution exr:nse-record-length
(a) Một bản ghi dài $T$ có $T/\qty{1}{s}$ đoạn. Giá trị trung bình theo dải tản mát cỡ $1/\sqrt{(T/\qty{1}{s}) \times 1032}$. Đặt giá trị ấy bằng 0,0020 thì được $T/\qty{1}{s} = 1/(0{,}0020^2 \times 1032) = 242$.

(b) $12{,}9\,\%/\sqrt{344} = 0{,}70$ %. Dải có một phần ba số khoảng tần số, nên bản ghi phải dài gấp ba lần, $\qty{180}{s}$.

(c) Dưới khoảng $\qty{100}{Hz}$, nhiễu $1/f$ của vi mạch nâng mức nền lên, và các vạch tiếng ù đứng sát nhau. Trên vài kilôhéc, điện dung ở đầu vào cắt nhiễu của các điện trở lớn: với $\qty{1}{MΩ}$, nhiễu giảm còn một nửa ở gần $\qty{9.4}{kHz}$. Một dải rộng hơn sẽ cần hiệu chỉnh cho từng điều ấy. Cả dải, chừng 20 000 khoảng tần số, sẽ giảm độ tản mát của một bản ghi còn khoảng một phần tư, gần 0,1 %. Nhưng lợi ích ấy chẳng để làm gì: phép hiệu chuẩn đã cho 3,5 % trên $k_\mathrm{B}$, lớn hơn nhiều so với 0,40 % của một bản ghi.
:::

::: answer exr:nse-capacitance
(a) $f_\mathrm{c} = \qty{10.6}{kHz}$; giá trị trung bình là 0,990. (b) $f_\mathrm{c} = \qty{1.06}{kHz}$; giá trị trung bình là 0,552. (c) Khoảng 0,4 % với $\qty{1}{MΩ}$; từ thấp 15 % tới cao 17 % với $\qty{10}{MΩ}$.
:::

::: solution exr:nse-capacitance
(a) Giá trị trung bình là $\int_{f_1}^{f_2}\mathrm{d}f/(1 + f^2/f_\mathrm{c}^2)$ chia cho $f_2 - f_1$. Với $x = f/f_\mathrm{c}$, tích phân là $f_\mathrm{c}\int\mathrm{d}x/(1 + x^2) = f_\mathrm{c}\arctan x$ giữa hai cận của nó. Với $\qty{1}{MΩ}$ và $\qty{15}{pF}$, $f_\mathrm{c} = 1/(2\pi RC) = \qty{10.6}{kHz}$. Khi đó $\arctan 0{,}1508 - \arctan 0{,}0377 = 0{,}1120$, và giá trị trung bình là $0{,}1120 \times 10\,610/1200 = 0{,}990$.

(b) Giờ $f_\mathrm{c} = \qty{1.06}{kHz}$, và dải nằm vắt qua tần số gãy. Giá trị trung bình là $(\arctan 1{,}508 - \arctan 0{,}377) \times 1061/1200 = 0{,}552$.

(c) Mỗi giá trị của $k_\mathrm{B}$ là phần dư chia cho giá trị trung bình. Với $\qty{1}{MΩ}$, $\qty{12}{pF}$ cho 0,994 và $\qty{18}{pF}$ cho 0,986, nên $k_\mathrm{B}$ dịch đi khoảng 0,4 % theo mỗi chiều. Với $\qty{10}{MΩ}$, các giá trị trung bình là 0,647 và 0,472. Vậy $k_\mathrm{B}$ sẽ thấp 15 % hoặc cao 17 %. Một điện trở $\qty{10}{MΩ}$ sẽ cần biết điện dung chính xác hơn nhiều so với mức bài thực hành có thể biết.
:::

::: answer exr:nse-hidden-errors
(a) $\qty{1.374e-23}{J/K}$, rồi 1,373 và 1,377 theo cùng đơn vị. (b) Thấp hơn giá trị chính xác 0,25 %; có.
:::

::: solution exr:nse-hidden-errors
(a) Một đồng hồ đọc cao 0,6 % làm $K$ lớn quá 0,6 %. Mỗi mật độ tỉ lệ với $K^2$, nên nó ra cao 1,2 %, và $k_\mathrm{B}$ cũng vậy: $1{,}391/1{,}012 = 1{,}374$. Nhiệt độ thật là $\qty{294.45}{K}$, và $k_\mathrm{B}$ là độ dốc chia cho $4T$. Điều đó bớt đi 0,1 %, còn 1,373. Điện dung $\qty{17}{pF}$ nâng độ dốc lên 0,3 %, thành 1,377, tất cả tính bằng đơn vị $10^{-23}\ \mathrm{J/K}$.

(b) Giá trị chính xác là $\qty{1.3806e-23}{J/K}$, nên còn lại 0,25 %. Mức ấy nằm trong độ tản mát của độ dốc. Sai số lớn nhất trong ba sai số là của đồng hồ, như danh sách sai số của bài thực hành đã dự đoán.
:::

::: answer exr:nse-shot-load
(a) Xem lời giải. (b) $\qty{500}{\mu A}$, gấp 1,8 lần, $\qty{4.0}{MHz}$; $\qty{50}{\mu A}$, gấp 18 lần, $\qty{400}{kHz}$; $\qty{0.50}{\mu A}$, gấp 1800 lần, $\qty{4.0}{kHz}$. (c) Xem lời giải.
:::

::: solution exr:nse-shot-load
(a) Nhiễu bắn thêm $2eIR_\mathrm{L}^2 = 2eVR_\mathrm{L}$ vào mật độ ở đầu vào, còn nhiễu Johnson là $4k_\mathrm{B}TR_\mathrm{L}$. Tỉ số của chúng là $eV/(2k_\mathrm{B}T)$, trong đó không có $R_\mathrm{L}$. Ở $\qty{0.50}{V}$, tỉ số ấy bằng 9,9.

(b) Nhiễu bắn là $2eVR_\mathrm{L}$, với $2eV = \qty{1.60e-19}{J}$. Với $\qty{1}{kΩ}$, đó là $\qty{160}{nV^2/Hz}$, gấp 1,8 lần mức nền, ở dòng điện $\qty{500}{\mu A}$. Với $\qty{10}{kΩ}$, đó là $\qty{1600}{nV^2/Hz}$, gấp 18 lần mức nền, ở $\qty{50}{\mu A}$. Với $\qty{1}{MΩ}$, nó gấp 1800 lần mức nền, ở $\qty{0.50}{\mu A}$. Tần số gãy $1/(2\pi R_\mathrm{L} \times \qty{40}{pF})$ là $\qty{4.0}{MHz}$, $\qty{400}{kHz}$ và $\qty{4.0}{kHz}$.

(c) Với $\qty{1}{kΩ}$, nhiễu bắn đứng trên mức nền chưa tới gấp đôi, nên độ tản mát của mức nền đi vào độ dốc. Đèn LED cũng sẽ cần cho ánh sáng gấp mười lần. Với $\qty{1}{MΩ}$, tần số gãy $\qty{4.0}{kHz}$ nằm sát dải: giá trị trung bình của $|H|^2$ là 0,94, và một điện dung biết tới $\pm\qty{5}{pF}$ làm độ dốc dịch đi khoảng 1,6 %. Với $\qty{10}{kΩ}$, nhiễu bắn nằm cao hẳn trên mức nền, và tần số gãy nằm xa phía trên dải.
:::

::: answer exr:nse-ek-ratio
(a) Xem lời giải. (b) $\qty{1.168e4}{K/V}$. (c) Cả hai đều làm nó thấp: 0,5 % do đồng hồ, 0,34 % do nhiệt kế.
:::

::: solution exr:nse-ek-ratio
(a) Card ghi $\bar{S}/K^2$, với $\bar{S} = S_0 + 4k_\mathrm{B}TR_\mathrm{L} + 2eR_\mathrm{L}V$. Độ dốc theo $V$ là $2eR_\mathrm{L}/K^2$, và lần đo tối trừ đi mức nền là $4k_\mathrm{B}TR_\mathrm{L}/K^2$. Trong tỉ số của chúng, $e/(2k_\mathrm{B}T)$, cả $K^2$ lẫn $R_\mathrm{L}$ đều triệt tiêu. Mức nền $S_0$ lấy từ một bản ghi với cùng một chế độ đặt của card.

(b) $e/k_\mathrm{B} = 2T \times (\mathrm{d}\bar{S}/\mathrm{d}V)/S_\mathrm{J} = 2 \times \qty{294.15}{K} \times \qty{3.247e-15}{V/Hz}/\qty{1.636e-16}{V^2/Hz} = \qty{1.168e4}{K/V}$.

(c) Một đồng hồ đọc cao 0,5 % kéo giãn mỗi $V$, nên độ dốc theo $V$ ra thấp 0,5 %, và $e/k_\mathrm{B}$ cũng vậy. Một nhiệt kế đọc thấp $\qty{1}{K}$ làm $T$ thấp quá $1/294$, nên $e/k_\mathrm{B}$ ra thấp 0,34 %.
:::
