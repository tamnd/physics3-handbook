---
title: Lời giải
source: content/F5-computational-physics/05-integration/solutions.md
source_hash: "ced640a6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qdr-ready
1. $\bigl[-\cos x\bigr]_0^\pi = 1 + 1 = 2$.
2. $T = h\bigl(\tfrac12 f_0 + f_1 + \dots + f_{n-1} + \tfrac12 f_n\bigr)$ với $h = (b - a)/n$ và $f_i = f(a + ih)$.
3. $0{,}54020 + (0{,}54020 - 0{,}53960)/3 = 0{,}54040$.
4. $\sqrt{N}\,\sigma$.
:::

::: answer chk:qdr-trapezoid
1. $T = 1 \times (0 + 1 + 4) = 5$ và $S = \tfrac13(0 + 4 + 8) = 4$. Giá trị chính xác là 4. Quy tắc Simpson cho kết quả đúng chính xác, vì nó đúng chính xác với mọi đa thức bậc ba. Sai số của nó chứa $f''''$, mà ở đây $f'''' = 0$.
2. $(0{,}742984 - 0{,}745866)/3 = -0{,}000961$. Sai số thật là $-0{,}000959$.
3. Bước giảm 3 lần, nên sai số giảm $3^4 = 81$ lần.
:::

::: answer chk:qdr-romberg
1. $1{,}974232 + (1{,}974232 - 1{,}896119)/3 = 2{,}000270$. Bảng cho 2,0002691699, tính từ các giá trị chưa làm tròn.
2. $T_{1,1}$ là quy tắc Simpson với 2 khoảng, vốn đúng chính xác với mọi đa thức bậc ba.
3. Các giá trị là 1, 0, 1, 0 và 1. Vậy $T = (\pi/2)(\tfrac12 + 0 + 1 + 0 + \tfrac12) = \pi$, đúng chính xác.
:::

::: answer chk:qdr-gauss
1. Với $t^2$, quy tắc cho $2 \times \tfrac13 = \tfrac23$, đúng chính xác. Với $t^4$, nó cho $2 \times \tfrac19 = \tfrac29$, trong khi giá trị đúng là $\tfrac25$.
2. $\tfrac59 \times 2 \times 0{,}6^2 = 0{,}4$, đúng chính xác, vì 4 không vượt quá $2 \times 3 - 1$.
3. Các nút là $1 \pm 1/\sqrt3$, tức là 0,42265 và 1,57735, và cả hai trọng số đều bằng 1.
:::

::: answer chk:qdr-singular
1. $\int_{\theta_0 - h}^{\theta_0} \mathrm{d}\theta/\sqrt{(\theta_0 - \theta)\sin\theta_0} = 2\sqrt{h/\sin\theta_0}$.
2. $\theta_0 = 0{,}17453$ rad, nên $P/P_0 = 1 + 0{,}030462/16 = 1{,}001904$.
3. $e^{-u/(1-u)}/(1 - u)^2$. Khi $u \to 1$, hàm mũ giảm nhanh hơn mọi lũy thừa tăng, nên hàm dưới dấu tích phân và mọi đạo hàm của nó đều tiến tới 0. Nó trơn tại $u = 1$.
:::

::: answer chk:qdr-twice
1. Từ $b t^2/2 = 1$ m, ta có $t = \sqrt{2/0{,}01}$ s $= 14$ s. Với 1 km, $t = 447$ s, khoảng 7,5 phút.
2. $\sigma_v = 0{,}05 \times \sqrt{0{,}002 \times 10}$ m/s $= 0{,}0071$ m/s và $\sigma_x = 0{,}05 \times \sqrt{0{,}002 \times 1000/3}$ m $= 0{,}041$ m.
3. Theo @eq:qdr-drift-ratio, tỉ số là $(\sqrt3/2)\sqrt{8/2} = 1{,}73$. Độ lệch nền còn dư trôi xa gấp 1,7 lần nhiễu.
:::

## Quy tắc hình thang và quy tắc Simpson

::: answer exr:qdr-predict-check
(a) $-0{,}0258$, theo @eq:qdr-trapezoid-error. (b) Quy tắc hình thang, tốt hơn khoảng 9000 lần. (c) 14 s.
:::

::: solution exr:qdr-predict-check
(a) `ExampleTrapezoid` cho $-2{,}577 \times 10^{-2}$. Sai số bậc 2 giảm 4 lần khi số khoảng tăng gấp đôi, từ $-0{,}1039$ xuống khoảng $-0{,}026$. Với giá trị trung bình của $f''$, @eq:qdr-trapezoid-error dự đoán $-\pi \times (\pi/8)^2/12 \times 2/\pi = -0{,}0257$.

(b) Với 8 khoảng, sai số hình thang là $1{,}25 \times 10^{-6}$, còn sai số Simpson là $-1{,}15 \times 10^{-2}$, lớn hơn khoảng 9000 lần. Hàm dưới dấu tích phân trơn và tuần hoàn trên đoạn.

(c) Độ trôi $b t^2/2$ đạt 1 m tại $t = \sqrt{2 \times 1/0{,}01}$ s $= 14{,}1$ s.
:::

::: answer exr:qdr-midpoint-simpson
(a) $-h^3 f''(m)/24$. (b) $(2M + T)/3$ không có số hạng bậc $h^3$. (c) Các trọng số của nó là $\tfrac{h}{6}(1, 4, 1)$ trên mỗi khoảng.
:::

::: solution exr:qdr-midpoint-simpson
(a) Quy tắc trung điểm cho $h f(m)$. Tích phân của khai triển là $h f(m) + h^3 f''(m)/24 + \dots$. Hiệu của chúng là $-h^3 f''(m)/24$, sai khác một số hạng bậc $h^5$.

(b) Một khoảng của $T$ có sai số $+h^3 f''(m)/12$, còn một khoảng của $M$ có sai số $-h^3 f''(m)/24$. Trong $2M + T$, chúng cho $-h^3 f''/12 + h^3 f''/12 = 0$. Chia cho 3 vẫn giữ đúng tích phân, vì $2 + 1 = 3$.

(c) Trên một khoảng từ $x_{i-1}$ tới $x_i$, có điểm giữa $m$, ta có $2M + T = 2h f(m) + \tfrac{h}{2}\bigl(f(x_{i-1}) + f(x_i)\bigr)$. Chia cho 3, được $\tfrac{h}{6}\bigl(f(x_{i-1}) + 4f(m) + f(x_i)\bigr)$. Với $k = h/2$, biểu thức này là $\tfrac{k}{3}(f_{i-1} + 4f_m + f_i)$, tức là một cặp khoảng của quy tắc Simpson với bước $k$.
:::

::: answer exr:qdr-simpson-estimate
(a) Số 3 của @eq:qdr-two-step thành $2^4 - 1 = 15$. (b) $+2{,}860 \times 10^{-4}$, so với sai số thật $+2{,}692 \times 10^{-4}$.
:::

::: solution exr:qdr-simpson-estimate
(a) Khi $h$ nhỏ, $S(h) \approx I + C h^4$ và $S(h/2) \approx I + C h^4/16$. Hiệu của chúng là $\tfrac{15}{16} C h^4$, gấp 15 lần sai số của $S(h/2)$. Vậy $S(h/2) - I \approx (S(h) - S(h/2))/15$.

(b) $(2{,}0045598 - 2{,}0002692)/15 = 2{,}860 \times 10^{-4}$. `ExampleTrapezoid` cho sai số thật $2{,}692 \times 10^{-4}$. Ước lượng lớn hơn 6 phần trăm, vì với 4 khoảng, số hạng bậc $h^6$ vẫn còn đáng kể.
:::

::: answer exr:qdr-root
(a) 2,74; 2,77 và 2,78, gần với $2^{1{,}5} = 2{,}83$: sai số giảm như $h^{3/2}$. (b) $\sqrt{x}$ không có đạo hàm cấp hai liên tục trên $[0; 1]$. (c) $S = \tfrac16(0 + 4 \times \tfrac14 \times 2 + 2) = \tfrac23$.
:::

::: solution exr:qdr-root
(a) Các tỉ số là $2{,}338/0{,}8536 = 2{,}74$; $0{,}8536/0{,}3085 = 2{,}77$ và $0{,}3085/0{,}1108 = 2{,}78$. Chúng tiến dần tới $2^{3/2} = 2{,}83$, nên sai số giảm như $h^{3/2}$.

(b) @eq:qdr-trapezoid-error cần $f''$ liên tục trên $[a; b]$. Ở đây $f'' = -\tfrac14 x^{-3/2}$, vô hạn tại $x = 0$. Khoảng đầu tiên chứa phần lớn sai số, và phần của nó chỉ giảm như $h^{3/2}$.

(c) Với $x = u^2$, ta có $\mathrm{d}x = 2u\,\mathrm{d}u$ và $\sqrt{x} = u$. Vậy tích phân là $\int_0^1 2u^2\,\mathrm{d}u$. Quy tắc Simpson với $h = \tfrac12$ dùng các giá trị 0, $\tfrac12$ và 2, và cho $\tfrac16(0 + 4 \times \tfrac12 + 2) = \tfrac23$. Nó đúng chính xác với một đa thức bậc hai.
:::

## Bảng Romberg và quy tắc Gauss

::: answer exr:qdr-romberg-exp
(a) Các hàng là 1,8591409; rồi 1,7539311 và 1,7188612; rồi 1,7272219, 1,7183188 và 1,7182827. (b) $8{,}9 \times 10^{-3}$; $3{,}7 \times 10^{-5}$ và $8{,}6 \times 10^{-7}$. (c) Năm giá trị.
:::

::: solution exr:qdr-romberg-exp
(a) Cột 1: $1{,}7539311 + (1{,}7539311 - 1{,}8591409)/3 = 1{,}7188612$ và $1{,}7272219 + (1{,}7272219 - 1{,}7539311)/3 = 1{,}7183188$. Cột 2: $1{,}7183188 + (1{,}7183188 - 1{,}7188612)/15 = 1{,}7182827$, tính từ các phần tử chưa làm tròn.

(b) Với $e - 1 = 1{,}7182818$, hàng cuối có các sai số $8{,}9 \times 10^{-3}$; $3{,}7 \times 10^{-5}$ và $8{,}6 \times 10^{-7}$. Mỗi cột thêm được khoảng hai chữ số.

(c) Quy tắc hình thang với 4 khoảng dùng $e^x$ tại 0; 0,25; 0,5; 0,75 và 1. Các hàng trên dùng lại những giá trị này, nên cả bảng chỉ cần năm giá trị.
:::

::: answer exr:qdr-periodic
(a) Tổng $\sum_j \cos(2\pi m j/n)$ bằng 0, trừ khi $n$ chia hết $m$, và khi đó nó bằng $n$. (b) Chỉ các số hạng với $m = n, 2n, \dots$ góp vào sai số. (c) $4\pi I_4(1) = 0{,}03440$ và $4\pi I_8(1) = 1{,}252 \times 10^{-6}$, đúng như trong bảng.
:::

::: hint exr:qdr-periodic
Ở câu (a), viết $\cos(2\pi m j/n)$ thành phần thực của $e^{2\pi i m j/n}$ rồi tính tổng của cấp số nhân. Ở câu (b), áp dụng quy tắc cho từng số hạng của chuỗi, và dùng câu (a) cho mỗi số hạng.
:::

::: solution exr:qdr-periodic
(a) Quy tắc với $h = 2\pi/n$ cho $h\sum_{j=0}^{n-1}\cos(2\pi m j/n)$; hai nửa giá trị tại 0 và $2\pi$ cộng lại thành một giá trị đầy đủ. Tổng này là phần thực của một cấp số nhân có công bội $e^{2\pi i m/n}$. Nếu $n$ không chia hết $m$, công bội đó khác 1, và tổng $n$ lũy thừa của nó bằng 0, đúng bằng tích phân chính xác. Nếu $n$ chia hết $m$, mọi số hạng đều bằng 1, và quy tắc cho $hn = 2\pi$.

(b) Quy tắc là tuyến tính, nên có thể áp dụng nó cho từng số hạng của chuỗi. Hằng số $I_0(1)$ cho đúng $2\pi I_0(1) = Z$. Một số hạng $2I_m(1)\cos m\theta$ cho 0, giá trị chính xác, trừ khi $n$ chia hết $m$. Khi đó nó cho $2\pi \times 2I_m(1)$. Sai số là tổng của các giá trị này, $4\pi\bigl(I_n(1) + I_{2n}(1) + \dots\bigr)$.

(c) $4\pi \times 0{,}0027371 = 0{,}03440$ và $4\pi \times 9{,}9606 \times 10^{-8} = 1{,}2517 \times 10^{-6}$. Các giá trị này khớp với sai số khi dùng 4 và 8 khoảng. Các số hạng $I_{2n}(1)$ nhỏ hơn rất nhiều. Vì $I_n(1)$ gần bằng $1/(2^n n!)$, sai số giảm nhanh hơn mọi lũy thừa của $1/n$.
:::

::: answer exr:qdr-gauss-three
(a) $t_1 = \sqrt{3/5}$, với các trọng số $\tfrac59$ tại $\pm t_1$ và $\tfrac89$ tại 0. (b) $P_3 = t(5t^2 - 3)/2$ bằng 0 tại 0 và tại $\pm\sqrt{3/5}$. (c) 0,24, so với $\tfrac27 = 0{,}285714$: sai số là $-0{,}045714$.
:::

::: solution exr:qdr-gauss-three
(a) Một quy tắc đối xứng đúng chính xác với mọi lũy thừa lẻ. Còn lại phải khớp $1$, $t^2$ và $t^4$, có tích phân lần lượt là 2, $\tfrac23$ và $\tfrac25$. Với trọng số $w_0$ tại 0 và $w_1$ tại $\pm t_1$:
$$ w_0 + 2w_1 = 2, \qquad 2w_1 t_1^2 = \tfrac23, \qquad 2w_1 t_1^4 = \tfrac25. $$
Chia phương trình thứ ba cho phương trình thứ hai: $t_1^2 = \tfrac35$. Khi đó $w_1 = \tfrac13/\tfrac35 = \tfrac59$, và $w_0 = 2 - \tfrac{10}9 = \tfrac89$.

(b) $P_3 = \tfrac12 t(5t^2 - 3)$ bằng 0 tại $t = 0$ và tại $t^2 = \tfrac35$.

(c) Quy tắc cho $2 \times \tfrac59 \times \bigl(\tfrac35\bigr)^3 = \tfrac{10}9 \times 0{,}216 = 0{,}24$. Tích phân bằng $\tfrac27 = 0{,}285714$. Sai số là $-0{,}045714$, vì $t^6$ có bậc 6, vượt quá $2n - 1 = 5$.
:::

::: answer exr:qdr-gauss-exp
(a) 1,7178964, với sai số $-3{,}85 \times 10^{-4}$. (b) Các cận là $-2{,}3 \times 10^{-4}$ và $-6{,}3 \times 10^{-4}$. (c) Quy tắc Gauss: sai số của quy tắc Simpson là $+5{,}79 \times 10^{-4}$.
:::

::: solution exr:qdr-gauss-exp
(a) Các nút là $\tfrac12 \pm \tfrac12/\sqrt3$, tức là 0,211325 và 0,788675, với các trọng số $\tfrac12$. Quy tắc cho $\tfrac12(e^{0{,}211325} + e^{0{,}788675}) = 1{,}7178964$. Với $e - 1 = 1{,}7182818$, sai số là $-3{,}85 \times 10^{-4}$.

(b) Với $n = 2$ và $b - a = 1$, @eq:qdr-gauss-error cho $-\tfrac{16}{5 \times 24^3} e^\xi = -2{,}31 \times 10^{-4}\, e^\xi$. Với $\xi$ trong $[0; 1]$, sai số nằm giữa $-2{,}31 \times 10^{-4}$ và $-6{,}29 \times 10^{-4}$. Sai số thật nằm trong khoảng đó.

(c) Quy tắc Simpson cho $\tfrac16(1 + 4e^{0{,}5} + e) = 1{,}7188612$, với sai số $+5{,}79 \times 10^{-4}$. Quy tắc Gauss với hai giá trị tốt hơn quy tắc Simpson với ba giá trị. Cả hai đều đúng chính xác với đa thức bậc ba, nhưng quy tắc Gauss đạt được điều đó với ít giá trị hơn vì nó tự chọn các nút.
:::

## Hàm dưới dấu tích phân vô hạn và dữ liệu

::: answer exr:qdr-small-swing
(a) $P/P_0 \approx 1 + k^2/4$. (b) $k = \sin(\theta_0/2) \approx \theta_0/2$. (c) Ở 30°, công thức cho 1,017135, thấp hơn 0,03 phần trăm. Ở 170°, nó cho 1,550, thấp hơn 36 phần trăm.
:::

::: solution exr:qdr-small-swing
(a) Với $k$ nhỏ, $(1 - k^2\sin^2\varphi)^{-1/2} \approx 1 + \tfrac12 k^2\sin^2\varphi$. Giá trị trung bình của $\sin^2\varphi$ trên $[0; \pi/2]$ là $\tfrac12$. Vậy tích phân gần bằng $\tfrac{\pi}{2}(1 + k^2/4)$, và $P/P_0 \approx 1 + k^2/4$.

(b) Với $\theta_0$ nhỏ, $k = \sin(\theta_0/2) \approx \theta_0/2$, nên $k^2/4 \approx \theta_0^2/16$.

(c) Ở 30°, $\theta_0 = 0{,}5236$ rad, và $1 + \theta_0^2/16 = 1{,}017135$. Giá trị này thấp hơn $2{,}7 \times 10^{-4}$, tức là 0,03 phần trăm. Ở 170°, $\theta_0 = 2{,}967$ rad, và công thức cho 1,550, thấp hơn 36 phần trăm. Gần điểm cao nhất, con lắc đi rất chậm, và không chuỗi ngắn nào theo $k$ theo kịp điều đó.
:::

::: answer exr:qdr-tail
(a) Mỗi bước hạ lũy thừa của $x$ đi một bậc. (b) Với $x$ lớn, $e^x - 1$ gần bằng $e^x$. Công thức nhỏ hơn phần đuôi. (c) $L = 21{,}3$.
:::

::: solution exr:qdr-tail
(a) $\int_L^\infty x^3 e^{-x}\,\mathrm{d}x = L^3 e^{-L} + 3\int_L^\infty x^2 e^{-x}\,\mathrm{d}x$. Thêm hai bước nữa cho $3L^2 e^{-L} + 6L e^{-L} + 6e^{-L}$, nên tổng là $(L^3 + 3L^2 + 6L + 6)e^{-L}$.

(b) $x^3/(e^x - 1) = x^3 e^{-x}/(1 - e^{-x})$. Với $x \ge L$, mẫu số nằm giữa $1 - e^{-L}$ và 1. Vậy phần đuôi lớn hơn công thức, chênh một phần cỡ $e^{-L}$.

(c) $10^{-6}$ lần tích phân là $6{,}5 \times 10^{-6}$. Công thức cho $1{,}9 \times 10^{-5}$ tại $L = 20$ và $2{,}5 \times 10^{-7}$ tại $L = 25$. Phương pháp chia đôi cho $L = 21{,}3$.
:::

::: answer exr:qdr-offset-budget
(a) 0,3673 m, chênh với số đo bằng thước 0,0043 m, tức là 1,8 lần độ bất định chuẩn tổng hợp. (b) 0,56 s. (c) $u(x) = 0{,}012$ m.
:::

::: solution exr:qdr-offset-budget
(a) Độ lệch nền cộng thêm $\hat b T^2/2 = 0{,}01626 \times 0{,}75^2/2 = 0{,}0046$ m. Khoảng tích phân sẽ cho 0,3673 m. Hiệu so với 0,363 m là 0,0043 m, so với độ bất định tổng hợp 0,0024 m. Đó là một chênh lệch bằng 1,8 lần độ bất định chuẩn, một dấu hiệu cảnh báo nhưng chưa phải bằng chứng. Tốt hơn là nên loại bỏ độ lệch nền.

(b) Tỉ số @eq:qdr-drift-ratio bằng 1 khi $t/T_\mathrm{r} = \tfrac43$. Vậy $T_\mathrm{r} = \tfrac34 \times 0{,}75$ s $= 0{,}56$ s. 3,25 s đứng yên trong bản ghi lớn hơn thế nhiều.

(c) Độ lệch nền còn dư cho $0{,}00174 \times 3^2/2 = 0{,}0078$ m, còn nhiễu cho $0{,}0314 \times \sqrt{0{,}01 \times 27/3} = 0{,}0094$ m. Cộng bình phương, $u(x) = 0{,}012$ m. Tỉ số @eq:qdr-drift-ratio là $(\sqrt3/2)\sqrt{3/3{,}25} = 0{,}83$, nên hai độ trôi gần bằng nhau. Một cú đẩy dài cần thời gian đứng yên dài hơn.
:::

::: answer exr:qdr-noise-density
(a) $\sigma_v = \sigma_1\sqrt{t}$ và $\sigma_x = \sigma_1\sqrt{t^3/3}$. (b) $\sigma_1 = 0{,}00314$ m/s$^{3/2}$. (c) Với cùng một cảm biến, đọc nhiều hơn vẫn cho cùng một nhiễu vị trí.
:::

::: hint exr:qdr-noise-density
Đặt $\sigma = \sigma_1/\sqrt{\Delta t}$ vào cả hai công thức, và xem $\Delta t$ đi đâu. Ở câu (b), điện thoại đọc sau mỗi 0,01 s.
:::

::: solution exr:qdr-noise-density
(a) Đặt $\sigma = \sigma_1/\sqrt{\Delta t}$ vào @eq:qdr-noise-v: $\sigma_v = \sigma_1\sqrt{t}$. Đặt vào @eq:qdr-noise-x: $\sigma_x = \sigma_1\sqrt{t^3/3}$. Không biểu thức nào chứa $\Delta t$.

(b) $\sigma_1 = \sigma\sqrt{\Delta t} = 0{,}0314 \times 0{,}1 = 0{,}00314$ m/s$^{3/2}$.

(c) Đọc nhanh hơn cho nhiều số đọc hơn, nhưng mỗi số đọc nhiễu hơn, và tích phân vẫn như cũ. Độ lệch nền cũng không bị ảnh hưởng. Chỉ một cảm biến tốt hơn, một thời gian đứng yên dài hơn, hay một lúc đứng yên đã biết trong khi chuyển động mới giảm được độ trôi.
:::
