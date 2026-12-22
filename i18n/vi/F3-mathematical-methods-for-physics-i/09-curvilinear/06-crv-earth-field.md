---
title: Trường của Trái Đất
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/06-crv-earth-field.md
source_hash: "ffc0d363"
translator: agent
reviewed_by: ""
---

Ở đầu chương, kim từ khuynh chỉ $10^\circ$ tại Thành phố Hồ Chí Minh và $67^\circ$ tại London. Giờ bạn có thể tự tính những con số như thế cho bất kì nơi nào trên Trái Đất. Ta bắt đầu với một nam châm nhỏ ở tâm, tức là lưỡng cực. Sau đó ta dùng toàn bộ Mô hình Từ trường Thế giới của @sec:ith-no-monopoles [@chulliat2025], và xem hình ảnh đơn giản kia còn thiếu bao nhiêu. Trước hết cần đổi cách viết, vì bản đồ và la bàn không dùng các phần trong tọa độ cầu. Chúng tách trường thành phần $X$ hướng về phía bắc, phần $Y$ hướng về phía đông và phần $Z$ hướng xuống. Với $\hat{\mathbf{r}}$ hướng lên, $\hat{\boldsymbol{\theta}}$ hướng về phía nam và $\hat{\boldsymbol{\varphi}}$ hướng về phía đông (@sec:crv-scale-factors),
$$ X = -B_\theta , \qquad Y = B_\varphi , \qquad Z = -B_r . $$
Phần nằm ngang là $H = \sqrt{X^2 + Y^2}$, và độ lớn của trường là $F = \sqrt{H^2 + Z^2}$. Góc mà trường chúc xuống dưới mặt phẳng ngang là *góc từ khuynh* $I$, với $\tan I = Z/H$, và kim từ khuynh chỉ góc này. La bàn thì chỉ hướng của $H$, tức góc $D$ lệch từ hướng bắc sang phía đông, với $\tan D = Y/X$.

## Số hạng lưỡng cực

Mô hình cho biết thế $V$ của trường, với $\mathbf{B} = -\nabla V$. Đó là một tổng các số hạng bậc $n = 1$ đến 12, mỗi số hạng có thừa số $(a/r)^{n+1}$, trong đó $a = \qty{6371.2}{km}$ là bán kính quy chiếu. Hãy nhìn số hạng đầu tiên, $V = g_1^0 a^3\cos\theta/r^2$. Ta đã gặp nó rồi: đó là thế $\mu_0\psi$ của nam châm nhỏ trong @eq:crv-dipole-potential, với $\mu_0 m/(4\pi) = g_1^0 a^3$. Vậy từ @eq:crv-dipole-field ta có ngay
$$ B_r = 2g_1^0\left(\frac{a}{r}\right)^3\cos\theta , \qquad B_\theta = g_1^0\left(\frac{a}{r}\right)^3\sin\theta . $$ {#eq:crv-earth-dipole}
Hệ số $g_1^0$ âm, \qty{-29351.8}{nT} tại thời điểm 2025,0, nên mômen từ hướng về phía nam. Độ lớn của mômen, $4\pi a^3|g_1^0|/\mu_0$, là \qty{7.59e22}{A.m^2}. Ở mặt đất, $r = a$, đặt vĩ độ $\lambda = 90^\circ - \theta$ vào @eq:crv-earth-dipole. Khi đó $X = |g_1^0|\cos\lambda$ và $Z = 2|g_1^0|\sin\lambda$, nên
$$ \tan I = 2\tan\lambda , \qquad F = |g_1^0|\sqrt{1 + 3\sin^2\lambda} . $$ {#eq:crv-inclination}
Ở xích đạo trường nằm ngang, hướng về phía bắc và có độ lớn $|g_1^0|$. Đi lên phía bắc, trường chúc xuống; đi xuống phía nam, trường ngẩng lên. Tại hai cực, trường thẳng đứng và mạnh gấp đôi. Số 2 trong $\tan I$ chính là số 2 của @eq:crv-dipole-field: ở cùng khoảng cách, trường lưỡng cực trên trục mạnh gấp đôi trên xích đạo.

## Lưỡng cực nghiêng

Cực từ không nằm ở Bắc Cực, và mô hình có tính đến điều này. Hai số hạng bậc 1 còn lại, với các hệ số $g_1^1$ và $h_1^1$, cộng thêm $(g_1^1\cos\varphi + h_1^1\sin\varphi)\sin\theta$ vào $\cos\theta$. Gộp lại, ba số hạng là $(a^3/r^2)\,\mathbf{g}\cdot\hat{\mathbf{r}}$ với $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$ và $\hat{\mathbf{r}}$ của @eq:crv-spherical-unit. Đây vẫn là một nam châm nhỏ ở tâm, nhưng trục của nó nghiêng so với trục Trái Đất.

Mỗi năm các hệ số trôi đi tới vài chục nanôtesla, và bộ dữ liệu `wmm2025` cho mỗi hệ số kèm theo tốc độ thay đổi. Ta dùng thời điểm đầu năm 2027, khi $g_1^0 = \qty{-29327.8}{nT}$, $g_1^1 = \qty{-1391.4}{nT}$ và $h_1^1 = \qty{4502.4}{nT}$. Độ lớn $B_0 = |\mathbf{g}| = \qty{29704.0}{nT}$ thay chỗ cho $|g_1^0|$. Đầu bắc của trục, dọc theo $-\mathbf{g}$, nhô ra khỏi mặt đất tại $80{,}87^\circ$ B, $72{,}83^\circ$ T, cách Bắc Cực $9{,}13^\circ$. Các quy tắc của @eq:crv-inclination vẫn đúng, miễn là bạn tính vĩ độ từ xích đạo của nam châm nghiêng. Góc này gọi là *vĩ độ từ* $\lambda_\mathrm{m}$. Để tìm $\sin\lambda_\mathrm{m}$, ta lấy tích vô hướng của $\hat{\mathbf{r}}$ tại nơi đang xét, $(\lambda, \varphi)$, với $\hat{\mathbf{r}}$ tại cực của nam châm, $(\lambda_\mathrm{p}, \varphi_\mathrm{p})$:
$$ \sin\lambda_\mathrm{m} = \sin\lambda\sin\lambda_\mathrm{p} + \cos\lambda\cos\lambda_\mathrm{p}\cos(\varphi - \varphi_\mathrm{p}) . $$ {#eq:crv-magnetic-latitude}

::: example ex:crv-dip-45 (Góc từ khuynh ở vĩ độ từ 45 độ)
Tìm góc từ khuynh, phần nằm ngang, phần thẳng đứng và độ lớn của trường lưỡng cực ở mặt đất tại vĩ độ từ $45^\circ$, với $B_0 = \qty{29704.0}{nT}$.

*Ước lượng.* Nửa đường từ xích đạo tới cực, hướng của trường phải ở khoảng giữa nằm ngang và thẳng đứng. Phần thẳng đứng có thừa số 2, nên góc nghiêng lớn hơn $45^\circ$.

*Lời giải.* Theo @eq:crv-inclination, $\tan I = 2\tan 45^\circ = 2$, nên $I = 63{,}43^\circ$. Các phần là $H = B_0\cos 45^\circ = \qty{21.00}{\mu T}$ và $Z = 2B_0\sin 45^\circ = \qty{42.01}{\mu T}$, và $F = B_0\sqrt{1 + 3/2} = \qty{46.97}{\mu T}$.

*Kiểm tra.* $\sqrt{21{,}004^2 + 42{,}008^2} = 46{,}966$, đúng bằng $F$, và $\arctan(42{,}008/21{,}004) = 63{,}43^\circ$. Trường mạnh gấp $1{,}581$ lần trường tại xích đạo từ.
:::

::: figure fig:crv-inclination {fig=f3-09-inclination width=1 interactive=dipole-field}
Góc từ khuynh của trường Trái Đất vào đầu năm 2027, theo Mô hình Từ trường Thế giới (`wmm2025`). (a) Quy tắc lưỡng cực $\tan I = 2\tan\lambda_\mathrm{m}$ của @eq:crv-inclination (đường cong) và góc từ khuynh của toàn bộ mô hình tại tám thành phố (các chấm) ở các vĩ độ từ của chúng theo @eq:crv-magnetic-latitude. (b) Góc từ khuynh tại Hà Nội khi tổng của mô hình dừng ở bậc $N$, với ước lượng lưỡng cực của @ex:crv-field-hanoi (chấm chấm) và toàn bộ mô hình (nét đứt).
:::

::: example ex:crv-field-hanoi (Trường tại Hà Nội)
Hà Nội ở $21{,}0285^\circ$ B, $105{,}8542^\circ$ Đ. Tìm vĩ độ từ của Hà Nội, cùng góc từ khuynh và các phần của trường lưỡng cực ở đó vào đầu năm 2027. Sau đó so sánh với toàn bộ mô hình.

*Ước lượng.* Cực từ nằm ở phía bên kia địa cầu, cách $178{,}7^\circ$ kinh độ. Cực này cách Bắc Cực $9{,}13^\circ$, nên Hà Nội ở xa nó thêm chừng ấy độ. Vĩ độ từ của Hà Nội vì thế vào khoảng $21^\circ - 9^\circ = 12^\circ$.

*Vĩ độ từ.* Theo @eq:crv-magnetic-latitude, $\sin\lambda_\mathrm{m} = \sin 21{,}0285^\circ\sin 80{,}87^\circ + \cos 21{,}0285^\circ\cos 80{,}87^\circ\cos 178{,}68^\circ = 0{,}35429 - 0{,}14804 = 0{,}20625$, nên $\lambda_\mathrm{m} = 11{,}90^\circ$.

*Lưỡng cực.* Theo @eq:crv-inclination, $\tan I = 2 \times 0{,}21078 = 0{,}42157$ và $I = 22{,}86^\circ$, với $H = B_0\cos\lambda_\mathrm{m} = \qty{29.07}{\mu T}$ và $Z = 2B_0\sin\lambda_\mathrm{m} = \qty{12.25}{\mu T}$.

*Toàn bộ mô hình.* Tổng tới bậc 12, tính bằng chương trình tính của bộ dữ liệu, cho $X = \qty{38.77}{\mu T}$, $Y = \qty{-1.18}{\mu T}$ và $Z = \qty{24.17}{\mu T}$: $H = \qty{38.79}{\mu T}$, $F = \qty{45.70}{\mu T}$, $I = 31{,}93^\circ$ và $D = -1{,}74^\circ$. Lưỡng cực cho $I$ lệch $9{,}1^\circ$ và cho $H$ lệch một phần tư, vì ở vùng Đông Á các số hạng bậc cao khá lớn.

*Kiểm tra.* @fig:crv-inclination b cho thấy tổng thay đổi ra sao khi ta thêm dần các số hạng. Các số hạng bậc 2 đến 4 cộng thêm $9{,}8^\circ$, và từ $N = 9$ trở đi tổng nằm trong khoảng $0{,}02^\circ$ quanh $31{,}93^\circ$. Có một chi tiết cần giải thích: chấm tại $N = 1$, $22{,}50^\circ$, thấp hơn giá trị lưỡng cực của ta $0{,}36^\circ$. Mô hình dùng hình dạng thật của Trái Đất, một elipxoit. Vĩ độ trên bản đồ, $21{,}03^\circ$, là góc của phương thẳng đứng tại chỗ, còn góc tính ở tâm là $20{,}90^\circ$. Với $20{,}90^\circ$, quy tắc cho $22{,}63^\circ$. Mặt đất nằm ngang nghiêng $0{,}13^\circ$ so với mặt cầu, và độ nghiêng này bớt đi phần còn lại.
:::

Quy tắc lưỡng cực tốt đến đâu? Tại tám thành phố của @fig:crv-inclination a, quy tắc cho đúng dấu và đúng cỡ của góc từ khuynh. London có $66{,}55^\circ$ so với $69{,}58^\circ$ theo quy tắc, Thành phố Hồ Chí Minh có $9{,}86^\circ$ so với $3{,}29^\circ$. Lệch nhiều nhất là Hà Nội, $9{,}1^\circ$. @fig:crv-dip-map vẽ góc từ khuynh của toàn bộ mô hình trên khắp địa cầu. Trường nằm ngang trên xích đạo từ khuynh, và đường này không trùng với xích đạo của lưỡng cực nghiêng. Nó chạy từ $12{,}23^\circ$ B tại $11^\circ$ T, trên Tây Phi, tới $11{,}36^\circ$ N tại $81^\circ$ T, ngoài khơi Peru. Ở vùng nằm giữa hai đường, quy tắc cho sai cả dấu.

Sự khác nhau này là do các số hạng bậc 2 đến 12. Trong $\mathbf{B}$, số hạng bậc $n$ giảm như $(a/r)^{n+2}$ theo khoảng cách $r$, nhanh hơn lưỡng cực. Vì vậy, càng ra xa trong không gian, trường càng giống trường lưỡng cực; càng xuống gần lõi thì càng khác.

::: figure fig:crv-dip-map {fig=f3-09-dip-map width=1}
Các đường có cùng góc từ khuynh của Mô hình Từ trường Thế giới vào đầu năm 2027, trên một bản đồ với kinh độ theo chiều ngang và vĩ độ theo chiều dọc. Đường đậm là xích đạo từ khuynh, $I = 0$. Đường nét đứt là xích đạo của lưỡng cực nghiêng, $\lambda_\mathrm{m} = 0$. Chấm là Hà Nội, gần đường $I = 30^\circ$.
:::

::: check chk:crv-earth-field
1. Ở đâu trên Trái Đất trường của lưỡng cực nằm ngang, và ở đâu nó thẳng đứng?
2. Ở vĩ độ từ $30^\circ$, trường lưỡng cực chúc xuống dưới mặt phẳng ngang bao nhiêu độ?
3. Thành phố Hồ Chí Minh có vĩ độ từ $1{,}65^\circ$. Quy tắc lưỡng cực cho góc từ khuynh bao nhiêu, và vì sao một kim từ khuynh ở đó chỉ khoảng $10^\circ$?
4. Số hạng bậc $n$ trong $\mathbf{B}$ giảm như $(a/r)^{n+2}$. Từ mặt đất lên tới hai lần bán kính Trái Đất, số hạng bậc 4 nhỏ đi bao nhiêu lần so với lưỡng cực?
:::
