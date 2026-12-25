---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/solutions.md
source_hash: "0d03026b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsl-ready
1. $f_{rr} = 2\cos 2\varphi$, $f_r/r = 2\cos 2\varphi$ và $f_{\varphi\varphi}/r^2 = -4\cos 2\varphi$, cộng lại bằng không. Trong tọa độ Descartes $f = x^2 - y^2$, và $2 - 2 = 0$.
2. $f_1 = \qty{285}{m/s}/(2 \times \qty{0.65}{m}) = \qty{219}{Hz}$, rồi \qty{438}{Hz} và \qty{658}{Hz}.
3. $1 - 1{,}4458 + 0{,}5226 - 0{,}0840 = -0{,}0072$, gần không; thêm số hạng thì càng gần hơn.
4. $p = x$, $q = 4/x$ và $w = x$, với $\lambda$ ở đúng chỗ của nó. Hai mode trực giao với hàm trọng $x$.
5. $t = \ln 10/\lambda = \qty{1150}{s}$, khoảng \qty{19}{min}.
:::

::: answer chk:bsl-cylinder
1. $\Phi$ phải bằng không tại $\varphi = 0$ và tại $\varphi = \pi/2$, nên $\Phi = \sin 2m\varphi$ với $m = 1, 2, \dots$.
2. Độ lõm tỉ lệ với lực, nên nó tăng gấp đôi, thành \qty{4.6}{mm}.
3. Với $n = 0$ và $k = 0$, phương trình là $(rR')' = 0$. $R = 1$ cho $0$, còn $R = \ln r$ cho $rR' = 1$, một hằng số. Tổng $\ln r - \ln a = \ln(r/a)$ bằng không ở vành. Nó vô hạn ở tâm, nên một lực hữu hạn phải trải ra trên một ngón tay có kích thước nào đó.
:::

::: answer chk:bsl-functions
1. $J_1 = x/2 - x^3/16 + x^5/384 - \dots$. Đạo hàm của $J_0 = 1 - x^2/4 + x^4/64 - x^6/2304$ là $-x/2 + x^3/16 - x^5/384$, tức $-J_1$.
2. $J_0(20) \approx \sqrt{2/(20\pi)}\,\cos(20 - \pi/4) = 0{,}1667$, thấp hơn $0{,}1670$ \qty{0.2}{\%}. $j_{1,3} \approx 3{,}25\pi = 10{,}210$, so với $10{,}1735$.
3. $Y_n$ vô hạn ở tâm, mà tâm là một phần của mặt trống. Một mặt trống có lỗ ở giữa không chứa $r = 0$, nên nó có thể dùng thêm $Y_n$.
:::

::: answer chk:bsl-drum
1. $f$ tỉ lệ với $\sqrt{S}$, nên $S$ phải tăng theo hệ số $(262/224)^2 = 1{,}37$, tức \qty{37}{\%}.
2. Hai đường kính và hai đường tròn, tại $r = (5{,}1356/11{,}6198)\,a = 0{,}442\,a$ và $(8{,}4172/11{,}6198)\,a = 0{,}724\,a$.
3. Chỉ mode $(0, 2)$ im lặng. Năm mode còn lại đều ngân, mỗi mode xoay sao cho điểm bị gõ nằm trên một đỉnh của $\cos n\varphi$.
:::

::: answer chk:bsl-chain-cylinder
1. $f_1 = (2{,}4048/4\pi)\sqrt{9{,}81/1{,}20} = \qty{0.547}{Hz}$ và $f_2 = 2{,}295f_1 = \qty{1.256}{Hz}$.
2. Thời gian tỉ lệ với $a^2$, nên lâu gấp bốn lần: khoảng \qty{275}{min}, tức bốn tiếng rưỡi.
3. $J_0(j_{0,1}r/a)$ chỉ bằng $1$ ở tâm và giảm về không ở vành. Để khớp trung bình với một trạng thái đầu phẳng, nó phải bắt đầu trên $1$. Các mode cao hơn sau đó kéo tâm về lại $\theta_0$; hệ số của chúng đổi dấu xen kẽ.
:::

## Phần mở đầu

::: answer exr:bsl-predict-check
(a) $J_n(0) = 0$ với $n \ge 1$. (b) $2{,}33$. (c) $0{,}147$. (d) Đường tròn nút của nó ở $0{,}436\,a$ đi qua gần H.
:::

::: solution exr:bsl-predict-check
(a) Mọi mode có $n \ge 1$ đều chứa thừa số $J_n(j_{n,k}r/a)$, bằng không tại $r = 0$. Theo @eq:bsl-strike, gõ đúng vào một điểm nút thì mode ấy không nhận được phần nào. (b) Ở tâm $\psi(0) = 1$ với cả hai mode. Các tích phân là $\pi a^2J_1(j)^2$ với $n = 0$, nên tỉ số là $J_1(2{,}4048)^2/J_1(5{,}5201)^2 = 0{,}2695/0{,}1158 = 2{,}33$. (c) Giờ các tử số là $J_0(2{,}7601)^2 = 0{,}0284$ và $J_0(1{,}2024)^2 = 0{,}4488$. Tỉ số là $(0{,}0284/0{,}1158)/(0{,}4488/0{,}2695) = 0{,}147$. (d) $\psi_{0,2}$ bằng không tại $0{,}436\,a$, nên tại $0{,}5\,a$ nó vẫn còn nhỏ. Gõ ở C chỉ làm $(0, 1)$ và $(0, 2)$ ngân. Gõ ở H làm cả sáu mode ngân, trong đó $(0, 2)$ yếu.
:::

## Những bài toán tròn

::: answer exr:bsl-head-press
(a) $\Delta u = (F/2\pi S)\ln(7/3)$. (b) $S = \qty{2.0e3}{N/m}$. (c) \qty{2.1}{mm}. (d) Hiệu không phụ thuộc vào vị trí số không của đồng hồ.
:::

::: solution exr:bsl-head-press
(a) Độ lõm tại $r$ là $(F/2\pi S)\ln(a/r)$, nên hiệu giữa \qty{3}{cm} và \qty{7}{cm} là $(F/2\pi S)\ln(7/3)$, không chứa $a$. (b) $S = \qty{15}{N}\times 0{,}847/(2\pi\times\qty{1.0e-3}{m}) = \qty{2.0e3}{N/m}$. (c) $(15/(2\pi\times 2023))\ln(18/3) = \qty{2.11e-3}{m}$, khớp với số đọc. (d) Đồng hồ đọc từ một số không khó đặt trên một mặt cong đang chịu lực. Lấy hiệu thì số không ấy triệt tiêu, và không cần đến bán kính của đồng xu hay của vành.
:::

## Các hàm Bessel

::: answer exr:bsl-series-check
(a) Mọi lũy thừa đều triệt tiêu. (b), (c) Hai chuỗi khớp nhau từng số hạng.
:::

::: solution exr:bsl-series-check
(a) Với $y = 1 - x^2/4 + x^4/64$, $x^2y'' = -x^2/2 + 3x^4/16$ và $xy' = -x^2/2 + x^4/16$. Ngoài ra $x^2y = x^2 - x^4/4 + x^6/64$. Các số hạng $x^2$ cho $-\tfrac{1}{2} - \tfrac{1}{2} + 1 = 0$. Các số hạng $x^4$ cho $\tfrac{3}{16} + \tfrac{1}{16} - \tfrac{1}{4} = 0$. Số hạng $x^6$ cần số hạng tiếp theo của $J_0$. (b) Số hạng $(-1)^j(x/2)^{2j}/(j!)^2$ có đạo hàm $(-1)^j(x/2)^{2j-1}/\bigl(j!\,(j - 1)!\bigr)$. Đặt $j = i + 1$, ta được $-(-1)^i(x/2)^{2i+1}/\bigl(i!\,(i + 1)!\bigr)$, tức trừ số hạng thứ $i$ của $J_1$. (c) $xJ_1 = \sum(-1)^j\,2(x/2)^{2j+2}/\bigl(j!\,(j + 1)!\bigr)$. Đạo hàm của nó là $\sum(-1)^j\,2(j + 1)(x/2)^{2j+1}/\bigl(j!\,(j + 1)!\bigr) = x\sum(-1)^j(x/2)^{2j}/(j!)^2 = xJ_0$.
:::

::: answer exr:bsl-zeros-estimate
(a) $5{,}498$, $14{,}923$ và $7{,}069$, cao hơn giá trị đúng \qty{7.1}{\%}, \qty{0.9}{\%} và \qty{10.8}{\%}. (b) Các không điểm của $J_0$ và $J_1$ từ $k = 2$ trở đi, và $j_{2,4}$. (c) Phần hiệu chỉnh cho hàm cosin tăng theo $n^2/x^2$.
:::

::: solution exr:bsl-zeros-estimate
(a) $(1 + 1 - \tfrac{1}{4})\pi = 5{,}498$ so với $5{,}1356$; $(4 + 1 - \tfrac{1}{4})\pi = 14{,}923$ so với $14{,}796$; $(1 + \tfrac{3}{2} - \tfrac{1}{4})\pi = 7{,}069$ so với $6{,}3802$. (b) Sai không quá \qty{1}{\%} là $j_{0,2}$ tới $j_{0,4}$ (từ $-0{,}40$ tới $-0{,}09$ phần trăm), $j_{1,2}$ tới $j_{1,4}$ (từ $+0{,}76$ tới $+0{,}21$ phần trăm) và $j_{2,4}$ ($+0{,}86$ phần trăm). (c) Dạng xa đến từ $v'' + \bigl(1 - (n^2 - \tfrac{1}{4})/x^2\bigr)v = 0$ khi bỏ phân số. Với $n$ lớn hơn, phân số lớn hơn tại cùng $x$, mà các không điểm đầu của cấp lớn hơn chỉ nằm ở $x$ lớn hơn một chút.
:::

::: answer exr:bsl-half-order
(a) $\Gamma(\tfrac{3}{2}) = \tfrac{1}{2}\sqrt{\pi}$ và $\Gamma(\tfrac{5}{2}) = \tfrac{3}{4}\sqrt{\pi}$. (b) $\sqrt{2x/\pi}\,(1 - x^2/6 + x^4/120)$. (c) Các số hạng chứa $v'$ triệt tiêu.
:::

::: solution exr:bsl-half-order
(a) $\Gamma(s + 1) = s\Gamma(s)$ cho $\Gamma(\tfrac{3}{2}) = \tfrac{1}{2}\Gamma(\tfrac{1}{2})$ và $\Gamma(\tfrac{5}{2}) = \tfrac{3}{2}\Gamma(\tfrac{3}{2})$. Ngoài ra $\Gamma(\tfrac{7}{2}) = \tfrac{15}{8}\sqrt{\pi}$. (b) Số hạng $j = 0$ là $(x/2)^{1/2}/\Gamma(\tfrac{3}{2}) = \sqrt{2x/\pi}$. Số hạng $j = 1$ là $-(x/2)^{5/2}/\Gamma(\tfrac{5}{2})$, bằng $-x^2/6$ nhân số hạng đầu. Số hạng $j = 2$ là $(x/2)^{9/2}/\bigl(2\,\Gamma(\tfrac{7}{2})\bigr)$, bằng $x^4/120$ nhân số hạng đầu. Và $\sqrt{2/(\pi x)}\,\sin x = \sqrt{2x/\pi}\,(1 - x^2/6 + x^4/120 - \dots)$. (c) $y' = x^{-1/2}v' - \tfrac{1}{2}x^{-3/2}v$ và $y'' = x^{-1/2}v'' - x^{-3/2}v' + \tfrac{3}{4}x^{-5/2}v$. Khi đó $x^2y'' + xy' + (x^2 - n^2)y = x^{3/2}v'' + (\tfrac{1}{4} + x^2 - n^2)x^{-1/2}v$. Chia cho $x^{3/2}$.
:::

::: hint exr:bsl-sector
Dùng phương pháp Newton cho $g(x) = \sin x - x\cos x$, với $g'(x) = x\sin x$, bắt đầu từ $x = 4{,}5$.
:::

::: answer exr:bsl-sector
(a) $\nu = \tfrac{3}{2}, 3, \tfrac{9}{2}, \dots$. (b) $4{,}4934$. (c) $1{,}869$.
:::

::: solution exr:bsl-sector
(a) $\Phi'' = -\nu^2\Phi$ với $\Phi(0) = 0$ cho $\Phi = \sin\nu\varphi$. Cạnh kia đòi $\sin(2\pi\nu/3) = 0$, nên $\nu = 3m/2$. Phần theo bán kính khi đó thỏa mãn @eq:bsl-bessel cấp $\nu$, và chỉ $J_\nu$ hữu hạn ở đỉnh góc. (b) $J_{3/2}$ bằng không ở nơi $\sin x = x\cos x$, tức $\tan x = x$. Phương pháp Newton từ $4{,}5$ cho $g = -0{,}02895$, $g' = -4{,}3989$ và $x = 4{,}49342$. Thêm một bước nữa cho $4{,}49341$, nên không điểm là $4{,}4934$. (c) Mode thấp nhất của miếng quạt có $m = 1$ và $ka = 4{,}4934$. Tỉ số tần số là $4{,}4934/2{,}4048 = 1{,}869$. Miếng quạt nhỏ hơn và bị giữ trên nhiều cạnh hơn, nên nó cao hơn.
:::

::: hint exr:bsl-annulus
Ở câu (c), viết hai hàm cosin và hai hàm sin với các góc $\alpha = kb - \pi/4$ và $\beta = ka - \pi/4$, rồi dùng $\sin(\beta - \alpha)$.
:::

::: answer exr:bsl-annulus
(a) Tâm không thuộc vành khăn. (b) Hai mép cho hai phương trình theo $A$ và $B$. (c) Biểu thức trong ngoặc là $\sin k(a - b)$. (d) $k = \pi/(a - b) = \qty{41.89}{m^{-1}}$, cao hơn giá trị chính xác \qty{0.6}{\%}. (e) Trên vành khăn, các hàm Bessel gần với các hàm sin theo $r$.
:::

::: solution exr:bsl-annulus
(a) $Y_0$ chỉ vô hạn tại $r = 0$, nằm trong lỗ. Hai mép cho hai điều kiện, và cần hai hằng số để thỏa mãn chúng. (b) $AJ_0(kb) + BY_0(kb) = 0$ và $AJ_0(ka) + BY_0(ka) = 0$ có nghiệm khác $A = B = 0$ chỉ khi định thức $J_0(kb)Y_0(ka) - J_0(ka)Y_0(kb)$ bằng không. (c) Với các dạng xa, định thức là $\bigl(2/(\pi k\sqrt{ab})\bigr)(\cos\alpha\sin\beta - \cos\beta\sin\alpha) = \bigl(2/(\pi k\sqrt{ab})\bigr)\sin(\beta - \alpha)$, và $\beta - \alpha = k(a - b)$. (d) $k = \pi/\qty{0.075}{m} = \qty{41.89}{m^{-1}}$, so với $41{,}64$. (e) Ở mode này $kb = 3{,}1$, đã nằm trong khoảng mà @eq:bsl-large đúng khá tốt. Mode gần với $\sin\bigl(k(r - b)\bigr)/\sqrt{r}$, một hình dạng của dây đàn nhân với một thừa số đổi chậm làm nó cao hơn một chút ở gần mép trong.
:::

## Các mode của trống

::: answer exr:bsl-tuning
(a) $S = \qty{1.17e3}{N/m}$. (b) \qty{234}{Hz} và \qty{337}{Hz}. (c) \qty{12.2}{\%}.
:::

::: solution exr:bsl-tuning
(a) $f = j_{0,1}\sqrt{S/\sigma}/(2\pi a)$ cho $S = \sigma(2\pi af/j_{0,1})^2 = 0{,}26 \times (2\pi \times 0{,}175 \times 147/2{,}4048)^2 = \qty{1.17e3}{N/m}$. (b) $147 \times 1{,}593 = \qty{234}{Hz}$ và $147 \times 2{,}295 = \qty{337}{Hz}$. (c) $f$ tỉ lệ với $\sqrt{S}$, nên $S$ phải tăng theo hệ số $2^{1/6} = 1{,}122$.
:::

::: answer exr:bsl-patterns
(a) (a) là $(2, 2)$, (b) là $(0, 2)$, (c) là $(3, 1)$ và (d) là $(1, 3)$. (b) (b), (c), (a), (d). (c) $0{,}610\,a$; $0{,}436\,a$; không có; $0{,}377\,a$ và $0{,}690\,a$.
:::

::: solution exr:bsl-patterns
(a) Số đường kính là $n$, số đường tròn là $k - 1$. (b) Các không điểm là $j_{0,2} = 5{,}5201$, $j_{3,1} = 6{,}3802$, $j_{2,2} = 8{,}4172$ và $j_{1,3} = 10{,}1735$. (c) Các đường tròn nằm ở các không điểm trước chia cho không điểm cuối: $5{,}1356/8{,}4172 = 0{,}610$, $2{,}4048/5{,}5201 = 0{,}436$, và $3{,}8317/10{,}1735 = 0{,}377$ cùng $7{,}0156/10{,}1735 = 0{,}690$.
:::

::: answer exr:bsl-strike-point
(a) $r_0 = 0{,}436\,a$. (b) $E \propto (j_{n,1}r_0/2a)^{2n}$. (c) Mode $(3, 1)$, với $n = 3$ lớn nhất.
:::

::: solution exr:bsl-strike-point
(a) Trên đường tròn nút của $(0, 2)$, tại $(2{,}4048/5{,}5201)\,a$. (b) Gần tâm $\psi_{n,1}(r_0) \approx (j_{n,1}r_0/2a)^n/n!$, còn mẫu số của @eq:bsl-strike không phụ thuộc $r_0$. Vậy $E$ tăng như $r_0^{2n}$. (c) Tại $a/4$, năng lượng chia cho năng lượng của $(0, 1)$ là $0{,}73$, $0{,}18$, $0{,}94$, $0{,}038$ và $2{,}43$ cho $(1, 1)$, $(2, 1)$, $(0, 2)$, $(3, 1)$ và $(1, 2)$. Mode $(3, 1)$ mang $r_0^6$ và yếu nhất. Mode $(1, 2)$ mạnh, vì điểm gõ nằm gần đỉnh của nó bên trong đường tròn nút.
:::

## Sợi xích và cái lon

::: answer exr:bsl-chain-drum
(a) $c^2 = ga^2/(4L)$. (b) \qty{35.9}{cm}. (c) Cao hơn đầu dưới \qty{6.18}{cm} và \qty{32.55}{cm}, như ở Chương 8.
:::

::: solution exr:bsl-chain-drum
(a) Với $x = Lr^2/a^2$, $\mathrm{d}x = (2Lr/a^2)\,\mathrm{d}r$, nên $\partial_x = (a^2/2Lr)\,\partial_r$ và $x\,\partial_xu = \tfrac{1}{2}r\,u_r$. Khi đó $\partial_x(x\,\partial_xu) = (a^2/4L)(1/r)(r\,u_r)_r$, và @eq:stl-chain trở thành $u_{tt} = (ga^2/4L)(1/r)(r\,u_r)_r$. (b) $L = g\bigl(j_{0,1}/(4\pi f)\bigr)^2 = 9{,}81 \times 0{,}0366 = \qty{0.359}{m}$. (c) Mode 3 là $J_0(8{,}6537\sqrt{x/L})$, bằng không ở nơi $8{,}6537\sqrt{x/L}$ là $2{,}4048$ hoặc $5{,}5201$. Khi đó $x = 0{,}0772\,L = \qty{6.18}{cm}$ và $x = 0{,}4069\,L = \qty{32.55}{cm}$.
:::

::: answer exr:bsl-hot-dog
(a) Khoảng \qty{260}{s}, tức bốn phút rưỡi. (b) Nó bằng $2\times10^{-4}$, so với $0{,}32$. (c) Lâu gấp bốn lần, khoảng \qty{17}{min}.
:::

::: solution exr:bsl-hot-dog
(a) $a = \qty{1.1}{cm}$, và tâm phải thu hẹp khoảng chênh từ $95$ xuống \qty{30}{°C}. Vậy $30/95 = 1{,}602\,e^{-5{,}783\,Dt/a^2}$ và $Dt/a^2 = \ln(5{,}073)/5{,}783 = 0{,}281$. Với $a^2/D = \qty{931}{s}$, $t = \qty{261}{s}$. Xúc xích đã nấu chín thường được hâm trong nước sôi khoảng năm phút, khớp với kết quả. (b) $1{,}065\,e^{-30{,}47 \times 0{,}281} = 2{,}0\times10^{-4}$. (c) Thời gian tỉ lệ với $a^2$: \qty{1045}{s}.
:::

::: answer exr:bsl-finite-can
(a) Hai thừa số thỏa mãn phương trình nhiệt của riêng chúng. (b) Khoảng \qty{63}{min}. (c) Khoảng \qty{5}{min}.
:::

::: solution exr:bsl-finite-can
(a) Gọi $C(r, t)$ là nghiệm của hình trụ dài và $P(z, t)$ là nghiệm của tấm phẳng, mỗi nghiệm bắt đầu ở $1$ và bằng không trên biên của nó. Khi đó $(CP)_t = C_tP + CP_t = D(\nabla_r^2C)P + DC\,P_{zz} = D\nabla^2(CP)$. Tích này bằng không trên mặt bên và hai đầu, và bắt đầu ở $1$. Vậy $\theta = \theta_0CP$. (b) Hai tốc độ tắt là $5{,}783D/a^2 = \qty{6.34e-4}{s^{-1}}$ và $\pi^2D/H^2 = \qty{1.16e-4}{s^{-1}}$. Khi đó $6/51 = 1{,}602 \times 1{,}273\,e^{-(\qty{7.50e-4}{s^{-1}})t}$, nên $t = \ln(17{,}34)/\qty{7.50e-4}{s^{-1}} = \qty{3810}{s}$, tức \qty{63}{min}. Chuỗi đầy đủ cho \qty{63.2}{min}. (c) $69 - 63$, khoảng năm phút.
:::
