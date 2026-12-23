---
title: Năm trường
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/03-dvc-examples.md
source_hash: "8a92ba30"
translator: agent
reviewed_by: ""
---

Nhìn hình vẽ các mũi tên, ta dễ đoán vội. Các mũi tên tỏa ra thì chắc phải có nguồn, các mũi tên chạy vòng tròn thì chắc phải có rôta. Bạn đã thấy phỏng đoán thứ nhất sai với tia nước, và phỏng đoán thứ hai sẽ sai trong mục này. Cách chữa là nắm chắc một vài dòng chảy mẫu. Năm dòng chảy của @fig:dvc-five-fields chứa phần lớn những gì bạn cần để đọc divergence và rôta của bất kì trường nào, và mỗi dòng đều đủ đơn giản để tính bằng tay.

::: figure fig:dvc-five-fields {fig=f3-06-five-fields width=1 interactive=flow-builder}
Năm dòng chảy trong một mặt phẳng, mỗi dòng có một hộp nhỏ và một bánh xe cánh gạt nhỏ. (a) Một dòng chảy đều. (b) Một nguồn, $\mathbf{v} = c\,\mathbf{r}$. (c) Một dòng xoáy quanh một đường thẳng, với tốc độ giảm theo $1/r$. (d) Một chuyển động quay như vật rắn, với tốc độ tăng theo $r$. (e) Một dòng trượt, với $v_x$ tăng tỉ lệ với $y$. Dưới mỗi hình là dấu của divergence và của rôta.
:::

| Dòng chảy | $\mathbf{v}$ | $\nabla \cdot \mathbf{v}$ | $(\nabla \times \mathbf{v})_z$ |
| --- | --- | --- | --- |
| đều | $U\,\hat{\mathbf{x}}$ | 0 | 0 |
| nguồn | $c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ | $2c$ | 0 |
| dòng xoáy | $\dfrac{\Gamma}{2\pi}\,\dfrac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2}$ | 0 | 0, trừ trên trục |
| quay như vật rắn | $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ | 0 | $2\Omega$ |
| dòng trượt | $a y\,\hat{\mathbf{x}}$ | 0 | $-a$ |

## Dòng chảy đều và nguồn

Một dòng chảy đều có cùng một mũi tên tại mọi điểm, nên mọi đạo hàm riêng bằng không, và divergence cùng rôta cũng vậy. Ở mọi hộp, lượng ra bằng lượng vào, và ở mọi bánh xe, các cánh chịu lực đẩy như nhau. Một dòng chảy có thể nhanh mà không có divergence cũng không có rôta.

Nguồn $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ của @sec:dvc-sources có divergence $2c$ tại mọi điểm. Rôta của nó là $\partial(cy)/\partial x - \partial(cx)/\partial y = 0$: nước kéo mỗi cánh tay của bánh xe theo chiều dài của cánh tay chứ không làm nó quay. Điều này cũng đúng cho mọi trường có các mũi tên chỉ thẳng ra xa một điểm, với độ lớn chỉ phụ thuộc vào khoảng cách tới điểm đó. Để thấy vì sao, hãy lấy một vòng kín gồm hai cung tròn và hai đoạn theo bán kính. Hai cung không đóng góp gì, vì trường vuông góc với chúng, còn hai đoạn theo bán kính triệt tiêu nhau. Vậy rôta bằng không, dù độ lớn phụ thuộc vào khoảng cách theo cách nào.

## Dòng xoáy và chuyển động quay như vật rắn

Hai dòng chảy (b) và (c) của @fig:dvc-predict đều chảy theo các đường tròn. Dòng (c) là chuyển động quay như vật rắn: cả mặt phẳng quay như một vật với vận tốc góc $\Omega$. Nước trong một cái xô đặt trên bàn xoay chuyển động như vậy khi nó đã quay kịp cái xô. Vận tốc của điểm $\mathbf{r}$ là $\boldsymbol{\Omega} \times \mathbf{r}$. Với $\boldsymbol{\Omega} = \Omega\,\hat{\mathbf{z}}$, vận tốc đó bằng $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, và tốc độ là $\Omega r$. Dòng (b) là một dòng xoáy quanh một đường thẳng. Tốc độ giảm theo $1/r$, như trong chuyển động xoáy quanh lỗ thoát, ở những chỗ không quá gần lỗ:
$$ \mathbf{v} = \frac{\Gamma}{2\pi r}\,\hat{\boldsymbol{\theta}} = \frac{\Gamma}{2\pi}\,\frac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2} , $$ {#eq:dvc-vortex}
trong đó $\hat{\boldsymbol{\theta}}$ là vectơ đơn vị dọc theo đường tròn, ngược chiều kim đồng hồ. Hằng số $\Gamma$ là lưu số quanh bất kì đường tròn nào quanh trục: tốc độ $\Gamma/(2\pi r)$ nhân với độ dài $2\pi r$.

::: example ex:dvc-rigid (Sự quay của một vật đang quay)
Một vật rắn quay với vận tốc góc không đổi $\boldsymbol{\Omega}$ quanh một trục đi qua gốc tọa độ. Tìm rôta của vận tốc $\boldsymbol{\Omega} \times \mathbf{r}$. Áp dụng kết quả cho không khí đứng yên trên mặt đất, quay cùng Trái Đất mỗi ngày sao một vòng, $T = \qty{86164.09}{s}$.

*Ước lượng.* Một bánh xe cánh gạt gắn vào vật quay cùng với vật, với tốc độ góc $\Omega$. Theo @eq:dvc-paddle, rôta gấp đôi vận tốc góc của bánh xe, nên nó phải là $2\boldsymbol{\Omega}$.

*Rôta.* Với $\boldsymbol{\Omega} = (\Omega_x, \Omega_y, \Omega_z)$, các thành phần của $\boldsymbol{\Omega} \times \mathbf{r}$ theo @eq:vec-cross-components là
$$ v_x = \Omega_y z - \Omega_z y , \qquad v_y = \Omega_z x - \Omega_x z , \qquad v_z = \Omega_x y - \Omega_y x . $$
Theo @eq:dvc-curl, thành phần $x$ của rôta là
$$ \frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z} = \Omega_x - (-\Omega_x) = 2\Omega_x , $$
và hai thành phần kia suy ra bằng cách xoay vòng các chữ cái: $2\Omega_y$ và $2\Omega_z$. Vậy
$$ \nabla \times (\boldsymbol{\Omega} \times \mathbf{r}) = 2\boldsymbol{\Omega} , $$ {#eq:dvc-curl-rotation}
tại mọi điểm của vật. Divergence bằng không, vì $v_x$ không phụ thuộc $x$, $v_y$ không phụ thuộc $y$ và $v_z$ không phụ thuộc $z$.

*Trái Đất.* Vận tốc góc của Trái Đất là $\Omega = 2\pi/T = \qty{7.2921e-5}{rad/s}$, nên với người quan sát từ không gian, rôta của vận tốc của không khí đứng yên trên mặt đất là $2\Omega = \qty{1.4584e-4}{s^{-1}}$, dọc theo trục của Trái Đất. Một bàn xoay quay với tốc độ góc \qty{3.5}{rad/s} có rôta \qty{7.0}{s^{-1}}.

*Kiểm tra.* Quanh một đường tròn bán kính $r$ quanh trục, tốc độ là $\Omega r$ và lưu số là $2\pi r \cdot \Omega r = 2\Omega \cdot \pi r^2$. Lưu số trên một đơn vị diện tích là $2\Omega$, với đường tròn lớn hay nhỏ cũng vậy.
:::

Rôta của dòng xoáy có một số hạng từ $v_y = (\Gamma/2\pi)\,x/r^2$ và một số hạng từ $v_x = -(\Gamma/2\pi)\,y/r^2$. Theo quy tắc đạo hàm của thương, ta được
$$ \frac{\partial}{\partial x}\,\frac{x}{x^2 + y^2} + \frac{\partial}{\partial y}\,\frac{y}{x^2 + y^2} = \frac{y^2 - x^2}{r^4} + \frac{x^2 - y^2}{r^4} = 0 , $$
chính là hai số hạng đã triệt tiêu nhau khi ta tính divergence của tia nước trong @sec:dvc-sources. Vậy dòng xoáy không có rôta ở bất kì đâu trừ trên trục, nơi công thức không có giá trị. Nước chảy thành vòng tròn, vậy mà một bánh xe cánh gạt nhỏ đặt ngoài trục lại không quay.

Sao lại như vậy? Có hai tác dụng lên một bánh xe bị nước đưa đi vòng quanh. Đường đi cong làm nó quay tới. Nhưng phía bánh xe gần tâm được nước đẩy nhanh hơn phía xa tâm, và điều này làm nó quay lùi đúng bằng chừng ấy. Một vòng kín không bao quanh trục có lưu số bằng không, còn mọi vòng kín bao quanh trục một lần đều có lưu số $\Gamma$. Toàn bộ rôta của dòng xoáy nằm trên trục.

@fig:dvc-paddles theo dõi một bánh xe đi một vòng trong mỗi dòng chảy. Trong chuyển động quay như vật rắn, luôn chỉ một cánh hướng về tâm, giống như Mặt Trăng luôn hướng một mặt về Trái Đất. Mỗi lần đi quanh tâm một vòng, bánh xe quay một vòng. Trong dòng xoáy, cánh có đánh dấu luôn chỉ cùng một hướng, như kim la bàn trong một chiếc xe chạy quanh vòng xuyến.

Bây giờ hãy so với câu trả lời của bạn ở phần Dự đoán. Ở (b), bánh xe không quay. Ở (c), nó quay ngược chiều kim đồng hồ, theo dòng chảy. Ở (a), các đường dòng thẳng mà bánh xe vẫn quay, vì dòng chảy ở phía này của bánh xe nhanh hơn ở phía kia. Đường dòng cong hay thẳng không quyết định rôta.

::: figure fig:dvc-paddles {fig=f3-06-paddles width=1}
Một bánh xe cánh gạt được mang đi quanh tâm một vòng trong hai dòng chảy, vẽ tại tám thời điểm với một dấu trên một cánh. (a) Quay như vật rắn: dấu quay một vòng khi bánh xe đi quanh một vòng. (b) Dòng xoáy của @eq:dvc-vortex: dấu giữ nguyên hướng, và bánh xe đi vòng quanh mà không quay.
:::

Trong một dòng xoáy thật, tốc độ không thể tăng mãi khi đến gần trục. Dòng xoáy thật có một lõi. Gần trục của chuyển động xoáy trên lỗ thoát, ma sát làm nước quay như một vật rắn, còn ra xa hơn thì tốc độ giảm theo $1/r$. Mô hình này gọi là dòng xoáy Rankine (@fig:dvc-rankine). Rôta của nó bằng $2\Omega$ bên trong lõi bán kính $a$ và bằng không bên ngoài. Lưu số quanh một đường tròn bán kính $r$ tăng theo $2\Omega \cdot \pi r^2$ bên trong lõi và giữ nguyên giá trị $\Gamma = 2\pi a^2\Omega$ bên ngoài.

Bạn có thể đo $\Gamma$ bằng một hạt tiêu. Giả sử một hạt ở ngoài lõi, cách trục của lỗ thoát \qty{2.0}{cm}, đi vòng quanh với tốc độ \qty{0.10}{m/s}. Khi đó $\Gamma = 2\pi(\qty{0.020}{m})(\qty{0.10}{m/s}) = \qty{0.0126}{m^2/s}$. Ở cách trục \qty{4.0}{cm}, tốc độ của hạt còn một nửa.

::: figure fig:dvc-rankine {fig=f3-06-rankine width=1}
Dòng xoáy Rankine, với một lõi bán kính $a$. (a) Tốc độ theo khoảng cách tới trục: nó tăng theo $r$ bên trong lõi và giảm theo $1/r$ bên ngoài. (b) Rôta theo khoảng cách: $2\Omega$ bên trong lõi và bằng không bên ngoài.
:::

## Dòng trượt

Lấy tay đẩy ngang lá bài trên cùng của một cỗ bài, mỗi lá sẽ trượt đi một chút trên lá bên dưới. Chất lưu chuyển động như vậy tạo thành một dòng trượt. Dòng trượt $\mathbf{v} = a y\,\hat{\mathbf{x}}$ có các đường dòng thẳng, song song với $x$, và tốc độ tăng dần từ đường này sang đường kia. Divergence của nó là $\partial(ay)/\partial x = 0$, và rôta là $-\partial(ay)/\partial y = -a$. Khi $a > 0$, nó làm bánh xe quay theo chiều kim đồng hồ, như dòng sông của @ex:dvc-river gần bờ phải. Một dòng trượt nửa là quay, nửa là kéo giãn. Một hình vuông chất lưu nhỏ quay với tốc độ góc $-a/2$, đồng thời bị kéo dọc theo một đường chéo và bị nén dọc theo đường chéo kia, nên nó nghiêng thành hình thoi.

::: example ex:dvc-shear (Mật ong giữa hai tấm phẳng)
Một lớp mật ong dày $d = \qty{2.0}{mm}$ nằm giữa hai tấm phẳng. Tấm trên chuyển động với tốc độ $U = \qty{5.0}{mm/s}$ dọc theo $x$, và tấm dưới đứng yên. Mật ong dính vào cả hai tấm, và vận tốc của nó tỉ lệ với độ cao $y$ so với tấm dưới. Tìm divergence và rôta của dòng chảy. Một hạt cườm nhỏ lơ lửng trong mật ong. Tìm tốc độ góc và chu kì quay của nó.

*Ước lượng.* Tốc độ thay đổi \qty{5}{mm/s} trên \qty{2}{mm}, nên rôta có độ lớn cỡ vài đơn vị $\mathrm{s^{-1}}$. Hạt cườm quay với tốc độ góc bằng một nửa giá trị đó, cỡ một vòng trong vài giây.

*Dòng chảy.* Vận tốc là $\mathbf{v} = (U/d)\,y\,\hat{\mathbf{x}}$, một dòng trượt với $a = U/d = \qty{2.5}{s^{-1}}$. Divergence của nó bằng không, và theo bảng, rôta của nó là
$$ (\nabla \times \mathbf{v})_z = -\frac{U}{d} = \qty{-2.5}{s^{-1}} . $$
*Hạt cườm.* Một hạt cườm nhỏ quay cùng với mật ong quanh nó, với tốc độ góc bằng một nửa rôta theo @eq:dvc-paddle: $\omega = \qty{-1.25}{rad/s}$, theo chiều kim đồng hồ khi nhìn với $x$ sang phải và $y$ lên trên trang giấy. Nó quay một vòng trong
$$ T = \frac{2\pi}{|\omega|} = \frac{2\pi}{\qty{1.25}{rad/s}} = \qty{5.03}{s} . $$
*Kiểm tra.* Đỉnh của hạt cườm chuyển động cùng với lớp mật ong phía trên, nhanh hơn đáy của nó. Khi tấm trên đi sang phải, điều này làm hạt cườm quay theo chiều kim đồng hồ, đúng như dấu của rôta. Tốc độ quay không phụ thuộc vào vị trí của hạt cườm trong lớp mật ong, vì rôta như nhau ở mọi nơi.
:::

::: check chk:dvc-examples
1. Một dòng chảy có $\mathbf{v} = \Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}) + c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. Tìm divergence và rôta của nó. Phác họa các đường dòng của nó.
2. Chuyển động xoáy quanh một lỗ thoát có $\Gamma = \qty{0.0126}{m^2/s}$ bên ngoài lõi. Tìm tốc độ của nước ở cách trục \qty{6.0}{cm}, và lưu số quanh một hình vuông cạnh \qty{1.0}{cm} có tâm cách trục \qty{6.0}{cm}.
3. Trong năm dòng chảy, dòng nào có đường dòng cong mà không có rôta, và dòng nào có đường dòng thẳng mà có rôta?
:::
