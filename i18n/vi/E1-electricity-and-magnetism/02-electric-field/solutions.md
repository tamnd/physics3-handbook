---
title: Lời giải
source: content/E1-electricity-and-magnetism/02-electric-field/solutions.md
source_hash: "1fba2bba"
translator: agent:e1ch02
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:efl-ready
1. $F = kq^2/r^2 = 8{,}99 \times 10^9 \times (3{,}0 \times 10^{-9})^2/0{,}10^2\ \mathrm{N} = 8{,}1 \times 10^{-6}\ \mathrm{N}$. Hai điện tích cùng dấu, nên lực đẩy chúng ra xa nhau.
2. Tổng là $(3, 4)$. Độ dài của nó là $\sqrt{9 + 16} = 5$, và góc của nó với trục $x$ là $\arctan(4/3) = 53^\circ$.
3. Với $u = x^2 + 1$, $\mathrm{d}u = 2x\,\mathrm{d}x$, và tích phân bằng $\tfrac12\int_1^2 u^{-3/2}\,\mathrm{d}u = \left[-u^{-1/2}\right]_1^2 = 1 - 1/\sqrt2 = 0{,}293$.
4. $(1 + x)^{-2} \approx 1 - 2x$. Tại $x = 0{,}01$ công thức này cho 0,98, còn giá trị đúng là $0{,}98030$. Sai số, $0{,}0003$, có bậc của $x^2$.
:::

::: answer chk:efl-field
1. $\mathbf{F} = q\mathbf{E}$, nên lực có độ lớn $2{,}0 \times 10^{-9} \times 3{,}0 \times 10^4\ \mathrm{N} = 6{,}0 \times 10^{-5}\ \mathrm{N}$. Điện tích âm, nên lực hướng về phía tây.
2. $r = \sqrt{kq/E} = \sqrt{8{,}99 \times 10^9 \times 1{,}0 \times 10^{-9}/100}\ \mathrm{m} = 0{,}30\ \mathrm{m}$.
3. Điện trường tỉ lệ với $q/r^2$: điện tích gấp đôi và $r^2$ gấp bốn cho điện trường bằng một nửa.
4. Bằng không. Hai điện trường có cùng độ lớn và ngược hướng.
:::

::: answer chk:efl-lines
1. Không. Đường sức bắt đầu ở các điện tích dương, hoặc đi vào từ rất xa, và kết thúc ở các điện tích âm. Một chương trình có thể vẽ một số đường sức ngược từ một điện tích âm, nhưng các mũi tên trên chúng vẫn hướng về phía điện tích đó.
2. Các đường sức rời khỏi $A$, nên $A$ dương. Các đường sức kết thúc ở $B$, nên $B$ âm. Số đường sức cho $|q_A|/|q_B| = 30/10 = 3$, nên $q_A/q_B = -3$.
3. Tại mỗi điểm, điện trường chỉ có một hướng. Hai đường sức cắt nhau sẽ cho hai hướng tại điểm cắt.
4. Giống bản đồ của một điện tích $+2q$, tức điện tích tổng: các đường thẳng đi ra đều theo mọi hướng.
:::

::: answer chk:efl-dipole
1. $p = qd = 2{,}0 \times 10^{-9} \times 3{,}0 \times 10^{-3}\ \mathrm{C\,m} = 6{,}0 \times 10^{-12}\ \mathrm{C\,m}$.
2. 10 cm lớn hơn 30 lần $d$, nên các công thức trường ở xa dùng được. Trên trục, $E = 2kp/r^3 = 2 \times 8{,}99 \times 10^9 \times 6{,}0 \times 10^{-12}/0{,}10^3\ \mathrm{N/C} = 1{,}1 \times 10^2\ \mathrm{N/C}$, cùng hướng với $\mathbf{p}$. Trên đường trung trực, điện trường lớn bằng một nửa, 54 N/C, ngược hướng với $\mathbf{p}$.
3. Giảm $3^3 = 27$ lần.
4. Theo hướng $-x$, ngược hướng với $\mathbf{p}$: trục $y$ là đường trung trực của lưỡng cực này.
:::

::: answer chk:efl-continuous
1. $\lambda = Q/L = -4{,}0\ \mathrm{nC}/2{,}0\ \mathrm{m} = -2{,}0\ \mathrm{nC/m}$.
2. $E = 2k\lambda/x = 2 \times 8{,}99 \times 10^9 \times 1{,}0 \times 10^{-9}/0{,}020\ \mathrm{N/C} = 9{,}0 \times 10^2\ \mathrm{N/C}$.
3. Bằng không. Mỗi phần tử của vòng có một phần tử cùng điện tích ở phía đối diện, cách tâm cùng một khoảng, và điện trường của chúng tại tâm triệt tiêu nhau.
4. Với tấm phẳng rộng, điện trường không đổi. Với dây dài, điện trường giảm 2 lần. Với điện tích điểm, điện trường giảm 4 lần.
:::

## Bài tập

::: answer exr:efl-triangle
$1{,}1 \times 10^4\ \mathrm{N/C}$, hướng từ $O$ về phía $C$.
:::

::: solution exr:efl-triangle
Tâm cách mỗi đỉnh một khoảng $r = a/\sqrt3 = 10\ \mathrm{cm}/\sqrt3 = 5{,}77\ \mathrm{cm}$, nên mỗi điện tích gây ra một điện trường có cùng độ lớn,
$$ E_1 = \frac{kq}{r^2} = \frac{8.99 \times 10^9 \times 2.0 \times 10^{-9}}{0.0577^2}\ \mathrm{N/C} = 5.4 \times 10^3\ \mathrm{N/C} . $$
Đặt trục $x$ dọc theo $BC$ và trục $y$ hướng lên. Điện trường của $A$ hướng ra xa $A$, thẳng xuống dưới: $E_1(0, -1)$. Điện trường của $B$ hướng ra xa $B$, về phía $O$, hợp với trục $x$ góc $30^\circ$ về phía trên: $E_1(\cos 30^\circ, \sin 30^\circ)$. Điện trường của $C$ hướng về phía $C$, hợp với trục $x$ góc $30^\circ$ về phía dưới: $E_1(\cos 30^\circ, -\sin 30^\circ)$. Tổng là $E_1(2\cos 30^\circ, -1) = E_1(\sqrt3, -1)$, có độ lớn $2E_1 = 1{,}1 \times 10^4\ \mathrm{N/C}$, hợp với trục $x$ góc $30^\circ$ về phía dưới. Đó là hướng từ $O$ về phía $C$.
:::

::: answer exr:efl-null-point
(b) Tại $x = 60\ \mathrm{cm}$, cách điện tích $-q$ 30 cm về phía ngoài.
:::

::: solution exr:efl-null-point
(a) Giữa hai điện tích, điện trường của $+4q$ hướng ra xa nó, về phía $-q$, và điện trường của $-q$ cũng hướng về phía $-q$. Hai điện trường cộng vào nhau và không thể triệt tiêu. Ngoài trục, hai điện trường nằm trên hai đường thẳng khác nhau, nên cũng không thể triệt tiêu. Trên trục, ở bên trái $+4q$, điện tích lớn hơn luôn là điện tích gần hơn, và điện trường của nó luôn lớn hơn.

(b) Điểm có điện trường bằng không nằm trên trục, phía ngoài $-q$, tại một $x > 30\ \mathrm{cm}$ nào đó. Ở đó hai điện trường ngược hướng, và độ lớn của chúng bằng nhau khi
$$ \frac{4q}{x^2} = \frac{q}{(x - 0.30\ \mathrm{m})^2} , \qquad \text{nên} \qquad x = 2(x - 0.30\ \mathrm{m}) , $$
từ đó $x = 0{,}60\ \mathrm{m}$. Điểm này gần điện tích nhỏ hơn, như trong @fig:efl-opening.
:::

::: answer exr:efl-electron-weight
$5{,}6 \times 10^{-11}\ \mathrm{N/C}$, hướng xuống dưới.
:::

::: solution exr:efl-electron-weight
Lực điện $eE$ phải cân bằng với trọng lượng $m_e g$, nên
$$ E = \frac{m_e g}{e} = \frac{9.11 \times 10^{-31} \times 9.81}{1.60 \times 10^{-19}}\ \mathrm{N/C} = 5.6 \times 10^{-11}\ \mathrm{N/C} . $$
Lực tác dụng lên electron phải hướng lên. Electron mang điện âm, nên điện trường hướng xuống. Điện trường lúc trời quang lớn hơn $2 \times 10^{12}$ lần. Trong các bài toán của chương này, trọng lượng của một electron hay một proton quá nhỏ để có ảnh hưởng.
:::

::: answer exr:efl-balloon
Khoảng $5\ \mathrm{\mu C}$, tức $3 \times 10^{13}$ electron thừa.
:::

::: solution exr:efl-balloon
Điện trường tại bề mặt quả bóng là $kQ/r^2$. Không khí bị đánh thủng khi điện trường này đạt $E_b = 3 \times 10^6\ \mathrm{N/C}$, nên điện tích lớn nhất là
$$ Q = \frac{E_b r^2}{k} = \frac{3 \times 10^6 \times 0.12^2}{8.99 \times 10^9}\ \mathrm{C} = 5 \times 10^{-6}\ \mathrm{C} , $$
tức $Q/e = 3 \times 10^{13}$ electron. Một quả bóng thật giữ được ít hơn: cao su là chất cách điện, nên điện tích nằm lại ở phía bạn đã cọ xát, và điện trường ở đó lớn hơn điện trường của một điện tích phân bố đều.
:::

::: answer exr:efl-read-map
(a) Cả hai đều dương. (b) $q_A/q_B = 3$. (c) Giữa hai điện tích, cách $B$ một khoảng bằng $0{,}37$ của $AB$.
:::

::: solution exr:efl-read-map
(a) Các mũi tên trên mọi đường sức đều hướng ra xa cả hai điện tích, và không có đường sức nào kết thúc ở điện tích nào, nên cả hai điện tích đều dương.

(b) Mười tám đường sức rời khỏi $A$ và sáu đường rời khỏi $B$. Số đường sức tỉ lệ với điện tích, nên $q_A/q_B = 18/6 = 3$.

(c) Giữa hai điện tích cùng dấu, hai điện trường ngược hướng, nên điểm có điện trường bằng không nằm giữa chúng, tại chỗ các đường sức của hai điện tích quay ra xa nhau. Gọi khoảng cách từ điểm đó đến $B$ là $s$, với $AB = 1$. Khi đó $3/(1 - s)^2 = 1/s^2$, nên $1 - s = \sqrt3\,s$ và $s = 1/(1 + \sqrt3) = 0{,}37$. Điểm này gần điện tích nhỏ hơn.
:::

::: answer exr:efl-water
$8{,}9 \times 10^8\ \mathrm{N/C}$ trên trục và $4{,}4 \times 10^8\ \mathrm{N/C}$ trên đường trung trực. Khoảng cách này bằng 13 lần $p/e$.
:::

::: solution exr:efl-water
Trên trục,
$$ E = \frac{2kp}{r^3} = \frac{2 \times 8.99 \times 10^9 \times 6.2 \times 10^{-30}}{(0.50 \times 10^{-9})^3}\ \mathrm{N/C} = 8.9 \times 10^8\ \mathrm{N/C} , $$
cùng hướng với $\mathbf{p}$. Trên đường trung trực, điện trường lớn bằng một nửa, $4{,}4 \times 10^8\ \mathrm{N/C}$, ngược hướng với $\mathbf{p}$. Khoảng cách $p/e = 0{,}039\ \mathrm{nm}$ là khoảng cách giữa hai điện tích $\pm e$ có cùng mômen lưỡng cực. Tại 0,50 nm, ta ở xa gấp 13 lần khoảng cách này, và @fig:efl-dipole-error cho thấy khi đó các công thức trường ở xa đúng với sai số nhỏ hơn 1 %. Trong nước, phân tử bên cạnh chỉ cách khoảng 0,3 nm, và ở đó hình dạng của đám mây điện tích của phân tử cũng có ảnh hưởng.
:::

::: answer exr:efl-quadrupole
$E_z \approx 6kqd^2/z^4$. Điện trường này giảm theo $1/z^4$, nhanh hơn $1/z^2$ của một điện tích điểm và $1/z^3$ của một lưỡng cực.
:::

::: solution exr:efl-quadrupole
Trên trục tại $z > d$, cả ba điện trường đều dọc theo $z$:
$$ E_z = kq\left[\frac{1}{(z - d)^2} - \frac{2}{z^2} + \frac{1}{(z + d)^2}\right] = \frac{kq}{z^2}\left[(1 - u)^{-2} - 2 + (1 + u)^{-2}\right] , $$
với $u = d/z$. Đến bậc hai, $(1 \mp u)^{-2} \approx 1 \pm 2u + 3u^2$. Các số hạng 1, $-2$ và 1 triệt tiêu nhau, các số hạng $\pm 2u$ cũng vậy. Phần còn lại là $6u^2$, nên $E_z \approx 6kqd^2/z^4$. Các số hạng bậc một triệt tiêu nhau chính là các số hạng lưỡng cực: hai lưỡng cực quay lưng vào nhau có mômen ngược nhau. Tại $z = 10d$, công thức cho giá trị nhỏ hơn giá trị đúng 1,7 %.
:::

::: answer exr:efl-semicircle
$2kQ/(\pi R^2) = 2{,}3 \times 10^4\ \mathrm{N/C}$, hướng ra xa điểm giữa của cung.
:::

::: solution exr:efl-semicircle
Phần tử của cung tại góc $\phi$ tính từ đường thẳng nối hai đầu cung có điện tích $\mathrm{d}q = \lambda R\,\mathrm{d}\phi$, với $\lambda = Q/(\pi R)$, và cách $O$ một khoảng $R$. Các phần tử tại $\phi$ và $\pi - \phi$ cho các điện trường có thành phần dọc theo đường thẳng nối hai đầu cung ngược nhau, nên chỉ còn lại thành phần dọc theo trục đối xứng, hướng ra xa điểm giữa của cung. Phần tử tại $\phi$ cho thành phần $(k\lambda R\,\mathrm{d}\phi/R^2)\sin\phi$ dọc theo trục này, nên
$$ E = \frac{k\lambda}{R}\int_0^\pi \sin\phi\,\mathrm{d}\phi = \frac{2k\lambda}{R} = \frac{2kQ}{\pi R^2} = \frac{2 \times 8.99 \times 10^9 \times 1.0 \times 10^{-8}}{\pi \times 0.050^2}\ \mathrm{N/C} = 2.3 \times 10^4\ \mathrm{N/C} . $$
Một điện tích $Q$ ở khoảng cách $R$ sẽ cho $kQ/R^2$; nửa đường tròn cho $2/\pi = 0{,}64$ lần giá trị này, vì các phần tử của nó không cùng đẩy theo một hướng.
:::

::: answer exr:efl-rod-axis
(c) $7{,}2 \times 10^3\ \mathrm{N/C}$; điện tích điểm đặt tại trung điểm cho $4{,}0 \times 10^3\ \mathrm{N/C}$.
:::

::: solution exr:efl-rod-axis
(a) Đo $s$ từ P dọc theo thanh. Phần tử tại $s$ có điện tích $\lambda\,\mathrm{d}s$, với $\lambda = Q/L$, và mọi phần tử đều cho điện trường dọc theo đường thẳng chứa thanh, hướng ra xa thanh. Vậy
$$ E = \int_a^{a + L} \frac{k\lambda\,\mathrm{d}s}{s^2} = k\lambda\left(\frac{1}{a} - \frac{1}{a + L}\right) = \frac{k\lambda L}{a(a + L)} = \frac{kQ}{a(a + L)} . $$

(b) Khi $a \gg L$, $a(a + L) \approx a^2$ và $E \approx kQ/a^2$, đó là điện trường của một điện tích điểm.

(c) $E = 8{,}99 \times 10^9 \times 1{,}0 \times 10^{-8}/(0{,}050 \times 0{,}25)\ \mathrm{N/C} = 7{,}2 \times 10^3\ \mathrm{N/C}$. Một điện tích điểm đặt tại trung điểm, cách P 15 cm, cho $kQ/0{,}15^2 = 4{,}0 \times 10^3\ \mathrm{N/C}$. Đầu gần của thanh chỉ cách P 5 cm, và điện trường của nó mạnh hơn nhiều: thanh cho điện trường gấp 1,8 lần điện trường của điện tích điểm.
:::

::: answer exr:efl-ring-max
Tại $z = R/\sqrt2$, với $E_z = 2kQ/(3\sqrt3\,R^2) = 0{,}385\,kQ/R^2$.
:::

::: solution exr:efl-ring-max
Lấy đạo hàm của @eq:efl-ring theo $z$:
$$ \frac{\mathrm{d}E_z}{\mathrm{d}z} = kQ\,\frac{(z^2 + R^2)^{3/2} - z \cdot \tfrac32 (z^2 + R^2)^{1/2}\,2z}{(z^2 + R^2)^3} = kQ\,\frac{R^2 - 2z^2}{(z^2 + R^2)^{5/2}} . $$
Đạo hàm bằng không tại $z^2 = R^2/2$, dương ở dưới và âm ở trên giá trị này, nên điện trường lớn nhất tại $z = R/\sqrt2$. Ở đó $z^2 + R^2 = \tfrac32 R^2$, và
$$ E_z = \frac{kQ R/\sqrt2}{(\tfrac32)^{3/2}R^3} = \frac{kQ}{R^2}\,\frac{1}{\sqrt2}\left(\frac23\right)^{3/2} = \frac{2kQ}{3\sqrt3\,R^2} . $$
:::

::: answer exr:efl-rod-off-bisector
Hai công thức suy ra từ $\int \mathrm{d}y/(x^2 + y^2)^{3/2} = y/(x^2\sqrt{x^2 + y^2})$ và $\int y\,\mathrm{d}y/(x^2 + y^2)^{3/2} = -1/\sqrt{x^2 + y^2}$, với $\sin\theta = y/r$ và $\cos\theta = x/r$ tại mỗi đầu thanh.
:::

::: hint exr:efl-rod-off-bisector
Phần tử tại $y$ cho thành phần $k\lambda x\,\mathrm{d}y/r^3$ dọc theo $x$ và $-k\lambda y\,\mathrm{d}y/r^3$ dọc theo $y$, với $r = \sqrt{x^2 + y^2}$. Lấy tích phân từ $y_1$ đến $y_2$ bằng hai tích phân của đáp số, và viết $y/r = \sin\theta$ và $x/r = \cos\theta$ tại mỗi đầu, để $1/r = \cos\theta/x$. Trên đường trung trực, $\theta_2 = -\theta_1$, nên $E_y = 0$ và $E_x = (2k\lambda/x)\sin\theta_2$ với $\sin\theta_2 = (L/2)/\sqrt{x^2 + L^2/4}$. Với một đường thẳng dài vô hạn, $\theta_2 \to 90^\circ$ và $\theta_1 \to -90^\circ$.
:::
