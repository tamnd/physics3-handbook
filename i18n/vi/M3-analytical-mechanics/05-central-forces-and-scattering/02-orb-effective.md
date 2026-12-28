---
title: Thế năng hiệu dụng
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/02-orb-effective.md
source_hash: "679a2ac0"
translator: agent:m1ch12
reviewed_by: ""
---

Vật khối lượng $\mu$ chuyển động trong một mặt phẳng, với hai hằng số $\ell$ và $E$. Mục này dùng chúng để biến chuyển động trong mặt phẳng thành chuyển động dọc theo một tọa độ duy nhất $r$. Kết quả là thế năng hiệu dụng của M1 (@eq:effective-potential), giờ cho mọi lực xuyên tâm, với thời gian và góc viết dưới dạng tích phân.

## Phương trình theo phương bán kính

Phương trình Lagrange cho $r$, từ @eq:orb-polar-lagrangian, là

$$ \mu\ddot r = \mu r\dot\phi^2 - U'(r) . $$ {#eq:orb-radial}

Số hạng đầu ở vế phải là số hạng hướng tâm của tọa độ cực. Thế $\dot\phi = \ell/(\mu r^2)$ từ @eq:orb-ell vào nó. Khi đó $\mu r\dot\phi^2 = \ell^2/(\mu r^3)$, và

$$ \mu\ddot r = -\frac{\mathrm{d}}{\mathrm{d}r}\left(U(r) + \frac{\ell^2}{2\mu r^2}\right) = -U_\mathrm{eff}'(r) , \qquad U_\mathrm{eff}(r) = U(r) + \frac{\ell^2}{2\mu r^2} . $$ {#eq:orb-ueff}

Ở đây [[effective-potential]] $U_\mathrm{eff}$ là thế năng thật cộng với một rào thế $\ell^2/(2\mu r^2)$ tăng nhanh khi tới gần tâm. Rào thế là động năng của chuyển động quanh tâm, $\tfrac12\mu r^2\dot\phi^2$, viết theo hằng số $\ell$. Hãy thế $\ell$ vào phương trình chuyển động, không bao giờ thế vào $\mathcal{L}$: nếu thế vào $\mathcal{L}$, rào thế sẽ mang dấu sai, như @exr:noe-wrong-sign đã cho thấy với viên bi trong cái bát.

Năng lượng @eq:orb-energy có cùng dạng:

$$ E = \tfrac12\mu\dot r^2 + U_\mathrm{eff}(r) . $$ {#eq:orb-radial-energy}

Đây là năng lượng của một hạt khối lượng $\mu$ trên một đường thẳng, trong thế năng $U_\mathrm{eff}$. Mọi công cụ của giản đồ năng lượng của M1 đều áp dụng được. Vật chỉ có thể ở nơi $U_\mathrm{eff}(r) \le E$. Nó quay lui theo $r$ ở chỗ $U_\mathrm{eff}(r) = E$, tại một [[turning-point]]. Một quỹ đạo liên kết dao động giữa một điểm gần $r_1$ và một điểm xa $r_2$ (@fig:orb-ueff a). Hai điểm đó là các điểm cận viễn của quỹ đạo. Tại mỗi điểm $\dot r = 0$, nên vận tốc vuông góc với bán kính.

::: figure fig:orb-ueff {fig=m3-05-ueff interactive=orb-effective width=1}
Các thế năng hiệu dụng, trong hệ đơn vị có $\mu = 1$. (a) Với $U = -\kappa/r$, $\kappa = 1$, và ba giá trị của $\ell$. Mức $E = -0{,}42$ cắt đường cong $\ell = 1$ tại các điểm quay lui $r_1 = 0{,}714$ và $r_2 = 1{,}667$. (b) Với $U = \tfrac12 kr^2$, $k = 1$ và $\ell = 1$: thế năng (nét đứt), rào thế (chấm chấm) và tổng của chúng. Mức $E = 1{,}5$ cắt tổng đó tại $0{,}618$ và $1{,}618$.
:::

Với lực kéo của hấp dẫn, $U = -\kappa/r$, rào thế thắng ở gần tâm và $U$ thắng ở xa. Đường cong có một cực tiểu, và mỗi $E$ nằm giữa cực tiểu đó và không cho một quỹ đạo liên kết giữa hai điểm cận viễn. Với lò xo, $U = \tfrac12 kr^2$, đường cong đi lên ở cả hai đầu, nên mọi quỹ đạo đều liên kết.

Trong phiên bản chuyển động của @fig:orb-ueff, bạn chọn $\ell$ và $E$ cho lực kéo $U = -1/r$, trong hệ đơn vị với $\mu = \kappa = 1$. Đường mức cắt đường cong tại các điểm quay lui, và quỹ đạo bên cạnh dao động giữa chúng. Với $\ell = 1$ và $E = -0{,}42$, chúng là $0{,}714$ và $1{,}667$, như trong (a). Hạ $E$ xuống cực tiểu $-1/(2\ell^2)$ thì quỹ đạo thành một đường tròn. Nâng $E$ lên không hoặc cao hơn thì điểm xa biến mất: quỹ đạo mở ra.

::: example ex:orb-puck (Đĩa trượt trên lò xo)
*Bài toán.* Đĩa trượt của @ex:noe-puck, khối lượng \qty{0.10}{kg}, được buộc vào một cái chốt bằng một lò xo có $k = \qty{4.0}{N/m}$ và có chiều dài bằng không khi chùng, sao cho $U = \tfrac12 kr^2$. Nó bắt đầu ở $(\qty{0.20}{m}, 0)$ với vận tốc $(\qty{0.30}{m/s}, \qty{0.60}{m/s})$. Tìm khoảng cách gần nhất và xa nhất của nó tới chốt.

*Lời giải.* Chốt cố định, nên $\mu = m$. Các hằng số là

$$ \ell = m(xv_y - yv_x) = (\qty{0.10}{kg})(\qty{0.20}{m})(\qty{0.60}{m/s}) = \qty{0.012}{kg.m^2/s} , $$

$$ E = \tfrac12 mv^2 + \tfrac12 kr^2 = \qty{0.0225}{J} + \qty{0.0800}{J} = \qty{0.1025}{J} . $$

Tại một điểm cận viễn $E = \ell^2/(2mr^2) + \tfrac12 kr^2$. Nhân với $r^2$: đây là một phương trình bậc hai theo $r^2$,

$$ \tfrac12 k\,r^4 - E\,r^2 + \frac{\ell^2}{2m} = 0 , \qquad r^2 = \frac{E \pm \sqrt{E^2 - k\ell^2/m}}{k} . $$

Với các số liệu này, $r^2 = \qty{0.04285}{m^2}$ hoặc \qty{0.008402}{m^2}, nên $r_2 = \qty{0.2070}{m}$ và $r_1 = \qty{0.0917}{m}$.

*Kiểm tra.* Chương 4 đã tìm quỹ đạo của đĩa trượt này từ ba hằng số của nó: một elip \qty{0.207}{m} nhân \qty{0.092}{m} có tâm ở chốt. Các điểm cận viễn là các đầu mút của hai trục của nó. Diện tích của elip cũng được xác định bởi định luật diện tích. Trong một chu kì $2\pi\sqrt{m/k} = \qty{0.993}{s}$, đường nối quét một diện tích bằng $\ell/(2m)$ nhân với chu kì, \qty{0.0596}{m^2}, và $\pi(\qty{0.2070}{m})(\qty{0.0917}{m}) = \qty{0.0596}{m^2}$.
:::

## Thời gian và góc dưới dạng tích phân

Có thể giải @eq:orb-radial-energy để tìm tốc độ theo phương bán kính, $\dot r = \pm\sqrt{(2/\mu)(E - U_\mathrm{eff})}$. Khi đó thời gian để đi từ $r_a$ đến $r_b$, và góc quay được trong thời gian đó, $\mathrm{d}\phi = (\ell/\mu r^2)\,\mathrm{d}t$, là

$$ t = \int_{r_a}^{r_b}\frac{\mathrm{d}r}{\sqrt{(2/\mu)\,(E - U_\mathrm{eff}(r))}} , \qquad \phi = \int_{r_a}^{r_b}\frac{\ell\,\mathrm{d}r}{\mu r^2\sqrt{(2/\mu)\,(E - U_\mathrm{eff}(r))}} . $$ {#eq:orb-quadrature}

Các tích phân này, gọi là các phép cầu phương, giải được chuyển động với mọi $U(r)$. Thường thì không tính được chúng dưới dạng tường minh, nhưng máy tính tính chúng trong chớp mắt.

Tại một điểm quay lui, căn thức ở mẫu của mỗi tích phân tiến tới không. Tích phân vẫn hữu hạn. Gần một điểm quay lui $r_1$, hiệu $E - U_\mathrm{eff}$ tăng tỉ lệ với $r - r_1$, và $\int\mathrm{d}r/\sqrt{r - r_1}$ hội tụ (math3:N1). Vậy vật tới điểm quay lui của nó sau một thời gian hữu hạn và quay trở lại. Trường hợp tích phân không hội tụ là chủ đề của @exr:orb-creep.

::: example ex:orb-fall (Rơi vào Mặt Trời)
*Bài toán.* Dừng Trái Đất lại trên quỹ đạo của nó và để nó rơi thẳng về phía Mặt Trời từ $r_0 = \qty{1}{au}$. Bỏ qua kích thước của Mặt Trời. Nó mất bao lâu để tới \qty{0.5}{au}, và để tới tâm?

*Lời giải.* Không có chuyển động quanh Mặt Trời, nên $\ell = 0$ và $U_\mathrm{eff} = U = -GM_\odot\mu/r$. Với $E = U(r_0)$, năng lượng cho $\dot r^2 = 2GM_\odot(1/r - 1/r_0)$, trong đó $GM_\odot$ là kí hiệu của $\const{GM_sun}$ và khối lượng Trái Đất được bỏ qua. Vậy

$$ t = \int_r^{r_0}\frac{\mathrm{d}r'}{\sqrt{2GM_\odot(1/r' - 1/r_0)}} = \sqrt{\frac{r_0}{2GM_\odot}}\int_r^{r_0}\sqrt{\frac{r'}{r_0 - r'}}\,\mathrm{d}r' . $$

Đặt $r' = r_0\cos^2\eta$. Khi đó $\mathrm{d}r' = -2r_0\cos\eta\sin\eta\,\mathrm{d}\eta$ và căn thức bằng $\cos\eta/\sin\eta$, nên

$$ t = \sqrt{\frac{r_0^3}{2GM_\odot}}\int_0^\eta 2\cos^2\eta'\,\mathrm{d}\eta' = \sqrt{\frac{r_0^3}{2GM_\odot}}\left(\eta + \tfrac12\sin 2\eta\right) , \qquad \cos^2\eta = \frac{r}{r_0} . $$ {#eq:orb-fall}

Hằng số là $\sqrt{r_0^3/2GM_\odot} = \qty{3.55e6}{s} = \qty{41.1}{d}$. Ở \qty{0.5}{au}, $\eta = \pi/4$, và $t = (\pi/4 + \tfrac12)(\qty{41.1}{d}) = \qty{52.8}{d}$. Ở tâm, $\eta = \pi/2$, và $t = (\pi/2)(\qty{41.1}{d}) = \qty{64.6}{d}$ (@fig:orb-fall).

*Kiểm tra.* Rơi dọc theo một đường thẳng là giới hạn của một elip rất dẹt có Mặt Trời ở một đầu và điểm xa ở $r_0$. Bán trục lớn của nó là $r_0/2$, nên theo định luật ba Kepler, chu kì của nó bằng một năm chia cho $2^{3/2}$, tức \qty{129.1}{d}. Thời gian rơi từ điểm xa tới Mặt Trời bằng một nửa chu kì đó, \qty{64.6}{d}.
:::

::: figure fig:orb-fall {fig=m3-05-fall width=0.65}
Một vật được thả không vận tốc đầu ở cách Mặt Trời \qty{1}{au} rơi thẳng vào, theo @eq:orb-fall. Nó mất \qty{52.8}{d} để rơi nửa quãng đường và \qty{64.6}{d} để tới tâm: nửa quãng sau chỉ mất chưa tới một phần tư thời gian.
:::

## Quỹ đạo tròn và tính bền của chúng

Một quỹ đạo tròn nằm ở đáy hoặc ở đỉnh của $U_\mathrm{eff}$, nơi $U_\mathrm{eff}'(r_0) = 0$. Cùng với @eq:orb-ueff, điều này xác định $\ell$:

$$ U'(r_0) = \frac{\ell^2}{\mu r_0^3} . $$ {#eq:orb-circle}

Vế trái là lực kéo về tâm, và vế phải là $\mu r_0\dot\phi^2$, khối lượng nhân với gia tốc hướng tâm. Vậy một đường tròn cần một lực kéo vào trong, $U' > 0$.

Đường tròn có bền không? Hãy đẩy nhẹ vật theo $r$. Nếu $U_\mathrm{eff}$ có cực tiểu tại $r_0$, vật dao động quanh $r_0$ với tần số góc $\omega_r$, trong đó $\mu\omega_r^2 = U_\mathrm{eff}''(r_0)$, như ở M2. Từ @eq:orb-ueff, $U_\mathrm{eff}'' = U'' + 3\ell^2/(\mu r^4)$, và với @eq:orb-circle số hạng cuối bằng $3U'(r_0)/r_0$. Tốc độ góc quanh đường tròn cho $\dot\phi^2 = U'(r_0)/(\mu r_0)$. Vậy tỉ số của hai tốc độ góc là

$$ \frac{\omega_r^2}{\dot\phi^2} = 3 + \frac{r_0 U''(r_0)}{U'(r_0)} . $$ {#eq:orb-ratio}

Với một lực biến thiên theo lũy thừa của khoảng cách, $F = -kr^n$ với $k > 0$, ta có $U' = kr^n$ và $r_0U''/U' = n$, nên

$$ \frac{\omega_r^2}{\dot\phi^2} = n + 3 . $$ {#eq:orb-power-ratio}

Đường tròn bền khi $n + 3 > 0$, tức là khi lực giảm theo khoảng cách chậm hơn $1/r^3$. @fig:orb-stability cho thấy ba trường hợp. Với $n = -2$ đường tròn nằm ở một cực tiểu. Với $n = -3$ rào thế và lực kéo có cùng dạng, và với $\ell$ của đường tròn chúng triệt tiêu nhau hoàn toàn: $U_\mathrm{eff}$ phẳng. Với $n = -4$ đường tròn nằm ở một cực đại, và cú đẩy nhỏ nhất cũng đưa vật đi vào trong hoặc ra ngoài.

::: figure fig:orb-stability {fig=m3-05-stability width=0.7}
Các thế năng hiệu dụng của các lực $-k/r^2$, $-k/r^3$ và $-k/r^4$, mỗi lực với $\ell$ của một quỹ đạo tròn tại $r = 1$ (đơn vị có $\mu = k = 1$). Đường tròn bền tại một cực tiểu với $n = -2$, không có lực kéo về với $n = -3$, và không bền tại một cực đại với $n = -4$.
:::

Tỉ số @eq:orb-power-ratio cũng cho biết quỹ đạo trông thế nào. Với hấp dẫn, $n = -2$, tỉ số bằng 1, nên $\omega_r = \dot\phi$: bán kính dao động vào ra một lần trong mỗi vòng, nên quỹ đạo khép kín sau một vòng, như M1 đã tìm ra (@sec:circular-orbits). Với lò xo, $n = 1$, tỉ số bằng 4, nên $\omega_r = 2\dot\phi$: bán kính dao động hai lần trong mỗi vòng. Với các lũy thừa khác, hai tốc độ không khớp nhau, và quỹ đạo không khép kín sau một vòng. Mục sau tìm hình dạng của nó.

::: check chk:orb-effective
1. Với $U = -\kappa/r$, tìm bán kính của quỹ đạo tròn có mômen động lượng $\ell$, và năng lượng của quỹ đạo đó.
2. Một vật trên đường tròn trong $U = \tfrac12 kr^2$ nhận một cú đẩy nhỏ ra ngoài. Khoảng cách của nó dao động vào ra bao nhiêu lần trong một vòng?
3. Dùng @eq:orb-ratio để chứng tỏ rằng một đường tròn luôn bền khi lực kéo vào trong và tăng dần ra phía ngoài, $U' > 0$ và $U'' > 0$.
4. Trong @ex:orb-fall, vật mất bao lâu để rơi từ \qty{0.5}{au} tới tâm? Vì sao thời gian đó ngắn hơn nhiều so với thời gian rơi nửa quãng đầu?
:::
