---
title: Lời giải
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/solutions.md
source_hash: "d660e9f6"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:noe-ready
1. $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2)$, nên $\partial\mathcal{L}/\partial\dot\phi = mr^2\dot\phi$.
2. $mvd = (\qty{0.10}{kg})(\qty{2.0}{m/s})(\qty{0.50}{m}) = \qty{0.10}{kg.m^2/s}$.
3. $P = \qty{2.0}{kg.m/s} - \qty{3.0}{kg.m/s} = \qty{-1.0}{kg.m/s}$, và $v_\mathrm{cm} = P/M = \qty{-0.25}{m/s}$.
4. $m\ddot x = -mg\sin\alpha$, phần trọng lực dọc theo mặt dốc.
5. Mômen động lượng của cô ấy giữ nguyên, nên cô quay 6 vòng mỗi giây. Động năng $L^2/(2I)$ tăng gấp ba; cơ bắp sinh công khi kéo hai tay vào.
:::

::: answer chk:noe-cyclic
1. $p_\theta = ml^2\dot\theta$, mômen động lượng đối với điểm treo. Góc $\theta$ có mặt trong $\cos\theta$, nên nó không phải tọa độ cyclic.
2. $p_\phi = (\qty{5.0e-3}{kg})(\qty{0.10}{m})(\qty{0.80}{m/s}) = \qty{4.0e-4}{J.s}$. Ở cách trục \qty{0.050}{m}, nó chạy vòng với \qty{1.6}{m/s}.
3. Gần đáy $\rho \to 0$, nên $v_\phi = p_\phi/(m\rho)$ và động năng sẽ lớn vô hạn. Viên bi có năng lượng cố định, nên nó quay đầu trước đó: $U_\mathrm{eff}$ tăng vô hạn tại $\theta = 0$.
4. Nó gần nhất ở $r = \qty{0.50}{m}$, ở đó $\dot\phi = (\qty{1.0}{m^2/s})/(\qty{0.50}{m})^2 = \qty{4.0}{rad/s}$.
:::

::: answer chk:noe-translations
1. Thế năng của nó chỉ phụ thuộc $z$, nên phép dời theo $x$ và $y$ giữ nguyên $\mathcal{L}$: $P_x$ và $P_y$ không đổi.
2. Thế năng của chúng chỉ phụ thuộc hiệu vị trí, nên dời cả hai cùng lúc giữ nguyên $\mathcal{L}$. Cả $\mathbf{P}$ được giữ, và $\dot{\mathbf{R}} = \mathbf{P}/M$ không đổi.
3. $P_y = Mg\sin\alpha\,t = (\qty{0.50}{kg})(\qty{1.70}{m/s^2})(\qty{0.50}{s}) = \qty{0.43}{kg.m/s}$.
4. Không. Số hạng $\tfrac12 k'x_1^2$ buộc vật 1 vào một điểm cố định, nên phép dời làm nó thay đổi, và $\dot P = -k'x_1$. Lò xo giữa hai vật không quan trọng.
:::

::: answer chk:noe-rotations
1. Chỉ $L_z$: phép quay quanh trục $z$ giữ nguyên khoảng cách đến trục, còn phép quay quanh trục khác thì không.
2. $\mathbf{n}\times\mathbf{r} = (-y, x, 0)$, nên $\mathbf{p}\cdot(\mathbf{n}\times\mathbf{r}) = xp_y - yp_x$, là thành phần $z$ của $\mathbf{r}\times\mathbf{p}$.
3. Tốc độ của nó là $\sqrt{gz_0}$, tốc độ cho một đường tròn nằm ngang, nên nó chạy vòng ở \qty{0.10}{m} mãi mãi.
4. Phép quay quanh mọi trục qua tâm giữ nguyên $\mathcal{L}$, nên cả $\mathbf{L}$ cố định. Vị trí và vận tốc luôn vuông góc với $\mathbf{L}$, nên quỹ đạo nằm trong mặt phẳng qua tâm vuông góc với $\mathbf{L}$.
:::

::: answer chk:noe-energy
1. $h = ml^2\dot\theta^2 - \mathcal{L} = \tfrac12 ml^2\dot\theta^2 - mgl\cos\theta$. Có: điểm treo cố định, và $h = K + U$.
2. $h = \dot r\,m\dot r + \dot\phi\,mr^2\dot\phi - \mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) + U(r) = K + U$.
3. $h = U_\mathrm{eff}(\theta_\mathrm{b}) = \qty{-6.85}{mJ}$ và $E = h + mR^2\Omega^2\sin^2\theta_\mathrm{b} = \qty{0.17}{mJ}$. Sau cú đẩy, $h$ giữ giá trị mới của nó, còn $E$ dao động khi hạt cườm đi ra xa và lại gần trục.
4. $K_1 = 0$, vì hai phần của vận tốc vuông góc với nhau. $K_0 = \tfrac12 mR^2\Omega^2\sin^2\theta$ là động năng mà hạt cườm có do vòng mang nó quay theo.
:::

## Bài tập

::: answer exr:noe-bowl-circle
(b) \qty{1.49}{m/s}.
:::

::: solution exr:noe-bowl-circle
(a) Với $p_\phi = mR\sin\theta\,v$, $\mathrm{d}U_\mathrm{eff}/\mathrm{d}\theta = -mv^2\cos\theta/\sin\theta + mgR\sin\theta = 0$, cho $v^2 = gR\sin^2\theta/\cos\theta$. (b) Ở $60^\circ$, $v^2 = (\qty{9.81}{m/s^2})(\qty{0.15}{m})(0{,}75)/0{,}5$, nên $v = \qty{1.49}{m/s}$. (c) Lực đẩy $N$ của cái bát hướng về tâm của nó, lệch $\theta$ so với phương thẳng đứng. Khi đó $N\cos\theta = mg$ và $N\sin\theta = mv^2/(R\sin\theta)$. Chia hai phương trình: $\tan\theta = v^2/(gR\sin\theta)$, cùng kết quả.
:::

::: answer exr:noe-wrong-sign
(b) Số hạng chứa $p_\phi^2$ có dấu ngược lại. (c) Nó sẽ rơi vào trục, ngày càng nhanh.
:::

::: solution exr:noe-wrong-sign
(a) $\tfrac12 mR^2\sin^2\theta\,\dot\phi^2 = p_\phi^2/(2mR^2\sin^2\theta)$. (b) $mR^2\ddot\theta = -p_\phi^2\cos\theta/(mR^2\sin^3\theta) - mgR\sin\theta$, trong khi phương trình đúng có $+p_\phi^2\cos\theta/(mR^2\sin^3\theta)$. (c) Bây giờ cả hai số hạng đều kéo về phía đáy, và số hạng đầu lớn vô hạn khi $\theta \to 0$. Viên bi sẽ trượt vào trục và không bao giờ quay lại. (d) Đạo hàm $\partial\mathcal{L}/\partial\theta$ được lấy khi giữ $\dot\phi$ cố định. Viết $\dot\phi$ qua $p_\phi$ làm nó phụ thuộc $\theta$, và thay đổi cái được giữ cố định. Hàm đúng phải dùng là $\mathcal{L} - p_\phi\dot\phi$, có dấu như @eq:noe-bowl-ueff.
:::

::: answer exr:noe-hole
(b) \qty{2.43}{m/s}. (c) Đến \qty{0.163}{m}, với \qty{2.76}{m/s}.
:::

::: solution exr:noe-hole
(a) Với dây dài $\ell$, vật treo cách mặt bàn $\ell - r$ và chuyển động với $\dot r$. Vậy $\mathcal{L} = \tfrac12(m + M)\dot r^2 + \tfrac12 mr^2\dot\phi^2 - Mgr$, sai khác một hằng số. Góc $\phi$ là tọa độ cyclic, và $p_\phi = mr^2\dot\phi$ được giữ. (b) Với đường tròn, lực căng $Mg$ cho lực hướng tâm: $mv^2/r = Mg$, nên $v = \sqrt{Mgr/m} = \qty{2.43}{m/s}$. (c) Với $rv_\phi = \qty{0.45}{m^2/s}$, tại điểm quay đầu $\tfrac12 m(\qty{0.45}{m^2/s})^2/r^2 + Mgr = \tfrac12 m(\qty{1.5}{m/s})^2 + Mg(\qty{0.30}{m})$. Chia bỏ nghiệm $r = \qty{0.30}{m}$, nghiệm còn lại là $r = \qty{0.163}{m}$. Ở đó $v = \qty{0.45}{m^2/s}/\qty{0.163}{m} = \qty{2.76}{m/s}$.
:::

::: answer exr:noe-boat
(b) \qty{1.0}{m} về phía sau.
:::

::: solution exr:noe-boat
(a) Dời người và thuyền cùng nhau dọc mặt nước không làm thay đổi gì, nên động lượng dọc mặt nước được giữ. Nó bằng không, nên khối tâm đứng yên. (b) Nếu thuyền dịch $x$ về phía trước, người dịch $3{,}0 + x$ tính bằng mét, và $\qty{70}{kg}\,(3{,}0 + x) + \qty{140}{kg}\,x = 0$. Vậy $x = \qty{-1.0}{m}$: thuyền dịch \qty{1.0}{m} về phía sau, còn người đi \qty{2.0}{m} về phía trước so với mặt nước.
:::

::: answer exr:noe-helix
(b) Không; $\ddot\phi = -gb/(a^2 + b^2)$. (c) Góc $\alpha$ với $\tan\alpha = b/a$.
:::

::: hint exr:noe-helix
(a) Phép xoắn $\delta\phi = \varepsilon$, $\delta z = b\varepsilon$ giữ nguyên $\phi - z/b$ và $\rho$, và cả tốc độ. Vậy $\mathcal{L}$ không đổi. Trong các tọa độ $\rho$, $\psi = \phi - z/b$ và $z$, phép xoắn chỉ thay đổi $z$, nên $z$ là tọa độ cyclic. Động lượng của nó là $\partial\mathcal{L}/\partial\dot z$ khi giữ $\dot\psi$ cố định, tính ra bằng $P_z + L_z/b$, nên $L_z + bP_z$ được giữ. (b) Trên dây tốc độ là $\sqrt{a^2 + b^2}\,\dot\phi$, nên $\mathcal{L} = \tfrac12 m(a^2 + b^2)\dot\phi^2 - mgb\phi$. Góc có mặt, nên nó không phải tọa độ cyclic, và $\ddot\phi = -gb/(a^2 + b^2)$. (c) Dọc theo dây $s = \sqrt{a^2 + b^2}\,\phi$, và $\ddot s = -g\,b/\sqrt{a^2 + b^2} = -g\sin\alpha$, với $\tan\alpha = b/a$. Sợi dây là một mặt dốc quấn quanh một hình trụ.
:::

::: answer exr:noe-comet
(b) Ở điểm gần, sao chổi nhanh hơn 59,9 lần.
:::

::: solution exr:noe-comet
(a) Lực hấp dẫn của Mặt Trời không đổi qua các phép quay quanh nó, nên $L = mrv$ được giữ ở hai điểm, nơi $\mathbf{v}$ vuông góc với $\mathbf{r}$. (b) $v_1/v_2 = r_2/r_1 = 35{,}1/0{,}586 = 59{,}9$. (c) Không: với cùng hai khoảng cách, tỉ số chỉ suy ra từ $L$. Mặt Trời nặng hơn làm thay đổi cả hai tốc độ, không phải tỉ số của chúng.
:::

::: answer exr:noe-cone-circle
(a) \qty{0.147}{m}.
:::

::: solution exr:noe-cone-circle
(a) Một đường tròn nằm ngang cần $v^2 = gz$, nên $z = (\qty{1.2}{m/s})^2/\qty{9.81}{m/s^2} = \qty{0.147}{m}$. (b) Khi $L_z$ cố định, tốc độ chạy vòng tăng khi hạt cườm đi xuống, theo $z_0/z$. Động năng chạy vòng tăng nhanh hơn phần năng lượng trọng lực cấp, nên chuyển động xuống của hạt cườm chậm lại và nó quay đầu. Theo ngôn ngữ của @sec:noe-cyclic, đường tròn nằm ở cực tiểu của $U_\mathrm{eff}$.
:::

::: answer exr:noe-euler-k
(c) $K_2 = \tfrac12 m(\dot x^2 + \dot y^2)$, $K_1 = mu\dot x$, $K_0 = \tfrac12 mu^2$.
:::

::: solution exr:noe-euler-k
(a) Với $a_{jk} = a_{kj}$, $\partial K_2/\partial\dot q_j = \sum_k a_{jk}\dot q_k$, nên $\sum_j\dot q_j\,\partial K_2/\partial\dot q_j = \sum_{jk}a_{jk}\dot q_j\dot q_k = 2K_2$. Cũng vậy, $\partial K_1/\partial\dot q_j = b_j$, nên tổng bằng $K_1$. (b) Nếu $U$ không phụ thuộc các tốc độ biến thiên, $h = 2K_2 + K_1 - (K_2 + K_1 + K_0 - U) = K_2 - K_0 + U$. (c) Vận tốc so với mặt đất là $(\dot x + u, \dot y)$, nên $K = \tfrac12 m(\dot x^2 + \dot y^2) + mu\dot x + \tfrac12 mu^2$.
:::

::: answer exr:noe-rod
(a) $h = \qty{-0.156}{mJ}$ mọi lúc; $E$ lúc đầu bằng \qty{0.156}{mJ}. (c) \qty{0.41}{s}, \qty{0.97}{m/s}, \qty{4.69}{mJ}.
:::

::: solution exr:noe-rod
(a) $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\Omega^2)$, không chứa $t$, nên $h = \tfrac12 m\dot r^2 - \tfrac12 mr^2\Omega^2$ được giữ. Lúc đầu nó bằng $-\tfrac12 mr_0^2\Omega^2 = \qty{-0.156}{mJ}$. Năng lượng $E = \tfrac12 m(\dot r^2 + r^2\Omega^2) = h + mr^2\Omega^2$ lúc đầu bằng \qty{0.156}{mJ}. (b) Phương trình Lagrange là $\ddot r = \Omega^2 r$, và $r_0\cosh\Omega t$ thỏa mãn nó với $\dot r = 0$ lúc đầu. (c) $\cosh\Omega t = 4$ cho $t = \qty{0.41}{s}$. Từ $h$, $\dot r = \Omega\sqrt{r^2 - r_0^2} = \qty{0.97}{m/s}$. Khi đó $E = h + mr^2\Omega^2 = \qty{4.84}{mJ}$, nên động cơ đã sinh \qty{4.69}{mJ}.
:::

::: answer exr:noe-hoop-slow
(a) Nhỏ hơn. (b) Ở $30^\circ$ phía bên kia. (c) \qty{-0.65}{mJ}: hạt cườm sinh công lên động cơ.
:::

::: solution exr:noe-hoop-slow
(a) $\Omega_\mathrm{c} = \qty{9.04}{rad/s}$, nên \qty{6.0}{rad/s} nhỏ hơn. (b) Dưới $\Omega_\mathrm{c}$, $U_\mathrm{eff}$ có một cực tiểu duy nhất, ở đáy, và nó có cùng giá trị tại $\theta$ và $-\theta$. Vậy hạt cườm dao động đến $30^\circ$ phía bên kia. (c) Theo @eq:noe-hoop-e-h, $E - h = mR^2\Omega^2\sin^2\theta$, bằng \qty{0.648}{mJ} ở $30^\circ$ và bằng không ở đáy. Năng lượng của hạt cườm giảm \qty{0.65}{mJ}. Khi nó đi vào gần trục, $L_z$ của nó giảm, và nó đẩy vòng về phía trước, nên động cơ sinh công âm.
:::

::: answer exr:noe-rising-support
(b) $h = \tfrac12 ml^2\dot\theta^2 - \tfrac12 mu^2 + mg(ut - l\cos\theta)$ và $\mathrm{d}h/\mathrm{d}t = mgu$. (d) Không.
:::

::: hint exr:noe-rising-support
(a) Quả nặng chuyển động với vận tốc $(l\cos\theta\,\dot\theta,\ u + l\sin\theta\,\dot\theta)$, từ đó có $K$; và $U = mg(ut - l\cos\theta)$. (b) $\partial\mathcal{L}/\partial\dot\theta = ml^2\dot\theta + mul\sin\theta$, nên $h = \tfrac12 ml^2\dot\theta^2 - \tfrac12 mu^2 + mg(ut - l\cos\theta)$, và $\mathrm{d}h/\mathrm{d}t = -\partial\mathcal{L}/\partial t = mgu$. (c) Các số hạng thêm vào là $\mathrm{d}F/\mathrm{d}t$ với $F = -mul\cos\theta + \tfrac12 mu^2t - \tfrac12 mgut^2$. (d) Các dao động là của một con lắc cố định. Sự tăng của $h$ là thế năng của cả con lắc, tăng với tốc độ $mgu$ khi điểm treo nâng nó lên.
:::

::: answer exr:noe-slope-shift
(a) $Q = P_y - Mg\sin\alpha\,t$. (b) \qty{0.43}{kg.m/s}.
:::

::: solution exr:noe-slope-shift
(a) $Mg\sin\alpha\,\varepsilon$ là tốc độ biến thiên của $\varepsilon Mg\sin\alpha\,t$, nên $F = Mg\sin\alpha\,t$. Phép dời có $\mathbf{K}_i$ là vectơ đơn vị hướng xuống dốc cho mỗi đĩa trượt, nên $\sum_j p_jK_j = P_y$ và $Q = P_y - Mg\sin\alpha\,t$. (b) Lúc đầu $Q = 0$, nên $P_y = Mg\sin\alpha\,t = (\qty{0.50}{kg})(\qty{9.81}{m/s^2})(0{,}174)(\qty{0.50}{s}) = \qty{0.43}{kg.m/s}$.
:::

::: answer exr:noe-skaters
(a) \qty{-75}{kg.m}. (b) \qty{1.0}{m/s}; ở \qty{-6.0}{m} và \qty{5.0}{m}. (c) $X = \qty{0.60}{m}$ trước và sau.
:::

::: solution exr:noe-skaters
(a) Lúc đầu $P = 0$ và $MX = (\qty{75}{kg})(\qty{1.0}{m}) = \qty{75}{kg.m}$, nên $Pt - MX = \qty{-75}{kg.m}$. (b) $P$ vẫn bằng không, nên người nặng hơn chạy với $(\qty{50}{kg})(\qty{1.5}{m/s})/(\qty{75}{kg}) = \qty{1.0}{m/s}$. Sau \qty{4.0}{s} hai người ở \qty{-6.0}{m} và \qty{5.0}{m}. (c) $X = [(\qty{50}{kg})(\qty{-6.0}{m}) + (\qty{75}{kg})(\qty{5.0}{m})]/(\qty{125}{kg}) = \qty{0.60}{m}$, như lúc đầu. Đại lượng $Pt - MX$ vẫn là \qty{-75}{kg.m}.
:::

::: answer exr:noe-plane-turn
(c) $Q = m(x\dot y - y\dot x) + \tfrac12 qB(x^2 + y^2)$; không.
:::

::: solution exr:noe-plane-turn
(a) Ở đây $K_x = -y$, $K_y = x$ và $F = 0$, nên @eq:noe-noether cho $Q = -yp_x + xp_y$. (b) Khi đó $p_x = m\dot x$ và $p_y = m\dot y$, nên $Q = m(x\dot y - y\dot x) = L_z$. (c) Phép quay làm $\dot x^2 + \dot y^2$ thay đổi $2\varepsilon(-\dot x\dot y + \dot y\dot x) = 0$. Nó làm $x\dot y - y\dot x$ thay đổi $\varepsilon(-y\dot y + x\dot x - x\dot x + y\dot y) = 0$. Bây giờ $p_x = m\dot x - \tfrac12 qBy$ và $p_y = m\dot y + \tfrac12 qBx$, nên $Q = m(x\dot y - y\dot x) + \tfrac12 qB(x^2 + y^2)$. Nó không phải là mômen động lượng. Như ở @sec:noe-cyclic, động lượng bảo toàn không nhất thiết bằng $m$ nhân một vận tốc.
:::

::: answer exr:noe-mercury
(a) Khoảng 3 triệu năm. (b) Khoảng 0,10 giây cung.
:::

::: solution exr:noe-mercury
(a) Một vòng trọn là $360 \times 3600 = 1\,296\,000$ giây cung. Với 43 giây cung mỗi thế kỉ, cần khoảng $30\,000$ thế kỉ, tức 3 triệu năm. (b) Một thế kỉ có $36\,525/88 = 415$ vòng quỹ đạo, nên mỗi vòng thêm $43/415 = 0{,}10$ giây cung.
:::

::: answer exr:noe-ex-ey
(b) $Q = A_{xx} - A_{yy}$.
:::

::: solution exr:noe-ex-ey
(a) $\delta\mathcal{L} = \varepsilon(m\dot x\ddot x - m\dot y\ddot y - kx\dot x + ky\dot y)$, là tốc độ biến thiên của $\varepsilon F$ với $F = \tfrac12 m(\dot x^2 - \dot y^2) - \tfrac12 k(x^2 - y^2)$. (b) Với $K_x = \dot x$ và $K_y = -\dot y$, $Q = m\dot x^2 - m\dot y^2 - F = \tfrac12 m\dot x^2 + \tfrac12 kx^2 - \tfrac12 m\dot y^2 - \tfrac12 ky^2 = A_{xx} - A_{yy}$. Cùng với năng lượng $A_{xx} + A_{yy}$, nó giữ riêng từng năng lượng của hai phương.
:::

::: answer exr:noe-puck-axes
(a) $A_{xx} = \tfrac12 ka^2$, $A_{yy} = \tfrac12 kb^2$, $A_{xy} = 0$.
:::

::: solution exr:noe-puck-axes
(a) Với $\dot x = -a\omega\sin\omega t$, $\dot y = b\omega\cos\omega t$ và $m\omega^2 = k$, $A_{xx} = \tfrac12 ka^2(\sin^2\omega t + \cos^2\omega t) = \tfrac12 ka^2$, và $A_{yy} = \tfrac12 kb^2$. $A_{xy} = \tfrac12(-mab\omega^2 + kab)\sin\omega t\cos\omega t = 0$. (b) Phương trình cho $\lambda$ là $\lambda^2 - (A_{xx} + A_{yy})\lambda + (A_{xx}A_{yy} - A_{xy}^2) = 0$. Phép quay giữ nguyên năng lượng $A_{xx} + A_{yy}$. Nó cũng giữ nguyên $A_{xx}A_{yy} - A_{xy}^2$, như có thể kiểm tra trực tiếp với $x\cos\beta - y\sin\beta$ và $x\sin\beta + y\cos\beta$. Vậy các nghiệm không đổi. (c) $L_z = m(x\dot y - y\dot x) = mab\omega(\cos^2\omega t + \sin^2\omega t) = m\omega ab$, và phép quay không làm thay đổi $L_z$.
:::

::: answer exr:noe-lissajous
(a) $x = (\qty{0.10}{m})\cos(\qty{3.16}{rad/s}\,t)$, $y = (\qty{0.063}{m})\sin(\qty{6.32}{rad/s}\,t)$; sau \qty{1.99}{s}. (b) \qty{0.0040}{kg.m^2/s} và 0. (c) $A_{xx}$ và $A_{yy}$.
:::

::: solution exr:noe-lissajous
(a) Hai phương là hai dao động tử riêng rẽ, với $\omega_x = \sqrt{k_x/m} = \qty{3.16}{rad/s}$ và $\omega_y = \qty{6.32}{rad/s}$. Từ điều kiện đầu, $x = (\qty{0.10}{m})\cos\omega_xt$ và $y = (\qty{0.40}{m/s}/\omega_y)\sin\omega_yt = (\qty{0.063}{m})\sin\omega_yt$. Vì $\omega_y = 2\omega_x$, cả hai lặp lại sau $2\pi/\omega_x = \qty{1.99}{s}$, và quỹ đạo khép kín. (b) Lúc đầu $L_z = mx\dot y = (\qty{0.10}{kg})(\qty{0.10}{m})(\qty{0.40}{m/s}) = \qty{0.0040}{kg.m^2/s}$. Lúc $t = \qty{0.50}{s}$, $x = 0$ và $y = 0$, nên $L_z = 0$. (c) Năng lượng của hai phương được giữ. $L_z$ thì không, như (b) cho thấy, vì các lò xo không như nhau theo mọi phương.
:::

::: answer exr:noe-runge-lenz
(c) $\mathbf{A} = 0$.
:::

::: hint exr:noe-runge-lenz
(a) Viết $\mathbf{L} = m\,\mathbf{r}\times\dot{\mathbf{r}}$, và dùng $\mathbf{r}\times(\mathbf{r}\times\dot{\mathbf{r}}) = \mathbf{r}(\mathbf{r}\cdot\dot{\mathbf{r}}) - r^2\dot{\mathbf{r}}$ cùng $\mathbf{r}\cdot\dot{\mathbf{r}} = r\dot r$. Tốc độ biến thiên của $\mathbf{r}/r$ là $\dot{\mathbf{r}}/r - \mathbf{r}\dot r/r^2$. (b) $\mathbf{r}\cdot(\mathbf{p}\times\mathbf{L}) = (\mathbf{r}\times\mathbf{p})\cdot\mathbf{L} = L^2$. (c) Trên đường tròn, $\mathbf{p}\times\mathbf{L}$ hướng ra ngoài với độ dài $pL = m\kappa$.
:::

::: answer exr:noe-hoop-camera
(a) \qty{0.077}{m} và \qty{0.092}{m}. (b) $43^\circ$, $55^\circ$ và $46^\circ$. (c) Khoảng \qty{4.5}{m}.
:::

::: solution exr:noe-hoop-camera
(a) Độ sâu là $R\cos 50^\circ = \qty{0.077}{m}$, và hạt cườm cách trục $R\sin 50^\circ = \qty{0.092}{m}$. (b) Một độ dài ở khoảng cách $D - d$ từ điện thoại trông lớn gấp $D/(D - d)$ lần cùng độ dài đó trong mặt phẳng chứa trục. Ở gần nhất, $d = \qty{0.092}{m}$, độ sâu trông như $(\qty{0.077}{m})(0{,}80)/(0{,}708) = \qty{0.087}{m}$, và $\cos\theta = 0{,}726$ cho $43^\circ$. Ở xa nhất, $d = \qty{-0.092}{m}$ cho \qty{0.069}{m} và $55^\circ$. Với vòng nghiêng $45^\circ$, $d = (\qty{0.092}{m})\sin 45^\circ = \qty{0.065}{m}$ cho $46^\circ$. (c) Khung hình ở gần nhất là tệ nhất. Thử các khoảng cách, sai số chỉ xuống dưới $1^\circ$ ở khoảng \qty{4.5}{m}, quá xa để thấy rõ hạt cườm. Vậy hãy chọn những khung hình mà vòng quay mặt về phía máy ảnh.
:::

::: answer exr:noe-friction-band
(a) \qty{-0.50}{m/s^2}, 0 và \qty{1.32}{m/s^2}; \qty{10.6}{m/s^2}, \qty{12.0}{m/s^2} và \qty{13.2}{m/s^2}. (b) Từ đáy đến $48^\circ$. (c) Từ đáy đến $22^\circ$.
:::

::: solution exr:noe-friction-band
(a) Lực trên một đơn vị khối lượng hướng về đáy là $f = g\sin\theta - R\Omega^2\sin\theta\cos\theta$, với $R\Omega^2 = \qty{12}{m/s^2}$. Nó bằng \qty{-0.50}{m/s^2} ở $20^\circ$, nơi chuyển động quay thắng, bằng không ở $35^\circ$, tức chỗ trũng, và bằng \qty{1.32}{m/s^2} ở $48^\circ$. Lực ép là $g\cos\theta + R\Omega^2\sin^2\theta$: \qty{10.6}{m/s^2}, \qty{12.0}{m/s^2} và \qty{13.2}{m/s^2}. (b) Hạt cườm có thể nằm yên ở nơi $|f|$ không vượt quá $\mu$ lần lực ép. Ở $48^\circ$ hai đại lượng bằng nhau; dưới đó $|f|$ nhỏ hơn, như ở $20^\circ$, nơi $0{,}50 < 1{,}06$. Vậy nó có thể nằm yên ở bất cứ đâu từ đáy đến $48^\circ$. (c) Ở \qty{8}{rad/s}, $R\Omega^2 = \qty{7.7}{m/s^2}$ nhỏ hơn $g$, và $f$ dương ở mọi góc. Nó bằng $0{,}1$ lần lực ép ở $22^\circ$.
:::
