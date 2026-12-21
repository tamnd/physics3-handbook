---
title: Năm trường
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/03-dvc-examples.md
source_hash: "dd0750c1"
translator: agent
reviewed_by: ""
---

Năm dòng chảy trong một mặt phẳng chứa phần lớn những gì bạn cần để đọc divergence và rôta của bất kì trường nào. Mỗi dòng đủ đơn giản để tính bằng tay, và mỗi dòng phá vỡ một phỏng đoán mà hình vẽ các mũi tên của nó gợi ra. @fig:dvc-five-fields vẽ chúng, cùng với divergence và rôta của mỗi dòng.

::: figure fig:dvc-five-fields {fig=f3-06-five-fields width=1 interactive=flow-builder}
Năm dòng chảy trong một mặt phẳng, mỗi dòng có một hộp nhỏ và một bánh xe cánh gạt nhỏ. (a) Một dòng chảy đều. (b) Một nguồn, $\mathbf{v} = c\,\mathbf{r}$. (c) Một dòng xoáy quanh một đường thẳng, với tốc độ giảm theo $1/r$. (d) Một chuyển động quay như vật rắn, với tốc độ tăng theo $r$. (e) Một dòng trượt, với $v_x$ tăng tỉ lệ với $y$. Dưới mỗi ô, dấu của divergence và của rôta.
:::

| Dòng chảy | $\mathbf{v}$ | $\nabla \cdot \mathbf{v}$ | $(\nabla \times \mathbf{v})_z$ |
| --- | --- | --- | --- |
| đều | $U\,\hat{\mathbf{x}}$ | 0 | 0 |
| nguồn | $c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ | $2c$ | 0 |
| dòng xoáy | $\dfrac{\Gamma}{2\pi}\,\dfrac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2}$ | 0 | 0, trừ trên trục |
| quay như vật rắn | $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ | 0 | $2\Omega$ |
| dòng trượt | $a y\,\hat{\mathbf{x}}$ | 0 | $-a$ |

## Dòng chảy đều và nguồn

Một dòng chảy đều có cùng một mũi tên tại mọi điểm, nên mọi đạo hàm riêng của nó bằng không, và divergence cùng rôta của nó cũng vậy. Mọi hộp cho đi qua đúng bằng lượng nó nhận vào, và mọi bánh xe chịu cùng một lực đẩy trên mọi cánh. Một dòng chảy có thể nhanh mà không có cả hai.

Nguồn $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ của @sec:dvc-sources có divergence $2c$ tại mọi điểm. Rôta của nó là $\partial(cy)/\partial x - \partial(cx)/\partial y = 0$: mỗi cánh tay của một bánh xe cánh gạt bị kéo giãn dọc theo chính nó nhưng không bị quay. Một trường có mọi mũi tên chỉ ra xa một điểm và có độ lớn chỉ phụ thuộc vào khoảng cách tới điểm đó thì không có rôta, dù sự phụ thuộc đó thế nào, vì một vòng kín gồm hai cung và hai đoạn theo bán kính không nhận được gì từ các cung và triệt tiêu trên các đoạn theo bán kính.

## Dòng xoáy và chuyển động quay như vật rắn

Hai dòng chảy (b) và (c) của @fig:dvc-predict đều đi quanh theo các đường tròn. Trong chuyển động quay như vật rắn, mặt phẳng quay như một vật với vận tốc góc $\Omega$, như nước trong một cái xô đặt trên bàn xoay khi nó đã quay theo kịp cái xô. Vận tốc của điểm $\mathbf{r}$ là $\boldsymbol{\Omega} \times \mathbf{r}$, với $\boldsymbol{\Omega} = \Omega\,\hat{\mathbf{z}}$ là $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, và tốc độ là $\Omega r$. Trong dòng xoáy quanh một đường thẳng, tốc độ giảm theo $1/r$, như trong chuyển động xoáy quanh một lỗ thoát ở xa lỗ:
$$ \mathbf{v} = \frac{\Gamma}{2\pi r}\,\hat{\boldsymbol{\theta}} = \frac{\Gamma}{2\pi}\,\frac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2} , $$ {#eq:dvc-vortex}
trong đó $\hat{\boldsymbol{\theta}}$ là vectơ đơn vị dọc theo đường tròn, ngược chiều kim đồng hồ. Hằng số $\Gamma$ là lưu số quanh bất kì đường tròn nào quanh trục: tốc độ $\Gamma/(2\pi r)$ nhân với độ dài $2\pi r$.

::: example ex:dvc-rigid (Sự quay của một vật đang quay)
Tìm rôta của vận tốc $\boldsymbol{\Omega} \times \mathbf{r}$ của một vật rắn quay với vận tốc góc không đổi $\boldsymbol{\Omega}$ quanh một trục đi qua gốc tọa độ. Áp dụng cho không khí đứng yên trên mặt đất, quay cùng Trái Đất mỗi vòng trong một ngày sao, $T = \qty{86164.09}{s}$.

*Ước lượng.* Một bánh xe cánh gạt gắn vào vật quay cùng với vật, với $\Omega$. Theo @eq:dvc-paddle rôta bằng hai lần sự quay của bánh xe, nên nó sẽ là $2\boldsymbol{\Omega}$.

*Rôta.* Với $\boldsymbol{\Omega} = (\Omega_x, \Omega_y, \Omega_z)$, các thành phần của $\boldsymbol{\Omega} \times \mathbf{r}$ theo @eq:vec-cross-components là
$$ v_x = \Omega_y z - \Omega_z y , \qquad v_y = \Omega_z x - \Omega_x z , \qquad v_z = \Omega_x y - \Omega_y x . $$
Theo @eq:dvc-curl, thành phần $x$ của rôta là
$$ \frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z} = \Omega_x - (-\Omega_x) = 2\Omega_x , $$
và hai thành phần kia suy ra bằng cách xoay vòng các chữ cái: $2\Omega_y$ và $2\Omega_z$. Vậy
$$ \nabla \times (\boldsymbol{\Omega} \times \mathbf{r}) = 2\boldsymbol{\Omega} , $$ {#eq:dvc-curl-rotation}
tại mọi điểm của vật, và mỗi thành phần $v_x$ chỉ phụ thuộc vào $y$ và $z$, nên divergence bằng không.

*Trái Đất.* Vận tốc góc của Trái Đất là $\Omega = 2\pi/T = \qty{7.2921e-5}{rad/s}$, nên rôta của vận tốc của không khí đứng yên trên mặt đất, nhìn từ không gian, là $2\Omega = \qty{1.4584e-4}{s^{-1}}$, dọc theo trục của Trái Đất. Một bàn xoay quay với \qty{3.5}{rad/s} có rôta \qty{7.0}{s^{-1}}.

*Kiểm tra.* Quanh một đường tròn bán kính $r$ quanh trục, tốc độ là $\Omega r$ và lưu số là $2\pi r \cdot \Omega r = 2\Omega \cdot \pi r^2$: lưu số trên một đơn vị diện tích là $2\Omega$ với một đường tròn có kích thước bất kì.
:::

Rôta của dòng xoáy có một số hạng từ $v_y = (\Gamma/2\pi)\,x/r^2$ và một số hạng từ $v_x = -(\Gamma/2\pi)\,y/r^2$. Quy tắc đạo hàm của thương cho
$$ \frac{\partial}{\partial x}\,\frac{x}{x^2 + y^2} + \frac{\partial}{\partial y}\,\frac{y}{x^2 + y^2} = \frac{y^2 - x^2}{r^4} + \frac{x^2 - y^2}{r^4} = 0 , $$
cũng hai số hạng đã cho divergence bằng không của tia nước trong @sec:dvc-sources. Vậy dòng xoáy không có rôta ở bất kì đâu trừ trên trục của nó, nơi công thức không có giá trị. Các đường dòng của nó là những đường tròn, nước đi vòng quanh, và một bánh xe cánh gạt nhỏ ở ngoài trục không quay. Bánh xe bị mang đi quanh tâm, nhưng mặt bánh xe gần tâm hơn chuyển động nhanh hơn mặt xa, điều này làm nó quay lùi một lượng bằng lượng mà chỗ cong của đường đi làm nó quay tới. Một vòng kín không bao quanh trục có lưu số bằng không, và mọi vòng kín bao quanh trục một lần đều có lưu số $\Gamma$: toàn bộ rôta của dòng xoáy nằm trên trục.

@fig:dvc-paddles theo dõi một bánh xe đi quanh cả hai dòng chảy. Trong chuyển động quay như vật rắn, bánh xe hướng về tâm cùng một cánh suốt vòng, như Mặt Trăng hướng về Trái Đất: nó quay một vòng sau mỗi lần đi quanh tâm. Trong dòng xoáy, dấu trên cánh luôn chỉ cùng một hướng, như kim la bàn trên một chiếc xe chạy quanh một vòng xuyến. Vậy câu trả lời cho các câu hỏi của phần Dự đoán là: trong (b), bánh xe không quay; trong (c), nó quay ngược chiều kim đồng hồ, theo dòng chảy; và trong (a), nơi các đường dòng thẳng, nó cũng quay, vì dòng chảy ở một phía của bánh xe nhanh hơn ở phía kia. Độ cong của các đường dòng không quyết định rôta.

::: figure fig:dvc-paddles {fig=f3-06-paddles width=1}
Một bánh xe cánh gạt được mang đi quanh tâm một vòng trong hai dòng chảy, vẽ tại tám thời điểm với một dấu trên một cánh. (a) Quay như vật rắn: dấu quay một vòng khi bánh xe đi quanh một vòng. (b) Dòng xoáy của @eq:dvc-vortex: dấu giữ nguyên hướng, và bánh xe đi vòng quanh mà không quay.
:::

Một dòng xoáy thật có một lõi. Gần trục của chuyển động xoáy trên một lỗ thoát, ma sát làm nước quay như một vật rắn, và xa hơn tốc độ giảm theo $1/r$. Mô hình này, dòng xoáy Rankine, có rôta $2\Omega$ bên trong lõi bán kính $a$ và bằng không bên ngoài. Lưu số của nó quanh một đường tròn bán kính $r$ tăng theo $2\Omega \cdot \pi r^2$ bên trong lõi và giữ ở $\Gamma = 2\pi a^2\Omega$ bên ngoài, như @fig:dvc-rankine cho thấy. Một hạt tiêu ở ngoài lõi, cách trục của một lỗ thoát \qty{2.0}{cm}, đi vòng với \qty{0.10}{m/s} cho $\Gamma = 2\pi(\qty{0.020}{m})(\qty{0.10}{m/s}) = \qty{0.0126}{m^2/s}$; ở \qty{4.0}{cm} hạt đi vòng với một nửa tốc độ đó.

::: figure fig:dvc-rankine {fig=f3-06-rankine width=1}
Dòng xoáy Rankine, với một lõi bán kính $a$. (a) Tốc độ theo khoảng cách tới trục: nó tăng theo $r$ bên trong lõi và giảm theo $1/r$ bên ngoài. (b) Rôta theo khoảng cách: $2\Omega$ bên trong lõi và bằng không bên ngoài.
:::

## Dòng trượt

Dòng trượt $\mathbf{v} = a y\,\hat{\mathbf{x}}$ có các đường dòng thẳng, song song với $x$, và một tốc độ tăng theo phương ngang chúng. Divergence của nó là $\partial(ay)/\partial x = 0$, và rôta của nó là $-\partial(ay)/\partial y = -a$. Nó làm một bánh xe quay theo chiều kim đồng hồ khi $a > 0$, như dòng sông của @ex:dvc-river gần bờ phải. Một dòng trượt nửa là quay và nửa là kéo giãn: một hình vuông chất lưu nhỏ quay với $-a/2$ và bị kéo dọc theo một đường chéo và nén dọc theo đường chéo kia, điều này làm nó nghiêng thành một hình thoi.

::: example ex:dvc-shear (Mật ong giữa hai tấm phẳng)
Một lớp mật ong dày $d = \qty{2.0}{mm}$ nằm giữa hai tấm phẳng. Tấm trên chuyển động với $U = \qty{5.0}{mm/s}$ dọc theo $x$, và tấm dưới đứng yên. Mật ong dính vào cả hai tấm, và vận tốc của nó tăng tỉ lệ với độ cao $y$ phía trên tấm dưới. Tìm divergence và rôta của dòng chảy, và tốc độ cùng chu kì quay của một hạt cườm nhỏ nằm trong mật ong.

*Ước lượng.* Tốc độ thay đổi \qty{5}{mm/s} trên \qty{2}{mm}, một độ trượt vài lần mỗi giây; một hạt cườm quay với một nửa giá trị đó, cỡ một vòng trong vài giây.

*Dòng chảy.* Vận tốc là $\mathbf{v} = (U/d)\,y\,\hat{\mathbf{x}}$, một dòng trượt với $a = U/d = \qty{2.5}{s^{-1}}$. Divergence của nó bằng không, và theo bảng, rôta của nó là
$$ (\nabla \times \mathbf{v})_z = -\frac{U}{d} = \qty{-2.5}{s^{-1}} . $$
*Hạt cườm.* Một hạt cườm nhỏ quay cùng với mật ong quanh nó, với một nửa rôta theo @eq:dvc-paddle: $\omega = \qty{-1.25}{rad/s}$, theo chiều kim đồng hồ khi nhìn với $x$ sang phải và $y$ lên trên trang giấy. Nó quay một vòng trong
$$ T = \frac{2\pi}{|\omega|} = \frac{2\pi}{\qty{1.25}{rad/s}} = \qty{5.03}{s} . $$
*Kiểm tra.* Đỉnh của hạt cườm chuyển động cùng với mật ong phía trên nó, nhanh hơn đáy, nên hạt cườm lăn về phía trước trên chính đáy của nó, theo chiều kim đồng hồ khi nhìn với tấm trên chuyển động sang phải. Tốc độ quay không phụ thuộc vào vị trí của hạt cườm trong lớp, vì rôta như nhau ở mọi nơi.
:::

::: check chk:dvc-examples
1. Một dòng chảy có $\mathbf{v} = \Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}) + c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. Tìm divergence và rôta của nó. Phác họa các đường dòng của nó.
2. Chuyển động xoáy quanh một lỗ thoát có $\Gamma = \qty{0.0126}{m^2/s}$ bên ngoài lõi. Tìm tốc độ của nước ở cách trục \qty{6.0}{cm}, và lưu số quanh một hình vuông cạnh \qty{1.0}{cm} có tâm cách trục \qty{6.0}{cm}.
3. Trong năm dòng chảy, dòng nào có đường dòng cong mà không có rôta, và dòng nào có đường dòng thẳng mà có rôta?
:::
