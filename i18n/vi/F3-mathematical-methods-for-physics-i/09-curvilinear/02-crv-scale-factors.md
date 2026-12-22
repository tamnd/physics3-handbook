---
title: Hệ số tỉ lệ
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/02-crv-scale-factors.md
source_hash: "a369ba7f"
translator: agent
reviewed_by: ""
---

Đi một độ vĩ về phía bắc, ở đâu bạn cũng đi khoảng \qty{111}{km}. Đi một độ kinh về phía đông thì còn tùy bạn đang ở đâu: \qty{111}{km} ở xích đạo, càng lên phía bắc càng ngắn, và bằng không ở cực. Như vậy một bước của tọa độ chưa phải là một chiều dài. Bạn đã gặp điều này trong các phần tử thể tích của Chương 4, ở đó phần tử cầu có các cạnh $\mathrm{d}r$, $r\,\mathrm{d}\theta$ và $r\sin\theta\,\mathrm{d}\varphi$ (@eq:mul-spherical-element). Trong mục này, các thừa số đứng trước các bước có tên riêng. Ta tìm chúng cho mỗi hệ từ vectơ vị trí, và cũng từ đó có luôn các vectơ đơn vị.

## Chiều dài của một bước nhỏ

Để xét mọi hệ cùng một lúc, ta gọi ba tọa độ là $u_1$, $u_2$ và $u_3$. Vị trí $\mathbf{r}(u_1, u_2, u_3)$ là một hàm của chúng. Cho $u_1$ tăng một lượng nhỏ $\mathrm{d}u_1$ và giữ cố định hai tọa độ kia. Khi đó điểm di chuyển một đoạn $(\partial\mathbf{r}/\partial u_1)\,\mathrm{d}u_1$. Chiều dài của đoạn này là $h_1\,\mathrm{d}u_1$, với
$$ h_i = \left|\frac{\partial\mathbf{r}}{\partial u_i}\right| , \qquad \hat{\mathbf{e}}_i = \frac{1}{h_i}\,\frac{\partial\mathbf{r}}{\partial u_i} . $$ {#eq:crv-scale-factor}
Ở đây $h_i$ là *hệ số tỉ lệ* của tọa độ $u_i$, tức chiều dài của bước ứng với một đơn vị tọa độ. Vectơ đơn vị $\hat{\mathbf{e}}_i$ chỉ hướng điểm di chuyển khi chỉ có $u_i$ tăng.

Hãy thử với tọa độ cầu, @eq:mul-spherical, trong đó $\mathbf{r} = (r\sin\theta\cos\varphi, r\sin\theta\sin\varphi, r\cos\theta)$. Ba đạo hàm là
$$ \frac{\partial\mathbf{r}}{\partial r} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) , \quad \frac{\partial\mathbf{r}}{\partial\theta} = r\,(\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) , \quad \frac{\partial\mathbf{r}}{\partial\varphi} = r\sin\theta\,(-\sin\varphi, \cos\varphi, 0) . $$
Mỗi vectơ trong ngoặc có độ dài 1, vì $\sin^2 + \cos^2 = 1$. Vậy các hệ số tỉ lệ là $h_r = 1$, $h_\theta = r$ và $h_\varphi = r\sin\theta$, còn các vectơ trong ngoặc chính là các vectơ đơn vị:
$$ \hat{\mathbf{r}} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) , \quad \hat{\boldsymbol{\theta}} = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) , \quad \hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi, 0) . $$ {#eq:crv-spherical-unit}
Làm như vậy với tọa độ trụ, @eq:mul-cylindrical, ta được $h_s = 1$, $h_\varphi = s$ và $h_z = 1$. Các vectơ đơn vị là $\hat{\mathbf{s}} = (\cos\varphi, \sin\varphi, 0)$, vectơ $\hat{\boldsymbol{\varphi}}$ giống như trong @eq:crv-spherical-unit, và $\hat{\mathbf{z}}$ (@fig:crv-unit-vectors). Với $x$, $y$ và $z$ cả ba hệ số tỉ lệ đều bằng 1.

::: figure fig:crv-unit-vectors {fig=f3-09-unit-vectors width=1}
Các vectơ đơn vị địa phương tại một điểm $P$. (a) Tọa độ trụ: $\hat{\mathbf{s}}$ ra xa trục $z$, $\hat{\boldsymbol{\varphi}}$ quanh trục, và $\hat{\mathbf{z}}$. (b) Tọa độ cầu: $\hat{\mathbf{r}}$ ra xa gốc, $\hat{\boldsymbol{\theta}}$ dọc theo kinh tuyến ra xa trục $+z$, và $\hat{\boldsymbol{\varphi}}$ quanh trục. Vectơ $\hat{\boldsymbol{\varphi}}$ của hai hệ là cùng một vectơ.
:::

Trên Trái Đất, ba hướng này có tên quen thuộc. Lấy $z$ dọc theo trục, hướng tới Bắc Cực. Khi đó $\hat{\mathbf{r}}$ chỉ lên trên và $\hat{\boldsymbol{\varphi}}$ chỉ về phía đông. $\hat{\boldsymbol{\theta}}$ chỉ về phía nam, vì $\theta$ tăng khi ra xa Bắc Cực, nên một trường hướng về phía bắc có phần $\theta$ âm. Góc $\varphi$ là kinh độ trong cả hai hệ. Khoảng cách $s$ tới trục là $r\sin\theta$, bán kính của vòng vĩ tuyến.

## Tọa độ trực giao

Các tích vô hướng của ba vectơ của @eq:crv-spherical-unit bằng không: chẳng hạn $\hat{\mathbf{r}} \cdot \hat{\boldsymbol{\theta}} = \sin\theta\cos\theta(\cos^2\varphi + \sin^2\varphi) - \cos\theta\sin\theta = 0$. Khi điều này đúng tại mọi điểm, ta có một hệ *tọa độ trực giao*, và cả ba hệ của chương này đều như vậy. Trong một hệ như thế, một bước nhỏ làm thay đổi cả ba tọa độ là
$$ \mathrm{d}\mathbf{r} = h_1\,\mathrm{d}u_1\,\hat{\mathbf{e}}_1 + h_2\,\mathrm{d}u_2\,\hat{\mathbf{e}}_2 + h_3\,\mathrm{d}u_3\,\hat{\mathbf{e}}_3 , $$ {#eq:crv-step}
Các phần vuông góc với nhau, nên theo định lí Pythagoras, chiều dài của bước là
$$ \mathrm{d}\ell^2 = h_1^2\,\mathrm{d}u_1^2 + h_2^2\,\mathrm{d}u_2^2 + h_3^2\,\mathrm{d}u_3^2 . $$ {#eq:crv-step-length}
Ba bước là ba cạnh của một hộp nhỏ có thể tích $\mathrm{d}V = h_1 h_2 h_3\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3$, tức là $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$ và $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$, các phần tử của Chương 4. Bảng sau đặt ba hệ cạnh nhau.

| Hệ | Tọa độ | Hệ số tỉ lệ | Phần tử thể tích |
| --- | --- | --- | --- |
| Descartes | $x$, $y$, $z$ | $1$, $1$, $1$ | $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ |
| Trụ | $s$, $\varphi$, $z$ | $1$, $s$, $1$ | $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$ |
| Cầu | $r$, $\theta$, $\varphi$ | $1$, $r$, $r\sin\theta$ | $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$ |

Đơn vị giúp bạn nhớ các hệ số này. Góc đo bằng radian là một số thuần túy, nên bước $h_\theta\,\mathrm{d}\theta$ chỉ là một chiều dài khi $h_\theta$ là một chiều dài. Quả vậy, $h_\theta = r$ tính bằng mét, và $h_\varphi = r\sin\theta$ cũng thế. Các hệ số tỉ lệ của $r$, $s$ và $z$ là những số thuần túy. Nếu các trục không vuông góc, chẳng hạn hợp với nhau góc $60^\circ$, thì trong @eq:crv-step-length có thêm các số hạng chéo như $2h_1h_2\cos 60^\circ\,\mathrm{d}u_1\,\mathrm{d}u_2$. Khi đó các công thức của những mục sau không còn đúng, và sách này chỉ dùng các hệ trực giao.

::: example ex:crv-earth-step (Hai bước trên Trái Đất)
Một người ở vĩ độ $45^\circ$ B đi một độ vĩ về phía bắc và một độ kinh về phía đông (@fig:crv-earth-step). Coi Trái Đất là một quả cầu bán kính $R = \const{R_E_mean}$. Mỗi bước dài bao nhiêu, và người đó cách điểm xuất phát bao xa?

*Ước lượng.* Một phần tư chu vi, từ xích đạo tới cực, dài khoảng \qty{10000}{km} và ứng với 90 độ, nên một độ về phía bắc dài khoảng \qty{111}{km}. Một độ về phía đông ngắn hơn, phải nhân với $\cos 45^\circ \approx 0{,}7$, khoảng \qty{80}{km}. Hai bước vuông góc với nhau, nên khoảng cách cỡ $\sqrt{111^2 + 80^2} \approx 137$ theo \unit{km}.

*Các bước.* Ở vĩ độ $45^\circ$ B góc cực là $\theta = 45^\circ$. Một độ là $\mathrm{d}\theta = \mathrm{d}\varphi = \pi/180 = \qty{0.017453}{rad}$. Bước về phía bắc là $h_\theta\,\mathrm{d}\theta = R\,\mathrm{d}\theta = \qty{111.20}{km}$, và bước về phía đông là $h_\varphi\,\mathrm{d}\varphi = R\sin\theta\,\mathrm{d}\varphi = \qty{78.63}{km}$.

*Khoảng cách.* Theo @eq:crv-step-length, với $\mathrm{d}r = 0$, khoảng cách là $\sqrt{111{,}20^2 + 78{,}63^2} = \qty{136.2}{km}$.

*Kiểm tra.* Trên Trái Đất, một bước một độ không phải là nhỏ, trong khi công thức coi mảnh mặt đất là phẳng. Cung vòng lớn từ $45^\circ$ B, $0^\circ$ tới $46^\circ$ B, $1^\circ$ Đ dài \qty{135.8}{km}, ngắn hơn 0,3 phần trăm. Mảnh mặt đất bị cong, và ở $46^\circ$ B một độ về phía đông chỉ còn dài \qty{77.24}{km}. Bước càng nhỏ thì chênh lệch càng nhỏ.
:::

::: figure fig:crv-earth-step {fig=f3-09-earth-step width=0.5}
Các đường vĩ tuyến và kinh tuyến cách nhau $15^\circ$ trên một quả địa cầu, với các bước một độ về phía bắc và một độ về phía đông ở $45^\circ$ B vẽ theo tỉ lệ lớn hơn. Bước về phía đông ngắn hơn, bằng bước về phía bắc nhân với $\sin\theta = \cos 45^\circ$, và hai bước vuông góc với nhau.
:::

::: check chk:crv-scale-factors
1. Tìm $h_s$, $h_\varphi$ và $h_z$ của tọa độ trụ từ @eq:crv-scale-factor và @eq:mul-cylindrical.
2. Kiểm tra rằng $\hat{\boldsymbol{\theta}} \cdot \hat{\boldsymbol{\varphi}} = 0$ và $|\hat{\boldsymbol{\theta}}| = 1$ từ @eq:crv-spherical-unit.
3. Tại một điểm trên xích đạo ở kinh độ $0^\circ$, hãy viết $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$ và $\hat{\boldsymbol{\varphi}}$ theo $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$.
4. Ở bán kính \qty{2.0}{m} và $\theta = 30^\circ$, bước $\mathrm{d}\varphi = \qty{0.010}{rad}$ dài bao nhiêu?
:::
