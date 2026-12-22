---
title: Hệ số tỉ lệ
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/02-crv-scale-factors.md
source_hash: "3ed8ba6b"
translator: agent
reviewed_by: ""
---

Một bước của một tọa độ không phải lúc nào cũng là một bước một mét. Trên một bản đồ có các đường vĩ tuyến và kinh tuyến, một bước một độ về phía bắc luôn dài khoảng \qty{111}{km}, nhưng một bước một độ về phía đông dài \qty{111}{km} ở xích đạo và bằng không ở cực. Các phần tử thể tích của Chương 4 cho thấy cùng điều đó trong không gian: phần tử cầu có các cạnh $\mathrm{d}r$, $r\,\mathrm{d}\theta$ và $r\sin\theta\,\mathrm{d}\varphi$ (@eq:mul-spherical-element). Mục này đặt tên cho các thừa số đứng trước các bước, tìm chúng cho mỗi hệ từ vectơ vị trí, và dùng chúng để tìm các vectơ đơn vị của không gian.

## Độ dài của một bước nhỏ

Gọi $u_1$, $u_2$ và $u_3$ là ba tọa độ của một hệ, để vị trí $\mathbf{r}(u_1, u_2, u_3)$ là một hàm của chúng. Khi $u_1$ tăng một lượng nhỏ $\mathrm{d}u_1$ và hai tọa độ kia giữ cố định, điểm di chuyển một đoạn $(\partial\mathbf{r}/\partial u_1)\,\mathrm{d}u_1$. Độ dài của đoạn đó là $h_1\,\mathrm{d}u_1$, với
$$ h_i = \left|\frac{\partial\mathbf{r}}{\partial u_i}\right| , \qquad \hat{\mathbf{e}}_i = \frac{1}{h_i}\,\frac{\partial\mathbf{r}}{\partial u_i} . $$ {#eq:crv-scale-factor}
Số $h_i$ là *hệ số tỉ lệ* của tọa độ $u_i$: độ dài của bước trên một đơn vị của tọa độ. Vectơ đơn vị $\hat{\mathbf{e}}_i$ chỉ theo cách điểm di chuyển khi $u_i$ tăng và hai tọa độ kia giữ nguyên.

Lấy tọa độ cầu, @eq:mul-spherical, với $\mathbf{r} = (r\sin\theta\cos\varphi, r\sin\theta\sin\varphi, r\cos\theta)$. Ba đạo hàm là
$$ \frac{\partial\mathbf{r}}{\partial r} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) , \quad \frac{\partial\mathbf{r}}{\partial\theta} = r\,(\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) , \quad \frac{\partial\mathbf{r}}{\partial\varphi} = r\sin\theta\,(-\sin\varphi, \cos\varphi, 0) . $$
Các vectơ trong ngoặc có độ dài 1, vì $\sin^2 + \cos^2 = 1$ hai lần trong mỗi vectơ. Vậy các hệ số tỉ lệ là $h_r = 1$, $h_\theta = r$ và $h_\varphi = r\sin\theta$, và các ngoặc là các vectơ đơn vị:
$$ \hat{\mathbf{r}} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta) , \quad \hat{\boldsymbol{\theta}} = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) , \quad \hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi, 0) . $$ {#eq:crv-spherical-unit}
Cũng các bước đó cho tọa độ trụ, @eq:mul-cylindrical, cho $h_s = 1$, $h_\varphi = s$ và $h_z = 1$, với $\hat{\mathbf{s}} = (\cos\varphi, \sin\varphi, 0)$, vectơ $\hat{\boldsymbol{\varphi}}$ của @eq:crv-spherical-unit, và $\hat{\mathbf{z}}$ (@fig:crv-unit-vectors). Với $x$, $y$ và $z$ cả ba hệ số tỉ lệ đều bằng 1.

::: figure fig:crv-unit-vectors {fig=f3-09-unit-vectors width=1}
Các vectơ đơn vị địa phương tại một điểm $P$. (a) Tọa độ trụ: $\hat{\mathbf{s}}$ ra xa trục $z$, $\hat{\boldsymbol{\varphi}}$ quanh trục, và $\hat{\mathbf{z}}$. (b) Tọa độ cầu: $\hat{\mathbf{r}}$ ra xa gốc, $\hat{\boldsymbol{\theta}}$ dọc theo kinh tuyến ra xa trục $+z$, và $\hat{\boldsymbol{\varphi}}$ quanh trục. Vectơ $\hat{\boldsymbol{\varphi}}$ của hai hệ là cùng một vectơ.
:::

Trên Trái Đất, với $z$ dọc theo trục hướng tới Bắc Cực, $\hat{\mathbf{r}}$ chỉ lên trên, $\hat{\boldsymbol{\theta}}$ chỉ về phía nam, vì $\theta$ tăng khi ra xa Bắc Cực, và $\hat{\boldsymbol{\varphi}}$ chỉ về phía đông. Một trường hướng về phía bắc có phần $\theta$ âm. Góc $\varphi$ là kinh độ trong cả hai hệ; khoảng cách $s$ tới trục là $r\sin\theta$, bán kính của vòng vĩ tuyến.

## Tọa độ trực giao

Các tích vô hướng của ba vectơ của @eq:crv-spherical-unit bằng không: chẳng hạn $\hat{\mathbf{r}} \cdot \hat{\boldsymbol{\theta}} = \sin\theta\cos\theta(\cos^2\varphi + \sin^2\varphi) - \cos\theta\sin\theta = 0$. Các hệ có tính chất này tại mọi điểm là *tọa độ trực giao*, và cả ba hệ của chương này đều trực giao. Trong một hệ như vậy, một bước nhỏ làm thay đổi cả ba tọa độ là
$$ \mathrm{d}\mathbf{r} = h_1\,\mathrm{d}u_1\,\hat{\mathbf{e}}_1 + h_2\,\mathrm{d}u_2\,\hat{\mathbf{e}}_2 + h_3\,\mathrm{d}u_3\,\hat{\mathbf{e}}_3 , $$ {#eq:crv-step}
và vì các phần vuông góc với nhau, định lí Pythagoras cho độ dài của nó:
$$ \mathrm{d}\ell^2 = h_1^2\,\mathrm{d}u_1^2 + h_2^2\,\mathrm{d}u_2^2 + h_3^2\,\mathrm{d}u_3^2 . $$ {#eq:crv-step-length}
Ba bước căng ra một hộp nhỏ có thể tích $\mathrm{d}V = h_1 h_2 h_3\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3$, tức là $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$ và $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$, các phần tử của Chương 4. Bảng gom ba hệ lại.

| Hệ | Tọa độ | Hệ số tỉ lệ | Phần tử thể tích |
| --- | --- | --- | --- |
| Descartes | $x$, $y$, $z$ | $1$, $1$, $1$ | $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ |
| Trụ | $s$, $\varphi$, $z$ | $1$, $s$, $1$ | $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$ |
| Cầu | $r$, $\theta$, $\varphi$ | $1$, $r$, $r\sin\theta$ | $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$ |

Hệ số tỉ lệ mang đơn vị. Một góc là một số thuần túy, đo bằng radian, nên bước $h_\theta\,\mathrm{d}\theta$ là một độ dài chỉ khi $h_\theta$ là một độ dài: $h_\theta = r$ tính bằng mét, và $h_\varphi = r\sin\theta$ cũng vậy. Các hệ số tỉ lệ của $r$, $s$ và $z$ là các số thuần túy. Một hệ không trực giao, chẳng hạn một hệ có các trục hợp với nhau $60^\circ$, có các số hạng chéo như $2h_1h_2\cos 60^\circ\,\mathrm{d}u_1\,\mathrm{d}u_2$ trong @eq:crv-step-length, và không có công thức nào của các mục sau; sách này chỉ dùng các hệ trực giao.

::: example ex:crv-earth-step (Hai bước trên Trái Đất)
Một người đi bộ ở vĩ độ $45^\circ$ B đi một độ vĩ về phía bắc và một độ kinh về phía đông (@fig:crv-earth-step). Coi Trái Đất là một quả cầu bán kính $R = \const{R_E_mean}$. Mỗi bước dài bao nhiêu, và người đó cách điểm xuất phát bao xa?

*Ước lượng.* Một phần tư chu vi, từ xích đạo tới cực, dài khoảng \qty{10000}{km} và trải 90 độ, nên một độ về phía bắc dài khoảng \qty{111}{km}. Một độ về phía đông ngắn hơn, theo thừa số $\cos 45^\circ \approx 0{,}7$, khoảng \qty{80}{km}. Hai bước vuông góc cho khoảng $\sqrt{111^2 + 80^2} \approx 137$ theo \unit{km}.

*Các bước.* Ở vĩ độ $45^\circ$ B góc cực là $\theta = 45^\circ$. Một độ là $\mathrm{d}\theta = \mathrm{d}\varphi = \pi/180 = \qty{0.017453}{rad}$. Bước về phía bắc là $h_\theta\,\mathrm{d}\theta = R\,\mathrm{d}\theta = \qty{111.20}{km}$, và bước về phía đông là $h_\varphi\,\mathrm{d}\varphi = R\sin\theta\,\mathrm{d}\varphi = \qty{78.63}{km}$.

*Khoảng cách.* Theo @eq:crv-step-length, với $\mathrm{d}r = 0$, khoảng cách là $\sqrt{111{,}20^2 + 78{,}63^2} = \qty{136.2}{km}$.

*Kiểm tra.* Một bước một độ không nhỏ trên Trái Đất, và công thức coi mảnh mặt đất là phẳng. Cung vòng lớn từ điểm xuất phát, $45^\circ$ B và $0^\circ$, tới điểm cuối, $46^\circ$ B và $1^\circ$ Đ, dài \qty{135.8}{km}, ngắn hơn 0,3 phần trăm: ở $46^\circ$ B một độ về phía đông chỉ dài \qty{77.24}{km}, và mảnh mặt đất bị cong. Hiệu số nhỏ dần khi các bước nhỏ đi.
:::

::: figure fig:crv-earth-step {fig=f3-09-earth-step width=0.5}
Các đường vĩ tuyến và kinh tuyến cách nhau $15^\circ$ trên một quả địa cầu, với các bước một độ về phía bắc và một độ về phía đông ở $45^\circ$ B vẽ theo tỉ lệ lớn hơn. Bước về phía đông ngắn hơn theo thừa số $\sin\theta = \cos 45^\circ$, và hai bước vuông góc với nhau.
:::

::: check chk:crv-scale-factors
1. Tìm $h_s$, $h_\varphi$ và $h_z$ của tọa độ trụ từ @eq:crv-scale-factor và @eq:mul-cylindrical.
2. Kiểm tra rằng $\hat{\boldsymbol{\theta}} \cdot \hat{\boldsymbol{\varphi}} = 0$ và $|\hat{\boldsymbol{\theta}}| = 1$ từ @eq:crv-spherical-unit.
3. $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$ và $\hat{\boldsymbol{\varphi}}$ tại một điểm trên xích đạo của Trái Đất ở kinh độ $0^\circ$ là gì, theo $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$?
4. Ở bán kính \qty{2.0}{m} và $\theta = 30^\circ$, bước $\mathrm{d}\varphi = \qty{0.010}{rad}$ dài bao nhiêu?
:::
