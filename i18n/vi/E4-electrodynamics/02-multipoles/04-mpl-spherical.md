---
title: Mômen cầu
source: content/E4-electrodynamics/02-multipoles/04-mpl-spherical.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Các mômen Descartes tăng nhanh. Một tenxơ đối xứng hạng $\ell$ trong ba chiều có $(\ell + 1)(\ell + 2)/2$ thành phần, và các vết lấy đi $(\ell - 1)\ell/2$ trong số đó, còn lại $2\ell + 1$ (@ex:lgd-degree-two). Với bát cực, $\ell = 3$, đó là 7 con số trong 10, và việc theo dõi các vết trở nên nặng nề. Các hàm điều hoà cầu của F4 cho trực tiếp $2\ell + 1$ con số tự do của mỗi bậc, không cần bỏ vết nào.

## Mômen từ các hàm điều hoà cầu

F4 đã viết chuỗi với một đa thức Legendre cho mỗi điện tích, $P_\ell(\cos\gamma_n)$, trong đó $\gamma_n$ là góc giữa điểm ở xa và điện tích (@eq:lgd-multipole). **Định lí cộng** của các hàm điều hoà cầu tách đa thức ấy thành một phần cho điện tích và một phần cho điểm ở xa [@jackson1999, Mục 3.6]:
$$ P_\ell(\cos\gamma) = \frac{4\pi}{2\ell + 1}\sum_{m=-\ell}^{\ell}Y_\ell^{m*}(\theta', \varphi')\,Y_\ell^m(\theta, \varphi) , $$ {#eq:mpl-addition}
với các hàm $Y_\ell^m$ của @eq:lgd-ylm. Thay vào @eq:lgd-multipole, thế bên ngoài một mặt cầu chứa mọi điện tích là
$$ V(\mathbf{r}) = \frac{1}{\varepsilon_0}\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}\frac{q_{\ell m}}{2\ell + 1}\,\frac{Y_\ell^m(\theta, \varphi)}{r^{\ell+1}} , \qquad q_{\ell m} = \sum_n q_n\,r_n^\ell\,Y_\ell^{m*}(\theta_n, \varphi_n) . $$ {#eq:mpl-spherical}
Các số $q_{\ell m}$ là các **mômen cầu**. Với một mật độ trơn, tổng trở thành $\int\rho\,r'^\ell\,Y_\ell^{m*}\,\mathrm{d}V'$. Thế là thực, và $Y_\ell^{-m} = (-1)^mY_\ell^{m*}$, nên $q_{\ell,-m} = (-1)^m q_{\ell m}^*$. Với mỗi $\ell$, mômen $q_{\ell 0}$ là thực, và mỗi cặp $\pm m$ cho một số phức, tức hai số thực. Tổng cộng là $1 + 2\ell$ số thực, đúng bằng số mômen Descartes sau khi bỏ vết.

## Bên trong và bên ngoài

Cũng định lí cộng ấy dùng được theo chiều ngược lại. Tại một điểm gần gốc toạ độ hơn mọi điện tích, @eq:lgd-inverse lấy $r_< = r$ và $r_> = r_n$, và
$$ V(\mathbf{r}) = \frac{1}{\varepsilon_0}\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}\frac{r^\ell\,Y_\ell^m(\theta, \varphi)}{2\ell + 1}\sum_n\frac{q_n\,Y_\ell^{m*}(\theta_n, \varphi_n)}{r_n^{\ell+1}} . $$ {#eq:mpl-inside}
Các mômen trong giờ mang thừa số $r_n^{-\ell-1}$, nên các điện tích ở xa đóng góp ít vào các số hạng bậc cao, và thế gần gốc toạ độ là tổng của các đa thức điều hoà $r^\ell Y_\ell^m$. Nếu điện tích nằm ở cả hai phía của điểm đang xét, chuỗi tách ra tại điểm đó: các điện tích nằm trong bán kính $r$ cho chuỗi ngoài, còn các điện tích nằm ngoài cho chuỗi trong.

Hai điện tích bằng nhau $q$ ở $z = \pm a$ cho thấy chuỗi trong nói gì. Chỉ còn lại các $\ell$ chẵn với $m = 0$, và
$$ V = \frac{2q}{4\pi\varepsilon_0a}\left(1 + \frac{r^2}{a^2}P_2(\cos\theta) + \frac{r^4}{a^4}P_4(\cos\theta) + \cdots\right) . $$
Số hạng $\ell = 2$ bằng $(z^2 - \tfrac{1}{2}x^2 - \tfrac{1}{2}y^2)/a^2$ nhân với số hạng đầu. Một điện tích thử dương ở tâm bị đẩy ngược về dọc theo $z$ và bị đẩy ra xa dọc theo $x$ và $y$. Đây là điểm yên ngựa của định lí Earnshaw (@sec:bnd-uniqueness): gần một điểm bất kì không có điện tích, số hạng khác không đầu tiên sau hằng số là một đa thức điều hoà, và không đa thức điều hoà nào có cực tiểu. Bẫy Paul của @ex:bnd-paul là một số hạng $\ell = 2$ thuần tuý của chuỗi trong này, với dấu đổi theo thời gian.

## Descartes và cầu đặt cạnh nhau

Viết $r^\ell Y_\ell^{m*}$ thành đa thức theo $x$, $y$ và $z$ từ @eq:lgd-ylm, rồi so sánh từng số hạng với @eq:mpl-moments. Với $\ell = 1$, $rY_1^{0} = \sqrt{3/4\pi}\,z$ và $rY_1^{1*} = -\sqrt{3/8\pi}\,(x - iy)$. Với $\ell = 2$, $r^2Y_2^{2*} = \tfrac{1}{4}\sqrt{15/2\pi}\,(x - iy)^2$, và $(x - iy)^2 = x^2 - y^2 - 2ixy$, với $\sum q_n(x_n^2 - y_n^2) = (Q_{xx} - Q_{yy})/3$ và $\sum q_nx_ny_n = Q_{xy}/3$. @tbl:mpl-dictionary tập hợp các kết quả.

| $\ell$ | Descartes | Cầu |
| --- | --- | --- |
| 0 | $q$ | $q_{00} = q/\sqrt{4\pi}$ |
| 1 | $p_x$, $p_y$, $p_z$ | $q_{10} = \sqrt{3/4\pi}\,p_z$, $\quad q_{11} = -\sqrt{3/8\pi}\,(p_x - ip_y)$ |
| 2 | $Q_{zz}$ | $q_{20} = \tfrac{1}{2}\sqrt{5/4\pi}\,Q_{zz}$ |
| 2 | $Q_{xz}$, $Q_{yz}$ | $q_{21} = -\tfrac{1}{3}\sqrt{15/8\pi}\,(Q_{xz} - iQ_{yz})$ |
| 2 | $Q_{xx} - Q_{yy}$, $Q_{xy}$ | $q_{22} = \tfrac{1}{12}\sqrt{15/2\pi}\,(Q_{xx} - 2iQ_{xy} - Q_{yy})$ |

: Các mômen tới $\ell = 2$ dưới cả hai dạng, với các hàm $Y_\ell^m$ của @eq:lgd-ylm. Các mômen có $m$ âm suy ra từ $q_{\ell,-m} = (-1)^mq_{\ell m}^*$. {#tbl:mpl-dictionary}

Bảng sắp xếp năm con số của $Q_{ij}$ theo cách chúng biến đổi khi quay quanh trục $z$. Mômen $q_{20}$ không đổi khi quay một góc $\varphi_0$ quanh $z$. Mômen $q_{21}$ được nhân thêm pha $e^{-i\varphi_0}$, còn $q_{22}$ được nhân thêm pha $e^{-2i\varphi_0}$, nên chúng lặp lại sau một vòng và sau nửa vòng. Phép quay quanh một trục bất kì trộn năm mômen $q_{2m}$ với nhau và không bao giờ trộn chúng với $q_{1m}$ hay $q_{3m}$. Vì thế tổng $\sum_m\lvert q_{\ell m}\rvert^2$ như nhau trong mọi hệ trục, và đó là thước đo độ mạnh của mỗi bậc mà F4 đã dùng cho Trái Đất (@eq:lgd-lowes).

@fig:mpl-harmonics đặt một hệ điện tích đơn giản cạnh mỗi hình mẫu. Tứ cực thẳng chỉ có $q_{20}$. Tứ cực vuông chỉ có $q_{2,\pm 2}$. Cặp nam châm ngược chiều ở phần mở đầu, gồm hai lưỡng cực dọc theo $z$ đặt cạnh nhau dọc theo $x$, có thế từ tỉ lệ với $xz/r^5$, nên nó chỉ có $m = \pm 1$.

::: figure fig:mpl-harmonics {fig=e4-02-harmonics width=1}
Các hình mẫu $\mathrm{Re}\,Y_\ell^m$ trên mặt cầu với $\ell = 0$, $1$, $2$ và $m \ge 0$, phần dương màu nhấn và phần âm màu xám, nhìn từ góc \qty{20}{°} phía trên xích đạo. Dưới mỗi hình mẫu là một hệ điện tích điểm có mômen đầu tiên mang đúng hình mẫu đó và không có hình mẫu nào khác. Đó là một điện tích; một cặp dọc theo $z$; một cặp dọc theo $x$; ba điện tích thẳng hàng $q$, $-2q$, $q$ dọc theo $z$; hai cặp ngược chiều trong mặt phẳng $xz$; và hình vuông trong mặt phẳng $xy$.
:::

::: example ex:mpl-square (Tứ cực vuông dưới cả hai dạng)
Tìm các mômen cầu của tứ cực vuông ở @fig:mpl-quads (b), và kiểm tra rằng @eq:mpl-spherical cho cùng thế với @eq:mpl-expansion.

*Ước lượng.* Hình vuông không có trục đối xứng dọc theo $z$, và phép quay $90°$ quanh $z$ đổi dấu mọi điện tích. Vậy $q_{20}$ phải bằng không, và chỉ những mômen đổi dấu dưới phép quay đó mới còn lại. Đó là $m = \pm 2$, vì $e^{\pm 2i\cdot 90°} = -1$.

*Lời giải.* Từ tenxơ, $Q_{xx} - Q_{yy} = 12qa^2$, và $Q_{zz} = Q_{xz} = Q_{yz} = Q_{xy} = 0$. @tbl:mpl-dictionary cho $q_{20} = q_{21} = 0$ và
$$ q_{22} = q_{2,-2} = \tfrac{1}{12}\sqrt{15/2\pi}\times 12qa^2 = \sqrt{15/2\pi}\;qa^2 = 1.545\,qa^2 . $$
Hai số hạng của @eq:mpl-spherical cộng lại bằng hai lần phần thực của một số hạng:
$$ V = \frac{2\,q_{22}}{5\varepsilon_0r^3}\,\mathrm{Re}\,Y_2^2 = \frac{2qa^2}{5\varepsilon_0r^3}\,\frac{15}{2\pi}\,\frac{\sin^2\theta\cos 2\varphi}{4} = \frac{3qa^2\sin^2\theta\cos 2\varphi}{4\pi\varepsilon_0r^3} . $$
@eq:mpl-expansion cho $Q_{ij}x_ix_j/(8\pi\varepsilon_0r^5) = 6qa^2(x^2 - y^2)/(8\pi\varepsilon_0r^5)$, và $x^2 - y^2 = r^2\sin^2\theta\cos 2\varphi$. Hai kết quả trùng nhau.

*Kiểm tra.* Trên trục $x$, cách tâm $r$, thế chính xác là $q/(4\pi\varepsilon_0)\,[1/(r - a) + 1/(r + a) - 2/\sqrt{r^2 + a^2}]$, khi $r \gg a$ bằng $3qa^2/(4\pi\varepsilon_0r^3)$, đúng như công thức cho tại $\theta = 90°$, $\varphi = 0$.
:::

Các mômen cầu còn cho biết một hệ lượng tử có thể có những mômen nào. Một hạt nhân có spin $I$ chỉ có thể có mômen tới bậc $\ell = 2I$. Vậy các hạt nhân có spin $0$ hoặc $1/2$, như $^{4}\mathrm{He}$, $^{12}\mathrm{C}$ và proton, hoàn toàn không có mômen tứ cực, và các hạt nhân ở @sec:mpl-quadrupole đều có spin bằng $1$ trở lên [@krane1988].

::: check chk:mpl-spherical
1. Cần bao nhiêu số thực để xác định các mômen bậc $\ell = 4$? Một tenxơ đối xứng hạng 4 có bao nhiêu thành phần?
2. Trong các mômen bậc 2 của một hệ điện tích, chỉ $q_{21}$ và $q_{2,-1}$ khác không. Những thành phần nào của $Q_{ij}$ khác không?
3. Vì sao chuỗi trong @eq:mpl-inside không có số hạng $\ell = 1$ tại tâm một hình lập phương có tám điện tích bằng nhau ở các đỉnh? Số hạng đầu tiên sau hằng số là số hạng nào?
:::
