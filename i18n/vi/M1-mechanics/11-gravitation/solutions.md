---
title: Lời giải
source: content/M1-mechanics/11-gravitation/solutions.md
source_hash: "65a7d281"
translator: agent:m1ch11
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gravitation-ready
1. $a = 4\pi^2 r/T^2 = 4\pi^2 \times 2{,}0/4{,}0^2\ \mathrm{m/s^2} = \qty{4.9}{m/s^2}$ (4,93), hướng về tâm.
2. $U(x) = \tfrac12 kx^2$, cộng với một hằng số bất kì. Kiểm tra: $-\mathrm{d}U/\mathrm{d}x = -kx$.
3. Dải có bán kính $R\sin\theta$ và bề rộng $R\,\mathrm{d}\theta$, nên diện tích của nó là $2\pi R^2\sin\theta\,\mathrm{d}\theta$.
4. $T = 2\pi\sqrt{L/g} = 2\pi\sqrt{1{,}00/9{,}8}\ \mathrm{s} = \qty{2.01}{s}$.
:::

::: answer chk:moon-test
1. Khoảng cách lớn gấp đôi, nên gia tốc bằng $1/2^2 = 1/4$ của $g$, khoảng \qty{2.5}{m/s^2}.
2. Mặt Trăng đi hết một vòng quanh Trái Đất, so với các ngôi sao, trong 27,3 ngày. Trong thời gian đó, Trái Đất và Mặt Trăng tiếp tục chuyển động quanh Mặt Trời. Vậy Mặt Trăng cần thêm khoảng hai ngày nữa để trở lại cùng vị trí so với Mặt Trời, tức là đến lần trăng tròn tiếp theo. Gia tốc phụ thuộc vào vòng quay so với các ngôi sao.
3. Trong cùng phút đó, Mặt Trăng đi ngang được khoảng \qty{61}{km}. Đường thẳng theo vận tốc của nó đi ra xa Trái Đất, và độ rơi \qty{4.9}{m} chỉ đưa Mặt Trăng trở về đường tròn của nó. Mặt Trăng rơi liên tục, và cũng liên tục trượt qua Trái Đất.
4. Độ dốc $-3$ có nghĩa là $\log a = -3\log r + c$, nên $a \propto 1/r^3$.
:::

::: answer chk:law-of-gravitation
1. Lực không đổi. Tích các khối lượng tăng 4 lần, và bình phương khoảng cách cũng tăng 4 lần.
2. Với cùng một lực, khoảng \qty{1.0}{N}, theo định luật 3 Newton. Gia tốc của Trái Đất là $\qty{1.0}{N}/\qty{5.97e24}{kg} = \qty{1.7e-25}{m/s^2}$, quá nhỏ để có thể thấy.
3. $1\ \mathrm{N/kg} = 1\ \mathrm{kg\,m\,s^{-2}}/\mathrm{kg} = 1\ \mathrm{m/s^2}$.
4. Gần Mặt Trăng hơn. Mặt Trăng có khối lượng nhỏ hơn, nên trường của nó chỉ bằng trường của Trái Đất ở nơi Mặt Trăng gần hơn Trái Đất rất nhiều. Với tỉ số khối lượng 81,3, các khoảng cách có tỉ số $\sqrt{81{,}3} = 9{,}0$.
:::

::: answer chk:shell-theorem
1. Bằng không. Bên trong một vỏ cầu đồng nhất, trường bằng không tại mọi điểm.
2. Tại $R/2$, trường bằng $g_\text{s}/2$, theo @eq:field-uniform-ball. Tại $2R$, nó bằng $g_\text{s}/4$, theo định luật nghịch đảo bình phương.
3. Như nhau. Chu kì là $T = 2\pi\sqrt{R/g_\text{s}}$, và với một quả cầu đồng nhất $g_\text{s} = \tfrac43\pi G\rho R$. Vậy $T = 2\pi/\sqrt{\tfrac43\pi G\rho}$, chỉ phụ thuộc vào khối lượng riêng.
4. Phần lớn khối lượng của Trái Đất nằm trong lõi có khối lượng riêng lớn của nó. Khi ta đi xuống qua lớp phủ, khối lượng $m(r)$ nằm trong bán kính của ta chỉ giảm một chút, còn $r^2$ giảm nhanh hơn, nên $Gm(r)/r^2$ tăng. Trong một quả cầu đồng nhất, $m(r)$ giảm theo $r^3$, nhanh hơn $r^2$.
:::

## Bài tập

::: answer exr:earth-moon-force
(a) \qty{1.99e20}{N}. (b) Mặt Trăng \qty{2.70e-3}{m/s^2}, Trái Đất \qty{3.33e-5}{m/s^2}. (c) Không vật nào: hai lực bằng nhau.
:::

::: solution exr:earth-moon-force
(a) $F = GM_\oplus m/r^2 = \qty{1.99e20}{N}$, với các khối lượng và khoảng cách của đề bài.

(b) Mặt Trăng có $a = F/m = \qty{2.70e-3}{m/s^2}$, chính là giá trị của phép thử Mặt Trăng. Trái Đất có $a = F/M_\oplus = \qty{3.33e-5}{m/s^2}$, nhỏ hơn 81 lần.

(c) Theo định luật 3 Newton, lực của Trái Đất tác dụng lên Mặt Trăng và lực của Mặt Trăng tác dụng lên Trái Đất có cùng độ lớn. Mặt Trăng chuyển động nhiều hơn vì khối lượng của nó nhỏ hơn.
:::

::: answer exr:g-on-mars
(a) \qty{3.73}{m/s^2}. (b) Khoảng \qty{53}{kg}.
:::

::: solution exr:g-on-mars
(a) $g = GM/R^2 = \qty{3.73}{m/s^2}$, với $M = \qty{6.42e23}{kg}$ và $R = \qty{3.39e6}{m}$. Giá trị này bằng 0,38 lần trường tại bề mặt Trái Đất.

(b) Lực như nhau, nên $m_\text{Mars}\,g_\text{Mars} = m_\text{Earth}\,g_\text{Earth}$, và $m_\text{Mars} = 20 \times 9{,}8/3{,}73\ \mathrm{kg} = \qty{53}{kg}$. Khi người đó nâng túi thật nhanh, túi có cùng quán tính như trên Trái Đất: trên Sao Hỏa, khối lượng của túi chống lại sự thay đổi vận tốc nhiều như trên Trái Đất.
:::

::: answer exr:two-people
Khoảng $3 \times 10^{-7}\ \mathrm{N}$, nhỏ hơn một phần tỉ trọng lượng của một người.
:::

::: solution exr:two-people
Lấy $m = \qty{70}{kg}$ cho mỗi người và $r = \qty{1}{m}$ giữa tâm của hai người. Khi đó $F = Gm^2/r^2 \approx 3 \times 10^{-7}\ \mathrm{N}$. Trọng lượng của một người khoảng \qty{700}{N}, nên tỉ số là khoảng $5 \times 10^{-10}$.

Một người không phải là một quả cầu, và \qty{1}{m} không lớn hơn kích thước một người bao nhiêu. Nhưng hình dạng chỉ làm lực thay đổi một hệ số cỡ 1. Đáp số đúng trong phạm vi một hệ số 3, và một phép ước lượng chỉ cần có vậy.
:::

::: answer exr:phobos-moon-test
(a) \qty{0.488}{m/s^2}. (b) \qty{0.488}{m/s^2}. (c) Chưa đến 0,1 phần trăm.
:::

::: solution exr:phobos-moon-test
(a) $T = 7{,}65 \times 3600\ \mathrm{s} = \qty{2.754e4}{s}$, và $a = 4\pi^2 r/T^2 = 4\pi^2 \times 9{,}376 \times 10^{6}/(2{,}754 \times 10^{4})^2\ \mathrm{m/s^2} = \qty{0.488}{m/s^2}$.

(b) $a = g_\text{s}(R/r)^2 = 3{,}73 \times (3390/9376)^2\ \mathrm{m/s^2} = \qty{0.488}{m/s^2}$.

(c) Hai giá trị là $0{,}4880$ và $0{,}4876$, chênh nhau 0,09 phần trăm. Phobos cách tâm Sao Hỏa 2,77 lần bán kính Sao Hỏa, nên phép thử này gần bề mặt hơn phép thử Mặt Trăng. Khối lượng của Phobos rất nhỏ, nên hiệu chỉnh của Chương 12 cho chuyển động của Sao Hỏa không đáng kể.
:::

::: answer exr:earth-sun-zero
(a) Cách Trái Đất \qty{2.59e8}{m}. (b) Khoảng hai phần ba khoảng cách đến Mặt Trăng. (c) Trái Đất và Mặt Trăng cùng rơi quanh Mặt Trời.
:::

::: solution exr:earth-sun-zero
(a) Như trong @ex:zero-field, $x = d/(1 + \sqrt{M_\odot/M_\oplus})$, với $d = \const[3]{au}$ và $\sqrt{332\,946} = 577{,}0$. Vậy $x = \qty{2.59e8}{m}$ tính từ tâm Trái Đất.

(b) $2{,}59/3{,}84 = 0{,}67$, khoảng hai phần ba khoảng cách đến Mặt Trăng. Vậy tại Mặt Trăng, Mặt Trời hút mạnh hơn Trái Đất, mạnh hơn khoảng 2,2 lần.

(c) Mặt Trời hút Trái Đất và Mặt Trăng với gia tốc gần như nhau, nên hai vật cùng rơi quanh Mặt Trời. Chuyển động của Mặt Trăng so với Trái Đất chỉ phụ thuộc vào hiệu giữa lực hút của Mặt Trời lên Mặt Trăng và lên Trái Đất, và hiệu đó nhỏ. Chương 13 gọi nó là gia tốc thủy triều.
:::

::: answer exr:ring-axis
(a) Xem lời giải. (b) $g(0) = 0$; $g \to GM/z^2$. (c) $z = a/\sqrt2$, tại đó $g = 0{,}385\,GM/a^2$. (d) Xem lời giải.
:::

::: solution exr:ring-axis
(a) Mỗi mẩu nhỏ $\mathrm{d}m$ của vành cách điểm đang xét một khoảng $s = \sqrt{a^2 + z^2}$. Trường của nó có độ lớn $G\,\mathrm{d}m/s^2$ và hướng về mẩu đó. Do tính đối xứng, các thành phần vuông góc với trục triệt tiêu nhau trên cả vòng vành. Thành phần dọc theo trục bằng độ lớn nhân với $z/s$. Mọi mẩu cho cùng một thành phần, nên tổng là $GMz/s^3 = GMz/(a^2 + z^2)^{3/2}$, hướng về tâm của vành.

(b) Tại $z = 0$, tử số bằng không. Với $z \gg a$, $(a^2 + z^2)^{3/2} \approx z^3$, nên $g \approx GM/z^2$: ở xa, vành hút như một chất điểm.

(c) Đặt $\mathrm{d}g/\mathrm{d}z = 0$: $(a^2 + z^2)^{3/2} - 3z^2(a^2 + z^2)^{1/2} = 0$, nên $a^2 + z^2 = 3z^2$ và $z = a/\sqrt2$. Tại đó $g = GM(a/\sqrt2)/(\tfrac32 a^2)^{3/2} = (2/3^{3/2})\,GM/a^2 = 0{,}385\,GM/a^2$.

(d) Vành ở góc $\theta$ trên @fig:shell-ring-slicing có tâm nằm trên đường thẳng OP, cách O một khoảng $R\cos\theta$, nên P nằm trên trục của nó tại $z = r - R\cos\theta$. Bán kính của vành là $a = R\sin\theta$, và $a^2 + z^2 = s^2$ theo @eq:shell-cosine. Vậy công thức cho $G\,\mathrm{d}M\,(r - R\cos\theta)/s^3$, chính là lực hút của một vành trong @der:shell-theorem.
:::

::: answer exr:tunnel-chord-speed
(a) Khoảng \qty{11000}{km} (11 035 km). (b) 42 phút. (c) \qty{6.85}{km/s}, tại điểm giữa của đường hầm.
:::

::: solution exr:tunnel-chord-speed
(a) Nửa chiều dài là $\sqrt{R_\oplus^2 - (R_\oplus/2)^2} = 0{,}866 R_\oplus = \qty{5517}{km}$, nên đường hầm dài khoảng \qty{11000}{km}.

(b) Dọc theo mọi đường hầm thẳng, lực là $-mg_\text{s}x/R_\oplus$, nên chu kì giống như với đường hầm qua tâm, $T = 2\pi\sqrt{R_\oplus/g_\text{s}} = 84{,}3$ phút. Chuyến đi mất một nửa chu kì, 42 phút.

(c) Chuyển động là $x = L\cos(\omega t)$, với nửa chiều dài $L = 0{,}866 R_\oplus$ và $\omega = \sqrt{g_\text{s}/R_\oplus}$. Tốc độ lớn nhất ở điểm giữa, $x = 0$: $v = \omega L = 0{,}866\sqrt{g_\text{s}R_\oplus} = 0{,}866 \times \qty{7.91}{km/s} = \qty{6.85}{km/s}$.
:::

::: answer exr:density-linear
(a) $m(r) = 4\pi\rho_0(r^3/3 - r^4/4R)$, $M = \pi\rho_0R^3/3$. (b) $g(r) = 4\pi G\rho_0(r/3 - r^2/4R)$. (c) Tại $r = 2R/3$, nơi $g$ bằng $4/3$ trường tại bề mặt.
:::

::: hint exr:density-linear
Cộng các vỏ mỏng bán kính $r'$ và bề dày $\mathrm{d}r'$ để có $m(r)$, rồi dùng @eq:field-inside-ball. Ở câu (c), đặt $\mathrm{d}g/\mathrm{d}r = 0$.
:::

::: solution exr:density-linear
(a) Cộng các vỏ có diện tích $4\pi r'^2$ và bề dày $\mathrm{d}r'$:
$$ m(r) = \int_0^r 4\pi r'^2 \rho_0\left(1 - \frac{r'}{R}\right)\mathrm{d}r' = 4\pi\rho_0\left(\frac{r^3}{3} - \frac{r^4}{4R}\right) . $$
Tại $r = R$, $M = 4\pi\rho_0R^3(1/3 - 1/4) = \pi\rho_0R^3/3$.

(b) Theo @eq:field-inside-ball, $g(r) = Gm(r)/r^2 = 4\pi G\rho_0(r/3 - r^2/4R)$.

(c) $\mathrm{d}g/\mathrm{d}r = 4\pi G\rho_0(1/3 - r/2R) = 0$ tại $r = 2R/3$. Tại đó $g = 4\pi G\rho_0 R(2/9 - 1/9) = 4\pi G\rho_0R/9$. Tại bề mặt, $g_\text{s} = 4\pi G\rho_0R(1/3 - 1/4) = 4\pi G\rho_0R/12$. Tỉ số là $12/9 = 4/3$.

(d) Giống như PREM, trường tăng khi ta đi xuống từ bề mặt và đạt đỉnh ở bên trong. Trong PREM, đỉnh nhọn hơn và sâu hơn, tại $0{,}55R_\oplus$ và bằng 1,09 lần giá trị tại bề mặt, vì khối lượng riêng nhảy vọt tại lõi.
:::

::: answer exr:water-tunnel
(a) Xem gợi ý. (b) $p(0) = \rho_\text{w} g_\text{s} h^2/2R_\oplus$. (c) Khoảng $3 \times 10^{10}\ \mathrm{Pa}$.
:::

::: hint exr:water-tunnel
(a) Dọc theo đường hầm, trường hướng về tâm từ cả hai phía. (b) Trong một chất lưu đứng yên, áp suất thay đổi dọc theo đường hầm theo $\mathrm{d}p/\mathrm{d}x = \rho_\text{w} g_x$. Ở đây $g_x = -g_\text{s}x/R_\oplus$ là thành phần của trường dọc theo đường hầm, và $\rho_\text{w}$ là khối lượng riêng của nước. Lấy tích phân từ mặt thoáng $x = h$, nơi $p = 0$, đến tâm. Bạn sẽ tìm được $p(0) = \rho_\text{w} g_\text{s} h^2/2R_\oplus$. (c) Khoảng $3 \times 10^{10}\ \mathrm{Pa}$, nếu nước không bị nén. Giả thiết đó có hợp lí không?
:::
