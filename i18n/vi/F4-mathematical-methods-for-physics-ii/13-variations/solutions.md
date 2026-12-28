---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/13-variations/solutions.md
source_hash: "f2e9a567"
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
