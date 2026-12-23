---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/02-series/solutions.md
source_hash: "2a6683c4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ser-ready
1. $3x^2$, $\cos x$, $2e^{2x}$ và $-1/x^2$.
2. Tốc độ là $\mathrm{d}x/\mathrm{d}t = 10t$, bằng \qty{20}{m/s} tại $t = \qty{2}{s}$.
3. $(1 + x)^2 = 1 + 2x + x^2$ và $(1 + x)^3 = 1 + 3x + 3x^2 + x^3$. Tại $x = 0{,}01$ các số hạng $x^2 = 0{,}0001$, $3x^2 = 0{,}0003$ và $x^3 = 0{,}000001$ đều dưới $0{,}001$.
4. $\sin 0{,}1 = 0{,}09983$, chỉ thấp hơn $0{,}1$ 0,17 phần trăm. $\sin 1 = 0{,}8415$, thấp hơn 1 là 16 phần trăm.
5. $T = 2\pi\sqrt{L/g} = 2\pi\sqrt{\qty{1.0}{m}/\const{g}} = \qty{2.0}{s}$.
:::

::: answer chk:ser-rates
1. Tốc độ là $(26{,}0 - 0)/(\qty{4}{s}) = \qty{6.5}{m/s}$. Gia tốc là $(26{,}0 - 2 \times 12{,}0 + 0)/(\qty{2}{s})^2 = \qty{0.5}{m/s^2}$.
2. Sai phân tiến là $(e^{0{,}1} - 1)/0{,}1 = 1{,}05171$, với sai số $0{,}0517$; @eq:ser-difference-errors cho $(h/2)f'' = 0{,}05$. Sai phân trung tâm là $(e^{0{,}1} - e^{-0{,}1})/0{,}2 = 1{,}001668$, với sai số $0{,}00167$, và $(h^2/6)f''' = 0{,}001667$.
3. Theo quy tắc đạo hàm hàm hợp, $\mathrm{d}V/\mathrm{d}t = 4\pi r^2\,\mathrm{d}r/\mathrm{d}t = 4\pi(\qty{0.10}{m})^2(\qty{0.002}{m/s}) = \qty{2.5e-4}{m^3/s}$, một phần tư lít mỗi giây.
:::

::: answer chk:ser-taylor
1. $\sin x \approx x - x^3/6$, nên $\sin 0{,}2 \approx 0{,}2 - 0{,}001333 = 0{,}198667$. Một máy tính cho $0{,}198669$. Hiệu số, $2{,}7 \times 10^{-6}$, là số hạng tiếp theo $x^5/120$.
2. Với $n = -\tfrac12$ và $-x$ thay cho $x$ trong @eq:ser-binomial: $1/\sqrt{1 - x} = 1 + \tfrac12 x + \tfrac38 x^2 + \dots$
3. $\ln 3 = \ln(1 + 2)$ cần $x = 2$, ngoài bán kính hội tụ: các số hạng $2^n/n$ tăng. Chuỗi của $\ln 1{,}5$ đan dấu, và chuỗi của $\ln 2 = \sum (\tfrac12)^n/n$ có các số hạng dương. Lấy mười số hạng của mỗi chuỗi, ta được $0{,}40543 + 0{,}69306 = 1{,}0985$, so với $\ln 3 = 1{,}0986$, nên $\ln 3 = 1{,}10$ đến ba chữ số. Mỗi chuỗi tám số hạng cũng đã được $1{,}098$.
:::

::: answer chk:ser-small-parameter
1. $\Delta g/g = -2h/R = -2 \times 320/6371000 = -1{,}0 \times 10^{-4}$. Chu kì tăng một nửa phần đó, $5{,}0 \times 10^{-5}$, nên đồng hồ chạy chậm $86400 \times 5{,}0 \times 10^{-5} = \qty{4.3}{s}$ mỗi ngày.
2. $E = mc^2\sqrt{1 + p^2/(m^2c^2)} \approx mc^2\left(1 + p^2/(2m^2c^2)\right) = mc^2 + p^2/(2m)$. Bậc dẫn đầu là năng lượng nghỉ $mc^2$, và hiệu chỉnh đầu tiên là động năng theo Newton, $p^2/(2m)$.
3. $V \propto r^3$, nên thể tích tăng $3 \times 0{,}3 = 0{,}9$ phần trăm.
:::

::: answer chk:ser-error
1. Đa thức $1 - \theta^2/2$ cũng là đa thức bậc 3, vì số hạng $\theta^3$ bằng không. Đạo hàm bậc bốn của $\cos$ là $\cos$, nên $M = 1$, và sai số nhiều nhất là $\theta^4/24$. Sai số dưới $10^{-4}$ khi $\theta^4 < 0{,}0024$, tức là khi $\theta < 0{,}221$ rad, hay $12{,}7^\circ$.
2. Các số hạng là $1, -1, \tfrac12, -\tfrac16, \tfrac1{24}, -\tfrac1{120}, \tfrac1{720}, -\tfrac1{5040}, \dots$ Số hạng $1/5040 = 0{,}000198$ là số hạng đầu tiên dưới $0{,}0005$, nên bảy số hạng là đủ: tổng là $0{,}368056$, với sai số dưới $0{,}000198$. Giá trị thực là $0{,}367879$.
3. $\sqrt{1 + x} = 1 + x/2 - x^2/8 + \dots$, nên số hạng đầu tiên bị bỏ đi là $-0{,}01/8 = -0{,}00125$: $1{,}05$ cao hơn khoảng $0{,}00125$. Một máy tính cho $\sqrt{1{,}1} = 1{,}048809$, nên sai số là $0{,}00119$.
:::

::: answer chk:ser-pendulum
1. $T_0 = 2\pi\sqrt{\qty{2.5}{m}/\const{g}} = \qty{3.172}{s}$. Tại $45^\circ = 0{,}7854$ rad, $\theta_0^2/16 = 0{,}03855$ và $11\theta_0^4/3072 = 0{,}00136$, nên $T = 3{,}172 \times 1{,}03992 = \qty{3.298}{s}$. Giá trị chính xác là \qty{3.299}{s}.
2. $\theta_0^2/16 = 0{,}005$ cho $\theta_0 = \sqrt{0{,}08} = 0{,}283$ rad, hay $16{,}2^\circ$.
3. $b_0 = \cos 30^\circ = 0{,}866025$, nên $a_1 = 0{,}933013$ và $b_1 = 0{,}930605$. Khi đó $1/a_1 = 1{,}071797$, thấp hơn tỉ số chính xác 0,13 phần trăm, và $1/b_1 = 1{,}074570$, cao hơn 0,13 phần trăm. Giá trị chính xác nằm giữa hai số này.
:::

::: answer chk:ser-equilibrium
1. $U = -U_0(1 - x^2/a^2 + \dots)$, nên $U''(0) = 2U_0/a^2$ và $\omega = \sqrt{2U_0/(ma^2)}$.
2. $T = 2\pi\sqrt{R/g} = 2\pi\sqrt{\qty{0.20}{m}/\const{g}} = \qty{0.90}{s}$.
3. $U = \tfrac12 kx^2 - mgx$ có cực tiểu tại chỗ $U' = kx - mg = 0$, tức tại $x_0 = mg/k$. Ở đó $U''(x_0) = k$, như trước, nên $\omega = \sqrt{k/m}$. Trọng lực dời vị trí cân bằng xuống dưới nhưng không thay đổi độ cong.
:::

## Bài tập

::: answer exr:ser-predict-check
(a) 1,001907; 1,017404; 1,072845 và 1,176012. (b) $22{,}9^\circ$. (c) Sau 2,8 chu kì của con lắc ở $90^\circ$.
:::

::: solution exr:ser-predict-check
(a) Tính bằng radian, các biên độ là 0,1745; 0,5236; 1,0472 và 1,5708. Chuỗi cho 1,001907; 1,017404; 1,072845 và 1,176012, so với các giá trị chính xác 1,001907; 1,017409; 1,073182 và 1,180341. Sai số tăng từ dưới $10^{-6}$ tại $10^\circ$ đến 0,4 phần trăm tại $90^\circ$. (b) $\theta_0^2/16 = 0{,}01$ cho $\theta_0 = 0{,}4$ rad $= 22{,}9^\circ$; giới hạn chính xác là $22{,}8^\circ$. (c) Con lắc ở $10^\circ$ thực hiện $1/1{,}001907$ chu kì trong thời gian $T_0$, và con lắc ở $90^\circ$ thực hiện $1/1{,}180341$. Hiệu số là $0{,}1509$ chu kì trong mỗi $T_0$, nên con lắc chậm nửa chu kì tại $t = 0{,}5/0{,}1509\ T_0 = 3{,}3\,T_0$, tức là 2,8 chu kì của con lắc ở $90^\circ$. Sau đó hai con lắc chuyển động ngược chiều nhau.
:::

::: answer exr:ser-ball-video
(a) 3,00; 2,05; 1,10; 0,05; $-0{,}95$; $-1{,}85$ và \qty{-2.85}{m/s}. (b) Vào khoảng \qty{0.41}{s}. (c) Giữa $-9$ và \qty{-11}{m/s^2}, trung bình \qty{-9.86}{m/s^2}. (d) \qty{-9.75}{m/s^2}.
:::

::: solution exr:ser-ball-video
(a) Tại $t = \qty{0.1}{s}$, $(1{,}80 - 1{,}20)/(\qty{0.2}{s}) = \qty{3.00}{m/s}$, và cứ thế. (b) Tốc độ đổi dấu giữa $0{,}4$ và \qty{0.5}{s}, từ $+0{,}05$ đến \qty{-0.95}{m/s}. Một đường thẳng giữa hai giá trị cho số không tại $0{,}4 + 0{,}1 \times 0{,}05/1{,}00 = \qty{0.405}{s}$. (c) Tại $t = \qty{0.1}{s}$, $(1{,}80 - 2 \times 1{,}55 + 1{,}20)/(\qty{0.1}{s})^2 = \qty{-10}{m/s^2}$. Bảy giá trị là $-10$, $-9$, $-10$, $-11$, $-9$, $-9$ và $-11$. Mỗi độ cao được làm tròn đến $\delta = \qty{0.005}{m}$, và sai phân bậc hai biến điều đó thành một sai số đến $4\delta/h^2 = \qty{2}{m/s^2}$: một thay đổi một xentimét ở một độ cao làm thay đổi kết quả \qty{1}{m/s^2}. (d) $(-2{,}85 - 3{,}00)/(\qty{0.6}{s}) = \qty{-9.75}{m/s^2}$, cách $-g$ không quá 1 phần trăm. Lấy hiệu qua bước dài \qty{0.6}{s} thì ít bị nhiễu hơn các bước ngắn ở (c). Khớp một parabol với cả chín độ cao, ta được \qty{-9.810}{m/s^2}.
:::

::: answer exr:ser-rounding-step
(b) $h \approx 8 \times 10^{-6}$, với sai số gần $2 \times 10^{-11}$. (c) $h \approx \qty{0.1}{s}$, với sai số gần \qty{0.03}{m/s}.
:::

::: solution exr:ser-rounding-step
(a) Sai số tổng là $E(h) = h^2M/6 + \delta/h$, với $M = \lvert f''' \rvert$. Đạo hàm $hM/3 - \delta/h^2$ bằng không tại $h^3 = 3\delta/M$. (b) $f''' = -\cos 1$, nên $M = 0{,}540$ và $h = (3 \times 10^{-16}/0{,}540)^{1/3} = 8{,}2 \times 10^{-6}$. Khi đó hai sai số là $6 \times 10^{-12}$ và $1{,}2 \times 10^{-11}$, tổng cộng $1{,}8 \times 10^{-11}$. Đó là đáy của đường cong trong @fig:ser-differences b, gần $h = 10^{-5}$. (c) $x''' = A\pi^3\sin(\pi t)$, nên $M = 0{,}20 \times \pi^3 = \qty{6.2}{m/s^3}$. Với $\delta = \qty{0.002}{m}$, $h = (3 \times 0{,}002/6{,}2)^{1/3} = \qty{0.099}{s}$, khoảng ba khung hình của một video 30 khung hình mỗi giây. Khi đó sai số vào khoảng \qty{0.03}{m/s}, bằng 5 phần trăm của tốc độ lớn nhất $A\pi = \qty{0.63}{m/s}$.
:::

::: answer exr:ser-cos-series
(a) $\cos x = 1 - x^2/2 + x^4/24 - x^6/720 + \dots$ (b) 0,9553375 và 0,9553365; một máy tính cho 0,9553365.
:::

::: solution exr:ser-cos-series
(a) Các đạo hàm của $\cos$ tại 0 lần lượt là $1, 0, -1, 0, 1, \dots$, nên @eq:ser-taylor cho các số hạng $1$, $-x^2/2!$, $x^4/4!$ và cứ thế. Đạo hàm từng số hạng của $x - x^3/3! + x^5/5! - \dots$ là $1 - 3x^2/3! + 5x^4/5! - \dots = 1 - x^2/2! + x^4/4! - \dots$, đúng là chuỗi trên. (b) $1 - 0{,}045 + 0{,}0003375 = 0{,}9553375$, và số hạng $-0{,}3^6/720 = -0{,}0000010$ cho $0{,}9553365$.
:::

::: answer exr:ser-tan-series
(a) $\tan x = x + x^3/3 + \dots$ (b) $0{,}202667$ so với $0{,}202710$. (c) Cho tới $9{,}9^\circ$.
:::

::: solution exr:ser-tan-series
(a) $\tan x = (x - x^3/6 + \dots)/(1 - x^2/2 + \dots)$. Theo quy tắc nhị thức $1/(1 - x^2/2) \approx 1 + x^2/2$, nên $\tan x \approx (x - x^3/6)(1 + x^2/2) = x + x^3/2 - x^3/6 = x + x^3/3$, đến bậc $x^3$. (b) $0{,}2 + 0{,}008/3 = 0{,}202667$. Phần còn lại, $4{,}3 \times 10^{-5}$, là số hạng tiếp theo $2x^5/15$. (c) Sai số tương đối vào khoảng $\theta^2/3$, bằng 0,01 tại $\theta = 0{,}173$ rad, hay $9{,}9^\circ$. Quy tắc của hàm tang hết hiệu lực sớm hơn quy tắc của hàm sin, vì hiệu chỉnh đầu tiên lớn gấp đôi và ngược dấu.
:::

::: answer exr:ser-euler-series
(a) Các số hạng không có $i$ tạo thành chuỗi của $\cos\varphi$, và các số hạng có $i$ tạo thành $i$ nhân với chuỗi của $\sin\varphi$. (b) Tích là $1 + \varphi^4/4$.
:::

::: solution exr:ser-euler-series
(a) $e^{i\varphi} = 1 + i\varphi + (i\varphi)^2/2! + (i\varphi)^3/3! + (i\varphi)^4/4! + \dots$ Với $i^2 = -1$, $i^3 = -i$ và $i^4 = 1$, đây là $1 + i\varphi - \varphi^2/2! - i\varphi^3/3! + \varphi^4/4! + \dots$ Các số hạng không có $i$ là $1 - \varphi^2/2! + \varphi^4/4! - \dots = \cos\varphi$, và các số hạng có $i$ là $i(\varphi - \varphi^3/3! + \dots) = i\sin\varphi$. (b) $(1 + i\varphi - \varphi^2/2)(1 - i\varphi - \varphi^2/2) = (1 - \varphi^2/2)^2 + \varphi^2 = 1 + \varphi^4/4$. Các số hạng $\varphi^2$ triệt tiêu, đúng như phải có, vì $\lvert e^{i\varphi} \rvert = 1$. Số hạng $\varphi^4/4$ không có thật: ta thấy nó chỉ vì đã cắt bớt hai chuỗi. Nếu giữ cả các số hạng $\varphi^3$ và $\varphi^4$ của hai chuỗi thì số hạng này triệt tiêu. Độ lớn của nó, cỡ số hạng đầu tiên bị bỏ đi, là sai số của tích.
:::

::: answer exr:ser-ln-terms
(a) 15 số hạng. (b) 16 số hạng. (c) Khoảng nửa triệu số hạng.
:::

::: solution exr:ser-ln-terms
(a) Các số hạng là $0{,}5^n/n$, chúng đan dấu và giảm dần, nên sai số sau $n$ số hạng nhỏ hơn $0{,}5^{n+1}/(n+1)$. Với $n = 14$ giá trị này là $2{,}0 \times 10^{-6}$; với $n = 15$ là $9{,}5 \times 10^{-7}$. Vậy 15 số hạng là đủ, với sai số $6{,}5 \times 10^{-7}$. (b) Phần còn lại sau $n$ số hạng là $\sum_{m > n}(\tfrac12)^m/m$. Mỗi số hạng nhiều nhất bằng $1/(n + 1)$ nhân với $(\tfrac12)^m$, và cấp số nhân cho $\sum_{m > n}(\tfrac12)^m = (\tfrac12)^n$. Vậy phần còn lại nhỏ hơn $(\tfrac12)^n/(n + 1)$: $1{,}9 \times 10^{-6}$ với $n = 15$ và $9{,}0 \times 10^{-7}$ với $n = 16$. Mười sáu số hạng là đủ, với sai số $8{,}5 \times 10^{-7}$. (c) Tại $x = 1$ các số hạng là $1/n$, và theo cận của chuỗi đan dấu, $n$ phải gần $10^6$. Sai số thực gần bằng một nửa số hạng tiếp theo, $1/(2n)$, nên cần khoảng $5 \times 10^5$ số hạng. Gần biên của bán kính hội tụ, chuỗi không còn dùng để tính số được.
:::

::: answer exr:ser-mountain-g
(a) $g$ nhỏ hơn 0,28 phần trăm. (b) Khoảng \qty{120}{s} mỗi ngày. (c) Có: số hạng tiếp theo bằng 0,2 phần trăm số hạng thứ nhất.
:::

::: solution exr:ser-mountain-g
(a) Theo @eq:ser-gravity-series, $\Delta g/g = -2h/R = -2 \times 8849/6371000 = -0{,}00278$. (b) $T_0 \propto g^{-1/2} \propto R + h$, nên chu kì tăng một phần $h/R = 0{,}00139$, và đồng hồ chạy chậm $86400 \times 0{,}00139 = \qty{120}{s}$, hai phút mỗi ngày. (c) Số hạng tiếp theo của $g$ là $3(h/R)^2 = 5{,}8 \times 10^{-6}$, bằng 0,2 phần trăm thay đổi bậc nhất. Với đồng hồ, bậc nhất là chính xác, vì $T_0$ tỉ lệ với $R + h$. Khối đất đá của ngọn núi cũng hút con lắc, nên một đồng hồ thật trên Everest chạy chậm ít hơn một chút.
:::

::: answer exr:ser-horizon
(b) \qty{4.65}{km}, \qty{35.7}{km} và \qty{2258}{km} ở bậc dẫn đầu; với ISS, khoảng cách chính xác là \qty{2293}{km}, lớn hơn 1,5 phần trăm.
:::

::: solution exr:ser-horizon
(a) Tia nhìn chạm Trái Đất vuông góc với bán kính, nên $(R + h)^2 = R^2 + d^2$, và $d^2 = 2Rh + h^2$. Khi đó $d = \sqrt{2Rh}\,\sqrt{1 + h/(2R)}$, và tham số nhỏ là $h/R$. Ở bậc dẫn đầu $d = \sqrt{2Rh}$, và hiệu chỉnh đầu tiên là thừa số $1 + h/(4R)$. (b) Với $R = \const{R_E_mean}$: $\sqrt{2 \times 6371000 \times 1{,}7}\ \mathrm{m} = \qty{4.65}{km}$, và \qty{35.7}{km} từ tòa tháp. Với ISS, $h/(4R) = 0{,}016$, nên bậc dẫn đầu \qty{2258}{km} thiếu 1,5 phần trăm so với giá trị chính xác \qty{2293}{km}. Chỉ ISS cần hiệu chỉnh. Không khí làm ánh sáng cong đi một chút, nên đường chân trời mà bạn thấy xa hơn các giá trị này vài phần trăm.
:::

::: answer exr:ser-dipole-side
(b) $E = \dfrac{p}{4\pi\varepsilon_0 r^3}\left(1 - \dfrac{3d^2}{8r^2} + \dots\right)$, với $p = qd$. (c) Trường xa lớn hơn 1,5 phần trăm; với hiệu chỉnh, sai số là 2 phần 10 000.
:::

::: solution exr:ser-dipole-side
(a) Mỗi điện tích ở khoảng cách $\sqrt{r^2 + d^2/4}$, nên mỗi điện trường có độ lớn $q/\left(4\pi\varepsilon_0(r^2 + d^2/4)\right)$. Các thành phần vuông góc với lưỡng cực triệt tiêu nhau. Các thành phần dọc theo lưỡng cực cộng lại, và mỗi thành phần bằng một phần $(d/2)/\sqrt{r^2 + d^2/4}$ của điện trường. Tổng cộng, ta được $qd/\left(4\pi\varepsilon_0(r^2 + d^2/4)^{3/2}\right)$. (b) Đưa $r^3$ ra ngoài: $E = \frac{p}{4\pi\varepsilon_0 r^3}(1 + d^2/(4r^2))^{-3/2}$, và quy tắc nhị thức với $n = -\tfrac32$ cho thừa số $1 - 3d^2/(8r^2)$. Trường xa bằng một nửa điện trường trên trục ở cùng khoảng cách. (c) Tại $r = 5d$, $d^2/(4r^2) = 0{,}01$. Thừa số chính xác là $1{,}01^{-3/2} = 0{,}98519$, nên trường xa lớn hơn 1,5 phần trăm, và hiệu chỉnh đầu tiên cho $0{,}985$, lệch $0{,}0002$. Trên trục, hiệu chỉnh là $+2{,}0$ phần trăm; ở đây là $-1{,}5$ phần trăm, nhỏ hơn và ngược dấu.
:::

::: answer exr:ser-thermal
(a) $0{,}00345$, tức 0,345 phần trăm. (b) $0{,}0034540$; sai số là $4{,}0 \times 10^{-6}$. (c) Giảm 0,345 phần trăm.
:::

::: solution exr:ser-thermal
(a) $V = V_0(1 + \alpha\,\Delta T)^3 \approx V_0(1 + 3\alpha\,\Delta T)$, và $3 \times 2{,}3 \times 10^{-5} \times 50 = 0{,}00345$. (b) $1{,}00115^3 - 1 = 0{,}0034540$. Sai số, $4{,}0 \times 10^{-6}$, là số hạng tiếp theo $3(\alpha\,\Delta T)^2$, khoảng một phần nghìn của thay đổi. (c) Khối lượng riêng là $m/V$, nên giảm theo thừa số $(1 + 3\alpha\,\Delta T)^{-1} \approx 1 - 3\alpha\,\Delta T$: giảm 0,345 phần trăm, ở bậc nhất.
:::

::: answer exr:ser-gps
(a) \qty{3.87}{km/s}. (b) \qty{-7.2}{µs} và \qty{+45.7}{µs} mỗi ngày; các đồng hồ chạy nhanh \qty{38.5}{µs} mỗi ngày. (d) Khoảng \qty{11.5}{km}.
:::

::: solution exr:ser-gps
(a) Với $r = \qty{2.656e7}{m}$, $v = \sqrt{\const{GM_E}/r} = \qty{3874}{m/s}$. (b) $v^2/(2c^2) = 8{,}35 \times 10^{-11}$, tức \qty{7.2}{µs} trong một ngày \qty{86400}{s}. $GM/c^2 = \qty{4.435}{mm}$ và $1/R - 1/r = \qty{1.193e-7}{m^{-1}}$, nên phần thứ hai là $5{,}29 \times 10^{-10}$, tức \qty{45.7}{µs} mỗi ngày. Các đồng hồ vệ tinh chạy nhanh $45{,}7 - 7{,}2 = \qty{38.5}{µs}$ mỗi ngày. (c) Các tham số nhỏ là $v^2/c^2 = 1{,}7 \times 10^{-10}$ và $GM/(c^2R) = 7{,}0 \times 10^{-10}$. Các số hạng tiếp theo cỡ bình phương của chúng, gần $10^{-19}$, nhỏ hơn nhiều so với mức các đồng hồ có thể nhận ra. (d) Trong \qty{38.5}{µs}, với \qty{30}{cm} mỗi nanô giây, ánh sáng đi được \qty{11.5}{km}. Vì vậy đồng hồ trên vệ tinh được hiệu chỉnh theo hai hiệu ứng này [@ashby2003].
:::

::: answer exr:ser-cos-bound
(b) Các sai số $4{,}165 \times 10^{-6}$, $0{,}002583$ và $0{,}0403$; các cận $4{,}167 \times 10^{-6}$, $0{,}002604$ và $0{,}0417$.
:::

::: solution exr:ser-cos-bound
(a) Số hạng $\theta^3$ của hàm côsin bằng không, nên $1 - \theta^2/2$ vừa là đa thức Taylor bậc 3 vừa là đa thức bậc 2, và phần dư là $R_3$. Đạo hàm bậc bốn của $\cos$ là $\cos$, có độ lớn nhiều nhất là 1, nên @eq:ser-remainder-bound cho $\theta^4/4! = \theta^4/24$. (b) Tại $\theta = 0{,}1$: $\cos 0{,}1 = 0{,}99500417$, sai số là $4{,}165 \times 10^{-6}$, và cận là $4{,}167 \times 10^{-6}$. Tại $0{,}5$: $0{,}002583$ so với $0{,}002604$. Tại $1$: $0{,}0403$ so với $0{,}0417$. Cận sát với sai số ở các góc nhỏ, nơi $\cos\xi \approx 1$.
:::

::: answer exr:ser-clock-amplitude
(a) Đồng hồ chạy nhanh khoảng \qty{6.2}{s} mỗi ngày. (b) Đến khoảng $0{,}08^\circ$.
:::

::: solution exr:ser-clock-amplitude
(a) Dao động hẹp hơn thì chu kì ngắn hơn, nên đồng hồ chạy nhanh. Theo hiệu chỉnh đầu tiên, chu kì thay đổi một phần $(\theta_a^2 - \theta_b^2)/16$, với $4^\circ = 0{,}06981$ rad và $3{,}5^\circ = 0{,}06109$ rad: $(0{,}004874 - 0{,}003732)/16 = 7{,}1 \times 10^{-5}$, tức \qty{6.2}{s} mỗi ngày. (b) Từ $T = T_0(1 + \theta_0^2/16)$, một thay đổi $\Delta\theta_0$ làm chu kì thay đổi một phần $\theta_0\,\Delta\theta_0/8$. Một giây mỗi ngày là $1{,}16 \times 10^{-5}$, nên $\Delta\theta_0 = 8 \times 1{,}16 \times 10^{-5}/0{,}0698 = 0{,}0013$ rad $= 0{,}08^\circ$, bằng 2 phần trăm của biên độ. (c) Phần $\theta_0\,\Delta\theta_0/8$ tỉ lệ với biên độ: biên độ càng nhỏ, đồng hồ càng ít bị ảnh hưởng khi biên độ thay đổi. Tại $20^\circ$, cũng đồng hồ ấy sẽ cần biên độ ổn định đến $0{,}015^\circ$.
:::

::: answer exr:ser-go-period
(a) Tại $10^\circ$, $30^\circ$, $60^\circ$ và $90^\circ$, như trong bảng của @sec:ser-pendulum. Tại $120^\circ$, $150^\circ$ và $170^\circ$ các tỉ số chính xác là 1,372881; 1,762204 và 2,439363, và chuỗi đến $\theta_0^4$ cho 1,343054; 1,596576 và 1,827724. (b) Sáu điểm được mười chữ số, tám điểm được mười ba chữ số. (c) $73{,}9^\circ$ và $106{,}0^\circ$.
:::

::: solution exr:ser-go-period
Gói `examples/F3/pendperiod` làm cả ba phần, và có các bài kiểm thử để kiểm tra đáp số. Hàm `Ratio(theta0)` nhận biên độ tính bằng radian và trả về $T/T_0$ theo @eq:ser-period-agm. Thân hàm là đoạn mã dưới đây; vòng lặp dừng khi hai trung bình khớp nhau đến $10^{-15}$, sau nhiều nhất vài bước.

```go file=examples/F3/pendperiod/pendperiod.go region=agm
a, b := 1.0, math.Cos(theta0/2)
for n := 0; n < 100 && math.Abs(a-b) > 1e-15*a; n++ {
    a, b = (a+b)/2, math.Sqrt(a*b)
}
return 1 / a
```

(a) Các hàm `Series2` và `Series4` tính hai chuỗi. Tại $120^\circ$ chuỗi đến $\theta_0^2$ cho 1,274156, thiếu 7 phần trăm, và chuỗi đến $\theta_0^4$ cho 1,343054, thiếu 2,2 phần trăm. Tại $170^\circ$ cả hai đều sai xa, 36 và 25 phần trăm. (b) Hàm `Midpoint(theta0, n)` lấy trung bình hàm dưới dấu tích phân của @eq:ser-period-integral tại $n$ điểm. Tại $90^\circ$, sai số là $5{,}6 \times 10^{-4}$ với 2 điểm, $3{,}5 \times 10^{-7}$ với 4, $2{,}5 \times 10^{-10}$ với 6 và $1{,}9 \times 10^{-13}$ với 8. Hàm dưới dấu tích phân trơn và tuần hoàn, nên quy tắc điểm giữa hội tụ nhanh như vậy. (c) Hàm `Limit` chia đôi một khoảng biên độ cho đến khi sai số tương đối của một chuỗi bằng 1 phần trăm. Kết quả là $73{,}9^\circ$ với chuỗi đến $\theta_0^2$ và $106{,}0^\circ$ với chuỗi đến $\theta_0^4$.
:::

::: answer exr:ser-charges
(a) $U \approx \dfrac{2qQ}{4\pi\varepsilon_0 d}\left(1 + \dfrac{x^2}{d^2}\right)$. (b) $k = \qty{0.029}{N/m}$, $\omega = \qty{5.4}{rad/s}$, $T = \qty{1.17}{s}$. (c) Không.
:::

::: solution exr:ser-charges
(a) $U = \frac{qQ}{4\pi\varepsilon_0}\left(\frac{1}{d - x} + \frac{1}{d + x}\right) = \frac{qQ}{4\pi\varepsilon_0}\,\frac{2d}{d^2 - x^2} = \frac{2qQ}{4\pi\varepsilon_0 d}\left(1 - x^2/d^2\right)^{-1}$, và chuỗi nhị thức cho thừa số $1 + x^2/d^2 + \dots$ (b) Độ cứng là $U''(0) = 4qQ/(4\pi\varepsilon_0 d^3) = 4 \times 8{,}99 \times 10^9 \times 10^{-16}/(0{,}05)^3\ \mathrm{N/m} = \qty{0.0288}{N/m}$. Khi đó $\omega = \sqrt{0{,}0288/0{,}001}\ \mathrm{rad/s} = \qty{5.36}{rad/s}$, và $T = 2\pi/\omega = \qty{1.17}{s}$. (c) Ở khoảng cách $y$ từ trung điểm theo phương vuông góc với sợi dây, mỗi điện tích ở khoảng cách $\sqrt{d^2 + y^2}$, và $U = \frac{2qQ}{4\pi\varepsilon_0 d}(1 + y^2/d^2)^{-1/2} \approx \frac{2qQ}{4\pi\varepsilon_0 d}(1 - y^2/(2d^2))$. Độ cong âm: theo phương này trung điểm là một cực đại, và hạt sẽ lệch sang bên. Vì vậy phải có sợi dây. Dù sắp xếp các điện tích cố định thế nào, ta cũng không giữ được một điện tích ở vị trí cân bằng bền; đó là định lí Earnshaw.
:::

::: answer exr:ser-swing-estimate
Khoảng \qty{3.2}{s} khi đẩy nhẹ và \qty{3.3}{s} tại $45^\circ$; khoảng 190 và 180 lần đu trong mười phút.
:::

::: solution exr:ser-swing-estimate
Một chiếc xích đu treo từ độ cao khoảng \qty{2.5}{m}, và ghế ngồi cùng đứa trẻ ở gần đầu dưới, nên $L \approx \qty{2.5}{m}$ và $T_0 = 2\pi\sqrt{2{,}5/9{,}8}\ \mathrm{s} \approx \qty{3.2}{s}$. Tại $45^\circ$, $\theta_0^2/16 = 0{,}04$, nên chu kì dài hơn 4 phần trăm, gần \qty{3.3}{s}. Trong \qty{600}{s} đó là 189 lần đu so với 182. Một phụ huynh đẩy theo nhịp cố định sẽ lệch nửa lần đu sau khoảng 12 lần đu, nhưng thật ra họ đẩy khi ghế quay trở lại, nên chính chiếc xích đu định ra nhịp. Xích đu thật cũng không phải là chất điểm treo trên sợi dây, và đứa trẻ còn cử động, nên các giá trị này chỉ đúng đến khoảng 10 phần trăm.
:::

::: answer exr:ser-lab-g
(a) \qty{9.759}{m/s^2}. (b) \qty{9.796(25)}{m/s^2}. (c) \qty{9.805(25)}{m/s^2}. (d) \qty{9.84(14)}{m/s^2}, bị giới hạn bởi góc thả.
:::

::: solution exr:ser-lab-g
(a) $g = 4\pi^2L/T^2 = 4\pi^2 \times 0{,}900/1{,}9081^2\ \mathrm{m/s^2} = \qty{9.759}{m/s^2}$, thấp hơn giá trị của mô phỏng 0,5 phần trăm. (b) Tại $10^\circ$, $\theta_0^2/16 = 0{,}0019$, nên $T_0 = 1{,}9081/1{,}0019 = \qty{1.9045}{s}$, và $g = \qty{9.796}{m/s^2}$. Độ bất định tương đối là $\sqrt{(2 \times 0{,}0012/1{,}908)^2 + (0{,}002/0{,}900)^2} = 0{,}0026$, tức \qty{0.025}{m/s^2}, chủ yếu do $L$. (c) Từ phép khớp ở @sec:ser-pendulum-lab, $T_0 = \qty{1.9036(11)}{s}$ và $g = \qty{9.805(25)}{m/s^2}$. Phép khớp dùng ba biên độ và đồng thời kiểm tra hệ số góc $1/16$. (d) $T_0 = 2{,}1619/1{,}1375 = \qty{1.9006}{s}$, và $g = \qty{9.836}{m/s^2}$. Một sai số $2^\circ$ của góc thả làm thay đổi chu kì tại $80^\circ$ một lượng \qty{0.015}{s}, tức 0,7 phần trăm, bằng 1,4 phần trăm của $g$: $g = \qty{9.84(14)}{m/s^2}$. Đo ở biên độ lớn thì $g$ kém chính xác, ngay cả khi dùng công thức chính xác, vì chu kì phụ thuộc mạnh vào một góc khó đọc.
:::

::: answer exr:ser-wgs84
(a) \qty{9.7803253}{m/s^2}, \qty{9.7869780}{m/s^2}, \qty{9.8061978}{m/s^2} và \qty{9.8321849}{m/s^2}. (c) $-3{,}8$; $-57{,}1$ và \qty{-228.8}{µm/s^2} tại $21{,}03^\circ$, $45^\circ$ và $90^\circ$. (d) Số hạng là $(3e^4/8 + ke^2/2)\,s^2$, với hệ số $2{,}327 \times 10^{-5}$; gần các cực, một trọng lực kế cần đến bậc ba.
:::

::: solution exr:ser-wgs84
(a) Ở cực $s = 1$, và $\gamma = \gamma_e(1 + k)/\sqrt{1 - e^2} = \qty{9.8321849}{m/s^2}$, giá trị $\gamma_p$ của tiêu chuẩn [@nima2000]. (b) Chuỗi nhị thức cho $(1 - e^2 s)^{-1/2} = 1 + \tfrac12 e^2 s + \tfrac38 e^4 s^2 + \dots$. Nhân với $1 + ks$ và giữ bậc nhất: $1 + (k + e^2/2)s$, với $k + e^2/2 = 0{,}0052790426$. (c) Chuỗi đến bậc nhất thấp hơn \qty{3.8}{µm/s^2} tại Hà Nội, \qty{14.2}{µm/s^2} tại $30^\circ$, \qty{57.1}{µm/s^2} tại $45^\circ$, \qty{128.6}{µm/s^2} tại $60^\circ$ và \qty{228.8}{µm/s^2} ở cực. Ngay cả ở cực, sai số này chỉ bằng 23 phần $10^6$ của $g$, nhưng trọng lực kế vẫn đo được. (d) Số hạng chứa $s^2$ gom $\tfrac38 e^4$ và $k \cdot \tfrac12 e^2$: hệ số là $2{,}327 \times 10^{-5}$. Khi thêm số hạng này, sai số là \qty{0.003}{µm/s^2} tại Hà Nội, \qty{0.16}{µm/s^2} tại $45^\circ$ và \qty{1.2}{µm/s^2} ở cực. Ở các vĩ độ thấp, bậc hai đủ tốt cho một trọng lực kế \qty{0.1}{µm/s^2}; gần các cực thì cần đến bậc ba, đúng đến \qty{0.007}{µm/s^2}. Với công thức dạng đóng thì không cần hỏi đến bậc nào, và vì thế tiêu chuẩn dùng công thức đó.
:::

::: answer exr:ser-large-amplitude
(c) 1,7357; 2,4351 và 3,90100, so với 1,7622; 2,4394 và 3,90107. (d) \qty{7.83}{s}.
:::

::: hint exr:ser-large-amplitude
Trong (b), viết $\varphi = \pi/2 - \psi$, sao cho hàm dưới dấu tích phân là $1/\sqrt{\sin^2\psi + \kappa'^2\cos^2\psi}$. Tách tích phân tại một góc nhỏ $\psi = a$ với $\kappa' \ll a \ll 1$. Dưới $a$, dùng $\sin\psi \approx \psi$ và $\cos\psi \approx 1$; trên $a$, bỏ $\kappa'$.
:::

::: solution exr:ser-large-amplitude
(a) Với $\cos\theta = 1 - 2\sin^2(\theta/2)$, $\cos\theta - \cos\theta_0 = 2(\kappa^2 - \sin^2(\theta/2)) = 2\kappa^2\cos^2\varphi$. Đạo hàm của $\sin(\theta/2) = \kappa\sin\varphi$ cho $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = \kappa\cos\varphi\,\mathrm{d}\varphi$, và $\cos(\theta/2) = \sqrt{1 - \kappa^2\sin^2\varphi}$. Vậy $\mathrm{d}\theta/\sqrt{\cos\theta - \cos\theta_0} = 2\kappa\cos\varphi\,\mathrm{d}\varphi/\left(\sqrt{2}\,\kappa\cos\varphi\sqrt{1 - \kappa^2\sin^2\varphi}\right) = \sqrt{2}\,\mathrm{d}\varphi/\sqrt{1 - \kappa^2\sin^2\varphi}$. Với $4\sqrt{L/(2g)} \times \sqrt{2} = 4\sqrt{L/g} = 2T_0/\pi$, đây là @eq:ser-period-integral. (b) Với $\kappa^2 = 1 - \kappa'^2$, $1 - \kappa^2\sin^2\varphi = \cos^2\varphi + \kappa'^2\sin^2\varphi = \sin^2\psi + \kappa'^2\cos^2\psi$. Dưới $a$ tích phân là $\int_0^a \mathrm{d}\psi/\sqrt{\psi^2 + \kappa'^2} = \operatorname{arsinh}(a/\kappa') \approx \ln(2a/\kappa')$. Trên $a$ tích phân là $\int_a^{\pi/2} \mathrm{d}\psi/\sin\psi = -\ln\tan(a/2) \approx \ln(2/a)$. Tổng là $\ln(4/\kappa')$, và $a$ biến mất. Gần $180^\circ$, $\kappa' = \cos(\theta_0/2) = \sin((\pi - \theta_0)/2) \approx (\pi - \theta_0)/2$, và ta được dạng thứ hai. (c) Hàm lôgarit có giá trị 1,7357 tại $150^\circ$, thấp hơn 1,5 phần trăm, 2,4351 tại $170^\circ$, thấp hơn 0,17 phần trăm, và 3,90100 tại $179^\circ$, đúng đến 2 phần $10^5$. Đó là số hạng đầu của một khai triển theo tham số nhỏ $\pi - \theta_0$. Càng gần $180^\circ$, nơi chuỗi theo $\theta_0$ không dùng được, nó càng chính xác. (d) $T_0 = \qty{2.006}{s}$ và $T/T_0 = 3{,}901$, nên $T = \qty{7.83}{s}$. Phần lớn thời gian đó, con lắc ở gần đỉnh, nơi nó chuyển động chậm.
:::

::: answer exr:ser-quartic-well
(b) Tích phân bằng 1,311, nên $T = 3{,}708\sqrt{m/c}/A$. (c) $T \propto 1/A$: dao động rộng hơn mất ít thời gian hơn.
:::

::: hint exr:ser-quartic-well
Trong (b), đặt $x = Au$, rồi $u = \sin\psi$. Hàm dưới dấu tích phân trở thành $1/\sqrt{1 + \sin^2\psi}$, là một hàm trơn.
:::

::: solution exr:ser-quartic-well
(a) $U''(0) = 12cx^2 = 0$ tại $x = 0$: đáy giếng thế phẳng, không có parabol, và @eq:ser-omega cho $\omega = 0$. Chuyển động không phải dao động điều hòa ở bất kì biên độ nào. (b) Năng lượng cho $\tfrac12 mv^2 + cx^4 = cA^4$, nên $v = \sqrt{2c(A^4 - x^4)/m}$. Một phần tư chu kì là $\int_0^A \mathrm{d}x/v$. Với $x = Au$ nó là $\frac{1}{A}\sqrt{\frac{m}{2c}}\int_0^1 \mathrm{d}u/\sqrt{1 - u^4}$, và bốn phần tư cho công thức. Với $u = \sin\psi$, $1 - u^4 = \cos^2\psi\,(1 + \sin^2\psi)$, và tích phân là $\int_0^{\pi/2} \mathrm{d}\psi/\sqrt{1 + \sin^2\psi}$. Với bốn điểm, quy tắc điểm giữa cho kết quả 1,31103. Vậy $T = 4 \times 1{,}3110/\sqrt{2}\ \sqrt{m/c}/A = 3{,}708\sqrt{m/c}/A$. (c) $c$ là một năng lượng chia cho lũy thừa bậc bốn của một độ dài, tính bằng $\mathrm{kg\,m^{-2}\,s^{-2}}$. Thời gian duy nhất dựng được từ $m$, $c$ và $A$ là $\sqrt{m/c}/A$, nên $T \propto 1/A$ mà không cần tích phân. Dao động rộng hơn mất ít thời gian hơn, vì lực $4cx^3$ tăng nhanh hơn khoảng cách: ở xa, lò xo cứng hơn nhiều. Sợi dây chùng, con lắc và lò xo tuân theo ba quy luật khác nhau, và cả ba đều do hình dạng của giếng thế.
:::
