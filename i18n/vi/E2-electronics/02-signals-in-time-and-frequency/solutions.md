---
title: Lời giải
source: content/E2-electronics/02-signals-in-time-and-frequency/solutions.md
source_hash: "da788311"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sig-ready
1. $X_C = 1/(2\pi \times 1590 \times 10^{-8}) = \qty{10.0}{kΩ}$, và $X_L = 2\pi \times 5030 \times 0{,}010 = \qty{316}{Ω}$.
2. $X_L = 2\pi \times 1590 \times 0{,}010 = \qty{99.9}{Ω}$, nên $\lvert Z\rvert = \sqrt{100^2 + 99{,}9^2} = \qty{141}{Ω}$, với góc $\arctan(99{,}9/100) = 45{,}0^\circ$.
3. $RC = 10^4 \times 10^{-8} = \qty{100}{\mu s}$. Sau một hằng số thời gian, tụ điện có $5{,}0 \times (1 - \mathrm{e}^{-1}) = \qty{3.16}{V}$.
4. $1{,}0/\sqrt{2} = \qty{0.707}{V}$.
5. $3$, $0{,}301$, $-0{,}301$ và $0{,}0316$.
:::

::: answer chk:sig-signals
1. Biên độ là $220\sqrt{2} = \qty{311}{V}$ và giá trị đỉnh-đỉnh là $\qty{622}{V}$. Chu kì là $1/50 = \qty{20}{ms}$, và $\omega = 2\pi \times 50 = \qty{314}{rad/s}$.
2. Độ trễ bằng $0{,}1$ chu kì $\qty{0.5}{ms}$, nên độ lệch pha là $-0{,}1 \times 360^\circ = -36^\circ$. Ở $\qty{20}{kHz}$, độ trễ đúng bằng một chu kì, $-360^\circ$, và hàm sin trông y như không hề bị trễ.
3. Giá trị trung bình là $\qty{1.0}{V}$. Phần biến thiên là một sóng vuông biên độ $\qty{1.0}{V}$, gồm các hàm sin ở $\qty{500}{Hz}$, $\qty{1500}{Hz}$ và $\qty{2500}{Hz}$ với biên độ $4/\pi = \qty{1.27}{V}$, $4/(3\pi) = \qty{0.424}{V}$ và $4/(5\pi) = \qty{0.255}{V}$.
4. Trung bình bình phương là $1{,}0^2 + 1{,}0^2/2 = \qty{1.5}{V^2}$, nên giá trị hiệu dụng là $\qty{1.22}{V}$.
:::

::: answer chk:sig-response
1. $f_\mathrm{c} = 1/(2\pi \times 4700 \times 22 \times 10^{-9}) = \qty{1.54}{kHz}$.
2. Bộ lọc thông thấp ở $x = 2$: $1/\sqrt{5} = 0{,}447$ và $-\arctan 2 = -63{,}4^\circ$. Bộ lọc thông cao ở $x = 0{,}5$: $0{,}5/\sqrt{1{,}25} = 0{,}447$ và $90^\circ - 26{,}6^\circ = +63{,}4^\circ$.
3. Tại tần số gãy, mỗi linh kiện nhận $1/\sqrt{2}$ tín hiệu vào, nên máy hiện sóng cho thấy biên độ $\qty{0.707}{V}$ trên mỗi linh kiện, và một đồng hồ ở thang điện áp xoay chiều chỉ $\qty{0.500}{V}$ hiệu dụng trên mỗi linh kiện, còn ở đầu vào là $\qty{0.707}{V}$ hiệu dụng. Hai hiệu điện thế lệch pha nhau $90^\circ$, nên các phasor của chúng cộng như hai cạnh góc vuông của một tam giác vuông, $\sqrt{0{,}707^2 + 0{,}707^2} = 1{,}0$, chứ không cộng như hai con số.
4. Trễ một hằng số thời gian, $RC = 1/(2\pi \times 1000) = \qty{159}{\mu s}$.
:::

::: answer chk:sig-bode
1. $20\log_{10}5 = 14{,}0$ dB, $20\log_{10}0{,}2 = -14{,}0$ dB, và $20\log_{10}3000 = 69{,}5$ dB. $-12$ dB là tỉ số $10^{-0{,}6} = 0{,}251$, khoảng một phần tư: hai lần hệ số 2, mỗi lần $6$ dB.
2. Cả chuỗi có $+57$ dB, tức hệ số $10^{57/20} = 708$, nên tín hiệu ra là $\qty{3.54}{V}$ hiệu dụng.
3. Đường phác cho $-20\log_{10}30 = -29{,}5$ dB. Hệ số khuếch đại thật là $-10\log_{10}901 = -29{,}55$ dB, tỉ số $0{,}0333$: cao hơn tần số gãy một đêcac rưỡi, đường phác chỉ lệch $0{,}005$ dB.
4. $12800/50 = 256$, tức là $\log_{10}256 = 2{,}41$ đêcac và, vì $256 = 2^8$, đúng 8 quãng tám.
:::

::: answer chk:sig-second-order
1. $f_0 = 1/(2\pi\sqrt{10^{-3} \times 10^{-8}}) = \qty{50.3}{kHz}$. $Q = \omega_0L/R = \qty{316}{Ω}/\qty{50}{Ω} = 6{,}32$, và $\Delta f = R/(2\pi L) = \qty{7.96}{kHz}$.
2. Tại $f_0$, hệ số khuếch đại là $Q = 6{,}32$, tức $+16{,}0$ dB. Ở xa phía trên, nó giảm $40$ dB mỗi đêcac.
3. $R = 2\sqrt{L/C} = 2\sqrt{10^5}\,\unit{Ω} = \qty{632}{Ω}$, với $Q = 0{,}5$.
4. Chu kì $\qty{0.10}{ms}$ cho $f_0 \approx \qty{10}{kHz}$. Dao động giảm còn vài phần trăm sau khoảng $Q$ chu kì, nên $Q \approx 10$.
:::

::: answer chk:sig-time-frequency
1. Tần số gãy phía trên là $\qty{20}{kHz}$, nên $t_\mathrm{r} \approx 0{,}35/\qty{20}{kHz} = \qty{17.5}{\mu s}$. Tần số gãy phía dưới không ảnh hưởng gì đến sườn.
2. $f_\mathrm{c} \approx 0{,}35/\qty{2.0}{\mu s} = \qty{175}{kHz}$.
3. Nửa chu kì là $\qty{0.25}{ms} = RC$, nên $a = \mathrm{e}^{-1} = 0{,}368$, và theo @eq:sig-square-levels, tín hiệu ra dao động giữa $1/1{,}368 = \qty{0.731}{V}$ và $0{,}368/1{,}368 = \qty{0.269}{V}$.
4. Theo @eq:sig-tilt, $\pi f_\mathrm{L}/\qty{50}{Hz} < 0{,}02$, nên $f_\mathrm{L} < \qty{0.318}{Hz}$.
:::

::: answer chk:sig-lumped
1. $\ell < v/(10f)$ cho $f < v/(10\ell) = \qty{2.0e8}{m/s}/\qty{10}{m} = \qty{20}{MHz}$.
2. Không, nhưng rất sát giới hạn. Độ trễ trên $\qty{30}{cm}$ là $\qty{1.5}{ns}$, lớn hơn $t_\mathrm{r}/3{,}5 = \qty{1.43}{ns}$; tương tự, $0{,}35/\qty{5}{ns} = \qty{70}{MHz}$ có $\lambda/10 = \qty{0.286}{m}$, ngắn hơn sợi cáp một chút. Sợi cáp nằm ngay ranh giới, và các sườn của nó sẽ có những gợn sóng nhỏ.
3. $Z_0 = \sqrt{L'/C'} = \sqrt{2500}\,\unit{Ω} = \qty{50}{Ω}$, và $v = 1/\sqrt{L'C'} = \qty{2.0e8}{m/s}$.
4. Vòng mạch có $\qty{20}{m}$ dây đồng, nên $R = 1{,}68 \times 10^{-8} \times 20/(1{,}5 \times 10^{-6}) = \qty{0.224}{Ω}$. Loa nhận $4/4{,}224 = 0{,}947$ hiệu điện thế, tức mất $0{,}47$ dB.
:::

::: answer chk:sig-sound-card
1. $f_\mathrm{L} = 1/(2\pi \times 47000 \times 2{,}2 \times 10^{-6}) = \qty{1.54}{Hz}$, và theo @eq:sig-tilt, độ sụt là $\pi \times 1{,}54/50 = 0{,}097$ của biên độ, khoảng 10 %.
2. Đến một nửa tần số lấy mẫu, $\qty{22.05}{kHz}$, như Chương 9 sẽ chỉ ra.
3. Biên độ có thể lên đến $\qty{0.90}{V}$, nên giá trị hiệu dụng là $0{,}90/\sqrt{2} = \qty{0.636}{V}$.
4. Mỗi đầu vào của card có một đầu là đất của nó, và đầu này được nối với đất của đầu ra. Trong bộ lọc thông dải, không đầu nào của cuộn cảm ở mức đất: cuộn cảm nằm giữa nguồn và tụ điện. Một kênh mắc qua cuộn cảm sẽ nối một đầu của nó xuống đất và làm ngắn mạch một phần của mạch.
:::

## Bài tập

::: answer exr:sig-rms-sum
(a) $\qty{2.92}{V}$. (b) $\qty{0.791}{V}$. (c) Với hai tần số khác nhau, các số hạng chéo có trung bình bằng không; với cùng một tần số thì các phasor cộng lại, được $\qty{1.06}{V}$ khi cùng pha và $\qty{0.354}{V}$ khi ngược pha.
:::

::: solution exr:sig-rms-sum
(a) Trung bình bình phương là $2{,}0^2 + 3{,}0^2/2 = \qty{8.5}{V^2}$, nên giá trị hiệu dụng là $\qty{2.92}{V}$.

(b) $1{,}0^2/2 + 0{,}50^2/2 = \qty{0.625}{V^2}$, nên giá trị hiệu dụng là $\qty{0.791}{V}$.

(c) Bình phương của tổng có một số hạng chéo, bằng hai lần tích của hai hàm sin. Trong một thời gian dài, tích của hai hàm sin khác tần số dương cũng nhiều như âm, và trung bình của nó bằng không; tích của một hàm sin với một hiệu điện thế không đổi cũng vậy. Với hai hàm sin cùng tần số, số hạng chéo không triệt tiêu: khi cùng pha, biên độ của chúng cộng lại, $\qty{1.5}{V}$, với giá trị hiệu dụng $\qty{1.06}{V}$; khi ngược pha, chúng cho $\qty{0.50}{V}$, với $\qty{0.354}{V}$. Khi đó ta cộng các phasor, chứ không cộng các bình phương.
:::

::: answer exr:sig-delay
(a) $\qty{25.3}{ns}$. (b) $910^\circ$ ở $\qty{100}{MHz}$, $0{,}18^\circ$ ở $\qty{20}{kHz}$. (c) Cáp loa.
:::

::: solution exr:sig-delay
(a) $t = 5{,}0/(0{,}66 \times 2{,}998 \times 10^8) = \qty{25.3}{ns}$.

(b) Ở $\qty{100}{MHz}$: $360^\circ \times 10^8 \times 25{,}27 \times 10^{-9} = 910^\circ$, khoảng hai vòng rưỡi. Ở $\qty{20}{kHz}$: $360^\circ \times 2 \times 10^4 \times 25{,}27 \times 10^{-9} = 0{,}18^\circ$.

(c) Cáp loa. Độ lệch pha $0{,}18^\circ$ nhỏ hơn rất nhiều so với bất cứ điều gì tai nghe được hay máy đo được: hai đầu cáp biến đổi cùng nhau, và sợi cáp là hai dây dẫn có một chút điện trở. Dọc theo cáp ăng-ten, pha quay hơn hai vòng, và hiệu điện thế ở một đầu hầu như không cho biết gì về hiệu điện thế ở đầu kia tại cùng thời điểm.
:::

::: answer exr:sig-triangle
(a) $A^2/3$. (b) $0{,}9855$ của nó, so với $0{,}811$ của sóng vuông.
:::

::: solution exr:sig-triangle
(a) Trong một phần tư chu kì, sóng đi theo một đường thẳng từ $0$ đến $A$, $v = As$ với $s$ từ 0 đến 1, và các phần tư khác lặp lại điều đó với dấu thay đổi. Trung bình của $v^2$ là $A^2\int_0^1 s^2\,\mathrm{d}s = A^2/3$.

(b) Thành phần cơ bản có biên độ $8A/\pi^2$ và trung bình bình phương $(8A/\pi^2)^2/2 = 32A^2/\pi^4$. Phần của nó là $96/\pi^4 = 0{,}9855$, so với $0{,}811$ của sóng vuông. Sóng tam giác không có bước nhảy, chỉ có các góc gãy, nên các hoạ âm của nó giảm như $1/n^2$ và mang rất ít: bản thân nó đã gần với hàm sin. Mọi số hạng cộng lại cho $(32A^2/\pi^4) \times \pi^4/96 = A^2/3$.
:::

::: answer exr:sig-corner-design
(a) $\qty{4681}{Ω}$. (b) $\qty{4.7}{kΩ}$, với $f_\mathrm{c} = \qty{3386}{Hz}$. (c) $0{,}321$, tức $-9{,}9$ dB.
:::

::: solution exr:sig-corner-design
(a) $R = 1/(2\pi \times 3400 \times 10^{-8}) = \qty{4681}{Ω}$.

(b) $\qty{4.7}{kΩ}$, với $f_\mathrm{c} = 1/(2\pi \times 4700 \times 10^{-8}) = \qty{3386}{Hz}$.

(c) $x = 10000/3386 = 2{,}953$, nên hệ số khuếch đại là $1/\sqrt{1 + 8{,}72} = 0{,}321$, tức $-9{,}9$ dB.
:::

::: answer exr:sig-coupling
(a) Không quá $\qty{6.99}{Hz}$. (b) $\qty{2.28}{\mu F}$. (c) Không dùng $\qty{2.2}{\mu F}$ ($-0{,}53$ dB ở $\qty{20}{Hz}$); dùng $\qty{4.7}{\mu F}$ ($-0{,}12$ dB).
:::

::: solution exr:sig-coupling
(a) $-0{,}5$ dB là tỉ số $10^{-0{,}025} = 0{,}9441$. Hệ số khuếch đại của bộ lọc thông cao, $x/\sqrt{1 + x^2}$, đạt giá trị này khi $x^2 = 0{,}8913/0{,}1087 = 8{,}20$, $x = 2{,}86$. Vậy tần số gãy phải không quá $20/2{,}86 = \qty{6.99}{Hz}$.

(b) $C = 1/(2\pi \times 10^4 \times 6{,}99) = \qty{2.28}{\mu F}$.

(c) Tụ $\qty{2.2}{\mu F}$ hơi nhỏ một chút: tần số gãy của nó là $\qty{7.23}{Hz}$, ở $\qty{20}{Hz}$ thì $x = 20/7{,}234 = 2{,}765$, và hệ số khuếch đại là $0{,}940$, tức $-0{,}53$ dB. Hãy chọn $\qty{4.7}{\mu F}$: tần số gãy là $\qty{3.39}{Hz}$ và mức suy giảm ở $\qty{20}{Hz}$ là $0{,}12$ dB. Tụ hoá cũng chỉ được chế tạo với sai số khoảng $\pm20$ %, thêm một lí do để chừa lại một khoảng dự phòng.
:::

::: answer exr:sig-loaded-filter
(a) $H = 1/(2 + \mathrm{i}\omega RC)$. (b) $0{,}5$, tức $-6{,}02$ dB. (c) $\qty{3.18}{kHz}$. (d) $V_\mathrm{Th} = V_\mathrm{in}/2$ và $R_\mathrm{Th} = \qty{5}{kΩ}$.
:::

::: solution exr:sig-loaded-filter
(a) Tụ điện và tải mắc song song có $Z_\mathrm{p} = R/(1 + \mathrm{i}\omega RC)$. Mạch chia điện áp cho
$$ H = \frac{Z_\mathrm{p}}{R + Z_\mathrm{p}} = \frac{1}{(1 + \mathrm{i}\omega RC) + 1} = \frac{1}{2 + \mathrm{i}\omega RC} . $$

(b) Ở tần số thấp $H = 0{,}5$, tức $-6{,}02$ dB.

(c) Hệ số khuếch đại bằng $0{,}5/\sqrt{2}$ khi $\omega RC = 2$, nên tần số gãy là $2/(2\pi RC) = \qty{3.18}{kHz}$, gấp đôi tần số gãy khi không có tải.

(d) Nguồn và hai điện trở tạo thành một mạch chia điện áp với $V_\mathrm{Th} = V_\mathrm{in}/2$ và $R_\mathrm{Th} = R/2 = \qty{5}{kΩ}$, và nguồn này cấp điện cho tụ. Tín hiệu ra chỉ còn một nửa, và tần số gãy $1/(2\pi R_\mathrm{Th}C)$ cao gấp đôi.
:::

::: answer exr:sig-db-chain
(a) $40$ dB, nên tín hiệu ra là $\qty{1.0}{mV}$ hiệu dụng. (b) $60$ dB. (c) $40$ dB.
:::

::: solution exr:sig-db-chain
(a) $20 - 6 + 26 = 40$ dB, tỉ số $100$, nên tín hiệu ra là $\qty{1.0}{mV}$ hiệu dụng.

(b) Tín hiệu phải tăng thêm $1000$ lần nữa, tức $60$ dB.

(c) Công suất tăng theo bình phương hiệu điện thế, tức $100^2 = 10^4$ lần, bằng $40$ dB theo dạng công suất $10\log_{10}10^4$: cùng một số đêxiben.
:::

::: answer exr:sig-rlc-design
(a) $\qty{2.53}{\mu F}$. (b) $\qty{12.6}{Ω}$ và $\qty{200}{Hz}$. (c) $\qty{8.6}{Ω}$; hệ số khuếch đại ở đỉnh là $0{,}68$, tức $-3{,}3$ dB.
:::

::: solution exr:sig-rlc-design
(a) $C = 1/(\omega_0^2L) = 1/((2\pi \times 1000)^2 \times 0{,}010) = \qty{2.53}{\mu F}$.

(b) $R = \omega_0L/Q = \qty{62.8}{Ω}/5 = \qty{12.6}{Ω}$, và $\Delta f = f_0/Q = \qty{200}{Hz}$.

(c) Cả vòng mạch phải có tổng cộng $\qty{12.6}{Ω}$, nên điện trở cần mắc là $\qty{8.6}{Ω}$ (một điện trở chuẩn $\qty{8.2}{Ω}$ cho $Q = 5{,}2$). Tại tần số trung tâm, dòng điện là $V_\mathrm{in}/\qty{12.6}{Ω}$, và chỉ phần hiệu điện thế trên điện trở là tín hiệu ra: hệ số khuếch đại ở đỉnh là $8{,}6/12{,}6 = 0{,}68$, tức $-3{,}3$ dB, chứ không phải 1. Dạng đường cong và độ rộng vẫn như ở câu (b).
:::

::: answer exr:sig-ringing
(a) $f_0 = \qty{5033}{Hz}$, $Q = 15{,}8$. (b) $+24{,}0$ dB. (c) $\qty{1.91}{V}$; khoảng $\qty{3}{ms}$.
:::

::: solution exr:sig-ringing
(a) $f_0 = \qty{5033}{Hz}$ như ở @ex:sig-bandpass, và $Q = \qty{316.2}{Ω}/\qty{20}{Ω} = 15{,}8$.

(b) Theo @eq:sig-peak, đỉnh là $15{,}8/\sqrt{1 - 0{,}001} = 15{,}8$, tức $+24{,}0$ dB, gần như ngay tại $f_0$.

(c) $\gamma = R/(2L) = \qty{1000}{s^{-1}}$ và $\omega_\mathrm{d} = \qty{31607}{rad/s}$, nên độ vọt lố là $\mathrm{e}^{-\pi \times 1000/31607} = \mathrm{e}^{-0{,}0994} = 0{,}905$, và đỉnh đầu tiên là $\qty{1.91}{V}$. Dao động giảm còn khoảng 4 % sau $Q \approx 16$ chu kì, khoảng $\qty{3}{ms}$. Một cuộn cảm không có điện trở mắc thêm làm thành một bộ lọc thông thấp kém: nó dao động, và khuếch đại dải tần gần $f_0$ lên mười sáu lần.
:::

::: answer exr:sig-scope-rise
(a) $\qty{17.5}{ns}$. (b) $\qty{20.2}{ns}$. (c) Ít nhất $\qty{109}{MHz}$.
:::

::: solution exr:sig-scope-rise
(a) $t_\mathrm{r} = 0{,}35/\qty{20}{MHz} = \qty{17.5}{ns}$.

(b) Các bình phương cộng lại: $\sqrt{10^2 + 17{,}5^2}\ \mathrm{ns} = \qty{20.2}{ns}$. Màn hình cho thấy thời gian tăng gấp đôi thời gian tăng thật, và phần lớn cái nó cho thấy là của chính máy hiện sóng.

(c) $\sqrt{1 + (t_\mathrm{s}/\qty{10}{ns})^2} \le 1{,}05$ cho $t_\mathrm{s} \le 0{,}320 \times \qty{10}{ns} = \qty{3.20}{ns}$, nên bề rộng dải thông phải ít nhất là $0{,}35/\qty{3.20}{ns} = \qty{109}{MHz}$. Từ đó có quy tắc kinh nghiệm: máy hiện sóng nên nhanh hơn sườn cần đo chừng ba lần.
:::

::: answer exr:sig-square-design
(a) $RC \le \qty{109}{\mu s}$ và $f_\mathrm{c} \ge \qty{1.46}{kHz}$. (b) $\qty{239}{\mu s}$. (c) $1{,}46$ lần.
:::

::: solution exr:sig-square-design
(a) Tín hiệu ra đạt đến $V_\text{max} = 1/(1 + a)$, và $V_\text{max} \ge 0{,}99$ đòi hỏi $a \le 0{,}0101$. Vậy $T/(2RC) = \pi f_\mathrm{c}/f \ge -\ln 0{,}0101 = 4{,}60$. Với $T/2 = \qty{0.50}{ms}$, điều này cho $RC \le \qty{109}{\mu s}$ và $f_\mathrm{c} \ge 4{,}60 \times \qty{1.0}{kHz}/\pi = \qty{1.46}{kHz}$. Mức thấp nhất là $a/(1 + a) \le 0{,}01$, với cùng con số đó.

(b) $t_\mathrm{r} = RC\ln 9 = 2{,}20 \times \qty{109}{\mu s} = \qty{239}{\mu s}$, khoảng một nửa của nửa chu kì.

(c) Tần số gãy chỉ bằng $1{,}46$ lần tần số của sóng: hoạ âm bậc ba nằm phía trên nó và bị cắt còn $0{,}44$ độ lớn ban đầu. Vậy mà mỗi đỉnh vẫn đạt 99 % của bước nhảy. Sóng không còn vuông ở các sườn, vốn kéo dài một phần tư mili giây, nhưng nó vẫn đạt đến các mức của mình. Một sóng phải giữ vuông đến đâu là tuỳ vào điều ta đòi hỏi ở nó, và một bộ lọc chỉ giữ lại thành phần cơ bản cùng một hoạ âm bậc ba đã yếu đi là đủ cho một tín hiệu số chỉ được đọc ở giữa mỗi bit.
:::

::: answer exr:sig-card-square
(a) $1{,}26$ của biên độ. (b) $\qty{1.09}{V}$ ở đầu và $\qty{0.31}{V}$ ở cuối. (c) Có, trong khoảng $\qty{1.7}{ms}$ ở đầu mỗi đoạn đỉnh. (d) $\qty{251}{Hz}$.
:::

::: solution exr:sig-card-square
(a) $\pi f_\mathrm{L}/f = \pi \times 8/20 = 1{,}26$: một độ sụt lớn hơn cả biên độ, điều không thể xảy ra. Công thức giả thiết rằng trong mỗi nửa chu kì tín hiệu ra chỉ giảm đi một chút, $f_\mathrm{L} \ll f$, còn ở đây nó giảm xuống chưa đến một phần ba.

(b) Hằng số thời gian là $RC = 1/(2\pi \times \qty{8.0}{Hz}) = \qty{19.9}{ms}$, và trong nửa chu kì $\qty{25}{ms}$ tín hiệu ra giảm theo thừa số $a = \mathrm{e}^{-\pi f_\mathrm{L}/f} = \mathrm{e}^{-1{,}257} = 0{,}285$. Nếu một đoạn đỉnh bắt đầu ở $V_1$, nó kết thúc ở $aV_1$; sườn kéo nó xuống $\qty{1.40}{V}$, đến $aV_1 - \qty{1.40}{V}$, và do tính đối xứng, giá trị đó bằng $-V_1$. Vậy $V_1 = \qty{1.40}{V}/(1 + a) = \qty{1.09}{V}$, và đoạn đỉnh kết thúc ở $\qty{0.31}{V}$.

(c) Mỗi đoạn đỉnh bắt đầu ở $\qty{1.09}{V}$, cao hơn toàn thang $\qty{1.0}{V}$, nên nó bị xén đỉnh cho đến khi giảm xuống $\qty{1.0}{V}$, sau $RC\ln 1{,}09 = \qty{1.7}{ms}$. Sóng ở giắc cắm không bao giờ vượt quá $\qty{0.70}{V}$: chính bộ lọc thông cao đã làm nó lớn hơn, khi dịch mỗi đoạn đỉnh đi sao cho giá trị trung bình bằng không. Đây là thêm một bước của việc làm thử bài thực hành trong đầu: một sóng vuông tần số thấp cần chừa khoảng trống dưới toàn thang nhiều hơn một hàm sin cùng biên độ.

(d) $\pi \times 8/f \le 0{,}10$ cho $f \ge \qty{251}{Hz}$. Ở đó, mức giảm trong mỗi nửa chu kì là nhỏ, và công thức đúng: độ sụt chính xác, $2(1 - a)/(1 + a)$, bằng $0{,}0999$.
:::

::: answer exr:sig-guitar-cable
(a) Có, với khoảng dư chừng 170 lần. (b) $\qty{5.3}{kHz}$; tiếng đàn đục hơn. (c) $\qty{159}{kHz}$.
:::

::: solution exr:sig-guitar-cable
(a) Ở $\qty{20}{kHz}$, $\lambda = \qty{2.0e8}{m/s}/\qty{2.0e4}{Hz} = \qty{10}{km}$, và $\lambda/10 = \qty{1}{km}$, khoảng 170 lần chiều dài sợi cáp.

(b) Sợi cáp là một điện dung $C = 6{,}0 \times \qty{100}{pF} = \qty{600}{pF}$ mắc qua đầu vào của bộ khuếch đại, và cùng với bộ thu âm nó tạo thành một bộ lọc thông thấp RC với $f_\mathrm{c} = 1/(2\pi \times 50000 \times 6{,}0 \times 10^{-10}) = \qty{5.3}{kHz}$. Các hoạ âm phía trên tần số đó bị cắt, và đàn nghe đục hơn khi dùng cáp dài so với khi dùng cáp ngắn, dù sợi cáp vẫn là thông số tập trung và điện trở của nó rất nhỏ.

(c) $C = \qty{5.0}{nF}$ và $f_\mathrm{c} = 1/(2\pi \times 200 \times 5{,}0 \times 10^{-9}) = \qty{159}{kHz}$, cao hơn hẳn dải âm thanh. Điện dung của một sợi cáp đáng kể đến đâu là tỉ lệ với điện trở của nguồn nạp điện cho nó: với $\qty{50}{kΩ}$, $\qty{600}{pF}$ đã đáng kể trong dải âm thanh, còn với $\qty{200}{Ω}$, $\qty{5}{nF}$ vẫn không đáng kể.
:::

::: answer exr:sig-twin-lead
(a) $Z_0 = \qty{301}{Ω}$, $v = \qty{2.46e8}{m/s} = 0{,}82c$. (b) $\qty{0.25}{m}$. (c) $438^\circ$.
:::

::: solution exr:sig-twin-lead
(a) $Z_0 = \sqrt{L'/C'} = \sqrt{1{,}22 \times 10^{-6}/1{,}35 \times 10^{-11}}\,\unit{Ω} = \qty{301}{Ω}$, đúng con số "$\qty{300}{Ω}$" in trên dây. $v = 1/\sqrt{L'C'} = 1/\sqrt{1{,}647 \times 10^{-17}}\,\unit{m/s} = \qty{2.46e8}{m/s}$, tức $0{,}82c$.

(b) $\lambda = v/f = \qty{2.46}{m}$, nên $\ell < \lambda/10 = \qty{0.25}{m}$.

(c) Đoạn dây $\qty{3.0}{m}$ chứa $3{,}0/2{,}46 = 1{,}22$ bước sóng, nên độ trễ pha là $1{,}22 \times 360^\circ = 438^\circ$. Dây nối từ ăng-ten trên mái nhà là một đường đi cho sóng, chứ không phải một cặp nút.
:::

::: answer exr:sig-lab-loading
(a) $-0{,}42$ dB và $\qty{1.67}{kHz}$. (b) Ít nhất $\qty{86}{kΩ}$. (c) $-15{,}6$ dB và $\qty{9.5}{kHz}$.
:::

::: solution exr:sig-lab-loading
(a) Ở tần số thấp, $H = 1/(1 + 1/20) = 0{,}952$, tức $-0{,}42$ dB. Độ lớn của $H$ bằng $1/\sqrt2$ giá trị này khi $\omega RC = 1 + R/R_\mathrm{in} = 1{,}05$, tức tại $f = 1{,}05/(2\pi \times \qty{100}{\mu s}) = \qty{1.67}{kHz}$.

(b) $20\log_{10}(1 + R/R_\mathrm{in}) < 0{,}1$ đòi hỏi $R/R_\mathrm{in} < 10^{0{,}005} - 1 = 0{,}0116$, nên $R_\mathrm{in} > \qty{86}{kΩ}$. Card âm thanh không có điện trở vào lớn như vậy, và đó là lí do bài thực hành đưa tải vào mô hình của mình.

(c) Bây giờ $R/R_\mathrm{in} = 5$, nên hệ số khuếch đại ở tần số thấp là $1/6 = 0{,}167$, tức $-15{,}6$ dB, và tần số gãy nằm ở $\omega RC = 6$, cao gấp sáu lần, $\qty{9.5}{kHz}$. Card ghi lại một bộ lọc khác hẳn. Điện trở của một bộ lọc mà card âm thanh đọc phải nhỏ so với $\qty{20}{kΩ}$, và tụ điện phải lớn tương ứng; vì thế bài thực hành dùng $\qty{1.0}{kΩ}$ và $\qty{100}{nF}$.
:::

::: answer exr:sig-lab-q
(a) $\qty{5.04}{kHz}$. (b) $\qty{4.11}{kHz}$ và $\qty{6.18}{kHz}$; $\Delta f = \qty{2.07}{kHz}$, $Q = 2{,}43$. (c) $2{,}43$. (d) $+44^\circ$ và $-44^\circ$; mô hình cho $\pm45^\circ$.
:::

::: hint exr:sig-lab-q
Giữa hai điểm $(f_1, y_1)$ và $(f_2, y_2)$ của bảng, mức $y$ đạt được tại $f = f_1 + (f_2 - f_1)(y - y_1)/(y_2 - y_1)$. Ở câu (a), mức đó là độ lệch pha $0^\circ$; ở câu (b), đó là hệ số khuếch đại $-2{,}3 - 3 = -5{,}3$ dB, một lần ở mỗi phía của đỉnh. Ở câu (d), nội suy độ lệch pha theo cùng cách.
:::

::: solution exr:sig-lab-q
(a) Pha giảm từ $2^\circ$ ở $\qty{5.0}{kHz}$ xuống $-24^\circ$ ở $\qty{5.5}{kHz}$, và đi qua số không sau một phần $2/26$ của khoảng đó: $f_0 = \qty{5.04}{kHz}$.

(b) Mức thấp hơn đỉnh $3$ dB là $-5{,}3$ dB. Ở phía dưới, mức này nằm giữa $-5{,}8$ dB ở $\qty{4}{kHz}$ và $-3{,}5$ dB ở $\qty{4.5}{kHz}$, sau một phần $0{,}5/2{,}3 = 0{,}22$ của khoảng đó, tức tại $\qty{4.11}{kHz}$. Ở phía trên, nó nằm giữa $-4{,}7$ dB ở $\qty{6}{kHz}$ và $-8{,}0$ dB ở $\qty{7}{kHz}$, sau một phần $0{,}6/3{,}3 = 0{,}18$ của khoảng đó, tức tại $\qty{6.18}{kHz}$. Vậy $\Delta f = \qty{2.07}{kHz}$ và $Q = f_0/\Delta f = 5{,}04/2{,}07 = 2{,}43$.

(c) $\omega_0L = 2\pi \times 5030 \times 0{,}010 = \qty{316}{Ω}$, và $Q = 316/130 = 2{,}43$, đúng giá trị đọc được từ bản ghi. Mô hình lí tưởng, với $R = \qty{100}{Ω}$ và cuộn cảm không có điện trở, sẽ cho $3{,}16$ và bề rộng dải thông $\qty{1.59}{kHz}$.

(d) Nội suy theo cùng cách, pha là $48^\circ - 0{,}22 \times 19^\circ = 44^\circ$ ở $\qty{4.11}{kHz}$, và $-41^\circ - 0{,}18 \times 18^\circ = -44^\circ$ ở $\qty{6.18}{kHz}$. Tại các điểm nửa công suất, nơi $Q(x - 1/x) = \pm1$, pha của bộ lọc thông dải là $\pm45^\circ$, nên hệ số khuếch đại và pha kể cùng một câu chuyện. Tích của hai tần số cũng bằng $4{,}11 \times 6{,}18 = 25{,}4$, gần với $f_0^2 = 25{,}3$, đúng như với hai điểm nửa công suất của một mạch RLC nối tiếp.
:::
