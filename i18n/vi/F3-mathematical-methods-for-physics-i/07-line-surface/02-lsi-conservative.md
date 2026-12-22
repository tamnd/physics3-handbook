---
title: Trường có thế
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/02-lsi-conservative.md
source_hash: "a388dce4"
translator: agent
reviewed_by: ""
---

Công của trọng lực lên người đi bộ không phụ thuộc vào lối đi, còn công của ma sát thì có. Ở đây chúng ta tìm những trường cho cùng một công trên mọi đường đi, và chúng ta chỉ ra rằng chúng là các gradient của Chương 5.

## Ba đường đi trong hai trường

Lấy hai trường trong mặt phẳng và ba đường đi từ O $= (0, 0)$ tới P $= (1, 2)$. Các đường đi là đường thẳng $C_1$, parabol $C_2$ của @ex:lsi-parabola, và đường đi $C_3$ dọc theo trục $x$ tới $(1, 0)$ rồi đi lên P. @fig:lsi-two-fields cho thấy chúng.

::: figure fig:lsi-two-fields {fig=f3-07-two-fields width=1}
Ba đường đi từ O tới P: đường thẳng $C_1$, parabol $C_2$ và hai chặng $C_3$. (a) Trong trường $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, tích phân đường bằng 2 trên mỗi đường đi. (b) Trong trường xoáy $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, nó bằng 0 trên $C_1$, $2/3$ trên $C_2$ và 2 trên $C_3$.
:::

Trong trường thứ nhất, $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, tích phân đường bằng 2 trên $C_2$ theo @ex:lsi-parabola. Trên $C_1$, lấy $\mathbf{r} = t\,\hat{\mathbf{x}} + 2t\,\hat{\mathbf{y}}$: khi đó $\mathbf{F} \cdot \mathbf{r}' = 4t^2 + 2t^2$, với tích phân bằng 2. Trên $C_3$, chặng thứ nhất có $y = 0$, nên $F_x = 0$ và chặng đó cho 0. Chặng thứ hai có $x = 1$ và $F_y = 1$, và nó cho $1 \times 2 = 2$. Cả ba đường đi đều cho 2.

Trong trường xoáy, $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, trường trên $C_1$ vuông góc với đường đi tại mỗi điểm, và tích phân bằng 0. Trên $C_2$, hàm dưới dấu tích phân là $-2t^2 + 4t^2$, với tích phân $2/3$. Trên $C_3$, chặng thứ nhất cho 0 và chặng thứ hai cho $1 \times 2 = 2$. Ba đường đi cho ba giá trị.

## Độ giảm của thế

Trường thứ nhất là một gradient: $\mathbf{F} = \nabla\varphi$ với $\varphi = x^2 y$. Dọc theo một đường đi bất kì $\mathbf{r}(t)$, quy tắc đạo hàm hàm hợp của @eq:grd-rate-path cho tốc độ thay đổi của $\varphi$ dọc theo đường đi:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\varphi\bigl(\mathbf{r}(t)\bigr) = \nabla\varphi \cdot \mathbf{r}'(t) . $$
Vế phải là hàm dưới dấu tích phân của @eq:lsi-parametric. Vì vậy tích phân đường là tích phân của một đạo hàm, và nó cho độ thay đổi của $\varphi$ giữa hai đầu:
$$ \int_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = \varphi(\mathrm{B}) - \varphi(\mathrm{A}) . $$ {#eq:lsi-gradient-theorem}
Đường đi giữa A và B không có mặt trong kết quả. Với $\varphi = x^2 y$, $\varphi(\mathrm{P}) - \varphi(\mathrm{O}) = 2 - 0 = 2$, giá trị trên mỗi đường đi trong ba đường.

Một lực suy ra từ thế năng có $\mathbf{F} = -\nabla U$ theo @eq:grd-force-potential. Khi đó công của nó từ A tới B là
$$ W = U(\mathrm{A}) - U(\mathrm{B}) , $$ {#eq:lsi-work-potential}
độ giảm của thế năng giữa hai đầu. Với $U = mgz$, đây là @eq:lsi-gravity-work. Công không phụ thuộc vào đường đi. Đây là **tính độc lập với đường đi**: một trường có tính chất này khi tích phân đường giữa hai điểm bất kì là như nhau trên mọi đường đi giữa chúng.

Một vòng kín bắt đầu và kết thúc tại cùng một điểm, nên với một gradient, hai giá trị của @eq:lsi-gradient-theorem triệt tiêu nhau:
$$ \oint_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = 0 . $$ {#eq:lsi-closed-zero}
Vòng tròn trên dấu tích phân đánh dấu một đường cong kín. Tích phân không bằng không ở từng bước. Trên một số phần của vòng kín, trường giúp chuyển động, và trên các phần khác nó chống lại chuyển động, và các phần triệt tiêu nhau, như trong @fig:lsi-closed-loop.

::: figure fig:lsi-closed-loop {fig=f3-07-closed-loop width=1}
Một vòng kín trong một trường có thế. (a) Đường tròn bán kính 0,6 quanh $(1, 1)$, đi ngược chiều kim đồng hồ từ S, trong trường $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$. Ở nơi $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} > 0$, vòng vẽ nét liền (màu nhấn), và ở nơi nó âm, vòng vẽ nét đứt. (b) Công cộng dần theo góc $t$ quanh vòng: lên tới 0,44, xuống tới $-2{,}41$, rồi trở lại 0 tại $t = 2\pi$.
:::

Hai phát biểu là một. Nếu tích phân là như nhau trên mọi đường đi từ A tới B, thì vòng đi từ A tới B trên một đường và trở về trên đường kia cho không. Nếu mọi vòng kín đều cho không, hai đường đi từ A tới B cho cùng một giá trị. Trong @fig:lsi-two-fields b, đường đi $C_3$ đi ra và $C_1$ trở về là một vòng kín với tích phân $2 - 0 = 2$, nên trường xoáy không phải là một gradient.

## Tìm thế

Điều ngược lại cũng đúng. Cho một trường $\mathbf{F}$ có tính độc lập với đường đi. Cố định một điểm O, và định nghĩa $\varphi(\mathrm{Q})$ là tích phân đường từ O tới Q, trên một đường đi bất kì. Một bước ngắn từ Q dọc theo $x$ thêm $F_x\,\mathrm{d}x$ vào $\varphi$, nên $\partial\varphi/\partial x = F_x$, và điều tương tự đúng dọc theo $y$ và $z$. Khi đó $\nabla\varphi = \mathbf{F}$: trường là một gradient. Điều này cũng cho bạn biết cách tìm $\varphi$. Hãy lấy tích phân dọc theo một đường đi làm cho tích phân dễ tính, như hai chặng dọc theo các trục của @fig:lsi-potential-legs.

::: figure fig:lsi-potential-legs {fig=f3-07-potential-legs width=0.8}
Thế của $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ tìm được dọc theo hai chặng tới điểm Q $= (1{,}2; 1{,}5)$. Trên trục $x$, trường hướng theo $y$ và chặng thứ nhất cho 0. Trên chặng thứ hai $F_y = 1{,}44$, và chặng đó cho $1{,}44 \times 1{,}5 = 2{,}16$. Các đường mảnh là các đường đồng mức của $\varphi = x^2 y$, và các mũi tên cắt chúng theo một góc vuông.
:::

::: example ex:lsi-find-potential (Thế từ hai chặng)
Tìm một thế $\varphi$ của $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ với $\varphi(0, 0) = 0$, bằng tích phân đường dọc theo hai chặng.

*Ước lượng.* Trường tăng theo bình phương của khoảng cách tới O, nên $\varphi$ tăng theo lập phương. Một phỏng đoán dạng $x^2 y$ có cỡ đúng.

*Các chặng.* Đi từ O dọc theo trục $x$ tới $(X, 0)$, rồi đi lên $(X, Y)$, như trong @fig:lsi-potential-legs. Trên chặng thứ nhất $y = 0$ và $\mathrm{d}\boldsymbol{\ell} = \hat{\mathbf{x}}\,\mathrm{d}x$, nên hàm dưới dấu tích phân là $F_x = 0$. Trên chặng thứ hai $x = X$ và $\mathrm{d}\boldsymbol{\ell} = \hat{\mathbf{y}}\,\mathrm{d}y$, với hàm dưới dấu tích phân $F_y = X^2$.

*Thế.* Tổng là
$$ \varphi(X, Y) = 0 + \int_0^Y X^2\,\mathrm{d}y = X^2 Y . $$
Tại Q $= (1{,}2; 1{,}5)$ điều này cho $1{,}44 \times 1{,}5 = 2{,}16$.

*Kiểm tra.* $\partial(x^2y)/\partial x = 2xy = F_x$ và $\partial(x^2y)/\partial y = x^2 = F_y$.
:::

Cách dựng này chỉ cho một thế nếu trường có tính độc lập với đường đi. Với trường xoáy, nó cho $\varphi(X, Y) = XY$ dọc theo các chặng này, nhưng dọc theo các chặng theo thứ tự kia, đi lên trục $y$ trước rồi đi ngang, nó cho $-XY$. Hai đáp số nghĩa là không có thế.

## Một phép thử trong mặt phẳng

Bạn không thể thử mọi đường đi. Một phép thử trên chính trường thì nhanh hơn. Cho $\mathbf{F} = F_x\,\hat{\mathbf{x}} + F_y\,\hat{\mathbf{y}}$ là một gradient, $F_x = \partial\varphi/\partial x$ và $F_y = \partial\varphi/\partial y$. Các đạo hàm hỗn hợp bậc hai của $\varphi$ bằng nhau, nên
$$ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} = 0 . $$ {#eq:lsi-curl-test}
Với $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, vế trái là $2x - 2x = 0$. Với trường xoáy, nó là $1 - (-1) = 2$, nên trường xoáy không qua được phép thử và không có thế. Chương 6 gọi vế trái của @eq:lsi-curl-test là thành phần $z$ của rôta của $\mathbf{F}$.

Phép thử là điều kiện cần. Nó cũng là điều kiện đủ trên một miền không có lỗ: nếu @eq:lsi-curl-test đúng tại mỗi điểm của một miền như vậy, trường là một gradient ở đó. Chương 8 cho chứng minh, với định lí Green. Một lỗ phá vỡ điều này. Trường của một dây dẫn thẳng dài dọc theo $z$, có dạng
$$ \mathbf{F} = \frac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2} , $$ {#eq:lsi-wire-field}
qua được phép thử tại mỗi điểm trừ gốc tọa độ, nơi nó không xác định. Quanh đường tròn đơn vị $\mathbf{r} = \cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$, trường là $-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}} = \mathbf{r}'(t)$, nên $\mathbf{F} \cdot \mathbf{r}' = 1$, và vòng kín cho $2\pi$, không phải không. @fig:lsi-wire-loops cho thấy vòng kín này và một vòng kín thứ hai không đi quanh dây dẫn.

::: figure fig:lsi-wire-loops {fig=f3-07-wire-loops width=1 interactive=loop-test}
Trường của @eq:lsi-wire-field, với dây dẫn tại gốc tọa độ (chấm). Phép thử @eq:lsi-curl-test của nó cho 0 tại mỗi điểm trừ gốc tọa độ. (a) Vòng kín $C_1$ quanh dây dẫn, và vòng kín $C_2$ bên cạnh nó, cả hai đều ngược chiều kim đồng hồ. (b) Tích phân đường cộng dần quanh mỗi vòng theo góc: $C_1$ tăng đều tới $2\pi$, và $C_2$ lên rồi xuống và kết thúc tại 0.
:::

::: example ex:lsi-wire-test (Phép thử và một lỗ)
Với trường của @eq:lsi-wire-field, (a) kiểm tra @eq:lsi-curl-test ở xa gốc tọa độ, và (b) giải thích vì sao vòng kín $C_2$ của @fig:lsi-wire-loops cho không còn $C_1$ thì không.

*Ước lượng.* Trường đi quanh gốc tọa độ, như trường xoáy, nên một vòng kín quanh gốc tọa độ phải cho một giá trị khác không.

*Phép thử.* Với $r^2 = x^2 + y^2$, quy tắc đạo hàm của một thương cho
$$ \frac{\partial F_y}{\partial x} = \frac{r^2 - 2x^2}{r^4} = \frac{y^2 - x^2}{r^4} , \qquad \frac{\partial F_x}{\partial y} = \frac{-r^2 + 2y^2}{r^4} = \frac{y^2 - x^2}{r^4} , $$
và hiệu bằng không tại mỗi điểm có $r \neq 0$.

*Các vòng kín.* Quanh $C_2$, trường và các đạo hàm của nó xác định tại mỗi điểm bên trong vòng, một hình tròn không có lỗ. Trên hình tròn đó trường là một gradient, và @eq:lsi-closed-zero cho không. Bên trong $C_1$ là gốc tọa độ, nơi trường không xác định, và không có thế nào trên một miền bao quanh nó. Trong tọa độ cực, $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \mathrm{d}\theta$, độ thay đổi của góc cực. Góc tăng thêm $2\pi$ sau một vòng quanh gốc tọa độ, và trở lại giá trị ban đầu của nó quanh $C_2$.

*Kiểm tra.* Góc cực $\theta$ là một thế trên mọi miền không bao quanh gốc tọa độ. Nó không thể là một thế trên một miền bao quanh gốc, vì nó nhảy một lượng $2\pi$ sau một vòng.
:::

::: check chk:lsi-conservative
1. Một lực là $\mathbf{F} = -\nabla U$ với $U = \qty{5.0}{J}$ tại A và $U = \qty{2.0}{J}$ tại B. Tìm công của lực từ A tới B, và từ B trở về A.
2. Thử trường $\mathbf{F} = y^2\,\hat{\mathbf{x}} + 2xy\,\hat{\mathbf{y}}$ bằng @eq:lsi-curl-test, và tìm một thế.
3. Một trường qua được @eq:lsi-curl-test tại mỗi điểm của mặt phẳng trừ một điểm. Tích phân đường của nó quanh mọi vòng kín có nhất thiết bằng không không?
:::
