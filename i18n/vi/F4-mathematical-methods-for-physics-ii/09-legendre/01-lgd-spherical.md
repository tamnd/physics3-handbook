---
title: Phương trình Laplace trong tọa độ cầu
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/01-lgd-spherical.md
source_hash: "42be528b"
translator: agent
reviewed_by: ""
---

Mặt đất, bề mặt một quả cầu tích điện và lớp vỏ của nguyên tử đều là mặt cầu. Trong tọa độ Descartes, mặt cầu là $x^2 + y^2 + z^2 = a^2$, và một điều kiện trên nó trộn lẫn cả ba tọa độ. Trong tọa độ cầu, cũng mặt cầu ấy là $r = a$, chỉ một tọa độ giữ cố định, như cạnh $x = 0$ của tấm phẳng ở Chương 7. Vậy phương trình Laplace hẳn tách biến được theo $r$, $\theta$ và $\varphi$, và mỗi điều kiện trên mặt cầu hẳn chỉ rơi vào một thừa số.

## Tách biến

Các tọa độ là khoảng cách $r$ tới tâm, góc $\theta$ tính từ trục và góc $\varphi$ quay quanh trục (@fig:lgd-coords). F3, Chương 9, đã tìm toán tử Laplace theo các tọa độ này:
$$ \nabla^2 V = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial V}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial V}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 V}{\partial\varphi^2} . $$ {#eq:lgd-laplacian}

::: figure fig:lgd-coords {fig=f4-09-coords width=0.8}
Tọa độ cầu. Điểm P cách tâm khoảng $r$, lệch khỏi trục $z$ góc $\theta$ và quay quanh trục ấy góc $\varphi$ tính từ mặt phẳng chứa $x$ và $z$. Mặt cầu $r = a$ (nét mảnh) ứng với một giá trị của một tọa độ. Bài toán có trục đối xứng dọc theo $z$ thì không phụ thuộc vào $\varphi$.
:::

Bắt đầu với các bài toán có trục đối xứng, để $V$ không phụ thuộc vào $\varphi$ và số hạng cuối biến mất. Thử một tích, $V = R(r)\,\Theta(\theta)$, như Chương 7 đã làm. Thay vào @eq:lgd-laplacian, nhân với $r^2$ rồi chia cho $R\,\Theta$:
$$ \frac{1}{R}\frac{\mathrm{d}}{\mathrm{d}r}\left(r^2\frac{\mathrm{d}R}{\mathrm{d}r}\right) = -\frac{1}{\Theta\sin\theta}\frac{\mathrm{d}}{\mathrm{d}\theta}\left(\sin\theta\,\frac{\mathrm{d}\Theta}{\mathrm{d}\theta}\right) . $$
Vế trái chỉ phụ thuộc vào $r$, vế phải chỉ phụ thuộc vào $\theta$. Cả hai phải bằng cùng một hằng số, ta gọi là $\lambda$. Phần góc gọn hơn khi dùng biến $x = \cos\theta$. Khi đó $\mathrm{d}/\mathrm{d}\theta = -\sin\theta\,\mathrm{d}/\mathrm{d}x$ và $\sin^2\theta = 1 - x^2$, nên
$$ \frac{\mathrm{d}}{\mathrm{d}x}\left((1 - x^2)\frac{\mathrm{d}\Theta}{\mathrm{d}x}\right) + \lambda\,\Theta = 0 , \qquad \frac{\mathrm{d}}{\mathrm{d}r}\left(r^2\frac{\mathrm{d}R}{\mathrm{d}r}\right) = \lambda R . $$ {#eq:lgd-separated}
Phương trình góc chính là @eq:stl-legendre, bài toán Legendre của Chương 8. Khoảng $-1 < x < 1$ chạy từ cực nam tới cực bắc của mọi mặt cầu quanh tâm.

## Hai cực quyết định giá trị riêng

Thế gần một mặt cầu không có lí do gì để vô hạn trên trục. Vậy $\Theta$ phải hữu hạn tại cả hai cực, $x = 1$ và $x = -1$. Chương 8 đã cho thấy chỉ riêng điều kiện này chọn ra các giá trị riêng và hàm riêng (@eq:stl-legendre-eigen)
$$ \lambda = \ell(\ell + 1) , \qquad \Theta = P_\ell(\cos\theta) , \qquad \ell = 0, 1, 2, \dots $$ {#eq:lgd-eigen}
với $P_0 = 1$, $P_1 = x$, $P_2 = \tfrac{1}{2}(3x^2 - 1)$, v.v.

Với các giá trị khác thì hỏng ở đâu? Lấy $\lambda = \nu(\nu + 1)$ với $\nu$ không nguyên, và theo dõi nghiệm hữu hạn tại cực bắc, chuẩn về $1$ tại đó. Về phía cực nam nó tăng không giới hạn, như logarit của $1 + x$ (@fig:lgd-ends). Cực chỉ là một điểm trên mặt cầu, nhưng cùng thừa số ấy nằm trên mọi mặt cầu quanh tâm. Vậy thế sẽ vô hạn dọc suốt nửa âm của trục $z$. Đó là thế của một dây tích điện nằm trên trục, mà ở đó không có dây nào. Chỉ các số nguyên $\nu = \ell$ cho nghiệm hữu hạn tại cả hai cực, và nghiệm ấy là một đa thức.

::: figure fig:lgd-ends {fig=f4-09-ends width=1}
Các nghiệm của phương trình góc trong @eq:lgd-separated với $\lambda = \nu(\nu + 1)$, mỗi nghiệm hữu hạn tại cực bắc $x = 1$ và chuẩn về $1$ tại đó. Với $\nu = 2$ (màu nhấn) nghiệm là $P_2$, hữu hạn tại cả hai cực. Với $\nu = 1{,}8$ và $\nu = 2{,}2$ (nét đứt) nghiệm chạy tới $+\infty$ và tới $-\infty$ tại cực nam $x = -1$. (a) Cả khoảng. (b) Gần cực nam, theo $1 + x$ trên thang logarit từ $10^{-6}$ tới $1$. Ở đó hai nghiệm chạy đi theo những đường thẳng, đúng như logarit của $1 + x$.
:::

## Các lũy thừa theo bán kính

Với $\lambda = \ell(\ell + 1)$, phương trình bán kính trong @eq:lgd-separated là $(r^2R')' = \ell(\ell + 1)R$. Lũy thừa $R = r^k$ cho $k(k + 1) = \ell(\ell + 1)$, nên $k = \ell$ hoặc $k = -\ell - 1$. Nghiệm tổng quát có trục đối xứng là tổng của mọi tích:
$$ V(r, \theta) = \sum_{\ell=0}^{\infty}\left(A_\ell\,r^\ell + \frac{B_\ell}{r^{\ell+1}}\right)P_\ell(\cos\theta) . $$ {#eq:lgd-axial}
Hai lũy thừa hợp với hai miền (@fig:lgd-radial). Bên trong một quả cầu không chứa điện tích, $V$ phải hữu hạn tại tâm, nên mọi $B_\ell = 0$. Bên ngoài quả cầu, thế muốn tắt dần ở xa thì cần mọi $A_\ell = 0$. Sau đó các điều kiện trên mặt cầu $r = a$ quyết định những hệ số còn lại, mỗi $\ell$ một hệ số.

::: figure fig:lgd-radial {fig=f4-09-radial width=1}
Các thừa số theo bán kính trong @eq:lgd-axial với $\ell = 0$ tới $3$, chuẩn về $1$ trên mặt cầu $r = a$ (đường nét đứt). Bên trong, các lũy thừa $(r/a)^\ell$ (bên trái) hữu hạn tại tâm; bên ngoài, các lũy thừa $(a/r)^{\ell+1}$ (bên phải) tắt dần ở xa. $\ell$ càng lớn, cả hai thay đổi càng nhanh gần mặt cầu. Trường hợp $\ell = 1$ vẽ bằng màu nhấn.
:::

Những số hạng đầu là người quen cũ. Với $\ell = 0$ chúng là một hằng số và $1/r$, thế của một điện tích điểm. Với $\ell = 1$ chúng là $r\cos\theta = z$, thế của điện trường đều, và $\cos\theta/r^2$, thế của một lưỡng cực. Số hạng $r^2P_2$ trong tọa độ Descartes là $z^2 - \tfrac{1}{2}(x^2 + y^2)$. Toán tử Laplace của nó là $2 - 1 - 1 = 0$, một phép thử nhanh. Mỗi $r^\ell P_\ell$ là một đa thức bậc $\ell$ theo $x$, $y$ và $z$ có toán tử Laplace bằng không.

::: example ex:lgd-cos-sphere (Mặt cầu mang thế V0 cos θ)
Một vỏ mỏng bán kính $a = \qty{10}{cm}$ giữ thế $V = V_0\cos\theta$ trên bề mặt, với $V_0 = \qty{10}{V}$. Không có điện tích bên trong hay bên ngoài vỏ. Tìm thế ở mọi nơi, điện trường bên trong và điện tích trên vỏ.

*Ước lượng.* Thế trên vỏ là một $P_1$ thuần túy. Vậy chỉ $\ell = 1$ có mặt, cả bên trong lẫn bên ngoài, và điện trường bên trong phải cỡ $V_0/a = \qty{100}{V/m}$.

*Lời giải.* Bên trong chỉ còn $A_1$, và $A_1a = V_0$. Bên ngoài chỉ còn $B_1$, và $B_1/a^2 = V_0$. Vậy
$$ V = V_0\,\frac{r}{a}\cos\theta = V_0\,\frac{z}{a} \quad (r < a) , \qquad V = V_0\,\frac{a^2}{r^2}\cos\theta \quad (r > a) . $$ {#eq:lgd-cos-sphere}
Bên trong, điện trường đều, $\mathbf{E} = -\nabla V = -(V_0/a)\,\hat{\mathbf{z}}$, độ lớn \qty{100}{V/m} và hướng về cực nam. Bên ngoài, thế là thế của một lưỡng cực, $p\cos\theta/(4\pi\varepsilon_0 r^2)$, với $p = 4\pi\varepsilon_0 a^2 V_0 = \qty{1.11e-11}{C.m}$. Điện tích nằm trên vỏ, nơi thành phần điện trường theo bán kính nhảy bậc. Ngay bên ngoài $E_r = 2V_0\cos\theta/a$, ngay bên trong $E_r = -V_0\cos\theta/a$, nên
$$ \sigma = \varepsilon_0\left(E_r^\mathrm{out} - E_r^\mathrm{in}\right) = \frac{3\varepsilon_0 V_0}{a}\cos\theta , $$
tức là \qty{2.66e-9}{C/m^2} tại cực bắc (@fig:lgd-cos-sphere).

*Kiểm tra.* Mômen lưỡng cực của lớp điện tích này là $\int \sigma\,a\cos\theta\,\mathrm{d}A = (3\varepsilon_0V_0/a)\,a\cdot 2\pi a^2\cdot\tfrac{2}{3} = 4\pi\varepsilon_0 a^2V_0$, đúng bằng $p$. Hai biểu thức của thế trùng nhau trên vỏ, như phải thế.
:::

::: figure fig:lgd-cos-sphere {fig=f4-09-cos-sphere width=0.8}
Thế trong @ex:lgd-cos-sphere trên một mặt phẳng chứa trục. Các đường đẳng thế $V = \pm 2$, $\pm 4$, $\pm 6$ và $\pm\qty{8}{V}$ thẳng và cách đều bên trong vỏ, nơi điện trường đều. Bên ngoài chúng là các đường đẳng thế của một lưỡng cực. Điện tích trên vỏ, $\sigma \propto \cos\theta$, dương ở nửa trên (màu nhấn) và âm ở nửa dưới.
:::

Vỏ cầu trong @ex:lgd-cos-sphere không chỉ là một ví dụ sách vở. @sec:lgd-spheres cho thấy một quả cầu kim loại trong điện trường đều mang đúng lớp điện tích $\sigma \propto \cos\theta$ ấy, và điện trường nó tạo ra bên ngoài cũng là của một lưỡng cực.

::: check chk:lgd-spherical
1. Hai lũy thừa nào của $r$ đi cùng $P_3(\cos\theta)$? Lũy thừa nào được phép có mặt bên trong một quả cầu không chứa điện tích?
2. $V = r^2P_2(\cos\theta) + 1/r$ có phải là nghiệm của phương trình Laplace không? Ở đâu?
3. Vì sao điều kiện tại hai cực loại bỏ $\lambda = 3$ trong @eq:lgd-separated?
:::
