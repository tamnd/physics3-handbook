---
title: Lời giải
source: content/M3-analytical-mechanics/02-the-lagrangian/solutions.md
source_hash: "fa599e34"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lag-ready
1. $\partial f/\partial v = mvx^2$ và $\partial f/\partial x = mv^2x$. Dọc theo một chuyển động, $\mathrm{d}f/\mathrm{d}t = mvx^2\,\dot v + mv^2x\,\dot x$.
2. $K = \tfrac12 mR^2\dot\theta^2$ và $U = -mgR\cos\theta$.
3. Đối với đầu thước, $I = \tfrac{1}{12}ml^2 + m(l/2)^2 = \tfrac13 ml^2$, nên $K = \tfrac16 ml^2\omega^2$.
4. Trong mode chậm, hai vật chuyển động cùng nhau và lò xo giữa không giãn: $\omega = \sqrt{k/m} = \qty{10}{rad/s}$. Trong mode nhanh, chúng chuyển động ngược nhau: $\omega = \sqrt{3k/m} = \qty{17.3}{rad/s}$.
5. Nó chuyển động với tốc độ $\Omega\rho$ quanh trục. Thế năng li tâm của nó là $-\tfrac12 m\Omega^2\rho^2$.
:::

::: answer chk:lag-from-dalembert
1. $\partial K/\partial\dot x = m(1 + x^2/a^2)\,\dot x$ và $\partial K/\partial x = mx\dot x^2/a^2$.
2. $\dot x = R\cos\theta\,\dot\theta$, nên $\partial\dot x/\partial\dot\theta = R\cos\theta$, chính là $\partial x/\partial\theta$.
3. $\partial\mathcal{L}/\partial\dot z = m\dot z$ và $\partial\mathcal{L}/\partial z = -mg$, nên $m\ddot z = -mg$. Không: $K + U$ giữ nguyên, nên $\mathcal{L} = (K + U) - 2U$ giảm khi bóng đi lên và tăng khi bóng rơi xuống.
4. Lăn là một liên kết không holonom. Các $\delta q_j$ của đồng xu bị ràng buộc với nhau bởi điều kiện lăn, nên chúng không độc lập, và mỗi ngoặc không nhất thiết tự nó bằng không.
:::

::: answer chk:lag-recipe
1. $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 kx^2$, nên $m\ddot x = -kx$. Chu kì là $2\pi\sqrt{m/k}$.
2. $\omega_0 = \sqrt{3g/(2l)}$ với $l = \qty{1.00}{m}$, nên chu kì là $2\pi\sqrt{2l/(3g)} = \qty{1.64}{s}$.
3. Cả ba số hạng đều có đơn vị $\mathrm{m/s^2}$. Ở số hạng giữa, $x\dot x^2/a^2$ có đơn vị $\mathrm{m}\cdot\mathrm{m^2/s^2}/\mathrm{m^2}$.
4. $\ddot y = (1{,}0/5{,}0)\,g = \qty{1.96}{m/s^2}$, một phần năm của $g$. Nếu một vật nặng hơn nhiều, gia tốc tiến tới $g$: vật nặng rơi tự do.
:::

::: answer chk:lag-worked-systems
1. Một vành thêm toàn bộ khối lượng của nó, vì $I = Mr^2$: $\ddot y = (0{,}5/2{,}9)\,g = \qty{1.69}{m/s^2}$.
2. Động lượng $p_x$ luôn bằng không, nên $(M + m)\,\Delta x = -ml\,\Delta(\sin\theta)$. Từ đó $\Delta x = -(0{,}50)(0{,}40)(0{,}347)/2{,}5$ tính bằng mét, tức \qty{2.8}{cm}, ngược chiều đu của quả nặng.
3. Khi mọi tốc độ bằng không, $8\ddot\theta_1 + 3\ddot\theta_2 = -9(g/l)\theta_1$ và $3\ddot\theta_1 + 2\ddot\theta_2 = 0$. Vậy $\ddot\theta_1 = -\tfrac{18}{7}(g/l)\theta_1$ và $\ddot\theta_2 = +\tfrac{27}{7}(g/l)\theta_1$. Thước trên đu trở lại, và kéo theo đầu trên của thước dưới.
4. Chu kì của mode chậm là \qty{1.28}{s}, nên nó thực hiện $10/1{,}28 = 7{,}8$ dao động.
:::

::: answer chk:lag-turning-hoop
1. $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.90}{rad/s}$. Ở \qty{5.0}{rad/s}, $\omega = \sqrt{98{,}1 - 25}$ tính bằng $\mathrm{rad/s}$, tức \qty{8.55}{rad/s}.
2. $\cos\theta$ và $\sin^2\theta$ không đổi khi $\theta$ đổi dấu. Hai vị trí lệch là ảnh gương của nhau, sâu như nhau, và điều kiện ban đầu quyết định hạt cườm vào vị trí nào.
3. $\cos\theta_\mathrm{b} = 0{,}5$ cần $\Omega^2 = 2g/R$, nên $\Omega = \qty{11.4}{rad/s}$.
4. Không. Ở $180^\circ$, $U_\mathrm{eff}'' = -mgR - mR^2\Omega^2$, âm ở mọi tốc độ quay.
:::

## Bài tập

::: answer exr:lag-total-derivative
(c) $F = mgtz$.
:::

::: solution exr:lag-total-derivative
(a) Theo quy tắc đạo hàm hàm hợp, $\mathrm{d}F/\mathrm{d}t = \sum_k (\partial F/\partial q_k)\,\dot q_k + \partial F/\partial t$. Chỉ một số hạng chứa $\dot q_j$, và hệ số của nó là $\partial F/\partial q_j$. (b) Các số hạng thêm vào trong phương trình Lagrange là $\frac{\mathrm{d}}{\mathrm{d}t}(\partial F/\partial q_j) - \partial(\mathrm{d}F/\mathrm{d}t)/\partial q_j$. Hai đạo hàm đổi chỗ được cho nhau, như trong @eq:lag-swap, nên hiệu bằng không. (c) $\mathcal{L}' - \mathcal{L} = mgz + mgt\dot z$, chính là tốc độ biến thiên của $mgtz$. Khi đó $\partial\mathcal{L}'/\partial\dot z = m\dot z + mgt$, có tốc độ biến thiên là $m\ddot z + mg$, và $\partial\mathcal{L}'/\partial z = 0$. Vậy $\ddot z = -g$.
:::

::: answer exr:lag-units-slip
(a) Số hạng giữa phải là $x\dot x^2/a^2$. (b) Giới hạn dao động nhỏ.
:::

::: solution exr:lag-units-slip
(a) $(1 + x^2/a^2)\,\ddot x$ và $(g/a)\,x$ có đơn vị $\mathrm{m/s^2}$, nhưng $x\dot x^2/a$ có đơn vị $\mathrm{m^2/s^2}$. Thiếu một thừa số $1/a$. (b) Với dao động nhỏ, số hạng này là bậc ba và bị bỏ đi, nên chu kì $2\pi\sqrt{a/g}$ vẫn ra đúng dù có lỗi hay không. Chỉ một dao động lớn, hoặc đơn vị, mới cho thấy lỗi.
:::

::: answer exr:lag-slope-atwood
(a) $a = (m_2 - m_1\sin 30^\circ)\,g/(m_1 + m_2) = \qty{1.40}{m/s^2}$, với vật treo đi xuống.
:::

::: solution exr:lag-slope-atwood
(a) Gọi $x$ là quãng đường vật treo rơi xuống. Vật trên dốc đi lên theo mặt dốc một đoạn $x$ và lên cao $x\sin\alpha$. Vậy $\mathcal{L} = \tfrac12 (m_1 + m_2)\,\dot x^2 + m_2 gx - m_1 gx\sin\alpha$, và $(m_1 + m_2)\,\ddot x = (m_2 - m_1\sin\alpha)\,g$. Với các số liệu, $\ddot x = (0{,}5/3{,}5)\,g = \qty{1.40}{m/s^2}$. (b) Khi $\alpha = 90^\circ$ đây là máy Atwood, @eq:atwood-a. Khi $\alpha = 0$ nó là $m_2 g/(m_1 + m_2)$: một vật treo kéo một vật trên mặt bàn nhẵn.
:::

::: answer exr:lag-spring-pendulum
(c) \qty{0.398}{m}; nảy với \qty{10.0}{rad/s}, đu với \qty{4.96}{rad/s}.
:::

::: hint exr:lag-spring-pendulum
Viết vị trí của quả nặng là $r(\sin\theta, -\cos\theta)$ rồi lấy đạo hàm theo thời gian. Quả nặng chuyển động với tốc độ $\dot r$ dọc lò xo và $r\dot\theta$ theo phương vuông góc với lò xo, nên $v^2 = \dot r^2 + r^2\dot\theta^2$. Độ cao của nó là $-r\cos\theta$, còn lò xo tích thế năng $\tfrac12 k(r - l_0)^2$.
:::

::: solution exr:lag-spring-pendulum
(a) Quả nặng ở $r(\sin\theta, -\cos\theta)$, nên $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) - \tfrac12 k(r - l_0)^2 + mgr\cos\theta$. (b) Với $r$: $m\ddot r - mr\dot\theta^2 + k(r - l_0) - mg\cos\theta = 0$. Với $\theta$: $\frac{\mathrm{d}}{\mathrm{d}t}(mr^2\dot\theta) + mgr\sin\theta = 0$, hay $r\ddot\theta + 2\dot r\dot\theta + g\sin\theta = 0$. (c) Khi cân bằng, $k(r - l_0) = mg$, nên $r = l_0 + mg/k = \qty{0.398}{m}$. Dao động nảy nhỏ với $\theta = 0$ có $\omega = \sqrt{k/m} = \qty{10.0}{rad/s}$. Dao động đu nhỏ ở chiều dài này có $\omega = \sqrt{g/r} = \qty{4.96}{rad/s}$. (d) Một lò xo rất cứng giữ $r = l_0$, $\dot r = 0$, và phương trình theo $\theta$ trở thành phương trình con lắc, @eq:sho-pendulum. Khi đó phương trình thứ nhất cho lực căng $k(r - l_0) = mg\cos\theta + ml_0\dot\theta^2$.
:::

::: answer exr:lag-cylinder-pipe
(c) $\omega = \qty{6.60}{rad/s}$ và chu kì là \qty{0.952}{s}. Hạt cườm trượt có \qty{8.09}{rad/s} và \qty{0.777}{s}.
:::

::: hint exr:lag-cylinder-pipe
Lăn không trượt nghĩa là điểm tiếp xúc đứng yên. Vì thế tốc độ $(R - r)\dot\theta$ của trục bằng $r$ nhân với tốc độ quay quanh trục. Với câu (b), hãy cộng động năng của chuyển động của trục với động năng của chuyển động quay, với $I = \tfrac12 mr^2$.
:::

::: solution exr:lag-cylinder-pipe
(a) Điểm của hình trụ tiếp xúc với ống đứng yên. Trục hình trụ chuyển động với tốc độ $(R - r)\dot\theta$, nên hình trụ quay quanh trục của nó với tốc độ $(R - r)\dot\theta/r$. (b) $K = \tfrac12 m(R - r)^2\dot\theta^2 + \tfrac12\bigl(\tfrac12 mr^2\bigr)(R - r)^2\dot\theta^2/r^2 = \tfrac34 m(R - r)^2\dot\theta^2$, và $U = -mg(R - r)\cos\theta$. Phương trình Lagrange là $\tfrac32 (R - r)\,\ddot\theta = -g\sin\theta$, nên $\omega^2 = 2g/(3(R - r))$ với dao động lăn nhỏ. (c) Với $R - r = \qty{0.15}{m}$, $\omega = \qty{6.60}{rad/s}$ và chu kì là \qty{0.952}{s}. Một hạt cườm trượt có $\omega^2 = g/(R - r)$, tức \qty{8.09}{rad/s} và \qty{0.777}{s}. Hình trụ chậm hơn, vì một phần ba động năng của nó nằm ở chuyển động quay quanh trục.
:::

::: answer exr:lag-turning-parabola
(c) $\Omega = \sqrt{g/a} = \qty{4.43}{rad/s}$.
:::

::: hint exr:lag-turning-parabola
Lấy tốc độ dọc dây từ @ex:lag-parabola, tức $\dot x\sqrt{1 + x^2/a^2}$. Sự quay thêm vào tốc độ $\Omega x$ quanh trục. Hai chuyển động này vuông góc với nhau, nên bình phương các tốc độ cộng lại.
:::

::: solution exr:lag-turning-parabola
(a) Hạt cườm chuyển động với tốc độ $\Omega x$ quanh trục, ngoài chuyển động dọc dây. Vậy $\mathcal{L} = \tfrac12 m(1 + x^2/a^2)\,\dot x^2 + \tfrac12 m\Omega^2x^2 - mgx^2/(2a)$. (b) Hai số hạng không chứa $\dot x$ cho $U_\mathrm{eff} = \tfrac12 m(g/a - \Omega^2)\,x^2$. Hàm này có cực tiểu ở đáy khi $\Omega^2 < g/a$. (c) Khi $\Omega^2 = g/a$, $U_\mathrm{eff}$ bằng không ở mọi nơi, và hạt cườm có thể nằm yên ở bất kì $x$ nào. Trong hệ quy chiếu quay, hạt cườm chịu trọng lực $mg$ hướng xuống và lực li tâm $m\Omega^2x$ hướng ra ngoài. Dây có độ dốc $x/a$ tại $x$. Hai lực có thành phần dọc dây bằng nhau khi $m\Omega^2x = mg\,x/a$, điều này đúng với mọi $x$ ở tốc độ quay này. Nước trong một cái xô quay có mặt thoáng hình dạng này, cũng vì lí do đó.
:::

::: answer exr:lag-wedge
(b) $\ddot s = \qty{6.04}{m/s^2}$ xuôi theo mặt nghiêng, và $\ddot X = \qty{-1.31}{m/s^2}$: nêm lùi lại.
:::

::: hint exr:lag-wedge
Gọi góc nêm là $\alpha$. Vật chuyển động cùng nêm với vận tốc $(\dot X, 0)$ và dọc mặt nghiêng với vận tốc $\dot s(\cos\alpha, -\sin\alpha)$. Cộng hai vận tốc rồi bình phương tổng để có $K$ của vật. Với câu (c), hãy để ý rằng $X$ không có mặt trong $\mathcal{L}$.
:::

::: solution exr:lag-wedge
(a) Cho mặt nghiêng đi xuống về phía $+x$. Vật chuyển động với vận tốc $(\dot X + \dot s\cos\alpha, -\dot s\sin\alpha)$, nên $\mathcal{L} = \tfrac12 (M + m)\,\dot X^2 + m\cos\alpha\,\dot X\dot s + \tfrac12 m\dot s^2 + mgs\sin\alpha$. (b) Các phương trình là $(M + m)\,\ddot X + m\cos\alpha\,\ddot s = 0$ và $m\cos\alpha\,\ddot X + m\ddot s = mg\sin\alpha$. Nghiệm của chúng là
$$ \ddot s = \frac{(M + m)\,g\sin\alpha}{M + m\sin^2\alpha} = \qty{6.04}{m/s^2} , \qquad \ddot X = -\frac{mg\sin\alpha\cos\alpha}{M + m\sin^2\alpha} = \qty{-1.31}{m/s^2} . $$
(c) Khi $M \to \infty$, $\ddot s \to g\sin\alpha$, một vật trên mặt dốc cố định, và $\ddot X \to 0$. Tọa độ $X$ không có mặt trong $\mathcal{L}$, nên $\partial\mathcal{L}/\partial\dot X = (M + m)\,\dot X + m\cos\alpha\,\dot s$ giữ nguyên. Đây là động lượng theo phương ngang, và nó luôn bằng không.
:::

::: answer exr:lag-double-atwood
(c) $m_1$ đi xuống với \qty{0.577}{m/s^2}, $m_2$ đi lên với \qty{4.04}{m/s^2}, và $m_3$ đi xuống với \qty{2.89}{m/s^2}.
:::

::: hint exr:lag-double-atwood
Đo mọi độ sâu theo chiều hướng xuống. Ròng rọc di động ở độ sâu $c_1 - x$, $m_2$ ở $c_1 - x + y$, và $m_3$ ở $c_1 - x + c_2 - y$, với $c_1$ và $c_2$ là hằng số. Khi đó $U = -g\sum m_i(\text{độ sâu})$.
:::

::: solution exr:lag-double-atwood
(a) Ba vật trên một đường thẳng đứng và hai sợi dây: hai bậc tự do, $x$ và $y$ của hình vẽ. (b) Với các độ sâu của gợi ý, $K = \tfrac12 m_1\dot x^2 + \tfrac12 m_2(\dot y - \dot x)^2 + \tfrac12 m_3(\dot x + \dot y)^2$ và $U = -g\,[m_1x + m_2(y - x) - m_3(x + y)]$, sai khác một hằng số. Các phương trình là
$$ (m_1 + m_2 + m_3)\,\ddot x + (m_3 - m_2)\,\ddot y = (m_1 - m_2 - m_3)\,g , \qquad (m_3 - m_2)\,\ddot x + (m_2 + m_3)\,\ddot y = (m_2 - m_3)\,g . $$
(c) Với các số liệu, $m_1 = m_2 + m_3$, nên $6\ddot x + \ddot y = 0$ và $\ddot x + 3\ddot y = -g$. Vậy $\ddot x = \qty{0.577}{m/s^2}$ và $\ddot y = \qty{-3.46}{m/s^2}$. Vật 2 đi xuống với $\ddot y - \ddot x = \qty{-4.04}{m/s^2}$, tức là đi lên, và vật 3 đi xuống với $-\ddot x - \ddot y = \qty{2.89}{m/s^2}$. Để kiểm tra, lực căng phía trên $m_1$ là $m_1(g - \ddot x) = \qty{27.7}{N}$, gấp đôi lực căng $m_2(g + 4{,}04) = \qty{13.85}{N}$ ở dây dưới, đúng như một ròng rọc nhẹ đòi hỏi. (d) Khi $m_2 = m_3$, phương trình thứ hai cho $\ddot y = 0$, và phương trình thứ nhất trở thành máy Atwood với $m_1$ đối lại $2m_2$.
:::

::: answer exr:lag-point-double
(c) $\omega^2 = (2 \mp \sqrt2)\,g/L$.
:::

::: solution exr:lag-point-double
(a) Với khối lượng và chiều dài bằng nhau, $\mathcal{L} = mL^2\dot\theta_1^2 + \tfrac12 mL^2\dot\theta_2^2 + mL^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 + 2mgL\cos\theta_1 + mgL\cos\theta_2$. (b) Làm giống như @ex:lag-rulers, sau khi chia cho $mL^2$:
$$ 2\ddot\theta_1 + \cos\Delta\,\ddot\theta_2 + \sin\Delta\,\dot\theta_2^2 + 2\,\frac{g}{L}\sin\theta_1 = 0 , \qquad \cos\Delta\,\ddot\theta_1 + \ddot\theta_2 - \sin\Delta\,\dot\theta_1^2 + \frac{g}{L}\sin\theta_2 = 0 . $$
(c) Ở bậc một, ma trận khối lượng là $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ và ma trận độ cứng là $(g/L)\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$. Với $\omega^2 = \lambda g/L$, @eq:cpl-det cho $2(1 - \lambda)^2 - \lambda^2 = 0$, nên $\lambda = 2 \mp \sqrt2$, và $\omega = 0{,}765$ và $1{,}848$ lần $\sqrt{g/L}$, như trong @eq:cpl-double-pendulum.
:::

::: answer exr:lag-crane
(a) \qty{2.84}{s} khi xe con tự do, \qty{6.34}{s} khi nó bị giữ.
:::

::: solution exr:lag-crane
(a) Theo @ex:lag-sliding-support, $\omega^2 = (g/l)(M + m)/M = 5\,g/l$, nên $\omega = \qty{2.21}{rad/s}$ và chu kì là \qty{2.84}{s}. Khi xe con bị giữ yên, tải dao động với $2\pi\sqrt{l/g} = \qty{6.34}{s}$. (b) Khi xe con tự do, khối tâm nằm trên một đường thẳng đứng cố định. Tải nặng gấp bốn lần xe con, nên xe con đi xa gấp bốn lần tải, theo chiều ngược lại. Dao động của tải sẽ hất xe con tới lui dọc theo ray.
:::

::: answer exr:lag-push-bolt
(b) $\ddot\theta_1 = \tfrac{12}{7}F/(ml)$ và $\ddot\theta_2 = -\tfrac{18}{7}F/(ml)$. (c) $-\tfrac67 F/m$, ngược chiều cú đẩy, giống như chốt khi cú đẩy đặt ở đầu dưới.
:::

::: solution exr:lag-push-bolt
(a) Chốt ở $x = l\sin\theta_1$, nên $Q_1 = Fl\cos\theta_1 = Fl$ và $Q_2 = 0$. (b) Khi mọi góc và tốc độ bằng không, $8\ddot\theta_1 + 3\ddot\theta_2 = 6F/(ml)$ và $3\ddot\theta_1 + 2\ddot\theta_2 = 0$. Vậy $\ddot\theta_2 = -\tfrac32\ddot\theta_1$ và $\tfrac72\ddot\theta_1 = 6F/(ml)$. (c) Đầu dưới có gia tốc $l(\ddot\theta_1 + \ddot\theta_2) = -\tfrac67 F/m$. Một cú đẩy ở chốt làm đầu dưới chuyển động đúng như một cú đẩy ở đầu dưới làm chốt chuyển động. Điều này đúng vì ma trận $\begin{pmatrix} 8 & 3 \\ 3 & 2 \end{pmatrix}$ đối xứng, và ma trận nghịch đảo của nó cũng vậy.
:::

::: answer exr:lag-hoop-numbers
(a) $\Omega_\mathrm{c} = \qty{9.90}{rad/s}$, nên đáy vòng không bền. (b) $47{,}1^\circ$ và \qty{8.78}{rad/s}. (c) Nó tăng theo $e^{st}$ với $s = \qty{6.77}{s^{-1}}$.
:::

::: solution exr:lag-hoop-numbers
(a) $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.90}{rad/s}$, nhỏ hơn \qty{12}{rad/s}, nên đáy vòng là một gò của $U_\mathrm{eff}$. (b) $\cos\theta_\mathrm{b} = g/(R\Omega^2) = 0{,}681$, nên $\theta_\mathrm{b} = 47{,}1^\circ$, và $\omega = \Omega\sin\theta_\mathrm{b} = \qty{8.78}{rad/s}$. (c) Gần đáy, $\ddot\theta = (\Omega^2 - g/R)\,\theta$, có nghiệm tăng là $e^{st}$ với $s^2 = 144 - 98{,}1$ tính bằng $\mathrm{s^{-2}}$, nên $s = \qty{6.77}{s^{-1}}$.
:::

::: answer exr:lag-governor
(b) \qty{21}{mm} trên mỗi $\mathrm{rad/s}$ ở $1{,}2\,\Omega_\mathrm{c}$, và \qty{4.6}{mm} trên mỗi $\mathrm{rad/s}$ ở $2\,\Omega_\mathrm{c}$.
:::

::: solution exr:lag-governor
(a) Quả cầu ở dưới trục quay một đoạn $R\cos\theta_\mathrm{b}$, và một đoạn $R$ khi ở vị trí thấp nhất. Vậy $h = R - R\cos\theta_\mathrm{b} = R - g/\Omega^2$. (b) $\mathrm{d}h/\mathrm{d}\Omega = 2g/\Omega^3$. Ở $1{,}2\,\Omega_\mathrm{c} = \qty{9.70}{rad/s}$ giá trị này là \qty{0.021}{m} trên mỗi $\mathrm{rad/s}$, và ở $2\,\Omega_\mathrm{c} = \qty{16.2}{rad/s}$ nó là \qty{0.0046}{m} trên mỗi $\mathrm{rad/s}$. (c) Ở $1{,}2\,\Omega_\mathrm{c}$, ống trượt dịch chuyển xa gấp khoảng năm lần với cùng một thay đổi tốc độ, nên van đáp ứng một thay đổi nhỏ hơn. Nhưng ở đó $\omega = \Omega\sin\theta_\mathrm{b} = \qty{6.98}{rad/s}$, so với \qty{15.7}{rad/s} ở $2\,\Omega_\mathrm{c}$. Các quả cầu mất nhiều thời gian hơn để đạt độ cao mới.
:::
