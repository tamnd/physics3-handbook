---
title: Lời giải
source: content/F5-computational-physics/04-derivatives-and-interpolation/solutions.md
source_hash: "07bc56aa"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drv-ready
1. $f(x + h) = f(x) + h f'(x) + \tfrac12 h^2 f''(x) + \tfrac16 h^3 f'''(x) + \dots$
2. Không quá $\tfrac12\epsilon_\mathrm{m} \times 0{,}8415 = 9{,}3 \times 10^{-17}$.
3. Hiệu có thể sai tới $2 \times 10^{-16}$, tức $2 \times 10^{-8}$ của $10^{-8}$.
4. $\sqrt{0{,}02^2 + 0{,}02^2}$ s $= 0{,}028$ s.
:::

::: answer chk:drv-differences
1. $D_+ f = (12{,}25 - 9)/0{,}5 = 6{,}5$, $D_- f = (9 - 6{,}25)/0{,}5 = 5{,}5$ và $D_0 f = (12{,}25 - 6{,}25)/1 = 6$. Sai phân trung tâm chính xác. Sai số của nó là $h^2 f'''(\xi)/6$, và $f''' = 0$ với một hàm bậc hai.
2. Sai số giảm như $h^2$, nên bằng $-9{,}00 \times 10^{-6}/100 = -9{,}00 \times 10^{-8}$. Bảng cho $-9{,}01 \times 10^{-8}$.
3. Số liệu không có thời điểm nào sau 100 m. Sai phân lùi cho $10/(9{,}58 - 8{,}74) = 11{,}90$ m/s. Đó là tốc độ trung bình trên 10 m cuối, với sai số cắt cụt bậc $h$ và độ bất định 0,40 m/s.
:::

::: answer chk:drv-best-step
1. Tại $h_+$, số hạng thứ nhất là $\tfrac12\lvert f'' \rvert\sqrt{2\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'' \rvert} = \sqrt{\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'' \rvert/2}$. Số hạng thứ hai là $\epsilon_\mathrm{m}\lvert f \rvert/\sqrt{2\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'' \rvert}$, cũng bằng giá trị đó. Tổng của chúng là $E_+(h_+)$ của @eq:drv-forward-best.
2. $h_+ = \sqrt{2 \times 1{,}19 \times 10^{-7}} = 4{,}88 \times 10^{-4}$, và cận là $4{,}88 \times 10^{-4}\sin 1 = 4{,}1 \times 10^{-4}$. So với $\cos 1$, đó là $7{,}6 \times 10^{-4}$, khoảng ba chữ số đúng.
3. Số hạng làm tròn chiếm ưu thế: $E_0 = 9{,}34 \times 10^{-5}$. Bảng cho $-3{,}03 \times 10^{-5}$, nằm trong cận.
:::

::: answer chk:drv-richardson
1. $0{,}539402 + (0{,}539402 - 0{,}536707)/3 = 0{,}540300$. Tính từ các sai phân chưa làm tròn, giá trị là 0,5403005, sai $-1{,}80 \times 10^{-6}$, như ở hàng thứ ba của `ExampleRichardson`.
2. $(1{,}2346 - 1{,}2386)/(1{,}2386 - 1{,}2396) = 4$, nên $p = 2$. Giới hạn vào khoảng $1{,}2396 + (1{,}2396 - 1{,}2386)/3 = 1{,}23993$.
3. $h/2 + (h/2 - h)/3 = h/3$. Sai số vẫn có bậc 1. Hàm không có đạo hàm cấp ba tại 0, nên @eq:drv-even không đúng, và sai số có một số hạng chứa $h$ chứ không phải $h^2$. Bước ngoại suy chỉ đổi hằng số của nó.
:::

::: answer chk:drv-interpolation
1. $p(x) = 1 + x + x^2$. Nó cho 1, 3 và 7 tại ba nút, và đa thức bậc không quá 2 đi qua ba điểm là duy nhất.
2. 21 nút. Cận là $2^{-n}$ với $n + 1$ nút, và $2^{-20} = 9{,}5 \times 10^{-7}$, trong khi $2^{-19} = 1{,}9 \times 10^{-6}$.
3. Không. Spline tự nhiên có $s'' = 0$ ở hai đầu, nhưng $f'' = 2$. Nếu spline là $x^2$ thì đạo hàm cấp hai của nó ở đó phải bằng 2. Spline với giá trị đúng của $s''$ ở hai đầu sẽ chính là $x^2$.
:::

::: answer chk:drv-noisy
1. $0{,}002/(\sqrt2 \times 0{,}02) = 0{,}071$ m/s với $h = \Delta t$, và $0{,}002/(\sqrt2 \times 0{,}08) = 0{,}018$ m/s với $h = 4\,\Delta t$.
2. $\sum k^2 = 4 + 1 + 0 + 1 + 4 = 10$, nên độ lệch chuẩn là $\sigma/(\sqrt{10}\,h) = 0{,}316\,\sigma/h$.
3. Tăng $8^{1/3} = 2$ lần.
:::

## Thương sai phân

::: answer exr:drv-predict-check
(a) $-4{,}22 \times 10^{-3}$, suy từ $h f''(\xi)/2$. (b) Không. (c) Nhỏ hơn: 0,21 m/s, so với 0,29 m/s khi hai tốc độ độc lập.
:::

::: solution exr:drv-predict-check
(a) Bảng của @sec:drv-differences cho $-4{,}22 \times 10^{-3}$. Quy luật @eq:drv-forward-error dự đoán $-0{,}01 \times \sin 1/2 = -4{,}21 \times 10^{-3}$. Sai số giảm mười lần theo bước, như với mọi phương pháp bậc 1.

(b) Các cận nhỏ nhất là $1{,}77 \times 10^{-8}$ đối với sai phân tiến và $1{,}74 \times 10^{-11}$ đối với sai phân trung tâm. Cả hai đều lớn hơn rất nhiều so với khoảng cách $1{,}1 \times 10^{-16}$ giữa các số dấu phẩy động gần 0,54. Một bước may mắn có thể cho sai số nhỏ hơn cận của nó, nhưng không bước nào chắc chắn cho 16 chữ số.

(c) Hai tốc độ dùng chung $t(50)$, và hệ số tương quan của chúng là $-1/2$. Trung bình có độ bất định 0,21 m/s, bằng độ bất định của tốc độ trung tâm. Nếu bỏ qua hiệp phương sai, ta sẽ được $\sqrt{0{,}42^2 + 0{,}41^2}/2 = 0{,}29$ m/s.
:::

::: answer exr:drv-backward-error
(c) Dưới khoảng $2{,}0 \times 10^{-3}$.
:::

::: solution exr:drv-backward-error
(a) Định lí Taylor với phần dư Lagrange cho $f(x - h) = f(x) - h f'(x) + \tfrac12 h^2 f''(\xi)$ với một $\xi$ nào đó trong $[x - h; x]$. Vậy $f(x) - f(x - h) = h f'(x) - \tfrac12 h^2 f''(\xi)$. Chia cho $h$ ta được $D_- f(x) = f'(x) - h f''(\xi)/2$.

(b) Một đa thức có đạo hàm liên tục mọi cấp, nên @eq:drv-central-error và @eq:drv-second đúng. Với bậc 2, $f''' = 0$ ở mọi nơi, và sai số $h^2 f'''(\xi)/6$ bằng không. Với bậc 3, $f'''' = 0$, và sai số $h^2 f''''(\xi)/12$ của sai phân cấp hai bằng không.

(c) $(e^h - 1)/h - 1 = h/2 + h^2/6 + \dots$ Số hạng thứ nhất đạt $10^{-3}$ tại $h = 2 \times 10^{-3}$, nơi sai số là $1{,}0007 \times 10^{-3}$. Vậy bước phải nhỏ hơn $2{,}0 \times 10^{-3}$ một chút.
:::

::: answer exr:drv-gay
(a) Lớn nhất, 12,20 m/s, trên đoạn từ 50 tới 60 m. (b) $12{,}20 \pm 0{,}42$; $11{,}90 \pm 0{,}40$ và $12{,}05 \pm 0{,}21$ m/s. (c) Có. (d) Không.
:::

::: solution exr:drv-gay
(a) Các tốc độ trung bình trên mười đoạn là 5,66; 9,80; 10,99; 11,63; 11,90; 12,20; 12,05; 12,05; 11,90 và 11,76 m/s. Lớn nhất là 12,20 m/s trên đoạn từ 50 tới 60 m, với độ bất định 0,42 m/s.

(b) Tốc độ tiến là $10/(6{,}36 - 5{,}54) = 12{,}20$ m/s và tốc độ lùi là $10/(5{,}54 - 4{,}70) = 11{,}90$ m/s. Tốc độ trung tâm là $20/(6{,}36 - 4{,}70) = 12{,}05$ m/s. Với $u(\Delta t) = 0{,}028$ s và $u(v) = v\,u(\Delta t)/\Delta t$, các độ bất định là 0,42; 0,40 và 0,21 m/s.

(c) Số liệu laser đặt tốc độ cao nhất ở 55,23 m, nằm trong đoạn từ 50 tới 60 m, nơi tốc độ trung bình lớn nhất. Một trung bình trên 10 m không thể vượt quá tốc độ cao nhất, và 12,20 m/s bằng tốc độ cao nhất tới các chữ số đã in. Hai giá trị phù hợp với nhau.

(d) Trung bình lớn nhất của Bolt là $12{,}35 \pm 0{,}43$ m/s, của Gay là $12{,}20 \pm 0{,}42$ m/s. Thời điểm của hai vận động viên độc lập với nhau, nên hiệu là $0{,}15 \pm 0{,}60$ m/s. Hiệu này chỉ bằng một phần tư độ bất định của nó, nên các thời điểm qua mốc không phân biệt được hai tốc độ cao nhất. Số liệu laser cho 12,34 và 12,20 m/s, chênh nhau 0,14 m/s.
:::

## Bước tốt nhất

::: answer exr:drv-second-best
(b) $h = (24\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'''' \rvert)^{1/4}$, với cận $2\sqrt{\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'''' \rvert/6}$. (c) $2{,}70 \times 10^{-4}$ và $1{,}02 \times 10^{-8}$; khoảng tám chữ số.
:::

::: solution exr:drv-second-best
(a) Ba giá trị mang sai số không quá $\tfrac12\epsilon_\mathrm{m}$ nhân với $\lvert f(x + h) \rvert$, $\lvert f(x) \rvert$ và $\lvert f(x - h) \rvert$. Phép nhân đôi $f(x)$ là chính xác, nên số hạng ở giữa mang sai số gấp đôi. Với $h$ nhỏ, cả ba giá trị đều gần $f(x)$, và các sai số cộng lại không quá $\tfrac12\epsilon_\mathrm{m}(1 + 2 + 1)\lvert f \rvert = 2\epsilon_\mathrm{m}\lvert f \rvert$. Chia cho $h^2$ ta được cận.

(b) Cận tổng là $E(h) = h^2\lvert f'''' \rvert/12 + 2\epsilon_\mathrm{m}\lvert f \rvert/h^2$. Đạo hàm của nó, $h\lvert f'''' \rvert/6 - 4\epsilon_\mathrm{m}\lvert f \rvert/h^3$, bằng không tại $h^4 = 24\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'''' \rvert$. Tại đó hai số hạng bằng nhau, và tổng của chúng là $2\sqrt{\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'''' \rvert/6}$.

(c) Với hàm sin tại 1, $\lvert f \rvert = \lvert f'''' \rvert = \sin 1$. Bước tốt nhất là $(24\epsilon_\mathrm{m})^{1/4} = 2{,}70 \times 10^{-4}$, và cận là $2\sin 1\sqrt{\epsilon_\mathrm{m}/6} = 1{,}02 \times 10^{-8}$. Các sai số in ra ở $10^{-3}$ và $10^{-4}$, $7{,}01 \times 10^{-8}$ và $3{,}03 \times 10^{-9}$, nằm trong các cận ở những bước đó, $7{,}05 \times 10^{-8}$ và $3{,}8 \times 10^{-8}$. So với $\sin 1$, cận tốt nhất là $1{,}22 \times 10^{-8}$, khoảng tám chữ số đúng.
:::

::: answer exr:drv-large-x
(a) $2^{-33} = 1{,}16 \times 10^{-10}$; bước là $1{,}00117 \times 10^{-8}$. (b) $1{,}17 \times 10^{-3}$. (c) 6,5 phần trăm, nằm trong 31 phần trăm của cận. (d) $h_+ = 0{,}078$, so với 0,015 theo quy tắc.
:::

::: solution exr:drv-large-x
(a) $10^6$ nằm giữa $2^{19}$ và $2^{20}$, nên khoảng cách là $2^{19}\epsilon_\mathrm{m} = 2^{-33} = 1{,}16 \times 10^{-10}$. Bước $10^{-8}$ bằng 85,9 khoảng cách, nên $x + h$ được làm tròn thành điểm cách $x$ 86 khoảng cách. Bước thực hiện là $86 \times 2^{-33} = 1{,}00117 \times 10^{-8}$.

(b) Chia cho $h$ sẽ làm thương quá lớn theo tỉ số của hai bước, tức một sai số tương đối $1{,}17 \times 10^{-3}$.

(c) Sai số là $6{,}46 \times 10^{-8}$, tức 6,5 phần trăm của $f' = 10^{-6}$. Số hạng làm tròn là $\epsilon_\mathrm{m}\lvert f \rvert/h = 2{,}22 \times 10^{-16} \times 13{,}8/(1{,}00117 \times 10^{-8}) = 3{,}06 \times 10^{-7}$, tức 31 phần trăm của $f'$. Số hạng cắt cụt $h\lvert f'' \rvert/2 = 5 \times 10^{-21}$ không đáng kể. Sai số nằm trong cận với khoảng dư lớn.

(d) Với $\lvert f \rvert = 13{,}8$ và $\lvert f'' \rvert = 10^{-12}$, @eq:drv-forward-best cho $h_+ = 0{,}0783$ và cận $7{,}8 \times 10^{-14}$, ứng với sai số tương đối $7{,}8 \times 10^{-8}$. Quy tắc cho $\sqrt{\epsilon_\mathrm{m}} \times 10^6 = 0{,}0149$, nơi cận bằng $2{,}1 \times 10^{-7}$ lần $f'$. Quy tắc giả thiết rằng $\lvert f \rvert$ cỡ $\lvert x f' \rvert$, ở đây bằng 1, trong khi $\ln 10^6 = 13{,}8$. Bước nào trong hai bước cũng lớn hơn $10^{-8}$ hàng triệu lần.
:::

## Ngoại suy Richardson

::: answer exr:drv-five-point
(c) $-(0{,}2)^4\cos 1/30 = -2{,}88 \times 10^{-5}$.
:::

::: solution exr:drv-five-point
(a) Với $h = 2k$, hai sai phân trung tâm là $D_0 f(x; 2k) = (f(x + 2k) - f(x - 2k))/(4k)$ và $D_0 f(x; k) = (f(x + k) - f(x - k))/(2k)$. @eq:drv-richardson-step là $(4D_0 f(x; k) - D_0 f(x; 2k))/3$. Quy về mẫu số chung $12k$, tử số là $8(f(x + k) - f(x - k)) - (f(x + 2k) - f(x - 2k))$. Đó chính là công thức năm điểm.

(b) Theo @eq:drv-richardson-step, sai số tới bậc chính là $-c_2 h^4/4$, với $c_2 = f^{(5)}(x)/120$. Với $h = 2k$, giá trị này là $-16k^4 f^{(5)}(x)/480 = -k^4 f^{(5)}(x)/30$.

(c) Hàng thứ hai dùng $h = 0{,}4$ và $0{,}2$, nên $k = 0{,}2$. Với $f^{(5)} = \cos$, sai số là $-0{,}0016 \times 0{,}5403/30 = -2{,}88 \times 10^{-5}$, so với giá trị in ra $-2{,}87 \times 10^{-5}$.
:::

::: answer exr:drv-order-exp
(a) 2,000. (b) $2{,}83 \times 10^{-4}$; 2,7182818, sai $-3{,}5 \times 10^{-8}$. (c) 1,036; nó tính một sai phân tiến.
:::

::: solution exr:drv-order-exp
(a) $(2{,}722815 - 2{,}719415)/(2{,}719415 - 2{,}718565) = 0{,}003400/0{,}000850 = 4{,}000$, nên $p = 2{,}000$. Các giá trị chưa làm tròn cho 2,0007.

(b) Sai số của giá trị cuối vào khoảng $(b - c)/(2^p - 1) = 0{,}000850/3 = 2{,}83 \times 10^{-4}$. Giá trị đã cải thiện là $2{,}718565 - 0{,}000283 = 2{,}718282$. Tính từ các sai phân chưa làm tròn, nó là 2,7182818, khác $e$ một lượng $-3{,}5 \times 10^{-8}$.

(c) $(2{,}858842 - 2{,}787386)/(2{,}787386 - 2{,}752545) = 2{,}051$, nên $p = 1{,}036$. Một sai phân trung tâm có bậc 2, nên chương trình sai. Các giá trị của nó là của sai phân tiến $(e^{1 + h} - e)/h$. Có lẽ nó dùng $f(x)$ ở chỗ lẽ ra phải dùng $f(x - h)$, và chia cho $h$ thay vì $2h$.
:::

## Nội suy

::: answer exr:drv-lagrange-three
(a) $p'(x) = (f(x + h) - f(x - h))/(2h)$ và $p'' = (f(x - h) - 2f(x) + f(x + h))/h^2$. (b) $(f(x + h) - f(x))/h$.
:::

::: solution exr:drv-lagrange-three
(a) Kí hiệu $f_-$, $f_0$ và $f_+$ là ba giá trị, $t$ là biến của đa thức, và $s = t - x$. Các thừa số của @eq:drv-lagrange là

$$ L_- = \frac{s(s - h)}{2h^2}, \qquad L_0 = -\frac{(s + h)(s - h)}{h^2}, \qquad L_+ = \frac{s(s + h)}{2h^2}. $$

Đạo hàm của chúng theo $s$ là $(2s - h)/(2h^2)$, $-2s/h^2$ và $(2s + h)/(2h^2)$. Tại $s = 0$, các đạo hàm này bằng $-1/(2h)$, 0 và $1/(2h)$. Vậy $p'(x) = (f_+ - f_-)/(2h)$, tức sai phân trung tâm. Các đạo hàm cấp hai bằng $1/h^2$, $-2/h^2$ và $1/h^2$ tại mọi $s$. Vậy $p'' = (f_- - 2f_0 + f_+)/h^2$, tức sai phân cấp hai.

(b) Đường thẳng qua hai điểm có các thừa số $L_0 = (x + h - t)/h$ và $L_+ = (t - x)/h$. Hệ số góc của chúng là $-1/h$ và $1/h$, nên đường thẳng có hệ số góc $(f_+ - f_0)/h$, tức sai phân tiến.
:::

::: answer exr:drv-chebyshev-sine
(a) $\lvert w \rvert \le \big((b - a)/2\big)^{n+1} 2^{-n}$. (b) $3{,}51 \times 10^{-9}$. (c) 14 nút.
:::

::: solution exr:drv-chebyshev-sine
(a) Đặt $c = (a + b)/2$ và $r = (b - a)/2$. Một điểm của $[a; b]$ có dạng $x = c + r t$ với $t$ thuộc $[-1; 1]$, và các nút là $x_k = c + r t_k$. Mỗi thừa số của tích nút là $x - x_k = r(t - t_k)$. Vậy $w(x) = r^{n+1} \prod_k (t - t_k)$, và tích trên các nút Chebyshev không vượt quá $2^{-n}$. Từ đó $\lvert w \rvert \le r^{n+1} 2^{-n} = 2\big((b - a)/4\big)^{n+1}$.

(b) Với 11 nút, $n = 10$. Mọi đạo hàm của hàm sin đều có độ lớn không quá 1. Trên $[0; \pi]$, $b - a = \pi$, nên cận là $(\pi/2)^{11}\,2^{-10}/11! = 3{,}51 \times 10^{-9}$. Chạy `Lagrange` trên 2001 điểm cho sai số lớn nhất $4{,}4 \times 10^{-10}$, nằm trong cận.

(c) Cận $(\pi/2)^{n+1}\,2^{-n}/(n + 1)!$ bằng $1{,}39 \times 10^{-11}$ với 13 nút và $7{,}80 \times 10^{-13}$ với 14 nút. Vậy 14 nút là đủ.
:::

::: answer exr:drv-spline-decay
(a) Ở đó vế phải của @eq:drv-spline-system bằng 0. (b) $r^2 + 4r + 1 = 0$; nghiệm kia, $-3{,}73$, tăng dần khi đi xa nút $j$. (c) Các tỉ số là $-0{,}267$; $-0{,}265$ và $-0{,}25$, so với $r = -0{,}268$.
:::

::: solution exr:drv-spline-decay
(a) Khi mọi $h_i = h$, chia @eq:drv-spline-system cho $h$ ta được $m_{i-1} + 4m_i + m_{i+1} = 6(y_{i+1} - 2y_i + y_{i-1})/h^2$. Vế phải chỉ chứa $y_{i-1}$, $y_i$ và $y_{i+1}$. Cả ba đều bằng 0 trừ khi $i$ là $j$ hoặc một nút kề nó.

(b) Đặt $m_i = C r^{i - j}$ với $i > j$. Phương trình trở thành $C r^{i - j - 1}(1 + 4r + r^2) = 0$, nên $r^2 + 4r + 1 = 0$. Các nghiệm là $-2 \pm \sqrt3$, tức $-0{,}268$ và $-3{,}73$. Nghiệm thứ hai làm $m_i$ tăng 3,73 lần sau mỗi nút khi đi xa $j$. Điều kiện biên $m_n = 0$ quyết định phần của nó lớn bao nhiêu. Phần đó phải triệt tiêu $C r^{n - j}$ ở đầu mút, nên nó rất nhỏ, trừ khi ở gần đầu mút. Với $i < j$ cũng vậy, với $r^{j - i}$. Các đạo hàm cấp hai đổi dấu từ nút này sang nút kia và nhỏ đi 0,268 lần.

(c) Hệ số góc tại 50 m của spline qua nút $j$ là một tổng của $m_4$, $m_5$ và $m_6$ của spline đó. Mỗi số hạng đều có thừa số $r^{\lvert 5 - j \rvert}$, nên các trọng số nhỏ đi cùng một thừa số $r$ khi $j$ đi xa. Các tỉ số $-0{,}0215/0{,}0804 = -0{,}267$, $0{,}0057/(-0{,}0215) = -0{,}265$ và $-0{,}0014/0{,}0057 = -0{,}25$ khớp với $r = -0{,}268$. Tỉ số cuối kém chính xác hơn, vì các trọng số được làm tròn tới bốn chữ số thập phân và đầu mút tại 100 m đã ở gần.
:::

## Đạo hàm của số liệu đo

::: answer exr:drv-line-window
(a) 0,0316; 0,0134; 0,0104 và 0,0135 m/s, so với 0,0338; 0,0142; 0,0102 và 0,0127 m/s. (b) $m = 6$. (c) Hẹp hơn: $m = 5$.
:::

::: solution exr:drv-line-window
(a) Nhiễu của $\hat b$ là $\sigma/(h\sqrt{\sum k^2})$. Với $\sum k^2 = m(m + 1)(2m + 1)/3$, nhiễu này bằng 0,0316; 0,0129; 0,0074 và 0,0050 m/s với $m = 2$, 4, 6 và 8. Sai số cắt cụt của @eq:drv-line-bias có biên độ $A\omega^3 h^2 (3m^2 + 3m - 1)/30$. Căn quân phương của nó trên một chu kì bằng biên độ đó chia cho $\sqrt2$, như trong @sec:drv-noisy-data: 0,0010; 0,0034; 0,0073 và 0,0126 m/s. Hai phần độc lập với nhau, nên bình phương của chúng cộng lại. Tổng là 0,0316; 0,0134; 0,0104 và 0,0135 m/s. Đoạn kiểm thử in ra 0,0338; 0,0142; 0,0102 và 0,0127 m/s, mỗi giá trị lệch khỏi dự đoán không quá 7 phần trăm.

(b) Với $m = 3$ đến 7, các dự đoán là 0,0190; 0,0134; 0,0109; 0,0104 và 0,0114 m/s. Giá trị nhỏ nhất ở $m = 6$, tức đường thẳng qua 13 số đọc. Ở đó nhiễu và sai số cắt cụt gần bằng nhau.

(c) Giảm $\sigma$ đi một nửa thì nhiễu giảm một nửa, còn sai số cắt cụt giữ nguyên. Điểm cân bằng dời về một cửa sổ hẹp hơn. Các dự đoán với $m = 4$, 5 và 6 là 0,0073; 0,0071 và 0,0082 m/s, nên cửa sổ tốt nhất có $m = 5$, tức mười một số đọc.
:::

::: answer exr:drv-phone-sum
(a) $\mu = 0{,}2499 \pm 0{,}0005$. (b) 1,142 m/s, so với $v_\mathrm{p} = 1{,}140 \pm 0{,}010$ m/s. (c) 0,0013 m/s.
:::

::: solution exr:drv-phone-sum
(a) Coi $g = 9{,}81$ m/s² là chính xác, và lấy giá trị chưa làm tròn $a_\mathrm{f} = 2{,}4514$ m/s². Khi đó $\mu = a_\mathrm{f}/g = 0{,}2499$. Nhiễu cho $u(a_\mathrm{f}) = 0{,}005$ m/s², nên $u(\mu) = u(a_\mathrm{f})/g = 0{,}0005$. Trên một mặt bàn không nằm ngang, độ nghiêng gây ra một sai số lớn hơn.

(b) Mỗi số đọc đại diện cho gia tốc trong 0,01 s quanh nó, từ 0,005 s trước tới 0,005 s sau. Vậy tổng là độ biến thiên của tốc độ từ 0,995 s tới 1,155 s. Điện thoại đứng yên cho tới khoảng 1,02 s, nên tổng chính là tốc độ tại 1,155 s. Trong 0,005 s cuối trước 1,16 s, điện thoại chậm đi $2{,}451 \times 0{,}005 = 0{,}012$ m/s. Từ đó tốc độ tại 1,16 s là $1{,}154 - 0{,}012 = 1{,}142$ m/s. Giá trị này khớp với $v_\mathrm{p} = 1{,}140 \pm 0{,}010$ m/s tính từ đoạn trượt, và với 1,143 m/s của mô hình.

(c) Tổng chứa 16 sai số độc lập, mỗi sai số nhân với 0,01 s. Độ lệch chuẩn của nó là $0{,}01 \times 0{,}0314 \times \sqrt{16} = 0{,}0013$ m/s. Độ lệch không được biết tới $0{,}0314/\sqrt{325} = 0{,}0017$ m/s², từ 325 số đọc khi đứng yên, và trên 0,16 s nó chỉ góp thêm 0,0003 m/s. Một hiệu chia nhiễu cho một bước nhỏ, còn một tổng nhân nhiễu với một bước nhỏ. Chương 5 xây dựng tiếp trên điều đó.
:::
