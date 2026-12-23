---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/solutions.md
source_hash: "81919ee5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgd-ready
1. Với $r\cos\theta$, phần bán kính là $(1/r^2)(r^2\cos\theta)' = 2\cos\theta/r$, còn phần góc là $(1/(r^2\sin\theta))(-r\sin^2\theta)' = -2\cos\theta/r$. Với $\cos\theta/r^2$, hai phần là $2\cos\theta/r^4$ và $-2\cos\theta/r^4$. Cả hai tổng đều bằng không.
2. $(1 - x^2)X' = \tfrac{1}{2}(-15x^4 + 18x^2 - 3)$, có đạo hàm là $-30x^3 + 18x$. Cộng thêm $12P_3 = 30x^3 - 18x$ thì được không.
3. $1 - \tfrac{1}{2}u + \tfrac{3}{8}u^2$.
4. Giá trị chính xác là $\qty{8.988e9}{N.m^2/C^2}\times\qty{1.0e-9}{C}\times(1/\qty{0.195}{m} - 1/\qty{0.205}{m}) = \qty{2.2483}{V}$. Công thức lưỡng cực cho $kp/r^2 = \qty{2.2469}{V}$, thấp hơn \qty{0.06}{\%}.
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
3. Điểm đó nằm trong mặt cầu $r = d$ đi qua hai điện tích ngoài. Ở đó $d^2/r^2 = 4$, và chuỗi cấp số nhân phân kỳ.
:::

::: answer chk:lgd-spheres
1. $\ell = 0$ và $\ell = 2$, vì $\cos^2\theta = \tfrac{1}{3} + \tfrac{2}{3}P_2$.
2. \qty{600}{V/m} tại P và $0$ tại Q.
3. $-qa/d = \qty{-0.05}{nC}$, tức \qty{-50}{pC}.
:::

## Phần mở đầu

::: answer exr:lgd-predict-check
(a) $3E_0$ tại P và $0$ tại Q. (b) Cả hai số hạng là nghiệm dạng $rP_1$ và $P_1/r^2$; $\partial\phi/\partial r = U(1 - a^3/r^3)\cos\theta$ bằng không tại $r = a$. (c) $0$ tại P và $1{,}5U$ tại Q. (d) Kim loại cố định điện thế trên mặt; quả cầu chặn dòng nước chảy xuyên qua nó.
:::

::: solution exr:lgd-predict-check
(a) Theo @eq:lgd-ball-sigma, điện trường ngay sát bên ngoài là $3E_0\cos\theta$. Tại P, $\theta = 0$, và điện trường bằng $3E_0$. Tại Q, $\theta = \qty{90}{°}$, và điện trường bằng không.

(b) $\phi$ bằng $U\,rP_1 + \tfrac{1}{2}Ua^3P_1/r^2$, tổng của hai số hạng trong @eq:lgd-axial, nên $\nabla^2\phi = 0$. Vận tốc xuyên tâm là $\partial\phi/\partial r = U(1 - a^3/r^3)\cos\theta$, bằng không trên $r = a$ với mọi $\theta$. Không có nước chảy xuyên qua quả cầu.

(c) Trên mặt cầu, vận tốc nằm hòan toàn dọc theo mặt: $(1/r)\,\partial\phi/\partial\theta = -U(1 + a^3/(2r^3))\sin\theta$, bằng $-1{,}5U\sin\theta$ tại $r = a$. Tại P tốc độ bằng $0$; tại Q tốc độ bằng $1{,}5U$.

(d) Cả hai đều tuân theo phương trình Laplace với số hạng $P_1$ ở xa, nhưng điều kiện trên quả cầu thì khác nhau. Trên kim loại điện thế cố định, nên điện trường không có thành phần dọc mặt và gặp mặt theo góc vuông. Với nước, vận tốc không có thành phần xuyên qua mặt, nên nước chảy dọc theo mặt. Số hạng lưỡng cực đổi dấu và độ lớn, $-a^3$ so với $+a^3/2$, và thừa số $3$ tại P trở thành $1{,}5$ tại Q.
:::

::: answer exr:lgd-earth-ratio
(a) $2B_0$ so với $B_0$. (b) \qty{29.733}{\mu T} trên xích đạo của lưỡng cực và \qty{59.466}{\mu T} tại hai cực của nó. (c) $3{,}02$; từ trường yếu nhất thấp hơn của lưỡng cực \qty{25.7}{\%}, từ trường mạnh nhất cao hơn \qty{12.1}{\%}. (d) Đầu yếu.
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

(d) Với $\nu(\nu + 1) = 7{,}04$: $a_1 = -7{,}04$, $a_2 = -7{,}04\times(-5{,}04)/4 = 8{,}8704$, $a_3 = 8{,}8704\times(-1{,}04)/9 = -1{,}0250$ và $a_4 = -1{,}0250\times4{,}96/16 = -0{,}31776$. Từ đó trở đi các dấu không đổi. Khi $k$ lớn, tỉ số bằng $1 - (k + 1 + 7{,}04)/(k + 1)^2 \approx 1 - 1/k \approx k/(k + 1)$, nên $k\,a_k$ tiến tới một hằng số. Các tích là $10\,a_{10} = -0{,}38$, $100\,a_{100} = -0{,}201$ và $1000\,a_{1000} = -0{,}188$, trên đường tới $-\sin(\nu\pi)/\pi = -0{,}187$. Khi đó phần đuôi là $-0{,}187\sum u^k/k = 0{,}187\ln(1 - u)$, chạy tới $-\infty$ tại cực nam, đúng như đường nét đứt ứng với $\nu = 2{,}2$ trong @fig:lgd-ends. Chỉ chuỗi dừng lại mới tránh được điều đó.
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
