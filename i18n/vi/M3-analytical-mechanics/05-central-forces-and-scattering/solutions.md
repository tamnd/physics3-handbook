---
title: Lời giải
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/solutions.md
source_hash: "7b391064"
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

::: answer chk:orb-scattering
1. Tốc độ có mặt trong căn thức, $v_\infty\sqrt{1 - b^2/r^2 - U/E}$, và trong $\ell/\mu = v_\infty b$, nên nó triệt tiêu. Phần còn lại so sánh thế năng với năng lượng ở xa, $U/E$.
2. $b = a\cos(\Theta/2) = (\qty{2.0}{cm})\cos 30^\circ = \qty{1.73}{cm}$.
3. $\tan(\Theta/2) = d/(2b) = 30{,}15/120$, nên $\Theta = 28{,}2^\circ$. Khi đó $r_\mathrm{min} = (\qty{15.07}{fm})(1 + 1/\sin 14{,}10^\circ) = \qty{76.9}{fm}$.
4. Hạt alpha. Điện tích của nó gấp đôi điện tích proton, nên $k$ lớn gấp đôi. Nó cũng nặng hơn, nên phần năng lượng của nó nằm trong chuyển động tương đối nhỏ hơn một chút. $d$ của nó lớn hơn theo hệ số $2 \times 200{,}97/197{,}97 = 2{,}03$.
:::

::: answer chk:orb-cross-section
1. Mọi hạt có $b < a\cos(\Theta_0/2)$ đều bị lệch quá $\Theta_0$, nên $\sigma = \pi a^2\cos^2(\Theta_0/2)$. Với $\Theta_0 = 0$, mọi hạt đập vào quả cầu đều được tính, và $\sigma = \pi a^2$.
2. Giảm $E$ một nửa làm $d$ tăng gấp đôi, nên tiết diện tán xạ tăng theo hệ số 4. Bạc cho $(47/79)^2 = 0{,}354$ lần giá trị của vàng. (Nếu dùng năng lượng của chuyển động tương đối, nhỏ hơn một chút với bạc, thì được 0,366.)
3. $\sin^4 75^\circ/\sin^4 15^\circ = 194$.
4. Một hạt alpha bị lệch $1^\circ$ đã đi qua ở $b = \qty{1700}{fm}$, bằng một phần sáu bán kính chắn, và một hạt bị lệch $0{,}1^\circ$ đi qua gần bán kính đó. Một hạt alpha bị lệch $90^\circ$ đi qua ở \qty{15}{fm}, sâu bên trong mọi electron.
:::

::: answer chk:orb-gm1913
1. Công thức xác định số đếm thay đổi thế nào theo góc. Cường độ nguồn, bề dày lá và kích thước màn huỳnh quang nhân mọi số đếm với cùng một thừa số, nên chúng tạo thành hệ số tỉ lệ tự do duy nhất.
2. $33{,}1 \times 15 = 497$ chớp sáng, nên độ bất định do ngẫu nhiên là $1/\sqrt{497} = 4{,}5$ phần trăm.
3. $(47/79)^2\sqrt{196{,}97/107{,}87} = 0{,}354 \times 1{,}351 = 0{,}478$.
:::

::: answer chk:orb-lab-frame
1. Theo @eq:orb-cm-energy, $E = 0{,}9801 \times \qty{7.7}{MeV} = \qty{7.547}{MeV}$ nằm trong chuyển động tương đối, và \qty{0.153}{MeV} ở lại với khối tâm.
2. Với $m_1 = m_2$, $\tan\theta_1 = \sin\Theta/(1 + \cos\Theta) = \tan(\Theta/2)$.
3. Proton tới đơteron có $m_1 < m_2$, nên không có góc lớn nhất: proton có thể bật thẳng trở lại. Đơteron tới proton có $\sin\theta_\mathrm{max} = 1{,}0073/2{,}0136 = 0{,}500$, nên $\theta_\mathrm{max} = 30{,}0^\circ$.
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
(a) Gần $r_0$, mẫu số của tích phân thời gian là $\sqrt{|U_\mathrm{eff}''|/\mu}\;|r - r_0|$, nên $t = \sqrt{\mu/|U_\mathrm{eff}''|}\int\mathrm{d}r/|r - r_0|$. Đó là một hàm logarit của $|r - r_0|$, không có giới hạn khi $r \to r_0$. (b) Từ @eq:orb-radial-energy, $\dot r = -\lambda\,(r - r_0)$ với một vật đi vào từ bên ngoài, nên $r - r_0$ giảm theo $e^{-\lambda t}$, với $\lambda = \sqrt{|U_\mathrm{eff}''(r_0)|/\mu}$. (c) $U_\mathrm{eff}' = -1/r^3 + 1/r^4$ bằng không tại $r_0 = 1$, và ở đó $U_\mathrm{eff}'' = 3/r^4 - 4/r^5 = -1$. Vậy $\lambda = 1$: khoảng cách giảm $e$ lần trong mỗi đơn vị thời gian, trong khi vật đi vòng được một radian. Quỹ đạo quấn quanh đường tròn $r = 1$ hết vòng này đến vòng khác và đến ngày càng gần nó, nhưng không bao giờ chạm tới.
:::

::: answer exr:orb-yukawa
(b) Bền khi $r_0/a < \tfrac12(1 + \sqrt5)$.
:::

::: solution exr:orb-yukawa
(a) $U' = \kappa e^{-r/a}(1/r^2 + 1/(ar)) > 0$ ở mọi $r$, nên @eq:orb-circle cho mômen động lượng $\ell^2 = \mu r_0^3U'(r_0)$ của một đường tròn ở mọi $r_0$. (b) $rU''/U' = \mathrm{d}\ln U'/\mathrm{d}\ln r$. Với $x = r/a$, $\ln U' = -x - 2\ln r + \ln(1 + x) + \text{hằng số}$, nên $rU''/U' = -x - 2 + x/(1 + x) = -x - (2 + x)/(1 + x)$. Đường tròn bền khi @eq:orb-ratio dương: $3 - x - (2 + x)/(1 + x) > 0$. Nhân với $1 + x$: $1 + x - x^2 > 0$, nên $x < \tfrac12(1 + \sqrt5) = 1{,}618$. (c) Tại chỗ, lực giảm theo $r^n$ với $n = rU''/U'$, và ở $x$ lớn số mũ này vào khoảng $-x - 1$, thấp hơn $-3$ rất nhiều. Theo @eq:orb-power-ratio, một đường tròn cần $n > -3$: rào thế $\ell^2/(2\mu r^2)$ phải giảm nhanh hơn lực kéo.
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

::: answer exr:orb-coulomb-integral
(a) $A = \sqrt{1 + d^2/(4b^2)}$.
:::

::: solution exr:orb-coulomb-integral
(a) $b^2(u + d/(2b^2))^2 = b^2u^2 + du + d^2/(4b^2)$, nên $1 - du - b^2u^2 = 1 + d^2/(4b^2) - w^2$, và $A^2 = 1 + d^2/(4b^2)$. (b) Với $\mathrm{d}w = b\,\mathrm{d}u$, tích phân là $\int\mathrm{d}w/\sqrt{A^2 - w^2}$, từ $w_0 = d/(2b)$ tại $u = 0$ đến $w = A$ tại điểm quay lui. Vậy $\phi_0 = \arcsin 1 - \arcsin(w_0/A) = \pi/2 - \arcsin(d/(2bA))$. (c) $\Theta = \pi - 2\phi_0 = 2\arcsin(w_0/A)$, nên $\sin(\Theta/2) = w_0/A$ và $\cos(\Theta/2) = \sqrt{A^2 - w_0^2}/A = 1/A$. Tỉ số của chúng là $\tan(\Theta/2) = w_0 = d/(2b)$.
:::

::: answer exr:orb-hyperbola
(c) Tâm nằm ở tiêu điểm phía ngoài nhánh hypebol, phía mà đường đi cong ra xa. (d) $e = \sqrt2 = 1{,}414$.
:::

::: solution exr:orb-hyperbola
(a) $\mu k/\ell^2 = \mu k/(\mu v_\infty b)^2 = k/(2Eb^2) = d/(2b^2)$. (b) Phương trình tuyến tính với vế phải là hằng số, nên $u = -d/(2b^2) + C\cos(\phi - \phi_\mathrm{m})$; viết $C = (d/2b^2)\,e$. Tích phân đầu @eq:orb-energy-u là $u'^2 + u^2 = 1/b^2 - (d/b^2)\,u$. Thế điểm gần vào, nơi $u' = 0$ và $u = (d/2b^2)(e - 1)$: khi đó $(d^2/4b^4)\left((e - 1)^2 + 2(e - 1)\right) = 1/b^2$, nên $e^2 - 1 = 4b^2/d^2$. (c) Ở rất xa $u = 0$, tại $\cos(\phi - \phi_\mathrm{m}) = 1/e$. Vậy hai hướng ở xa nằm ở $\pm\phi_0$ so với điểm gần, với $\cos\phi_0 = 1/e$. Khi đó $\Theta = \pi - 2\phi_0$ cho $\sin(\Theta/2) = \cos\phi_0 = 1/e$. Với $e > 1$ quỹ đạo là một hypebol. Đường đi cong ra xa tâm, nên tâm nằm ở tiêu điểm bên ngoài nhánh. (d) $\Theta = 90^\circ$ cho $e = 1/\sin 45^\circ = \sqrt2$.
:::

::: answer exr:orb-inverse-cube
(b) $\Theta \to \pi$ khi $b \to 0$, và $\Theta \approx \pi C/(2Eb^2)$ khi $b$ lớn.
:::

::: solution exr:orb-inverse-cube
(a) $1 - b^2/r^2 - C/(Er^2) = 1 - B^2/r^2$, với $B^2 = b^2 + C/E$. Điểm quay lui là $r_\mathrm{min} = B$, và với $x = B/r$ tích phân là $\phi_0 = (b/B)\int_0^1\mathrm{d}x/\sqrt{1 - x^2} = (b/B)(\pi/2)$. Vậy $\Theta = \pi(1 - b/B)$. (b) Khi $b \to 0$, $b/B \to 0$ và vật bật thẳng trở lại. Khi $b^2 \gg C/E$, $b/B \approx 1 - C/(2Eb^2)$, nên $\Theta \approx \pi C/(2Eb^2)$. (c) Ở các góc nhỏ $b^2 \approx \pi C/(2E\Theta)$. Vì $b\,|\mathrm{d}b| = \tfrac12|\mathrm{d}(b^2)|$, @eq:orb-dsigma cho $\mathrm{d}\sigma/\mathrm{d}\Omega = |\mathrm{d}(b^2)/\mathrm{d}\Theta|/(2\sin\Theta) = \pi C/(4E\Theta^2\sin\Theta)$. Các góc nhỏ đến từ các tham số va chạm lớn. Một lực giảm nhanh hơn làm một vật ở xa lệch ít hơn, nên một góc nhỏ cho trước cần một $b$ nhỏ hơn và một vành nhỏ hơn của chùm.
:::

::: answer exr:orb-well
(c) $31{,}0^\circ$ khi $b = a/2$, và nhiều nhất $120^\circ$.
:::

::: solution exr:orb-well
(a) Ở bề mặt, lực hướng dọc theo bán kính, nên $\ell = \mu vr\sin(\text{góc so với bán kính})$ như nhau ngay bên ngoài và ngay bên trong. Với $r = a$ ở cả hai phía, $v\sin\alpha = v'\sin\beta$. Năng lượng cho $\tfrac12\mu v'^2 = E + U_0$, nên $v'/v = \sqrt{1 + U_0/E} = n$. (b) Đường tới đi qua tâm ở khoảng cách $b$, và nó gặp quả cầu theo góc $\alpha$ so với bán kính, nên $b = a\sin\alpha$. Ở chỗ đi vào, hướng quay về phía tâm một góc $\alpha - \beta$. Bên trong, đường đi là thẳng, và nó đi ra theo góc $\beta$ so với bán kính kia. Vậy ở chỗ đi ra nó lại quay một góc $\alpha - \beta$, theo cùng chiều. (c) $n = 2$. Khi $b = a/2$, $\alpha = 30^\circ$ và $\sin\beta = 1/4$, $\beta = 14{,}48^\circ$, nên $\Theta = 31{,}0^\circ$. Góc tăng theo $b$. Khi $b \to a$, $\alpha = 90^\circ$ và $\beta = 30^\circ$, nên $\Theta = 120^\circ$. (d) Một hạt có $b > a$ trượt qua quả cầu và hoàn toàn không bị lệch. Vậy các hạt sượt qua quả cầu cho góc lớn nhất, và tiết diện tán xạ bằng không ở ngoài góc đó.
:::

::: answer exr:orb-sigma-integral
(b) $\pi a^2\cos^2(\Theta_0/2)$.
:::

::: solution exr:orb-sigma-integral
(a) $\mathrm{d}\Omega = 2\pi\sin\Theta\,\mathrm{d}\Theta = 8\pi x\,\mathrm{d}x$, vì $\mathrm{d}x = \tfrac12\cos(\Theta/2)\,\mathrm{d}\Theta$. Vậy $\sigma = (d/4)^2\int_{x_0}^1 8\pi\,\mathrm{d}x/x^3 = 4\pi(d/4)^2(1/x_0^2 - 1) = \pi(d/2)^2\cos^2(\Theta_0/2)/\sin^2(\Theta_0/2)$, chính là @eq:orb-sigma-beyond. (b) $\sigma = (a^2/4)\int_{\Theta_0}^\pi 2\pi\sin\Theta\,\mathrm{d}\Theta = (\pi a^2/2)(1 + \cos\Theta_0) = \pi a^2\cos^2(\Theta_0/2)$.
:::

::: answer exr:orb-silver-bound
(a) \qty{7.415}{MeV} và \qty{18.25}{fm}. (b) \qty{18.6}{fm}. (c) Bạc có bán kính gần \qty{5.7}{fm}, bằng một phần ba cận trên của nó. Vàng có \qty{7.0}{fm}, chưa tới một phần tư cận trên \qty{30.7}{fm} của nó.
:::

::: solution exr:orb-silver-bound
(a) $E = (107{,}87/111{,}87)(\qty{7.69}{MeV}) = \qty{7.415}{MeV}$, và $d = 2 \times 47 \times \qty{1.440}{MeV.fm}/\qty{7.415}{MeV} = \qty{18.25}{fm}$. (b) $r_\mathrm{min} = (\qty{9.13}{fm})(1 + 1/\sin 75^\circ) = \qty{18.6}{fm}$. (c) $(\qty{1.2}{fm})(108)^{1/3} = \qty{5.7}{fm}$ và $(\qty{1.2}{fm})(197)^{1/3} = \qty{7.0}{fm}$. Điện tích nhỏ hơn của bạc cho phép các hạt alpha đến gần hơn, nên cận trên của nó gần kích thước thật hơn.
:::

::: answer exr:orb-gm-series2
(a) $A = 0{,}0124 \pm 0{,}0005$ theo đơn vị của loạt đo. (b) $+12$, $-2$, $+13$, $-7$, $-10$ và $-3$ phần trăm, với $s = 0{,}096$. (c) Không.
:::

::: solution exr:orb-gm-series2
(a) $1/\sin^4(\Theta/2)$ bằng 222,9; 690,3; 3445; 17331; 54652 và 276237. Trung bình của $\ln(N\sin^4(\Theta/2))$ cho $A = 0{,}01241$. (b) Các phần dư là $+12{,}1$, $-1{,}9$, $+12{,}8$, $-7{,}0$, $-10{,}5$ và $-3{,}1$ phần trăm, từ $30^\circ$ xuống $5^\circ$, và $s = 0{,}096$. Vậy sai số chuẩn của $A$ là $0{,}096/\sqrt6 = 4$ phần trăm. (c) Các phần dư tản 10 phần trăm và không tăng dần: nếu có gì thì ba góc nhỏ nhất nằm hơi thấp hơn đường cong. Với một chùm hẹp, dạng của công thức đúng tới $5^\circ$. Vậy sự tăng của loạt thứ nhất dưới $45^\circ$ đến từ chùm rộng hơn của nó, không phải từ định luật.
:::

::: answer exr:orb-recoil
(b) \qty{7.10}{MeV} khi bật lại từ vàng và \qty{4.24}{MeV} khi bật lại từ nhôm.
:::

::: solution exr:orb-recoil
(a) Theo phương dọc chùm và phương ngang chùm, bia bay đi với vận tốc $(m_1/M)\,v\,(1 - \cos\Theta, -\sin\Theta)$. Hướng của nó tạo góc $\theta_2$ với $\tan\theta_2 = \sin\Theta/(1 - \cos\Theta) = \cot(\Theta/2)$, nên $\theta_2 = 90^\circ - \Theta/2$. Tốc độ của nó là $(m_1/M)\,v\sqrt{2 - 2\cos\Theta} = (2m_1/M)\,v\sin(\Theta/2)$, nên $K_2 = \tfrac12 m_2(4m_1^2/M^2)v^2\sin^2(\Theta/2) = (4m_1m_2/M^2)\sin^2(\Theta/2)\,K$. (b) Với vàng, phần năng lượng ở $180^\circ$ là $4(4{,}0026)(196{,}97)/(200{,}97)^2 = 0{,}0781$, nên hạt alpha giữ lại $\qty{7.7}{MeV} \times 0{,}922 = \qty{7.10}{MeV}$. Với nhôm, phần đó là $4(4{,}0026)(26{,}98)/(30{,}98)^2 = 0{,}450$, nên hạt alpha giữ lại \qty{4.24}{MeV}. (c) Một hạt alpha chậm hơn cho chớp sáng mờ hơn. Ở các góc lớn, các hạt alpha từ một lá nhẹ đã mất nhiều năng lượng hơn hẳn.
:::

::: answer exr:orb-lab-cross-section
(c) 1,036 ở $30^\circ$, 1,001 ở $90^\circ$ và 0,965 ở $150^\circ$. (d) Chúng khớp nhau đến 0,1 phần trăm ở cả ba góc.
:::

::: hint exr:orb-lab-cross-section
(a) Trong hệ quy chiếu khối tâm, hạt của chùm chuyển động với tốc độ $v' = (m_2/M)\,v$, và khối tâm với tốc độ $\gamma v'$. Vậy $\cos\theta_1 = (\gamma + \cos\Theta)/\sqrt{1 + 2\gamma\cos\Theta + \gamma^2}$. Một phép quay quanh chùm là như nhau trong cả hai hệ, nên $\mathrm{d}\Omega/\mathrm{d}\Omega_1 = \mathrm{d}(\cos\Theta)/\mathrm{d}(\cos\theta_1)$: hãy lấy đạo hàm. (c) Với $\gamma = 0{,}0203$, thừa số này gần bằng $1 + 2\gamma\cos\Theta$. (d) Tìm $\Theta$ từ $\theta_1$ bằng $\Theta = \theta_1 + \arcsin(\gamma\sin\theta_1)$. Thừa số của (c), sự thay đổi từ $\Theta$ sang $\theta_1$ trong $1/\sin^4$, và sự thay đổi từ $E$ sang $K$ trong $d$ triệt tiêu nhau ở bậc nhất theo $\gamma$.
:::
