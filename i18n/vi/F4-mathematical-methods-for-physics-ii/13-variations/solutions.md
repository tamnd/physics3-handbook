---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/13-variations/solutions.md
source_hash: "1fd61b40"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:var-ready
1. $\sqrt{1 + (m + u)^2} \approx \sqrt{1 + m^2} + \dfrac{m}{\sqrt{1 + m^2}}\,u + \dfrac{1}{2(1 + m^2)^{3/2}}\,u^2$. Với $m = 0{,}5$, ba hệ số là $1{,}118$, $0{,}447$ và $0{,}358$.
2. $\int_0^1 x^2\eta'\,\mathrm{d}x = \bigl[x^2\eta\bigr]_0^1 - \int_0^1 2x\,\eta\,\mathrm{d}x$, và số hạng trong ngoặc vuông bằng không vì $\eta$ bằng không ở cả hai đầu. Vì $\int_0^1 x\sin\pi x\,\mathrm{d}x = 1/\pi$, giá trị cần tìm là $-2/\pi = -0{,}637$.
3. $\partial F/\partial y = \sqrt{1 + p^2} = 1{,}25$ và $\partial F/\partial p = yp/\sqrt{1 + p^2} = 2\times 0{,}75/1{,}25 = 1{,}2$.
4. $\mathrm{d}y/\sqrt{y^2 - 1} = \mathrm{d}x$ cho $\operatorname{arcosh} y = x + c$. Với $y = \cosh x$ thì $y' = \sinh x = \sqrt{\cosh^2 x - 1}$.
5. $v = \sqrt{2g\times\qty{1.0}{m}} = \qty{4.43}{m/s}$, dù máng có hình dạng nào.
:::

::: answer chk:var-functionals
1. $L[r] = \int\sqrt{r^2 + r'^2}\,\mathrm{d}\theta$, với $r' = \mathrm{d}r/\mathrm{d}\theta$.
2. Ở đây $y = hx/X$ và $y' = h/X$, nên $T = \sqrt{(X^2 + h^2)/(2ghX)}\int_0^X x^{-1/2}\,\mathrm{d}x = \sqrt{(X^2 + h^2)/(2ghX)}\times 2\sqrt{X} = \sqrt{2(X^2 + h^2)/(gh)}$. Với $X = \qty{2.0}{m}$ và $h = \qty{1.0}{m}$, kết quả là \qty{1.01}{s}.
3. Mọi máng trong cuộc đua đều nối cùng một điểm xuất phát với cùng một điểm cuối, nên đường đi đã thay đổi cũng phải như vậy. Một thay đổi làm dời điểm cuối sẽ đem so những cuộc đua có đích khác nhau.
:::

::: answer chk:var-euler-lagrange
1. $2y - 2y'' = 0$, nên $y'' = y$, với các nghiệm $y = A\cosh x + B\sinh x$.
2. $F$ không chứa $x$, nên dùng được @eq:var-first-integral-x: $y\sqrt{1 + y'^2} - yy'^2/\sqrt{1 + y'^2} = y/\sqrt{1 + y'^2} = C$.
3. $\partial^2F/\partial y'^2 = (2gy)^{-1/2}(1 + y'^2)^{-3/2}$. Đại lượng này dương ở mọi chỗ có $y > 0$, nên điều kiện Legendre được thỏa mãn trên mọi máng nằm dưới điểm xuất phát.
:::

::: answer chk:var-brachistochrone
1. $\mathrm{d}x/\mathrm{d}\phi = R(1 - \cos\phi)$ và $\mathrm{d}y/\mathrm{d}\phi = R\sin\phi$, nên $y' = \sin\phi/(1 - \cos\phi)$ và $1 + y'^2 = 2(1 - \cos\phi)/(1 - \cos\phi)^2 = 2/(1 - \cos\phi)$. Khi đó $y(1 + y'^2) = R(1 - \cos\phi)\times 2/(1 - \cos\phi) = 2R$.
2. $\pi\sqrt{\qty{1.0}{m}/\qty{9.81}{m/s^2}} = \qty{1.00}{s}$. Điểm thấp nhất cách $\pi R = \qty{3.14}{m}$ theo phương ngang và thấp hơn $2R = \qty{2.0}{m}$.
3. Máng rơi thẳng đứng cho tới khi hạt có đủ tốc độ, và lúc ấy hạt chưa tiến được chút nào theo phương ngang. Nó còn phải đi thêm \qty{2.0}{m}. Đường cycloid chuyển sang hướng ngang ngay khi hạt bắt đầu chạy, và quãng đường của nó là \qty{2.45}{m} so với \qty{3.0}{m}.
:::

::: answer chk:var-constraints
1. Với $f = x^2 + y^2$ và $g = x + 2y$, điều kiện $\nabla f = \lambda\nabla g$ cho $2x = \lambda$ và $2y = 2\lambda$. Khi đó $\lambda/2 + 2\lambda = 5$, nên $\lambda = 2$ và điểm cần tìm là $(1, 2)$, với $x^2 + y^2 = 5$. Với đường thẳng $x + 2y = c$, giá trị nhỏ nhất là $c^2/5$, có tốc độ thay đổi tại $c = 5$ bằng $2c/5 = 2 = \lambda$.
2. $Z' = \sinh(x/a)$, nên $\sqrt{1 + Z'^2} = \cosh(x/a)$ và $Z/\sqrt{1 + Z'^2} = a$.
3. Ràng buộc cố định một con số, là chiều dài của cả sợi xích, chứ không cố định một giá trị tại mỗi $x$. Trong các bước của @sec:var-constraints, $\lambda$ được xác định bởi một thay đổi duy nhất $\eta_2$, chung cho cả đường đi.
:::

::: answer chk:var-fermat
1. $\sin\theta_\text{không khí} = 1{,}333\times\sin 40^\circ = 0{,}857$, nên tia ló ra lệch $59{,}0^\circ$ so với phương thẳng đứng.
2. Tại mặt nước, góc so với phương thẳng đứng là $90^\circ - \alpha$, nên @eq:var-ray-layers có dạng $n\sin\theta = C$ ở cả hai phía. Trong không khí $n = 1$ và $\sin\theta$ không vượt quá $1$, nên $C \le 1$. Trong nước, điều này đòi hỏi $\sin\theta \le 1/1{,}333 = 0{,}750$, tức là $\theta \le 48{,}6^\circ$.
3. Thời gian dừng tại điểm thật, nên gần đó độ thay đổi tăng theo bình phương độ dời. Dời gấp đôi thì độ thay đổi gấp bốn, khoảng \qty{24}{ps}. Chương trình cho \qty{25}{ps}.
:::

::: answer chk:var-action
1. $\partial L/\partial x = -kx$ và $\partial L/\partial\dot x = m\dot x$, nên phương trình là $m\ddot x = -kx$. Hàm $L$ không chứa $t$, nên @eq:var-first-integral-x cho $L - \dot x\,\partial L/\partial\dot x = -\bigl(\tfrac12 m\dot x^2 + \tfrac12 kx^2\bigr) = C$: năng lượng không đổi.
2. Với góc quay $0{,}50$ trong \qty{0.40}{s}, chuyển động quay đều có phần động năng nhỏ nhất, \qty{62.5}{mJ.s} so với \qty{67.0}{mJ.s}. Nhưng nó ở chỗ thấp lâu hơn, nên phần thế năng bị trừ đi ít hơn, \qty{32.3}{mJ.s} so với \qty{40.7}{mJ.s}. Chuyển động thật vội lên chỗ có thế năng lớn. Phần nó thu được ở đó nhiều hơn cái giá phải trả cho tốc độ.
3. Sau nửa chu kì, $t_1 = \pi\sqrt{\ell/g} = \pi\sqrt{\qty{0.25}{m}/\qty{9.81}{m/s^2}} = \qty{0.502}{s}$.
:::

::: answer chk:var-race-lab
1. So với khi trượt, các thời gian tăng $\sqrt{5/3} = 1{,}291$ lần: \qty{0.658}{s} trên đường cycloid và \qty{0.824}{s} trên máng thẳng. Tỉ số vẫn là $1{,}253$.
2. Trên máng có hình dạng cố định, mọi tốc độ đều tỉ lệ với $\sqrt{g}$, nên mọi thời gian tỉ lệ với $1/\sqrt{g}$. Hai thời gian đổi cùng một hệ số, và tỉ số của chúng giữ nguyên.
3. Viên bi lăn xuống máng thẳng dài $L$, cao $H$ mất thời gian $t = L\sqrt{2{,}8/(gH)}$. Với $H = \qty{0.39}{m}$ thay cho \qty{0.40}{m}, $L$ giảm \qty{0.5}{\%} còn $1/\sqrt{H}$ tăng \qty{1.3}{\%}. Thời gian tăng \qty{0.8}{\%}, từ \qty{0.756}{s} lên \qty{0.761}{s}, tức khoảng \qty{6}{ms}.
:::

## Phần mở đầu

::: answer exr:var-predict-check
(a) \qty{1.01}{s} và \qty{0.903}{s}. (b) $\theta_\text{cuối} = 126{,}9^\circ$, tích phân bằng $3{,}290$, và thời gian là \qty{0.830}{s}. (c) Cung tròn, máng rơi, máng thẳng. Đường cycloid, \qty{0.806}{s}, thắng cả ba.
:::

::: solution exr:var-predict-check
(a) Máng thẳng dài \qty{2.24}{m}, với gia tốc $g\times 1/\sqrt 5 = \qty{4.39}{m/s^2}$, nên $t = \sqrt{2\times 2{,}24/4{,}39}\ \unit{s} = \qty{1.01}{s}$. Đoạn rơi mất $\sqrt{2\times\qty{1.0}{m}/g} = \qty{0.452}{s}$, rồi hạt chạy \qty{2.0}{m} với tốc độ \qty{4.43}{m/s} trong \qty{0.452}{s} nữa: tổng cộng \qty{0.903}{s}.

(b) Tính từ tâm, hạt ở $x = r(1 - \cos\theta)$, $y = r\sin\theta$, nên mỗi đoạn cung dài $r\,\mathrm{d}\theta$ và tốc độ là $\sqrt{2gr\sin\theta}$. Tỉ số của chúng là $\sqrt{r/2g}\,\mathrm{d}\theta/\sqrt{\sin\theta}$. Điểm cuối có $x = \qty{2.0}{m}$, nên $\cos\theta_\text{cuối} = -0{,}6$ và $\theta_\text{cuối} = 126{,}9^\circ$, tức $2{,}214$ rađian. Khi đó $y = 1{,}25\times 0{,}8 = \qty{1.0}{m}$, đúng như phải thế. Với $\theta = u^2$, biểu thức dưới dấu tích phân $2u/\sqrt{\sin u^2}$ vẫn hữu hạn ở điểm xuất phát, và quy tắc trung điểm cho $3{,}290$. Thời gian là $\sqrt{1{,}25/19{,}62}\times 3{,}290\ \unit{s} = 0{,}2524\times 3{,}290\ \unit{s} = \qty{0.830}{s}$.

(c) Cung tròn, \qty{0.830}{s}, thắng máng rơi, \qty{0.903}{s}, và máng rơi thắng máng thẳng, \qty{1.01}{s}. Đường cycloid của @ex:var-cycloid, \qty{0.806}{s}, về đầu, như @fig:var-times cho thấy.
:::

## Mỗi đường đi một con số

::: answer exr:var-chords
(b) \qty{0.452}{s}. (c) Dây cung nhanh nhất kết thúc ở chỗ đường tròn nhỏ nhất có đỉnh ở điểm xuất phát tiếp xúc với đường thẳng.
:::

::: hint exr:var-chords
Góc nội tiếp chắn nửa đường tròn là góc vuông. Vì vậy dây cung, đường kính và đoạn nối đầu dây cung với điểm thấp nhất tạo thành một tam giác vuông.
:::

::: solution exr:var-chords
(a) Dây cung, đường kính thẳng đứng và đoạn nối đầu dây cung với điểm thấp nhất tạo thành một tam giác vuông tại đầu dây cung. Vì vậy dây cung dài $D\cos\alpha$. Dọc theo nó hạt có gia tốc $g\cos\alpha$, và $\tfrac12 g\cos\alpha\,t^2 = D\cos\alpha$ cho $t = \sqrt{2D/g}$. Thừa số $\cos\alpha$ bị triệt tiêu.

(b) $\sqrt{2\times\qty{1.0}{m}/\qty{9.81}{m/s^2}} = \qty{0.452}{s}$, đúng bằng thời gian rơi hết đường kính.

(c) Mọi dây cung tới cùng một đường tròn đều mất cùng thời gian, và đường tròn lớn hơn thì mất lâu hơn. Cho các đường tròn có đỉnh ở điểm xuất phát lớn dần, cho tới khi một đường tròn vừa chạm đường thẳng nghiêng. Dây cung tới tiếp điểm ấy là máng thẳng nhanh nhất tới đường thẳng. Bán kính tại tiếp điểm vuông góc với đường thẳng, nên dây cung thì không, trừ khi đường thẳng nằm ngang.
:::

::: answer exr:var-length-values
(a) $1{,}479$. (b) Dây cung dài $\sqrt 2 = 1{,}414$, ngắn hơn $0{,}065$. (c) \qty{0.639}{s}.
:::

::: solution exr:var-length-values
(a) $L = \int_0^1\sqrt{1 + 4x^2}\,\mathrm{d}x$. Với $2x = \sinh u$, tích phân trở thành $\tfrac12\int\cosh^2u\,\mathrm{d}u$, và kết quả là $\bigl[\tfrac12 x\sqrt{1 + 4x^2} + \tfrac14\operatorname{arsinh}2x\bigr]_0^1 = 1{,}1180 + 0{,}3609 = 1{,}4789$.

(b) Dây cung dài $\sqrt 2 = 1{,}4142$, nên parabol dài hơn $0{,}065$, khoảng $4{,}6$ phần trăm.

(c) Kết quả của @chk:var-functionals với $X = h = \qty{1.0}{m}$ cho $\sqrt{4/9{,}81}\ \unit{s} = \qty{0.639}{s}$.
:::

::: answer exr:var-trial-program
(a) $T = \int_0^{\sqrt 2} 2u\sqrt{(1 + y'^2)/(2gy)}\,\mathrm{d}u$, với $y$ và $y'$ lấy tại $x = u^2$. (c) $a = 0{,}52$, \qty{0.830}{s}, chậm hơn đường cycloid \qty{0.025}{s}, tức 3 phần trăm.
:::

::: hint exr:var-trial-program
Gần điểm xuất phát $y \approx (\tfrac12 + 2a)\,x$. Với $x = u^2$ thì $\mathrm{d}x = 2u\,\mathrm{d}u$, và thừa số $u$ triệt tiêu $1/\sqrt{x} = 1/u$ trong biểu thức dưới dấu tích phân.
:::

::: solution exr:var-trial-program
(a) Với $x = u^2$ thì $\mathrm{d}x = 2u\,\mathrm{d}u$, và $u$ chạy từ $0$ đến $\sqrt 2$. Gần điểm xuất phát $y \approx (\tfrac12 + 2a)u^2$, nên $2u/\sqrt{2gy}$ tiến tới $2/\sqrt{2g(\tfrac12 + 2a)}$, một số hữu hạn. Biểu thức dưới dấu tích phân theo $u$ không còn chỗ vô hạn, và quy tắc trung điểm hội tụ nhanh như với mọi hàm trơn.

(b) Với $N = 600$, chương trình cho $1{,}0096$, $0{,}8625$, $0{,}8302$ và $0{,}8808$ giây ứng với $a = 0$, $0{,}25$, $0{,}5$ và $1{,}0$; với $N = 1200$, bốn chữ số đầu vẫn giữ nguyên.

(c) Cho $a$ tăng từng bước $0{,}01$, thời gian nhỏ nhất là $0{,}8301$ tại $a = 0{,}52$. Đường cycloid mất $0{,}8056$, nên parabol tốt nhất chậm hơn \qty{0.025}{s}, tức 3 phần trăm. Không parabol nào bắt đầu thẳng đứng được, và nó phải trả giá cho điều đó.
:::

## Phương trình Euler-Lagrange

::: answer exr:var-el-sinh
(a) $y = \sinh x/\sinh 1$. (b) $1{,}313$. (c) $4/3 = 1{,}333$.
:::

::: solution exr:var-el-sinh
(a) Phương trình là $y'' = y$, với các nghiệm $A\cosh x + B\sinh x$. Điều kiện $y(0) = 0$ cho $A = 0$, và $y(1) = 1$ cho $B = 1/\sinh 1$.

(b) $y'^2 + y^2 = (\cosh^2x + \sinh^2x)/\sinh^21 = \cosh 2x/\sinh^21$, nên $J = \sinh 2/(2\sinh^21) = \cosh 1/\sinh 1 = \coth 1 = 1{,}313$.

(c) $\int_0^1(1 + x^2)\,\mathrm{d}x = 4/3 = 1{,}333$, lớn hơn $0{,}020$.

(d) $\partial^2F/\partial y'^2 = 2 > 0$, nên điều kiện Legendre được thỏa mãn. Khai triển đầy đủ, $J[y + \varepsilon\eta] = J[y] + 2\varepsilon\int(y'\eta' + y\eta)\,\mathrm{d}x + \varepsilon^2\int(\eta'^2 + \eta^2)\,\mathrm{d}x$. Tích phân từng phần, tích phân ở giữa bằng $\int(y - y'')\eta\,\mathrm{d}x = 0$. Tích phân cuối dương với mọi $\eta$ khác không, nên mọi thay đổi đều làm $J$ lớn lên.
:::

::: answer exr:var-can-helix
(b) \qty{15.5}{cm}. (c) \qty{18.1}{cm} và \qty{21.9}{cm}.
:::

::: solution exr:var-can-helix
(a) Một bước $\mathrm{d}\theta$ quanh lon đưa con kiến sang ngang $R\,\mathrm{d}\theta$ và lên cao $z'\,\mathrm{d}\theta$, nên $L = \int_0^\pi\sqrt{R^2 + z'^2}\,\mathrm{d}\theta$. Biểu thức dưới dấu tích phân không chứa $z$. Vậy theo lối tắt thứ nhất của @sec:var-euler-lagrange, $\partial F/\partial z' = z'/\sqrt{R^2 + z'^2}$ là hằng số, và do đó $z'$ cũng vậy. Độ cao tăng đều theo góc: đó là một đường xoắn ốc.

(b) $\sqrt{(\pi R)^2 + h^2} = \sqrt{10{,}37^2 + 11{,}5^2}\ \unit{cm} = \qty{15.5}{cm}$.

(c) Lên rồi băng qua nắp: $11{,}5 + 6{,}6 = \qty{18.1}{cm}$. Nửa vòng vành rồi lên: $10{,}37 + 11{,}5 = \qty{21.9}{cm}$.

(d) Trải phẳng ra, nửa mặt bên mà con kiến đi qua là một hình chữ nhật rộng \qty{10.37}{cm}, cao \qty{11.5}{cm}. Đường xoắn ốc là đường chéo của nó, đoạn thẳng nối hai góc. Cuộn tờ giấy lại không làm nó giãn ra, nên độ dài trên lon cũng là độ dài trên tờ giấy phẳng.
:::

::: answer exr:var-polar-line
(c) Đường thẳng cách gốc tọa độ một khoảng $C$, có điểm gần gốc nhất nằm theo hướng $\theta_0$.
:::

::: solution exr:var-polar-line
(a) $F - r'\,\partial F/\partial r' = \sqrt{r^2 + r'^2} - r'^2/\sqrt{r^2 + r'^2} = r^2/\sqrt{r^2 + r'^2} = C$.

(b) Với $r = C\sec(\theta - \theta_0)$ thì $r' = C\sec(\theta - \theta_0)\tan(\theta - \theta_0)$, nên $r^2 + r'^2 = C^2\sec^4(\theta - \theta_0)$ và $r^2/\sqrt{r^2 + r'^2} = C^2\sec^2/(C\sec^2) = C$.

(c) Hệ thức $r\cos(\theta - \theta_0) = C$ nói rằng hình chiếu của vectơ vị trí lên hướng $\theta_0$ luôn bằng $C$. Đó là một đường thẳng vuông góc với hướng ấy, cách gốc tọa độ một khoảng $C$.
:::

::: answer exr:var-second-n2
(a) $3{,}53\,\varepsilon^2$, với $\varepsilon$ tính bằng mét. (b) Gấp bốn lần giá trị của một bướu, $0{,}883\,\varepsilon^2$.
:::

::: solution exr:var-second-n2
(a) Bây giờ $\eta' = \pi\cos\pi x$, và $\int_0^2\cos^2\pi x\,\mathrm{d}x = 1$. Vậy $L(\varepsilon) - L(0) = \tfrac12\varepsilon^2\pi^2/1{,}25^{3/2} = 3{,}53\,\varepsilon^2$.

(b) Với cùng độ cao, hai bướu có độ dốc gấp đôi, mà phần dài thêm tỉ lệ với bình phương độ dốc, $\eta'^2$: gấp bốn lần.

(c) Những chỗ uốn có độ dốc nhỏ nhất, tức là một bướu thoải trải trên cả máng. Với $\sin(n\pi x/2)$, phần dài thêm tăng theo $n^2$.
:::

::: answer exr:var-soap-film
(b) $a = \qty{3.73}{cm}$ và $a = \qty{1.76}{cm}$. (c) \qty{175.0}{cm^2} và \qty{180.2}{cm^2}. (d) \qty{157.1}{cm^2}, nhỏ hơn cả hai. (e) Khoảng cách lớn nhất là $1{,}3255R$.
:::

::: hint exr:var-soap-film
Biểu thức dưới dấu tích phân $y\sqrt{1 + y'^2}$ giống của sợi xích treo, chỉ không có nhân tử. Với câu (e), đặt $u = x_0/a$; khi đó $x_0/R = u/\cosh u$, và cần tìm giá trị lớn nhất của biểu thức này.
:::

::: solution exr:var-soap-film
(a) Một dải màng giữa $x$ và $x + \mathrm{d}x$ là một vành bán kính $y$, bề rộng $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$, nên diện tích của nó là $2\pi y\,\mathrm{d}s$. Biểu thức dưới dấu tích phân không chứa $x$, và @eq:var-first-integral-x cho $y/\sqrt{1 + y'^2} = a$, như với sợi xích: $y = a\cosh(x/a)$, một mặt catenoit.

(b) Màng phải có bán kính \qty{5.0}{cm} tại $x = \pm\qty{3.0}{cm}$. Hàm $a\cosh(3/a)$ lớn khi $a$ nhỏ và khi $a$ lớn, với giá trị nhỏ nhất $4{,}53$ tại $a = 2{,}50$. Nó cắt mức $5$ hai lần, tại $a = 1{,}759$ và $3{,}725$.

(c) $\pi\times 3{,}725\times(6 + 3{,}725\sinh 1{,}611)\ \unit{cm^2} = \qty{175.0}{cm^2}$ và $\pi\times 1{,}759\times(6 + 1{,}759\sinh 3{,}411)\ \unit{cm^2} = \qty{180.2}{cm^2}$.

(d) $2\pi\times 5^2\ \unit{cm^2} = \qty{157.1}{cm^2}$. Hai màng phẳng có diện tích nhỏ hơn cả hai mặt catenoit. Mặt catenoit rộng là cực tiểu so với các mặt lân cận, nên màng có hình dạng ấy đứng yên được, nhưng diện tích của nó không nhỏ nhất trong mọi mặt. Mặt hẹp thậm chí không phải cực tiểu địa phương: màng có hình dạng ấy sẽ co lại ở eo và đứt. Một mặt dừng không nhất thiết có diện tích nhỏ nhất.

(e) Với $u = x_0/a$, điều kiện ở hai đầu là $x_0/R = u/\cosh u$. Biểu thức này lớn nhất khi $\tanh u = 1/u$, tại $u = 1{,}1997$, và giá trị lớn nhất là $0{,}6627$. Vậy khoảng cách $2x_0$ không vượt quá $1{,}3255R$. Kéo hai vòng ra xa hơn nữa thì màng vỡ thành hai màng phẳng.
:::

## Đường trượt nhanh nhất

::: answer exr:var-cycloid-11
(a) $\phi = 2{,}412$, tức $138{,}2^\circ$, và $R = \qty{0.573}{m}$. (b) \qty{0.583}{s} so với \qty{0.639}{s}. (c) Không; máng gặp điểm cuối dưới phương ngang $20{,}9^\circ$.
:::

::: solution exr:var-cycloid-11
(a) Bây giờ $(\phi - \sin\phi)/(1 - \cos\phi) = 1$, nhỏ hơn $\pi/2$, nên $\phi < \pi$. Phương pháp chia đôi cho $\phi = 2{,}412$, và $R = \qty{1.0}{m}/(1 - \cos\phi) = \qty{0.573}{m}$.

(b) $t = 2{,}412\times\sqrt{0{,}573/9{,}81}\ \unit{s} = \qty{0.583}{s}$. Theo @chk:var-functionals, dây cung mất $\sqrt{2(1 + 1)/9{,}81}\ \unit{s} = \qty{0.639}{s}$.

(c) Vì $\phi < \pi$, hạt tới đích trước điểm thấp nhất, khi vẫn đang đi xuống. Độ dốc tại đó là $\sin\phi/(1 - \cos\phi) = \cot(\phi/2) = 0{,}382$, ứng với góc $20{,}9^\circ$.
:::

::: answer exr:var-climb
(a) \qty{0.084}{s}. (b) \qty{4.50}{m/s} và \qty{4.43}{m/s}. (c) Sau \qty{0.721}{s}.
:::

::: solution exr:var-climb
(a) Theo @eq:var-cycloid-time, $(3{,}508 - \pi)\times\sqrt{0{,}517/9{,}81}\ \unit{s} = 0{,}367\times 0{,}2296\ \unit{s} = \qty{0.084}{s}$.

(b) Ở độ sâu \qty{1.034}{m}, tốc độ là $\sqrt{2\times 9{,}81\times 1{,}034}\ \unit{m/s} = \qty{4.50}{m/s}$; ở điểm cuối, thấp hơn \qty{1.0}{m}, tốc độ là \qty{4.43}{m/s}. Trên đoạn leo ngắn, hạt hầu như không chậm lại.

(c) Theo @eq:var-tautochrone, thời gian tới điểm thấp nhất là \qty{0.721}{s} từ bất kì điểm xuất phát nào, kể cả từ độ sâu \qty{0.90}{m}.
:::

::: answer exr:var-huygens-clock
(b) $R = \qty{0.248}{m}$ và $4R = \qty{0.994}{m}$. (c) Khoảng \qty{650}{s}, tức 11 phút mỗi ngày.
:::

::: solution exr:var-huygens-clock
(a) Một dao động đi từ một biên xuống điểm thấp nhất, sang biên kia, rồi quay về theo đường cũ: bốn phần tư, mỗi phần mất $\pi\sqrt{R/g}$. Vậy chu kì là $4\pi\sqrt{R/g} = 2\pi\sqrt{4R/g}$, bằng chu kì dao động nhỏ của con lắc đơn dài $4R$.

(b) $4\pi\sqrt{R/g} = \qty{2.0}{s}$ cho $R = g/4\pi^2 = \qty{0.248}{m}$, và $4R = \qty{0.994}{m}$, đúng bằng chiều dài con lắc giây.

(c) Với $\theta_0 = 20^\circ = 0{,}349$, chu kì dài hơn $1 + 0{,}349^2/16 = 1{,}0076$ lần. Trong một ngày \qty{86400}{s}, đồng hồ chỉ đếm được $86400/1{,}0076$ chu kì, nên nó chậm $86400\times(1 - 1/1{,}0076) = \qty{653}{s}$, khoảng 11 phút. Đồng hồ cycloid giữ nhịp dù biên độ thế nào.
:::

::: hint exr:var-huygens-clock
Một chu kì trọn vẹn bằng bốn lần thời gian đi từ một biên tới điểm thấp nhất.
:::

## Ràng buộc

::: answer exr:var-fence
(a) Hình vuông cạnh \qty{5}{m}, diện tích \qty{25}{m^2}. (b) $\lambda = \qty{2.5}{m}$. (c) \qty{10}{m} dọc tường và \qty{5}{m} vuông góc với tường, diện tích \qty{50}{m^2}.
:::

::: solution exr:var-fence
(a) Với $A = xy$ và $P = 2x + 2y = 20$, điều kiện $\nabla A = \lambda\nabla P$ cho $y = 2\lambda$ và $x = 2\lambda$. Vậy $x = y = \qty{5}{m}$ và $A = \qty{25}{m^2}$.

(b) $\lambda = \qty{2.5}{m}$. Với chu vi $P$ bất kì, diện tích lớn nhất là $P^2/16$, có tốc độ thay đổi $P/8 = \qty{2.5}{m^2}$ cho mỗi mét rào tại $P = \qty{20}{m}$. Thêm một mét rào được thêm khoảng \qty{2.5}{m^2}: $21^2/16 - 25 = 2{,}56$.

(c) Gọi $x$ là cạnh dọc tường, ta có $x + 2y = 20$. Khi đó $y = \lambda$ và $x = 2\lambda$, nên $4\lambda = 20$, $\lambda = 5$, $x = \qty{10}{m}$, $y = \qty{5}{m}$ và $A = \qty{50}{m^2}$. Chuồng là nửa hình vuông cạnh \qty{10}{m}, tức hình vuông quây bằng $40$ mét rào bị bức tường cắt đôi.
:::

::: answer exr:var-power-line
(a) $a = \qty{1251}{m}$. (b) \qty{200.213}{m}. (c) \qty{4.0004}{m}, nhiều hơn \qty{0.43}{mm}.
:::

::: solution exr:var-power-line
(a) Độ võng là $a\cosh(100/a) - a = 4{,}0$, tính bằng mét. Với dây võng ít, nó gần bằng $100^2/2a$, cho giá trị ban đầu $a \approx \qty{1250}{m}$; phương pháp chia đôi cho $a = \qty{1250.7}{m}$.

(b) $2a\sinh(100/a) = \qty{200.213}{m}$, dài hơn khoảng cách giữa hai cột \qty{21}{cm}.

(c) Parabol có cùng chiều dài võng \qty{4.0004}{m}, nhiều hơn chưa tới nửa milimét.

(d) Ở đây $x/a$ không vượt quá $0{,}08$. Đường dây xích $a\cosh(x/a)$ khác $a + x^2/2a$ một số hạng $x^4/24a^3$, chừng \qty{2}{mm} ở hai đầu khoảng cột, tức một phần hai nghìn độ võng. Với sợi xích của @ex:var-chain, $x/a$ lên tới $1{,}35$, và số hạng ấy không còn nhỏ.
:::

::: answer exr:var-short-chain
(a) $a = \qty{0.470}{m}$, độ võng \qty{0.292}{m}. (b) \qty{0.296}{m}. (c) Nhỏ hơn: \qty{4.0}{mm}, bằng $1{,}4$ phần trăm độ võng, so với $1{,}9$ phần trăm.
:::

::: solution exr:var-short-chain
(a) $2a\sinh(0{,}5/a) = 1{,}2$, hay với $u = 0{,}5/a$ thì $\sinh u = 1{,}2u$. Phương pháp chia đôi cho $u = 1{,}065$, $a = \qty{0.470}{m}$ và độ võng $a\cosh u - a = \qty{0.292}{m}$.

(b) Cũng chia đôi như vậy cho $z = kx^2$, ta được $k = \qty{1.185}{m^{-1}}$ và độ võng $k\times 0{,}5^2 = \qty{0.296}{m}$.

(c) Độ chênh là \qty{4.0}{mm}, bằng $1{,}4$ phần trăm độ võng; với sợi xích của @ex:var-chain, độ chênh là \qty{1.1}{cm}, bằng $1{,}9$ phần trăm. Sợi xích này võng ít hơn, $u = 1{,}07$ so với $1{,}35$, và xích càng võng ít thì càng gần parabol.
:::

::: answer exr:var-loop-tension
(b) \qty{63}{cm}, một đường tròn bán kính \qty{10}{cm}.
:::

::: solution exr:var-loop-tension
(a) Cắt đường tròn theo một đường kính. Màng kéo mỗi đoạn của nửa vòng ra ngoài với lực $2\gamma$ trên mỗi đơn vị dài. Các thành phần của những lực kéo ấy vuông góc với đường kính cộng lại thành $2\gamma\times 2r$. Hai đầu cắt của sợi chỉ giữ nửa vòng lại bằng lực $2T$. Vậy $T = 2\gamma r$.

(b) $r = T/2\gamma = \qty{0.0050}{N}/\qty{0.050}{N/m} = \qty{0.10}{m}$, ứng với vòng chỉ dài $2\pi r = \qty{63}{cm}$.

(c) Một đoạn chỉ ngắn $\mathrm{d}s$ bị kéo ra ngoài với lực $2\gamma\,\mathrm{d}s$. Lực căng ở hai đầu giữ nó lại, và hai đầu lệch hướng nhau một góc $\mathrm{d}s/\rho$, với $\rho$ là bán kính cong. Điều kiện cân bằng là $T/\rho = 2\gamma$. Màng không kéo được dọc sợi chỉ, nên $T$ như nhau trên cả vòng, và $\rho$ cũng vậy: vòng chỉ chỉ có thể nằm yên khi là một đường tròn.
:::

## Ánh sáng đi theo đường nhanh nhất

::: answer exr:var-pool-torch
(a) Cách điểm ngay trên đèn \qty{0.87}{m}, ló ra dưới góc $41{,}8^\circ$. (b) \qty{1.50}{m}, ló ra dưới góc $70{,}5^\circ$. (c) $48{,}6^\circ$. (d) \qty{1.70}{m}.
:::

::: solution exr:var-pool-torch
(a) Chùm sáng đi lên \qty{1.5}{m} theo hướng lệch $30^\circ$ so với phương thẳng đứng. Vậy nó gặp mặt nước cách điểm ngay trên đèn $1{,}5\tan 30^\circ\ \unit{m} = \qty{0.866}{m}$. Định luật khúc xạ cho $\sin\theta_\text{không khí} = 1{,}333\times 0{,}500 = 0{,}667$, nên $\theta_\text{không khí} = 41{,}8^\circ$.

(b) $1{,}5\tan 45^\circ\ \unit{m} = \qty{1.50}{m}$, và $\sin\theta_\text{không khí} = 1{,}333\times 0{,}707 = 0{,}943$, nên $\theta_\text{không khí} = 70{,}5^\circ$. Chùm sáng ló ra gần như nằm ngang.

(c) Chùm sáng chỉ ló ra được khi $1{,}333\sin\theta \le 1$, tức là tới $\theta = 48{,}6^\circ$, như trong @chk:var-fermat.

(d) Mọi tia ló ra đều gặp mặt nước trong phạm vi $1{,}5\tan 48{,}6^\circ\ \unit{m} = \qty{1.70}{m}$ quanh điểm ngay trên đèn. Ngoài hình tròn ấy, mặt nước hắt ánh sáng trở xuống như một tấm gương.
:::

::: answer exr:var-round-mirror
(b) Tại $\varphi = 0$, độ dài là $2R = \qty{2.000}{m}$, và tại $\varphi = 90^\circ$, độ dài là $2\sqrt{R^2 + d^2} = \qty{2.236}{m}$. (c) Đường qua điểm cao nhất dài hơn các đường lân cận: \qty{2.189}{m} tại $60^\circ$ và \qty{2.231}{m} tại $80^\circ$.
:::

::: hint exr:var-round-mirror
Các điểm có cùng tổng $AP + PB$ nằm trên đường elip nhận $A$ và $B$ làm tiêu điểm. So sánh độ cong của đường elip và của gương tại điểm cao nhất.
:::

::: solution exr:var-round-mirror
(a) Đặt tâm ở gốc tọa độ, $A$ tại $(-d, 0)$, $B$ tại $(d, 0)$ và $P$ tại $(R\cos\varphi, R\sin\varphi)$. Khi đó $PB^2 = (R\cos\varphi - d)^2 + R^2\sin^2\varphi = R^2 + d^2 - 2Rd\cos\varphi$, còn $AP^2$ có số hạng $+2Rd\cos\varphi$.

(b) Đạo hàm là
$$ L'(\varphi) = Rd\sin\varphi\left(\frac{1}{PB} - \frac{1}{AP}\right) . $$
Nó bằng không khi $\sin\varphi = 0$, tại $\varphi = 0$ và $180^\circ$, và khi $AP = PB$, tại $\varphi = 90^\circ$ và $270^\circ$. Tại $\varphi = 0$, độ dài là $(R - d) + (R + d) = 2R = \qty{2.000}{m}$: đường thẳng đi dọc đường kính rồi quay lại. Tại $\varphi = 90^\circ$, độ dài là $2\sqrt{R^2 + d^2} = \qty{2.236}{m}$.

(c) Tại điểm cao nhất $P = (0, R)$, pháp tuyến của gương là bán kính, nằm theo phương thẳng đứng. Do đối xứng, $AP$ và $PB$ hợp với pháp tuyến cùng một góc, $\arctan(d/R) = 26{,}6^\circ$, nên định luật phản xạ được thỏa mãn. Lấy đạo hàm thêm một lần rồi đặt $\varphi = 90^\circ$, tại đó $\cos\varphi = 0$ và $AP = PB = \sqrt{R^2 + d^2}$:
$$ L''(90^\circ) = -\frac{2R^2d^2}{(R^2 + d^2)^{3/2}} = -0.358\ \unit{m} . $$
Đạo hàm bậc hai âm, nên độ dài đạt cực đại: tại $60^\circ$ nó là \qty{2.189}{m}, tại $80^\circ$ là \qty{2.231}{m}. Ngược lại, tại $\varphi = 0$ thì $L'' = Rd\,(1/(R - d) - 1/(R + d)) = \qty{0.667}{m}$ dương, ứng với cực tiểu.

(d) Đường elip có tiêu điểm $A$, $B$ và đi qua điểm cao nhất có các bán trục $\sqrt{R^2 + d^2} = \qty{1.118}{m}$ và $R = \qty{1.0}{m}$. Tại điểm cao nhất, nó cong với bán kính $1{,}118^2/1{,}0\ \unit{m} = \qty{1.25}{m}$, thoải hơn gương. Vì vậy ở hai bên $P$, gương nằm trong đường elip, và mọi đường đi lân cận đều ngắn hơn. Ánh sáng vẫn đi qua $P$, vì định luật phản xạ đúng tại đó. Một nguyên lí đòi đường ngắn nhất sẽ bỏ sót đường đi này, nên nguyên lí Fermat phải nói là dừng.
:::

::: answer exr:var-bernoulli-layers
(c) \qty{0.673}{s} với $N = 8$, \qty{0.704}{s} với $N = 64$ và \qty{0.715}{s} với $N = 512$, đều dưới \qty{0.721}{s}. (d) Tốc độ ở giữa lớp trên cùng lớn hơn nhiều so với tốc độ trung bình trong lớp ấy.
:::

::: hint exr:var-bernoulli-layers
Trong lớp thứ $i$, dày $h = 2R/N$, lấy $v_i = \sqrt{2g(i - \tfrac12)h}$. Với $\sin\theta_i = qv_i$, tia tiến theo phương ngang một đoạn $h\tan\theta_i$ và mất thời gian $h/(v_i\cos\theta_i)$. Chia đôi khoảng giá trị của $q$ cho tới khi tổng các bước bằng $\pi R$.
:::

::: solution exr:var-bernoulli-layers
(a) Với $n = k/\sqrt{y}$, @eq:var-ray-layers trở thành $k\cos\alpha/\sqrt{y} = C$. Bình phương lên và thay $\cos^2\alpha = 1/(1 + y'^2)$: $y(1 + y'^2) = k^2/C^2$, một hằng số. Gọi hằng số ấy là $2R$, ta được @eq:var-brach-first.

(b) Với một $q$ cho trước, tia đi xuống qua từng lớp với $\sin\theta_i = qv_i$, và tổng các $h\tan\theta_i$ cho biết nó dừng ở đâu theo phương ngang. Giá trị $q$ lớn hơn làm tia nghiêng về phương ngang nhiều hơn và đưa nó đi xa hơn. Vì vậy phương pháp chia đôi tìm được $q$ để tổng bằng $\pi R = \qty{1.625}{m}$. Với $N = 8$, ta được $q = \qty{0.2252}{s/m}$, lớn hơn giá trị $1/\sqrt{4gR}$ của đường cycloid \qty{1.4}{\%}.

(c) Tổng các $h/(v_i\cos\theta_i)$ cho \qty{0.673}{s} với $N = 8$, \qty{0.687}{s} với $16$, \qty{0.704}{s} với $64$ và \qty{0.715}{s} với $512$. Thời gian tăng dần về \qty{0.721}{s}, và mỗi lần $N$ tăng gấp tám thì độ chênh giảm khoảng $\sqrt 8$ lần.

(d) Trong mỗi lớp, tốc độ được lấy ở giữa lớp, nhưng ở nửa trên của lớp, hạt đi chậm hơn thế. Thời gian cho mỗi mét, $1/\sqrt{2gy}$, lớn nhất gần đỉnh mỗi lớp, nên giá trị ở giữa lớp quá nhỏ. Phần lớn sai số nằm ở lớp trên cùng, nơi hạt bắt đầu từ trạng thái nghỉ. Nếu hạt đi thẳng xuống, thời gian thật trong lớp ấy gấp $\sqrt 2 = 1{,}41$ lần thời gian tính theo lớp. Lớp trên cùng chỉ mỏng đi theo $1/N$, nên sai số giảm chậm, theo $1/\sqrt N$.
:::

::: answer exr:var-crouch
(b) Khoảng \qty{120}{m} phía trước, so với \qty{290}{m} khi mắt ở độ cao \qty{1.5}{m}. (c) Tia sáng phải đi xuống dưới góc $0{,}333^\circ$, dù mắt ở độ cao nào.
:::

::: solution exr:var-crouch
(a) Tia sáng nằm ngang tại chỗ nó chạm mặt đường, nên @eq:var-ray-layers cho $C = n_\text{đường}$. Ở đỉnh lớp, $n_\text{đỉnh}\cos\alpha = n_\text{đường}$. Với $\cos\alpha \approx 1 - \alpha^2/2$, hệ thức này thành $\alpha^2/2 \approx \Delta n$, hay $\alpha = \sqrt{2\Delta n}$. Chỉ hai chiết suất có mặt, còn bề dày $h$ thì không.

(b) Từ \qty{0.50}{m} xuống tới đỉnh lớp ở \qty{0.20}{m}, tia sáng hạ thấp \qty{0.30}{m} với độ dốc $5{,}81\times 10^{-3}$. Đoạn ấy dài $0{,}30/5{,}81\times 10^{-3}\ \unit{m} = \qty{51.6}{m}$. Trong lớp, tia đi thêm \qty{68.9}{m} nữa mới tới mặt đường, nên vũng nước bắt đầu ở khoảng \qty{120}{m}.

(c) Tia cuối cùng còn quay lên có độ dốc cố định. Vì thế đoạn thẳng trên đường đi của nó dài ra theo độ cao của mắt so với lớp nóng. Hạ mắt xuống thì vũng nước đến gần hơn; nằm sát mặt đường thì chỉ còn lại \qty{69}{m} trong lớp.
:::

::: answer exr:var-horizon
(a) $\mathrm{d}n/\mathrm{d}y = \qty{-2.67e-8}{m^{-1}}$. (b) \qty{37500}{km}, khoảng $5{,}9$ lần bán kính Trái Đất. (c) \qty{4.65}{km} khi bỏ qua sự uốn cong và \qty{5.11}{km} khi tính đến nó.
:::

::: hint exr:var-horizon
Vì $n - 1$ tỉ lệ với $p/T$, đạo hàm logarit của nó là $p'/p - T'/T$. Ở câu (c), khi so với tia sáng đã cong, mặt đất có độ cong $1/R_\text{E} - 1/R$, với $R$ là bán kính tìm được ở câu (b).
:::

::: solution exr:var-horizon
(a) Tại mặt đất $n - 1 = 2{,}93\times 10^{-4}\times 273/288 = 2{,}777\times 10^{-4}$. Vì $n - 1$ tỉ lệ với $p/T$,
$$ \frac{\mathrm{d}n}{\mathrm{d}y} = (n - 1)\left(\frac{1}{p}\frac{\mathrm{d}p}{\mathrm{d}y} - \frac{1}{T}\frac{\mathrm{d}T}{\mathrm{d}y}\right) . $$
Ở đây $(1/p)\,\mathrm{d}p/\mathrm{d}y = -g/(R_\text{s}T) = -9{,}81/(287\times 288)\ \unit{m^{-1}} = \qty{-1.187e-4}{m^{-1}}$ và $(1/T)\,\mathrm{d}T/\mathrm{d}y = -0{,}0065/288\ \unit{m^{-1}} = \qty{-2.26e-5}{m^{-1}}$. Vậy $\mathrm{d}n/\mathrm{d}y = 2{,}777\times 10^{-4}\times(-9{,}61\times 10^{-5})\ \unit{m^{-1}} = \qty{-2.67e-8}{m^{-1}}$.

(b) Bình phương @eq:var-ray-layers thành $n^2 = C^2(1 + y'^2)$ rồi lấy $\mathrm{d}/\mathrm{d}x$, như với ảo ảnh: $y'' = (\mathrm{d}n/\mathrm{d}y)\,n/C^2$. Tia nằm ngang có $C = n$, nên $y'' = (\mathrm{d}n/\mathrm{d}y)/n$, và bán kính cong của nó là $n/|\mathrm{d}n/\mathrm{d}y| = \qty{3.75e7}{m} = \qty{37500}{km}$. Chiết suất giảm khi lên cao, nên tia cong xuống, cùng chiều với mặt đất, nhưng thoải hơn $5{,}9$ lần.

(c) Khi bỏ qua sự uốn cong, đường chân trời cách mắt $\sqrt{2R_\text{E}h} = \sqrt{2\times\qty{6.371e6}{m}\times\qty{1.7}{m}} = \qty{4.65}{km}$. So với tia sáng cong xuống, mặt đất chỉ cong ra xa với độ cong $1/R_\text{E} - 1/\qty{37500}{km}$, như một Trái Đất bán kính \qty{7680}{km}. Khi đó $\sqrt{2\times\qty{7.68e6}{m}\times\qty{1.7}{m}} = \qty{5.11}{km}$, xa hơn khoảng một phần mười.
:::

## Sơ lược về nguyên lí Hamilton

::: answer exr:var-small-swings
(a) $\theta = 0{,}50\sin\omega t/\sin\omega t_1$ với $\omega = \qty{3.132}{s^{-1}}$; lúc đầu tốc độ góc là \qty{1.649}{rad/s}, cao hơn \qty{0.5}{\%} so với \qty{1.641}{rad/s}. (b) \qty{29.80}{mJ.s}. (c) \qty{25.77}{mJ.s}, so với \qty{26.35}{mJ.s} khi không lấy gần đúng.
:::

::: solution exr:var-small-swings
(a) Với $L = \tfrac12 m\ell^2\dot\theta^2 - \tfrac12 mg\ell\theta^2$, phương trình Euler-Lagrange là $m\ell^2\ddot\theta = -mg\ell\theta$, hay $\ddot\theta = -\omega^2\theta$ với $\omega = \sqrt{g/\ell} = \qty{3.132}{s^{-1}}$. Nghiệm bằng không tại $t = 0$ là $\theta = A\sin\omega t$, và điều kiện ở đầu kia cho $A = 0{,}50/\sin(1{,}2528) = 0{,}526$. Lúc đầu $\dot\theta = A\omega = \qty{1.649}{rad/s}$. Khi không lấy gần đúng, con lắc cần ít hơn một chút, \qty{1.641}{rad/s}, vì mômen hồi phục $\sin\theta$ yếu hơn $\theta$.

(b) Với $\theta = \theta_1t/t_1$,
$$ S = \frac{m\ell^2\theta_1^2}{2t_1} - \frac{mg\ell\theta_1^2t_1}{6} = (62.5 - 32.7)\ \unit{mJ.s} = \qty{29.80}{mJ.s} , $$
nhỏ hơn một chút so với \qty{30.21}{mJ.s} khi không lấy gần đúng, vì thế năng đúng $mg\ell(1 - \cos\theta)$ nhỏ hơn $\tfrac12 mg\ell\theta^2$.

(c) Tích phân từng phần, $\int\dot\theta^2\,\mathrm{d}t = \bigl[\theta\dot\theta\bigr]_0^{t_1} - \int\theta\ddot\theta\,\mathrm{d}t = \theta_1\dot\theta(t_1) + \omega^2\int\theta^2\,\mathrm{d}t$. Số hạng cuối triệt tiêu phần thế năng của tác dụng, và $S = \tfrac12 m\ell^2\theta_1\dot\theta(t_1)$. Ở đây $\dot\theta(t_1) = A\omega\cos\omega t_1 = \qty{0.515}{rad/s}$, nên $S = \tfrac12\times 0{,}200\times 1{,}00^2\times 0{,}50\times 0{,}515\ \unit{J.s} = \qty{25.77}{mJ.s}$.
:::

::: answer exr:var-angular-momentum
(a) $mr^2\dot\varphi$ không đổi: đó là mômen động lượng. (b) $\tfrac12 m(\dot r^2 + r^2\dot\varphi^2) + U(r)$ không đổi: đó là năng lượng. (c) \qty{10}{km/s}.
:::

::: solution exr:var-angular-momentum
(a) Hàm $L$ chứa $\dot\varphi$ nhưng không chứa $\varphi$, nên phương trình Euler-Lagrange cho $\varphi$ rơi vào trường hợp của @eq:var-first-integral-y: $\partial L/\partial\dot\varphi = mr^2\dot\varphi$ không đổi. Đó là mômen động lượng đối với tâm. Phương trình cho $r$ không có dạng này, vì $L$ chứa $r$.

(b) Hàm $L$ không chứa thời gian, nên dùng được @eq:var-first-integral-x, với một số hạng cho mỗi biến $r$ và $\varphi$: $\dot r\,\partial L/\partial\dot r + \dot\varphi\,\partial L/\partial\dot\varphi - L = \tfrac12 m(\dot r^2 + r^2\dot\varphi^2) + U(r)$ là hằng số. Đó là năng lượng.

(c) Thành phần vận tốc vuông góc với đường nối tới Mặt Trời là $r\dot\varphi$, và $r\cdot r\dot\varphi$ không đổi. Ở khoảng cách gấp bốn, thành phần ấy còn một phần tư: \qty{10}{km/s}.
:::

## Thí nghiệm: cuộc đua viên bi

::: answer exr:var-groove
(b) $r_\text{c} = r/\sqrt 2$. (c) \qty{0.684}{s} và \qty{0.857}{s}, tỉ số vẫn là $1{,}253$ như trước.
:::

::: solution exr:var-groove
(a) Viên bi quay quanh đường tiếp xúc, nên tâm của nó chuyển động với tốc độ $v = \omega r_\text{c}$. Động năng là $\tfrac12 mv^2 + \tfrac12\cdot\tfrac25 mr^2\omega^2 = \tfrac12 mv^2\bigl(1 + \tfrac25 r^2/r_\text{c}^2\bigr)$. Ở đáy rãnh rộng, $r_\text{c} = r$ và hệ số là $\tfrac75$.

(b) Mỗi thành rãnh lệch $45^\circ$ so với phương thẳng đứng. Bán kính tới điểm tiếp xúc vuông góc với thành rãnh, nên cũng lệch $45^\circ$ so với phương thẳng đứng. Vậy điểm tiếp xúc nằm dưới tâm $r\cos 45^\circ = r/\sqrt 2$.

(c) Bây giờ $r^2/r_\text{c}^2 = 2$ và hệ số là $1 + \tfrac45 = 1{,}8$. So với khi trượt, các thời gian tăng $\sqrt{1{,}8} = 1{,}342$ lần: $0{,}509\times 1{,}342\ \unit{s} = \qty{0.684}{s}$ trên đường cycloid và $0{,}639\times 1{,}342\ \unit{s} = \qty{0.857}{s}$ trên máng thẳng. Cả hai đều gấp $\sqrt{1{,}8/1{,}4} = 1{,}134$ lần thời gian trong rãnh rộng, nên tỉ số không đổi.
:::

::: answer exr:var-marble-drag
(a) \qty{5.36}{g} và \qty{0.0526}{N}. (b) \qty{2.41}{m/s}. (c) \qty{3.3e-4}{N}, bằng \qty{0.63}{\%} trọng lượng. (d) Khoảng \qty{0.7}{\%} năng lượng: quá ít để giải thích thời gian dài hơn \qty{3}{\%}.
:::

::: solution exr:var-marble-drag
(a) Thể tích là $\tfrac43\pi\times(\qty{0.008}{m})^3 = \qty{2.14e-6}{m^3}$, nên khối lượng là \qty{5.36}{g} và trọng lượng là $\qty{5.36e-3}{kg}\times\qty{9.81}{m/s^2} = \qty{0.0526}{N}$.

(b) Khi lăn, $mg\times 2R = \tfrac75\cdot\tfrac12 mv^2$, nên $v = \sqrt{2\times 9{,}81\times 0{,}414/1{,}4}\ \unit{m/s} = \qty{2.41}{m/s}$.

(c) Tiết diện ngang là $\pi\times(\qty{0.008}{m})^2 = \qty{2.01e-4}{m^2}$, và lực cản là $\tfrac12\times 1{,}2\times 0{,}47\times 2{,}01\times 10^{-4}\times 2{,}41^2\ \unit{N} = \qty{3.3e-4}{N}$, bằng \qty{0.63}{\%} trọng lượng. Với độ nhớt của không khí, \qty{1.8e-5}{Pa.s}, số Reynolds $\rho vD/\mu$ vào khoảng $2600$. Trong vùng này $C_\text{d} \approx 0{,}47$ vẫn đúng.

(d) Trên máng thẳng, bình phương tốc độ tăng tỉ lệ với quãng đường, và lực cản cũng vậy. Công của lực cản bằng nửa lực cản ở cuối máng nhân với chiều dài máng: $\tfrac12\times\qty{3.2e-4}{N}\times\qty{0.894}{m} = \qty{1.4e-4}{J}$. Viên bi nhận được $mgH = \qty{0.021}{J}$, nên lực cản lấy đi \qty{0.7}{\%}. Tốc độ giảm chưa tới một nửa con số ấy, và thời gian tăng chưa tới \qty{0.4}{\%}. Phần \qty{3}{\%} dư ra trong bài thí nghiệm là do lớp xốp, không phải do không khí.
:::
