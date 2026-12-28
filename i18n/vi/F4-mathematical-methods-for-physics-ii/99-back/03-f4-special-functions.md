---
title: Bảng các hàm đặc biệt
source: content/F4-mathematical-methods-for-physics-ii/99-back/03-f4-special-functions.md
source_hash: "f2f2fd93"
translator: agent
reviewed_by: ""
---

Từ Chương 8 đến Chương 10 ta đã gặp bốn họ hàm: đa thức Legendre, hàm Legendre liên kết cùng các hàm điều hòa cầu, hàm Bessel và hàm Bessel cầu. Mỗi họ là tập các mode của một bài toán Sturm-Liouville. Vì vậy họ nào cũng có một phương trình, một tính trực giao với một trọng số, và một dãy không điểm quyết định các tần số hay các tốc độ tắt dần. Trang này gom chúng lại, kèm theo chỗ mà cuốn sách tìm ra mỗi dòng. Mỗi sách chuẩn hóa các hàm này và chọn dấu của chúng theo một kiểu riêng. Trước khi lấy một dòng từ bảng của sách khác, hãy xem sách đó dùng quy ước nào.

## Một dạng chung cho tất cả

Mọi họ dưới đây đều là nghiệm của một trường hợp riêng của dạng Sturm-Liouville (@eq:stl-form)
$$ \bigl(p(x)\,y'\bigr)' - q(x)\,y + \lambda\,w(x)\,y = 0 . $$
Hai mode có trị riêng khác nhau thì trực giao với trọng số $w$ (@eq:stl-orthogonality). Vì vậy một hình dạng thỏa mãn các điều kiện ở hai đầu là một tổng các mode. Hệ số của mỗi mode bằng tích phân chồng của hình dạng với mode ấy, chia cho chuẩn của mode (@eq:stl-coefficients).

| Họ hàm | Khoảng | $p$ | $w$ | Trị riêng | Ở đâu |
| --- | --- | --- | --- | --- | --- |
| Legendre $P_\ell(x)$ | $-1 < x < 1$ | $1 - x^2$ | $1$ | $\ell(\ell + 1)$ | @eq:stl-legendre |
| Legendre liên kết $P_\ell^m(x)$, $m$ cố định | $-1 < x < 1$ | $1 - x^2$ | $1$ | $\ell(\ell + 1)$, với $q = m^2/(1 - x^2)$ | @eq:lgd-assoc-eq |
| Bessel $J_n(kr)$, $n$ cố định | $0 < r < a$ | $r$ | $r$ | $k^2$, với $q = n^2/r$ | @eq:bsl-sl |
| Bessel cầu $j_\ell(kr)$, $\ell$ cố định | $0 < r < a$ | $r^2$ | $r^2$ | $k^2$, với $q = \ell(\ell + 1)$ | @eq:bsl-spherical-radial |
| Hermite $H_n(x)$ | $-\infty < x < \infty$ | $e^{-x^2}$ | $e^{-x^2}$ | $2n$ | @eq:stl-hermite |
| Laguerre $L_n(x)$ | $0 < x < \infty$ | $x\,e^{-x}$ | $e^{-x}$ | $n$ | @sec:stl-polynomials |

Ở bốn dòng đầu, $p$ bằng không tại hai cực của mặt cầu, hoặc tại tâm của một đĩa hay một quả cầu. Ở đó điều kiện duy nhất là mode phải giữ giá trị hữu hạn. Với hai dòng Legendre, chỉ riêng điều kiện ấy đã chọn ra các trị riêng.

## Đa thức Legendre

Năm đa thức đầu tiên là
$$ P_0 = 1 , \quad P_1 = x , \quad P_2 = \tfrac{1}{2}(3x^2 - 1) , \quad P_3 = \tfrac{1}{2}(5x^3 - 3x) , \quad P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3) . $$
Mọi $P_\ell(1) = 1$, và $P_\ell(-x) = (-1)^\ell P_\ell(x)$, nên các đa thức bậc chẵn là hàm chẵn, các đa thức bậc lẻ là hàm lẻ.

| Dòng | Công thức | Ở đâu |
| --- | --- | --- |
| hàm sinh | $\bigl(1 - 2xt + t^2\bigr)^{-1/2} = \sum_\ell P_\ell(x)\,t^\ell$, với $\lvert t\rvert < 1$ | @eq:lgd-generating |
| hệ thức truy hồi | $(\ell + 1)P_{\ell+1} = (2\ell + 1)\,x\,P_\ell - \ell P_{\ell-1}$ | @eq:lgd-recurrence |
| công thức Rodrigues | $P_\ell = \dfrac{1}{2^\ell\,\ell!}\,\dfrac{\mathrm{d}^\ell}{\mathrm{d}x^\ell}(x^2 - 1)^\ell$ | @eq:lgd-rodrigues |
| tính trực giao | $\int_{-1}^{1}P_\ell P_m\,\mathrm{d}x = \dfrac{2}{2\ell + 1}\,\delta_{\ell m}$ | @eq:lgd-norm |
| khai triển | $c_\ell = \dfrac{2\ell + 1}{2}\int_{-1}^{1}f\,P_\ell\,\mathrm{d}x$ | @eq:lgd-coefficients |
| nghiệm của phương trình Laplace có trục đối xứng | $\bigl(A_\ell r^\ell + B_\ell r^{-(\ell+1)}\bigr)P_\ell(\cos\theta)$ | @eq:lgd-axial |

$P_\ell$ có $\ell$ không điểm bên trong khoảng $-1 < x < 1$, đối xứng với nhau qua $x = 0$. Các không điểm với $x \ge 0$ là

| $\ell$ | Các không điểm với $x \ge 0$ |
| --- | --- |
| 1 | 0 |
| 2 | 0,5774 |
| 3 | 0; 0,7746 |
| 4 | 0,3400; 0,8611 |
| 5 | 0; 0,5385; 0,9062 |

: Các không điểm của những đa thức Legendre đầu tiên. {#tbl:f4-legendre-zeros}

## Hàm Legendre liên kết và hàm điều hòa cầu

Với $m = 0, 1, \dots, \ell$, các hàm liên kết là $P_\ell^m(x) = (1 - x^2)^{m/2}\,\mathrm{d}^mP_\ell/\mathrm{d}x^m$ (@eq:lgd-assoc). Với $x = \cos\theta$, mấy hàm đầu tiên là
$$ P_1^1 = \sin\theta , \qquad P_2^1 = 3\cos\theta\sin\theta , \qquad P_2^2 = 3\sin^2\theta . $$
$P_\ell^m$ có $\ell - m$ không điểm bên trong khoảng $-1 < x < 1$, và khi $m \ge 1$ nó bằng không tại cả hai cực.

| Dòng | Công thức | Ở đâu |
| --- | --- | --- |
| chuẩn | $\int_{-1}^{1}\bigl(P_\ell^m\bigr)^2\mathrm{d}x = \dfrac{2}{2\ell + 1}\,\dfrac{(\ell + m)!}{(\ell - m)!}$ | @eq:lgd-assoc-norm |
| Schmidt, trong địa từ học | $S_\ell^m = \sqrt{2(\ell - m)!/(\ell + m)!}\;P_\ell^m$ khi $m \ge 1$; bình phương trung bình của $S_\ell^m\cos m\varphi$ bằng $1/(2\ell + 1)$ | @eq:lgd-schmidt |
| hàm điều hòa cầu, trong cơ học lượng tử | $Y_\ell^m = (-1)^m\sqrt{\dfrac{2\ell + 1}{4\pi}\,\dfrac{(\ell - m)!}{(\ell + m)!}}\;P_\ell^m(\cos\theta)\,e^{im\varphi}$ | @eq:lgd-ylm |
| trực chuẩn trên mặt cầu | $\int\overline{Y_\ell^m}\,Y_{\ell'}^{m'}\,\mathrm{d}\Omega = \delta_{\ell\ell'}\,\delta_{mm'}$ | @sec:lgd-harmonics |
| nghiệm của phương trình Laplace bên ngoài một mặt cầu | $r^{-(\ell+1)}P_\ell^m(\cos\theta)\bigl(a_{\ell m}\cos m\varphi + b_{\ell m}\sin m\varphi\bigr)$ | @eq:lgd-general |

Mỗi $\ell$ có $2\ell + 1$ hàm điều hòa. Mấy hàm đầu tiên là $Y_0^0 = 1/\sqrt{4\pi}$, $Y_1^0 = \sqrt{3/(4\pi)}\cos\theta$ và $Y_1^1 = -\sqrt{3/(8\pi)}\sin\theta\,e^{i\varphi}$. Cuốn sách này đặt dấu $(-1)^m$ trong $Y_\ell^m$ chứ không đặt trong $P_\ell^m$. Nhiều sách và nhiều chương trình máy tính làm ngược lại: họ đặt dấu ấy trong $P_\ell^m$ và bỏ nó khỏi $Y_\ell^m$. Hàm $Y_\ell^m$ của họ vẫn trùng với của ta, nhưng hàm $P_\ell^m$ với $m$ lẻ thì ngược dấu. Các hàm Schmidt của IGRF không mang dấu này.

## Hàm Bessel

$J_n$ là nghiệm của phương trình Bessel $x^2y'' + xy' + (x^2 - n^2)\,y = 0$ (@eq:bsl-bessel) giữ giá trị hữu hạn tại $x = 0$. Nghiệm thứ hai, $Y_n$, tiến ra vô cùng ở đó, nên một đĩa không có lỗ chỉ dùng $J_n$.

| Dòng | Công thức | Ở đâu |
| --- | --- | --- |
| chuỗi | $J_n(x) = \sum_j \dfrac{(-1)^j}{j!\,(j + n)!}\left(\dfrac{x}{2}\right)^{2j+n}$ | @eq:bsl-series |
| gần tâm | $J_n(x) \approx (x/2)^n/n!$ | @eq:bsl-series |
| hai đạo hàm | $J_0' = -J_1$, $\quad (xJ_1)' = xJ_0$ | @eq:bsl-derivatives |
| ở xa | $J_n(x) \approx \sqrt{2/(\pi x)}\,\cos\bigl(x - n\pi/2 - \pi/4\bigr)$ | @eq:bsl-large |
| không điểm ở xa | $j_{n,k} \approx (k + n/2 - 1/4)\,\pi$ | @eq:bsl-zeros-large |
| trực giao trên một đĩa | $\int_0^a J_n(j_{n,k}r/a)\,J_n(j_{n,l}r/a)\,r\,\mathrm{d}r = \tfrac{1}{2}a^2J_{n+1}(j_{n,k})^2\,\delta_{kl}$ | @eq:bsl-orthogonality |
| các mode của mặt trống | $J_n(j_{n,k}r/a)\cos n\varphi$, tần số tỉ lệ với $j_{n,k}$ | @eq:bsl-drum-modes |

| $n$ | $j_{n,1}$ | $j_{n,2}$ | $j_{n,3}$ | $j_{n,4}$ |
| --- | --- | --- | --- | --- |
| 0 | 2,4048 | 5,5201 | 8,6537 | 11,7915 |
| 1 | 3,8317 | 7,0156 | 10,1735 | 13,3237 |
| 2 | 5,1356 | 8,4172 | 11,6198 | 14,7960 |
| 3 | 6,3802 | 9,7610 | 13,0152 | 16,2235 |

: Các không điểm $j_{n,k}$ của $J_n$, như ở @tbl:bsl-zeros. {#tbl:f4-bessel-zeros}

## Hàm Bessel cầu

Trong một quả cầu, phần bán kính của một mode của phương trình Helmholtz là $j_\ell(kr)$, với $j_\ell(x) = \sqrt{\pi/(2x)}\,J_{\ell+1/2}(x)$ (@eq:bsl-spherical). Ba hàm đầu tiên là
$$ j_0 = \frac{\sin x}{x} , \qquad j_1 = \frac{\sin x}{x^2} - \frac{\cos x}{x} , \qquad j_2 = \left(\frac{3}{x^3} - \frac{1}{x}\right)\sin x - \frac{3\cos x}{x^2} . $$
Gần tâm $j_\ell \approx x^\ell/\bigl(1\cdot 3\cdot 5\cdots(2\ell + 1)\bigr)$, nên $j_1 \approx x/3$. Ở xa $j_\ell \approx \sin(x - \ell\pi/2)/x$, một hàm sin có biên độ giảm theo $1/x$. Vì $j_0' = -j_1$, các không điểm của $j_0'$ cũng là các không điểm của $j_1$. Hai mode $j_\ell(z_kr/a)$ và $j_\ell(z_lr/a)$ trên cùng một quả cầu thì trực giao với trọng số $r^2$, khi cả hai số $z$ đều là không điểm của $j_\ell$, hoặc đều là không điểm của $j_\ell'$.

Một quả cầu có giá trị trên mặt được giữ cố định, như củ khoai tây ở @exr:bsl-potato, dùng các không điểm của $j_\ell$. Một khối không khí hình cầu nằm trong một vỏ cứng dùng các không điểm của $j_\ell'$ (@eq:bsl-ball).

| $\ell$ | không điểm của $j_\ell$ | không điểm của $j_\ell'$, sau $0$ |
| --- | --- | --- |
| 0 | 3,1416; 6,2832; 9,4248 | 4,4934; 7,7253; 10,9041 |
| 1 | 4,4934; 7,7253; 10,9041 | 2,0816; 5,9404; 9,2058 |
| 2 | 5,7635; 9,0950; 12,3229 | 3,3421; 7,2899; 10,6139 |
| 3 | 6,9879; 10,4171; 13,6980 | 4,5141; 8,5838; 11,9727 |

: Các không điểm đầu tiên của hàm Bessel cầu và của đạo hàm của chúng. {#tbl:f4-spherical-zeros}
