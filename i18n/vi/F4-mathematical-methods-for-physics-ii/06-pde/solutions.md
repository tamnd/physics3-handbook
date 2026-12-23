---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/06-pde/solutions.md
source_hash: "d00f1905"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pde-ready
1. $\partial f/\partial t = -3x^2 e^{-3t}$ và $\partial^2 f/\partial x^2 = 2e^{-3t}$.
2. $\nabla \cdot \mathbf{F} = 2x + x = 3x$, bằng $3$ tại $(1, 2, 0)$.
3. Theo phương trình liên tục, $\partial\rho/\partial t = -\nabla \cdot \mathbf{J} = -k = \qty{-3}{C/(s.m^3)}$. Mật độ điện tích giảm với cùng tốc độ ở mọi nơi.
4. $kA\,\Delta T/L = \qty{0.80}{W/(m.K)}\times\qty{1.0}{m^2}\times\qty{10}{K}/\qty{4.0e-3}{m} = \qty{2.0}{kW}$.
5. $c = \sqrt{\qty{100}{N}/\qty{0.25}{kg/m}} = \qty{20}{m/s}$.
:::

::: answer chk:pde-diffusion
1. $J = -D\,\partial u/\partial x = -\qty{5e-10}{m^2/s}\times\qty{2}{mol/m^4} = \qty{-1.0e-9}{mol/(s.m^2)}$, hướng về phía $-x$, xuôi theo dốc. Phân bố là đường thẳng, nên lượng chảy vào bằng lượng chảy ra, và nồng độ không đổi.
2. Lâu gấp chín lần, vì thời gian tỉ lệ với bình phương độ rộng.
3. $D = \qty{16}{W/(m.K)}/(\qty{8000}{kg/m^3}\times\qty{500}{J/(kg.K)}) = \qty{4.0e-6}{m^2/s}$. Đồng làm nhiệt lan nhanh hơn $1{,}16\times10^{-4}/(4{,}0\times10^{-6}) = 29$ lần.
:::

::: answer chk:pde-wave
1. $F_\mathrm{T} = \mu c^2 = \qty{0.25}{kg/m}\times(\qty{10}{m/s})^2 = \qty{25}{N}$.
2. \qty{2.0}{cm}, bằng nửa chiều cao, với cùng độ rộng.
3. Hai hàm đầu. Chúng có dạng $f(x - 2t)$ và $g(x + 2t)$. Với $e^{-t}\sin x$, $\partial^2 u/\partial t^2 = e^{-t}\sin x$ nhưng $4\,\partial^2 u/\partial x^2 = -4e^{-t}\sin x$. Thay vào đó, nó là nghiệm của phương trình khuếch tán với $D = 1$.
:::

::: answer chk:pde-laplace
1. Phân bố là đường thẳng từ \qty{30}{°C} tới \qty{70}{°C}, tăng \qty{100}{K/m}. Tại \qty{0.10}{m} nhiệt độ là \qty{40}{°C}.
2. $x^2 - y^2$ và $xy$. Với $x^2 + y^2$, $\nabla^2 u = 4$.
3. Không. Theo quy tắc giá trị trung bình, điểm nóng nhất của tấm ở trạng thái dừng nằm trên biên, nên không điểm nào bên trong vượt quá \qty{40}{°C}.
4. Điểm $(a, a)$ nhìn dải đốt dưới góc $\varphi = \arctan 2 = 1{,}10715$, nên $T = \qty{20}{°C} + \qty{40}{K} \times 1{,}10715/\pi = \qty{34.097}{°C}$.
:::

::: answer chk:pde-conditions
1. Một cho thanh, hai cho sợi dây (hình dạng và vận tốc), và không cái nào cho tấm ở trạng thái dừng.
2. Điều kiện thông lượng: nhiệt không đi qua lớp xốp, nên ở đó $\partial T/\partial x = 0$.
3. Vô số. Các thông lượng cân bằng, nên trạng thái dừng tồn tại, nhưng có thể cộng thêm vào nó một hằng số bất kì.
4. $k/h = \qty{0.72}{W/(m.K)}/\qty{8}{W/(m^2 K)} = \qty{0.090}{m} = \qty{9.0}{cm}$.
:::

## Bài tập

::: answer exr:pde-predict-check
(a) $\sigma = \qty{1.8221}{cm}$, và đỉnh giảm còn $0{,}5488$ chiều cao ban đầu. (b) Hai nửa có tâm tại $x = \pm\qty{10}{cm}$, mỗi nửa cao bằng nửa lúc đầu, với cùng độ rộng. (c) Thanh cho hình 3 và sợi dây cho hình 2. Cả hai giữ nguyên diện tích. (d) Hình 1 cần một dòng chảy mang nhiệt đi theo. Hình 4 sẽ đòi nhiệt chảy ngược lên dốc.
:::

::: solution exr:pde-predict-check
(a) Theo @eq:pde-width, $\sigma^2 = (\qty{1.0e-2}{m})^2 + 2\times\qty{1.16e-4}{m^2/s}\times\qty{1.0}{s} = \qty{3.32e-4}{m^2}$, nên $\sigma = \qty{1.8221}{cm}$. Diện tích dưới hàm Gauss bằng $\sqrt{2\pi}\,\sigma$ nhân với đỉnh, và diện tích được giữ nguyên, nên đỉnh giảm theo thừa số $\sigma_0/\sigma = 0{,}5488$.

(b) Với $u_1 = 0$, @eq:pde-dalembert cho hai bản sao của hình ban đầu, mỗi bản cao bằng nửa, có tâm tại $x = \pm ct = \pm\qty{100}{m/s}\times\qty{1.0e-3}{s} = \pm\qty{10}{cm}$.

(c) Thanh giữ chỗ lồi tại chỗ, rộng hơn và thấp hơn: hình 3. Sợi dây tách nó làm đôi: hình 2. Cả hai giữ nguyên diện tích. Trên thanh, diện tích đếm lượng nhiệt, mà nhiệt được bảo toàn. Trên sợi dây, theo @eq:pde-dalembert, mỗi nửa mang một nửa diện tích.

(d) Hình 1 giữ nguyên dạng và di chuyển, điều mà phương trình khuếch tán không làm được (@exr:pde-travelling-diffusion). Nó cần một dòng chảy, chẳng hạn dòng nước mang chất màu đi. Hình 4 hẹp hơn, nhưng theo @eq:pde-width độ rộng chỉ tăng. Nó sẽ đòi nhiệt chảy từ lạnh sang nóng, trái với @eq:pde-fick.
:::

::: answer exr:pde-scales
(a) \qty{0.0238}{s} cho \qty{10}{\mu m}, \qty{2.38e4}{s} hay \qty{6.6}{h} cho \qty{1}{cm}, và \qty{2.38e8}{s} hay 7,5 năm cho \qty{1}{m}. (c) Khuếch tán chỉ nhanh trên những khoảng cách nhỏ. (d) Khoảng \qty{4.1}{mm}.
:::

::: solution exr:pde-scales
(a) Với \qty{10}{\mu m}, $t = (\qty{1e-5}{m})^2/(2\times\qty{2.1e-9}{m^2/s}) = \qty{0.0238}{s}$. Với \qty{1}{cm}, khoảng cách lớn hơn $1000$ lần, nên thời gian dài hơn $10^6$ lần, \qty{2.38e4}{s} hay \qty{6.6}{h}. Với \qty{1}{m}, thời gian là \qty{2.38e8}{s}, khoảng 7,5 năm.

(b) Trên đường liền của @fig:pde-exr-scales, \qty{10}{\mu m} ứng với một giá trị hơi trên \qty{1e-2}{s}. Đường này cho từ một giờ tới một ngày với \qty{1}{cm}, và hơn một năm với \qty{1}{m}.

(c) Trong một tế bào, oxy tới nơi trong chưa đầy một giây. Qua vài milimét nó cần khoảng một giờ, lâu hơn nhiều so với khả năng chờ của một tế bào đang hoạt động. Con vật lớn hơn đưa oxy tới gần từng tế bào bằng dòng máu, và khuếch tán chỉ đảm nhận vài micrômét cuối cùng.

(d) $L = \sqrt{2Dt} = \sqrt{2\times\qty{1.43e-7}{m^2/s}\times\qty{60}{s}} = \qty{4.1}{mm}$.
:::

::: answer exr:pde-spoon
(a) \qty{1250}{s}, khoảng \qty{21}{min}. (b) $D = \qty{1.740e-4}{m^2/s}$, và \qty{28.7}{s}. (c) Bạc nhanh hơn $43{,}5$ lần.
:::

::: solution exr:pde-spoon
(a) Thép có $D = \qty{4.0e-6}{m^2/s}$, nên $t = (\qty{0.10}{m})^2/(2\times\qty{4.0e-6}{m^2/s}) = \qty{1250}{s}$, khoảng \qty{21}{min}. Không khí làm nguội cán trên đường đi, nên đầu xa chỉ ấm chứ không nóng.

(b) $D = \qty{429}{W/(m.K)}/(\qty{10490}{kg/m^3}\times\qty{235}{J/(kg.K)}) = \qty{1.740e-4}{m^2/s}$, và $t = (\qty{0.10}{m})^2/(2\times\qty{1.740e-4}{m^2/s}) = \qty{28.7}{s}$.

(c) Tỉ số các thời gian bằng tỉ số các hệ số khuếch tán, $\qty{1.740e-4}{m^2/s}/\qty{4.0e-6}{m^2/s} = 43{,}5$. Đầu trên của thìa bạc nóng lên sau nửa phút. Cán bằng thép vẫn mát suốt thời gian nấu.
:::

::: answer exr:pde-gaussian-solves
(a) Cả hai vế bằng $u\,\bigl(x^2/(4D^2t^2) - 1/(2Dt)\bigr)D$. (b) Tích phân bằng $N$, và $\sigma^2 = 2Dt$. (c) Hàm đã dịch là nghiệm của cùng phương trình, và tại $t = 0$ độ rộng của nó là $\sigma_0$. (d) $\qty{40}{K}\times\qty{2.0}{mm}/\qty{7.0993}{mm} = \qty{11.269}{K}$.
:::

::: solution exr:pde-gaussian-solves
(a) Viết $u = N(4\pi Dt)^{-1/2}e^{-x^2/(4Dt)}$. Khi đó
$$ \frac{\partial u}{\partial t} = u\left(-\frac{1}{2t} + \frac{x^2}{4Dt^2}\right) , \qquad \frac{\partial u}{\partial x} = -\frac{x}{2Dt}\,u , \qquad \frac{\partial^2 u}{\partial x^2} = u\left(\frac{x^2}{4D^2t^2} - \frac{1}{2Dt}\right) . $$
$D$ nhân với biểu thức cuối bằng biểu thức đầu, nên @eq:pde-diffusion được thỏa mãn.

(b) Với $x = \sqrt{4Dt}\,s$, tích phân là $N\pi^{-1/2}\int e^{-s^2}\,\mathrm{d}s = N$. Hàm này là hàm Gauss $e^{-x^2/(2\sigma^2)}$ với $2\sigma^2 = 4Dt$, nên $\sigma^2 = 2Dt$.

(c) Phương trình không chứa chính $t$, nên dịch theo thời gian cũng cho một nghiệm. Tại $t = 0$, hàm đã dịch có $\sigma^2 = 2Dt_0 = \sigma_0^2$. Về sau $\sigma^2 = \sigma_0^2 + 2Dt$, chính là @eq:pde-width.

(d) Diện tích là $\sqrt{2\pi}\times\qty{40}{K}\times\qty{2.0}{mm} = \qty{200.53}{K.mm}$, và nó được giữ nguyên. Tại \qty{0.2}{s}, $\sigma^2 = \qty{4.0}{mm^2} + 2\times\qty{116}{mm^2/s}\times\qty{0.2}{s} = \qty{50.4}{mm^2}$, nên $\sigma = \qty{7.0993}{mm}$. Đỉnh bằng diện tích chia cho $\sqrt{2\pi}\,\sigma$, tức $\qty{40}{K}\times\qty{2.0}{mm}/\qty{7.0993}{mm} = \qty{11.269}{K}$, đúng giá trị \qty{11.3}{K} của @fig:pde-profiles.
:::

::: answer exr:pde-travelling-diffusion
(a) $-vf' = Df''$. (b) $f = A + B\,e^{-vs/D}$. (c) Chỗ lồi cần $f \to 0$ ở cả hai phía, điều này buộc $A = B = 0$. (d) Phân bố thay đổi theo thừa số $e$ trên độ dài $D/v$, bằng \qty{1.16}{cm} với đồng.
:::

::: solution exr:pde-travelling-diffusion
(a) Với $s = x - vt$, $\partial u/\partial t = -vf'(s)$ và $\partial^2 u/\partial x^2 = f''(s)$. Vậy @eq:pde-diffusion trở thành $-vf' = Df''$, tức $Df'' + vf' = 0$.

(b) Phương trình tuyến tính với hệ số hằng. Thử $f = e^{rs}$: $Dr^2 + vr = 0$, nên $r = 0$ hoặc $r = -v/D$. Nghiệm tổng quát là $f = A + B\,e^{-vs/D}$.

(c) Khi $s \to +\infty$, $f \to A$, nên chỗ lồi cần $A = 0$. Khi $s \to -\infty$, $e^{-vs/D}$ tăng không giới hạn, nên cũng cần $B = 0$. Chỉ còn lại $u = 0$. Khuếch tán không thể mang một chỗ lồi đi với tốc độ không đổi. Hình dạng duy nhất đi tới được là một bức tường hàm mũ, được cấp từ phía sau.

(d) Trên độ dài $D/v$, hàm mũ thay đổi theo thừa số $e$. Với nhiệt trong đồng ở \qty{1}{cm/s}, $D/v = \qty{1.16e-4}{m^2/s}/\qty{0.01}{m/s} = \qty{1.16}{cm}$. Mặt đầu chậm hơn có chân dài hơn, vì khuếch tán có nhiều thời gian hơn để chạy trước nó.
:::

::: answer exr:pde-pluck
(a) Tại \qty{0.025}{s} sợi thừng là hình thang có đỉnh phẳng, và tại \qty{0.050}{s} là hai tam giác chạm nhau tại $x = 0$. Tại \qty{0.10}{s} nó là hai tam giác tách rời có tâm tại $\pm\qty{0.80}{m}$. (b) Hai nửa chồng lên nhau ở đó, và độ dốc của chúng triệt tiêu nhau. (c) Tại $t = a/c = \qty{0.050}{s}$.
:::

::: solution exr:pde-pluck
(a) Với $u_1 = 0$, @eq:pde-dalembert cộng hai tam giác cao \qty{2.5}{cm}, có tâm tại $x = \pm ct$. Tại $t = a/(2c) = \qty{0.025}{s}$, tâm của chúng ở $\pm\qty{0.20}{m}$ và chúng chồng lên nhau. Tổng là hình thang, phẳng ở \qty{2.5}{cm} khi $|x| < \qty{0.20}{m}$ và giảm về $0$ tại $|x| = \qty{0.60}{m}$. Tại $t = a/c = \qty{0.050}{s}$, tâm của chúng ở $\pm\qty{0.40}{m}$ và chúng chạm nhau tại $x = 0$. Tại $t = 2a/c = \qty{0.10}{s}$, tâm của chúng ở $\pm\qty{0.80}{m}$, mỗi tam giác trải từ $|x| = \qty{0.40}{m}$ tới \qty{1.20}{m}, và giữa chúng sợi thừng phẳng.

(b) Khi $|x| < a/2$, cả $x - a/2$ và $x + a/2$ đều nằm trong $(-a, a)$, nên
$$ u = \frac{h}{2}\left(1 - \frac{a/2 - x}{a}\right) + \frac{h}{2}\left(1 - \frac{a/2 + x}{a}\right) = \frac{h}{2} = \qty{2.5}{cm} . $$

(c) Tại điểm giữa, $u(0, t) = \tfrac{1}{2}\bigl[u_0(-ct) + u_0(ct)\bigr] = h(1 - ct/a)$, giảm theo đường thẳng và đạt $0$ tại $t = a/c = \qty{0.050}{s}$. Sau đó nó ở yên tại $0$.
:::

::: hint exr:pde-hammer
Với $u_0 = 0$, chỉ còn lại tích phân trong @eq:pde-dalembert. Dùng @fig:pde-exr-hammer: tích phân bằng $v_0$ nhân với độ dài phần cửa sổ $[x - ct, x + ct]$ nằm trong $[-a, a]$. Ở (d), hãy lấy đạo hàm @eq:pde-dalembert theo $t$ trước.
:::

::: answer exr:pde-hammer
(a) $u(0, t) = v_0 t$ khi $t < a/c = \qty{0.050}{ms}$, và bằng $v_0 a/c = \qty{0.10}{mm}$ sau đó. (b) Một bậc phẳng cao \qty{0.10}{mm} trên $|x| < \qty{0.19}{m}$, với hai sườn thẳng giảm về $0$ tại $|x| = \qty{0.21}{m}$. (c) Một bậc phẳng được nâng lên, mở rộng với tốc độ $c$ về cả hai phía. (d) Nó luôn bằng $2\mu a v_0$.
:::

::: solution exr:pde-hammer
(a) Với $u_0 = 0$, $u(x, t) = (v_0/2c)\,\ell$, trong đó $\ell$ là độ dài phần cửa sổ $[x - ct, x + ct]$ nằm trong $[-a, a]$. Tại $x = 0$ cửa sổ là $[-ct, ct]$. Khi $t < a/c = \qty{0.010}{m}/\qty{200}{m/s} = \qty{0.050}{ms}$, nó nằm trọn bên trong, nên $\ell = 2ct$ và $u = v_0 t$. Sau đó $\ell = 2a$, nên $u = v_0 a/c = \qty{2.0}{m/s}\times\qty{0.050e-3}{s} = \qty{0.10}{mm}$.

(b) Tại \qty{1.0}{ms}, $ct = \qty{0.20}{m}$. Khi $|x| < ct - a = \qty{0.19}{m}$, cửa sổ phủ toàn bộ đoạn bị gõ, nên $u = \qty{0.10}{mm}$. Khi $\qty{0.19}{m} < x < \qty{0.21}{m}$, nó phủ $[x - ct, a]$, có độ dài $a + ct - x$, nên $u$ giảm theo đường thẳng về $0$ tại $x = ct + a = \qty{0.21}{m}$. Phía trái là ảnh gương. Ngoài $|x| = \qty{0.21}{m}$, sợi dây chưa chuyển động.

(c) Cú gảy cho một hình dạng, hình này tách thành hai nửa rồi đi xa. Cú gõ của búa cho một vận tốc, và sợi dây được nâng lên \qty{0.10}{mm} trên một bậc phẳng có hai mép chạy ra xa với tốc độ $c$. Phía sau các mép, sợi dây đứng yên, nhưng không trở về $u = 0$. Trên dây đàn thật, về sau hai đầu cố định gửi các mép quay lại.

(d) Lấy đạo hàm @eq:pde-dalembert theo $t$: $\partial u/\partial t = \tfrac{1}{2}\bigl[u_1(x + ct) + u_1(x - ct)\bigr]$. Mỗi số hạng có tích phân $\int u_1\,\mathrm{d}x = 2av_0$, nên $\mu\int \partial u/\partial t\,\mathrm{d}x = 2\mu a v_0$ với mọi $t$. Cú gõ đã truyền cho sợi dây động lượng này, và trên sợi dây dài vô hạn, không lực ngoài nào lấy nó đi.
:::

::: answer exr:pde-helium
(a) $c = \qty{1007.4}{m/s}$. (b) Gấp $2{,}935$ lần, lên \qty{1007.4}{Hz}. (c) Heli làm thay đổi các cộng hưởng của họng và miệng, chứ không thay đổi tần số rung của dây thanh.
:::

::: solution exr:pde-helium
(a) $c = \sqrt{\gamma p_0/\rho_0} = \sqrt{(5/3)\times\qty{101325}{Pa}/\qty{0.1664}{kg/m^3}} = \qty{1007.4}{m/s}$.

(b) Nốt bằng $c/(2L)$, nên nó tăng theo $c$, gấp $\qty{1007.4}{m/s}/\qty{343.25}{m/s} = 2{,}935$ lần. Ống bây giờ phát \qty{1007.4}{Hz}, cao hơn khoảng một quãng tám rưỡi.

(c) Dây thanh vẫn quyết định cao độ của giọng nói. Họng và miệng là những ống, và các cộng hưởng của chúng chọn họa âm nào vang to. Trong heli các cộng hưởng này tăng theo thừa số $2{,}935$, nên giọng nói giữ nguyên cao độ nhưng nghe mỏng và cao.
:::

::: answer exr:pde-laplace-test
(a), (b), (d) và (e) thỏa mãn. (c) không thỏa mãn, với $\nabla^2 u = 6x - 6y$.
:::

::: solution exr:pde-laplace-test
(a) Mọi đạo hàm cấp hai của hàm tuyến tính đều bằng không. (b) $u_{xx} = 6x$ và $u_{yy} = -6x$, triệt tiêu nhau. Đó là phần thực của $z^3$. (c) $u_{xx} = 6x - 6y$ và $u_{yy} = 0$, nên $\nabla^2 u = 6x - 6y$, khác không ở ngoài đường thẳng $y = x$. (d) $u_{xx} = e^x\cos y$ và $u_{yy} = -e^x\cos y$, triệt tiêu nhau. Đó là phần thực của $e^z$. (e) $u_{xx} + u_{yy} + u_{zz} = 2 + 2 - 4 = 0$.
:::

::: answer exr:pde-heated-slab
(a) $T = \qty{20}{°C} + (p/2k)\,x(L - x)$. (b) $\qty{20}{°C} + pL^2/(8k) = \qty{36.071}{°C}$. (c) \qty{150}{W/m^2} ra khỏi mỗi mặt, cộng lại bằng $pL = \qty{300}{W}$ sinh ra dưới mỗi mét vuông.
:::

::: solution exr:pde-heated-slab
(a) Lấy tích phân $T'' = -p/k$ hai lần: $T = -(p/2k)\,x^2 + Bx + C$. Mặt $x = 0$ ở \qty{20}{°C} cho $C = \qty{20}{°C}$, và mặt $x = L$ ở \qty{20}{°C} cho $B = pL/2k$. Vậy $T = \qty{20}{°C} + (p/2k)\,x(L - x)$.

(b) Đỉnh ở $x = L/2$, tại đó $T - \qty{20}{°C} = pL^2/(8k) = \qty{500}{W/m^3} \times (\qty{0.60}{m})^2/(8 \times \qty{1.4}{W/(m.K)}) = \qty{16.071}{K}$. Vậy ở giữa nhiệt độ là \qty{36.071}{°C}.

(c) Tại $x = 0$ độ dốc là $pL/2k$, nên thông lượng $-k\,T'$ bằng $pL/2 = \qty{150}{W/m^2}$, hướng về phía $-x$, ra khỏi tấm. Tại $x = L$, cùng thông lượng ấy đi ra theo hướng $+x$. Cộng lại chúng mang đi \qty{300}{W/m^2}, và cột bê tông dài \qty{0.60}{m} dưới mỗi mét vuông sinh ra $\qty{500}{W/m^3} \times \qty{0.60}{m^3} = \qty{300}{W}$. Nhiệt cân bằng, như ở trạng thái dừng phải thế.
:::

::: answer exr:pde-mean-check
(a) Trung bình bằng $-3$, đúng bằng $u(1, 2)$. (b) Trung bình bằng $5 + r^2$, so với $u(1, 2) = 5$. (c) Lớn hơn $r^2 = (\nabla^2 u)\,r^2/4$, vì $\nabla^2 u = 4$.
:::

::: solution exr:pde-mean-check
Trên đường tròn, $x = 1 + r\cos\theta$ và $y = 2 + r\sin\theta$. Trung bình của $\cos\theta$ và $\sin\theta$ bằng không, còn trung bình của $\cos^2\theta$ và $\sin^2\theta$ bằng $\tfrac{1}{2}$. Vậy trung bình của $x^2$ là $1 + r^2/2$, và trung bình của $y^2$ là $4 + r^2/2$.

(a) Trung bình của $x^2 - y^2$ là $1 - 4 = -3$, với mọi $r$. Đó là $u(1, 2)$, như @eq:pde-mean-value khẳng định, vì $x^2 - y^2$ là hàm điều hòa.

(b) Trung bình của $x^2 + y^2$ là $5 + r^2$, lớn hơn $u(1, 2) = 5$.

(c) Phần dư là $r^2$. Ở đây $\nabla^2 u = 4$, nên phần dư bằng $(\nabla^2 u)\,r^2/4$. Hàm cong lên tính trung bình, như đáy cái bát, nằm trên giá trị tại tâm trên mọi đường tròn.
:::

::: hint exr:pde-hot-spot
Làm theo chứng minh của @eq:pde-mean-value, nhưng bây giờ $\iint \nabla^2 u\,\mathrm{d}A$ trên đĩa bán kính $r$ bằng $-f\pi r^2$. Rồi lấy tích phân $M'(r)$ từ $0$. Ở (b), $f = p/k$.
:::

::: answer exr:pde-hot-spot
(a) $M'(r) = -fr/2$, nên $M(r) = u(x_0, y_0) - fr^2/4$. (b) $p = \qty{1.5e6}{W/m^3}$.
:::

::: solution exr:pde-hot-spot
(a) Như trong @sec:pde-laplace, $M'(r) = (1/2\pi r)\iint \nabla^2 u\,\mathrm{d}A$, tích phân lấy trên đĩa bán kính $r$. Với $\nabla^2 u = -f$, tích phân bằng $-f\pi r^2$, nên $M'(r) = -fr/2$. Khi $r \to 0$, $M$ tiến tới $u(x_0, y_0)$. Lấy tích phân được $M(r) = u(x_0, y_0) - fr^2/4$. Nguồn nhiệt làm tâm nhô cao hơn trung bình xung quanh, và với $f = 0$ ta lại có quy tắc của @eq:pde-mean-value.

(b) Trong tấm mỏng có hai mặt cách nhiệt, nhiệt độ dừng tuân theo $\nabla^2 T = -p/k$ trong mặt phẳng, nên $f = p/k$. Tâm cao hơn trung bình $fr^2/4 = \qty{3}{K}$, nên
$$ p = \frac{4k \times \qty{3}{K}}{r^2} = \frac{4 \times \qty{50}{W/(m.K)} \times \qty{3}{K}}{(\qty{0.02}{m})^2} = \qty{1.5e6}{W/m^3} . $$
:::

::: answer exr:pde-count-conditions
(a) Phương trình sóng, hai điều kiện ban đầu, giá trị $u = 0$ ở mỗi đầu. (b) Phương trình truyền nhiệt, một, giá trị \qty{100}{°C} ở một đầu và thông lượng bằng không ở đầu kia. (c) Phương trình Laplace, không cần điều kiện nào, điều kiện hỗn hợp ở mỗi mặt. (d) Phương trình Laplace, không cần điều kiện nào, các giá trị trên mọi vách.
:::

::: solution exr:pde-count-conditions
(a) Sợi dây tuân theo phương trình sóng, cấp hai theo thời gian, nên cần hình dạng và vận tốc lúc đầu. Vận tốc bằng không, vì dây được thả ra từ trạng thái đứng yên. Hai đầu cố định là điều kiện giá trị. (b) Phương trình truyền nhiệt cần một phân bố lúc đầu, nhiệt độ phòng ở mọi nơi. Nước sôi giữ đầu của nó ở \qty{100}{°C}, điều kiện giá trị, và lớp xốp chặn thông lượng, điều kiện thông lượng. (c) Bức tường ở trạng thái dừng tuân theo phương trình Laplace và không cần điều kiện ban đầu. Mỗi mặt trao đổi nhiệt với không khí theo @eq:pde-robin, điều kiện hỗn hợp. (d) Thế điện trong vùng không có điện tích tuân theo phương trình Laplace. Các vách cố định giá trị của nó, và @sec:pde-conditions chứng tỏ rằng chúng xác định thế ở bên trong.
:::

::: answer exr:pde-wall-air
(b) $R = \qty{0.44278}{m^2 K/W}$ và $q = \qty{33.877}{W/m^2}$. Hai mặt ở \qty{15.765}{°C} và \qty{6.3551}{°C}. (c) Nó bằng $0{,}63$ của \qty{54}{W/m^2}, vì hai lớp không khí cộng thêm nhiệt trở của chúng.
:::

::: solution exr:pde-wall-air
(a) Ở trạng thái dừng, cùng thông lượng $q$ đi qua lớp không khí trong, bức tường và lớp không khí ngoài. Theo @eq:pde-robin, không khí trong phòng cao hơn mặt trong $q/h_\mathrm{in}$. Theo @ex:pde-wall, mặt trong cao hơn mặt ngoài $qL/k$. Mặt ngoài cao hơn không khí ngoài trời $q/h_\mathrm{out}$. Cộng ba độ giảm được $\qty{15}{K} = q\,(1/h_\mathrm{in} + L/k + 1/h_\mathrm{out}) = qR$.

(b) $R = 0{,}125 + 0{,}27778 + 0{,}04 = \qty{0.44278}{m^2 K/W}$, nên $q = \qty{15}{K}/R = \qty{33.877}{W/m^2}$. Mặt trong ở $\qty{20}{°C} - q/h_\mathrm{in} = \qty{20}{°C} - \qty{4.2346}{K} = \qty{15.765}{°C}$. Mặt ngoài ở $\qty{5}{°C} + q/h_\mathrm{out} = \qty{5}{°C} + \qty{1.3551}{K} = \qty{6.3551}{°C}$. Độ giảm qua tường là \qty{9.4103}{K}, và $qL/k$ cho cùng kết quả.

(c) Tỉ số là $33{,}877/54 = 0{,}62735$. @ex:pde-wall cố định hai mặt ở nhiệt độ không khí, như thể $h$ lớn vô hạn. Không khí thật nhận một phần độ giảm, nên phần còn lại qua lớp gạch ít hơn. Các tiếp tuyến trong @fig:pde-exr-wall-air chạm nhiệt độ không khí ở $k/h = \qty{9.0}{cm}$ và \qty{2.88}{cm} bên ngoài hai mặt, như @sec:pde-conditions đã nói.
:::

::: answer exr:pde-neumann
(a) Các thông lượng không cân bằng. (b) \qty{1.2346}{K/min}. (c) Lượng nhiệt trong tấm, tức nhiệt độ trung bình của nó tại một thời điểm.
:::

::: solution exr:pde-neumann
(a) Trạng thái dừng cần $\oint \partial T/\partial n\,\mathrm{d}s = 0$, nên nhiệt vào phải bằng nhiệt ra. Ở đây nhiệt vào nhiều hơn nhiệt ra \qty{1}{W}, nên nhiệt trong tấm tăng mãi.

(b) Tấm có khối lượng $\rho V = \qty{2700}{kg/m^3} \times \qty{2e-5}{m^3} = \qty{0.054}{kg}$, và nhiệt dung của nó là $C = \qty{0.054}{kg} \times \qty{900}{J/(kg.K)} = \qty{48.6}{J/K}$. Phần \qty{1}{W} dư làm nhiệt độ trung bình tăng với tốc độ $\qty{1}{W}/\qty{48.6}{J/K} = \qty{0.020576}{K/s}$, tức \qty{1.2346}{K/min}.

(c) Các trạng thái dừng sai khác nhau một hằng số, nên một con số là đủ để chọn: nhiệt độ tại một điểm, hoặc nhiệt độ trung bình. Khi các thông lượng cân bằng, nhiệt trong tấm không đổi. Vì thế nhiệt độ trung bình lúc đầu cố định nhiệt độ trung bình ở mọi thời điểm về sau.
:::

::: hint exr:pde-backward-ripple
Ngược thời gian, mode $\sin(n\pi x/L)$ tăng theo $e^{n^2\pi^2 s}$. Đặt $0{,}001\,e^{100\pi^2 s} = e^{\pi^2 s}$ và lấy logarit.
:::

::: answer exr:pde-backward-ripple
(a) $s = \ln 1000/(99\pi^2) = 0{,}0070697$. (b) \qty{5655.8}{s}, tức \qty{1.5710}{h}. (c) Gợn sóng trong dữ liệu quá nhỏ để đo được, nhưng lùi một giờ nó đã bằng \qty{8.1}{\%} đáp số. Trước hai giờ nó lớn hơn chỗ lồi, nên đáp số ấy không thể tin được.
:::

::: solution exr:pde-backward-ripple
(a) Xuôi thời gian, mode $n$ tắt dần theo $e^{-n^2\pi^2 s}$, nên ngược thời gian nó tăng theo $e^{n^2\pi^2 s}$. Mode chính là $e^{\pi^2 s}$ và gợn sóng là $0{,}001\,e^{100\pi^2 s}$. Chúng bằng nhau khi $e^{99\pi^2 s} = 1000$, tức tại $s = \ln 1000/(99\pi^2) = 6{,}90776/977{,}091 = 0{,}0070697$.

(b) $t = sL^2/D = 0{,}0070697 \times (\qty{0.02}{m})^2/(\qty{5e-10}{m^2/s}) = \qty{5655.8}{s} = \qty{1.5710}{h}$.

(c) Lùi một giờ, tại $s = 0{,}0045$, gợn sóng đã bằng \qty{8.1}{\%} chỗ lồi, gấp 81 lần tỉ lệ hiện nay. Mọi nhiễu \qty{0.1}{\%} ở $n = 10$ cũng sẽ như vậy, và các gợn mịn hơn còn tăng nhanh hơn nữa. Dữ liệu hiện nay không thể xác định phân bố của hai giờ trước, và đó chính là ý nghĩa của bài toán không đặt chỉnh.
:::
