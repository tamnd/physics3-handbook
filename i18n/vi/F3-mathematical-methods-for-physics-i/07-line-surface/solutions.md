---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/solutions.md
source_hash: "50a149c2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsi-ready
1. $W = \mathbf{F} \cdot \Delta\mathbf{r} = (3{,}0)(2{,}0) + (4{,}0)(-1{,}0)\ \mathrm{J} = \qty{2.0}{J}$.
2. $\int_0^1 (3t^2 + 2t)\,\mathrm{d}t = 1 + 1 = 2$, và $\int_0^{2\pi} \sin^2 t\,\mathrm{d}t = \pi$.
3. $\mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\theta$, và $\int_0^{2\pi}\int_0^a r\,\mathrm{d}r\,\mathrm{d}\theta = 2\pi \times a^2/2 = \pi a^2$.
4. $\nabla\varphi = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}} = 4\,\hat{\mathbf{x}} + \hat{\mathbf{y}}$ tại $(1, 2)$.
5. $\mathbf{F} = -k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, hướng thẳng về gốc tọa độ.
:::

::: answer chk:lsi-work
1. Lực không đổi, nên $W = \mathbf{F} \cdot \Delta\mathbf{r} = (2{,}0)(3{,}0) + (5{,}0)(1{,}0)\ \mathrm{J} = \qty{11}{J}$ trên mọi đường đi giữa hai điểm.
2. $\mathbf{r}'(t) = \hat{\mathbf{x}} + 3t^2\,\hat{\mathbf{y}}$, nên $\mathrm{d}\boldsymbol{\ell} = (\hat{\mathbf{x}} + 3\,\hat{\mathbf{y}})\,\mathrm{d}t$ tại $t = 1$.
3. Bằng không. Tại mỗi điểm $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = 0$, vì bước đi dọc theo vận tốc.
:::

::: answer chk:lsi-conservative
1. Theo @eq:lsi-work-potential, $W = \qty{5.0}{J} - \qty{2.0}{J} = \qty{3.0}{J}$ từ A đến B, và \qty{-3.0}{J} khi đi về.
2. $\partial(2xy)/\partial x - \partial(y^2)/\partial y = 2y - 2y = 0$. Một thế là $\varphi = xy^2$.
3. Không. Trường của @eq:lsi-wire-field thỏa mãn phép thử tại mọi điểm trừ gốc tọa độ, và cho $2\pi$ quanh một vòng bao quanh gốc tọa độ.
:::

::: answer chk:lsi-circulation
1. $\Gamma = 2\pi\omega R^2 = 2\pi\,(\qty{0.50}{rad/s})(\qty{2.0}{m})^2 = \qty{12.6}{m^2/s}$.
2. Quanh dây dẫn, $\mu_0 I = \qty{5.03e-6}{T m}$, dù hình vuông lớn hay nhỏ. Bên cạnh dây dẫn, bằng không.
3. Bằng không. Dòng chảy là gradient của $v_0 x$, nên nó có thế.
:::

::: answer chk:lsi-flux
1. $\Phi = vA\cos\theta = (\qty{8.0}{m/s})(\qty{1.2}{m^2})\cos 40^\circ = \qty{7.35}{m^3/s}$.
2. Bằng không. Pháp tuyến của một mặt trong mặt phẳng $xz$ hướng dọc $\hat{\mathbf{y}}$, vuông góc với $\mathbf{E}$.
3. Thông lượng đổi dấu và giữ nguyên độ lớn.
:::

::: answer chk:lsi-curved
1. Trường hướng dọc theo pháp tuyến hướng ra ngoài và có cùng độ lớn trên cả mặt bên, nên $\Phi = E \times 2\pi s h = (\qty{50}{N/C})(2\pi)(\qty{0.10}{m})(\qty{0.30}{m}) = \qty{9.42}{N m^2/C}$.
2. Theo @eq:lsi-gauss, $\Phi = \qty{2.0e-9}{C}/\varepsilon_0 = \qty{225.9}{N m^2/C}$.
3. Trường đi vào qua các mặt nhìn về phía điện tích và đi ra qua các mặt còn lại. Thông lượng đi vào và thông lượng đi ra có cùng độ lớn.
:::

::: answer chk:lsi-paths-data
1. Mỗi bước dài $\sqrt{30^2 + 40^2}\ \mathrm{m} = \qty{50}{m}$, nên $L = \qty{100}{m}$.
2. Độ lên cao ròng là $\qty{12.5}{m} - \qty{12.0}{m} = \qty{0.5}{m}$. Tổng độ cao leo được là $0{,}4 + 0{,}4\ \mathrm{m} = \qty{0.8}{m}$.
3. Mỗi lần lệch qua lại làm một bước dài thêm, nên chiều dài tăng theo nhiễu. Công của trọng lực chỉ phụ thuộc vào độ cao của hai đầu, và nhiễu của các bước ở giữa triệt tiêu nhau.
:::

## Công dọc theo một đường đi

::: answer exr:lsi-predict-check
(a) Trường xoáy cho $\mathbf{F} \cdot \mathbf{r}' = 1$ và tích phân $2\pi$. Trường nguồn cho $\mathbf{F} \cdot \mathbf{r}' = 0$ và tích phân 0. (b) $-2\pi$ và 0.
:::

::: solution exr:lsi-predict-check
(a) Trên đường tròn, $\mathbf{r}' = -\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}}$. Trường xoáy ở đó là $-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}}$, nên $\mathbf{F} \cdot \mathbf{r}' = \sin^2 t + \cos^2 t = 1$, và tích phân từ 0 đến $2\pi$ là $2\pi$. Trường nguồn ở đó là $\cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$, nên $\mathbf{F} \cdot \mathbf{r}' = -\cos t\sin t + \sin t\cos t = 0$, và tích phân là 0. (b) Với $t$ từ 0 đến $-2\pi$, các hàm dưới dấu tích phân không đổi, và các tích phân là $-2\pi$ và 0. (c) Hạt cườm nhận công trong trường xoáy, vì trường đẩy nó dọc theo đường tròn tại mỗi điểm. Học sinh đó sai: tích phân quanh một vòng kín luôn bằng không chỉ khi trường có thế, chẳng hạn trường nguồn, là gradient của $\tfrac12(x^2 + y^2)$.
:::

::: answer exr:lsi-parabola-work
(a) $11/15 = 0{,}733$. (b) $2/3 = 0{,}667$. (c) $\mathbf{F}$ không phải là một gradient: phép thử cho $y$, không phải 0.
:::

::: solution exr:lsi-parabola-work
(a) Lấy $\mathbf{r} = t\,\hat{\mathbf{x}} + t^2\,\hat{\mathbf{y}}$, với $t$ từ 0 đến 1. Khi đó $\mathbf{r}' = \hat{\mathbf{x}} + 2t\,\hat{\mathbf{y}}$ và $\mathbf{F} = t^2\,\hat{\mathbf{x}} + t^3\,\hat{\mathbf{y}}$, nên $\mathbf{F} \cdot \mathbf{r}' = t^2 + 2t^4$, với tích phân $1/3 + 2/5 = 11/15 = 0{,}733$. (b) Với $\mathbf{r} = t\,\hat{\mathbf{x}} + t\,\hat{\mathbf{y}}$, $\mathbf{F} \cdot \mathbf{r}' = t^2 + t^2$, với tích phân $2/3$. (c) Hai đường đi giữa cùng hai điểm cho hai giá trị, nên tích phân của $\mathbf{F}$ phụ thuộc vào đường đi, và $\mathbf{F}$ không phải là một gradient. Phép thử cho $\partial(xy)/\partial x - \partial(x^2)/\partial y = y - 0 = y$, khác không.
:::

::: answer exr:lsi-helix
(a) $W = \qty{-9.42}{kJ}$. (b) \qty{77.08}{m}. (c) \qty{-1156}{J}.
:::

::: solution exr:lsi-helix
(a) Lấy $\mathbf{r}(t) = 3{,}0\cos(8\pi t)\,\hat{\mathbf{x}} + 3{,}0\sin(8\pi t)\,\hat{\mathbf{y}} + 16t\,\hat{\mathbf{z}}$ tính bằng mét, với $t$ từ 0 đến 1. Trọng lực là $-mg\,\hat{\mathbf{z}}$, nên $\mathbf{F} \cdot \mathbf{r}' = -mg \times \qty{16}{m}$, và tích phân theo $t$ là $W = -(\qty{60}{kg})(\const{g})(\qty{16}{m}) = \qty{-9417.6}{J}$, với $g = \const{g}$. Đây là $-mg\,\Delta z$, như @eq:lsi-gravity-work cho biết. (b) $\lvert \mathbf{r}' \rvert = \sqrt{(24\pi)^2 + 16^2}\ \mathrm{m} = \qty{77.08}{m}$ cho mỗi đơn vị của $t$, nên đường dốc dài \qty{77.08}{m}. (c) Lực cản lăn hướng ngược chiều chuyển động với độ lớn không đổi, nên $W = -\qty{15}{N} \times \qty{77.08}{m} = \qty{-1156}{J}$.
:::

## Trường có thế

::: answer exr:lsi-paths
(a) 2, 2 và 0, với $\varphi = xy$. (b) 0, $-2$ và $-4$, không có thế. (c) $\mathbf{F}$.
:::

::: solution exr:lsi-paths
(a) Trên $C_1$, $\mathbf{r} = 2t\,\hat{\mathbf{x}} + t\,\hat{\mathbf{y}}$ và $\mathbf{F} \cdot \mathbf{r}' = (t)(2) + (2t)(1) = 4t$, với tích phân 2. Trên $C_2$, chặng thứ nhất có $y = 0$ và $F_x = 0$, và chặng thứ hai có $x = 2$ và $F_y = 2$ trên một đoạn lên cao 1, nên tổng là 2. Quanh $C_3$, bốn cạnh cho $0 + 2 - 2 + 0 = 0$. Một thế là $\varphi = xy$, với $\varphi(\mathrm{P}) = 2$. (b) Trên $C_1$, $\mathbf{G} \cdot \mathbf{r}' = (t)(2) + (-2t)(1) = 0$. Trên $C_2$, chặng thứ nhất cho 0 và chặng thứ hai cho $G_y = -2$ trên một đoạn lên cao 1, nên được $-2$. Quanh $C_3$: 0 dọc cạnh dưới, $-2$ khi đi lên cạnh phải, $G_x = 1$ trên $\Delta x = -2$ dọc cạnh trên, tức là $-2$, và $G_y = 0$ khi đi xuống cạnh trái, nên được $-4$. (c) $\mathbf{F}$ thỏa mãn @eq:lsi-curl-test với $1 - 1 = 0$, và $\mathbf{G}$ không thỏa mãn với $-1 - 1 = -2$.
:::

::: answer exr:lsi-find-potential
(a) $1 - 1 = 0$. (b) $\varphi = x^2 + xy + y^3$. (c) 11.
:::

::: solution exr:lsi-find-potential
(a) $\partial(x + 3y^2)/\partial x = 1$ và $\partial(2x + y)/\partial y = 1$, nên phép thử cho 0. (b) Dọc trục $x$ đến $(X, 0)$, $F_x = 2x$, cho $X^2$. Đi lên đến $(X, Y)$, $F_y = X + 3y^2$, cho $XY + Y^3$. Vậy $\varphi = x^2 + xy + y^3$. Kiểm tra: $\partial\varphi/\partial x = 2x + y$ và $\partial\varphi/\partial y = x + 3y^2$. (c) Theo @eq:lsi-gradient-theorem, $\varphi(1, 2) - \varphi(0, 0) = 1 + 2 + 8 = 11$.
:::

::: answer exr:lsi-gradient-test
(a) Có, $\varphi = xy^2$. (b) Có, $\varphi = (x^3 + y^3)/3$. (c) Không. (d) Có, $\varphi = x\cos y$.
:::

::: solution exr:lsi-gradient-test
Phép thử @eq:lsi-curl-test cho (a) $2y - 2y = 0$, (b) $0 - 0 = 0$, (c) $2 - 1 = 1$, và (d) $-\sin y - (-\sin y) = 0$. Mặt phẳng không có lỗ, nên các trường (a), (b) và (d) là gradient. Lấy tích phân $F_x$ theo $x$ rồi kiểm tra lại với $F_y$, ta được $\varphi = xy^2$, $\varphi = (x^3 + y^3)/3$ và $\varphi = x\cos y$. Với (c), đi dọc $x$ trước thì được $2XY$, còn đi dọc $y$ trước thì được $XY$, nên không có thế nào.
:::

::: answer exr:lsi-spring-2d
$W = \qty{-0.75}{J}$, trên mọi đường đi.
:::

::: solution exr:lsi-spring-2d
Lực là $-\nabla U$ với $U = \tfrac12 k(x^2 + y^2)$, nên theo @eq:lsi-work-potential $W = U(\mathrm{A}) - U(\mathrm{B}) = \tfrac12(\qty{50}{N/m})\bigl[(\qty{0.10}{m})^2 - (\qty{0.20}{m})^2\bigr] = \qty{-0.75}{J}$. Lực của các lò xo là một trường có thế, nên đường đi không quan trọng.
:::

::: answer exr:lsi-satellite
(a) $W = -GM_\mathrm{E} m/(2R_\mathrm{E}) = \qty{-1.562e10}{J}$. (b) $mgR_\mathrm{E} = \qty{3.13e10}{J}$, gấp đôi.
:::

::: solution exr:lsi-satellite
(a) Với $U = -GM_\mathrm{E} m/r$, @eq:lsi-work-potential cho $W = U(R_\mathrm{E}) - U(2R_\mathrm{E}) = -GM_\mathrm{E} m/R_\mathrm{E} + GM_\mathrm{E} m/(2R_\mathrm{E}) = -GM_\mathrm{E} m/(2R_\mathrm{E})$. Với các con số, $W = \qty{-1.562e10}{J}$, trên mọi đường đi. (b) Nếu trọng lượng giữ nguyên bằng $mg$, công sẽ là $-mgR_\mathrm{E} = \qty{-3.13e10}{J}$. Lực hút giảm theo $1/r^2$, còn một phần tư tại $2R_\mathrm{E}$, nên công thật nhỏ hơn, ở đây bằng một nửa.
:::

::: answer exr:lsi-closed-zero
(a) Hàm dưới dấu tích phân là $-\mathrm{d}U/\mathrm{d}t$. (b) Một đường đi kín có $\mathrm{A} = \mathrm{B}$. (c) Công của lực ma sát quanh một vòng là âm.
:::

::: solution exr:lsi-closed-zero
(a) Dọc theo $\mathbf{r}(t)$ từ A tại $t_0$ đến B tại $t_1$, quy tắc đạo hàm hàm hợp cho $\mathrm{d}U(\mathbf{r}(t))/\mathrm{d}t = \nabla U \cdot \mathbf{r}'(t)$. Vậy $\mathbf{F} \cdot \mathbf{r}' = -\mathrm{d}U/\mathrm{d}t$, và theo định lí cơ bản của Chương 3, tích phân là $-[U(\mathrm{B}) - U(\mathrm{A})]$. (b) Một đường đi kín kết thúc ở chính nơi bắt đầu, nên $U(\mathrm{A}) - U(\mathrm{B}) = 0$. (c) Đẩy một cái hộp quanh một vòng kín trên sàn. Ở mỗi bước, ma sát sinh công $-\mu mg\,\mathrm{d}\ell < 0$, nên công quanh vòng bằng $-\mu mg$ nhân với độ dài của vòng, khác không. Theo (b), ma sát không thể là $-\nabla U$.
:::

## Lưu số

::: answer exr:lsi-shear
(a) $\Gamma = \qty{-0.80}{m^2/s}$. (b) Cạnh trên. (c) Bánh xe quay theo chiều kim đồng hồ, với \qty{0.10}{rad/s}.
:::

::: solution exr:lsi-shear
(a) Đi vòng từ góc ở gốc tọa độ. Dọc theo bờ, $v = 0$. Đi lên cạnh phải, dòng chảy dọc theo $x$ còn các bước dọc theo $y$, nên $\mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell} = 0$. Dọc cạnh trên, $y = \qty{2.0}{m}$ và $v = \qty{0.40}{m/s}$, và các bước đi ngược dòng chảy trên \qty{2.0}{m}, cho $\qty{-0.80}{m^2/s}$. Đi xuống cạnh trái, lại bằng 0. (b) Lưu số đó chỉ do cạnh trên. Nước chảy dọc cạnh trên nhanh hơn ở sát bờ, nơi nước đứng yên. (c) Tỉ số $\Gamma/A = \qty{-0.80}{m^2/s}/\qty{4.0}{m^2} = \qty{-0.20}{s^{-1}}$ bằng $2\omega$, nên bánh xe cánh gạt quay với $\omega = \qty{-0.10}{rad/s}$, theo chiều kim đồng hồ trên hình. Nước ở xa bờ đẩy các cánh phía trên mạnh hơn.
:::

::: answer exr:lsi-wire-square
(a) $\mu_0 I/4 = \qty{1.571e-6}{T m}$. (b) $\mu_0 I = \qty{6.283e-6}{T m}$. (c) Không.
:::

::: solution exr:lsi-wire-square
(a) Trên cạnh $x = d$, với $y$ từ $-d$ đến $d$, bước đi là $\hat{\mathbf{y}}\,\mathrm{d}y$, và trường của @eq:lsi-wire-b bằng $\mu_0 I/(2\pi)$ nhân với @eq:lsi-wire-field. Vậy $\mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \frac{\mu_0 I}{2\pi}\,\frac{d}{d^2 + y^2}\,\mathrm{d}y$, và tích phân là $\frac{\mu_0 I}{2\pi}\bigl[\arctan(y/d)\bigr]_{-d}^{d} = \frac{\mu_0 I}{2\pi} \times \frac{\pi}{2} = \frac{\mu_0 I}{4}$. Với $I = \qty{5.0}{A}$, giá trị này là \qty{1.571e-6}{T m}. (b) Bốn cạnh giống nhau, nên lưu số là $\mu_0 I = \qty{6.283e-6}{T m}$, như @eq:lsi-ampere cho biết. (c) Đáp số không chứa $d$. Nhìn từ dây dẫn, mỗi cạnh chiếm một góc vuông, tức một phần tư vòng, với mọi $d$.
:::

::: answer exr:lsi-wire-any-circle
(a) $\mathbf{F} \cdot \mathbf{r}' = 1$ với mọi $R$. (b) Trên một đường tròn như vậy, $\mathbf{F}$ là gradient của góc cực. (c) Mặt phẳng bỏ đi gốc tọa độ có một lỗ.
:::

::: solution exr:lsi-wire-any-circle
(a) Với $\mathbf{r} = R\cos t\,\hat{\mathbf{x}} + R\sin t\,\hat{\mathbf{y}}$, trường là $(-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}})/R$ và $\mathbf{r}' = R(-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}})$, nên $\mathbf{F} \cdot \mathbf{r}' = 1$ và lưu số là $2\pi$. (b) Một đường tròn không bao quanh gốc tọa độ nằm trong một nửa mặt phẳng không chứa gốc tọa độ. Trên nửa mặt phẳng đó, góc cực $\theta$ có một giá trị trơn tại mỗi điểm, và $\nabla\theta = \mathbf{F}$. Vậy lưu số bằng không theo @eq:lsi-closed-zero. (c) Phép thử đúng tại mọi điểm của mặt phẳng bỏ đi gốc tọa độ, nhưng miền đó có một lỗ. Mọi thế đều phải là góc cực cộng một hằng số. Góc cực không thể trơn trên cả một vòng quanh gốc tọa độ, vì nó tăng thêm $2\pi$ sau mỗi vòng.
:::

## Thông lượng

::: answer exr:lsi-cube
(a) 0 trên mặt $x = 0$, \qty{2.0}{N m^2/C} trên mặt $x = a$, và 0 trên bốn mặt còn lại. (b) \qty{2.0}{N m^2/C}. (c) Bằng không.
:::

::: solution exr:lsi-cube
(a) Trên mặt $x = 0$, trường bằng không. Trên mặt $x = a$, trường là $E_0\,\hat{\mathbf{x}}$ và pháp tuyến hướng ra ngoài là $\hat{\mathbf{x}}$, nên thông lượng là $E_0 a^2 = (\qty{200}{N/C})(\qty{0.10}{m})^2 = \qty{2.0}{N m^2/C}$. Trên bốn mặt còn lại, pháp tuyến vuông góc với $\mathbf{E}$. (b) Tổng là \qty{2.0}{N m^2/C}. Theo @eq:lsi-gauss, hình lập phương chứa điện tích $\varepsilon_0 \times \qty{2.0}{N m^2/C} = \qty{1.8e-11}{C}$. (c) Một trường đều đi vào qua một mặt và đi ra qua mặt đối diện với cùng thông lượng, nên tổng bằng không, và hình lập phương không chứa điện tích.
:::

::: answer exr:lsi-panel
(a) \qty{1575.7}{W}. (b) \qty{1225.7}{W}. (c) $40^\circ$, \qty{1600}{W}.
:::

::: solution exr:lsi-panel
(a) Tấm pin nghiêng $30^\circ$ về phía mặt trời, nên pháp tuyến của nó lệch $30^\circ$ so với phương thẳng đứng về phía mặt trời. Ánh sáng tới từ hướng lệch $90^\circ - 50^\circ = 40^\circ$ so với phương thẳng đứng, nên góc giữa pháp tuyến và ánh sáng là $10^\circ$. Thông lượng là $(\qty{1000}{W/m^2})(\qty{1.6}{m^2})\cos 10^\circ = \qty{1575.7}{W}$. (b) Khi nằm phẳng, góc là $40^\circ$, và công suất là $\qty{1600}{W} \times \cos 40^\circ = \qty{1225.7}{W}$. (c) Thông lượng lớn nhất khi pháp tuyến chỉ về phía mặt trời, ở góc nghiêng $40^\circ$, với \qty{1600}{W}.
:::

::: answer exr:lsi-pipe
(a) $\pi a^2 v_0/2 = \qty{6.28e-5}{m^3/s}$. (b) \qty{3.77}{L/min}. (c) $v_0/2 = \qty{0.20}{m/s}$.
:::

::: solution exr:lsi-pipe
(a) Dòng chảy dọc theo trục, vuông góc với tiết diện, nên $\Phi = \int v\,\mathrm{d}A$ với $\mathrm{d}A = s\,\mathrm{d}s\,\mathrm{d}\varphi$. Khi đó $\Phi = 2\pi v_0 \int_0^a (1 - s^2/a^2)\,s\,\mathrm{d}s = 2\pi v_0\,(a^2/2 - a^2/4) = \pi a^2 v_0/2 = \qty{6.28e-5}{m^3/s}$. (b) Nhân với $60\,000$, hệ số đổi từ mét khối mỗi giây ra lít mỗi phút, ta được $\qty{3.77}{L/min}$. (c) Tốc độ trung bình là $\Phi/(\pi a^2) = v_0/2 = \qty{0.20}{m/s}$, bằng một nửa tốc độ trên trục.
:::

::: answer exr:lsi-windscreen
(a) Khoảng \qty{8.7}{L/h}. (b) Khoảng \qty{30}{L/h}. (c) Chuyển động của xe thêm một thông lượng lớn qua kính.
:::

::: solution exr:lsi-windscreen
(a) Kính nghiêng về phía sau $60^\circ$ so với phương thẳng đứng, nên pháp tuyến hướng về phía trước và lên trên, hợp với phương ngang một góc $60^\circ$: $\hat{\mathbf{n}} = 0{,}5\,\hat{\mathbf{x}} + 0{,}866\,\hat{\mathbf{z}}$. Khi xe đỗ, chỉ có chuyển động rơi của mưa đóng góp: $\qty{10}{L/h}$ trên mỗi mét vuông mặt đất nằm ngang nhân với $0{,}866$, khoảng \qty{8.7}{L/h}. (b) Pháp tuyến nghiêng về phía trước một góc $\alpha = 30^\circ$. Theo @eq:lsi-umbrella với $c = (\qty{10}{mm/h})/(\qty{6.0}{m/s}) = 4{,}63 \times 10^{-7}$, $\Phi = c\,(\qty{12.5}{m/s} + \qty{5.20}{m/s})(\qty{1.0}{m^2}) = \qty{8.19e-6}{m^3/s}$, khoảng \qty{29.5}{L/h}. (c) Khi xe chạy nhanh, kính quét qua mưa, và mỗi giây kính nhận lượng nước gấp 3,4 lần.
:::

## Mặt cong và mặt kín

::: answer exr:lsi-dome
(a) $\pi R^2 E_0 = \qty{18.85}{N m^2/C}$. (b) \qty{-18.85}{N m^2/C}. (c) Bằng không.
:::

::: solution exr:lsi-dome
(a) Trên mái vòm, $\mathbf{E} \cdot \hat{\mathbf{r}} = E_0\cos\theta$, nên với @eq:lsi-sphere-area, $\Phi = E_0 R^2 \int_0^{2\pi}\int_0^{\pi/2} \cos\theta\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = E_0 R^2 \times 2\pi \times \tfrac12 = \pi R^2 E_0 = \qty{18.85}{N m^2/C}$. (b) Đáy có pháp tuyến hướng ra ngoài $-\hat{\mathbf{z}}$ và diện tích $\pi R^2$, nên $\Phi = -\pi R^2 E_0$. (c) Tổng bằng không, như @eq:lsi-gauss cho biết với một mặt không chứa điện tích bên trong. Các đường sức đi vào qua đáy đều đi ra qua mái vòm.
:::

::: answer exr:lsi-cube-face
(a) \qty{225.9}{N m^2/C} và \qty{37.6}{N m^2/C}. (b) Thông lượng qua một mặt thay đổi.
:::

::: solution exr:lsi-cube-face
(a) Theo @eq:lsi-gauss, $\Phi = \qty{2.0e-9}{C}/\varepsilon_0 = \qty{225.9}{N m^2/C}$. Nhìn từ tâm, sáu mặt giống nhau, nên mỗi mặt nhận một phần sáu, \qty{37.6}{N m^2/C}. (b) Tổng vẫn là $q/\varepsilon_0$ với mọi điểm bên trong. Khi điện tích dịch về phía một mặt, mặt đó chiếm một phần lớn hơn trong các hướng quanh điện tích, và thông lượng qua mặt đó tăng.
:::

::: answer exr:lsi-line-charge
(a) $\lambda L/\varepsilon_0 = \qty{282.4}{N m^2/C}$. (b) Bằng không. (c) Hình trụ chứa điện tích $\lambda L$.
:::

::: solution exr:lsi-line-charge
(a) Trên mặt bên, trường hướng dọc $\hat{\mathbf{s}}$, nên với @eq:lsi-cylinder-area, $\mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{\lambda}{2\pi\varepsilon_0 s}\,s\,\mathrm{d}\varphi\,\mathrm{d}z$, và tích phân theo $\varphi$ từ 0 đến $2\pi$ và theo $z$ trên $L$ là $\lambda L/\varepsilon_0 = \qty{282.4}{N m^2/C}$. (b) Trên hai đáy, pháp tuyến dọc theo dây, vuông góc với trường. (c) Điện tích bên trong là $\lambda L$, và @eq:lsi-gauss cho $\lambda L/\varepsilon_0$. Trường giảm theo $1/s$ còn mặt bên tăng theo $s$, nên $s$ bị khử.
:::

::: answer exr:lsi-sphere-flux
(a) $4\pi$. (b) $\mathbf{F} \cdot \mathrm{d}\mathbf{A} = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. (c) Các góc khối của các mặt cộng lại bằng $4\pi$.
:::

::: hint exr:lsi-sphere-flux
Với (a), đặt $\mathrm{d}\mathbf{A}$ của @eq:lsi-sphere-area vào tích phân, và bạn sẽ thấy $r$ bị khử. Với (c), cắt hình lập phương thành các mảnh mà một hình nón hẹp từ gốc tọa độ cắt ra, và so sánh mỗi mảnh với mảnh của một mặt cầu trong cùng hình nón đó.
:::

::: solution exr:lsi-sphere-flux
(a) và (b) Trên một mặt cầu bán kính $r$, $\mathbf{F} = \hat{\mathbf{r}}/r^2$ và $\mathrm{d}\mathbf{A} = \hat{\mathbf{r}}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, nên $\mathbf{F} \cdot \mathrm{d}\mathbf{A} = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$, là góc khối của mảnh. Tích phân của nó trên mặt cầu là $2 \times 2\pi = 4\pi$, với mọi $r$. (c) Lấy một hình nón nhỏ gồm các hướng đi ra từ gốc tọa độ. Nó cắt ra một mảnh diện tích $\mathrm{d}A$ trên một mặt của hình lập phương, ở khoảng cách $r$ và với pháp tuyến hợp với $\hat{\mathbf{r}}$ một góc $\alpha$. Thông lượng qua mảnh là $\cos\alpha\,\mathrm{d}A/r^2$, là góc khối của hình nón. Mỗi hướng từ gốc tọa độ gặp hình lập phương một lần, nên thông lượng đi ra khỏi hình lập phương là toàn bộ góc khối, $4\pi$.
:::

## Đường đi từ dữ liệu

::: answer exr:lsi-track
(a) \qty{209.0}{m} trên bản đồ và \qty{210.1}{m} dọc theo mặt đất. (b) \qty{21.0}{m} và \qty{-14.4}{kJ}. (c) Khoảng 0,5 phần trăm, \qty{1}{m}.
:::

::: solution exr:lsi-track
(a) Các bước trên bản đồ là \qty{41.23}{m}, \qty{43.01}{m}, \qty{43.01}{m}, \qty{39.05}{m} và \qty{42.72}{m}, với tổng \qty{209.0}{m} theo @eq:lsi-track-length. Với các độ lên cao 3,5; 5,5; 5,5; 3,5 và \qty{3.0}{m}, các bước dọc theo mặt đất cộng lại thành \qty{210.1}{m}. (b) Độ lên cao là $\qty{33.0}{m} - \qty{12.0}{m} = \qty{21.0}{m}$, và theo @eq:lsi-track-work, $W = -(\qty{70}{kg})(\const{g})(\qty{21.0}{m}) = \qty{-14.4}{kJ}$, với $g = \const{g}$. (c) Nếu sai số của các điểm định vị không phụ thuộc vào nhau, sai số của một bước có $\sigma_\delta^2 = 2 \times (\qty{3}{m})^2 = \qty{18}{m^2}$ theo mỗi hướng. Với các bước dài khoảng \qty{42}{m}, @eq:lsi-length-bias cho $18/(2 \times 42^2) = 0{,}005$, khoảng 0,5 phần trăm, hay \qty{1}{m} trên cả vết đường đi. Nhờ các bước dài, sai số nhỏ.
:::

::: answer exr:lsi-climb
(a) Bằng không. (b) Nhiễu và cách làm trơn. (c) Ứng dụng thứ hai.
:::

::: solution exr:lsi-climb
(a) Buổi chạy bắt đầu và kết thúc ở cùng một độ cao, nên theo @eq:lsi-track-work, công của trọng lực trong cả buổi chạy bằng không, dù người chạy đã gắng sức trên các con dốc. (b) Tổng độ cao leo được chỉ cộng các đoạn lên. Nhiễu của các độ cao tạo ra những đoạn lên và xuống nhỏ không có thật, và mỗi đoạn lên đều được tính. Hai ứng dụng với cảm biến, tần suất đọc hay cách làm trơn khác nhau cho các tổng khác nhau. (c) Làm trơn bỏ đi các đoạn lên giả nhỏ, nên ứng dụng có tổng nhỏ hơn, \qty{365}{m}, có lẽ làm trơn nhiều hơn.
:::

## Bài thực hành trên ngọn đồi

::: answer exr:lsi-lab-heights
(a) \qty{0.305}{Pa} mỗi phút; số đọc thứ hai tại A lệch số đọc đầu tiên \qty{0.1}{Pa}. (b) \qty{23.96}{m} và \qty{24.03}{m}; \qty{-14.10}{kJ} và \qty{-14.14}{kJ}. (c) \qty{0.07(11)}{m}, không phải một hiệu thật. (d) \qty{25.2}{m} so với \qty{24.0}{m}.
:::

::: solution exr:lsi-lab-heights
(a) Số đọc cuối cùng ở A cao hơn số đọc đầu tiên $\qty{100907.0}{Pa} - \qty{100900.3}{Pa} = \qty{6.7}{Pa}$, sau \qty{22}{min}, nên độ trôi là \qty{0.305}{Pa} mỗi phút. Trừ đi $0{,}305\,t$ pascal, với $t$ tính bằng phút: số đọc thứ hai tại A trở thành $\qty{100902.2}{Pa} - \qty{1.8}{Pa} = \qty{100900.4}{Pa}$, lệch số đọc đầu tiên \qty{0.1}{Pa}. Một độ trôi đều phù hợp với ba số đọc. (b) Ở đây $\rho g = \qty{11.248}{Pa/m}$. Ở B theo các bậc thang, số đọc đã hiệu chỉnh là $\qty{100632.0}{Pa} - \qty{1.2}{Pa} = \qty{100630.8}{Pa}$, và theo @eq:lsi-lab-height, $h = \qty{269.5}{Pa}/\qty{11.248}{Pa/m} = \qty{23.96}{m}$. Theo lối đi, $\qty{100634.9}{Pa} - \qty{4.9}{Pa} = \qty{100630.0}{Pa}$, và $h = \qty{270.3}{Pa}/\qty{11.248}{Pa/m} = \qty{24.03}{m}$. Công của trọng lực là $-mgh$: $-(\qty{60}{kg})(\const{g})(\qty{23.96}{m}) = \qty{-14.10}{kJ}$ theo các bậc thang và \qty{-14.14}{kJ} theo lối đi. (c) Hiệu dùng hai số đọc ở B, mỗi số đọc có sai số \qty{0.8}{Pa}, và độ trôi trong \qty{12}{min} giữa chúng. Độ trôi được tính từ hai số đọc cách nhau \qty{22}{min}, nên sai số của nó là $\sqrt{2}\,\qty{0.8}{Pa}/22 = \qty{0.051}{Pa}$ mỗi phút, và \qty{0.62}{Pa} trong \qty{12}{min}. Gộp lại, $\sqrt{0{,}8^2 + 0{,}8^2 + 0{,}62^2} = \qty{1.29}{Pa}$, tức \qty{0.11}{m}. Hiệu là \qty{0.07(11)}{m}, nhỏ hơn một độ bất định, nên bài thực hành không thấy khác biệt nào. Tính theo công, hiệu là \qty{0.04(7)}{kJ}. (d) Trên lối đi, các đoạn lên giữa các lần dừng là 5,07, 4,42, 7,70 và \qty{8.02}{m}, với một đoạn xuống \qty{1.18}{m} từ P2 tới P3. Các đoạn lên cộng lại được \qty{25.2}{m}. Công của trọng lực dùng các đoạn lên trừ các đoạn xuống, \qty{24.0}{m}, như trên các bậc thang, nơi bước nào cũng đi lên.
:::

::: answer exr:lsi-lab-noise
(a) \qty{0.10}{m}. (b) Khoảng 120 cặp. (c) \qty{5.2}{Pa}, tức \qty{0.46}{m}.
:::

::: solution exr:lsi-lab-noise
(a) Độ cao là $h = (p_A - p)/(\rho g)$, với hai số đọc, mỗi số đọc có sai số \qty{0.8}{Pa}. Hiệu của chúng có sai số $\sqrt{2}\,\qty{0.8}{Pa} = \qty{1.13}{Pa}$, và độ cao có sai số $\qty{1.13}{Pa}/\qty{11.25}{Pa/m} = \qty{0.10}{m}$. (b) Trung bình của $N$ cặp có độ bất định $\qty{0.11}{m}/\sqrt{N}$. Để có \qty{0.01}{m}, $N = (0{,}11/0{,}01)^2 = 121$, khoảng 120 cặp lần leo. Với \qty{22}{min} cho mỗi cặp, đó là hơn \qty{40}{h} đi bộ, và thời tiết không trôi đều trong thời gian dài như vậy. Bài thực hành kiểm tra tính độc lập với đường đi đến khoảng \qty{0.1}{m} trên \qty{24}{m}, tức 0,4 phần trăm. (c) $\tfrac12 (\qty{1.147}{kg/m^3})(\qty{3.0}{m/s})^2 = \qty{5.2}{Pa}$, và $\qty{5.2}{Pa}/\qty{11.25}{Pa/m} = \qty{0.46}{m}$. Một cơn gió giật làm số đọc lệch gần năm lần nhiễu của một độ cao, nên hãy che gió cho điện thoại.
:::

::: answer exr:lsi-lab-drag
(a) \qty{1.24}{N}. (b) Lực cản \qty{-77}{J} trên các bậc thang và \qty{-446}{J} trên lối đi; trọng lực \qty{-14.1}{kJ} trên cả hai. (c) Lực cản \qty{-892}{J}, trọng lực 0. (d) Trọng lực.
:::

::: solution exr:lsi-lab-drag
(a) $F = \tfrac12 (\qty{1.147}{kg/m^3})(\qty{0.24}{m^2})(\qty{3.0}{m/s})^2 = \qty{1.24}{N}$. (b) Lực cản hướng ngược với mỗi bước và có cùng độ lớn trên mỗi bước, nên công của nó bằng $-F$ nhân với chiều dài của tuyến đường: $-(\qty{1.24}{N})(\qty{62}{m}) = \qty{-77}{J}$ trên các bậc thang và $-(\qty{1.24}{N})(\qty{360}{m}) = \qty{-446}{J}$ trên lối đi. Công của trọng lực là $-(\qty{60}{kg})(\const{g})(\qty{24.0}{m}) = \qty{-14.1}{kJ}$ trên cả hai tuyến đường. Trên lối đi, công của lực cản bằng 3,2 phần trăm công của trọng lực. (c) Lên và xuống theo lối đi là \qty{720}{m}, và công của lực cản là $-(\qty{1.24}{N})(\qty{720}{m}) = \qty{-892}{J}$. Trọng lực thực hiện \qty{-14.1}{kJ} khi lên và \qty{14.1}{kJ} khi xuống, tổng cộng 0. (d) Trọng lực có thế, $mgh$: công của nó chỉ phụ thuộc vào hai đầu và bằng không quanh vòng. Công của lực cản tăng theo chiều dài của tuyến đường và khác không quanh một vòng, nên lực cản không có thế.
:::
