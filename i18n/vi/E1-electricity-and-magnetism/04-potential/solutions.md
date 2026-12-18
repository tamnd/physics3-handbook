---
title: Lời giải
source: content/E1-electricity-and-magnetism/04-potential/solutions.md
source_hash: "c06c2748"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pot-ready
1. Trọng lực hướng xuống còn quả bóng đi lên, nên trọng lực sinh công âm $W = -mgh = -\qty{2.0}{kg} \times \qty{9.81}{m/s^2} \times \qty{3.0}{m} = \qty{-59}{J}$ trên quả bóng. Thế năng hấp dẫn tăng $\qty{59}{J}$.
2. $E = kq/r^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{4.0e-9}{C}/(\qty{0.10}{m})^2 = \qty{3.6e3}{N/C}$.
3. $\int_a^b \mathrm{d}r/r^2 = \left[-1/r\right]_a^b = 1/a - 1/b$. Với $a = 1$ và $b = 2$, tích phân bằng $1 - 1/2 = 0{,}5$.
4. $\partial f/\partial x = 2xy$ và $\partial f/\partial y = x^2$.
:::

::: answer chk:pot-work
1. Bằng không. Trên đường tròn, khoảng cách tới điện tích cố định không đổi, nên lực luôn vuông góc với chuyển động. Theo @eq:pot-work-point, công chỉ phụ thuộc khoảng cách đầu và khoảng cách cuối, mà hai khoảng cách này bằng nhau.
2. Dương, vì hai điện tích cùng dấu. Nó giảm khi chúng rời xa nhau: lực điện của mỗi electron đẩy electron kia ra xa và sinh công dương.
3. $U = -ke^2/r = -\qty{8.99e9}{N m^2/C^2} \times (\qty{1.602e-19}{C})^2/\qty{1.0e-10}{m} = \qty{-2.3e-18}{J}$.
:::

::: answer chk:pot-potential
1. Proton đi tới nơi có điện thế thấp hơn, nên thế năng của nó giảm $e \times \qty{150}{V} = \qty{150}{eV}$. Động năng của nó tăng $\qty{150}{eV}$.
2. $V = kq/r = \qty{8.99e9}{N m^2/C^2} \times (\qty{-3.0e-9}{C})/\qty{0.50}{m} = \qty{-54}{V}$.
3. Tâm cách đều hai điện tích, nên ở đó $V = kq/r - kq/r = 0$. Đỉnh trống kề với $+q$ cách $+q$ một khoảng $a$ và cách $-q$ một khoảng $\sqrt2\,a$, nên $V = kq/a - kq/(\sqrt2\,a) = 0{,}293\,kq/a$. Đỉnh trống còn lại có $V = -0{,}293\,kq/a$.
:::

::: answer chk:pot-equipotentials
1. $E \approx \Delta V/\Delta s = \qty{2.0}{V}/\qty{4.0e-3}{m} = \qty{500}{V/m}$. Điện trường hướng từ đường $\qty{22}{V}$ về phía đường $\qty{20}{V}$, vuông góc với cả hai.
2. Không. Tại điểm cắt, điện thế sẽ có hai giá trị.
3. $E_x = -\mathrm{d}V/\mathrm{d}x = -2 \times \qty{5.0}{V/m^2} \times \qty{2.0}{m} = \qty{-20}{V/m}$. Điện trường hướng theo chiều $-x$.
:::

## Bài tập

::: answer exr:pot-square
(a) $\qty{1.0e3}{V}$. (b) $\qty{1.0e-6}{J}$. (c) $\qty{-1.0e-6}{J}$.
:::

::: solution exr:pot-square
(a) Mỗi đỉnh cách $O$ một khoảng $r = a/\sqrt2 = \qty{0.0707}{m}$. Bốn điện thế bằng nhau và cộng lại, theo @eq:pot-superposition:
$$ V = 4\,\frac{kq}{r} = \frac{4 \times \qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-9}{C}}{\qty{0.0707}{m}} = \qty{1.02e3}{V} . $$
(b) Điện thế ở rất xa bằng không. Bạn dịch $q_0$ thật chậm, nên động năng của nó không đổi, và công bạn thực hiện trên $q_0$ bằng độ biến thiên thế năng của nó: $W = q_0 V = \qty{1.0e-9}{C} \times \qty{1.02e3}{V} = \qty{1.0e-6}{J}$.

(c) Lực điện của bốn điện tích đẩy $q_0$ ra xa $O$, ngược chiều chuyển động của nó. Lực này sinh công $-\Delta U = \qty{-1.0e-6}{J}$ trên $q_0$. Tổng hai công bằng không, nên động năng của $q_0$ không đổi.
:::

::: answer exr:pot-alpha
(a) $r_\text{min} = \qty{4.6e-14}{m} = \qty{46}{fm}$. (b) Không: nó quay ngược ở khoảng cách cỡ sáu, bảy lần bán kính hạt nhân.
:::

::: solution exr:pot-alpha
(a) Ở rất xa, thế năng bằng không và năng lượng toàn phần là $K_0$. Tại $r_\text{min}$ hạt alpha đứng yên trong một khoảnh khắc, nên toàn bộ $K_0$ đã thành thế năng, @fig:pot-exr-alpha:
$$ \frac{k(2e)(79e)}{r_\text{min}} = K_0 , \qquad r_\text{min} = \frac{158\,ke^2}{K_0} . $$
Với $K_0 = \qty{5.0e6}{eV} \times \qty{1.602e-19}{J/eV} = \qty{8.01e-13}{J}$ và $ke^2 = \qty{2.31e-28}{J m}$, ta có $r_\text{min} = 158 \times \qty{2.31e-28}{J m}/\qty{8.01e-13}{J} = \qty{4.6e-14}{m}$, tức $\qty{46}{fm}$.

(b) $\qty{46}{fm}$ bằng khoảng 6,5 lần bán kính $\qty{7}{fm}$. Hạt alpha không bao giờ chạm vào hạt nhân, nên chỉ có lực điện tác dụng lên nó, và định luật Coulomb mô tả trọn vẹn cú bật ngược. Đó là lý do công thức của Rutherford, vốn chỉ dùng định luật Coulomb, khớp với số liệu. Hạt nhân vàng nặng gấp 49 lần hạt alpha và bị giật lùi một chút, làm $r_\text{min}$ thay đổi khoảng 2 %.
:::

::: answer exr:pot-loop
(a) $W = 2qE_0L^2/a$. (b) Không, vì công trên một đường khép kín không bằng không. (c) Một từ trường biến thiên theo thời gian.
:::

::: hint exr:pot-loop
Làm một cạnh trước. Trên cạnh dưới, $y = -L/2$ và điện tích đi theo chiều $+x$, nên chỉ $E_x = E_0L/(2a)$ sinh công, và nó như nhau trên suốt cạnh đó. Do điện trường đối xứng khi quay $90^\circ$, bốn cạnh cho cùng một công. Sau đó so sánh với @eq:pot-loop.
:::

::: answer exr:pot-aa-cell
(a) $\qty{9.0e3}{C}$. (b) $\qty{1.4e4}{J}$. (c) $5{,}6 \times 10^{22}$ electron. (d) $\qty{1.4}{km}$.
:::

::: solution exr:pot-aa-cell
(a) $Q = 2{,}5 \times \qty{3600}{C} = \qty{9.0e3}{C}$.

(b) Mỗi culông đi qua pin nhận năng lượng $\qty{1.5}{J}$, nên năng lượng là $Q\,\Delta V = \qty{9.0e3}{C} \times \qty{1.5}{V} = \qty{1.35e4}{J}$, tức $\qty{1.4e4}{J}$.

(c) $N = Q/e = \qty{9.0e3}{C}/\qty{1.602e-19}{C} = 5{,}6 \times 10^{22}$.

(d) $h = Q\,\Delta V/(mg) = \qty{1.35e4}{J}/(\qty{1.0}{kg} \times \qty{9.81}{m/s^2}) = \qty{1.4e3}{m}$. Một cục pin nhỏ chứa đủ năng lượng để nâng một túi đường lên cao hơn toà nhà cao nhất Trái Đất, $\qty{828}{m}$, nhưng nó nhả năng lượng ra chậm, trong nhiều giờ.
:::

::: answer exr:pot-xray
(a) $\qty{70}{keV} = \qty{1.1e-14}{J}$. (b) 14 % năng lượng nghỉ. (c) $\qty{1.6e8}{m/s}$, khoảng một nửa tốc độ ánh sáng. Công thức này không đủ tốt ở đây.
:::

::: solution exr:pot-xray
(a) Electron xuất phát từ trạng thái nghỉ, và điện trường sinh công $e \times \qty{70}{kV}$ trên nó, nên $K = \qty{70}{keV} = \qty{7.0e4}{eV} \times \qty{1.602e-19}{J/eV} = \qty{1.12e-14}{J}$.

(b) $K/(m_e c^2) = 70/511 = 0{,}14$.

(c) $v = \sqrt{2K/m_e} = \sqrt{2 \times \qty{1.12e-14}{J}/\qty{9.11e-31}{kg}} = \qty{1.57e8}{m/s}$, tức $0{,}52c$. Công thức $K = \tfrac12 mv^2$ chỉ đúng khi $K$ nhỏ so với $mc^2$. Ở đây $K$ bằng 14 % của $mc^2$, và tốc độ bằng nửa tốc độ ánh sáng, nên công thức không đủ tốt. Thuyết tương đối hẹp cho $0{,}48c$: công thức đơn giản cao hơn khoảng 10 %.
:::

::: answer exr:pot-zero-points
(a) $x = \qty{30}{cm}$ và $x = \qty{60}{cm}$. (b) Đường tròn có tâm $(\qty{45}{cm}, 0)$ và bán kính $\qty{15}{cm}$. (c) Không.
:::

::: solution exr:pot-zero-points
(a) Gọi $r_1$ và $r_2$ là khoảng cách tới $+3q$ và tới $-q$. Khi đó $V = 3kq/r_1 - kq/r_2 = 0$ tại nơi $r_1 = 3r_2$. Giữa hai điện tích, với $x$ tính bằng cm, $x = 3(40 - x)$, nên $x = 30$. Phía sau $-q$, $x = 3(x - 40)$, nên $x = 60$. Bên trái gốc toạ độ, $r_1$ luôn nhỏ hơn $r_2$, nên không có điểm nào như vậy.

(b) Với $r_1^2 = x^2 + y^2$ và $r_2^2 = (x - 40)^2 + y^2$, điều kiện $r_1^2 = 9r_2^2$ cho $8x^2 + 8y^2 - 720x + 14\,400 = 0$, hay $x^2 - 90x + y^2 + 1800 = 0$. Thêm bớt để được bình phương: $(x - 45)^2 + y^2 = 225$. Đây là đường tròn có tâm tại $x = 45$ và bán kính 15. Nó đi qua hai điểm của câu (a).

(c) Không. Tại $x = \qty{30}{cm}$, điện trường của $+3q$ hướng ra xa $+3q$, theo chiều $+x$, còn điện trường của $-q$ hướng về $-q$, cũng theo chiều $+x$. Hai điện trường cộng lại, và $E = kq\left[3/(\qty{0.30}{m})^2 + 1/(\qty{0.10}{m})^2\right]$, khác không. Điện thế bằng không không có nghĩa là điện trường bằng không.
:::

::: answer exr:pot-dipole-field
(a) $E_z = 2kp/z^3$, cùng chiều $\mathbf{p}$. (b) $\mathbf{E} = -k\mathbf{p}/r^3$, ngược chiều $\mathbf{p}$. Cả hai khớp với Chương 2.
:::

::: solution exr:pot-dipole-field
Với $r = \sqrt{x^2 + y^2 + z^2}$ ta có $\partial r/\partial x = x/r$, và tương tự. Khi đó
$$ \frac{\partial V}{\partial x} = -\frac{3kpzx}{r^5} , \qquad \frac{\partial V}{\partial y} = -\frac{3kpzy}{r^5} , \qquad \frac{\partial V}{\partial z} = kp\left(\frac{1}{r^3} - \frac{3z^2}{r^5}\right) . $$
(a) Trên trục $z$, $x = y = 0$ và $r = z$ khi $z > 0$. Hai đạo hàm đầu bằng không, và $\partial V/\partial z = kp(1/z^3 - 3/z^3) = -2kp/z^3$. Vậy $E_z = 2kp/z^3$, chính là @eq:efl-dipole-axis.

(b) Trong mặt phẳng $z = 0$, hai đạo hàm đầu bằng không, và $\partial V/\partial z = kp/r^3$. Vậy $\mathbf{E} = -(kp/r^3)\,\hat{\mathbf{z}} = -k\mathbf{p}/r^3$, chính là @eq:efl-dipole-bisector. Điện thế cho cả hai kết quả, mỗi kết quả chỉ cần một phép lấy đạo hàm, và không cần cộng vectơ nào.
:::

::: answer exr:pot-rank-map
(a) Điện tích bên trái, $+\qty{4.0}{nC}$. (b) $D$, $B$, $A$, $C$. (c) Gần như thẳng đứng lên trên, lệch sang phải một chút. (d) Hai đường cách nhau khoảng $\qty{0.7}{cm}$, và $E \approx \qty{6e4}{V/m}$.
:::

::: solution exr:pot-rank-map
(a) Đường đẳng thế $V = 0$ là tập hợp các điểm mà điện thế của hai điện tích triệt tiêu nhau. Nó khép kín quanh điện tích có độ lớn nhỏ hơn, điện tích bên phải, như ở @fig:pot-eq-pair. Vậy điện tích bên trái, điện tích dương, lớn hơn.

(b) Điện trường lớn ở chỗ các đường đẳng thế dồn sát nhau. Gần $D$, sát điện tích bên phải, các đường gần nhau nhất. Ở $B$ chúng thưa hơn, ở $A$ thưa hơn nữa, và ở $C$ chúng cách xa nhau. Định luật Coulomb cho \qty{1.2e5}{N/C}, \qty{6.0e4}{N/C}, \qty{2.8e4}{N/C} và \qty{5.3e3}{N/C}.

(c) Điện trường vuông góc với đường đẳng thế đi qua $A$ và hướng về phía điện thế thấp hơn, ra xa điện tích dương ở ngay dưới $A$: gần như thẳng đứng lên trên, lệch khoảng $7^\circ$ sang phải so với phương thẳng đứng.

(d) Trên trục, đường $\qty{800}{V}$ nằm cách $B$ khoảng $\qty{0.32}{cm}$ về bên trái, và đường $\qty{400}{V}$ cách khoảng $\qty{0.34}{cm}$ về bên phải, hai đường cách nhau $\qty{0.66}{cm}$. Vậy $E \approx \qty{400}{V}/\qty{0.0066}{m} = \qty{6.1e4}{V/m}$, theo chiều $+x$. Định luật Coulomb cho $\qty{6.0e4}{N/C}$ tại $B$. Đọc bản đồ bằng mắt cho điện trường chính xác cỡ 10 %.
:::

::: answer exr:pot-from-v
$\mathbf{E} = (-4{,}0;\ 3{,}0;\ -2{,}0)\ \mathrm{V/m}$, có độ lớn $\qty{5.4}{V/m}$.
:::

::: solution exr:pot-from-v
Theo @eq:pot-gradient,
$$ E_x = -\frac{\partial V}{\partial x} = -(2ax - by) , \qquad E_y = -\frac{\partial V}{\partial y} = bx , \qquad E_z = -\frac{\partial V}{\partial z} = -c . $$
Tại điểm đó, $E_x = -(2 \times 5{,}0 \times 1{,}0 - 3{,}0 \times 2{,}0)\ \mathrm{V/m} = \qty{-4.0}{V/m}$, $E_y = \qty{3.0}{V/m}$ và $E_z = \qty{-2.0}{V/m}$. Độ lớn là $\sqrt{4{,}0^2 + 3{,}0^2 + 2{,}0^2}\ \mathrm{V/m} = \qty{5.4}{V/m}$.
:::

::: answer exr:pot-plates-proton
(a) $\qty{2.5e4}{V/m}$. (b) $\qty{3.1e5}{m/s}$. (c) $\qty{0.80}{cm}$.
:::

::: solution exr:pot-plates-proton
(a) Theo @eq:pot-uniform, $E = \Delta V/d = \qty{500}{V}/\qty{0.020}{m} = \qty{2.5e4}{V/m}$, hướng từ bản dương sang bản âm.

(b) Điện trường đẩy proton cùng chiều chuyển động và sinh công dương $e\,\Delta V = \qty{500}{eV} = \qty{8.01e-17}{J}$ trên nó. Vậy $K = \qty{8.01e-17}{J}$, và
$$ v = \sqrt{\frac{2K}{m_p}} = \sqrt{\frac{2 \times \qty{8.01e-17}{J}}{\qty{1.673e-27}{kg}}} = \qty{3.1e5}{m/s} . $$
(c) Sau quãng đường $s$, điện thế đã giảm $Es$, và điện trường đã sinh công $eEs$ trên proton. Động năng bằng $\qty{200}{eV}$ khi $Es = \qty{200}{V}$, nên $s = \qty{200}{V}/\qty{2.5e4}{V/m} = \qty{8.0e-3}{m} = \qty{0.80}{cm}$, tức hai phần năm quãng đường giữa hai bản.
:::
