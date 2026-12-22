---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/solutions.md
source_hash: "54263616"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anf-ready
1. $|-1 - i| = \sqrt{2}$ và góc là $-3\pi/4$, nên $-1 - i = \sqrt{2}\,e^{-3\pi i/4}$.
2. $(2 + i)(1 - 3i) = 2 - 6i + i + 3 = 5 - 5i$, và $1/(1 + i) = (1 - i)/2$.
3. $\partial u/\partial x = 2x$, $\partial u/\partial y = -2y$, và $\nabla^2 u = 2 - 2 = 0$.
4. $\nabla \ln s = \hat{\mathbf{s}}/s = (x, y)/s^2$, vectơ đơn vị hướng ra xa gốc tọa độ chia cho $s$.
5. $\phi = \cos t \sin t = \tfrac{1}{2}\sin 2t$, nên $\mathrm{d}\phi/\mathrm{d}t = \cos 2t$.
:::

::: answer chk:anf-maps
1. Trên $y = 1$, $z = x + i$ và $w = x^2 - 1 + 2ix$, nên $u = v^2/4 - 1$, một parabol mở sang phải. Nó cắt trục thực tại $w = -1$, ảnh của $z = i$.
2. Đường tròn $|w| = \tfrac{1}{2}$, và điểm $1/(2i) = -\tfrac{1}{2}i$.
3. $e^{\ln 2}\,e^{i\pi/2} = 2i$.
4. $\ln(-e) = 1 + i\pi$ và $\sqrt{-9} = 3i$.
5. Hàm $\ln z$ trơn tăng thêm $4\pi i$. Hàm $\sqrt{z}$ trơn là $e^{it/2}$, bằng $e^{2\pi i} = 1$ sau hai vòng: trở về điểm xuất phát.
:::

::: answer chk:anf-derivative
1. $z^3$ và $e^{-z}$. Với $\operatorname{Re} z = x$ và với $z + \bar{z} = 2x$, $v = 0$ và $u_x \ne v_y$.
2. $3(1 + i)^2 = 3 \times 2i = 6i$.
3. $f' = -1/z^2 = -\tfrac{1}{4}$: hệ số giãn là $\tfrac{1}{4}$ và góc quay là $180^\circ$.
4. $u_x = e^x \cos y = v_y$ và $v_x = e^x \sin y = -u_y$. Hàm đó là $e^z$.
:::

::: answer chk:anf-potentials
1. Không: $\nabla^2(x^2 + y^2) = 4$. Có: $\partial^2/\partial x^2$ cho $-e^{-y}\cos x$ và $\partial^2/\partial y^2$ cho $+e^{-y}\cos x$. Nó là phần thực của $e^{iz}$.
2. $\Phi = -(\lambda/2\pi\varepsilon_0)\ln(z - 2i)$.
3. $E_x - iE_y = -\Phi' = E_0$, nên điện trường là $E_0$ theo $x$. Các mặt đẳng thế là các đường thẳng $x = \text{const}$, và các đường sức là các đường thẳng $y = \text{const}$, trên đó $\psi = -E_0 y$ không đổi.
4. Thông lượng là $\psi(\theta = 0) - \psi(\theta = \pi/2) = (\lambda/2\pi\varepsilon_0)(\pi/2) = \lambda/(4\varepsilon_0) = \qty{28.2352}{V}$, một phần tư của $\lambda/\varepsilon_0$.
:::

## Bài tập

::: answer exr:anf-predict-check
(a) $0{,}65 + 0{,}72i$, $1{,}05 + 0{,}88i$, $0{,}85 + 1{,}32i$, $0{,}45 + 1{,}08i$. (b) $0{,}43081$, $0{,}48332$, $0{,}46648$, $0{,}41183$; trung bình $0{,}44811$ khác $0{,}2\sqrt{5} = 0{,}44721$ không quá 0,2 phần trăm. (c) $92{,}64^\circ$.
:::

::: solution exr:anf-predict-check
(a) Các đỉnh là $0{,}9 + 0{,}4i$, $1{,}1 + 0{,}4i$, $1{,}1 + 0{,}6i$ và $0{,}9 + 0{,}6i$. Bình phương lên, $(0{,}9 + 0{,}4i)^2 = 0{,}81 - 0{,}16 + 0{,}72i = 0{,}65 + 0{,}72i$, $(1{,}1 + 0{,}4i)^2 = 1{,}21 - 0{,}16 + 0{,}88i = 1{,}05 + 0{,}88i$, $(1{,}1 + 0{,}6i)^2 = 1{,}21 - 0{,}36 + 1{,}32i = 0{,}85 + 1{,}32i$ và $(0{,}9 + 0{,}6i)^2 = 0{,}81 - 0{,}36 + 1{,}08i = 0{,}45 + 1{,}08i$.

(b) Dây cung từ $z_1^2$ tới $z_2^2$ là $z_2^2 - z_1^2 = (z_2 - z_1)(z_2 + z_1)$, có độ dài $0{,}2\,|z_1 + z_2|$. Cạnh dưới cho $0{,}2\,|2{,}0 + 0{,}8i| = 0{,}43081$, cạnh phải $0{,}2\,|2{,}2 + 1{,}0i| = 0{,}48332$, cạnh trên $0{,}2\,|2{,}0 + 1{,}2i| = 0{,}46648$ và cạnh trái $0{,}2\,|1{,}8 + 1{,}0i| = 0{,}41183$. Trung bình là $0{,}44811$. Đạo hàm $2z_0 = 2 + i$ dự đoán $0{,}2 \times \sqrt{5} = 0{,}44721$ cho mọi cạnh. Các cạnh khác giá trị đó tới 8 phần trăm, vì $|2z|$ thay đổi trên hình vuông, nhưng trung bình khớp trong phạm vi 0,2 phần trăm.

(c) Tại $1{,}05 + 0{,}88i$, dây cung từ ảnh của đỉnh dưới bên trái là $0{,}40 + 0{,}16i$, ở góc $\arctan(0{,}16/0{,}40) = 21{,}80^\circ$, và dây cung tới ảnh của đỉnh trên bên phải là $-0{,}20 + 0{,}44i$, ở góc $114{,}44^\circ$. Góc giữa chúng là $92{,}64^\circ$. Ảnh gần một hình vuông, lớn hơn khoảng $2{,}24$ lần và quay khoảng $22^\circ$ tới $27^\circ$, và góc tiến tới $90^\circ$ khi hình vuông co lại.
:::

::: answer exr:anf-inverse-circle
(a) Đường tròn là $x^2 + y^2 = 2x$, và $\operatorname{Re}(1/z) = x/(x^2 + y^2) = \tfrac{1}{2}$; điểm $z = 0$ không có ảnh. (b) $\tfrac{1}{2}$. (c) Đường thẳng $v = -u$, bỏ đi điểm $0$.
:::

::: solution exr:anf-inverse-circle
(a) Đường tròn $|z - 1| = 1$ là $(x - 1)^2 + y^2 = 1$, hay $x^2 + y^2 = 2x$. Với $w = 1/z = (x - iy)/(x^2 + y^2)$, phần thực là $u = x/(x^2 + y^2) = x/(2x) = \tfrac{1}{2}$ tại mọi điểm của đường tròn trừ $z = 0$, nơi $1/z$ không xác định. Khi $z$ chạy quanh đường tròn về phía $0$, $w$ chạy dọc đường thẳng ra vô cùng, nên đường thẳng là toàn bộ ảnh. (b) $1/2 = \tfrac{1}{2}$, trên đường thẳng, với $v = 0$. (c) Trên $y = x$, $z = t(1 + i)$ với $t$ thực khác $0$, và $w = 1/\bigl(t(1 + i)\bigr) = (1 - i)/(2t)$. Khi $t$ chạy trên các số thực trừ $0$, $w$ chạy trên đường thẳng $v = -u$ trừ $0$: một đường thẳng qua gốc tọa độ đi tới một đường thẳng qua gốc tọa độ, với góc $45^\circ$ của nó đổi thành $-45^\circ$.
:::

::: answer exr:anf-log-values
(a) $1{,}083141 + 0{,}219564i$. (b) $0{,}693147 + 3{,}141593i$ và $1{,}570796i$. (c) $e^{-\pi/2} = 0{,}207880$. (d) $1 + 2i$. (e) $0{,}693147 + 4{,}712389i$ và $0{,}693147 - 1{,}570796i$, khác nhau $2\pi i$.
:::

::: solution exr:anf-log-values
(a) $e^{0{,}1}(\cos 0{,}2 + i \sin 0{,}2) = 1{,}105171 \times (0{,}980067 + 0{,}198669i) = 1{,}083141 + 0{,}219564i$.

(b) $-2$ có độ lớn $2$ và góc $\pi$, nên $\ln(-2) = \ln 2 + i\pi = 0{,}693147 + 3{,}141593i$. Số $i$ có độ lớn $1$ và góc $\pi/2$, nên $\ln i = i\pi/2 = 1{,}570796i$.

(c) $i^i = e^{i \ln i} = e^{i \cdot i\pi/2} = e^{-\pi/2} = 0{,}207880$, một số thực.

(d) $-3 + 4i$ có độ lớn $5$ và góc $\pi - \arctan(4/3) = 2{,}214297$. Căn chính có độ lớn $\sqrt{5} = 2{,}236068$ và góc $1{,}107149$: $2{,}236068 \times (0{,}447214 + 0{,}894427i) = 1 + 2i$. Kiểm tra: $(1 + 2i)^2 = 1 + 4i - 4 = -3 + 4i$.

(e) Từ @ex:anf-log-jump, $\ln(-1 + i) = 0{,}346574 + 2{,}356194i$, nên tổng là $0{,}693147 + 4{,}712389i$. Bình phương là $(-1 + i)^2 = 1 - 2i - 1 = -2i$, có độ lớn $2$ và góc chính $-\pi/2$, nên $\ln(-2i) = 0{,}693147 - 1{,}570796i$. Hai giá trị khác nhau $6{,}283185i = 2\pi i$. Các góc cộng lại thành $3\pi/2$, nằm ngoài khoảng $(-\pi, \pi]$, và giá trị chính đưa góc trở lại $2\pi$. Quy tắc $\ln(z_1 z_2) = \ln z_1 + \ln z_2$ với các giá trị chính chỉ đúng sai khác một bội của $2\pi i$.
:::

::: answer exr:anf-cr-test-more
(a) Có đạo hàm $f' = 2x$ chỉ trên đường thẳng $y = x$; không giải tích ở đâu cả. (b) Không có đạo hàm ở đâu cả. (c) Giải tích với $z \ne 0$, với $f' = -1/z^2$.
:::

::: solution exr:anf-cr-test-more
(a) $u = x^2$, $v = y^2$. Phương trình thứ nhất đòi $u_x = 2x = 2y = v_y$, đúng trên đường thẳng $y = x$; phương trình thứ hai đòi $v_x = 0 = -u_y = 0$, đúng ở mọi nơi. Vậy đạo hàm tồn tại trên đường thẳng $y = x$, ở đó nó bằng $u_x + iv_x = 2x$, và không ở đâu khác. Một đường thẳng không chứa miền mở nào, nên $f$ không giải tích ở đâu cả.

(b) $u = e^x \cos y$, $v = -e^x \sin y$. Phương trình thứ nhất đòi $e^x \cos y = -e^x \cos y$, nên $\cos y = 0$; phương trình thứ hai đòi $-e^x \sin y = e^x \sin y$, nên $\sin y = 0$. Hai điều này không bao giờ đúng cùng lúc, nên $f$, tức là $e^{\bar{z}}$, không có đạo hàm tại điểm nào.

(c) Với $s^2 = x^2 + y^2$: $u_x = (y^2 - x^2)/s^4$, $u_y = -2xy/s^4$, $v_x = 2xy/s^4$ và $v_y = (y^2 - x^2)/s^4$. Vậy $u_x = v_y$ và $v_x = -u_y$ tại mọi $z \ne 0$, với các đạo hàm riêng liên tục ở đó: $f$ giải tích trong mặt phẳng bỏ đi $0$. Đạo hàm là $u_x + iv_x = (y^2 - x^2 + 2ixy)/s^4 = -(x - iy)^2/s^4 = -\bar{z}^2/(z\bar{z})^2 = -1/z^2$.
:::

::: answer exr:anf-exp-estimate
Ước lượng: cạnh $0{,}07$, góc quay $29^\circ$, diện tích $0{,}005$. Tính được: cạnh $0{,}073891$, góc quay $28{,}648^\circ$, diện tích $0{,}0054598$.
:::

::: solution exr:anf-exp-estimate
Đạo hàm là $e^{z_0} = e^2\,e^{0{,}5i}$: hệ số giãn là $e^2$ và góc quay là $0{,}5$ rad. Với $e \approx 2{,}7$, $e^2 \approx 7{,}3$, nên cạnh khoảng $0{,}073$, gần $0{,}07$. Nửa radian là $0{,}5 \times 57^\circ \approx 29^\circ$. Diện tích tăng theo bình phương của hệ số giãn, nên nó khoảng $0{,}073^2 \approx 0{,}005$. Tính được: $e^2 = 7{,}389056$, cạnh là $0{,}073891$, góc quay $28{,}648^\circ$ và diện tích $e^4 \times 10^{-4} = 0{,}0054598$.
:::

::: answer exr:anf-read-map
(a) Tâm gần $0{,}5 - 0{,}5i$; ảnh của $h_1$ dài khoảng $0{,}11$ và chỉ lên trên, nên $f(z_0) \approx 0{,}5 - 0{,}5i$ và $f'(z_0) \approx 0{,}5i$. (b) $w = 1/z$. (c) Một ánh xạ tuyến tính đưa các đoạn thẳng tới các đoạn thẳng.
:::

::: solution exr:anf-read-map
(a) Ảnh nằm ở giữa ô lưới từ $0{,}45$ tới $0{,}55$ và từ $-0{,}55$ tới $-0{,}45$, nên tâm của nó gần $0{,}5 - 0{,}5i$. Ảnh của $h_1$ chạy từ gần $(0{,}555; -0{,}555)$ tới gần $(0{,}545; -0{,}445)$: dài khoảng $0{,}11$ và gần như thẳng lên trên. Cạnh $h_1$ dài $0{,}2$ và chỉ theo $+x$. Vậy ánh xạ giãn theo hệ số khoảng $0{,}11/0{,}2 = 0{,}55$ và quay khoảng $90^\circ$: $f'(z_0) \approx 0{,}5i$ trong phạm vi của số đọc. Cạnh nằm thấp hơn $z_0$ một khoảng $0{,}1$, nơi hệ số giãn hơi lớn hơn tại $z_0$, đó là lí do số đọc ra lớn hơn $0{,}5$.

(b) Với $w = iz/2$, $f' = i/2$, nhưng $f(z_0) = (i - 1)/2 = -0{,}5 + 0{,}5i$, sai chỗ. Với $w = 1/z$, $f(z_0) = 1/(1 + i) = 0{,}5 - 0{,}5i$ và $f'(z_0) = -1/(1 + i)^2 = -1/(2i) = i/2$: cả hai đều khớp. Với $w = z^2/4$, $f(z_0) = 2i/4 = 0{,}5i$ và $f'(z_0) = z_0/2 = 0{,}5 + 0{,}5i$, với hệ số giãn $0{,}707$ và góc quay $45^\circ$: không cái nào khớp. Ánh xạ là $w = 1/z$.

(c) Ánh xạ $Az + B$ nhân mọi bước với cùng một số $A$, nên nó đưa mỗi cạnh thẳng tới một đoạn thẳng. Các cạnh cong cần một đạo hàm thay đổi trên hình vuông, như $-1/z^2$.
:::

::: answer exr:anf-harmonic-partner
(a) $v = x^2 - y^2 + 2y$. (b) $f = iz^2 + 2z$. (c) Tại $z = i$, điểm $(0, 1)$. (d) $\nabla^2(x^2 + y^2) = 4 \ne 0$.
:::

::: solution exr:anf-harmonic-partner
(a) $u_{xx} = 0$ và $u_{yy} = 0$, nên $\nabla^2 u = 0$. Phương trình Cauchy-Riemann thứ nhất đòi $v_y = u_x = 2 - 2y$, nên $v = 2y - y^2 + g(x)$. Phương trình thứ hai đòi $v_x = g'(x) = -u_y = 2x$, nên $g = x^2 + C$, và $v(0) = 0$ cho $C = 0$: $v = x^2 - y^2 + 2y$.

(b) $iz^2 = i(x^2 - y^2) - 2xy$ và $2z = 2x + 2iy$, nên $iz^2 + 2z = (2x - 2xy) + i(x^2 - y^2 + 2y) = u + iv$.

(c) Theo @eq:anf-field, điện trường có độ lớn $|f'|$, và $f' = 2iz + 2$ bằng không tại $z = i$. Kiểm tra: $\nabla u = (2 - 2y, -2x)$ bằng không tại $(0, 1)$.

(d) $\nabla^2(x^2 + y^2) = 2 + 2 = 4$, nên $u$ không điều hòa, và theo @eq:anf-laplace nó không phải là phần thực của một hàm giải tích. Việc thử tìm cũng thất bại: $v_y = u_x = 2x$ cho $v = 2xy + g(x)$, và khi đó $v_x = 2y + g'(x)$ sẽ phải bằng $-u_y = -2y$, điều này cần $g'(x) = -4y$, nhưng $g$ không thể phụ thuộc vào $y$.
:::

::: answer exr:anf-two-wires
(a) $\Phi = -(\lambda/2\pi\varepsilon_0)\ln(z^2 - a^2)$. (b) $\Phi'(0) = 0$. (c) Thẳng lên trên, \qty{719.004}{V/m}. (d) $\Phi' = 0$ tại gốc tọa độ, nơi ánh xạ không giữ nguyên các góc.
:::

::: solution exr:anf-two-wires
(a) Mỗi dây thêm vào $-K\ln(z \mp a)$ với $K = \lambda/(2\pi\varepsilon_0) = \qty{35.9502}{V}$, và các lôgarit cộng lại: $\Phi = -K\ln(z + a) - K\ln(z - a) = -K\ln(z^2 - a^2)$.

(b) $\Phi' = -2Kz/(z^2 - a^2)$, bằng không tại $z = 0$. Hai dây đẩy một điện tích thử ở điểm giữa mạnh như nhau theo hai hướng ngược nhau.

(c) Tại $z = ia$, $z^2 - a^2 = -2a^2$ và $\Phi' = -2K(ia)/(-2a^2) = iK/a$. Theo @eq:anf-field, $E_x + iE_y = -\overline{iK/a} = iK/a$: điện trường chỉ thẳng lên trên, với độ lớn $K/a = \qty{35.9502}{V}/\qty{0.050}{m} = \qty{719.004}{V/m}$. Kiểm tra: mỗi dây cách $ia$ một khoảng $\sqrt{2}\,a = \qty{0.070711}{m}$ và cho $K/(\sqrt{2}\,a) = \qty{508.413}{V/m}$, hướng ra xa nó theo $(\pm 1, 1)/\sqrt{2}$. Các phần theo $x$ triệt tiêu và các phần theo $y$ cộng lại thành $2 \times 508{,}413/\sqrt{2} = \qty{719.004}{V/m}$.

(d) @eq:anf-orthogonal nói rằng các đường mức cắt nhau theo góc vuông ở nơi các gradient khác không, và các gradient có độ lớn $|\Phi'|$, bằng không tại gốc tọa độ. Gần gốc tọa độ, $\ln(z^2 - a^2) = \ln(-a^2) + \ln(1 - z^2/a^2) \approx \ln(-a^2) - z^2/a^2$, nên $\Phi \approx \text{const} + Kz^2/a^2$: thế trông giống $z^2$, hàm này nhân đôi các góc tại không điểm của nó. Các đường mức của nó qua gốc tọa độ là các đường thẳng $y = \pm x$, và các đường sức của nó ở đó là các trục, như trong @fig:anf-harmonic-pair.
:::

::: answer exr:anf-flux-jump
(a) $(\lambda/\pi\varepsilon_0)\arctan(b/a)$. (b) Như vậy, từ $\int_0^b 2aK/(y^2 + a^2)\,\mathrm{d}y$. (c) Một phần tư, $\lambda/(4\varepsilon_0) = \qty{56.4705}{V}$, và toàn bộ.
:::

::: hint exr:anf-flux-jump
Đi lên dọc trục từ $0$ tới $ib$, để $+x$ ở bên phải bạn, và dùng thông lượng $\psi(\text{đầu}) - \psi(\text{cuối})$ của @sec:anf-potentials. Tại $z = iy$, góc của $z + a$ là $\arctan(y/a)$ và góc của $z - a$ là $\pi - \arctan(y/a)$. Với (b), đặt $z = iy$ vào $\Phi'$ của @ex:anf-line-pair.
:::

::: solution exr:anf-flux-jump
(a) Với $K = \lambda/(2\pi\varepsilon_0)$, $\psi = K\bigl(\arg(z - a) - \arg(z + a)\bigr)$. Tại $0$, $\arg(-a) = \pi$ và $\arg(a) = 0$, nên $\psi(0) = K\pi$. Tại $ib$, $\arg(ib - a) = \pi - \arctan(b/a)$ và $\arg(ib + a) = \arctan(b/a)$, nên $\psi(ib) = K\bigl(\pi - 2\arctan(b/a)\bigr)$. Đi lên từ $0$ tới $ib$, phía $+x$ ở bên phải, nên thông lượng theo hướng $+x$ là $\psi(0) - \psi(ib) = 2K\arctan(b/a) = (\lambda/\pi\varepsilon_0)\arctan(b/a)$.

(b) Trên trục $z = iy$, $\Phi' = 2aK/(z^2 - a^2) = -2aK/(y^2 + a^2)$, một số thực, nên theo @eq:anf-field $E_x = 2aK/(y^2 + a^2)$ và $E_y = 0$. Thông lượng trên một đơn vị độ dài là
$$ \int_0^b \frac{2aK}{y^2 + a^2}\,\mathrm{d}y = 2K\arctan\frac{b}{a} , $$
như trong (a).

(c) Với $b = a$, $\arctan 1 = \pi/4$ và thông lượng là $K\pi/2 = \lambda/(4\varepsilon_0)$, một phần tư của $\lambda/\varepsilon_0$: $\qty{2.0e-9}{C/m}/(4 \times \const{epsilon_0}) = \qty{56.4705}{V}$. Với $b \to \infty$ thông lượng là $K\pi = \lambda/(2\varepsilon_0)$, và nửa dưới của trục mang cùng lượng đó do đối xứng, nên toàn bộ trục mang $\lambda/\varepsilon_0$: mọi đường sức rời đường dây dương cắt trục một lần trên đường tới đường dây âm hoặc, với đường sức dọc nửa trục thực âm, ở xa vô cùng.
:::

::: answer exr:anf-polar-cr
(a) $u_r = v_\theta/r$, $v_r = -u_\theta/r$, $f' = e^{-i\theta}(u_r + iv_r)$. (b) $u_r = 1/r = v_\theta/r$, $v_r = 0 = -u_\theta/r$, $(\ln z)' = e^{-i\theta}/r = 1/z$. (c) $(\sqrt{z})' = 1/(2\sqrt{z})$.
:::

::: hint exr:anf-polar-cr
Theo quy tắc dây chuyền cho hai biến (math3:N2), với $x = r\cos\theta$ và $y = r\sin\theta$: $u_r = u_x\cos\theta + u_y\sin\theta$ và $u_\theta = r(-u_x\sin\theta + u_y\cos\theta)$, và tương tự cho $v$. Thay $v_x$ và $v_y$ bằng các phương trình trong tọa độ Descartes.
:::

::: solution exr:anf-polar-cr
(a) Viết $c = \cos\theta$ và $s = \sin\theta$. Theo quy tắc dây chuyền, $u_r = u_x c + u_y s$ và $v_\theta = r(-v_x s + v_y c)$. Với $v_x = -u_y$ và $v_y = u_x$, $v_\theta = r(u_y s + u_x c) = r u_r$. Tương tự $v_r = v_x c + v_y s = -u_y c + u_x s$ và $u_\theta = r(-u_x s + u_y c) = -r v_r$. Với đạo hàm, $u_r + iv_r = (u_x c + u_y s) + i(v_x c + v_y s) = (u_x c - v_x s) + i(v_x c + u_x s) = (u_x + iv_x)(c + is)$, nên $f' = u_x + iv_x = e^{-i\theta}(u_r + iv_r)$.

(b) Với $\ln z$, $u = \ln r$ và $v = \theta$ ngoài lát cắt. Khi đó $u_r = 1/r$ và $v_\theta/r = 1/r$; $v_r = 0$ và $-u_\theta/r = 0$. Cả hai phương trình đều đúng, với các đạo hàm riêng liên tục ngoài lát cắt và xa $0$, nên $\ln z$ giải tích ở đó, và $(\ln z)' = e^{-i\theta}(1/r) = 1/(re^{i\theta}) = 1/z$.

(c) Với $\sqrt{z}$, $u = \sqrt{r}\cos(\theta/2)$ và $v = \sqrt{r}\sin(\theta/2)$. Khi đó $u_r = \cos(\theta/2)/(2\sqrt{r})$ và $v_\theta/r = \sqrt{r}\cos(\theta/2)/(2r)$, như nhau; $v_r = \sin(\theta/2)/(2\sqrt{r})$ và $-u_\theta/r = \sqrt{r}\sin(\theta/2)/(2r)$, như nhau. Vậy $\sqrt{z}$ giải tích ngoài lát cắt của nó, và $(\sqrt{z})' = e^{-i\theta}\,e^{i\theta/2}/(2\sqrt{r}) = e^{-i\theta/2}/(2\sqrt{r}) = 1/(2\sqrt{z})$.
:::
