---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/solutions.md
source_hash: "78cf0cb4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mul-ready
1. $\int_0^1 x^4\,\mathrm{d}x = \tfrac15$ và $\int_0^\pi \sin\theta\,\mathrm{d}\theta = 2$.
2. Với $u = x^2$, $x\,\mathrm{d}x = \tfrac12\,\mathrm{d}u$, và tích phân là $\tfrac12\int_0^1 e^{-u}\,\mathrm{d}u = \tfrac12(1 - e^{-1}) = 0{,}316$.
3. Đo khoảng cách từ đầu nhẹ bằng mét, dưới dạng số thuần túy $\xi$. Khối lượng trên một đơn vị dài là $(1 + \xi)$ tính bằng $\mathrm{kg/m}$. Khối lượng là $\int_0^{2} (1 + \xi)\,\mathrm{d}\xi = 4$, nên $M = \qty{4.0}{kg}$. Mômen là $\int_0^2 \xi(1 + \xi)\,\mathrm{d}\xi = 2 + \tfrac83 = \tfrac{14}{3}$, tính bằng $\mathrm{kg\,m}$, và khối tâm ở $\tfrac{14}{3}/4 = \tfrac76$ mét, cách đầu nhẹ \qty{1.17}{m}.
4. $0{,}20 \times 0{,}50^2 + 0{,}30 \times 0{,}20^2 = 0{,}050 + 0{,}012$, nên $I = \qty{0.062}{kg m^2}$.
5. Tam giác có $\tfrac12 \times 0{,}20 \times 0{,}10$, nên $A = \qty{0.0100}{m^2}$. Hình nón có $\tfrac13\pi \times 0{,}10^2 \times 0{,}30$, nên $V = \qty{3.14e-3}{m^3}$.
6. $(3, 0, 0) \times (1, 2, 0) = (0, 0, 6)$, nên diện tích là \qty{6}{m^2}.
:::

::: answer chk:mul-double
1. Với $a = \qty{0.40}{m}$, $M = \int_0^a\int_0^b \sigma_0 (y/b)\,\mathrm{d}y\,\mathrm{d}x = \sigma_0 ab/2 = \qty{0.24}{kg}$. Mômen là $\sigma_0 a b^2/3$, nên $y_\mathrm{cm} = 2b/3 = \qty{0.133}{m}$, trên điểm giữa, nơi tấm nặng hơn.
2. Với các cận tính bằng mét, $A = \int_0^2\int_0^{x/2} \mathrm{d}y\,\mathrm{d}x = \int_0^1\int_{2y}^2 \mathrm{d}x\,\mathrm{d}y$. Trong tích phân thứ nhất, tích phân trong là $x/2$, và tích phân ngoài cho $A = \qty{1}{m^2}$, một nửa hình chữ nhật \qty{2}{m} nhân \qty{1}{m}.
3. Với $x$ từ $-b$ đến $b$, diện tích là $4bh/3$, và mômen là $\int_{-b}^b \tfrac12 h^2(1 - x^2/b^2)^2\,\mathrm{d}x = 8bh^2/15$. Vậy $y_\mathrm{cm} = 2h/5$, dưới $h/2$: tấm rộng ở dưới và hẹp ở trên.
:::

::: answer chk:mul-polar
1. Với các bán kính tính bằng xentimét, tích phân của $r\,\mathrm{d}r\,\mathrm{d}\varphi$ là $\pi(5^2 - 4^2) = 9\pi$, nên $A = \qty{28.3}{cm^2}$. $2\pi \times 4{,}5 \times 1{,}0$ cũng cho đúng $9\pi$, vì bán kính giữa là bán kính trung bình của một vành.
2. $M = \int_0^R \sigma_0 (r/R)\,2\pi r\,\mathrm{d}r = 2\pi\sigma_0 R^2/3$ và $I = \int_0^R \sigma_0 (r/R)\,2\pi r^3\,\mathrm{d}r = 2\pi\sigma_0 R^4/5$. Vậy $I = \tfrac35 MR^2$, lớn hơn $\tfrac12$, vì nhiều khối lượng hơn nằm gần vành đĩa.
3. Một phần tư hình tròn đối xứng qua đường thẳng $y = x$, nên $x_\mathrm{cm} = y_\mathrm{cm}$. Diện tích của nó là $\pi R^2/4$ và mômen của nó là $\int_0^{\pi/2}\int_0^R r\cos\varphi\,r\,\mathrm{d}r\,\mathrm{d}\varphi = R^3/3$, nên $x_\mathrm{cm} = y_\mathrm{cm} = 4R/(3\pi) = 0{,}424R$, như với nửa hình tròn.
:::

::: answer chk:mul-triple
1. $M = \rho_0 a^2\int_0^a (1 + z/a)\,\mathrm{d}z = \tfrac32\rho_0 a^3$. Mômen là $\rho_0 a^2\int_0^a z(1 + z/a)\,\mathrm{d}z = \tfrac56\rho_0 a^4$, nên $z_\mathrm{cm} = 5a/9$.
2. $V = \int_0^a\int_0^{a - z}\int_0^{a - y - z} \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Các cận trong chứa $y$ và $z$, các cận giữa chỉ chứa $z$.
3. Một lát cắt ở độ cao $z$ của một hình nón chiều cao $h$ có bán kính $R(1 - z/h)$. Mômen $\int_0^h z\,\pi R^2 (1 - z/h)^2\,\mathrm{d}z = \pi R^2 h^2/12$ chia cho thể tích $\pi R^2 h/3$ cho $h/4$. Với nửa quả cầu, một lát cắt ở $z$ có diện tích $\pi(R^2 - z^2)$. Mômen là $\int_0^R z\,\pi(R^2 - z^2)\,\mathrm{d}z = \pi R^4/4$, thể tích là $2\pi R^3/3$, và tỉ số là $3R/8$.
:::

::: answer chk:mul-cylindrical-spherical
1. $I = \int_0^h\int_0^{2\pi}\int_0^R \rho\,s^2\,s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z = \pi\rho h R^4/2$, và với $M = \pi\rho h R^2$, đây là $\tfrac12 MR^2$. Mỗi lát cắt là một đĩa có cùng hệ số, nên khi hình trụ cao hơn, khối lượng tăng lên nhưng không nằm xa trục hơn.
2. Với $R_1 = R/2$, $\beta = \tfrac25 (1 - (1/2)^5)/(1 - (1/2)^3) = \tfrac25 \times \tfrac{31}{28} = 0{,}443$, khoảng một phần sáu quãng đường từ $\tfrac25$ đến $\tfrac23$. Phần lớn khối lượng nằm ở nửa ngoài.
3. $t = \sqrt{2d(1 + \beta)/(g\sin\alpha)}$ với $d = \qty{1.0}{m}$ và $\alpha = 5^\circ$ cho \qty{1.873}{s} với đĩa và \qty{1.810}{s} với quả cầu. Quả cầu thắng \qty{0.063}{s}.
:::

::: answer chk:mul-jacobian
1. $J = \ell \times (-\ell) - \ell \times \ell = -2\ell^2$, nên ảnh có diện tích $2\ell^2$. Nó là một hình vuông xoay $45^\circ$, với các đỉnh $(0, 0)$, $(\ell, \ell)$, $(2\ell, 0)$ và $(\ell, -\ell)$ và cạnh $\sqrt2\,\ell$.
2. Các cạnh là $(\cos\varphi, \sin\varphi, 0)\,\mathrm{d}s$, $(-s\sin\varphi, s\cos\varphi, 0)\,\mathrm{d}\varphi$ và $(0, 0, 1)\,\mathrm{d}z$. Các tích vô hướng của chúng bằng không, nên hộp là hình hộp chữ nhật, và thể tích của nó là tích các chiều dài, $\mathrm{d}s \cdot s\,\mathrm{d}\varphi \cdot \mathrm{d}z$.
3. $M = \sigma\pi ab = \qty{0.942}{kg}$. Với $x = a\xi$ và $y = b\eta$, $I = \sigma ab\iint (a^2\xi^2 + b^2\eta^2)\,\mathrm{d}\xi\,\mathrm{d}\eta$ trên đĩa đơn vị, và mỗi tích phân trong hai tích phân là $\pi/4$. Vậy $I = M(a^2 + b^2)/4 = \qty{0.0306}{kg m^2}$.
:::

::: answer chk:mul-earth
1. $M = 4\pi\rho_0\int_0^R (r^2 - r^3/R)\,\mathrm{d}r = \pi\rho_0 R^3/3$ và $I = \tfrac{8\pi}{3}\rho_0\int_0^R (r^4 - r^5/R)\,\mathrm{d}r = 8\pi\rho_0 R^5/90$. Vậy $\beta = \tfrac{4}{15} = 0{,}267$, dưới giá trị 0,3307 của Trái Đất: hành tinh này dồn khối lượng về phía tâm nhiều hơn.
2. Trong tích phân khối lượng, khối lượng riêng có trọng số $r^2$, còn trong tích phân mômen quán tính là $r^4$, nên ở tích phân thứ hai mỗi mẩu khối lượng được nhân thêm một lần $r^2$. Phần của nhân trong $I$ bằng phần của nó trong $M$ nhân với $r^2$ trung bình của khối lượng nhân chia cho $r^2$ trung bình của khối lượng của cả Trái Đất. Nhân nằm trong $0{,}55R$, và khối lượng của nó có $r^2$ trung bình gần $0{,}17R^2$. Cả Trái Đất có $\tfrac32\beta R^2 = 0{,}50R^2$, vì một vỏ cầu mỏng có $I = \tfrac23 mr^2$. Tỉ số vào khoảng một phần ba, và 32 phần trăm trở thành 11 phần trăm.
3. Với $r_\mathrm{c}/R = 0{,}4709$, $\Delta\rho = \qty{11754}{kg/m^3}$, $\rho_\mathrm{m} = \qty{4286}{kg/m^3}$ và $\rho_\mathrm{c} = \qty{16040}{kg/m^3}$. Ở mọi chỗ, nhân đó đều đặc hơn tâm của PREM, \qty{13088.5}{kg/m^3}, nên nó kém hợp lí hơn. Nhân càng nhỏ thì càng phải đặc để cho cùng một hệ số.
:::

## Bài tập

::: answer exr:mul-predict-check
(a) Quả cầu \qty{2.21}{m/s}, đĩa \qty{2.13}{m/s}, vỏ cầu \qty{2.02}{m/s}, vành \qty{1.85}{m/s}. (b) \qty{2.61}{m/s} và \qty{1.53}{s}. (c) $\beta = 0{,}905$ và \qty{2.11}{s}, thứ tư, giữa vỏ cầu và vành.
:::

::: solution exr:mul-predict-check
(a) $v_\mathrm{cm} = \sqrt{2gd\sin\alpha/(1 + \beta)}$, với $2gd\sin\alpha = \qty{6.81}{m^2/s^2}$ khi $d = \qty{2.00}{m}$ và $\alpha = 10^\circ$. Các hệ số 0,4; 0,5; $\tfrac23$ và 1 cho \qty{2.206}{m/s}, \qty{2.131}{m/s}, \qty{2.022}{m/s} và \qty{1.846}{m/s}. (b) Với $\beta = 0$, $v_\mathrm{cm} = \qty{2.610}{m/s}$ và $t = 2d/v_\mathrm{cm} = \qty{1.53}{s}$. Khối trượt không đưa năng lượng nào vào chuyển động quay. (c) Tỉ số các bán kính là 0,9, và $\beta = \tfrac12(1 + 0{,}9^2) = 0{,}905$, gần với một vành. Khi đó $v_\mathrm{cm} = \qty{1.891}{m/s}$ và $t = \qty{2.11}{s}$.
:::

::: answer exr:mul-phone-plate
(c) \qty{4.23e-4}{kg m^2} đối với trục vuông góc với điện thoại, \qty{8.09e-5}{kg m^2} đối với trục dài của nó và \qty{3.42e-4}{kg m^2} đối với trục ngắn của nó. Quay điện thoại quanh trục dài là dễ nhất.
:::

::: solution exr:mul-phone-plate
(a) Với gốc tọa độ ở tâm, $I = \sigma\int_{-a/2}^{a/2}\int_{-b/2}^{b/2} (x^2 + y^2)\,\mathrm{d}y\,\mathrm{d}x = \sigma(a^3 b + a b^3)/12$, và $M = \sigma ab$ cho $M(a^2 + b^2)/12$. (b) Đối với trục $x$ nằm trong mặt tấm, khoảng cách của một điểm là $\lvert y \rvert$, nên $I_x = \iint y^2\sigma\,\mathrm{d}A = Mb^2/12$; đối với trục $y$, nó là $I_y = Ma^2/12$. Tổng bằng $I$ của (a), với mọi tấm phẳng. (c) $I = 0{,}19 \times (0{,}147^2 + 0{,}0715^2)/12\ \mathrm{kg\,m^2} = \qty{4.23e-4}{kg m^2}$. Đối với trục dài, các khoảng cách nhiều nhất là $b/2$, nên $Mb^2/12 = \qty{8.09e-5}{kg m^2}$; đối với trục ngắn, $Ma^2/12 = \qty{3.42e-4}{kg m^2}$. Mômen đối với trục dài không quá một phần tư mỗi mômen kia.
:::

::: answer exr:mul-swap-order
(a) $\tfrac16$. (b) $(\tfrac12, \tfrac25)$. (c) $(e - 1)/2 = 0{,}859$.
:::

::: solution exr:mul-swap-order
(a) Tại $u$ cố định, $v$ chạy từ $u^2$ đến $u$: $\int_0^1 (u - u^2)\,\mathrm{d}u = \tfrac12 - \tfrac13 = \tfrac16$. Tại $v$ cố định, $u$ chạy từ $v$ đến $\sqrt{v}$: $\int_0^1 (\sqrt{v} - v)\,\mathrm{d}v = \tfrac23 - \tfrac12 = \tfrac16$. (b) $\int_0^1 u(u - u^2)\,\mathrm{d}u = \tfrac1{12}$ và $\int_0^1 \tfrac12(u^2 - u^4)\,\mathrm{d}u = \tfrac1{15}$. Chia cho $\tfrac16$, trọng tâm ở $(\tfrac12, \tfrac25)$. (c) Miền là tam giác $0 \le u \le v \le 1$. Theo thứ tự kia, $u$ chạy từ 0 đến $v$, và $\int_0^1 v\,e^{v^2}\,\mathrm{d}v = \tfrac12(e - 1) = 0{,}859$. Chiều dài $v$ của dải làm cho tích phân dễ tính.
:::

::: answer exr:mul-sector
(b) $\tfrac23 R$ khi $\alpha \to 0$, và 0 tại $\alpha = \pi$. (c) Cách đầu nhọn \qty{9.74}{cm}.
:::

::: solution exr:mul-sector
(a) Do đối xứng, $y_\mathrm{cm} = 0$. Diện tích là $\int_{-\alpha}^{\alpha}\int_0^R r\,\mathrm{d}r\,\mathrm{d}\varphi = \alpha R^2$, và mômen là $\int_{-\alpha}^{\alpha}\int_0^R r\cos\varphi\,r\,\mathrm{d}r\,\mathrm{d}\varphi = \tfrac23 R^3\sin\alpha$. Tỉ số là $2R\sin\alpha/(3\alpha)$. (b) Tại $\alpha = \pi/2$, nó là $4R/(3\pi)$, nửa hình tròn. Khi $\alpha \to 0$, $\sin\alpha/\alpha \to 1$ và $x_\mathrm{cm} \to \tfrac23 R$, trọng tâm của một tam giác hẹp. Tại $\alpha = \pi$, hình quạt là cả đĩa, với khối tâm ở tâm. (c) Một phần tám có $\alpha = \pi/8$, và $x_\mathrm{cm} = 2 \times \qty{15}{cm} \times \sin(\pi/8)/(3\pi/8) = \qty{9.74}{cm}$.
:::

::: answer exr:mul-high-jump
(b) Dưới đỉnh cung \qty{0.21}{m}. (c) Dưới đỉnh cung \qty{0.15}{m}.
:::

::: solution exr:mul-high-jump
(a) Một mẩu dây có khối lượng $\lambda R\,\mathrm{d}\varphi$ tại $x = R\cos\varphi$. Khối lượng là $2\alpha\lambda R$, mômen là $\lambda R^2 \int_{-\alpha}^{\alpha}\cos\varphi\,\mathrm{d}\varphi = 2\lambda R^2\sin\alpha$, và tỉ số là $R\sin\alpha/\alpha$. (b) Một nửa đường tròn có $\alpha = \pi/2$ và $R = \ell/\pi = \qty{0.573}{m}$. Khối tâm cách tâm $2R/\pi = \qty{0.365}{m}$, nên ở dưới đỉnh cung \qty{0.208}{m}, mà đỉnh cung ở ngang xà. (c) Một cung $120^\circ$ có $\alpha = \pi/3$ và $R = \ell/(2\pi/3) = \qty{0.859}{m}$. Khối tâm cách tâm $R\sin(\pi/3)/(\pi/3) = \qty{0.711}{m}$, ở dưới đỉnh \qty{0.149}{m}. Cơ thể càng uốn cong, khối tâm của nó đi qua càng thấp dưới xà. Đôi chân chỉ cần nâng khối tâm lên đến độ cao đó, nên tư thế uốn vòm được lợi khoảng \qty{10}{cm} đến \qty{20}{cm} độ cao xà. Một cơ thể thực không phải là một thanh đồng chất, nên các giá trị này chỉ là ước lượng thô.
:::

::: answer exr:mul-parallel-axis
(b) $\tfrac32 MR^2$. (c) \qty{6.75}{kg m^2} đối với các bản lề, \qty{1.69}{kg m^2} đối với điểm giữa.
:::

::: solution exr:mul-parallel-axis
(a) Đặt gốc tọa độ ở khối tâm và trục mới tại $(d_x, d_y)$, với $d^2 = d_x^2 + d_y^2$. Khi đó $I = \iint ((x - d_x)^2 + (y - d_y)^2)\sigma\,\mathrm{d}A = I_\mathrm{cm} - 2d_x\iint x\sigma\,\mathrm{d}A - 2d_y\iint y\sigma\,\mathrm{d}A + Md^2$. Hai tích phân ở giữa bằng $M$ nhân với các tọa độ của khối tâm, mà các tọa độ này bằng không. Cũng các bước đó, với riêng $x^2$ thay cho $x^2 + y^2$, chứng minh quy tắc cho một trục nằm trong mặt phẳng của tấm, là điều cánh cửa của (c) cần. (b) $\tfrac12 MR^2 + MR^2 = \tfrac32 MR^2$. (c) Cánh cửa là một tấm quay quanh một trục nằm trong mặt phẳng của nó, dọc theo một cạnh. Đối với trục thẳng đứng đi qua điểm giữa của nó, $I_\mathrm{cm} = M\ell^2/12 = \qty{1.69}{kg m^2}$, và với $d = \ell/2$, các bản lề cho $M\ell^2/12 + M\ell^2/4 = M\ell^2/3 = \qty{6.75}{kg m^2}$, gấp bốn lần.
:::

::: answer exr:mul-hatch
(a) \qty{5.55}{kN}. (b) \qty{2.011}{m}, dưới tâm \qty{11}{mm}. (c) \qty{2.88}{kN}.
:::

::: solution exr:mul-hatch
(a) $F = \iint \rho g z\,\mathrm{d}A = \rho g \iint z\,\mathrm{d}A = \rho g H\pi a^2$, vì $\iint z\,\mathrm{d}A$ bằng diện tích nhân với độ sâu của trọng tâm của nó. Với $\pi a^2 = \qty{0.2827}{m^2}$, $F = \qty{5547}{N}$. (b) Viết $z = H + y$ với $y$ hướng xuống tính từ tâm. Mômen là $\rho g\iint z^2\,\mathrm{d}A = \rho g(H^2\pi a^2 + \iint y^2\,\mathrm{d}A)$, và $\iint y^2\,\mathrm{d}A = \pi a^4/4$, một nửa tích phân cực của một đĩa. Chia cho $F$, độ sâu là $H + a^2/(4H) = \qty{2.011}{m}$. (c) Lực tác dụng ở dưới bản lề $a + a^2/(4H) = \qty{0.311}{m}$, và khóa ở dưới bản lề $2a = \qty{0.60}{m}$. Để các mômen cân bằng, lực ở khóa phải bằng $\qty{5547}{N} \times 0{,}311/0{,}60 = \qty{2.88}{kN}$, hơn một nửa lực 4 phần trăm.
:::

::: answer exr:mul-atmosphere
(a) \qty{5.14e18}{kg}. (b) \qty{5.27e18}{kg}, nhiều hơn 2,5 phần trăm. (c) 0,26 phần trăm.
:::

::: solution exr:mul-atmosphere
(a) $M = \int_0^\infty 4\pi R^2\rho_0 e^{-z/H}\,\mathrm{d}z = 4\pi R^2\rho_0 H = \qty{5.14e18}{kg}$. (b) Trọng lượng của không khí bằng áp suất nhân với diện tích, $Mg = 4\pi R^2 \const{atm}$, nên $M = \qty{5.27e18}{kg}$. Hai giá trị khớp nhau đến 2,5 phần trăm. Chúng sẽ khớp hoàn toàn nếu $\rho_0 g H$ là áp suất ở mặt đất, điều này cần $H = \qty{8.6}{km}$; không khí thực không ở cùng một nhiệt độ. (c) $\int_0^\infty (R + z)^2 e^{-z/H}\,\mathrm{d}z = R^2 H(1 + 2H/R + 2H^2/R^2)$, và $2H/R = 0{,}0026$.
:::

::: answer exr:mul-hemisphere
(b) $R/2$ với vỏ bán cầu, $3R/8$ với nửa quả cầu đặc. (c) 39,8 phần trăm, 25,0 phần trăm và 4,1 phần trăm.
:::

::: solution exr:mul-hemisphere
(a) Trong @eq:mul-spherical-element tại $r = R$, phần tử diện tích là $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Với $z = R\cos\theta$, $\mathrm{d}z = -R\sin\theta\,\mathrm{d}\theta$, nên phần tử là $R\,\lvert\mathrm{d}z\rvert\,\mathrm{d}\varphi$, và cả một dải có $2\pi R\,\Delta z$. Gần cực, một dải ngắn hơn nhưng rộng hơn. (b) Khối lượng của một vỏ mỏng trải đều theo $z$ từ 0 đến $R$, nên độ cao trung bình của nó là $R/2$. Nửa quả cầu đặc có nhiều khối lượng hơn ở gần mặt phẳng, nơi các lát cắt lớn hơn, nên khối tâm của nó thấp hơn, ở $3R/8$. (c) Một dải giữa các vĩ độ $\phi_1$ và $\phi_2$ chiếm phần $(\sin\phi_2 - \sin\phi_1)/2$ của mặt cầu. Giữa hai chí tuyến, phần này là $\sin 23{,}44^\circ = 0{,}398$. Phía bắc vĩ tuyến $30^\circ$, nó là $(1 - \tfrac12)/2 = 0{,}25$, và phía bắc vòng Bắc Cực là $(1 - \sin 66{,}56^\circ)/2 = 0{,}041$.
:::

::: answer exr:mul-gauss-3d
(a) $\pi^{3/2}a^3 = 5{,}568\,a^3$. (b) $\sqrt{\pi}\,a^3/4 = 0{,}443\,a^3$. (c) 0,428.
:::

::: solution exr:mul-gauss-3d
(a) Hàm mũ của một tổng là tích các hàm mũ, nên tích phân là $Q^3 = (\sqrt{\pi}\,a)^3$. (b) Theo các vỏ cầu, hàm dưới dấu tích phân chỉ phụ thuộc vào $r$, và @eq:mul-shell-element cho $\int_0^\infty 4\pi r^2 e^{-r^2/a^2}\,\mathrm{d}r$. Đặt nó bằng $\pi^{3/2}a^3$, và tích phân theo bán kính là $\sqrt{\pi}\,a^3/4$. (c) Tích phân từ 0 đến $a$ là $0{,}1895\,a^3$, theo quy tắc điểm giữa với một trăm bước, và $0{,}1895/0{,}4431 = 0{,}428$. Hàm dưới dấu tích phân lớn nhất bên trong $r < a$, nhưng các vỏ cầu ở xa hơn thì lớn hơn.
:::

::: answer exr:mul-wheel
(a) $M = \qty{1.29}{kg}$, $I = \qty{0.0849}{kg m^2}$ và $\beta = 0{,}568$. (b) \qty{1.47}{kg}, 1,8 phần trăm. (c) Gấp 1,94 lần.
:::

::: solution exr:mul-wheel
(a) Vành cho $0{,}45 \times 0{,}30^2 = 0{,}0405$ và lốp cho $0{,}35 \times 0{,}33^2 = 0{,}0381$, tính bằng $\mathrm{kg\,m^2}$. Một nan hoa là một thanh từ $r_1$ đến $r_2$, với $\int r^2\,\mathrm{d}m = m(r_2^3 - r_1^3)/(3(r_2 - r_1))$, và 32 nan hoa cho 0,0062. Moay-ơ, một hình trụ đặc, cho $\tfrac12 \times 0{,}30 \times 0{,}025^2 = 0{,}0001$. Tổng là $I = \qty{0.0849}{kg m^2}$ với $M = \qty{1.292}{kg}$, và $\beta = I/(MR^2) = 0{,}568$ với $R = \qty{0.34}{m}$: lớn hơn một đĩa, nhỏ hơn một vành. (b) $I/R^2 = \qty{0.734}{kg}$ mỗi bánh, \qty{1.47}{kg} cho hai bánh, 1,8 phần trăm của \qty{80}{kg}. (c) Một gam ở lốp thêm khối lượng của nó và $I/R^2$ của nó, một thừa số $1 + (0{,}33/0{,}34)^2 = 1{,}94$. Một gam của khung xe chỉ thêm khối lượng của nó.
:::

::: answer exr:mul-rolling-friction
(b) Vành $31{,}0^\circ$, vỏ cầu $36{,}9^\circ$, đĩa $42{,}0^\circ$, quả cầu $46{,}4^\circ$.
:::

::: solution exr:mul-rolling-friction
(a) $\beta Mg\sin\alpha/(1 + \beta) \le \mu Mg\cos\alpha$ cho $\tan\alpha \le \mu(1 + \beta)/\beta$. (b) Với $\mu = 0{,}30$, $\tan\alpha = 0{,}60$, $0{,}75$, $0{,}90$ và $1{,}05$ ứng với $\beta = 1$, $\tfrac23$, $\tfrac12$ và $\tfrac25$. (c) Lực ma sát là lực duy nhất làm vật quay. Ở vành, nhiều khối lượng nhất phải quay ở bán kính lớn nhất. Vì vậy vành cần lực ma sát lớn nhất, bằng một nửa lực hướng xuống dốc, và nó trượt trước tiên.
:::

::: answer exr:mul-two-cylinders
$16R^3/3$, hai phần ba hình lập phương và gấp $4/\pi = 1{,}27$ lần quả cầu.
:::

::: hint exr:mul-two-cylinders
Đặt các trục dọc theo $x$ và $y$. Cắt phần chung thành các lát vuông góc với $z$. Mỗi lát là một hình vuông.
:::

::: solution exr:mul-two-cylinders
Hình trụ dọc theo $x$ là $y^2 + z^2 \le R^2$, và hình trụ dọc theo $y$ là $x^2 + z^2 \le R^2$. Ở độ cao $z$, cả hai cho $\lvert x \rvert, \lvert y \rvert \le \sqrt{R^2 - z^2}$, một hình vuông cạnh $2\sqrt{R^2 - z^2}$. Vậy $V = \int_{-R}^{R} 4(R^2 - z^2)\,\mathrm{d}z = 16R^3/3$. Hình lập phương cạnh $2R$ có $8R^3$, nên phần chung chiếm hai phần ba của nó. Quả cầu bên trong có $4\pi R^3/3$, và tỉ số là $4/\pi$, tỉ số của một hình vuông với hình tròn nội tiếp nó, từng lát một.
:::

::: answer exr:mul-hyperbola-map
(a) $1 \le u \le 4$, $1 \le v \le 4$. (b) $2v/\ell^2$ và $\lvert J \rvert = \ell^2/(2v)$. (c) $\tfrac32\ln 4\,\ell^2 = 2{,}079\,\ell^2$.
:::

::: solution exr:mul-hyperbola-map
(a) Các hyperbol là $u = 1$ và $u = 4$, các đường thẳng là $v = 1$ và $v = 4$. (b) $\partial u/\partial x = y/\ell^2$, $\partial u/\partial y = x/\ell^2$, $\partial v/\partial x = -y/x^2$ và $\partial v/\partial y = 1/x$, nên định thức là $y/(\ell^2 x) + y/(\ell^2 x) = 2v/\ell^2$. Jacobian của ánh xạ ngược là nghịch đảo của nó, vì hai ánh xạ triệt tiêu tác dụng của nhau, và $\lvert J \rvert = \ell^2/(2v)$. Không cần giải ra $x$ và $y$. (c) $A = \int_1^4\int_1^4 \ell^2/(2v)\,\mathrm{d}u\,\mathrm{d}v = 3 \times \tfrac12\ln 4\,\ell^2 = 2{,}079\,\ell^2$.
:::

::: answer exr:mul-ellipsoid
(b) \qty{1.08321e21}{m^3} và \qty{6371000.8}{m}, dưới bán kính trung bình \qty{8}{m}.
:::

::: solution exr:mul-ellipsoid
(a) Phép kéo giãn có $\lvert J \rvert = abc$ trong ba chiều, nên thể tích bằng $abc$ nhân với thể tích của quả cầu đơn vị, $4\pi abc/3$. (b) $c = \qty{6356752.3}{m}$, ngắn hơn $a$ \qty{21385}{m}. Thể tích là $4\pi a^2 c/3 = \qty{1.08321e21}{m^3}$. Quả cầu có cùng thể tích có bán kính $(a^2 c)^{1/3} = \qty{6371000.8}{m}$, và bán kính trung bình $(2a + c)/3$ là giá trị $\const[full]{R_E_mean}$. Chúng khác nhau \qty{8}{m} trên \qty{6371}{km}. Cả hai đều bằng $a(1 - f/3)$ ở bậc nhất theo độ dẹt, và hiệu số là $af^2/9$.
:::

::: answer exr:mul-earth-spin
(a) $L = \qty{5.85e33}{kg m^2/s}$ và $K = \qty{2.13e29}{J}$. (b) \qty{2.58e29}{J}. (c) Quỹ đạo có \qty{2.65e33}{J}, gấp khoảng 12400 lần. (d) \qty{4.9e21}{J}.
:::

::: solution exr:mul-earth-spin
(a) $M = \qty{5.9722e24}{kg}$ và $I = \beta MR^2 = \qty{8.016e37}{kg m^2}$. Khi đó $L = I\omega = \qty{5.85e33}{kg m^2/s}$ và $K = \tfrac12 I\omega^2 = \qty{2.13e29}{J}$. (b) Với $\beta = 0{,}4$, năng lượng lớn hơn 21 phần trăm, \qty{2.58e29}{J}. (c) Tốc độ trên quỹ đạo là \qty{29.78}{km/s}, và động năng của chuyển động trên quỹ đạo là \qty{2.65e33}{J}. (d) $K \propto \omega^2 \propto 1/T^2$, nên $\Delta K/K = -2\Delta T/T$, và năng lượng mất đi là $2 \times \qty{2.13e29}{J} \times \qty{1e-3}{s}/\qty{86164}{s} = \qty{4.9e21}{J}$.
:::

::: answer exr:mul-shell-potential
$\Phi = -GM/r$ bên ngoài và $-GM/R$ bên trong. Trường trong một quả cầu đồng chất là $g\,r/R$ hướng về tâm. Đường hầm mất $2\pi\sqrt{R/g} = \qty{84}{min}$ cả đi lẫn về.
:::

::: hint exr:mul-shell-potential
Một vành ở góc $\theta$ có khối lượng $\tfrac12 M\sin\theta\,\mathrm{d}\theta$, và theo định lí côsin $\ell^2 = r^2 + R^2 - 2rR\cos\theta$. Lấy $\ell$ làm biến của tích phân.
:::

::: solution exr:mul-shell-potential
Dải ở $\theta$ chứa phần $\tfrac12\sin\theta\,\mathrm{d}\theta$ của vỏ cầu, tất cả ở cùng khoảng cách $\ell$ đến điểm. Lấy vi phân $\ell^2 = r^2 + R^2 - 2rR\cos\theta$ cho $\ell\,\mathrm{d}\ell = rR\sin\theta\,\mathrm{d}\theta$, nên $\mathrm{d}m/\ell = M\,\mathrm{d}\ell/(2rR)$, và $\Phi = -\frac{GM}{2rR}\int \mathrm{d}\ell$. Bên ngoài, $\ell$ chạy từ $r - R$ đến $r + R$, tích phân bằng $2R$, và $\Phi = -GM/r$, thế của một chất điểm. Bên trong, nó chạy từ $R - r$ đến $R + r$, tích phân bằng $2r$, và $\Phi = -GM/R$ tại mọi điểm: không có trường. Một quả cầu đồng chất là một chồng các vỏ cầu. Ở bán kính $r$, các vỏ ngoài không gây ra lực hút nào, còn các vỏ trong tác dụng như khối lượng $M r^3/R^3$ đặt ở tâm, nên trường là $GMr/R^3 = g\,r/R$, với $g = GM/R^2$ ở bề mặt. Nó tăng như lực của một lò xo, và hòn đá dao động điều hòa với $\omega^2 = g/R$. Thời gian đi và về là $2\pi\sqrt{R/g}$, với $R = \const{R_E_mean}$ và $g = \const{g}$, tức \qty{84.4}{min}, chu kì của một vệ tinh bay sát mặt đất. Trái Đất thực đặc hơn ở bên trong, nên thời gian của nó sẽ ngắn hơn.
:::

::: answer exr:mul-lab-cm
(a) $(12{,}39;\ 10{,}74)$ cm. (b) $(12{,}55;\ 10{,}73)$ cm với \qty{0.08}{cm}. (c) $x_\mathrm{cm} = \qty{12.72}{cm}$, dời sang phải \qty{1.1}{mm}; phép treo chỉ thấy được nó ở khoảng một rưỡi độ bất định chuẩn, và phép đếm không thể thấy được nó.
:::

::: solution exr:mul-lab-cm
(a) Đường 1 đi từ $(1{,}0;\ 5{,}0)$ theo hướng $(23{,}0;\ 11{,}60)$, đường 2 từ $(23{,}0;\ 5{,}0)$ theo hướng $(-23{,}0;\ 12{,}45)$. Giao điểm ở $(12{,}39;\ 10{,}74)$ cm, làm tròn thành giá trị trong bảng. (b) Ba giá trị $x$ là 12,40; 12,65 và 12,60, với trung bình 12,55 và độ lệch chuẩn 0,13. Ba giá trị $y$ là 10,75; 10,60 và 10,85, với trung bình 10,73 và độ lệch chuẩn 0,13. Chia cho $\sqrt3$, các độ bất định là 0,08, tính bằng xentimét. (c) Khối lượng là $\sigma_0(A + 0{,}05\iint x\,\mathrm{d}A/\ell)$ và mômen là $\sigma_0(\iint x\,\mathrm{d}A + 0{,}05\iint x^2\,\mathrm{d}A/\ell)$. Với tấm bìa, $\iint x\,\mathrm{d}A = 4178{,}8$ và $\iint x^2\,\mathrm{d}A = 82944 - 100{,}53 \times (100 + 16) = 71282$, tính theo các lũy thừa của xentimét, tích phân thứ hai lấy từ hình chữ nhật và nửa hình tròn. Vậy $x_\mathrm{cm} = \frac{4178{,}8 + 148{,}5}{331{,}47 + 8{,}71}\ \mathrm{cm} = \qty{12.72}{cm}$, thay cho \qty{12.61}{cm}. Độ dịch chuyển, \qty{1.1}{mm}, bằng 1,4 lần độ bất định của phép treo. Nhiều lỗ hơn sẽ làm độ bất định nhỏ đi và có thể thấy được nó. Phép đếm giả thiết tấm bìa đồng chất và hoàn toàn không thể thấy nó; cân các dải cắt từ một tấm bìa thứ hai thì có thể. (d) Xoay tấm bìa lệch khỏi vị trí thực một góc nhỏ. Khối tâm nâng lên một lượng tỉ lệ với khoảng cách của nó đến ghim, nên mômen kéo tấm bìa trở lại nhỏ khi lỗ ở gần khối tâm. Khi đó ma sát của ghim giữ tấm bìa lệch xa hơn khỏi phương thẳng đứng.
:::

::: answer exr:mul-prem-shells
(a) \qty{5.9732e24}{kg}, \qty{8.0202e37}{kg m^2} và 0,3308. (b) Khoảng \qty{4480}{km}, 0,70 bán kính, so với 0,79 của một Trái Đất đồng chất. (c) Thấp 0,75 phần trăm khi không có các hàng ở ranh giới, cao 0,01 phần trăm khi có chúng.
:::

::: solution exr:mul-prem-shells
(a) Quy tắc hình thang áp dụng cho $4\pi r^2\rho$ và $\tfrac{8\pi}{3}r^4\rho$ trên 657 hàng cho $M = \qty{5.97318e24}{kg}$, $I = \qty{8.02023e37}{kg m^2}$ và $\beta = 0{,}33080$, như trong @ex:mul-earth-mass. (b) Tổng tích lũy của khối lượng vượt quá một nửa $M$ giữa \qty{4470}{km} và \qty{4480}{km}. Một quả cầu đồng chất chứa một nửa khối lượng của nó trong $0{,}5^{1/3}R = \qty{5057}{km}$. Một nửa khối lượng nằm trong 35 phần trăm thể tích phía trong. (c) Với các hàng cách nhau \qty{100}{km} và hàng ở mặt đất, và không có các hàng ở ranh giới, $M = \qty{5.928e24}{kg}$, thấp 0,75 phần trăm, và $\beta = 0{,}3297$. Một bước vượt qua một bước nhảy sẽ kẻ một đường thẳng ngang qua nó, và ở ranh giới của nhân, bước nhảy là \qty{4337}{kg/m^3}. Khi thêm các hàng ở ranh giới, mỗi đoạn nằm trong một vỏ, nơi khối lượng riêng biến đổi trơn, và $M = \qty{5.9736e24}{kg}$, cao hơn 0,008 phần trăm so với tổng với bước \qty{10}{km}. Ở chỗ hàm dưới dấu tích phân nhảy, hãy đặt một điểm ở mỗi bên.
:::

::: answer exr:mul-go-disc
(a) 0,5080; 0,50038 và 0,500037. (b) Sai số giảm như $0{,}33/\sqrt{N}$. (c) Với $n = 10$, $0{,}4975$.
:::

::: solution exr:mul-go-disc
Hàm `Grid` của `examples/F3/discbeta` làm phần (a):

```go file=examples/F3/discbeta/discbeta.go region=grid
h := 2 / float64(n)
var sum float64
for i := 0; i < n; i++ {
    x := -1 + (float64(i)+0.5)*h
    for j := 0; j < n; j++ {
        y := -1 + (float64(j)+0.5)*h
        if r2 := x*x + y*y; r2 < 1 {
            sum += r2
            count++
        }
    }
}
return sum / float64(count), count
```

(a) Với $n = 10$, có 80 ô nằm trong đĩa, $\pi$ ra 3,20, và hệ số là 0,5080. Với $n = 100$, hệ số là 0,5003755, và với $n = 1000$, nó là 0,5000368, từ 785456 ô. Sai số giảm khoảng 20 rồi 10 lần sau mỗi lần $n$ tăng 10 lần, không đều, vì các ô ở mép đi vào hoặc đi ra theo từng bước nhảy. (b) Hàm `MonteCarlo` gieo $N$ điểm. Sai số căn quân phương của 20 lần chạy là $3{,}4 \times 10^{-2}$ với $N = 100$, $3{,}8 \times 10^{-3}$ với $10^4$, $3{,}4 \times 10^{-4}$ với $10^6$ và $9{,}7 \times 10^{-5}$ với $10^7$. Nó theo $0{,}326/\sqrt{N}$: các giá trị của $r^2$ trong đĩa trải đều từ 0 đến 1, với độ lệch chuẩn $1/\sqrt{12} = 0{,}289$, và một phần $\pi/4$ số điểm rơi vào đĩa. Với $10^6$ điểm, lưới gần đúng hơn mười lần (@fig:mul-exr-grid-mc). Các điểm ngẫu nhiên chỉ thắng khi có nhiều chiều, nơi một lưới cần quá nhiều điểm. (c) Trong hàm `Rings`, khối lượng $\sum r_i\,\Delta r$ đúng bằng $\tfrac12$, vì quy tắc điểm giữa chính xác với một đường thẳng. Mômen $\sum r_i^3\,\Delta r$ hụt so với $\tfrac14$ đúng bằng sai số của quy tắc điểm giữa, $(\Delta r)^2 \int_0^1 6r\,\mathrm{d}r/24 = (\Delta r)^2/8$. Vậy hệ số là $\tfrac12 - 1/(4n^2)$, bằng 0,4975 với $n = 10$. Các vành dùng tính đối xứng của đĩa.
:::

::: answer exr:mul-card-pendulum
(a) $I_\mathrm{cm}/M = \qty{77.5}{cm^2}$. (b) \qty{0.865}{s}. (c) \qty{0.836}{s}. (d) $d = \qty{8.81}{cm}$, với $T = \qty{0.842}{s}$.
:::

::: solution exr:mul-card-pendulum
(a) Tính trên một đơn vị diện tích, theo các lũy thừa của xentimét. Hình chữ nhật có $(24^2 + 18^2)/12 = 75$ đối với tâm của nó, và tâm của nó cách khối tâm của tấm bìa $(0{,}61;\ 1{,}70)$, điều này thêm $0{,}37 + 2{,}89$; nhân với 432, được 33807. Nửa hình tròn có $R^2/2 = 32$ đối với điểm giữa của cạnh thẳng, $32 - 3{,}395^2 = 20{,}47$ đối với tâm của chính nó, và $20{,}47 + 2{,}61^2 + 7{,}30^2 = 80{,}62$ đối với khối tâm của tấm bìa; nhân với 100,53, được 8105. Tấm bìa có $33807 - 8105 = 25702$ chia cho 331,47, nên $I_\mathrm{cm}/M = \qty{77.5}{cm^2}$. (b) Lỗ C cách khối tâm $d = \qty{6.33}{cm}$, và $I/M = (77{,}5 + 6{,}33^2)\ \mathrm{cm^2} = \qty{117.6}{cm^2}$. Vậy $T = 2\pi\sqrt{\qty{117.6}{cm^2}/(\const{g} \times \qty{6.33}{cm})} = \qty{0.865}{s}$. (c) Hình chữ nhật có $d = \qty{8.0}{cm}$ và $I/M = \qty{139}{cm^2}$, nên $T = \qty{0.836}{s}$. (d) $I/(Md) = I_\mathrm{cm}/(Md) + d$ nhỏ nhất tại $d = \sqrt{I_\mathrm{cm}/M} = \qty{8.81}{cm}$, ở đó nó bằng $2 \times \qty{8.81}{cm}$, và $T = \qty{0.842}{s}$. Lỗ C, gần hơn \qty{2.5}{cm}, chỉ dao động chậm hơn 3 phần trăm: gần cực tiểu, chu kì hầu như không phụ thuộc vào $d$.
:::
