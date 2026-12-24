---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/solutions.md
source_hash: "06285617"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgd-ready
1. Với $r\cos\theta$, phần bán kính là $(1/r^2)(r^2\cos\theta)' = 2\cos\theta/r$, còn phần góc là $(1/(r^2\sin\theta))(-r\sin^2\theta)' = -2\cos\theta/r$. Với $\cos\theta/r^2$, hai phần là $2\cos\theta/r^4$ và $-2\cos\theta/r^4$. Cả hai tổng đều bằng không.
2. $(1 - x^2)X' = \tfrac{1}{2}(-15x^4 + 18x^2 - 3)$, có đạo hàm là $-30x^3 + 18x$. Cộng thêm $12P_3 = 30x^3 - 18x$ thì được không.
3. $1 - \tfrac{1}{2}u + \tfrac{3}{8}u^2$.
4. Giá trị chính xác là $\qty{8.9876e9}{N.m^2/C^2}\times\qty{1.0e-9}{C}\times(1/\qty{0.195}{m} - 1/\qty{0.205}{m}) = \qty{2.2483}{V}$. Công thức lưỡng cực cho $kp/r^2 = \qty{2.2469}{V}$, thấp hơn \qty{0.06}{\%}.
5. $c_n = \int_{-1}^{1} f X_n\,\mathrm{d}x \big/ \int_{-1}^{1} X_n^2\,\mathrm{d}x$.
:::

::: answer chk:lgd-spherical
1. $r^3$ và $r^{-4}$. Chỉ $r^3$ hữu hạn tại tâm.
2. Có, ở mọi nơi trừ tâm. $r^2P_2$ là nghiệm ở mọi nơi, còn $1/r$ là nghiệm khi $r > 0$.
3. $\nu(\nu + 1) = 3$ cho $\nu = 1{,}303$, không phải số nguyên. Nghiệm hữu hạn tại một cực sẽ vô hạn tại cực kia.
:::

::: answer chk:lgd-polynomials
1. $4P_4 = 7xP_3 - 3P_2 = \tfrac{1}{2}(35x^4 - 30x^2 + 3)$, nên $P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3)$.
2. Bằng $1$. Tại $x = 1$ vế trái là $1/(1 - t) = 1 + t + t^2 + t^3 + \dots$, và $P_3(1) = 1$.
3. $c_0 = \tfrac{1}{3}$ và $c_2 = \tfrac{2}{3}$, vì $x^2 = \tfrac{1}{3} + \tfrac{2}{3}P_2$.
:::

::: answer chk:lgd-multipoles
1. $Q_0 = 0$ và $Q_1 = 0$, nhưng $Q_2 = -2qd^2$. Tứ cực chiếm ưu thế, và điện thế giảm như $1/r^3$.
2. Lưỡng cực. Một mét là xa so với kích thước nam châm, và mỗi số hạng bậc cao hơn mang thêm một thừa số kích thước chia khoảng cách.
3. Điểm đó nằm trong mặt cầu $r = d$ đi qua hai điện tích ngoài. Ở đó $d^2/r^2 = 4$, và chuỗi cấp số nhân phân kì.
:::

::: answer chk:lgd-spheres
1. $\ell = 0$ và $\ell = 2$, vì $\cos^2\theta = \tfrac{1}{3} + \tfrac{2}{3}P_2$.
2. \qty{600}{V/m} tại P và $0$ tại Q.
3. $-qa/d = \qty{-0.05}{nC}$, tức \qty{-50}{pC}.
:::

::: answer chk:lgd-harmonics
1. Năm, bằng bậc. Hai đường là vĩ tuyến, $\ell - m = 2$, và ba đường là vòng tròn lớn qua hai cực.
2. $3 + 5 + \dots + 21 = 10 \times 12 = 120$.
3. $g/0{,}489 = 2{,}05\,g$, vì $g\cos\theta = c\,Y_1^0 = 0{,}489\,c\cos\theta$.
:::

::: answer chk:lgd-earth
1. Số hạng $n = 0$ sẽ là một đơn cực, tức một từ tích. Chưa ai tìm thấy từ tích, và thông lượng của $\mathbf{B}$ ra khỏi mọi mặt kín đều bằng không.
2. Mạnh hơn. Với $g_1^1$ và $h_1^1$ nhỏ như cũ, $B_0$ khi đó cỡ \qty{31.5}{\mu T} hoặc hơn, so với \qty{29.7}{\mu T} năm 2025.
3. Tại $i = \qty{90}{°}$, tức quỹ đạo cực, nơi $\cos i = 0$.
:::

::: answer chk:lgd-compass-lab
1. $X = \tfrac{1}{2}(30{,}0 + 34{,}0) = \qty{32.0}{\mu T}$, và độ lệch là $\tfrac{1}{2}(30{,}0 - 34{,}0) = \qty{-2.0}{\mu T}$.
2. Độ nghiêng làm quay hệ trục của điện thoại. Phép quay đổi một phần $H$ lấy một phần $Z$, nhưng giữ nguyên độ dài $F$ của vectơ.
3. Ứng dụng la bàn đọc chính từ kế ấy, với cùng độ lệch. Tấm ván ngắm theo nó sẽ mang đúng sai số mà bài thực hành định đo.
:::

## Phần mở đầu

::: answer exr:lgd-predict-check
(a) $3E_0$ tại P và $0$ tại Q. (b) Cả hai số hạng là nghiệm dạng $rP_1$ và $P_1/r^2$; $\partial\phi/\partial r = U(1 - a^3/r^3)\cos\theta$ bằng không tại $r = a$. (c) $0$ tại P và $1{,}5U$ tại Q. (d) Kim loại cố định điện thế trên mặt; quả cầu chặn dòng nước chảy xuyên qua nó.
:::

::: solution exr:lgd-predict-check
(a) Theo @eq:lgd-ball-sigma, điện trường ngay sát bên ngoài là $3E_0\cos\theta$. Tại P, $\theta = 0$, và điện trường bằng $3E_0$. Tại Q, $\theta = \qty{90}{°}$, và điện trường bằng không.

(b) $\phi$ bằng $U\,rP_1 + \tfrac{1}{2}Ua^3P_1/r^2$, tổng của hai số hạng trong @eq:lgd-axial, nên $\nabla^2\phi = 0$. Vận tốc xuyên tâm là $\partial\phi/\partial r = U(1 - a^3/r^3)\cos\theta$, bằng không trên $r = a$ với mọi $\theta$. Không có nước chảy xuyên qua quả cầu.

(c) Trên mặt cầu, vận tốc nằm hoàn toàn dọc theo mặt: $(1/r)\,\partial\phi/\partial\theta = -U(1 + a^3/(2r^3))\sin\theta$, bằng $-1{,}5U\sin\theta$ tại $r = a$. Tại P tốc độ bằng $0$; tại Q tốc độ bằng $1{,}5U$.

(d) Cả hai đều tuân theo phương trình Laplace với số hạng $P_1$ ở xa, nhưng điều kiện trên quả cầu thì khác nhau. Trên kim loại điện thế cố định, nên điện trường không có thành phần dọc mặt và gặp mặt theo góc vuông. Với nước, vận tốc không có thành phần xuyên qua mặt, nên nước chảy dọc theo mặt. Số hạng lưỡng cực đổi dấu và độ lớn, $-a^3$ so với $+a^3/2$, và thừa số $3$ tại P trở thành $1{,}5$ tại Q.
:::

::: answer exr:lgd-earth-ratio
(a) $2B_0$ so với $B_0$. (b) \qty{29.733}{\mu T} trên xích đạo của lưỡng cực và \qty{59.466}{\mu T} tại hai cực. (c) $3{,}02$; từ trường yếu nhất thấp hơn của lưỡng cực \qty{25.7}{\%}, từ trường mạnh nhất cao hơn \qty{12.1}{\%}. (d) Đầu yếu.
:::

::: solution exr:lgd-earth-ratio
(a) Tại một cực $\cos^2\theta = 1$ và $B = B_0\sqrt{4} = 2B_0$. Trên xích đạo $\cos\theta = 0$ và $B = B_0$.

(b) Từ trường yếu nhất là $B_0 = \qty{29.733}{\mu T}$, dọc khắp xích đạo của lưỡng cực, và mạnh nhất là $2B_0 = \qty{59.466}{\mu T}$ tại hai cực của nó.

(c) Tỉ số là $66{,}644/22{,}094 = 3{,}02$. Từ trường yếu nhất bằng $22{,}094/29{,}733 = 0{,}743$ lần của lưỡng cực, thấp hơn \qty{25.7}{\%}. Từ trường mạnh nhất bằng $66{,}644/59{,}466 = 1{,}121$ lần của lưỡng cực, cao hơn \qty{12.1}{\%}.

(d) Đầu yếu, lệch \qty{25.7}{\%} so với \qty{12.1}{\%}. Tính theo micrôtesla, hai độ lệch gần nhau, \qty{7.6}{\mu T} và \qty{7.2}{\mu T}. Phần trăm ở đầu yếu lớn hơn vì từ trường lưỡng cực ở đó chỉ mạnh bằng một nửa.
:::

## Phương trình Laplace trong tọa độ cầu

::: answer exr:lgd-cartesian
(a) $z^3 - \tfrac{3}{2}z(x^2 + y^2)$. (b) $6z - 3z - 3z = 0$. (c) $\partial(1/r)/\partial z = -z/r^3$.
:::

::: solution exr:lgd-cartesian
(a) $r^3P_3 = \tfrac{1}{2}(5z^3 - 3zr^2) = \tfrac{1}{2}\bigl(5z^3 - 3z(x^2 + y^2 + z^2)\bigr) = z^3 - \tfrac{3}{2}z(x^2 + y^2)$.

(b) Đạo hàm bậc hai theo $z$ là $6z$. Đạo hàm bậc hai của $-\tfrac{3}{2}zx^2$ theo $x$ và của $-\tfrac{3}{2}zy^2$ theo $y$ đều bằng $-3z$. Tổng bằng không.

(c) $\partial(1/r)/\partial z = -z/r^3 = -\cos\theta/r^2$. Hàm $1/r$ thỏa mãn phương trình Laplace khi $r > 0$, và kết quả của $\nabla^2$ không đổi nếu ta lấy $\partial/\partial z$ trước. Vậy $\partial(1/r)/\partial z$ cũng là nghiệm. Lưỡng cực gồm hai điện tích trái dấu nằm sát nhau dọc $z$, và hiệu hai hàm $1/r$ của chúng bằng đạo hàm này nhân với khoảng cách giữa chúng.
:::

::: answer exr:lgd-shell
(a) $\cos^2\theta = \tfrac{1}{3} + \tfrac{2}{3}P_2$. (b) $V = \tfrac{1}{3}V_0\bigl(1 + 2(r/a)^2P_2\bigr)$ bên trong và $\tfrac{1}{3}V_0\bigl(a/r + 2(a/r)^3P_2\bigr)$ bên ngoài. (c) $\sigma = \bigl(\varepsilon_0V_0/(3a)\bigr)(1 + 10P_2)$: \qty{3.25e-9}{C/m^2} tại một cực, \qty{-1.18e-9}{C/m^2} trên xích đạo. (d) \qty{37.1}{pC}.
:::

::: solution exr:lgd-shell
(a) $P_2 = \tfrac{1}{2}(3x^2 - 1)$, nên $x^2 = \tfrac{1}{3}(1 + 2P_2)$.

(b) Theo @eq:lgd-sphere với $c_0 = V_0/3$ và $c_2 = 2V_0/3$, ta có $V = \tfrac{1}{3}V_0\bigl(1 + 2(r/a)^2P_2\bigr)$ bên trong và $V = \tfrac{1}{3}V_0\bigl(a/r + 2(a/r)^3P_2\bigr)$ bên ngoài.

(c) Với số hạng $\ell$, $E_r$ bằng $(\ell + 1)c_\ell P_\ell/a$ ngay bên ngoài và $-\ell c_\ell P_\ell/a$ ngay bên trong. Bước nhảy là $(2\ell + 1)c_\ell P_\ell/a$. Vậy
$$ \sigma = \frac{\varepsilon_0}{a}\left(\frac{V_0}{3} + 5\cdot\frac{2V_0}{3}P_2\right) = \frac{\varepsilon_0V_0}{3a}\bigl(1 + 10P_2\bigr) . $$
Tại một cực $P_2 = 1$, và $\sigma = 11\varepsilon_0V_0/(3a) = \qty{3.25e-9}{C/m^2}$. Trên xích đạo $P_2 = -\tfrac{1}{2}$, và $\sigma = -4\varepsilon_0V_0/(3a) = \qty{-1.18e-9}{C/m^2}$.

(d) Tích phân của số hạng $P_2$ trên mặt cầu bằng không, nên $Q = 4\pi a^2\,\varepsilon_0V_0/(3a) = 4\pi\varepsilon_0aV_0/3 = \qty{37.1}{pC}$. Ở xa điện thế là $V_0a/(3r)$, đúng bằng $Q/(4\pi\varepsilon_0 r)$ với cùng $Q$ đó.
:::

::: hint exr:lgd-non-integer
Ở câu (a), $\mathrm{d}/\mathrm{d}x = -\tfrac{1}{2}\,\mathrm{d}/\mathrm{d}u$ và $1 - x^2 = 4u(1 - u)$. Ở câu (d), so sánh với $-\ln(1 - u) = u + u^2/2 + u^3/3 + \dots$.
:::

::: answer exr:lgd-non-integer
(b) $a_{k+1}(k + 1)^2 = a_k\bigl(k(k + 1) - \nu(\nu + 1)\bigr)$. (c) Chuỗi dừng khi $k = \nu$; với $\nu = 2$ chuỗi là $1 - 6u + 6u^2 = P_2$. (d) $a_1 = -7{,}04$, $a_2 = 8{,}8704$, $a_3 = -1{,}0250$, $a_4 = -0{,}31776$. $k\,a_k$ tiến tới $-0{,}187$, và chuỗi chạy tới $-\infty$ tại $u = 1$ như $0{,}187\ln(1 - u)$.
:::

::: solution exr:lgd-non-integer
(a) Với $x = 1 - 2u$, ta có $\mathrm{d}/\mathrm{d}x = -\tfrac{1}{2}\,\mathrm{d}/\mathrm{d}u$ và $1 - x^2 = (1 - x)(1 + x) = 4u(1 - u)$. Vậy
$$ \frac{\mathrm{d}}{\mathrm{d}x}\left((1 - x^2)\frac{\mathrm{d}\Theta}{\mathrm{d}x}\right) = \frac{\mathrm{d}}{\mathrm{d}u}\bigl(u(1 - u)\Theta'\bigr) = u(1 - u)\Theta'' + (1 - 2u)\Theta' , $$
và cộng thêm $\nu(\nu + 1)\Theta$ thì được phương trình cần tìm.

(b) Thay chuỗi vào và gom các số hạng chứa $u^k$. Các số hạng $u\Theta''$ và $\Theta'$ cho $a_{k+1}\bigl((k + 1)k + (k + 1)\bigr) = a_{k+1}(k + 1)^2$. Các số hạng $-u^2\Theta''$, $-2u\Theta'$ và $\nu(\nu + 1)\Theta$ cho $a_k\bigl(-k(k - 1) - 2k + \nu(\nu + 1)\bigr)$. Tổng phải bằng không, nên
$$ \frac{a_{k+1}}{a_k} = \frac{k(k + 1) - \nu(\nu + 1)}{(k + 1)^2} = \frac{(k - \nu)(k + \nu + 1)}{(k + 1)^2} . $$

(c) Chuỗi chỉ dừng nếu thừa số $k - \nu$ bằng không tại một $k = 0, 1, 2, \dots$ nào đó, nghĩa là $\nu$ phải nguyên. Với $\nu = 2$: $a_1 = -6$, $a_2 = -6\times(2 - 6)/4 = 6$ và $a_3 = 0$. Với $u = (1 - x)/2$, ta có $1 - 6u + 6u^2 = 1 - 3(1 - x) + \tfrac{3}{2}(1 - x)^2 = \tfrac{3}{2}x^2 - \tfrac{1}{2} = P_2$.

(d) Với $\nu(\nu + 1) = 7{,}04$: $a_1 = -7{,}04$, $a_2 = -7{,}04\times(-5{,}04)/4 = 8{,}8704$, $a_3 = 8{,}8704\times(-1{,}04)/9 = -1{,}02502$ và $a_4 = -1{,}02502\times4{,}96/16 = -0{,}31776$. Từ đó trở đi các dấu không đổi. Khi $k$ lớn, tỉ số bằng $1 - (k + 1 + 7{,}04)/(k + 1)^2 \approx 1 - 1/k \approx k/(k + 1)$, nên $k\,a_k$ tiến tới một hằng số. Các tích là $10\,a_{10} = -0{,}38$, $100\,a_{100} = -0{,}201$ và $1000\,a_{1000} = -0{,}188$, trên đường tới $-\sin(\nu\pi)/\pi = -0{,}187$. Khi đó phần đuôi là $-0{,}187\sum u^k/k = 0{,}187\ln(1 - u)$, chạy tới $-\infty$ tại cực nam, đúng như đường nét đứt ứng với $\nu = 2{,}2$ trong @fig:lgd-ends. Chỉ chuỗi dừng lại mới tránh được điều đó.
:::

## Các đa thức Legendre

::: answer exr:lgd-rodrigues
(a) $P_3 = \tfrac{1}{2}(5x^3 - 3x)$. (b) $P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3)$, và $P_4(1) = 8/8 = 1$. (c) $\tfrac{1}{4}(18/5 - 4 + 2) = 2/5$.
:::

::: solution exr:lgd-rodrigues
(a) $(x^2 - 1)^3 = x^6 - 3x^4 + 3x^2 - 1$. Đạo hàm bậc ba của nó là $120x^3 - 72x$. Chia cho $2^3\cdot3! = 48$ được $\tfrac{5}{2}x^3 - \tfrac{3}{2}x$.

(b) $4P_4 = 7xP_3 - 3P_2 = \tfrac{1}{2}(35x^4 - 21x^2) - \tfrac{1}{2}(9x^2 - 3)$, nên $P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3)$. Tại $x = 1$ giá trị này là $(35 - 30 + 3)/8 = 1$.

(c) $P_2^2 = \tfrac{1}{4}(9x^4 - 6x^2 + 1)$. Trên $-1 < x < 1$, ba lũy thừa cho $2/5$, $2/3$ và $2$, nên tích phân bằng $\tfrac{1}{4}(18/5 - 4 + 2) = 2/5$, đúng như @eq:lgd-norm.
:::

::: answer exr:lgd-generating-check
(a) $1/(1 + t) = \sum(-t)^\ell$. (b) $P_2(0) = -\tfrac{1}{2}$, $P_4(0) = \tfrac{3}{8}$, $P_6(0) = -\tfrac{5}{16}$; các giá trị với $\ell$ lẻ bằng không vì vế trái là hàm chẵn theo $t$. (c) $t(1 - t)^{-3} = \sum \tfrac{1}{2}\ell(\ell + 1)\,t^\ell$.
:::

::: solution exr:lgd-generating-check
(a) Tại $x = -1$, $1 - 2xt + t^2 = (1 + t)^2$, nên vế trái là $1/(1 + t) = 1 - t + t^2 - \dots$. Hệ số của $t^\ell$ là $(-1)^\ell$.

(b) Tại $x = 0$ vế trái là $(1 + t^2)^{-1/2} = 1 - \tfrac{1}{2}t^2 + \tfrac{3}{8}t^4 - \tfrac{5}{16}t^6 + \dots$. Vậy $P_2(0) = -\tfrac{1}{2}$, $P_4(0) = \tfrac{3}{8}$ và $P_6(0) = -\tfrac{5}{16}$. Khai triển chỉ có lũy thừa chẵn của $t$, nên mọi $P_\ell(0)$ với $\ell$ lẻ đều bằng không. Đây là đẳng thức $P_\ell(-x) = (-1)^\ell P_\ell(x)$ tại $x = 0$.

(c) $\partial g/\partial x = t\,(1 - 2xt + t^2)^{-3/2}$, tại $x = 1$ bằng $t\,(1 - t)^{-3}$. Vì $(1 - t)^{-3} = \sum \tfrac{1}{2}(k + 1)(k + 2)\,t^k$, hệ số của $t^\ell$ trong $t\,(1 - t)^{-3}$ là $\tfrac{1}{2}\ell(\ell + 1)$. Với $\ell = 2$ giá trị này là $3$, và quả thật $P_2' = 3x$ bằng $3$ tại $x = 1$.
:::

::: answer exr:lgd-abs
(a) $|x|$ là hàm chẵn, còn các $P_\ell$ với $\ell$ lẻ là hàm lẻ. (b) $c_0 = \tfrac{1}{2}$, $c_2 = \tfrac{5}{8}$, $c_4 = -\tfrac{3}{16}$. (c) $0{,}25$, $0{,}0156$ và $0{,}0039$. (d) Hàm bậc thang bỏ sót $0{,}25$, $0{,}141$ và $0{,}098$ sau $\ell = 1$, $3$ và $5$. Chỗ gãy êm hơn bước nhảy.
:::

::: solution exr:lgd-abs
(a) Tích phân chồng của hàm chẵn với hàm lẻ trên $-1 < x < 1$ bằng không.

(b) Với $\ell$ chẵn, $c_\ell = (2\ell + 1)\int_0^1 x\,P_\ell\,\mathrm{d}x$. Vậy $c_0 = \tfrac{1}{2}$, $c_2 = 5\int_0^1 \tfrac{1}{2}(3x^3 - x)\,\mathrm{d}x = 5\cdot\tfrac{1}{8} = \tfrac{5}{8}$, và $c_4 = 9\int_0^1 \tfrac{1}{8}(35x^5 - 30x^3 + 3x)\,\mathrm{d}x = 9\cdot\bigl(-\tfrac{1}{48}\bigr) = -\tfrac{3}{16}$.

(c) Bình phương trung bình là $\tfrac{1}{2}\int_{-1}^{1}x^2\,\mathrm{d}x = \tfrac{1}{3}$. Các số hạng của @eq:lgd-parseval là $\tfrac{1}{4}$, $(5/8)^2/5 = 0{,}078125$ và $(3/16)^2/9 = 0{,}0039063$. Phần còn lại là $0{,}083333$, $0{,}0052083$ và $0{,}0013021$, tức các phần $0{,}25$, $0{,}0156$ và $0{,}0039$ của bình phương trung bình.

(d) Hàm bậc thang bỏ sót $0{,}25$, $0{,}141$ và $0{,}098$ sau ba số hạng đầu; $|x|$ bỏ sót $0{,}25$, $0{,}0156$ và $0{,}0039$. Hàm bậc thang có bước nhảy, và trọng số của nó giảm cỡ $\ell^{-1/2}$. Hình $|x|$ chỉ có chỗ gãy, và trọng số giảm cỡ $\ell^{-3/2}$, nhanh hơn một bậc lũy thừa. Với $c_6 = \tfrac{13}{128}$, tỉ số $c_6/c_4 = 0{,}54$ gần với $(4/6)^{3/2} = 0{,}54$. Chuỗi sin cũng như vậy: $1/n$ khi có bước nhảy và $1/n^2$ khi có chỗ gãy.
:::

## Các đa cực

::: answer exr:lgd-axis-charges
(a) $Q_0 = 0$, $Q_1 = 2qd$, $Q_2 = 0$, $Q_3 = 2qd^3$; các mômen bậc chẵn triệt tiêu vì các điện tích đổi dấu khi $z \to -z$. (b) $0{,}25$, $0{,}2222$ và $0{,}2469$. (c) Bằng không.
:::

::: solution exr:lgd-axis-charges
(a) $Q_\ell = q\,d^\ell - q\,(-d)^\ell$, bằng $2q\,d^\ell$ khi $\ell$ lẻ và $0$ khi $\ell$ chẵn. Lật ngược hình thì hai điện tích đổi chỗ, làm điện thế đổi dấu. Chỉ các $P_\ell$ với $\ell$ lẻ đổi dấu theo cách đó.

(b) Giá trị chính xác là $kq\bigl(1/(2d) - 1/(4d)\bigr) = 0{,}25\,kq/d$. Lưỡng cực cho $kQ_1/r^2 = 2kqd/(9d^2) = 0{,}2222\,kq/d$, thấp hơn \qty{11}{\%}. Bát cực cộng thêm $kQ_3/r^4 = 2kq/(81d) = 0{,}0247\,kq/d$, và tổng $0{,}2469\,kq/d$ thấp hơn \qty{1.2}{\%}.

(c) Mọi điểm trên xích đạo cách đều hai điện tích, nên điện thế chính xác bằng không. Mỗi số hạng chứa một $P_\ell(0)$ với $\ell$ lẻ, cũng bằng không.
:::

::: answer exr:lgd-magnet-phone
(a) \qty{20}{\mu T}, \qty{5.93}{\mu T}, \qty{2.50}{\mu T} và \qty{0.741}{\mu T}. (b) Đọc chip khi nam châm ở xa, rồi trừ số đọc đó. (c) Hệ số góc là $-3$; $m = 2\pi r^3B/\mu_0$ tính từ đường thẳng. (d) Gần hơn \qty{6.44}{cm}.
:::

::: solution exr:lgd-magnet-phone
(a) $\mu_0 m/(2\pi) = \qty{2e-8}{T.m^3}$. Chia cho $r^3$ được \qty{20}{\mu T} tại \qty{10}{cm}, \qty{5.93}{\mu T} tại \qty{15}{cm}, \qty{2.50}{\mu T} tại \qty{20}{cm} và \qty{0.741}{\mu T} tại \qty{30}{cm}.

(b) Từ trường Trái Đất và độ lệch của điện thoại giữ nguyên chừng nào điện thoại không dịch chuyển hay xoay. Đọc một lần khi nam châm ở xa, rồi trừ số đọc đó khỏi mỗi số đọc có nam châm. Khi xa hơn khoảng \qty{7.6}{cm}, từ trường của nam châm nhỏ hơn từ trường Trái Đất, nên điện thoại phải nằm yên trên bàn.

(c) $\log B = \log\bigl(\mu_0m/(2\pi)\bigr) - 3\log r$, một đường thẳng có hệ số góc $-3$. Giá trị của nó tại $r = \qty{1}{m}$ là $\mu_0m/(2\pi)$, từ đó ra $m$. Hệ số góc gần $-3$ cho thấy số hạng lưỡng cực chiếm ưu thế ở các khoảng cách này.

(d) Thừa số $(1 - \ell_\mathrm{m}^2/(4r^2))^{-2}$ vượt $1{,}05$ khi $\ell_\mathrm{m}^2/(4r^2) > 1 - 1{,}05^{-1/2} = 0{,}0241$, tức khi $r < \qty{6.44}{cm}$. Tại \qty{10}{cm} thừa số bằng $1{,}020$, và tại \qty{30}{cm} bằng $1{,}002$. Hiệu chỉnh đầu tiên là bát cực, với độ lớn tương đối $\ell_\mathrm{m}^2/(2r^2)$.
:::

## Quả cầu trong điện trường

::: answer exr:lgd-sphere-charge
(a) $\sigma = Q/(4\pi a^2) + 3\varepsilon_0E_0\cos\theta$. (b) $Q = 12\pi\varepsilon_0a^2E_0 = \qty{83.4}{pC}$. (c) Khoảng \qty{1}{MV/m}; điện trường tại P gấp ba điện trường bên ngoài.
:::

::: solution exr:lgd-sphere-charge
(a) Điện tích thêm vào số hạng $Q/(4\pi\varepsilon_0 r)$, tức số hạng $\ell = 0$, không đổi trên quả cầu. Vậy quả cầu vẫn là mặt đẳng thế, nay ở điện thế $Q/(4\pi\varepsilon_0 a)$. Tại $r = a$, điện trường của nó cộng thêm $Q/(4\pi\varepsilon_0a^2)$ vào $E_r$, và $\sigma = Q/(4\pi a^2) + 3\varepsilon_0E_0\cos\theta$.

(b) Mật độ nhỏ nhất ở chỗ $\cos\theta = -1$. Mật độ không âm ở mọi nơi nếu $Q/(4\pi a^2) \ge 3\varepsilon_0E_0$, tức $Q \ge 12\pi\varepsilon_0a^2E_0 = \qty{83.4}{pC}$. Giá trị này gấp bốn lần điện tích \qty{20.9}{pC} trên một nửa quả cầu không mang điện, vì điện tích $Q$ trải ra khắp mặt cầu.

(c) Điện trường lớn nhất trên quả cầu không mang điện là $3E_0$, tại P và tại điểm đối diện. Nó đạt \qty{3}{MV/m} khi $E_0$ vào khoảng \qty{1}{MV/m}. Quả cầu làm điện trường tập trung gấp $3$ lần, còn một thanh mảnh có đầu tròn làm nó tập trung hơn nhiều, nên tia lửa bắt đầu ở các mũi nhọn.
:::

::: hint exr:lgd-image-force
Bên ngoài quả cầu, điện trường là của $q$ và ảnh của nó, nên lực lên $q$ chỉ là lực hút của ảnh. Ở câu (c), điện tích $+qa/d$ đặt tại tâm giữ cho mặt cầu vẫn đẳng thế và làm tổng điện tích bằng không.
:::

::: answer exr:lgd-image-force
(a) $kq^2ad/(d^2 - a^2)^2 = \qty{7.99e-7}{N}$, hướng về quả cầu; ảnh đặt tại tâm cho \qty{4.49e-7}{N}. (b) $(d^2 - a^2)^2 \to d^4$. (c) \qty{3.50e-7}{N}, giảm như $2kq^2a^3/d^5$.
:::

::: solution exr:lgd-image-force
(a) Ảnh $-qa/d$ nằm tại $a^2/d$, cách $q$ một khoảng $d - a^2/d = (d^2 - a^2)/d$. Lực hút là
$$ F = \frac{k\,q\,(qa/d)}{\bigl((d^2 - a^2)/d\bigr)^2} = \frac{k\,q^2\,a\,d}{(d^2 - a^2)^2} = \qty{7.99e-7}{N} . $$
Với ảnh đặt tại tâm, $F = kq^2a/d^3 = \qty{4.49e-7}{N}$, thấp hơn \qty{44}{\%}. Ảnh thật nằm gần $q$ hơn, ở đây gần hơn một phần tư của $d$.

(b) Khi $d \gg a$, $(d^2 - a^2)^2 \approx d^4$, và cả hai cho $kq^2a/d^3$.

(c) Thêm $+qa/d$ tại tâm. Điện tích này đẩy $q$ với lực $kq^2a/d^3$, nên
$$ F = k\,q^2\,a\left(\frac{d}{(d^2 - a^2)^2} - \frac{1}{d^3}\right) = \qty{3.50e-7}{N} . $$
Ở xa, $d/(d^2 - a^2)^2 \approx (1 + 2a^2/d^2)/d^3$, và $F \approx 2kq^2a^3/d^5$. Điện trường của $q$ tại quả cầu giảm như $1/d^2$ và tạo ra một lưỡng cực tỉ lệ với nó. Lực hút của lưỡng cực lên điện tích giảm nhanh hơn thêm $1/d^3$, nên lực giảm như $1/d^5$.
:::

## Hàm điều hòa cầu

::: answer exr:lgd-nodal
(a) $m = 2$, $4$, $0$, $3$ và $1$. (c) $m = 2$ và $m = 3$, mỗi hàm 12 mảng.
:::

::: solution exr:lgd-nodal
(a) Đếm hai loại đường nút; tổng luôn là 4. Mặt cầu (a) có hai vĩ tuyến và hai vòng tròn lớn, nên $m = 2$. Mặt cầu (b) chỉ có vòng tròn lớn, bốn vòng, nên $m = 4$. Mặt cầu (c) chỉ có vĩ tuyến, nên $m = 0$. Mặt cầu (d) có xích đạo và ba vòng tròn lớn, nên $m = 3$. Mặt cầu (e) có ba vĩ tuyến và một vòng tròn lớn, nên $m = 1$.

(b) Với $m = 0$, $\ell$ vĩ tuyến chia mặt cầu thành $\ell + 1$ dải. Với $m \ge 1$, $m$ vòng tròn lớn qua hai cực chia nó thành $2m$ múi. Mỗi vĩ tuyến trong số $\ell - m$ vĩ tuyến cắt mỗi múi một lần, nên mỗi múi vỡ thành $\ell - m + 1$ mảnh, tổng cộng $2m(\ell - m + 1)$ mảng.

(c) Với $\ell = 4$, số mảng là $5$, $8$, $12$, $12$ và $8$ cho $m = 0$ tới $4$. Tích $2m(5 - m)$ lớn nhất khi $m = 2$ và $m = 3$, bằng $12$.
:::

::: answer exr:lgd-mean-square
(a) $1/(2\ell + 1)$ trong cả hai trường hợp. (b) $1/(4\pi) = 0{,}0796$, với mọi $\ell$ và $m$. (c) $\qty{1000}{nT}/\sqrt{7} = \qty{378}{nT}$.
:::

::: solution exr:lgd-mean-square
(a) Trung bình trên mặt cầu là tích phân theo $\mathrm{d}\Omega$ chia cho $4\pi$. Với $x = \cos\theta$, $\sin\theta\,\mathrm{d}\theta = -\mathrm{d}x$, nên tích phân tách thành một tích phân theo $x$ và một theo $\varphi$. Với $m \ge 1$, phần quay cho $\int_0^{2\pi}\cos^2 m\varphi\,\mathrm{d}\varphi = \pi$, và theo @eq:lgd-schmidt và @eq:lgd-assoc-norm
$$ \int_{-1}^{1}\left(S_\ell^m\right)^2\mathrm{d}x = \frac{2\,(\ell - m)!}{(\ell + m)!}\,\frac{2}{2\ell + 1}\,\frac{(\ell + m)!}{(\ell - m)!} = \frac{4}{2\ell + 1} . $$
Trung bình là $\pi \times 4/(2\ell + 1)/(4\pi) = 1/(2\ell + 1)$. Với $m = 0$, phần quay cho $2\pi$ và tích phân theo $x$ là $2/(2\ell + 1)$, nên trung bình vẫn là $1/(2\ell + 1)$. Thừa số $2$ trong @eq:lgd-schmidt bù cho một nửa mà $\cos^2 m\varphi$ làm mất.

(b) Tích phân của $\lvert Y_\ell^m\rvert^2$ trên mặt cầu bằng $1$, nên trung bình của nó là $1/(4\pi)$. Cơ học lượng tử chia thang mỗi hình cho cùng một tổng, bất kể $\ell$; địa từ học để trung bình giảm theo $\ell$.

(c) Bình phương trung bình của $g\,S_3^m\cos m\varphi$ là $g^2/7$, nên căn bình phương trung bình là $g/\sqrt{7} = \qty{378}{nT}$.
:::

::: hint exr:lgd-lowes-dipole
Trên mặt cầu, trung bình của $\cos^2\theta$ là $\tfrac{1}{3}$ và của $\sin^2\theta$ là $\tfrac{2}{3}$. Với (b), viết $V = a^3\,\mathbf{g}\cdot\hat{\mathbf{r}}/r^2$ rồi tách $\mathbf{B}$ thành phần dọc theo $\hat{\mathbf{r}}$ và phần vuông góc với nó.
:::

::: answer exr:lgd-lowes-dipole
(a) $B_r = 2g\cos\theta$, $B_\theta = g\sin\theta$, và trung bình của $B^2$ là $2g^2$, bằng $R_1 = (1 + 1)g^2$. (c) $R_1 = 2B_0^2 = \qty{1.768e9}{nT^2}$.
:::

::: solution exr:lgd-lowes-dipole
(a) Từ $V = a^3 g\cos\theta/r^2$,
$$ B_r = -\frac{\partial V}{\partial r} = \frac{2a^3 g\cos\theta}{r^3} , \qquad B_\theta = -\frac{1}{r}\frac{\partial V}{\partial\theta} = \frac{a^3 g\sin\theta}{r^3} . $$
Tại $r = a$ chúng bằng $2g\cos\theta$ và $g\sin\theta$. Trung bình của $B^2$ là $4g^2 \times \tfrac{1}{3} + g^2 \times \tfrac{2}{3} = 2g^2$. Khi chỉ có $g_1^0 = g$, @eq:lgd-lowes cũng cho $R_1 = 2g^2$.

(b) Trên $r = a$, phần dọc theo $\hat{\mathbf{r}}$ là $2\,\mathbf{g}\cdot\hat{\mathbf{r}}$, còn phần vuông góc là $\mathbf{g} - (\mathbf{g}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}$, có bình phương $g^2 - (\mathbf{g}\cdot\hat{\mathbf{r}})^2$. Vậy $B^2 = g^2 + 3(\mathbf{g}\cdot\hat{\mathbf{r}})^2$. Trung bình của $(\mathbf{g}\cdot\hat{\mathbf{r}})^2$ là $g^2/3$ với mọi hướng của $\mathbf{g}$, nên trung bình của $B^2$ là $2\lvert\mathbf{g}\rvert^2 = 2\left[(g_1^0)^2 + (g_1^1)^2 + (h_1^1)^2\right]$, tức là $R_1$.

(c) $R_1 = 2 \times (\qty{29733}{nT})^2 = \qty{1.768e9}{nT^2}$, đúng giá trị ở @sec:lgd-earth. Căn bình phương trung bình của từ trường lưỡng cực ở mặt đất là $\sqrt{2}\,B_0 = \qty{42.0}{\mu T}$.
:::

## Từ trường và hình dạng Trái Đất

::: answer exr:lgd-dipole-height
(a) \qty{29.7}{\mu T} và \qty{59.5}{\mu T}. (b) \qty{24.6}{\mu T} và \qty{49.1}{\mu T}. (c) Còn $0{,}384$ giá trị ở mặt đất, trong khi lưỡng cực còn $0{,}826$.
:::

::: solution exr:lgd-dipole-height
(a) Trên xích đạo của lưỡng cực, từ trường là $B_0 = \qty{29.7}{\mu T}$, còn ở hai cực của nó là $2B_0 = \qty{59.5}{\mu T}$.

(b) Ở độ cao \qty{420}{km}, bán kính là $r = \qty{6791.2}{km}$, và $(a/r)^3 = (6371{,}2/6791{,}2)^3 = 0{,}826$. Từ trường là \qty{24.6}{\mu T} trên xích đạo của lưỡng cực và \qty{49.1}{\mu T} ở hai cực của nó.

(c) Với $n = 13$, thừa số là $(a/r)^{15} = 0{,}384$. Các hình mịn mất hơn nửa cường độ trong \qty{420}{km} đầu, còn lưỡng cực chỉ mất một phần sáu. Vệ tinh thấy từ trường trơn hơn tàu thủy, và tàu trên biển còn thấy cả đá của vỏ Trái Đất.
:::

::: answer exr:lgd-pole
(a) \qty{78.61}{°} vĩ bắc, \qty{68.79}{°} kinh tây. (b) Một góc \qty{2.29}{°}, tức \qty{254}{km}. (c) Gần cực của nó, lưỡng cực có từ trường nằm ngang yếu, nên các bậc cao, vốn đổi nhanh hơn, đẩy điểm $H = 0$ đi xa.
:::

::: solution exr:lgd-pole
(a) $B_0 = \sqrt{31543^2 + 2298^2 + 5922^2}\ \unit{nT} = \qty{32176}{nT}$, và $\cos\theta_0 = 31543/32176 = 0{,}98033$, nên độ nghiêng là \qty{11.39}{°} và cực nằm ở \qty{78.61}{°} vĩ bắc. Kinh độ là góc của $(-g_1^1, -h_1^1) = (2298; -5922)$, tức \qty{-68.79}{°}.

(b) Với hai điểm ở vĩ độ $\beta_1$, $\beta_2$ và kinh độ $\lambda_1$, $\lambda_2$, góc $\psi$ giữa chúng thỏa
$$ \cos\psi = \sin\beta_1\sin\beta_2 + \cos\beta_1\cos\beta_2\cos(\lambda_1 - \lambda_2) . $$
Với \qty{78.61}{°} vĩ bắc, \qty{68.79}{°} kinh tây và \qty{80.79}{°} vĩ bắc, \qty{72.76}{°} kinh tây, $\psi = \qty{2.29}{°}$. Trên mặt đất, đó là $\qty{6371.2}{km} \times 0{,}0399 = \qty{254}{km}$.

(c) Cực địa từ chỉ phụ thuộc vào lưỡng cực. Từ 1900 tới 2025, lưỡng cực đổi \qty{8.5}{\%} độ lớn của nó, theo thước đo của @eq:lgd-lowes. Các bậc từ 2 tới 10 đổi \qty{85}{\%} độ lớn của chúng. Cực từ là nơi từ trường nằm ngang của mọi bậc triệt tiêu. Ở góc $\psi$ tính từ cực của nó, lưỡng cực cho $H = B_0\sin\psi$, chỉ \qty{6.7}{\mu T} ở \qty{13}{°}. Ở đó các bậc cao, vốn đổi nhanh, quyết định chỗ $H$ triệt tiêu. Vì $H$ của lưỡng cực tăng $B_0/a = \qty{4.7}{nT/km}$, một thay đổi \qty{1}{\mu T} ở các bậc cao dời điểm không đi chừng \qty{210}{km}.
:::

::: answer exr:lgd-core-power
(a) $R_1 = \qty{6.6e10}{nT^2}$ và $R_2 = \qty{1.06e10}{nT^2}$, nên công suất của lưỡng cực lớn gấp 6,2 lần. (b) Tại $r = \qty{1400}{km}$. (c) Bán kính ấy nằm trong lõi, giữa các nguồn, nơi chuỗi không còn đúng.
:::

::: solution exr:lgd-core-power
(a) Tỉ số là $a/c = 6371{,}2/3485 = 1{,}8282$. Khi đó $R_1(c) = R_1 \times 1{,}8282^6 = R_1 \times 37{,}33 = \qty{6.6e10}{nT^2}$ và $R_2(c) = R_2 \times 1{,}8282^8 = R_2 \times 124{,}8 = \qty{1.06e10}{nT^2}$. Tại mặt trên của lõi, lưỡng cực vẫn nổi bật, gấp 6,2 lần tứ cực.

(b) Hai công suất tăng như $(a/r)^6$ và $(a/r)^8$. Chúng bằng nhau khi $(a/r)^2 = R_1/R_2 = 20{,}7$, tức tại $r = a/4{,}55 = \qty{1400}{km}$.

(c) Chuỗi của @eq:lgd-igrf chỉ đúng ở nơi không có nguồn, bên ngoài mặt cầu chứa mọi nguồn. Các dòng điện tạo ra từ trường chảy trong lõi lỏng, dưới $r = c$. Tại \qty{1400}{km}, chuỗi không có nghĩa, giống chuỗi của điện tích trên trục khi $r < d$ ở @sec:lgd-multipoles.
:::

::: answer exr:lgd-sun-height
(a) \qty{97.03}{°} ở độ cao \qty{400}{km} và \qty{99.48}{°} ở \qty{1000}{km}. (b) Bán kính $a = \qty{12352}{km}$, cao \qty{5974}{km} trên xích đạo. (c) Mặt phẳng phải quay về phía đông theo Mặt Trời, và chỉ quỹ đạo có $i > 90°$ mới quay về phía đông.
:::

::: solution exr:lgd-sun-height
(a) Ở độ cao \qty{400}{km}, $a = \qty{6778.1}{km}$ và thừa số $\tfrac{3}{2}nJ_2(R/a)^2$ là \qty{8.053}{°/d}. Khi đó $\cos i = -0{,}98565/8{,}053 = -0{,}1224$, và $i = \qty{97.03}{°}$. Ở độ cao \qty{1000}{km}, $a = \qty{7378.1}{km}$, thừa số là \qty{5.985}{°/d}, và $\cos i = -0{,}1647$, nên $i = \qty{99.48}{°}$.

(b) $n = \sqrt{GM/a^3}$ biến đổi như $a^{-3/2}$ và $(R/a)^2$ như $a^{-2}$, nên thừa số biến đổi như $a^{-7/2}$. Quỹ đạo cao nhất có $\cos i = -1$, nơi thừa số bằng \qty{0.98565}{°/d}. Từ \qty{6.589}{°/d} tại $a = \qty{7178.1}{km}$,
$$ a_\mathrm{max} = \qty{7178.1}{km} \times \left(\frac{6.589}{0.98565}\right)^{2/7} = \qty{12352}{km} , $$
tức cao \qty{5974}{km} trên xích đạo. Quỹ đạo đó nằm trong mặt phẳng xích đạo và đi về phía tây.

(c) Mặt Trời dịch về phía đông giữa các vì sao, \qty{0.98565}{°} mỗi ngày. Theo @eq:lgd-precession, $\dot\Omega$ chỉ dương khi $\cos i < 0$, tức $i > 90°$.
:::

## Bài thực hành

::: answer exr:lgd-lab-flips
(a) $X = \qty{38.0}{\mu T}$, $Y = \qty{-1.5}{\mu T}$, $Z = \qty{24.4}{\mu T}$; độ lệch $(0{,}3; -3{,}0; 6{,}0)$ tính bằng micrôtesla. (b) $H = \qty{38.03}{\mu T}$, $F = \qty{45.18}{\mu T}$, $D = \qty{-2.3}{°}$, $I = \qty{32.68}{°}$. (c) Cả hai đều khớp.
:::

::: solution exr:lgd-lab-flips
(a) Theo @eq:lgd-lab-flips, $X = \tfrac{1}{2}(35{,}0 + 41{,}0) = \qty{38.0}{\mu T}$, $Y = \tfrac{1}{2}(-1{,}2 - 1{,}8) = \qty{-1.5}{\mu T}$ và $Z = \tfrac{1}{2}(30{,}4 + 18{,}4) = \qty{24.4}{\mu T}$. Các nửa tổng cho độ lệch: $\tfrac{1}{2}(-1{,}2 + 1{,}8) = 0{,}3$ theo $x$, $\tfrac{1}{2}(35{,}0 - 41{,}0) = -3{,}0$ theo $y$ và $\tfrac{1}{2}(-18{,}4 + 30{,}4) = 6{,}0$ theo $z$.

(b) $H = \sqrt{38{,}0^2 + 1{,}5^2} = \qty{38.03}{\mu T}$ và $F = \sqrt{H^2 + 24{,}4^2} = \qty{45.18}{\mu T}$. Độ lệch từ là góc của $(X, Y)$, $\arctan(-1{,}5/38{,}0) = \qty{-2.3}{°}$, và $I = \arctan(24{,}4/38{,}03) = \qty{32.68}{°}$.

(c) Ở C điện thoại đọc $-Y + 0{,}3 = 1{,}8$ theo $x$ và $X - 3{,}0 = 35{,}0$ theo $y$, đúng như số đọc.
:::

::: hint exr:lgd-lab-tilt
Viết các trục $y$ và $z$ của điện thoại nghiêng theo hướng bắc và hướng lên. Ở A, trục $y$ chỉ về bắc và chếch lên một góc $\alpha$. Ở B, nó chỉ về nam và chúc xuống một góc $\alpha$. Ở C, trục $z$ chỉ vào tấm ván.
:::

::: answer exr:lgd-lab-tilt
(b) $H$ giảm \qty{0.43}{\mu T}, $Z$ tăng \qty{0.67}{\mu T}, $F$ giữ nguyên \qty{45.70}{\mu T}, và $I$ tăng \qty{1.00}{°}. (c) Phần lớn: độ nghiêng \qty{1.16}{°} cho đúng độ từ khuynh của mẫu đo, phần còn lại là nhiễu.
:::

::: solution exr:lgd-lab-tilt
(a) Từ trường có thành phần $X$ hướng bắc và $-Z$ hướng lên. Ở A, trục $y$ là $(\cos\alpha, \sin\alpha)$ theo hướng bắc và hướng lên, nên $y_\mathrm{A} = X\cos\alpha - Z\sin\alpha$ cộng độ lệch. Ở B nó là $(-\cos\alpha, -\sin\alpha)$, nên $y_\mathrm{B} = -X\cos\alpha + Z\sin\alpha$ cộng độ lệch. Nửa hiệu là $X' = X\cos\alpha - Z\sin\alpha$. Trục $z$ là pháp tuyến của tấm ván, $(-\sin\alpha, \cos\alpha)$, ở A và ngược lại ở C. Khi đó $z_\mathrm{A} = -X\sin\alpha - Z\cos\alpha$ và $z_\mathrm{C} = X\sin\alpha + Z\cos\alpha$, cộng độ lệch, và $Z' = X\sin\alpha + Z\cos\alpha$. Trục $x$ vẫn nằm ngang và hướng đông hoặc tây, nên $Y$ không đổi. Cặp $(X', Z')$ là $(X, Z)$ quay đi một góc $\alpha$.

(b) Với $X = \qty{38.77}{\mu T}$, $Y = \qty{-1.17}{\mu T}$, $Z = \qty{24.17}{\mu T}$ và $\alpha = \qty{1}{°}$, ta có $X' = \qty{38.34}{\mu T}$ và $Z' = \qty{24.84}{\mu T}$. Vậy $H' = \qty{38.36}{\mu T}$, thấp hơn \qty{0.43}{\mu T}, còn $Z$ cao hơn \qty{0.67}{\mu T}. Phép quay giữ nguyên độ dài, nên $F = \qty{45.70}{\mu T}$ như trước. Độ từ khuynh thành \qty{32.93}{°}, cao hơn \qty{1.00}{°}.

(c) Mẫu đo có $I$ cao hơn \qty{1.16}{°}. Độ nghiêng \qty{1.16}{°} cho $H$ thấp \qty{0.50}{\mu T} và $Z$ cao \qty{0.78}{\mu T}, gần với \qty{0.58}{\mu T} và \qty{0.73}{\mu T} của mẫu đo. Độ nghiêng không đổi được $F$, nên \qty{0.09}{\mu T} mà $F$ thấp hơn là do nhiễu. Kiểm tra thăng bằng tốt hơn \qty{1}{°} đáng giá hơn một lần ghi lâu hơn.
:::
