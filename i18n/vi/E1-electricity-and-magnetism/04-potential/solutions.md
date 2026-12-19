---
title: Lời giải
source: content/E1-electricity-and-magnetism/04-potential/solutions.md
source_hash: "f89e8d45"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pot-ready
1. Trọng lực hướng xuống còn quả bóng đi lên, nên trọng lực sinh công âm $W = -mgh = -\qty{2.0}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{-59}{J}$ trên quả bóng. Thế năng hấp dẫn tăng $\qty{59}{J}$.
2. $E = kq/r^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{4.0e-9}{C}/(\qty{0.10}{m})^2 = \qty{3.6e3}{N/C}$.
3. $\int_a^b \mathrm{d}r/r^2 = \left[-1/r\right]_a^b = 1/a - 1/b$. Với $a = 1$ và $b = 2$, tích phân bằng $1 - 1/2 = 0{,}5$.
4. $\partial f/\partial x = 2xy$ và $\partial f/\partial y = x^2$.
:::

::: answer chk:pot-work
1. Bằng không. Trên đường tròn, khoảng cách tới điện tích cố định không đổi, nên lực luôn vuông góc với chuyển động. Theo @eq:pot-work-point, công chỉ phụ thuộc khoảng cách đầu và khoảng cách cuối, mà hai khoảng cách này bằng nhau.
2. Dương, vì hai điện tích cùng dấu. Nó giảm khi chúng rời xa nhau: lực điện của mỗi electron đẩy electron kia ra xa và sinh công dương.
3. $U = -ke^2/r = -\qty{8.99e9}{N m^2/C^2} \times (\const[4]{e})^2/\qty{1.0e-10}{m} = \qty{-2.3e-18}{J}$.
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

::: answer chk:pot-continuous
1. Mọi phần nhỏ của nửa vòng đều cách tâm một khoảng $R$, nên theo @eq:pot-continuous, $V = kQ/R$. Điện thế là một con số, nên hướng của từng phần không đóng vai trò gì. Để tìm điện trường, ta phải cộng các vectơ và tìm xem phần nào triệt tiêu.
2. Không. Theo @eq:pot-ring, $V = kQ/R$ ở tâm. Điện trường là độ dốc của $V$. Ở tâm, độ dốc theo mọi hướng bằng không, nhưng $V$ thì không.
3. Theo @eq:pot-line, $V_a - V_b = 2k\lambda\ln(b/a) = 2 \times \qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-9}{C/m} \times \ln 4 = \qty{50}{V}$. Điểm cách dây $\qty{1.0}{cm}$ có điện thế cao hơn.
:::

::: answer chk:pot-energy
1. Ba cặp giống nhau, nên theo @eq:pot-system-energy, $U = 3kq^2/a$.
2. Theo @eq:pot-shell-energy, $U = kQ^2/(2R)$ tăng theo $Q^2$, nên tăng 4 lần.
3. Theo @eq:pot-energy-density, $u_E = \tfrac12 \times \qty{8.85e-12}{F/m} \times (\qty{1.0e4}{V/m})^2 = \qty{4.4e-4}{J/m^3}$, nên $\qty{1.0}{m^3}$ giữ $\qty{4.4e-4}{J}$.
:::

::: answer chk:pot-laplace
1. \qty{4.0}{V}, trung bình $(2{,}0 + 3{,}0 + 5{,}0 + 6{,}0)/4$.
2. Tại một cực tiểu, mọi điểm quanh nó sẽ có điện thế cao hơn, nên trung bình quanh nó sẽ cao hơn giá trị tại đó. Nhưng trong một vùng không có điện tích, giá trị đó chính là trung bình.
3. Mỗi bước đi quá xa vượt qua trung bình, các giá trị dao động qua lại quanh nghiệm, và số lượt quét lại tăng lên. Tại $\omega = 2$, các giá trị không bao giờ ổn định.
4. Ở cùng điện thế, điện trường gần mũi kim lớn hơn nhiều so với ở bề mặt quả cầu, như điện trường tính được trong @fig:pot-sharp-point cho thấy. Nó đạt tới điện trường đánh thủng, và điện tích rò vào không khí bằng phóng điện vầng quang.
:::

::: answer chk:pot-tray-map
1. Lấy đối xứng cách bố trí qua đường $x = \qty{15}{cm}$. Hai vỏ lon đổi chỗ, nên $V$ trở thành $V_+ + V_- - V$, còn một điểm trên đường thì đứng yên tại chỗ. Vậy ở đó $V = (V_+ + V_-)/2$.
2. $E = \qty{0.80}{V}/\qty{1.0}{cm} = \qty{0.80}{V/cm}$, tức là \qty{80}{V/m}.
3. Không có dòng điện nào đi qua thành hộp, nên điện trường không có thành phần nào cắt ngang thành, và nó chạy dọc theo thành. Các đường đẳng thế vuông góc với điện trường, nên chúng gặp thành theo góc vuông.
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

(c) $N = Q/e = \qty{9.0e3}{C}/\const[4]{e} = 5{,}6 \times 10^{22}$.

(d) $h = Q\,\Delta V/(mg) = \qty{1.35e4}{J}/(\qty{1.0}{kg} \times \const{g}) = \qty{1.4e3}{m}$. Một cục pin nhỏ chứa đủ năng lượng để nâng một túi đường lên cao hơn toà nhà cao nhất Trái Đất, $\qty{828}{m}$, nhưng nó nhả năng lượng ra chậm, trong nhiều giờ.
:::

::: answer exr:pot-xray
(a) $\qty{70}{keV} = \qty{1.1e-14}{J}$. (b) 14 % năng lượng nghỉ. (c) $\qty{1.6e8}{m/s}$, khoảng một nửa tốc độ ánh sáng. Công thức này không đủ tốt ở đây.
:::

::: solution exr:pot-xray
(a) Electron xuất phát từ trạng thái nghỉ, và điện trường sinh công $e \times \qty{70}{kV}$ trên nó, nên $K = \qty{70}{keV} = \qty{7.0e4}{eV} \times \qty{1.602e-19}{J/eV} = \qty{1.12e-14}{J}$.

(b) $K/(m_e c^2) = 70/511 = 0{,}14$.

(c) $v = \sqrt{2K/m_e} = \sqrt{2 \times \qty{1.12e-14}{J}/\const[3]{m_e}} = \qty{1.57e8}{m/s}$, tức $0{,}52c$. Công thức $K = \tfrac12 mv^2$ chỉ đúng khi $K$ nhỏ so với $mc^2$. Ở đây $K$ bằng 14 % của $mc^2$, và tốc độ bằng nửa tốc độ ánh sáng, nên công thức không đủ tốt. Thuyết tương đối hẹp cho $0{,}48c$: công thức đơn giản cao hơn khoảng 10 %.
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

(c) Điện trường vuông góc với đường đẳng thế đi qua $A$ và hướng về phía điện thế thấp hơn, ra xa điện tích dương ở ngay dưới $A$. Nó hướng gần như thẳng đứng lên trên, lệch khoảng $7^\circ$ sang phải so với phương thẳng đứng.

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
$$ v = \sqrt{\frac{2K}{m_p}} = \sqrt{\frac{2 \times \qty{8.01e-17}{J}}{\const[4]{m_p}}} = \qty{3.1e5}{m/s} . $$
(c) Sau quãng đường $s$, điện thế đã giảm $Es$, và điện trường đã sinh công $eEs$ trên proton. Động năng bằng $\qty{200}{eV}$ khi $Es = \qty{200}{V}$, nên $s = \qty{200}{V}/\qty{2.5e4}{V/m} = \qty{8.0e-3}{m} = \qty{0.80}{cm}$, tức hai phần năm quãng đường giữa hai bản.
:::

::: answer exr:pot-ring-electron
(a) $\qty{994}{V}$. (b) $\qty{1.87e7}{m/s}$. (c) Nó dừng ở phía bên kia, cách tâm $\qty{10}{cm}$, và dao động qua lại dọc theo trục.
:::

::: solution exr:pot-ring-electron
(a) Theo @ex:pot-ring, điện thế bằng $\qty{1798}{V}$ ở tâm và $\qty{804}{V}$ tại $z = \qty{10}{cm}$. Electron đi lên một hiệu điện thế $\Delta V = \qty{994}{V}$. Điện tích của nó âm, nên thế năng của nó giảm $e\,\Delta V = \qty{994}{eV}$.

(b) Theo @eq:pot-energy-conservation, động năng của nó ở tâm là $K = \qty{994}{eV} = \qty{1.59e-16}{J}$, và
$$ v = \sqrt{\frac{2K}{m_\mathrm{e}}} = \sqrt{\frac{2 \times \qty{1.59e-16}{J}}{\const[4]{m_e}}} = \qty{1.87e7}{m/s} . $$
Tốc độ này bằng 6 % tốc độ ánh sáng, nên công thức $K = \tfrac12 mv^2$ vẫn dùng tốt.

(c) Sau khi qua tâm, điện trường đẩy electron ngược lại. Nó dừng ở nơi thế năng của nó lại bằng lúc đầu, nơi $V = \qty{804}{V}$: tại $z = \qty{-10}{cm}$, theo tính đối xứng. Sau đó nó quay lại, và dao động qua lại dọc theo trục. Với electron, tâm là đáy của một thung lũng dọc theo trục, còn với proton trong @ex:pot-ring nó là đỉnh của một ngọn đồi. Trong mặt phẳng của vòng, vai trò đổi ngược, như điểm yên ngựa trên @fig:pot-ring-map cho thấy.
:::

::: answer exr:pot-disc-limits
(a) $E_z = (\sigma/2\varepsilon_0)\left(1 - z/\sqrt{z^2 + R^2}\right)$. (b) $\sigma/2\varepsilon_0$ và $kQ/z^2$. (c) Tại $z = \qty{1.0}{m}$, $R^2/4z^2 = 0{,}0025$.
:::

::: solution exr:pot-disc-limits
(a) Đạo hàm của $\sqrt{z^2 + R^2}$ là $z/\sqrt{z^2 + R^2}$, nên
$$ E_z = -\frac{\mathrm{d}V}{\mathrm{d}z} = -\frac{\sigma}{2\varepsilon_0}\left(\frac{z}{\sqrt{z^2 + R^2}} - 1\right) = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) , $$
chính là @eq:efl-disc.

(b) Khi $z \to 0$, tỉ số $z/\sqrt{z^2 + R^2}$ tiến tới không, và $E_z \to \sigma/2\varepsilon_0$, điện trường của một mặt phẳng, @eq:efl-plane. Khi $z \gg R$, $z/\sqrt{z^2 + R^2} \approx 1 - R^2/(2z^2)$, nên $E_z \approx \sigma R^2/(4\varepsilon_0 z^2) = kQ/z^2$ với $Q = \sigma\pi R^2$.

(c) Đặt $x = R^2/z^2$. Khi đó $\sqrt{z^2 + R^2} - z = z\left(\sqrt{1 + x} - 1\right) \approx z\left(x/2 - x^2/8\right) = R^2/(2z) - R^4/(8z^3)$. Vậy
$$ V \approx \frac{\sigma R^2}{4\varepsilon_0 z}\left(1 - \frac{R^2}{4z^2}\right) = \frac{kQ}{z}\left(1 - \frac{R^2}{4z^2}\right) . $$
Với đĩa trong @ex:pot-disc tại $z = \qty{1.0}{m}$, $R^2/4z^2 = 0{,}01/4 = 0{,}0025$. Đĩa cho điện thế nhỏ hơn của một điện tích điểm $0{,}25\,\%$, làm tròn thành 0,3 % như trong ví dụ.
:::

::: answer exr:pot-rod-axis
(a) $V = k\lambda\ln\left((L + d)/d\right)$. (c) $V = \qty{723}{V}$ và $E = \qty{7.19e3}{V/m}$, dọc theo thanh và hướng ra xa thanh.
:::

::: solution exr:pot-rod-axis
(a) Đầu gần cách P một khoảng $d$ và đầu xa cách P một khoảng $d + L$. Phần nhỏ $\mathrm{d}q = \lambda\,\mathrm{d}x$ cách P một khoảng $x$ cho $k\lambda\,\mathrm{d}x/x$, nên
$$ V = k\lambda\int_d^{d+L} \frac{\mathrm{d}x}{x} = k\lambda\ln\frac{L + d}{d} . $$
(b) Trên đường thẳng chứa thanh, $r_1 = d$ và $r_2 = d + L$. Khi đó @eq:pot-rod cho $k\lambda\ln\left((2d + 2L)/(2d)\right)$, cùng kết quả.

(c) $k\lambda = \qty{8.99e9}{N m^2/C^2} \times \qty{5.0e-8}{C/m} = \qty{450}{V}$, và $\ln(\qty{25}{cm}/\qty{5.0}{cm}) = \ln 5 = 1{,}61$, nên $V = \qty{723}{V}$. Điện trường bằng trừ độ dốc:
$$ E = -\frac{\mathrm{d}V}{\mathrm{d}d} = k\lambda\left(\frac1d - \frac{1}{L + d}\right) = \frac{k\lambda L}{d(L + d)} = \frac{\qty{450}{V} \times \qty{0.20}{m}}{\qty{0.050}{m} \times \qty{0.25}{m}} = \qty{7.19e3}{V/m} . $$
Nó hướng ra xa thanh, dọc theo đường thẳng chứa thanh.

(d) Khi $d \gg L$, $\ln(1 + L/d) \approx L/d$, nên $V \approx k\lambda L/d = kQ/d$, điện thế của một điện tích điểm.
:::

::: answer exr:pot-rod-ellipse
(a) và (b) là các chứng minh. (c) $V$ chỉ phụ thuộc vào $r_1 + r_2$. (d) $V \approx k\lambda L/r = kQ/r$.
:::

::: hint exr:pot-rod-ellipse
Đặt $u = x' - x$. Tích phân của $\mathrm{d}u/\sqrt{u^2 + y^2}$ là $\ln\left(u + \sqrt{u^2 + y^2}\right)$. Ở câu (b), gọi tử số và mẫu số của phân số là $A$ và $B$, rồi dùng $r_1^2 - r_2^2 = 2xL$.
:::

::: solution exr:pot-rod-ellipse
(a) Phần nhỏ $\lambda\,\mathrm{d}x'$ tại $x'$ cách P một khoảng $\sqrt{(x' - x)^2 + y^2}$. Với $u = x' - x$,
$$ V = k\lambda\int_{-L/2 - x}^{L/2 - x} \frac{\mathrm{d}u}{\sqrt{u^2 + y^2}} = k\lambda\left[\ln\left(u + \sqrt{u^2 + y^2}\right)\right]_{-L/2 - x}^{L/2 - x} . $$
Ở cận trên, $\sqrt{u^2 + y^2} = r_2$, và ở cận dưới nó bằng $r_1$. Từ đó ta được kết quả.

(b) Gọi tử số là $A = L/2 - x + r_2$, mẫu số là $B = r_1 - x - L/2$, và đặt $S = r_1 + r_2$. Khi đó $A - B = L + r_2 - r_1$ và $A + B = S - 2x$. Đẳng thức $A/B = (S + L)/(S - L)$ tương đương với $S(A - B) = L(A + B)$, tức là $S(L + r_2 - r_1) = L(S - 2x)$, hay $(r_1 + r_2)(r_1 - r_2) = 2xL$. Đẳng thức này đúng, vì $r_1^2 = (x + L/2)^2 + y^2$ và $r_2^2 = (x - L/2)^2 + y^2$ hơn kém nhau $2xL$.

(c) $V$ chỉ phụ thuộc vào P qua $S = r_1 + r_2$, và nó giảm khi $S$ tăng. Vậy $V$ có một giá trị trên mỗi đường có $S$ cố định. Các điểm có tổng khoảng cách tới hai điểm cố định bằng một hằng số tạo thành một elip có tiêu điểm tại hai điểm đó (math3:N1). Ở đây các tiêu điểm là hai đầu thanh.

(d) Ở xa, $r_1 \approx r_2 \approx r$, nên $S \approx 2r$, và $V \approx k\lambda\ln\left((1 + L/2r)/(1 - L/2r)\right) \approx k\lambda L/r$, với $\ln(1 + x) \approx x$.
:::

::: answer exr:pot-geiger
(a) $\lambda = \qty{9.3e-9}{C/m}$. (b) $\qty{6.7e6}{V/m}$ tại dây và $\qty{1.7e4}{V/m}$ tại ống. (c) Tới $\qty{56}{\mu m}$ tính từ trục, một lớp dày khoảng $\qty{30}{\mu m}$ quanh dây.
:::

::: solution exr:pot-geiger
(a) Theo @eq:pot-line, $\Delta V = 2k\lambda\ln(b/a)$, với $\ln(\qty{1.0e-2}{m}/\qty{2.5e-5}{m}) = \ln 400 = 5{,}99$. Vậy
$$ \lambda = \frac{\Delta V}{2k\ln(b/a)} = \frac{\qty{1000}{V}}{2 \times \qty{8.99e9}{N m^2/C^2} \times 5.99} = \qty{9.3e-9}{C/m} . $$
(b) Điện trường là $E = 2k\lambda/r = \Delta V/(r\ln(b/a))$. Tại dây, $E = \qty{1000}{V}/(\qty{2.5e-5}{m} \times 5{,}99) = \qty{6.7e6}{V/m}$. Tại ống, $E = \qty{1000}{V}/(\qty{0.010}{m} \times 5{,}99) = \qty{1.7e4}{V/m}$, nhỏ hơn 400 lần.

(c) Điện trường đạt $\qty{3e6}{V/m}$ tại $r = \Delta V/(E\ln(b/a)) = \qty{1000}{V}/(\qty{3e6}{V/m} \times 5{,}99) = \qty{5.6e-5}{m}$. Chỉ một lớp mỏng quanh dây, từ $\qty{25}{\mu m}$ tới $\qty{56}{\mu m}$, có điện trường mạnh. Một electron được giải phóng ở bất kì đâu trong ống trôi về lớp này và gây ra một loạt electron mới ở đó.

(d) Điện trường tại bề mặt dây là $\Delta V/(a\ln(b/a))$. Với một dây mảnh, $a$ nhỏ và điện trường tại bề mặt lớn, trong khi $\ln(b/a)$ chỉ tăng chậm. Một thanh bán kính $\qty{2}{mm}$ chỉ có điện trường $\qty{3e5}{V/m}$ tại bề mặt với cùng điện áp.
:::

::: answer exr:pot-three-in-line
(a) $U = \qty{-1.17e-6}{J}$. (c) $\qty{1.44e-6}{J}$.
:::

::: solution exr:pot-three-in-line
(a) Viết các điện tích theo nC và các khoảng cách theo mét. Mỗi cặp cho $k q_iq_j/r_{ij}$, với $k \times \qty{1}{nC^2/m} = \qty{8.99e-9}{J}$:
$$ U = \left(\frac{3.0 \times (-2.0)}{0.050} + \frac{3.0 \times 1.0}{0.10} + \frac{(-2.0) \times 1.0}{0.050}\right) \times \qty{8.99e-9}{J} = (-120 + 30 - 40) \times \qty{8.99e-9}{J} = \qty{-1.17e-6}{J} . $$
(b) Điện thế tại ba điện tích là
$$ V_1 = k\left(\frac{\qty{-2.0}{nC}}{\qty{0.050}{m}} + \frac{\qty{1.0}{nC}}{\qty{0.10}{m}}\right) = \qty{-270}{V} , \quad V_2 = k\,\frac{\qty{3.0}{nC} + \qty{1.0}{nC}}{\qty{0.050}{m}} = \qty{719}{V} , \quad V_3 = k\left(\frac{\qty{3.0}{nC}}{\qty{0.10}{m}} - \frac{\qty{2.0}{nC}}{\qty{0.050}{m}}\right) = \qty{-89.9}{V} . $$
Khi đó $\tfrac12(q_1V_1 + q_2V_2 + q_3V_3) = \tfrac12(-0{,}809 - 1{,}438 - 0{,}090) \times 10^{-6}\ \mathrm{J} = \qty{-1.17e-6}{J}$, cùng kết quả.

(c) Khi không còn điện tích ở giữa, năng lượng là năng lượng của cặp ở hai đầu, $30 \times \qty{8.99e-9}{J} = \qty{0.270e-6}{J}$. Công cần thực hiện là độ biến thiên, $\qty{0.270e-6}{J} - (\qty{-1.17e-6}{J}) = \qty{1.44e-6}{J}$. Nó cũng bằng $-q_2V_2 = \qty{2.0e-9}{C} \times \qty{719}{V}$.
:::

::: answer exr:pot-ion-chain
(b) $U = -2\ln 2\,ke^2/a$ cho mỗi cặp. (c) $\qty{-7.08}{eV}$. (d) Chặt hơn.
:::

::: hint exr:pot-ion-chain
Cộng điện thế do các ion lân cận ở hai bên, từng cặp một. Chuỗi $1 - \tfrac12 + \tfrac13 - \dots$ bằng $\ln 2$. Sau đó dùng @eq:pot-half-sum, công thức này đếm mỗi cặp một lần.
:::

::: solution exr:pot-ion-chain
(a) Xét một ion dương. Hai ion gần nhất, cách nó $a$, là ion âm và cho $-2ke/a$. Hai ion cách $2a$ là ion dương và cho $+2ke/(2a)$, hai ion cách $3a$ cho $-2ke/(3a)$, và cứ thế:
$$ V = -\frac{2ke}{a}\left(1 - \frac12 + \frac13 - \frac14 + \dots\right) = -\frac{2ke\ln 2}{a} . $$
Tại một ion âm, mọi dấu đổi ngược, và $V = +2ke\ln 2/a$.

(b) Trong một hàng dài $N$ ion, ở xa hai đầu, mỗi ion có $qV = -2ke^2\ln 2/a$. Theo @eq:pot-half-sum, $U = \tfrac12 N(-2ke^2\ln 2/a)$, và $N/2$ cặp cho
$$ \frac{U}{N/2} = -\frac{2\ln 2\,ke^2}{a} = -1.386\,\frac{ke^2}{a} . $$
(c) Với $ke^2 = \qty{1.440}{eV nm}$, $ke^2/a = \qty{1.440}{eV nm}/\qty{0.282}{nm} = \qty{5.11}{eV}$, và năng lượng của mỗi cặp là $\qty{-7.08}{eV}$.

(d) Tinh thể có $-1{,}748\,ke^2/a = \qty{-8.93}{eV}$ cho mỗi cặp, thấp hơn của hàng ion. Mỗi ion trong tinh thể có sáu ion trái dấu ở khoảng cách $a$, không phải hai, nên nó liên kết chặt hơn. Lực đẩy giữa các ion ở khoảng cách ngắn, mà tổng này bỏ qua, làm độ lớn của năng lượng thực nhỏ hơn.
:::

::: answer exr:pot-ball-inside-energy
(d) $\qty{7.19e-6}{J}$ bên trong và $\qty{3.60e-5}{J}$ bên ngoài.
:::

::: solution exr:pot-ball-inside-energy
(a) Bên trong, $E = kQr/R^3$, nên $u_E = \varepsilon_0k^2Q^2r^2/(2R^6)$. Một lớp bán kính $r$ có thể tích $4\pi r^2\,\mathrm{d}r$, và
$$ U_\text{trong} = \int_0^R \frac{\varepsilon_0k^2Q^2r^2}{2R^6}\,4\pi r^2\,\mathrm{d}r = \frac{2\pi\varepsilon_0k^2Q^2}{R^6}\,\frac{R^5}{5} = \frac{kQ^2}{10R} , $$
với $2\pi\varepsilon_0k = 1/2$.

(b) Bên ngoài, điện trường là điện trường của một điện tích điểm, giống điện trường của một vỏ cầu, nên tích phân chính là tích phân trong @sec:pot-energy, $kQ^2/(2R)$.

(c) $kQ^2/(10R) + kQ^2/(2R) = 6kQ^2/(10R) = \tfrac35 kQ^2/R$, @eq:pot-ball-energy. Phần bên trong bằng $1/6$ của toàn bộ.

(d) Với quả cầu trong @ex:pot-ball, $kQ^2/R = \qty{8.99e9}{N m^2/C^2} \times (\qty{2.0e-8}{C})^2/\qty{0.050}{m} = \qty{7.19e-5}{J}$. Bên trong có $\qty{7.19e-6}{J}$ và bên ngoài có $\qty{3.60e-5}{J}$, tổng cộng $\qty{4.31e-5}{J}$.
:::

::: answer exr:pot-proton-energy
(a) $\qty{1.03}{MeV}$. (b) Khoảng 0,11 %. (c) Năng lượng điện là một phần nhỏ, và các phần khác làm neutron nặng hơn.
:::

::: solution exr:pot-proton-energy
(a) Theo @eq:pot-ball-energy với $ke^2 = \qty{1.440}{MeV fm}$,
$$ U = \frac35\,\frac{ke^2}{r_\mathrm{p}} = 0.6 \times \frac{\qty{1.440}{MeV fm}}{\qty{0.84075}{fm}} = \qty{1.03}{MeV} . $$
(b) $\qty{1.03}{MeV}/\qty{938.3}{MeV} = 0{,}0011$, khoảng 0,11 %.

(c) Nếu hai hạt giống hệt nhau trừ điện tích, proton sẽ nặng hơn khoảng $\qty{1}{MeV}$. Thực ra nó nhẹ hơn $\qty{1.29}{MeV}$. Vậy các phần năng lượng không đến từ điện tích khác nhau hơn $\qty{2}{MeV}$ giữa hai hạt. Chúng đến từ các quark bên trong, vốn khác nhau, và từ lực mạnh liên kết chúng. Năng lượng điện chỉ là một hiệu chỉnh nhỏ so với chúng.
:::

::: answer exr:pot-dome-spark
(a) $Q = \qty{5.0e-6}{C}$. (b) $U = \qty{0.75}{J}$. (c) $E = \qty{2.0e6}{V/m}$ và $u_E = \qty{18}{J/m^3}$. (d) Không: ở $\qty{500}{kV}$, điện trường sẽ vượt quá điện trường đánh thủng.
:::

::: solution exr:pot-dome-spark
(a) Quả cầu là một vỏ cầu, với $V = kQ/R$ theo @eq:pot-shell, nên
$$ Q = \frac{VR}{k} = \frac{\qty{3.0e5}{V} \times \qty{0.15}{m}}{\qty{8.99e9}{N m^2/C^2}} = \qty{5.0e-6}{C} . $$
(b) Theo @eq:pot-shell-energy, $U = \tfrac12 QV = \tfrac12 \times \qty{5.0e-6}{C} \times \qty{3.0e5}{V} = \qty{0.75}{J}$.

(c) Ngay bên ngoài, $E = kQ/R^2 = V/R = \qty{3.0e5}{V}/\qty{0.15}{m} = \qty{2.0e6}{V/m}$, và theo @eq:pot-energy-density, $u_E = \tfrac12 \times \qty{8.85e-12}{F/m} \times (\qty{2.0e6}{V/m})^2 = \qty{18}{J/m^3}$.

(d) Điện trường đánh thủng của không khí vào khoảng $\qty{3e6}{V/m}$, ứng với $\qty{40}{J/m^3}$. Ở $\qty{300}{kV}$, quả cầu còn dưới cả hai. Ở $\qty{500}{kV}$, điện trường tại bề mặt sẽ là $\qty{3.3e6}{V/m}$, vượt điện trường đánh thủng, nên không khí quanh quả cầu sẽ phóng tia lửa điện trước. Quả cầu này giữ được nhiều nhất $E_\mathrm{b}R = \qty{450}{kV}$, như trong @est:pot-van-de-graaff.
:::

::: answer exr:pot-laplace-check
(a) Ba đạo hàm bậc hai cộng lại bằng $-3/r^3 + 3(x^2 + y^2 + z^2)/r^5 = 0$. (b) Bốn điểm lân cận cho $1{,}25$, $-0{,}75$, $-1{,}25$ và $0{,}75$, tính bằng vôn, với trung bình $0$, đúng bằng giá trị tại $(1; 1)$.
:::

::: solution exr:pot-laplace-check
(a) Lấy đạo hàm $-x/r^3$ một lần nữa theo $x$. Với $\partial r/\partial x = x/r$,
$$ \frac{\partial^2}{\partial x^2}\frac{1}{r} = -\frac{1}{r^3} + \frac{3x}{r^4}\,\frac{x}{r} = -\frac{1}{r^3} + \frac{3x^2}{r^5} . $$
Các đạo hàm theo $y$ và $z$ cũng vậy, với $y$ và $z$ thay cho $x$. Tổng là
$$ \nabla^2\frac{1}{r} = -\frac{3}{r^3} + \frac{3(x^2 + y^2 + z^2)}{r^5} = -\frac{3}{r^3} + \frac{3}{r^3} = 0 . $$
Vậy $\nabla^2(kQ/r) = 0$ ở mọi chỗ có $r \ne 0$. Tại $r = 0$, điện thế không có đạo hàm, và điện tích nằm ở đó.

(b) Tại $(1; 1)$, $V = 1 - 1 = 0$. Các điểm lân cận là $(1{,}5; 1)$ với $2{,}25 - 1 = 1{,}25$, $(0{,}5; 1)$ với $0{,}25 - 1 = -0{,}75$, $(1; 1{,}5)$ với $1 - 2{,}25 = -1{,}25$ và $(1; 0{,}5)$ với $1 - 0{,}25 = 0{,}75$. Tổng của chúng bằng $0$, nên trung bình bằng $0$, đúng bằng giá trị tại nút. Ở đây quy tắc đúng chính xác, vì các số hạng bậc $h^4$ trong khai triển Taylor bằng không với $x^2 - y^2$.
:::

::: answer exr:pot-poisson-slab
(a) $V = -\rho x^2/(2\varepsilon_0)$. (b) $E_x = \rho x/\varepsilon_0$. (c) $V = \qty{-5.6}{V}$ và $E = \qty{1.1e3}{V/m}$.
:::

::: solution exr:pot-poisson-slab
(a) Với $V$ chỉ là hàm của $x$, @eq:pot-poisson là $\mathrm{d}^2V/\mathrm{d}x^2 = -\rho/\varepsilon_0$. Lấy tích phân hai lần: $V = -\rho x^2/(2\varepsilon_0) + Cx + D$. Bản như nhau ở hai phía của $x = 0$, nên $V(-x) = V(x)$ và $C = 0$. Với $V(0) = 0$, $D = 0$.

(b) $E_x = -\mathrm{d}V/\mathrm{d}x = \rho x/\varepsilon_0$. Nó bằng không ở giữa và hướng ra xa khỏi đó ở cả hai phía, khi $\rho > 0$. Kiểm tra: một hộp có các mặt diện tích $A$ tại $-x$ và $x$ chứa điện tích $2\rho Ax$. Điện trường đi ra qua cả hai mặt, nên thông lượng là $2E_xA$. Định luật Gauss cho $2E_xA = 2\rho Ax/\varepsilon_0$, cùng $E_x$ đó.

(c) $V(a) = -\frac{\qty{1.0e-6}{C/m^3} \times (\qty{0.010}{m})^2}{2 \times \const[3]{epsilon_0}} = \qty{-5.6}{V}$ và $E = \frac{\qty{1.0e-6}{C/m^3} \times \qty{0.010}{m}}{\const[3]{epsilon_0}} = \qty{1.1e3}{V/m}$.
:::

::: answer exr:pot-relax-two
(a) Sau một lượt quét $a = \qty{20}{V}$, $b = \qty{0}{V}$; sau hai lượt quét $a = \qty{25}{V}$, $b = \qty{5}{V}$. (b) $a = \qty{30}{V}$ và $b = \qty{10}{V}$. (c) $30 + 30 + 10 + 10 = 80$, tính bằng vôn.
:::

::: solution exr:pot-relax-two
(a) Một nút trên có các điểm lân cận \qty{80}{V} (cạnh trên), \qty{0}{V} (một thành bên), nút trên còn lại và nút dưới nằm ngay dưới nó. Một nút dưới có \qty{0}{V} ở dưới, \qty{0}{V} ở bên, nút dưới còn lại và nút trên nằm ngay trên nó. Lượt quét 1: $a = (80 + 0 + 0 + 0)/4 = 20$ và $b = 0$. Lượt quét 2: $a = (80 + 0 + 20 + 0)/4 = 25$ và $b = (0 + 0 + 0 + 20)/4 = 5$, tất cả tính bằng vôn.

(b) Quy tắc trung bình cho
$$ 4a = 80 + a + b , \qquad 4b = b + a . $$
Phương trình thứ hai cho $a = 3b$. Khi đó $12b = 80 + 4b$, nên $b = \qty{10}{V}$ và $a = \qty{30}{V}$.

(c) Lấy nút trên bên trái. Khi cạnh trên ở \qty{80}{V}, nó là một nút sát cạnh nóng, nên nó có $a = \qty{30}{V}$. Khi cạnh trái ở \qty{80}{V}, nó lại sát cạnh nóng: \qty{30}{V}. Khi cạnh dưới hoặc cạnh phải ở \qty{80}{V}, nó là một nút xa cạnh nóng: mỗi lần \qty{10}{V}. Tổng là $30 + 30 + 10 + 10 = 80$, tính bằng vôn, đúng như phải thế, vì bốn bài toán cộng lại thành hộp có mọi cạnh ở \qty{80}{V}.
:::

::: answer exr:pot-earnshaw
(a) Không. Điện thế ở tâm là trung bình trên một mặt cầu nhỏ quanh nó. Vậy một số điểm của mặt cầu có điện thế bằng hoặc thấp hơn, và điện tích có thể chuyển động về phía chúng. (b) Thông lượng qua một mặt cầu nhỏ quanh điểm đó sẽ âm, nhưng khi bên trong không có điện tích, nó bằng không. (c) Mọi điểm mà điện tích có thể nằm yên đều ở trong khoảng không, nên (a) và (b) áp dụng cho nó.
:::

::: hint exr:pot-earnshaw
Với (a), một điểm bền là một cực tiểu của $qV$. Điện thế tại một điểm trong khoảng không có thể thấp hơn tại mọi điểm của một mặt cầu nhỏ quanh nó không? Với (b), tìm dấu của thông lượng qua một mặt cầu nhỏ quanh một điểm mà điện trường hướng vào trong từ mọi phía.
:::

::: answer exr:pot-tray-lab
(a) Có: $(V_+ + V_-)/2 = \qty{4.39}{V}$. (b) \qty{0.57}{V/cm}. (c) \qty{5.24}{V} và \qty{3.76}{V}, nên \qty{0.74}{V/cm}, cao hơn mô hình 1 %. (d) \qty{1.14}{V} tại vỏ lon $+$ và \qty{0.92}{V} tại vỏ lon $-$.
:::

::: solution exr:pot-tray-lab
(a) Theo tính đối xứng của @sec:pot-tray-lab, tâm ở $(V_+ + V_-)/2 = (\qty{7.86}{V} + \qty{0.92}{V})/2 = \qty{4.39}{V}$, đúng bằng số đọc.

(b) $E \approx (\qty{4.96}{V} - \qty{3.82}{V})/\qty{2.0}{cm} = \qty{0.57}{V/cm}$.

(c) Khoảng điện áp giữa hai vỏ lon là $V_+ - V_- = \qty{6.94}{V}$. Đổi thang, $\qty{9}{V} \times (4{,}96 - 0{,}92)/6{,}94 = \qty{5.24}{V}$ và $\qty{9}{V} \times (3{,}82 - 0{,}92)/6{,}94 = \qty{3.76}{V}$. Điện trường là $(\qty{5.239}{V} - \qty{3.761}{V})/\qty{2.0}{cm} = \qty{0.74}{V/cm}$. Giá trị này cao hơn giá trị của mô hình, \qty{0.73}{V/cm}, 1 %, nằm gọn trong độ bất định do vị trí của que đo.

(d) Nước sát vỏ lon $+$ ở \qty{7.86}{V}, nên $\qty{9.00}{V} - \qty{7.86}{V} = \qty{1.14}{V}$ bị mất tại vỏ lon đó. Nước sát vỏ lon $-$ cao hơn nó \qty{0.92}{V}.
:::

::: answer exr:pot-mis-zero
(a) $x = d/3$. (b) $E = 13{,}5\,kq/d^2$, hướng về phía điện tích $-2q$. (c) $x = -2{,}41d$, nơi $V = -0{,}172\,kq/d$.
:::

::: solution exr:pot-mis-zero
(a) Giữa hai điện tích, $V = kq/x - 2kq/(d - x)$. Nó bằng không khi $d - x = 2x$, tại $x = d/3$.

(b) Điện tích $+q$ cách đó $d/3$ và đẩy một điện tích thử theo chiều $+x$ với $kq/(d/3)^2 = 9\,kq/d^2$. Điện tích $-2q$ cách đó $2d/3$ và kéo nó theo chiều $+x$ với $2kq/(2d/3)^2 = 4{,}5\,kq/d^2$. Điện trường là $13{,}5\,kq/d^2$ theo chiều $+x$, hướng về phía điện tích $-2q$. Ở đó điện thế bằng không, nhưng điện trường thì không.

(c) Giữa hai điện tích, cả hai điện trường đều hướng theo chiều $+x$, và ở phía bên kia điện tích $-2q$, điện trường của nó lớn hơn. Vậy $\mathbf{E} = \mathbf{0}$ chỉ tại một điểm $x = -s$ ở phía bên kia của $+q$, nơi $kq/s^2 = 2kq/(d + s)^2$. Khi đó $d + s = \sqrt2\,s$ và $s = d/(\sqrt2 - 1) = 2{,}41d$. Ở đó $V = kq/(2{,}414d) - 2kq/(3{,}414d) = -0{,}172\,kq/d$. Ở đó điện trường bằng không, nhưng điện thế thì không.
:::
