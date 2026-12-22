---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/02-contour/solutions.md
source_hash: "ab74bf4b"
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

::: answer chk:ctr-response
1. Với $\gamma = \qty{3}{s^{-1}}$, $\omega_\mathrm{d} = \sqrt{25 - 9} = 4$, và các cực điểm là $\pm 4 + 3i$ tính bằng $\unit{s^{-1}}$. Với $\gamma = \qty{13}{s^{-1}}$ chúng là $i(13 \pm \sqrt{169 - 25}) = i(13 \pm 12)$, tức $i$ và $25i$ tính bằng $\unit{s^{-1}}$. Cả bốn đều ở nửa mặt phẳng trên.
2. Không. Một đáp ứng nhân quả giải tích trong nửa mặt phẳng dưới, và $2 - 0{,}1i$ nằm ở đó. Với quy ước $e^{-i\omega t}$ thì có thể.
3. Với $t < 0$, tại $\omega = u - iv$ với $v > 0$, $|e^{i\omega t}| = e^{vt} \le 1$, và $|\chi|$ giảm như $1/R^2$ trên nửa đường tròn bán kính $R$, nên phần của nó không quá $\pi R$ nhân với một đại lượng cỡ $1/R^2$, tiến về không. Với $t > 0$, $|e^{i\omega t}| = e^{vt}$ tăng không giới hạn trong nửa mặt phẳng dưới, và phần của nửa đường tròn không tiến về không.
4. Dao động tử có các cực điểm ở xa hơn có tốc độ tắt dần gấp đôi, nên dao động của nó tắt nhanh gấp đôi. Các cực điểm của nó cũng gần trục ảo hơn, vì $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, nên nó dao động chậm hơn một chút.
:::

::: answer chk:ctr-kramers-kronig
1. $[\ln|x - 1|]_0^3 = \ln 2 - \ln 1 = \ln 2 = 0{,}693147$: các phần từ $0$ tới $1 - \varepsilon$ và từ $1 + \varepsilon$ tới $2$ triệt tiêu nhau, và còn lại $\int_2^3$.
2. Lớn hơn 1, vì trọng số $1/(\omega_1^2 - \omega^2)$ của một vạch tại $\omega_1$ cao hơn $\omega$ là dương. Nó tăng về phía lam, vì trọng số tăng khi $\omega$ tiến gần $\omega_1$.
3. Tại $\omega = \omega_0$, $\chi' = 0$ và $\chi'' = 2\gamma\omega_0/(m \cdot 4\gamma^2\omega_0^2) = 1/(2m\gamma\omega_0) = \qty{0.5}{m/N}$. Khi đó $\bar P = (\omega_0/2)\,\chi''|\tilde F|^2 = 2{,}5 \times 0{,}5 \times 0{,}01\ \unit{W} = \qty{0.0125}{W}$.
4. Giá trị đỉnh $1/(2m\gamma\omega_0)$ giảm một nửa, và vạch rộng gấp đôi. Ở xa vạch $\chi'$ không đổi: theo @eq:ctr-narrow-line nó chỉ phụ thuộc vào cường độ $S$.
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
Trên cung $|1 + z^2| \ge R^2 - 1 = 99$, nên $|1/(1 + z^2)^2| \le 1/99^2 \approx 1/10^4$, và cung có độ dài $\pi R \approx 31$. Phần của cung nhiều nhất vào khoảng $31/10^4 \approx 0{,}003$; với máy tính, $\pi \times 10/99^2 = 0{,}0032054$. Tích phân dọc đoạn thẳng là $\tfrac{1}{2}\bigl(\arctan x + x/(1 + x^2)\bigr)$ từ $-10$ tới $10$, tức là $\arctan 10 + 10/101 = 1{,}4711277 + 0{,}0990099 = 1{,}5701376$. Cả vòng cho $\pi/2 = 1{,}5707963$, nên cung cho $1{,}5707963 - 1{,}5701376 = 0{,}0006587$, khoảng một phần năm của cận. Cận lấy giá trị nhỏ nhất của $|1 + z^2|$, chỉ đạt được tại đỉnh của cung, như thể nó đúng ở mọi nơi trên cung.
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

(b) $\pi/a = 6{,}283185$, $e^{-ka} = e^{-0{,}5} = 0{,}606531$, $\cos 2 = -0{,}416147$ và $\sin 2 = 0{,}909297$. Các tích phân bằng $(\pi/a)\,e^{-ka}\cos 2 = -1{,}585913$ và $(\pi/a)\,e^{-ka}\sin 2 = 3{,}465282$. Một tổng số của tích phân thứ nhất từ $-4000$ tới $4000$ cho $-1{,}585913$.

(c) Vạch có phần lớn trọng số trong phạm vi vài nửa bề rộng quanh $x = b = 2$, và ở đó $\cos x$ âm, từ $\cos 1{,}5 = 0{,}0707$ tại mép tới $\cos 2 = -0{,}4161$ tại tâm và $\cos 2{,}5 = -0{,}8011$. Tích phân lấy trọng số hàm cosin theo vạch, nên nó âm.
:::

::: answer exr:ctr-bell-poles
(a) Gần $\pm\qty{2764.60}{s^{-1}} + \qty{0.346574}{s^{-1}}\,i$; khoảng cách tới trục thực bằng $1{,}254 \times 10^{-4}$ lần khoảng cách tới $0$. (b) Khoảng \qty{0.110}{Hz}.
:::

::: solution exr:ctr-bell-poles
(a) Hiểu một nửa là một nửa của biên độ, giảm như $e^{-\gamma t}$ theo @eq:ctr-kick-response. Khi đó $e^{-\gamma \times 2{,}0\,\mathrm{s}} = \tfrac{1}{2}$ cho $\gamma = \ln 2/\qty{2.0}{s} = \qty{0.346574}{s^{-1}}$. Tần số góc là $\omega_0 = 2\pi \times \qty{440}{Hz} = \qty{2764.6015}{s^{-1}}$, và $\omega_\mathrm{d}$ khác nó khoảng $\gamma^2/(2\omega_0) = \qty{2.2e-5}{s^{-1}}$. Theo @eq:ctr-oscillator-poles các cực điểm ở $\pm\qty{2764.60}{s^{-1}} + \qty{0.346574}{s^{-1}}\,i$, và $\gamma/\omega_0 = 1{,}254 \times 10^{-4}$: các cực điểm nằm gần như trên trục thực.

(b) Gần $\omega_0$, viết $\omega_0^2 - \omega^2 = (\omega_0 + \omega)(\omega_0 - \omega) \approx 2\omega_0(\omega_0 - \omega)$ và $4\gamma^2\omega^2 \approx 4\gamma^2\omega_0^2$ trong @eq:ctr-oscillator-parts. Khi đó $D \approx 4\omega_0^2\bigl((\omega - \omega_0)^2 + \gamma^2\bigr)$ và
$$ \chi'' \approx \frac{\gamma}{2m\omega_0\bigl((\omega - \omega_0)^2 + \gamma^2\bigr)} , $$
bằng một nửa giá trị đỉnh tại $|\omega - \omega_0| = \gamma$. Bề rộng là $2\gamma = \qty{0.693}{s^{-1}}$ theo tần số góc, hay $2\gamma/(2\pi) = \qty{0.110}{Hz}$. Bề rộng của đỉnh bằng hai lần khoảng cách từ các cực điểm tới trục thực: một âm kéo dài lâu ứng với một đỉnh nhọn.
:::

::: answer exr:ctr-overdamped-kick
(a) $i$ và $25i$, tính bằng \unit{s^{-1}}. (b) $x = \qty{0.0083333}{m}\,\bigl(e^{-t/\mathrm{s}} - e^{-25t/\mathrm{s}}\bigr)$ với $t > 0$, và $0$ trước đó. (c) Tại $t_1 = \qty{0.134120}{s}$, với $x(t_1) = \qty{0.0069959}{m} \approx \qty{7.00}{mm}$.
:::

::: solution exr:ctr-overdamped-kick
(a) Với $\omega_0^2 = k/m = \qty{25}{s^{-2}}$, mẫu số của @eq:ctr-oscillator-response là $m(25 - \omega^2 + 26i\omega)$, với $\omega$ tính bằng \unit{s^{-1}}. Vì $(\omega - i)(\omega - 25i) = \omega^2 - 26i\omega - 25$, nó bằng $-m(\omega - i)(\omega - 25i)$, và các cực điểm là $i$ và $25i$: cả hai trên trục ảo, trong nửa mặt phẳng trên. Công thức $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$ ở đây cho số ảo, $\sqrt{25 - 169} = 12i$, và $\pm\omega_\mathrm{d} + i\gamma$ cho cùng hai điểm.

(b) Với $t < 0$ đường đi khép phía dưới, không bao cực điểm nào, như trong @sec:ctr-response, và $G = 0$. Với $t > 0$ nó khép phía trên, bao cả hai cực điểm. Các thặng dư của $\chi e^{i\omega t}$ là
$$ \operatorname{Res}_{i} = \frac{-e^{-t}}{m(i - 25i)} = \frac{e^{-t}}{24im} , \qquad \operatorname{Res}_{25i} = \frac{-e^{-25t}}{m(25i - i)} = -\frac{e^{-25t}}{24im} , $$
nên $G = (2\pi i/2\pi)\bigl(e^{-t} - e^{-25t}\bigr)/(24im) = \bigl(e^{-t} - e^{-25t}\bigr)/(24m)$, với $t$ tính bằng giây. Với $J = \qty{0.10}{N s}$ và $m = \qty{0.50}{kg}$, $J/(24m) = \qty{0.0083333}{m}$, nên $x = \qty{0.0083333}{m}\,\bigl(e^{-t} - e^{-25t}\bigr)$. *Kiểm tra:* $\dot x(0) = \qty{0.0083333}{m} \times (-1 + 25)\,\unit{s^{-1}} = \qty{0.200000}{m/s} = J/m$.

(c) $\dot x = 0$ khi $e^{-t} = 25e^{-25t}$, tức $e^{24t} = 25$ và $t_1 = \ln 25/24 = \qty{0.134120}{s}$. Tại đó $e^{-t_1} = 0{,}874485$ và $e^{-25t_1} = 0{,}034979$, hiệu của chúng là $0{,}839506$, nên $x(t_1) = \qty{0.0083333}{m} \times 0{,}839506 = \qty{0.0069959}{m} \approx \qty{7.00}{mm}$. Từ đó vật trườn trở lại mà không dao động. Vật tắt dần yếu của @ex:ctr-kick đi được \qty{3.549}{cm} trong \qty{0.299}{s}; dầu giữ vật này ở một phần năm quãng đường đó, và nó đạt $x$ lớn nhất sớm hơn.
:::

::: answer exr:ctr-debye
(a) Tại $\omega = i/\tau$, trong nửa mặt phẳng trên. (b) $G = (\chi_0/\tau)\,e^{-t/\tau}$ với $t > 0$ và $0$ với $t < 0$; bổ đề Jordan loại bỏ nửa đường tròn. (c) $\chi' = \chi_0/(1 + \omega^2\tau^2)$ và $\chi'' = \chi_0\omega\tau/(1 + \omega^2\tau^2)$; hệ thức cho $\chi'(0) = \chi_0$.
:::

::: solution exr:ctr-debye
(a) $1 + i\omega\tau = 0$ tại $\omega = -1/(i\tau) = i/\tau$, một cực điểm đơn trên nửa dương của trục ảo (@fig:ctr-exr-debye). Không có cực điểm nào trong nửa mặt phẳng dưới, và $\chi$ tiến về không khi $|\omega|$ tăng, nên lập luận của @sec:ctr-response cho $G = 0$ với $t < 0$: đáp ứng là nhân quả.

(b) Viết $\chi = \chi_0/\bigl(i\tau(\omega - i/\tau)\bigr)$. Với $t > 0$ khép đường đi phía trên. Thặng dư của $\chi e^{i\omega t}$ tại $i/\tau$ là $\chi_0 e^{-t/\tau}/(i\tau)$, nên $G = (2\pi i/2\pi)\,\chi_0 e^{-t/\tau}/(i\tau) = (\chi_0/\tau)\,e^{-t/\tau}$. Với $t < 0$ khép đường đi phía dưới, không bao cực điểm nào, và $G = 0$. Trên nửa đường tròn bán kính $R$, $|\chi|$ chỉ giảm như $\chi_0/(R\tau)$, và độ dài $\pi R$ nhân với nó không tiến về không, nên cận dùng cho dao động tử không áp dụng được. Thừa số $e^{i\omega t}$ cứu vãn: theo @eq:ctr-jordan, với $k = |t|$, phần của nửa đường tròn không quá $\pi M_R/|t|$, với $M_R \approx \chi_0/(R\tau)$, và tiến về không với mỗi $t \ne 0$. Độ phân cực đáp lại một cú hích bằng một bước nhảy, rồi hồi phục với hằng số thời gian $\tau$.

(c) $\chi = \chi_0(1 - i\omega\tau)/(1 + \omega^2\tau^2)$, và với $\chi = \chi' - i\chi''$,
$$ \chi' = \frac{\chi_0}{1 + \omega^2\tau^2} , \qquad \chi'' = \frac{\chi_0\,\omega\tau}{1 + \omega^2\tau^2} . $$
Tại $\omega = 0$ hàm dưới dấu tích phân của @eq:ctr-kk-even không có cực điểm trên đường đi, và
$$ \frac{2}{\pi}\int_0^\infty\frac{\omega'\chi''}{\omega'^2}\,\mathrm{d}\omega' = \frac{2\chi_0}{\pi}\int_0^\infty\frac{\tau\,\mathrm{d}\omega'}{1 + \omega'^2\tau^2} = \frac{2\chi_0}{\pi}\cdot\frac{\pi}{2} = \chi_0 = \chi'(0) . $$
:::

::: answer exr:ctr-acausal
(a) $\pm\omega_\mathrm{d} - i\gamma$, trong nửa mặt phẳng dưới. (b) $\tilde G = 0$ với $t > 0$, và $\tilde G = -e^{\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ với $t < 0$. (c) $\tilde G(t) = G(-t)$: vật chuyển động trước cú hích và dừng lại khi nhận nó. $\tilde\chi(\omega) = \chi(-\omega)$ là đáp ứng đúng cho các lực viết dưới dạng $e^{-i\omega t}$.
:::

::: solution exr:ctr-acausal
(a) $\omega_0^2 - \omega^2 - 2i\gamma\omega = 0$ cho $\omega^2 + 2i\gamma\omega - \omega_0^2 = 0$, nên $\omega = -i\gamma \pm \sqrt{\omega_0^2 - \gamma^2} = \pm\omega_\mathrm{d} - i\gamma$. Viết $\tilde\omega_\pm = \pm\omega_\mathrm{d} - i\gamma$; mẫu số là $-m(\omega - \tilde\omega_+)(\omega - \tilde\omega_-)$.

(b) Với $t > 0$, $e^{i\omega t}$ nhỏ trong nửa mặt phẳng trên; đường đi khép ở đó, không bao cực điểm nào, và $\tilde G = 0$. Với $t < 0$ nó khép phía dưới, theo chiều kim đồng hồ, bao cả hai cực điểm, và nhận $-2\pi i$ nhân với tổng các thặng dư. Với $\tilde\omega_+ - \tilde\omega_- = 2\omega_\mathrm{d}$ các thặng dư của $\tilde\chi e^{i\omega t}$ là $-e^{i\tilde\omega_+ t}/(2m\omega_\mathrm{d})$ và $e^{i\tilde\omega_- t}/(2m\omega_\mathrm{d})$, có tổng là
$$ \frac{e^{\gamma t}\bigl(e^{-i\omega_\mathrm{d}t} - e^{i\omega_\mathrm{d}t}\bigr)}{2m\omega_\mathrm{d}} = \frac{-i\,e^{\gamma t}\sin\omega_\mathrm{d}t}{m\omega_\mathrm{d}} . $$
Khi đó $\tilde G = (-2\pi i/2\pi)(-i)\,e^{\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d}) = -e^{\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ với $t < 0$.

(c) Theo @eq:ctr-kick-response, $G(-t) = e^{\gamma t}\sin(-\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ với $t < 0$, chính là $\tilde G(t)$. Vật của sinh viên dao động với biên độ tăng dần trước cú hích và dừng hẳn khi nhận nó: đáp ứng với cú hích chạy ngược thời gian. Các cực điểm trong nửa mặt phẳng dưới là dấu hiệu của điều đó. Đổi $\omega$ thành $-\omega$ trong @eq:ctr-oscillator-response cho $\chi(-\omega) = \tilde\chi(\omega)$, nên $\tilde\chi$ là đáp ứng với một lực $\tilde F e^{-i\omega t}$. Các sách viết sóng dưới dạng $e^{-i\omega t}$, như phần lớn vật lí, dùng $\tilde\chi$; với họ một đáp ứng nhân quả có các cực điểm trong nửa mặt phẳng dưới và giải tích trong nửa mặt phẳng trên.
:::

::: answer exr:ctr-glass-lines
(a) Xem lời giải. (b) $n = 1{,}527001$, $1{,}511165$ và $1{,}507023$. (c) Vạch tử ngoại: $94{,}5\,\%$ độ biến thiên của $n^2$ đến từ nó và $5{,}5\,\%$ từ vạch hồng ngoại.
:::

::: solution exr:ctr-glass-lines
(a) Với $\omega = 2\pi c/\lambda$, $\omega_j^2 - \omega^2 = (2\pi c)^2(\lambda^2 - \lambda_j^2)/(\lambda_j^2\lambda^2)$, và $2S_j/\pi = b_j\omega_j^2 = b_j(2\pi c)^2/\lambda_j^2$. Khi đó @eq:ctr-narrow-line cho
$$ \chi'_j = \frac{b_j(2\pi c)^2}{\lambda_j^2}\cdot\frac{\lambda_j^2\lambda^2}{(2\pi c)^2(\lambda^2 - \lambda_j^2)} = \frac{b_j\lambda^2}{\lambda^2 - \lambda_j^2} . $$

(b) Với $\lambda$ tính bằng \unit{\mu m}, $n^2 = 1 + 1{,}25\lambda^2/(\lambda^2 - 0{,}01) + \lambda^2/(\lambda^2 - 100)$:

| $\lambda$ (\unit{\mu m}) | số hạng tử ngoại | số hạng hồng ngoại | $n^2$ | $n$ |
| --- | --- | --- | --- | --- |
| 0,400 | 1,3333333 | -0,0016026 | 2,3317308 | 1,527001 |
| 0,589 | 1,2871007 | -0,0034813 | 2,2836194 | 1,511165 |
| 0,700 | 1,2760417 | -0,0049241 | 2,2711175 | 1,507023 |

(c) Từ \qty{0.700}{\mu m} tới \qty{0.400}{\mu m}, $n^2$ tăng $0{,}06061$: số hạng tử ngoại tăng $0{,}05729$, tức $94{,}5\,\%$, và số hạng hồng ngoại tăng $0{,}00332$, tức $5{,}5\,\%$. Cả hai vạch đều làm chiết suất ở vùng lam lớn hơn: vạch tử ngoại vì vùng lam gần nó hơn từ phía dưới, và vạch hồng ngoại vì vùng đỏ gần nó hơn từ phía trên, nơi nó làm giảm $\chi'$. Chiết suất tăng $0{,}019978$, phần lớn do vạch trong tử ngoại, như bức tranh vạch hẹp của @sec:ctr-kramers-kronig cho biết. Một công thức dạng này, với $b_j$ và $\lambda_j$ được khớp, là cách các nhà sản xuất thủy tinh cho chiết suất của nó.
:::

::: answer exr:ctr-xray-index
(a) $N_\mathrm{e} = \qty{3.3328e29}{m^{-3}}$ và $\hbar\omega_\mathrm{p} = \qty{21.437}{eV}$. (b) $1 - n = 2{,}2977 \times 10^{-6}$. (c) $\theta_\mathrm{c} = \qty{2.1437}{mrad}$.
:::

::: solution exr:ctr-xray-index
(a) Số phân tử là $N_\mathrm{mol} = (\qty{997}{kg/m^3}/\qty{0.018015}{kg/mol}) \times \qty{6.02214076e23}{mol^{-1}} = \qty{3.3328e28}{m^{-3}}$, và $N_\mathrm{e} = 10N_\mathrm{mol} = \qty{3.3328e29}{m^{-3}}$. Khi đó
$$ \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0 m_\mathrm{e}} = \frac{3.3328 \times 10^{29} \times (1.602177 \times 10^{-19})^2}{8.854188 \times 10^{-12} \times 9.109384 \times 10^{-31}}\ \unit{s^{-2}} = \qty{1.0607e33}{s^{-2}} , $$
nên $\omega_\mathrm{p} = \qty{3.2568e16}{s^{-1}}$ và $\hbar\omega_\mathrm{p} = \qty{3.4346e-18}{J} = \qty{21.437}{eV}$.

(b) Với \qty{10}{keV}, $\omega = E/\hbar = \qty{1.5193e19}{s^{-1}}$, và
$$ 1 - n = \frac{\omega_\mathrm{p}^2}{2\omega^2} = \frac{(\hbar\omega_\mathrm{p})^2}{2E^2} = \frac{21.437^2}{2 \times 10\,000^2} = 2.2977 \times 10^{-6} . $$
Chiết suất nhỏ hơn 1, như quy tắc tổng đòi hỏi ở xa phía trên mọi vạch, và nó khác 1 hai phần triệu.

(c) Với $\delta = 1 - n$, $\cos\theta_\mathrm{c} = 1 - \delta$ và $\cos\theta \approx 1 - \theta^2/2$ với góc nhỏ, nên $\theta_\mathrm{c} = \sqrt{2\delta} = \sqrt{4{,}5955 \times 10^{-6}} = \qty{2.1437e-3}{rad}$. Trong mô hình này $\theta_\mathrm{c} = \hbar\omega_\mathrm{p}/E$ một cách chính xác. Gương tia X làm việc ở những góc sượt như vậy, gần \qty{0.1}{°}.
:::

::: answer exr:ctr-lab-prism
(a) $D = 24{,}30404^\circ$ với ánh sáng tím và $23{,}14236^\circ$ với ánh sáng đỏ, cách nhau $1{,}16168^\circ$. (b) $24{,}89277^\circ$ và $23{,}27262^\circ$, cách nhau $1{,}62015^\circ$. (c) $0{,}717$.
:::

::: solution exr:ctr-lab-prism
(a) Bài thực hành cho $n = 1{,}3422$ tại \qty{0.400}{\mu m} và $n = 1{,}3271$ tại \qty{0.700}{\mu m}. Với ánh sáng tím, $\arcsin(1{,}3422 \times 0{,}5) = \arcsin 0{,}6711 = 42{,}15202^\circ$, nên $D = 84{,}30404^\circ - 60^\circ = 24{,}30404^\circ$. Với ánh sáng đỏ, $\arcsin 0{,}66355 = 41{,}57118^\circ$ và $D = 23{,}14236^\circ$. Các màu rời lăng kính cách nhau $1{,}16168^\circ$.

(b) Bảng cho $1{,}3498$ và $1{,}3288$. Khi đó $\arcsin 0{,}6749 = 42{,}44639^\circ$ và $D = 24{,}89277^\circ$; $\arcsin 0{,}6644 = 41{,}63631^\circ$ và $D = 23{,}27262^\circ$. Các màu rời lăng kính cách nhau $1{,}62015^\circ$.

(c) $1{,}16168/1{,}62015 = 0{,}717$. Các chiết suất tính từ sự hấp thụ sai lệch không quá $0{,}6\,\%$ so với bảng, nhưng độ xòe của các màu, phụ thuộc vào hiệu của chúng, sai $28\,\%$. Như bài thực hành đã thấy, hiệu của $n$ giữa tím và đỏ là $0{,}0151$ so với giá trị đo $0{,}0210$: sự hấp thụ ở tử ngoại xa trong bảng, thứ đặt độ dốc của $n$ trong vùng khả kiến, quá yếu hoặc nằm quá xa.
:::

::: hint exr:ctr-sum-rule-residues
Vì $\omega\chi''$ chẵn, tích phân từ $0$ tới $\infty$ bằng một nửa tích phân trên toàn trục. Viết $D = d(\omega)\,\bar d(\omega)$ với $d = \omega_0^2 - \omega^2 + 2i\gamma\omega$ và $\bar d = \omega_0^2 - \omega^2 - 2i\gamma\omega$, và khép trong nửa mặt phẳng trên, nơi chỉ có các nghiệm của $d$. Tại một nghiệm của $d$, $\omega_0^2 - \omega^2 = -2i\gamma\omega$.
:::

::: answer exr:ctr-sum-rule-residues
$\int_0^\infty\omega\chi''\,\mathrm{d}\omega = \pi/(2m)$, và $\chi \to -1/(m\omega^2)$ khi $|\omega|$ tăng.
:::

::: solution exr:ctr-sum-rule-residues
Theo @eq:ctr-oscillator-parts, $\omega\chi'' = 2\gamma\omega^2/(mD)$. Nó chẵn theo $\omega$, nên $\int_0^\infty = \tfrac{1}{2}\int_{-\infty}^\infty$. Như các đa thức theo $\omega$, $D = d\,\bar d$ với $d = \omega_0^2 - \omega^2 + 2i\gamma\omega = -(\omega - \omega_+)(\omega - \omega_-)$ và $\bar d = \omega_0^2 - \omega^2 - 2i\gamma\omega$. Các nghiệm của $d$ là $\omega_\pm = \pm\omega_\mathrm{d} + i\gamma$, trong nửa mặt phẳng trên, và các nghiệm của $\bar d$ là $\pm\omega_\mathrm{d} - i\gamma$, trong nửa mặt phẳng dưới. Hàm dưới dấu tích phân là tỉ số của hai đa thức có bậc chênh nhau 2, nên @eq:ctr-rational áp dụng được với hai cực điểm $\omega_\pm$.

Tại $\omega_+$, $d(\omega_+) = 0$ cho $\omega_0^2 - \omega_+^2 = -2i\gamma\omega_+$, nên $\bar d(\omega_+) = -4i\gamma\omega_+$. Thừa số của $d$ còn lại sau khi bỏ $\omega - \omega_+$ là $-(\omega_+ - \omega_-) = -2\omega_\mathrm{d}$. Thặng dư là
$$ \frac{2\gamma\omega_+^2}{m(-2\omega_\mathrm{d})(-4i\gamma\omega_+)} = \frac{\omega_+}{4im\omega_\mathrm{d}} . $$
Tại $\omega_-$ thừa số còn lại là $-(\omega_- - \omega_+) = 2\omega_\mathrm{d}$, $\bar d(\omega_-) = -4i\gamma\omega_-$, và thặng dư là $-\omega_-/(4im\omega_\mathrm{d})$. Hai thặng dư cộng lại thành $(\omega_+ - \omega_-)/(4im\omega_\mathrm{d}) = 2\omega_\mathrm{d}/(4im\omega_\mathrm{d}) = 1/(2im)$. Vậy $\int_{-\infty}^\infty\omega\chi''\,\mathrm{d}\omega = 2\pi i/(2im) = \pi/m$, và $\int_0^\infty\omega\chi''\,\mathrm{d}\omega = \pi/(2m)$, dù $\gamma$ bằng bao nhiêu.

Với $|\omega|$ lớn, $\omega_0^2 - \omega^2 + 2i\gamma\omega = -\omega^2\bigl(1 - 2i\gamma/\omega - \omega_0^2/\omega^2\bigr)$, nên $\chi \to -1/(m\omega^2)$: dạng $-\omega_\mathrm{p}^2/\omega^2$ của một điện tích tự do, với $1/m$ thay cho $\omega_\mathrm{p}^2$. Đó là giới hạn mà phép dẫn ra @eq:ctr-sum-rule dùng, và các thặng dư cho cùng $\pi/(2m)$. Sự tắt dần dịch chuyển các cực điểm nhưng không thay đổi tổng các thặng dư của chúng; @fig:ctr-sum-rule cho thấy cùng kết quả đó, được tính với ba giá trị của $\gamma$.
:::
