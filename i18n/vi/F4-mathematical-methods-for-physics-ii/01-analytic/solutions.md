---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/solutions.md
source_hash: "91f38e5b"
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

::: answer chk:anf-flows
1. $\Phi = -(\qty{0.010}{m^2/s}/2\pi)\ln(z - 1)$, với tốc độ $\qty{0.010}{m^2/s}/(2\pi \times \qty{0.10}{m}) = \qty{0.0159155}{m/s}$ hướng về phía giếng.
2. $2U\sin 45^\circ = \sqrt{2}\,U = 1{,}41421U$.
3. $\Gamma/(2\pi s) = \qty{0.20}{m^2/s}/(2\pi \times \qty{0.050}{m}) = \qty{0.63662}{m/s}$.
:::

::: answer chk:anf-conformal
1. $w = z^3$, ánh xạ nhân ba các góc. Dòng chảy là $\Phi = Az^3$.
2. $2a + a/2 = 2{,}5a$, và $ia + a^2/(ia) = ia - ia = 0$.
3. $2A \times \qty{0.050}{m} = \qty{0.010}{m/s}$, đi xuống dọc theo tường.
:::

::: answer chk:anf-edges
1. Một góc $180^\circ$ là một mặt phẳng: $n = 1$, và trường không phụ thuộc vào $s$.
2. Gấp $\sqrt{10} = 3{,}16228$ lần.
3. $C' = 2\pi\varepsilon_0/\ln e = \qty{55.6325}{pF/m}$.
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

(c) Tại $z = ia$, $z^2 - a^2 = -2a^2$ và $\Phi' = -2K(ia)/(-2a^2) = iK/a$. Theo @eq:anf-field, $E_x + iE_y = -\overline{iK/a} = iK/a$: điện trường chỉ thẳng lên trên, với độ lớn $K/a = \qty{35.9502}{V}/\qty{0.050}{m} = \qty{719.004}{V/m}$. Kiểm tra: mỗi dây cách $ia$ một khoảng $\sqrt{2}\,a = \qty{0.070711}{m}$ và cho $K/(\sqrt{2}\,a) = \qty{508.4129}{V/m}$, hướng ra xa nó theo $(\pm 1, 1)/\sqrt{2}$. Các phần theo $x$ triệt tiêu và các phần theo $y$ cộng lại thành $2 \times 508{,}4129/\sqrt{2} = \qty{719.004}{V/m}$.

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

::: answer exr:anf-half-body
(a) $\Phi = Uz + (m/2\pi)\ln z$, với điểm dừng tại $z = -m/(2\pi U) = \qty{-1.59155}{cm}$. (b) $\psi = m/2 = \qty{0.010}{m^2/s}$ trên nửa trên của thành, và $-m/2$ trên nửa dưới. (c) \qty{2.50}{cm} tại $x = 0$, và bề rộng $m/U = \qty{10.0}{cm}$ ở xa phía hạ lưu.
:::

::: solution exr:anf-half-body
(a) $\Phi' = U + m/(2\pi z)$ bằng không tại $z = -m/(2\pi U) = -\qty{0.020}{m^2/s}/(2\pi \times \qty{0.20}{m/s}) = \qty{-0.0159155}{m}$, trên trục, phía thượng lưu của nguồn.

(b) $\psi = Uy + m\theta/2\pi$. Tại điểm dừng $y = 0$ và $\theta = \pi$, nên $\psi = m/2$. Dưới trục, góc chính gần $-\pi$, nên nửa dưới của cùng thành có $\psi = -m/2$: bước nhảy $m$ qua lát cắt là thể tích mà nguồn phát ra.

(c) Tại $x = 0$ trên thành phía trên, $\theta = \pi/2$ và $Uy + m/4 = m/2$, nên $y = m/(4U) = \qty{0.0250}{m}$. Ở xa phía hạ lưu $\theta \to 0$ và $Uy = m/2$, nên $y = m/(2U) = \qty{0.050}{m}$ và bề rộng là $m/U = \qty{0.100}{m}$, gấp đôi bề rộng tại $x = 0$. Kiểm tra: ở xa phía hạ lưu toàn bộ thể tích $m$ của nguồn chuyển động bên trong vật với tốc độ $U$, và $U \times m/U = m$.
:::

::: answer exr:anf-lift
(a) $\Phi' = ie^{-i\theta}\bigl(2U\sin\theta + \Gamma/(2\pi a)\bigr)$ trên thành. (b) $p = p_\infty + \tfrac{1}{2}\rho U^2 - \tfrac{1}{2}\rho\bigl(2U\sin\theta + \Gamma/(2\pi a)\bigr)^2$. (c) $F_x = 0$, $F_y = \rho U\Gamma$. (d) \qty{37.6991}{N/m}, hướng lên.
:::

::: hint exr:anf-lift
Trong (c), các số hạng của $p$ không phụ thuộc vào $\theta$ hoặc chứa $\sin^2\theta$ không cho gì; chỉ số hạng chứa $\sin\theta$ còn lại, và $\int_0^{2\pi}\sin^2\theta\,\mathrm{d}\theta = \pi$.
:::

::: solution exr:anf-lift
(a) $\Phi' = U(1 - a^2/z^2) + i\Gamma/(2\pi z)$. Tại $z = ae^{i\theta}$, $U(1 - e^{-2i\theta}) = 2iUe^{-i\theta}\sin\theta$ và $i\Gamma/(2\pi a e^{i\theta}) = ie^{-i\theta}\,\Gamma/(2\pi a)$. Tổng là $ie^{-i\theta}\bigl(2U\sin\theta + \Gamma/(2\pi a)\bigr)$, có độ lớn $q = |2U\sin\theta + \Gamma/(2\pi a)|$.

(b) Theo @eq:anf-pressure, $p = p_\infty + \tfrac{1}{2}\rho U^2 - \tfrac{1}{2}\rho q^2$, với $q^2 = 4U^2\sin^2\theta + 2U\Gamma\sin\theta/(\pi a) + \Gamma^2/(4\pi^2 a^2)$.

(c) $F_x = -a\int_0^{2\pi} p\cos\theta\,\mathrm{d}\theta$. Các số hạng của $p$ là một hằng số, một bội của $\sin^2\theta$ và một bội của $\sin\theta$; nhân với $\cos\theta$, mỗi số hạng cho tích phân bằng không trên một vòng trọn, nên $F_x = 0$. Với $F_y = -a\int_0^{2\pi} p\sin\theta\,\mathrm{d}\theta$, các số hạng hằng số và $\sin^3\theta$ cho tích phân bằng không, và số hạng còn lại cho
$$ F_y = -a\int_0^{2\pi}\Bigl(-\frac{\rho U\Gamma}{\pi a}\sin\theta\Bigr)\sin\theta\,\mathrm{d}\theta = \frac{\rho U\Gamma}{\pi} \times \pi = \rho U\Gamma . $$

(d) $\Gamma = 2\pi \times \qty{10}{m/s} \times \qty{0.050}{m} = \qty{3.14159}{m^2/s}$, và $F_y = \qty{1.20}{kg/m^3} \times \qty{10}{m/s} \times \qty{3.14159}{m^2/s} = \qty{37.6991}{N/m}$. Lực hướng lên, về phía mà chất lỏng chuyển động nhanh hơn.
:::

::: answer exr:anf-outside-corner
(a) $\psi = As^{2/3}\sin(2\theta/3)$, bằng không tại $\theta = 0$ và $\theta = 270^\circ$. (b) \qty{1.07722}{m/s} và \qty{2.32079}{m/s}. (c) \qty{2568.04}{Pa}.
:::

::: solution exr:anf-outside-corner
(a) $z^{2/3} = s^{2/3}e^{2i\theta/3}$, nên $\psi = As^{2/3}\sin(2\theta/3)$. Nó bằng không tại $\theta = 0$ và tại $\theta = 3\pi/2$, nơi $2\theta/3 = \pi$, nên cả hai thành là các đường dòng.

(b) Tốc độ là $|\Phi'| = \tfrac{2}{3}A s^{-1/3}$, tỉ lệ với $s^{-1/3}$. Tới gần hơn mười lần nhân nó với $10^{1/3} = 2{,}15443$: \qty{1.07722}{m/s} ở \qty{1.0}{mm} và $0{,}50 \times 10^{2/3} = \qty{2.32079}{m/s}$ ở \qty{0.10}{mm}.

(c) Theo định luật Bernoulli, áp suất thấp hơn $\tfrac{1}{2}\rho(q_2^2 - q_1^2) = 500 \times (5{,}38609 - 0{,}25)\,\unit{Pa} = \qty{2568.04}{Pa}$. Qua khỏi góc, chất lỏng lại chậm đi, và áp suất tăng dọc theo thành. Lớp sát thành, bị làm chậm bởi độ nhớt mà dòng chảy lí tưởng bỏ qua, không thể vượt qua sự tăng áp suất này; nó dừng lại và rời khỏi thành, như phía sau hình trụ của @sec:anf-flows.
:::

::: answer exr:anf-joukowski-ellipse
(a) Elip có các bán trục \qty{2.05}{cm} dọc theo $u$ và \qty{0.45}{cm} dọc theo $v$. (b) $2U/1{,}64 = 1{,}21951U$.
:::

::: solution exr:anf-joukowski-ellipse
(a) Trên đường tròn $z = 1{,}25e^{i\theta}$ tính bằng \unit{cm}, $w = 1{,}25e^{i\theta} + 0{,}8e^{-i\theta} = 2{,}05\cos\theta + 0{,}45i\sin\theta$: một elip có các bán trục \qty{2.05}{cm} và \qty{0.45}{cm}.

(b) Tốc độ trong mặt phẳng $w$ là $|\mathrm{d}\Phi/\mathrm{d}w| = |\Phi'(z)|/|w'(z)|$. Đỉnh của elip, $w = 0{,}45i$, là ảnh của $z = 1{,}25i$. Ở đó $\Phi'(z) = U(1 - R^2/z^2) = 2U$ và $w'(z) = 1 - a^2/z^2 = 1 + 0{,}64 = 1{,}64$, nên tốc độ là $2U/1{,}64 = 1{,}21951U$. Ở xa $w \approx z$, nên dòng chảy có tốc độ $U$ trong cả hai mặt phẳng. Kiểm tra: elip mỏng tăng tốc dòng chảy lên $1 + 0{,}45/2{,}05 = 1{,}21951$ lần, kết quả cho một elip nằm dọc theo dòng, và nhỏ hơn thừa số $2$ của một hình trụ.
:::

::: answer exr:anf-coax-field
(a) $E(a) = V/\bigl(a\ln(b/a)\bigr)$. (b) $a = b/e$. (c) $eV/b = \qty{1.84917}{MV/m}$ tại $a = \qty{0.540783}{mm}$, so với \qty{1.87724}{MV/m} khi $a = \qty{0.45}{mm}$, lớn hơn \qty{1.5}{\%}.
:::

::: solution exr:anf-coax-field
(a) Giữa các vật dẫn $E = \lambda/(2\pi\varepsilon_0\varepsilon_\mathrm{r}s)$, và @eq:anf-coax cho $\lambda/(2\pi\varepsilon_0\varepsilon_\mathrm{r}) = V/\ln(b/a)$, nên $E(s) = V/\bigl(s\ln(b/a)\bigr)$, và tại mặt của lõi $E(a) = V/\bigl(a\ln(b/a)\bigr)$.

(b) Trường nhỏ nhất ở chỗ $g(a) = a\ln(b/a)$ lớn nhất. $g'(a) = \ln(b/a) - 1 = 0$ tại $a = b/e$, nơi $g = b/e$ và $E = eV/b$. Một lõi mảnh hơn có độ cong lớn hơn, và một lõi dày hơn để lại một khe hẹp hơn; $b/e$ cân bằng hai điều đó.

(c) $E_\mathrm{min} = e \times \qty{1000}{V}/\qty{1.47e-3}{m} = \qty{1.84917e6}{V/m}$ tại $a = \qty{0.540783}{mm}$. Với $a = \qty{0.45}{mm}$, $E(a) = \qty{1000}{V}/(\qty{0.45e-3}{m} \times 1{,}18377) = \qty{1.87724e6}{V/m}$, gấp 1,0152 lần trường nhỏ nhất. Cực tiểu bằng phẳng, nên một cáp có thể được chế tạo gần nó vì những lí do khác.
:::

::: answer exr:anf-graphite-current
(a) $R = R_\mathrm{s}\ln(b/a)/2\pi$. (b) $R = \qty{17190.5}{\ohm}$ và $R_\mathrm{s} = \qty{46908.6}{\ohm}$, khoảng \qty{47}{k\ohm} với hai chữ số của dòng điện. (c) \qty{0.600884}{mA}, khoảng \qty{0.60}{mA}.
:::

::: solution exr:anf-graphite-current
(a) Ánh xạ $w = \ln z$ đưa vành $a < |z| < b$ lên hình chữ nhật $\ln a < u < \ln b$, $-\pi < v \le \pi$, và các điện cực lên hai cạnh dài của nó, như trong @fig:anf-coax. Nó giữ nguyên các hiệu điện thế và dòng điện qua mỗi đường giữa các điện cực, nên nó giữ nguyên điện trở, như nó giữ nguyên điện dung trong @sec:anf-edges. Hình chữ nhật có chiều dài $\ln(b/a)$ dọc theo dòng điện và bề rộng $2\pi$, nên $R = R_\mathrm{s}\ln(b/a)/2\pi$.

(b) Hiệu điện thế trên tờ giấy là $V_a - V_b = \qty{7.22}{V}$, nên $R = \qty{7.22}{V}/\qty{0.42e-3}{A} = \qty{17190.5}{\ohm}$ và $R_\mathrm{s} = 2\pi R/\ln 10 = \qty{46908.6}{\ohm}$.

(c) Với $a = \qty{1.0}{cm}$, $\ln(b/a) = \ln 5$, nên điện trở là $R\ln 5/\ln 10 = \qty{17190.5}{\ohm} \times 0{,}698970 = \qty{12015.6}{\ohm}$, và dòng điện ở cùng hiệu điện thế là $I\ln 10/\ln 5 = \qty{0.42}{mA} \times 1{,}430677 = \qty{0.600884}{mA}$. Đĩa lớn hơn rút ngắn đường đi, và dòng điện tăng lên 1,430677 lần.
:::

::: answer exr:anf-strip-charge
(a) $E = \lambda/\bigl(2\pi\varepsilon_0\sqrt{c^2 - x^2}\bigr)$, vuông góc với dải và hướng ra xa nó. (b) $\sigma = \lambda/\bigl(\pi\sqrt{c^2 - x^2}\bigr)$. (c) $\int_{-c}^{c}\sigma\,\mathrm{d}x = \lambda$. (d) \qty{31.8310}{nC/m^2} và \qty{225.644}{nC/m^2}.
:::

::: hint exr:anf-strip-charge
Viết $\sqrt{z^2 - c^2} = \sqrt{z - c}\,\sqrt{z + c}$ với các căn chính, và dùng $\sigma = \varepsilon_0|\mathbf{E}|$ trên mỗi mặt.
:::

::: solution exr:anf-strip-charge
(a) Tại $z = x + i0$ với $|x| < c$, $z - c$ là một số âm được tiến tới từ phía trên, nên $\sqrt{z - c} = i\sqrt{c - x}$, và $\sqrt{z + c} = \sqrt{c + x}$. Tích là $i\sqrt{c^2 - x^2}$. Với $K = \lambda/(2\pi\varepsilon_0)$, $\Phi' = -K/\sqrt{z^2 - c^2} = iK/\sqrt{c^2 - x^2}$, và theo @eq:anf-field $E_x - iE_y = -iK/\sqrt{c^2 - x^2}$: $E_x = 0$ và $E_y = K/\sqrt{c^2 - x^2}$, hướng lên và ra xa dải. Phía dưới dải, trường có cùng độ lớn và hướng xuống.

(b) Trên mỗi mặt $\sigma = \varepsilon_0 |\mathbf{E}| = \lambda/\bigl(2\pi\sqrt{c^2 - x^2}\bigr)$, nên cả hai mặt cùng mang $\lambda/\bigl(\pi\sqrt{c^2 - x^2}\bigr)$ trên một đơn vị diện tích.

(c) Với $x = c\sin t$, $\int_{-c}^{c}\mathrm{d}x/\sqrt{c^2 - x^2} = \int_{-\pi/2}^{\pi/2}\mathrm{d}t = \pi$, nên tổng điện tích là $\lambda$.

(d) Ở giữa, $\lambda/(\pi c) = \qty{1.0e-9}{C/m}/(\pi \times \qty{0.010}{m}) = \qty{3.18310e-8}{C/m^2}$. Ở \qty{0.10}{mm} tới một mép, $c^2 - x^2 = 2cd - d^2 = \qty{1.99e-6}{m^2}$, và $\sigma = \qty{1.0e-9}{C/m}/(\pi \times \qty{1.41067e-3}{m}) = \qty{2.25644e-7}{C/m^2}$, gấp 7,0888 lần giá trị ở giữa: điện tích dồn lại ở các mép.
:::
