---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/02-contour/solutions.md
source_hash: "fe133c0f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctr-ready
1. $z(t) = 1 + i + 2e^{it}$, và $\mathrm{d}z/\mathrm{d}t = 2ie^{it}$.
2. $1/(1 - w)$. Với $w = z/2$, $1/(1 - z/2) = 1 + z/2 + z^2/4 + \cdots$, hội tụ khi $|z| < 2$.
3. Với $x = \cos t$ và $y = \sin t$, $-y\,\mathrm{d}x + x\,\mathrm{d}y = (\sin^2 t + \cos^2 t)\,\mathrm{d}t$, và tích phân bằng $2\pi$.
4. $\partial F_y/\partial x - \partial F_x/\partial y = 1 + 1 = 2$, nhân với diện tích $\pi$ của hình tròn: $2\pi$.
5. $-1/(z - 2)^2$. Hàm giải tích tại mọi $z \ne 2$.
:::

::: answer chk:ctr-paths
1. $(1 + i)^3/3 = (-2 + 2i)/3$. Nó không phụ thuộc đường đi, vì $z^3/3$ là một nguyên hàm trên toàn mặt phẳng.
2. Quanh $|z| = 1$ điểm $2$ ở bên ngoài và tích phân bằng $0$. Quanh $|z| = 3$ nó ở bên trong, và tích phân bằng $2\pi i$, như quanh một đường tròn có tâm $2$.
3. $0$: $z^{-2}$ có nguyên hàm $-1/z$, hàm này có một giá trị duy nhất trên đường tròn.
4. $\Phi' = U + (m/2\pi)/z$, và $\oint\Phi'\,\mathrm{d}z = 0 + (m/2\pi)\,2\pi i = im$. Phần thực, lưu số, bằng không; phần ảo là thông lượng $m$ đi ra khỏi đường tròn, lưu lượng của nguồn.
:::

::: answer chk:ctr-cauchy-formula
1. Với $f = \cos z$ và $n = 2$, tích phân bằng $2\pi i f''(0)/2! = 2\pi i \times (-1)/2 = -\pi i$.
2. Giá trị trung bình trên đường tròn, \qty{3.0}{V}: số hạng chứa $\cos\theta$ có trung bình bằng không.
3. Hàm $x^2 - y^2$ điều hòa và có các giá trị biên này, nên nó chính là hàm cần tìm. Tại tâm nó bằng $0$, trung bình của $\cos 2\theta$ trên biên. Giá trị lớn nhất của nó, $1$, nằm trên biên tại $(\pm 1, 0)$.
4. $|e^z| = e^x$, tăng không giới hạn khi $x$ tăng. Trên đường thẳng $x = 2$, $|e^z| = e^2 = 7{,}389056$ tại mọi điểm.
:::

::: answer chk:ctr-laurent
1. $e^z/z^2 = 1/z^2 + 1/z + \tfrac{1}{2} + \cdots$, với thặng dư $1$.
2. $g/h' = 2/(2 \times 2) = \tfrac{1}{2}$.
3. $0$: chuỗi chỉ gồm một số hạng $(z - 1)^{-2}$, không có $(z - 1)^{-1}$.
4. $0$. Theo @eq:ctr-residue-order với $p = 2$, thặng dư là đạo hàm tại $0$ của $z^2/(z\sin z) = z/\sin z = 1 + z^2/6 + \cdots$, một hàm chẵn, có đạo hàm tại $0$ bằng không.
:::

::: answer chk:ctr-residues
1. Cực điểm $2i$ có thặng dư $1/(4i)$, nên tích phân bằng $2\pi i/(4i) = \pi/2$.
2. $x^2 + 2x + 2 = (x + 1)^2 + 1$ có các cực điểm $-1 \pm i$. Tại $-1 + i$ thặng dư là $1/(2i)$, và tích phân bằng $\pi$.
3. Với $1/(1 + x^2)$ và $x^2/(1 + x^4)$, khi đó $|zf| \approx 1/R$. Với $x/(1 + x^2)$, $|zf| \to 1$, và cận đơn giản không co lại.
4. Theo @eq:ctr-cos-integral với $a = 1$ và $k = 1$: $\pi/e = 1{,}155727$.
:::

## Bài tập

::: answer exr:ctr-predict-check
(a) $0{,}489957$, $0{,}218669$, $-0{,}927295$ và $0{,}218669$, cho các cạnh phải, trên, trái và dưới. (b) $0$, $-0{,}611888$, $0$ và $0{,}611888$. (c) $0$.
:::

::: solution exr:ctr-predict-check
(a) Dọc mỗi cạnh, phần ảo của $\int\mathrm{d}z/z$ là độ biến thiên góc của $z$. Các đỉnh có các góc $\arg(4 - i) = -0{,}244979$, $\arg(4 + i) = 0{,}244979$, $\arg(2 + i) = 0{,}463648$ và $\arg(2 - i) = -0{,}463648$. Cạnh phải, từ $4 - i$ tới $4 + i$, quay được $0{,}489957$; cạnh trên, từ $4 + i$ tới $2 + i$, quay được $0{,}218669$; cạnh trái, từ $2 + i$ tới $2 - i$, quay được $-0{,}927295$; cạnh dưới, từ $2 - i$ tới $4 - i$, quay được $0{,}218669$.

(b) Phần thực là độ biến thiên của $\ln|z|$. Cạnh phải và cạnh trái nối các đỉnh có cùng độ lớn, nên chúng cho $0$. Cạnh trên đi từ $|4 + i| = \sqrt{17}$ tới $|2 + i| = \sqrt{5}$ và cho $\ln\sqrt{5/17} = -0{,}611888$; cạnh dưới cho $0{,}611888$.

(c) Bốn góc cộng lại được $0{,}489957 + 0{,}218669 - 0{,}927295 + 0{,}218669 = 0$, và các phần thực cộng lại được $0$. Tích phân bằng $0$: đường đi không quấn quanh $0$, và trong miền nó bao thì $1/z$ giải tích, đúng như định lí Cauchy đòi hỏi. Độ dài của đường đi và khoảng cách của nó tới $0$ không đóng vai trò gì, chỉ có việc nó có bao điểm đó hay không.
:::

::: answer exr:ctr-path-parabola
(a) $\int z^2\,\mathrm{d}z = (-2 + 2i)/3$ và $\int\bar{z}\,\mathrm{d}z = 1 + i/3$. (b) $z^2$ cho cùng một giá trị trên mọi đường đi; $\bar{z}$ cho $1$ trên đường đi thẳng và $1 + i$ trên đường đi gấp khúc. (c) $i/3 = 2i \times \tfrac{1}{6}$.
:::

::: solution exr:ctr-path-parabola
(a) Với $z = t + it^2$, $z' = 1 + 2it$. Hàm $z^2$ có nguyên hàm $z^3/3$, nên tích phân bằng $(1 + i)^3/3 = (-2 + 2i)/3$ trên đường đi này cũng như trên mọi đường đi khác. Với liên hợp, $\bar{z} = t - it^2$ và
$$ \bar{z}\,z' = (t - it^2)(1 + 2it) = t + 2t^3 + it^2 , $$
có tích phân từ $0$ tới $1$ là $\tfrac{1}{2} + \tfrac{1}{2} + \tfrac{i}{3} = 1 + i/3$.

(b) Với $z^2$, đường đi thẳng và đường đi gấp khúc cũng cho $(-2 + 2i)/3$. Với $\bar{z}$, ba đường đi cho $1$, $1 + i/3$ và $1 + i$: tích phân phụ thuộc đường đi.

(c) Với $f = \bar{z}$, $u = x$ và $v = -y$, nên @eq:ctr-two-line-integrals cho $\oint\bar{z}\,\mathrm{d}z = \oint(x\,\mathrm{d}x + y\,\mathrm{d}y) + i\oint(x\,\mathrm{d}y - y\,\mathrm{d}x)$. Trong tích phân thứ nhất, $P = x$ và $Q = y$, và định lí Green cho $\iint(0 - 0)\,\mathrm{d}A = 0$. Trong tích phân thứ hai, $P = -y$ và $Q = x$, và nó cho $\iint 2\,\mathrm{d}A = 2A$. Vậy $\oint\bar{z}\,\mathrm{d}z = 2iA$. Parabol $y = x^2$ nằm dưới đường thẳng $y = x$ khi $0 < x < 1$, nên đi ra theo parabol và quay về theo đường thẳng là ngược chiều kim đồng hồ. Vòng này cho $(1 + i/3) - 1 = i/3$, và diện tích giữa hai đường cong là $\int_0^1(x - x^2)\,\mathrm{d}x = \tfrac{1}{6}$, với $2i \times \tfrac{1}{6} = i/3$.
:::

::: answer exr:ctr-cauchy-integrals
(a) $-2\pi i$. (b) $2\pi i$. (c) $\pi i$. (d) $0$.
:::

::: solution exr:ctr-cauchy-integrals
(a) Điểm $i$ nằm trong $|z| = 2$, và $f = z^2$ giải tích, nên @eq:ctr-cauchy-formula cho $2\pi i \times i^2 = -2\pi i = -6{,}283185i$.

(b) $\sin z/z^2$ là $f(z)/(z - 0)^2$ với $f = \sin z$, nên @eq:ctr-derivatives với $n = 1$ cho $2\pi i f'(0) = 2\pi i\cos 0 = 2\pi i$.

(c) $1/(z^2 - 1) = \bigl(1/(z + 1)\bigr)/(z - 1)$. Đường tròn $|z - 1| = 1$ bao $1$ và để $-1$ ở bên ngoài, cách tâm của nó một khoảng $2$, nên $f = 1/(z + 1)$ giải tích trên và bên trong nó, và tích phân bằng $2\pi i f(1) = 2\pi i/2 = \pi i$.

(d) Đường tròn $|z| = 3$ bao cả $1$ lẫn $-1$. Tách $1/(z^2 - 1) = \tfrac{1}{2}\bigl(1/(z - 1) - 1/(z + 1)\bigr)$; mỗi số hạng cho $2\pi i$ nhân với hệ số của nó, nên tích phân bằng $\tfrac{1}{2}(2\pi i - 2\pi i) = 0$.
:::

::: answer exr:ctr-flow-loops
(a) Quanh $|z - 1| = \tfrac{1}{2}$: $im$, không có lưu số và thông lượng bằng $m$. Quanh $|z + 1| = \tfrac{1}{2}$: $\Gamma$, lưu số $\Gamma$ và không có thông lượng. Quanh $|z| = 2$: $\Gamma + im$. (b) Định lí Cauchy.
:::

::: solution exr:ctr-flow-loops
(a) $\Phi' = U + (m/2\pi)/(z - 1) - (i\Gamma/2\pi)/(z + 1)$. Hằng số $U$ có nguyên hàm $Uz$ và cho không quanh mọi đường đi khép kín. Quanh một đường tròn có tâm $1$ để $-1$ ở bên ngoài, số hạng thứ hai cho $(m/2\pi)\,2\pi i = im$ theo @eq:ctr-one-over-z, dời tới tâm $1$, và số hạng thứ ba cho không theo định lí Cauchy. Vậy $\oint\Phi'\,\mathrm{d}z = im$: theo $\oint\Phi'\,\mathrm{d}z = \Gamma + iQ$, lưu số bằng $0$ và thông lượng đi ra khỏi đường tròn bằng $m$, lưu lượng của nguồn. Quanh $|z + 1| = \tfrac{1}{2}$ chỉ số hạng thứ ba được tính: $-(i\Gamma/2\pi)\,2\pi i = \Gamma$, lưu số của xoáy, không có thông lượng. Đường tròn $|z| = 2$ bao cả hai điểm, và tích phân bằng $\Gamma + im$.

(b) Đường tròn $|z| = \tfrac{1}{2}$ luôn cách cả $1$ lẫn $-1$ một khoảng ít nhất $\tfrac{1}{2}$, nên $\Phi'$ giải tích trên và bên trong nó, và định lí Cauchy @eq:ctr-cauchy-theorem cho $\oint\Phi'\,\mathrm{d}z = 0$: không có lưu số và không có thông lượng.
:::

::: answer exr:ctr-mean-potential
(a) \qty{5.00}{V}. (b) $\partial\phi/\partial x = \qty{59.8753}{V/m}$ và $\partial\phi/\partial y = \qty{-39.9758}{V/m}$, nên $\mathbf{E} = (-59{,}8753; 39{,}9758)\,\unit{V/m}$, có độ lớn \qty{71.9938}{V/m}, hợp với trục $x$ một góc $146{,}27^\circ$.
:::

::: solution exr:ctr-mean-potential
(a) Thế là hàm điều hòa, nên theo @eq:ctr-mean-value giá trị của nó tại tâm bằng trung bình của nó trên đường tròn. Tám đầu dò đặt cách đều nhau, và trung bình của chúng là $40{,}00/8 = \qty{5.00}{V}$.

(b) Trên đường tròn bán kính $r$, dạng của $\phi$ là một chuỗi Fourier theo $\theta$ với các hệ số $r^nA_n$ và $r^nB_n$. Trên tám bước bằng nhau, $\sum\cos\theta\cos n\theta$ bằng $4$ khi $n = 1$ và bằng không khi $n = 0$, $2$, $3$, $\ldots$, $6$, và điều tương tự đúng với các hàm sin, nên $(2/8)\sum\phi\cos\theta = rA_1$ và $(2/8)\sum\phi\sin\theta = rB_1$, sai khác các số hạng bậc $r^7$. Các tổng trên các đầu dò là $\sum\phi\cos\theta = \qty{4.790021}{V}$ và $\sum\phi\sin\theta = \qty{-3.198061}{V}$, nên $rA_1 = \qty{1.197505}{V}$ và $rB_1 = \qty{-0.799515}{V}$. Với $r = \qty{0.0200}{m}$, $\partial\phi/\partial x = A_1 = \qty{59.8753}{V/m}$ và $\partial\phi/\partial y = B_1 = \qty{-39.9758}{V/m}$. Trường là $\mathbf{E} = -\nabla\phi = (-59{,}8753; 39{,}9758)\,\unit{V/m}$, có độ lớn \qty{71.9938}{V/m}, hướng theo góc $146{,}27^\circ$ tính từ trục $x$, lên trên và sang trái. Các số đọc được làm tròn tới \qty{0.01}{V}; các con số gợi ý một trường $(-60, 40)\,\unit{V/m}$.
:::

::: hint exr:ctr-liouville
Ở (a), áp dụng @eq:ctr-cauchy-estimate với $n = 2$ trên một đường tròn bán kính $r$ quanh một điểm $z_0$ bất kì, nơi $|f| \le A(|z_0| + r) + B$, và cho $r$ tăng. Ở (b), $\cos(iy) = (e^{-y} + e^{y})/2$.
:::

::: answer exr:ctr-liouville
(a) $f'' = 0$ ở mọi nơi, nên $f$ tuyến tính. (b) $y = \pm 2{,}993223$.
:::

::: solution exr:ctr-liouville
(a) Cố định $z_0$. Trên đường tròn bán kính $r$ quanh nó, $|z| \le |z_0| + r$, nên $|f| \le M = A(|z_0| + r) + B$. Theo @eq:ctr-cauchy-estimate với $n = 2$,
$$ |f''(z_0)| \le \frac{2\bigl(A(|z_0| + r) + B\bigr)}{r^2} , $$
dần tới không khi $r$ tăng, vì tử số tăng như $r$ còn mẫu số tăng như $r^2$. Vậy $f''(z_0) = 0$ với mọi $z_0$. Khi đó $f'$ là một hằng số $c_1$, và $f - c_1 z$ có đạo hàm bằng không ở mọi nơi, nên nó là một hằng số $c_0$.

(b) $\cos(iy) = (e^{i \cdot iy} + e^{-i \cdot iy})/2 = (e^{-y} + e^{y})/2 = \cosh y$, thực và dương, nên $|\cos(iy)| = \cosh y$. Nó bằng $10$ khi $y = \pm\operatorname{arccosh} 10 = \pm\ln(10 + \sqrt{99}) = \pm 2{,}993223$. Hàm cosin giải tích trên toàn mặt phẳng và không phải hằng số, nên theo định lí Liouville nó không thể bị chặn: phải có những điểm nơi $|\cos z|$ vượt quá $10$, hay bất kì số nào khác. Trên trục thực nó không bao giờ vượt quá $1$, nên các giá trị lớn nằm ngoài trục.
:::

::: answer exr:ctr-residue-practice
(a) $-1$ tại $1$ và $2$ tại $2$. (b) $\tfrac{1}{2}$. (c) $-(1 + i)/(4\sqrt{2}) = -0{,}176777 - 0{,}176777i$. (d) $1$.
:::

::: solution exr:ctr-residue-practice
(a) Cả hai cực điểm đều đơn. Tại $1$: $\lim(z - 1)f = 1/(1 - 2) = -1$. Tại $2$: $\lim(z - 2)f = 2/(2 - 1) = 2$.

(b) $e^z/z^3 = (1 + z + z^2/2 + \cdots)/z^3 = 1/z^3 + 1/z^2 + \tfrac{1}{2}z^{-1} + \cdots$, nên thặng dư bằng $\tfrac{1}{2}$. Quy tắc @eq:ctr-residue-order với $p = 3$ cho cùng kết quả: $\tfrac{1}{2}\,(e^z)''$ tại $0$.

(c) Với $g = 1$ và $h = z^4 + 1$, $h' = 4z^3$, và thặng dư là $1/(4z_0^3) = \tfrac{1}{4}e^{-3i\pi/4} = \tfrac{1}{4}\bigl(-\tfrac{1}{\sqrt{2}} - \tfrac{i}{\sqrt{2}}\bigr) = -0{,}176777 - 0{,}176777i$.

(d) $\cot z = g/h$ với $g = \cos z$, $h = \sin z$, $g(0) = 1$, $h(0) = 0$ và $h'(0) = \cos 0 = 1$. Cực điểm là đơn, với thặng dư $1/1 = 1$.
:::

::: answer exr:ctr-arc-estimate
Cận là $\pi R/(R^2 - 1)^2 \approx 0{,}003$ ($0{,}0032054$). Phần của cung là $0{,}000659$, khoảng một phần năm của cận.
:::

::: solution exr:ctr-arc-estimate
Trên cung $|1 + z^2| \ge R^2 - 1 = 99$, nên $|1/(1 + z^2)^2| \le 1/99^2 \approx 1/10^4$, và cung có độ dài $\pi R \approx 31$. Phần của cung nhiều nhất vào khoảng $31/10^4 \approx 0{,}003$; với máy tính, $\pi \times 10/99^2 = 0{,}0032054$. Tích phân dọc đoạn thẳng là $\tfrac{1}{2}\bigl(\arctan x + x/(1 + x^2)\bigr)$ từ $-10$ tới $10$, tức là $\arctan 10 + 10/101 = 1{,}471128 + 0{,}099010 = 1{,}570138$. Cả vòng cho $\pi/2 = 1{,}570796$, nên cung cho $1{,}570796 - 1{,}570138 = 0{,}000659$, khoảng một phần năm của cận. Cận lấy giá trị nhỏ nhất của $|1 + z^2|$, chỉ đạt được tại đỉnh của cung, như thể nó đúng ở mọi nơi trên cung.
:::

::: answer exr:ctr-quartic
(a) $e^{i\pi/4}$, $e^{3i\pi/4}$, $e^{5i\pi/4}$, $e^{7i\pi/4}$; hai cực điểm đầu nằm trong nửa mặt phẳng trên. (b) $\pi/\sqrt{2} = 2{,}221441$. (c) $3\pi/80 = 0{,}117810$.
:::

::: solution exr:ctr-quartic
(a) $z^4 = -1 = e^{i\pi}$ có bốn nghiệm $e^{i(\pi + 2\pi k)/4}$, $k = 0$, $1$, $2$, $3$: các điểm $(\pm 1 \pm i)/\sqrt{2}$. Các nghiệm $e^{i\pi/4} = (1 + i)/\sqrt{2}$ và $e^{3i\pi/4} = (-1 + i)/\sqrt{2}$ nằm trong nửa mặt phẳng trên.

(b) Mỗi cực điểm là đơn, với thặng dư $1/(4z_k^3) = z_k/(4z_k^4) = -z_k/4$, vì $z_k^4 = -1$. Hai thặng dư phía trên cộng lại được $-\bigl((1 + i) + (-1 + i)\bigr)/(4\sqrt{2}) = -2i/(4\sqrt{2}) = -i/(2\sqrt{2})$. Bậc của mẫu số là 4, lớn hơn mức cần thiết hai đơn vị, nên @eq:ctr-rational cho
$$ \int_{-\infty}^{\infty}\frac{\mathrm{d}x}{1 + x^4} = 2\pi i\Bigl(-\frac{i}{2\sqrt{2}}\Bigr) = \frac{\pi}{\sqrt{2}} = 2.221441 . $$

(c) Trên cung $|1 + z^4| \ge R^4 - 1 = 80$, và độ dài là $3\pi$, nên phần của cung nhiều nhất là $3\pi/80 = 0{,}117810$.
:::

::: answer exr:ctr-read-poles
(a) Tại $1$ và tại $-1$. (b) Cực điểm tại $1$ là đơn, với $|a_{-1}| = 0{,}25$; cực điểm tại $-1$ là kép, với $|a_{-2}| = 0{,}5$. (c) Các thặng dư là $\tfrac{1}{4}$ tại $1$ và $-\tfrac{1}{4}$ tại $-1$. (d) $\pi i/2 = 1{,}570796i$ quanh $|z - 1| = 1$, và $0$ quanh $|z| = 3$.
:::

::: solution exr:ctr-read-poles
(a) Các đường mức khép kín quanh hai điểm của trục thực, tại $1$ và tại $-1$, nơi $|f|$ tăng không giới hạn.

(b) Trong hình (b), đồ thị tính từ cực điểm bên phải là một đường thẳng có hệ số góc $-1$ tại $s$ nhỏ: khi $s$ giảm đi 10 lần, $|f|$ tăng lên 10 lần. Vậy cực điểm tại $1$ là đơn. Tại $s = 0{,}01$ đồ thị cho $|f| = 25$, nên $|a_{-1}| = 25 \times 0{,}01 = 0{,}25$. Đồ thị tính từ cực điểm bên trái có hệ số góc $-2$, tăng 100 lần khi $s$ giảm 10 lần: một cực điểm kép. Tại $s = 0{,}01$ nó cho $|f| = 5000$, nên $|a_{-2}| = 5000 \times 0{,}01^2 = 0{,}5$.

(c) Gần $1$, $f = 1/\bigl((z - 1)(z + 1)^2\bigr) \approx (1/4)/(z - 1)$: một cực điểm đơn với $a_{-1} = \tfrac{1}{4}$. Gần $-1$, $f \approx (-1/2)/(z + 1)^2$: một cực điểm kép với $|a_{-2}| = \tfrac{1}{2}$. Cả hai đều khớp. Thặng dư tại $1$ là $\tfrac{1}{4}$. Tại $-1$, theo @eq:ctr-residue-order với $p = 2$, nó là đạo hàm của $(z + 1)^2 f = 1/(z - 1)$ tại $-1$: $-1/(z - 1)^2 = -1/4$.

(d) Đường tròn $|z - 1| = 1$ chỉ bao $1$, vì $-1$ cách tâm của nó một khoảng $2$: tích phân bằng $2\pi i \times \tfrac{1}{4} = \pi i/2 = 1{,}570796i$. Đường tròn $|z| = 3$ bao cả hai cực điểm, và tích phân bằng $2\pi i(\tfrac{1}{4} - \tfrac{1}{4}) = 0$. Điều này khớp với chuỗi Laurent bên ngoài: ở xa $f \approx 1/z^3$, không có số hạng $1/z$.
:::

::: hint exr:ctr-shifted-lorentz
Lấy tích phân $e^{ikz}/\bigl((z - b)^2 + a^2\bigr)$ dọc trục thực và khép đường đi trong nửa mặt phẳng trên, như với @eq:ctr-cos-integral. Cực điểm bên trong là $b + ia$. Phần thực và phần ảo của kết quả là hai tích phân cần tìm.
:::

::: answer exr:ctr-shifted-lorentz
(b) $-1{,}585913$ và $3{,}465282$. (c) Hàm cosin âm gần tâm $x = 2$ của vạch, nơi tập trung phần lớn trọng số của vạch.
:::

::: solution exr:ctr-shifted-lorentz
(a) Hàm $e^{ikz}/\bigl((z - b)^2 + a^2\bigr)$ có các cực điểm đơn tại $b \pm ia$. Với $k > 0$, $|e^{ikz}| \le 1$ trong nửa mặt phẳng trên, và trên cung $|(z - b)^2 + a^2| \ge (R - |b|)^2 - a^2$, nên phần của cung nhiều nhất là $\pi R/\bigl((R - |b|)^2 - a^2\bigr)$, dần tới không. Cực điểm bên trong là $b + ia$, tại đó $h' = 2(z - b) = 2ia$, và thặng dư là $e^{ik(b + ia)}/(2ia) = e^{-ka}e^{ikb}/(2ia)$. Vậy
$$ \int_{-\infty}^{\infty}\frac{e^{ikx}}{(x - b)^2 + a^2}\,\mathrm{d}x = 2\pi i\,\frac{e^{-ka}e^{ikb}}{2ia} = \frac{\pi}{a}\,e^{-ka}(\cos kb + i\sin kb) . $$
Với $e^{ikx} = \cos kx + i\sin kx$ và một dạng vạch thực, phần thực là tích phân với $\cos kx$ và phần ảo là tích phân với $\sin kx$. Khi $b = 0$, tích phân thứ nhất là @eq:ctr-cos-integral, và tích phân thứ hai bằng không, đúng như phải thế với một hàm dưới dấu tích phân lẻ.

(b) $\pi/a = 6{,}283185$, $e^{-ka} = e^{-0{,}5} = 0{,}606531$, $\cos 2 = -0{,}416147$ và $\sin 2 = 0{,}909297$. Các tích phân bằng $6{,}283185 \times 0{,}606531 \times (-0{,}416147) = -1{,}585913$ và $6{,}283185 \times 0{,}606531 \times 0{,}909297 = 3{,}465282$. Một tổng số của tích phân thứ nhất từ $-4000$ tới $4000$ cho $-1{,}585913$.

(c) Vạch có phần lớn trọng số trong phạm vi vài nửa bề rộng quanh $x = b = 2$, và ở đó $\cos x$ âm, từ $\cos 1{,}5 = 0{,}0707$ tại mép tới $\cos 2 = -0{,}4161$ tại tâm và $\cos 2{,}5 = -0{,}8011$. Tích phân lấy trọng số hàm cosin theo vạch, nên nó âm.
:::
