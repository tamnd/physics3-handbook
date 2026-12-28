---
title: Lời giải
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/solutions.md
source_hash: "baaffe54"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:orb-ready
1. $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\phi^2) - U(r)$. Góc $\phi$ là tọa độ cyclic, và động lượng của nó $p_\phi = mr^2\dot\phi$ là mômen động lượng.
2. Ở cả hai điểm, vận tốc vuông góc với bán kính, nên $v_2 = v_1r_1/r_2 = (\qty{8.0}{km/s})(7000/9000) = \qty{6.22}{km/s}$. Với $GM_\mathrm{E} = \const{GM_E}$, $\tfrac12 v^2 - GM_\mathrm{E}/r$ bằng \qty{-24.9}{MJ/kg} ở cả hai điểm.
3. $f'(r) = -\ell^2/(mr^3) + \kappa/r^2 = 0$ tại $r = \ell^2/(m\kappa)$, ở đó $f = -m\kappa^2/(2\ell^2)$.
4. $u = c + (u_0 - c)\cos\phi$.
5. Theo định luật thứ ba của Kepler, $T = (0{,}387)^{3/2}$ năm $= 0{,}241$ năm, tức \qty{87.9}{d}.
:::

::: answer chk:orb-two-body
1. $\mu = m/2$. Khối tâm ở chính giữa hai vật. Mỗi vật đi vòng quanh nó trên một quỹ đạo có kích thước bằng một nửa quỹ đạo của $\mathbf{r}$.
2. Trong hệ quy chiếu đó, $\mathbf{r}_1' = -(m_2/M)\,\mathbf{r}$ và $\mathbf{r}_2' = (m_1/M)\,\mathbf{r}$. Tổng là $(m_1m_2^2 + m_2m_1^2)/M^2\;\mathbf{r}\times\dot{\mathbf{r}} = \mu\,\mathbf{r}\times\dot{\mathbf{r}} = \boldsymbol{\ell}$.
3. Có. Khung nặng đến mức $\mu$ bằng khối lượng của quả cầu tự do đến nhiều chữ số, và khung đứng yên.
4. Phép dời theo $z$ giữ $P_z$, phép quay quanh trục $z$ giữ $\ell_z$, và lực không phụ thuộc thời gian, nên $E$ được giữ. $P_x$, $P_y$, $\ell_x$ và $\ell_y$ không được giữ, và chuyển động không nhất thiết nằm trong một mặt phẳng: một vật có thể quấn quanh trục trong khi đi dọc theo nó.
:::

::: answer chk:orb-effective
1. $U_\mathrm{eff}' = \kappa/r^2 - \ell^2/(\mu r^3) = 0$ tại $r_0 = \ell^2/(\mu\kappa)$. Ở đó $E = U_\mathrm{eff}(r_0) = -\mu\kappa^2/(2\ell^2) = -\kappa/(2r_0)$.
2. Hai lần: $n = 1$, nên $\omega_r/\dot\phi = 2$.
3. Với $U' > 0$ và $U'' > 0$ tại $r_0$, vế phải của @eq:orb-ratio lớn hơn 3. Vậy $U_\mathrm{eff}''(r_0) > 0$, và $U_\mathrm{eff}$ có cực tiểu ở đó.
4. $\qty{64.6}{d} - \qty{52.8}{d} = \qty{11.8}{d}$. Ở \qty{0.5}{au} vật đã chuyển động nhanh, và lực kéo tăng theo $1/r^2$ khi nó rơi vào.
:::

::: answer chk:orb-orbit-equation
1. $\mathrm{d}U/\mathrm{d}u = 0$, nên không có lực. Khi đó $u = A\cos(\phi - \phi_0)$, hay $r\cos(\phi - \phi_0) = 1/A$: một đường thẳng.
2. $E = -\kappa(1 - e^2)/(2p) = 0$ cho $e = 1$, một parabol.
3. $n = 2$, nên $\psi = 180^\circ/\sqrt5 = 80{,}5^\circ$. Tỉ số $\psi/360^\circ$ không phải là một phân số của các số nguyên, nên quỹ đạo không bao giờ khép kín.
4. Từ một điểm gần đến điểm gần tiếp theo, quỹ đạo quay $270^\circ$. Sau bốn điểm gần nó đã quay $1080^\circ$, tức ba vòng trọn, và nó khép kín. Định lí Bertrand không cho phép điều đó: chỉ $\psi = 90^\circ$ và $180^\circ$ làm mọi quỹ đạo liên kết khép kín.
:::

::: answer chk:orb-precession
1. Lùi lại, ngược chiều chuyển động: lực kéo toàn phần giảm chậm hơn $1/r^2$.
2. Trong mỗi vòng quỹ đạo, $\Delta\varpi$ tỉ lệ với $1/p^2$, nên nó giảm theo hệ số $(6998{,}6/14000)^2 = 0{,}250$. Số vòng quỹ đạo trong một ngày giảm theo hệ số $(7000/14000)^{3/2} = 0{,}354$, nên sự quay trong một ngày giảm theo hệ số 0,088, còn \qty{0.64}{\degree} một ngày.
3. $\Delta\varpi = 6\pi GM_\odot/(c^2a(1 - e^2)) = \qty{1.86e-7}{rad}$ trong mỗi vòng quỹ đạo. Với 100,0 vòng quỹ đạo mỗi thế kỉ, con số đó là 3,84 giây cung mỗi thế kỉ.
4. Nó không phải là chuyển động của các quỹ đạo. Điểm phân, mốc để đo các góc, đi vòng quanh bầu trời, nên mọi góc đo từ nó đều thay đổi cùng một lượng.
:::

## Bài tập

::: answer exr:orb-hydrogen
(a) $0{,}999456$ và $0{,}999728$. (b) \qty{656.29}{nm}. (c) Về phía bước sóng ngắn hơn.
:::

::: solution exr:orb-hydrogen
(a) $\mu/m_\mathrm{e} = m/(m + m_\mathrm{e})$: $1836{,}153/1837{,}153 = 0{,}999456$ với hiđrô và $3670{,}483/3671{,}483 = 0{,}999728$ với đơteri. (b) Bước sóng tỉ lệ với $1/\mu$, nên $\lambda_\mathrm{D} = (\qty{656.47}{nm})(0{,}999456/0{,}999728) = \qty{656.29}{nm}$, ngắn hơn \qty{0.18}{nm}. (c) Khối lượng rút gọn của đơteri lớn hơn, nên các mức của nó cách xa nhau hơn một chút, và vạch của nó ở bước sóng ngắn hơn. Urey thấy nó lệch \qty{0.18}{nm} về phía xanh so với vạch đỏ của hiđrô.
:::

::: answer exr:orb-energy-split
(c) $m_\mathrm{M}/(m_\mathrm{E} + m_\mathrm{M}) = 1{,}2$ phần trăm.
:::

::: solution exr:orb-energy-split
(a) Thế $\mathbf{r}_1 = \mathbf{R} - (m_2/M)\,\mathbf{r}$ và $\mathbf{r}_2 = \mathbf{R} + (m_1/M)\,\mathbf{r}$ vào $m_1\mathbf{r}_1\times\dot{\mathbf{r}}_1 + m_2\mathbf{r}_2\times\dot{\mathbf{r}}_2$. Các số hạng có một $\mathbf{R}$ và một $\mathbf{r}$ có các thừa số $-m_1m_2/M$ và $+m_2m_1/M$, và triệt tiêu nhau. Phần còn lại là $M\mathbf{R}\times\dot{\mathbf{R}} + (m_1m_2^2 + m_2m_1^2)/M^2\;\mathbf{r}\times\dot{\mathbf{r}}$, và thừa số đó bằng $\mu$. (b) Trong hệ quy chiếu đó, $\dot{\mathbf{r}}_1' = -(m_2/M)\,\dot{\mathbf{r}}$ và $\dot{\mathbf{r}}_2' = (m_1/M)\,\dot{\mathbf{r}}$. Vậy $K_1/K_2 = m_1m_2^2/(m_2m_1^2) = m_2/m_1$. (c) Trái Đất có $K_\mathrm{E}/(K_\mathrm{E} + K_\mathrm{M}) = m_\mathrm{M}/(m_\mathrm{E} + m_\mathrm{M}) = 0{,}0123/1{,}0123 = 0{,}012$, tức 1,2 phần trăm.
:::

::: answer exr:orb-creep
(b) $\lambda = \sqrt{|U_\mathrm{eff}''(r_0)|/\mu}$. (c) $\lambda = 1$.
:::

::: solution exr:orb-creep
(a) Gần $r_0$, mẫu số của tích phân thời gian là $\sqrt{|U_\mathrm{eff}''|/\mu}\;|r - r_0|$, nên $t = \sqrt{\mu/|U_\mathrm{eff}''|}\int\mathrm{d}r/|r - r_0|$. Đó là một hàm lôgarit của $|r - r_0|$, không có giới hạn khi $r \to r_0$. (b) Từ @eq:orb-radial-energy, $\dot r = -\lambda\,(r - r_0)$ với một vật đi vào từ bên ngoài, nên $r - r_0$ giảm theo $e^{-\lambda t}$, với $\lambda = \sqrt{|U_\mathrm{eff}''(r_0)|/\mu}$. (c) $U_\mathrm{eff}' = -1/r^3 + 1/r^4$ bằng không tại $r_0 = 1$, và ở đó $U_\mathrm{eff}'' = 3/r^4 - 4/r^5 = -1$. Vậy $\lambda = 1$: khoảng cách giảm $e$ lần trong mỗi đơn vị thời gian, trong khi vật đi vòng được một radian. Quỹ đạo quấn quanh đường tròn $r = 1$ hết vòng này đến vòng khác và đến ngày càng gần nó, nhưng không bao giờ chạm tới.
:::

::: answer exr:orb-yukawa
(b) Bền khi $r_0/a < \tfrac12(1 + \sqrt5)$.
:::

::: solution exr:orb-yukawa
(a) $U' = \kappa e^{-r/a}(1/r^2 + 1/(ar)) > 0$ ở mọi $r$, nên @eq:orb-circle cho mômen động lượng $\ell^2 = \mu r_0^3U'(r_0)$ của một đường tròn ở mọi $r_0$. (b) $rU''/U' = \mathrm{d}\ln U'/\mathrm{d}\ln r$. Với $x = r/a$, $\ln U' = -x - 2\ln r + \ln(1 + x) + \text{constant}$, nên $rU''/U' = -x - 2 + x/(1 + x) = -x - (2 + x)/(1 + x)$. Đường tròn bền khi @eq:orb-ratio dương: $3 - x - (2 + x)/(1 + x) > 0$. Nhân với $1 + x$: $1 + x - x^2 > 0$, nên $x < \tfrac12(1 + \sqrt5) = 1{,}618$. (c) Tại chỗ, lực giảm theo $r^n$ với $n = rU''/U'$, và ở $x$ lớn số mũ này vào khoảng $-x - 1$, thấp hơn $-3$ rất nhiều. Theo @eq:orb-power-ratio, một đường tròn cần $n > -3$: rào thế $\ell^2/(2\mu r^2)$ phải giảm nhanh hơn lực kéo.
:::

::: answer exr:orb-hooke
(b) $A = \mu E/\ell^2$ và $B^2 = A^2 - \mu k/\ell^2$.
:::

::: solution exr:orb-hooke
(a) $U = k/(2u^2)$, nên @eq:orb-energy-u là $u'^2 + u^2 = (2\mu/\ell^2)(E - k/(2u^2))$. Với $w' = 2uu'$, nhân với $4u^2 = 4w$: $w'^2 = 4w(2\mu E/\ell^2 - w) - 4\mu k/\ell^2$. (b) Với $w = A + B\cos 2(\phi - \varpi)$, $w'^2 = 4B^2\sin^2 2(\phi - \varpi) = 4(B^2 - (w - A)^2) = 4(-w^2 + 2Aw + B^2 - A^2)$. So sánh các số hạng: $2A = 2\mu E/\ell^2$ và $B^2 - A^2 = -\mu k/\ell^2$. (c) Trên elip, với $\omega^2 = k/\mu$, $\ell = \mu\omega XY$ và $E = \tfrac12 k(X^2 + Y^2)$. Khi đó $A = \tfrac12 k(X^2 + Y^2)/(\mu\omega^2X^2Y^2) = (X^2 + Y^2)/(2X^2Y^2) = \tfrac12(1/X^2 + 1/Y^2)$.
:::

::: answer exr:orb-circle
(b) $U = -2\ell^2a^2/(\mu r^4)$ và $E = 0$. (c) Tốc độ không có giới hạn.
:::

::: solution exr:orb-circle
(a) $u = 1/(2a\cos\phi)$. Khi đó $u'' = (\sin^2\phi + 1)/(2a\cos^3\phi)$, và $u'' + u = 1/(a\cos^3\phi) = 8a^2u^3$. Vậy $\mathrm{d}U/\mathrm{d}u = -8\ell^2a^2u^3/\mu$, và $U = -2\ell^2a^2u^4/\mu = -2\ell^2a^2/(\mu r^4)$. Lực là $-\mathrm{d}U/\mathrm{d}r = -8\ell^2a^2/(\mu r^5)$. (b) Với $u' = \sin\phi/(2a\cos^2\phi)$, $u'^2 + u^2 = 1/(4a^2\cos^4\phi) = 4a^2u^4$. Khi đó @eq:orb-energy-u trở thành $4a^2u^4 = (2\mu/\ell^2)E + 4a^2u^4$, nên $E = 0$. (c) Với $E = 0$, $\tfrac12\mu v^2 = -U = 2\ell^2a^2/(\mu r^4)$, tăng không giới hạn khi $r \to 0$. Vật đi qua $O$ với tốc độ không có giới hạn, nên không vật thật nào có thể đi theo quỹ đạo này: gần $O$ định luật lực phải sai.
:::

::: answer exr:orb-capture
(b) $r_\mathrm{min} = \sqrt{b^2 - C/(\mu v_0^2)}$. (d) Diện tích $\pi C/(\mu v_0^2)$.
:::

::: hint exr:orb-capture
Ở đây $\mathrm{d}U/\mathrm{d}u = -Cu$. Trong (b), đặt $\gamma^2 = 1 - \mu C/\ell^2$; nghiệm bắt đầu từ rất xa là $u = A\sin\gamma\phi$. Tìm khoảng cách nhỏ nhất từ @eq:orb-energy-u với $u' = 0$, $E = \tfrac12\mu v_0^2$ và $\ell = \mu v_0b$. Trong (c), $\gamma^2 < 0$ và $u$ là một hàm $\sinh$, tăng không giới hạn. Trường hợp biên $\ell^2 = \mu C$ cho $u = A\phi$, cũng là một đường xoắn ốc.
:::

::: answer exr:orb-120
(a) $n = -3/4$. (b) Sau hai vòng, với ba điểm gần. (c) Không.
:::

::: solution exr:orb-120
(a) @eq:orb-psi-circle: $\sqrt{n + 3} = 180/120 = 3/2$, nên $n = -3/4$. (b) Từ một điểm gần đến điểm gần tiếp theo, quỹ đạo quay $240^\circ$. Sau ba điểm gần nó đã quay $720^\circ$ và khép kín, sau hai vòng. Quỹ đạo là một đường vòng có ba thùy, vẽ hai lần quanh tâm. (c) Nó chỉ khép kín nếu $\psi/360^\circ$ là một phân số của các số nguyên. Góc này phụ thuộc vào kích thước quỹ đạo, $120^\circ$ gần đường tròn và $117{,}0^\circ$ với quỹ đạo này, nên phần lớn các quỹ đạo không khép kín. Định lí Bertrand nói rằng chỉ $n = 1$ và $n = -2$ làm mọi quỹ đạo liên kết khép kín.
:::

::: answer exr:orb-extra-circle
(c) $n = -2 - 6\delta$.
:::

::: solution exr:orb-extra-circle
(a) $U' = \kappa/r^2 + 3\beta/r^4$ và $U'' = -2\kappa/r^3 - 12\beta/r^5$. Tại $r_0$, $r_0U''/U' = -(2 + 12\delta)/(1 + 3\delta) \approx -2 - 6\delta$, nên @eq:orb-ratio cho $1 - 6\delta$. (b) $\psi = \pi\dot\phi/\omega_r = \pi/\sqrt{1 - 6\delta} \approx \pi(1 + 3\delta)$. Trong mỗi vòng quỹ đạo có hai cung như vậy, nên điểm gần dịch đi $2\psi - 2\pi = 6\pi\delta = 6\pi\beta/(\kappa r_0^2)$. (c) $|F| = U'$, nên $n = r_0U''/U' = -2 - 6\delta$, và @eq:orb-psi-circle cho $\pi/\sqrt{1 - 6\delta}$, giống như (b).
:::

::: answer exr:orb-exact-turn
(c) $2\pi\gamma/(\kappa p)$, tiến lên.
:::

::: solution exr:orb-exact-turn
(a) $\mathrm{d}U/\mathrm{d}u = -\kappa - 2\gamma u$, nên @eq:orb-binet cho $u'' + u = \mu\kappa/\ell^2 + (2\mu\gamma/\ell^2)u$, tức là $u'' + \nu^2u = 1/p$. (b) $u = (1 + e\cos\nu(\phi - \varpi))/(p\nu^2)$. Đây là elip @eq:orb-kepler với $p\nu^2$ thay cho $p$ và $\nu\phi$ thay cho $\phi$. Vậy $u$ lại lớn nhất khi $\nu\phi$ tăng thêm $2\pi$, tức sau góc $2\pi/\nu$, và điểm gần dịch đi $2\pi/\nu - 2\pi$ trong mỗi vòng quỹ đạo, với mọi $\gamma$ có $\nu^2 > 0$. (c) $\nu \approx 1 - \mu\gamma/\ell^2$, nên sự quay là $2\pi\mu\gamma/\ell^2 = 2\pi\gamma/(\kappa p)$. Với $\gamma > 0$, $\nu < 1$, và điểm gần tiến lên.
:::

::: answer exr:orb-ring
(c) 7,7 giây cung mỗi thế kỉ.
:::

::: solution exr:orb-ring
(a) Ở đây $U = -\kappa/r - cr^2$ với $\kappa = GM_\odot\mu$ và $c = Gm_\mathrm{p}\mu/(4a_\mathrm{p}^3)$. Khi đó $U' = \kappa/r^2 - 2cr$, $U'' = -2\kappa/r^3 - 2c$, và tại $r = a$, $aU''/U' = -(2 + 2\varepsilon)/(1 - 2\varepsilon) \approx -2 - 6\varepsilon$ với $\varepsilon = ca^3/\kappa = (m_\mathrm{p}/4M_\odot)(a/a_\mathrm{p})^3$. Vậy @eq:orb-ratio cho $1 - 6\varepsilon$. (b) $\psi \approx \pi(1 + 3\varepsilon)$, và sự quay trong mỗi vòng quỹ đạo là $2\psi - 2\pi = 6\pi\varepsilon = (3\pi/2)(m_\mathrm{p}/M_\odot)(a/a_\mathrm{p})^3$. (c) $(3\pi/2)(1/3497{,}9)(0{,}387/9{,}537)^3 = \qty{9.0e-8}{rad}$ trong mỗi vòng quỹ đạo; nhân với 415,2 vòng quỹ đạo, được 7,7 giây cung mỗi thế kỉ, nhiều hơn con số 7,30 của Clemence sáu phần trăm.
:::

::: answer exr:orb-gr-planets
(a) 8,62 giây cung mỗi thế kỉ. (c) 4,98.
:::

::: solution exr:orb-gr-planets
(a) $\Delta\varpi = 6\pi GM_\odot/(c^2a(1 - e^2)) = \qty{2.57e-7}{rad}$, tức 0,0531 giây cung, trong mỗi vòng quỹ đạo. Một thế kỉ có $36525/224{,}70 = 162{,}55$ vòng quỹ đạo, nên sự quay là 8,62 giây cung mỗi thế kỉ. (b) Sự quay trong mỗi vòng quỹ đạo tỉ lệ với $1/a$, và theo định luật thứ ba của Kepler, số vòng quỹ đạo trong một thế kỉ tỉ lệ với $a^{-3/2}$. (c) $(0{,}72334/0{,}38710)^{5/2}(1 - 0{,}00678^2)/(1 - 0{,}20564^2) = 4{,}98$, và $42{,}98/8{,}62 = 4{,}99$.
:::

::: answer exr:orb-moon
(b) \qty{1.51}{\degree}. (c) \qty{3.07}{\degree} trong mỗi tháng, và một vòng trọn trong 8,85 năm.
:::

::: hint exr:orb-moon
Trong (a), định luật thứ ba của Kepler cho $GM_\odot = (2\pi/T_\mathrm{y})^2(\qty{1}{au})^3$ và $GM_\mathrm{E} = (2\pi/T_\mathrm{m})^2a_\mathrm{m}^3$. Trong (c), Mặt Trăng đi vòng $360^\circ$ trong tháng thiên văn, nên trong một tháng cận điểm nó đi vòng $360^\circ \times 27{,}554550/27{,}321662$. Trong (d), so sánh độ lớn của $T_\mathrm{m}/T_\mathrm{y}$ với độ lớn của các số nhỏ ở các hành tinh. Số hạng tiếp theo của Clairaut, ở lũy thừa tiếp theo của $T_\mathrm{m}/T_\mathrm{y}$, lớn gần bằng số hạng đầu.
:::

::: answer exr:orb-mercury-data
(a) 5557,154, nhỏ hơn tổng in trong bảng 0,026. (b) 0,94. (c) 0,50 và 0,45 lần độ bất định. (d) 2,8 giây cung mỗi thế kỉ, ba lần độ bất định.
:::

::: solution exr:orb-mercury-data
(a) Các hành tinh cho 531,499, Mặt Trời 0,010 và tuế sai chung 5025,645, nên tổng là 5557,154. Con số in trong bảng 5557,18 lớn hơn 0,026, nhỏ hơn rất nhiều so với độ bất định 0,85 của nó. (b) $\sqrt{0{,}41^2 + 0{,}85^2} = 0{,}94$. (c) Phần còn lại là $5599{,}74 - 5557{,}18 = 42{,}56$. Nó thấp hơn giá trị tương đối tính của Clemence $(43{,}03 - 42{,}56)/0{,}94 = 0{,}50$ lần độ bất định, và thấp hơn giá trị của Nobili và Will $(42{,}98 - 42{,}56)/0{,}94 = 0{,}45$ lần. Cả hai đều khớp. (d) Phần của Sao Kim tỉ lệ với khối lượng của nó, nên nó tăng thêm 2,78, và phần còn lại giảm đúng chừng đó, ba lần độ bất định. Clemence cần khối lượng Sao Kim chính xác đến vài phần nghìn.
:::
