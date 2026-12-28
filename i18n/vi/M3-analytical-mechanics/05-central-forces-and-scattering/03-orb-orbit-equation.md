---
title: Hình dạng của quỹ đạo
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/03-orb-orbit-equation.md
source_hash: "74aafc8e"
translator: agent:m1ch12
reviewed_by: ""
---

Các phép cầu phương của @eq:orb-quadrature cho $t(r)$ và $\phi(r)$. Để thấy hình dạng của một quỹ đạo, ta muốn có $r$ là hàm của $\phi$, không có thời gian trong đó. M1 đã tìm ra phương trình này cho hấp dẫn (@sec:binet). Mục này rút ra nó cho mọi lực xuyên tâm từ phương trình theo phương bán kính, giải nó cho hấp dẫn và cho lò xo, và hỏi những lực nào cho các quỹ đạo khép kín.

## Phương trình quỹ đạo

Dùng góc làm biến thay cho thời gian, và $u = 1/r$ thay cho $r$. Viết dấu phẩy trên cho $\mathrm{d}/\mathrm{d}\phi$. Với $\dot\phi = \ell u^2/\mu$ từ @eq:orb-ell,

$$ \dot r = -\frac{1}{u^2}\,u'\dot\phi = -\frac{\ell}{\mu}\,u' , \qquad \ddot r = -\frac{\ell}{\mu}\,u''\dot\phi = -\frac{\ell^2u^2}{\mu^2}\,u'' . $$

Thế các biểu thức này vào phương trình theo phương bán kính @eq:orb-radial, với $\mu r\dot\phi^2 = \ell^2u^3/\mu$ và $U'(r) = -u^2\,\mathrm{d}U/\mathrm{d}u$, rồi chia cho $-\ell^2u^2/\mu$:

$$ u'' + u = -\frac{\mu}{\ell^2}\,\frac{\mathrm{d}U}{\mathrm{d}u} . $$ {#eq:orb-binet}

Đây là phương trình quỹ đạo, tức phương trình Binet của @eq:binet cho mọi $U$. Năng lượng cho một tích phân đầu của nó. Với $\dot r = -(\ell/\mu)u'$, @eq:orb-radial-energy trở thành

$$ u'^2 + u^2 = \frac{2\mu}{\ell^2}\,\bigl(E - U\bigr) . $$ {#eq:orb-energy-u}

Vế trái là rào thế và động năng theo phương bán kính, cả hai đo theo đơn vị $\ell^2/(2\mu)$.

## Hấp dẫn: elip có tâm lực ở một tiêu điểm

Với $U = -\kappa/r = -\kappa u$, vế phải của @eq:orb-binet là hằng số $\mu\kappa/\ell^2$. Gọi nghịch đảo của nó là $p = \ell^2/(\mu\kappa)$. Phương trình này là phương trình của một lò xo chịu một lực không đổi, với $\phi$ đóng vai thời gian:

$$ u'' + u = \frac1p , \qquad u = \frac{1 + e\cos(\phi - \varpi)}{p} . $$ {#eq:orb-kepler}

Hằng số $\varpi$ là hướng của điểm gần, và $e$ suy ra từ năng lượng. Thế nghiệm vào @eq:orb-energy-u: $e^2 = 1 + 2E\ell^2/(\mu\kappa^2)$. Đây là đường conic của @eq:orbit và @eq:ellipse-polar, với $p$ là tham số tiêu $a(1 - e^2)$. Với $E < 0$, $e < 1$ và quỹ đạo là một elip có tâm lực ở một tiêu điểm. Nghiệm có chu kì $2\pi$ theo $\phi$, nên quỹ đạo khép kín sau một vòng, và nó có một điểm gần (@fig:orb-ellipses a).

::: figure fig:orb-ellipses {fig=m3-05-ellipses width=1}
Cùng một elip dưới hai lực. (a) Với lực kéo $-\kappa/r^2$, tâm lực ở một tiêu điểm: trong mỗi vòng có một điểm gần và một điểm xa, ở hai phía đối nhau của tâm. (b) Với lò xo, $-kr$, tâm lực là tâm của elip: trong mỗi vòng có hai điểm gần và hai điểm xa.
:::

## Lò xo: elip có tâm lực ở chính giữa

Với $U = \tfrac12 kr^2 = \tfrac12 k/u^2$, @eq:orb-binet có dạng $u'' + u = \mu k/(\ell^2u^3)$, không tuyến tính. Nhưng có thể tìm quỹ đạo dễ dàng theo cách khác. Trong tọa độ Descartes hai chuyển động tách rời nhau, $\mu\ddot x = -kx$ và $\mu\ddot y = -ky$, và khi các trục tọa độ nằm dọc theo các trục của quỹ đạo, $x = X\cos\omega t$ và $y = Y\sin\omega t$, với $\omega = \sqrt{k/\mu}$. Vậy $x^2/X^2 + y^2/Y^2 = 1$: một elip có tâm ở tâm lực. Trong tọa độ cực,

$$ \frac{1}{r^2} = \frac{\cos^2\phi}{X^2} + \frac{\sin^2\phi}{Y^2} = A + B\cos 2(\phi - \varpi) , $$ {#eq:orb-hooke}

với $A = \tfrac12(1/X^2 + 1/Y^2)$, $B = \tfrac12|1/X^2 - 1/Y^2|$, và $\varpi$ là hướng của một điểm gần. @exr:orb-hooke thu được kết quả này từ @eq:orb-energy-u. Thừa số $2(\phi - \varpi)$ cho thấy có hai điểm gần trong mỗi vòng, cách nhau $180^\circ$ (@fig:orb-ellipses b). Từ một điểm gần đến điểm xa tiếp theo, quỹ đạo quay $90^\circ$; với hấp dẫn nó quay $180^\circ$.

## Góc cận viễn

Mọi quỹ đạo liên kết trong một lực xuyên tâm đều dao động giữa hai điểm cận viễn $r_1$ và $r_2$ của nó. Đường đi của nó đối xứng qua đường nối từ tâm tới mỗi điểm cận viễn, vì các phương trình không đổi khi thời gian chạy ngược và $\phi$ đổi dấu. Vậy toàn bộ quỹ đạo được ghép từ các bản sao của một cung, đi từ một điểm gần tới điểm xa tiếp theo, mỗi bản sao quay đi cùng một góc. Góc đó là **góc cận viễn** $\psi$. Theo @eq:orb-quadrature,

$$ \psi = \int_{r_1}^{r_2}\frac{\ell\,\mathrm{d}r}{r^2\sqrt{2\mu\,(E - U(r)) - \ell^2/r^2}} . $$ {#eq:orb-psi-integral}

Hấp dẫn cho $\psi = 180^\circ$ và lò xo cho $\psi = 90^\circ$, với mọi quỹ đạo. Các lực khác cho những góc phụ thuộc vào quỹ đạo. Với một quỹ đạo gần tròn, @eq:orb-power-ratio cho ngay $\psi$. Bán kính dao động vào ra với tần số góc $\omega_r$, nên nó đi từ giá trị nhỏ nhất tới giá trị lớn nhất trong thời gian $\pi/\omega_r$, trong khi góc tăng thêm $\dot\phi\,\pi/\omega_r$:

$$ \psi = \pi\,\frac{\dot\phi}{\omega_r} = \frac{\pi}{\sqrt{n + 3}} . $$ {#eq:orb-psi-circle}

Với $n = -1$ góc này là $127{,}3^\circ$, với $n = 0$ (một lực kéo có độ lớn không đổi) là $103{,}9^\circ$, và với $n = -2{,}5$ là $254{,}6^\circ$. Nếu $2\psi$ không bằng $360^\circ$ nhân với một tỉ số của hai số nguyên, các điểm gần không bao giờ trở lại cùng một chỗ, và quỹ đạo lấp đầy một vành giữa hai đường tròn $r_1$ và $r_2$: một hình hoa hồng (@fig:orb-rosettes).

::: figure fig:orb-rosettes {fig=m3-05-rosettes interactive=orb-precession width=1}
Quỹ đạo của bốn lực $-kr^n$ dao động giữa $r_1 = 1$ và $r_2 = 3$ (các đường tròn nét đứt), theo @eq:orb-binet. (a) Lò xo: một elip có tâm ở tâm lực. (b) Hấp dẫn: một elip có tâm lực ở một tiêu điểm. (c) $n = -1$: $\psi = 124{,}3^\circ$, nên mỗi điểm gần còn thiếu $111{,}4^\circ$ mới đủ một vòng tính từ điểm gần trước nó. (d) $n = -2{,}5$: $\psi = 259{,}9^\circ$, và mỗi điểm gần vượt quá một vòng $159{,}8^\circ$.
:::

Với các quỹ đạo không gần tròn, phải tính đầy đủ tích phân @eq:orb-psi-integral. @fig:orb-apsidal so sánh hai cách. Với các quỹ đạo có $r_2 = 3r_1$, các góc khác @eq:orb-psi-circle vài độ, trừ ở $n = -2$ và $n = 1$, nơi chúng trùng nhau với mọi quỹ đạo.

::: figure fig:orb-apsidal {fig=m3-05-apsidal width=0.72}
Góc cận viễn $\psi$ theo số mũ $n$ của lực $-kr^n$. Đường cong là $180^\circ/\sqrt{n + 3}$ cho các quỹ đạo gần tròn, @eq:orb-psi-circle; các chấm là các quỹ đạo có $r_2 = 3r_1$, theo @eq:orb-psi-integral. Chỉ hấp dẫn ($180^\circ$) và lò xo ($90^\circ$) cho cùng một góc trong cả hai trường hợp.
:::

## Định lí Bertrand

Những lực nào cho các quỹ đạo khép kín? Một quỹ đạo khép kín khi $2\psi$ bằng $360^\circ$ nhân với một số hữu tỉ, để sau một số vòng nào đó điểm gần trở lại đúng chỗ ban đầu. Năm 1873, Joseph Bertrand chứng minh rằng chỉ có hai lực làm khép kín mọi quỹ đạo liên kết [@bertrand1873]. Đó là **định lí Bertrand**: trong các lực xuyên tâm, chỉ có lực kéo $U = -\kappa/r$ và lò xo $U = \tfrac12 kr^2$ cho một đường đi khép kín với mọi quỹ đạo liên kết.

Ý tưởng của chứng minh nằm trong @fig:orb-apsidal. Một quỹ đạo khép kín gần một đường tròn bán kính $r_0$ bất kì cần $\psi = \pi/\sqrt{3 + r_0U''/U'}$ là một bội hữu tỉ của $\pi$ tại mọi $r_0$. Góc này không thể nhảy từ một giá trị hữu tỉ sang giá trị khác khi $r_0$ thay đổi, nên $r_0U''/U'$ phải như nhau ở mọi bán kính, và lực là một lũy thừa, $F = -kr^n$. Khi đó các quỹ đạo rộng phải cho cùng $\psi$ như các quỹ đạo hẹp. Bertrand chứng minh rằng điều này chỉ đúng với $n + 3 = 1$ và $n + 3 = 4$. Theo lời ông, mọi định luật lực hút đều cho phép có quỹ đạo khép kín, nhưng định luật của tự nhiên là định luật duy nhất bắt buộc chúng.

Định lí giải thích vì sao quỹ đạo của các hành tinh gần như khép kín đến vậy. Nó cũng lật ngược câu hỏi. Một hành tinh có quỹ đạo quay chậm đang bị kéo bởi một thứ gì đó ngoài một lực tỉ lệ nghịch với bình phương khoảng cách. Mục sau đo sự quay đó.

::: example ex:orb-spiral (Tìm lực từ quỹ đạo)
*Bài toán.* Một vật chuyển động trên đường xoắn ốc $r = r_0e^{c\phi}$, với $c$ là một hằng số, và lực tác dụng lên nó hướng về gốc. Tìm lực, và năng lượng của quỹ đạo.

*Lời giải.* Ở đây $u = e^{-c\phi}/r_0$, nên $u'' = c^2u$. Phương trình quỹ đạo @eq:orb-binet cho

$$ (1 + c^2)\,u = -\frac{\mu}{\ell^2}\,\frac{\mathrm{d}U}{\mathrm{d}u} , \qquad U = -\frac{\ell^2(1 + c^2)}{2\mu}\,u^2 = -\frac{\ell^2(1 + c^2)}{2\mu r^2} . $$

Lực $-U'(r) = -\ell^2(1 + c^2)/(\mu r^3)$ kéo vào trong theo $1/r^3$. Với $u' = -cu$, @eq:orb-energy-u cho $(c^2 + 1)u^2 = (2\mu/\ell^2)E + (1 + c^2)u^2$, nên $E = 0$.

*Kiểm tra.* Một lực kéo $1/r^3$ có dạng của rào thế. Thế năng hiệu dụng của nó, $U_\mathrm{eff} = (\ell^2 - \ell^2(1 + c^2))/(2\mu r^2) = -c^2\ell^2/(2\mu r^2)$, không có cực tiểu, nên không có đường tròn nào bền, như @eq:orb-power-ratio nói với $n = -3$. Với $E = 0$, vật xoắn ốc ra vô cùng theo một chiều và xoắn ốc vào tâm theo chiều kia.
:::

::: check chk:orb-orbit-equation
1. Tìm lực ứng với $u'' + u = 0$. Mô tả các quỹ đạo của nó.
2. Một quỹ đạo trong $U = -\kappa/r$ có $E = 0$. Tìm $e$, và gọi tên quỹ đạo.
3. Tìm góc cận viễn của một quỹ đạo gần tròn với lực $-kr^2$. Quỹ đạo có khép kín không?
4. Một lực cho $\psi = 135^\circ$ với mọi quỹ đạo liên kết. Sau bao nhiêu vòng thì một quỹ đạo khép kín? Định lí Bertrand có cho phép một lực như vậy không?
:::
