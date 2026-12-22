---
title: Trường của Trái Đất
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/06-crv-earth-field.md
source_hash: "48405436"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đã cho thấy trường của một nam châm nhỏ ở tâm Trái Đất. Mục này biến hình ảnh đó thành các con số cho mọi nơi, trước hết từ số hạng lưỡng cực, rồi từ toàn bộ Mô hình Từ trường Thế giới, mô hình của @sec:ith-no-monopoles [@chulliat2025]. Bản đồ và la bàn không dùng các phần cầu. Chúng cho trường tại một nơi bằng phần $X$ hướng về phía bắc, phần $Y$ hướng về phía đông và phần $Z$ hướng xuống. Với $\hat{\mathbf{r}}$ hướng lên, $\hat{\boldsymbol{\theta}}$ hướng về phía nam và $\hat{\boldsymbol{\varphi}}$ hướng về phía đông (@sec:crv-scale-factors),
$$ X = -B_\theta , \qquad Y = B_\varphi , \qquad Z = -B_r . $$
Phần nằm ngang là $H = \sqrt{X^2 + Y^2}$, độ lớn của trường là $F = \sqrt{H^2 + Z^2}$, và *góc từ khuynh* $I$, góc của trường dưới mặt phẳng nằm ngang, có $\tan I = Z/H$. Một kim từ khuynh chỉ $I$; một la bàn chỉ hướng của $H$, góc $D$ về phía đông so với hướng bắc với $\tan D = Y/X$.

## Số hạng lưỡng cực

Mô hình viết thế của trường, với $\mathbf{B} = -\nabla V$, thành một tổng các số hạng bậc $n = 1$ đến 12, mỗi số hạng có thừa số $(a/r)^{n+1}$, trong đó $a = \qty{6371.2}{km}$ là bán kính quy chiếu. Số hạng đầu tiên của nó là $V = g_1^0 a^3\cos\theta/r^2$. Đây là thế $\mu_0\psi$ của @eq:crv-dipole-potential với $\mu_0 m/(4\pi) = g_1^0 a^3$, nên @eq:crv-dipole-field cho ngay
$$ B_r = 2g_1^0\left(\frac{a}{r}\right)^3\cos\theta , \qquad B_\theta = g_1^0\left(\frac{a}{r}\right)^3\sin\theta . $$ {#eq:crv-earth-dipole}
Hệ số $g_1^0$ âm, \qty{-29351.8}{nT} tại thời điểm 2025,0, nên mômen hướng về phía nam, và độ lớn của nó, $4\pi a^3|g_1^0|/\mu_0$, là \qty{7.59e22}{A.m^2}. Ở mặt đất, $r = a$, đặt vĩ độ $\lambda = 90^\circ - \theta$ vào @eq:crv-earth-dipole. Khi đó $X = |g_1^0|\cos\lambda$ và $Z = 2|g_1^0|\sin\lambda$, nên
$$ \tan I = 2\tan\lambda , \qquad F = |g_1^0|\sqrt{1 + 3\sin^2\lambda} . $$ {#eq:crv-inclination}
Ở xích đạo trường nằm ngang, hướng về phía bắc và có độ lớn $|g_1^0|$. Đi về phía các cực, nó nghiêng xuống ở phía bắc và nghiêng lên ở phía nam, và tại các cực nó thẳng đứng và mạnh gấp đôi. Thừa số 2 trong $\tan I$ là thừa số 2 của @eq:crv-dipole-field: trên trục của nó, trường của một lưỡng cực mạnh gấp đôi trên xích đạo của nó.

## Lưỡng cực nghiêng

Hai số hạng bậc 1 còn lại, với các hệ số $g_1^1$ và $h_1^1$, cộng thêm $(g_1^1\cos\varphi + h_1^1\sin\varphi)\sin\theta$ vào $\cos\theta$. Gộp lại, ba số hạng là $(a^3/r^2)\,\mathbf{g}\cdot\hat{\mathbf{r}}$ với $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$ và $\hat{\mathbf{r}}$ của @eq:crv-spherical-unit: một nam châm nhỏ ở tâm có trục nghiêng so với trục của Trái Đất. Các hệ số trôi đi tới vài chục nanôtesla mỗi năm, và bộ dữ liệu `wmm2025` cho mỗi hệ số cùng với tốc độ thay đổi của nó. Mục này dùng thời điểm đầu năm 2027, khi $g_1^0 = \qty{-29327.8}{nT}$, $g_1^1 = \qty{-1391.4}{nT}$ và $h_1^1 = \qty{4502.4}{nT}$. Độ lớn $B_0 = |\mathbf{g}| = \qty{29704.0}{nT}$ thế chỗ cho $|g_1^0|$. Đầu bắc của trục, dọc theo $-\mathbf{g}$, đi ra khỏi mặt đất tại cực $80{,}87^\circ$ B, $72{,}83^\circ$ T, cách Bắc Cực $9{,}13^\circ$. Khi đó các quy tắc của @eq:crv-inclination đúng với *vĩ độ từ* $\lambda_\mathrm{m}$, góc tính từ xích đạo của nam châm nghiêng. Sin của nó là tích vô hướng của $\hat{\mathbf{r}}$ tại nơi đó, $(\lambda, \varphi)$, với $\hat{\mathbf{r}}$ tại cực, $(\lambda_\mathrm{p}, \varphi_\mathrm{p})$:
$$ \sin\lambda_\mathrm{m} = \sin\lambda\sin\lambda_\mathrm{p} + \cos\lambda\cos\lambda_\mathrm{p}\cos(\varphi - \varphi_\mathrm{p}) . $$ {#eq:crv-magnetic-latitude}

::: example ex:crv-dip-45 (Góc từ khuynh ở vĩ độ từ 45 độ)
Tìm góc từ khuynh, phần nằm ngang, phần thẳng đứng và độ lớn của trường lưỡng cực ở mặt đất tại vĩ độ từ $45^\circ$, với $B_0 = \qty{29704.0}{nT}$.

*Ước lượng.* Ở nửa đường tới cực, trường phải nằm giữa nằm ngang và thẳng đứng. Phần thẳng đứng tăng nhanh gấp đôi, nên độ nghiêng lớn hơn $45^\circ$.

*Lời giải.* Theo @eq:crv-inclination, $\tan I = 2\tan 45^\circ = 2$, nên $I = 63{,}43^\circ$. Các phần là $H = B_0\cos 45^\circ = \qty{21.00}{\mu T}$ và $Z = 2B_0\sin 45^\circ = \qty{42.01}{\mu T}$, và $F = B_0\sqrt{1 + 3/2} = \qty{46.97}{\mu T}$.

*Kiểm tra.* $\sqrt{21{,}004^2 + 42{,}008^2} = 46{,}966$, cùng giá trị $F$, và $\arctan(42{,}008/21{,}004) = 63{,}43^\circ$. Trường bằng $1{,}581$ lần giá trị của nó tại xích đạo từ.
:::

::: figure fig:crv-inclination {fig=f3-09-inclination width=1 interactive=dipole-field}
Góc từ khuynh của trường Trái Đất vào đầu năm 2027, theo Mô hình Từ trường Thế giới (`wmm2025`). (a) Quy tắc lưỡng cực $\tan I = 2\tan\lambda_\mathrm{m}$ của @eq:crv-inclination (đường cong) và góc từ khuynh của toàn bộ mô hình tại tám thành phố (các chấm) ở các vĩ độ từ của chúng theo @eq:crv-magnetic-latitude. (b) Góc từ khuynh tại Hà Nội khi tổng của mô hình dừng ở bậc $N$, với ước lượng lưỡng cực của @ex:crv-field-hanoi (chấm chấm) và toàn bộ mô hình (nét đứt).
:::

::: example ex:crv-field-hanoi (Trường tại Hà Nội)
Hà Nội ở $21{,}0285^\circ$ B, $105{,}8542^\circ$ Đ. Tìm vĩ độ từ của nó, và góc từ khuynh cùng các phần của trường lưỡng cực ở đó vào đầu năm 2027. So sánh chúng với toàn bộ mô hình.

*Ước lượng.* Cực từ nằm ở phía bên kia địa cầu, cách $178{,}7^\circ$ kinh độ, và cách Bắc Cực $9{,}13^\circ$, nên Hà Nội cách xích đạo từ khoảng $21^\circ - 9^\circ = 12^\circ$.

*Vĩ độ từ.* Theo @eq:crv-magnetic-latitude, $\sin\lambda_\mathrm{m} = \sin 21{,}0285^\circ\sin 80{,}87^\circ + \cos 21{,}0285^\circ\cos 80{,}87^\circ\cos 178{,}68^\circ = 0{,}35429 - 0{,}14804 = 0{,}20625$, nên $\lambda_\mathrm{m} = 11{,}90^\circ$.

*Lưỡng cực.* Theo @eq:crv-inclination, $\tan I = 2 \times 0{,}21078 = 0{,}42157$ và $I = 22{,}86^\circ$, với $H = B_0\cos\lambda_\mathrm{m} = \qty{29.07}{\mu T}$ và $Z = 2B_0\sin\lambda_\mathrm{m} = \qty{12.25}{\mu T}$.

*Toàn bộ mô hình.* Tổng tới bậc 12, tính bằng chương trình tính của bộ dữ liệu, cho $X = \qty{38.77}{\mu T}$, $Y = \qty{-1.18}{\mu T}$ và $Z = \qty{24.17}{\mu T}$: $H = \qty{38.79}{\mu T}$, $F = \qty{45.70}{\mu T}$, $I = 31{,}93^\circ$ và $D = -1{,}74^\circ$. Lưỡng cực lệch $I$ một góc $9{,}1^\circ$ và lệch $H$ một phần tư. Trên Đông Á các số hạng bậc cao lớn.

*Kiểm tra.* @fig:crv-inclination b cho thấy tổng khi nó lớn dần. Các số hạng bậc 2 đến 4 cộng thêm $9{,}8^\circ$, và từ $N = 9$ trở đi tổng nằm trong khoảng $0{,}02^\circ$ quanh $31{,}93^\circ$. Chấm tại $N = 1$, $22{,}50^\circ$, nằm dưới ước lượng lưỡng cực $0{,}36^\circ$, vì mô hình dùng hình dạng của Trái Đất, một elipxoit. Vĩ độ trên bản đồ, $21{,}03^\circ$, là góc của phương thẳng đứng tại chỗ; góc tại tâm là $20{,}90^\circ$. Quy tắc với $20{,}90^\circ$ cho $22{,}63^\circ$, và mặt đất nằm ngang, nghiêng $0{,}13^\circ$ so với mặt cầu, lấy đi phần còn lại.
:::

Tại tám thành phố của @fig:crv-inclination a, quy tắc lưỡng cực cho đúng dấu và cỡ lớn của góc từ khuynh, và lệch nó tới $9{,}1^\circ$, tại Hà Nội: London có $66{,}55^\circ$ so với $69{,}58^\circ$ theo quy tắc, và Thành phố Hồ Chí Minh có $9{,}86^\circ$ so với $3{,}29^\circ$. @fig:crv-dip-map vẽ góc từ khuynh của toàn bộ mô hình trên địa cầu. Xích đạo từ khuynh, nơi trường nằm ngang, không phải là xích đạo của lưỡng cực nghiêng. Nó chạy từ $12{,}23^\circ$ B tại $11^\circ$ T, trên Tây Phi, tới $11{,}36^\circ$ N tại $81^\circ$ T, ngoài khơi Peru, và giữa hai đường này quy tắc cho sai cả dấu. Sự khác nhau là các số hạng bậc 2 đến 12. Trong $\mathbf{B}$, số hạng bậc $n$ giảm như $(a/r)^{n+2}$ theo khoảng cách $r$, nhanh hơn lưỡng cực, nên trong không gian trường trông giống một lưỡng cực hơn ở mặt đất, còn ở nhân thì kém hơn.

::: figure fig:crv-dip-map {fig=f3-09-dip-map width=1}
Các đường có cùng góc từ khuynh của Mô hình Từ trường Thế giới vào đầu năm 2027, trên một bản đồ với kinh độ theo chiều ngang và vĩ độ theo chiều dọc. Đường đậm là xích đạo từ khuynh, $I = 0$; đường nét đứt là xích đạo của lưỡng cực nghiêng, $\lambda_\mathrm{m} = 0$. Chấm là Hà Nội, gần đường $I = 30^\circ$.
:::

::: check chk:crv-earth-field
1. Ở đâu trên Trái Đất trường của lưỡng cực nằm ngang, và ở đâu nó thẳng đứng?
2. Ở vĩ độ từ $30^\circ$, trường lưỡng cực hướng dưới mặt phẳng nằm ngang bao nhiêu độ?
3. Thành phố Hồ Chí Minh có vĩ độ từ $1{,}65^\circ$. Quy tắc lưỡng cực cho góc từ khuynh bao nhiêu, và vì sao một kim từ khuynh ở đó chỉ khoảng $10^\circ$?
4. Số hạng bậc $n$ trong $\mathbf{B}$ giảm như $(a/r)^{n+2}$. Từ mặt đất lên tới hai lần bán kính Trái Đất, số hạng bậc 4 co lại bao nhiêu lần so với lưỡng cực?
:::
