---
title: Trường có thế
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/02-lsi-conservative.md
source_hash: "6eb98d8f"
translator: agent
reviewed_by: ""
---

Để tính công của trọng lực lên người đi bộ, bạn chỉ cần hai độ cao, không cần biết lối đi. Với chiếc hộp trên sàn, bạn phải biết từng mét của đường đi. Loại trường thứ nhất giúp bạn tính toán nhẹ đi rất nhiều, nên bạn cần nhận ra nó khi gặp. Ở đây chúng ta đi tìm các trường này, và hóa ra chúng chính là các gradient của Chương 5.

## Ba đường đi trong hai trường

Lấy hai trường trong mặt phẳng và ba đường đi từ O $= (0, 0)$ tới P $= (1, 2)$. Trong @fig:lsi-two-fields, $C_1$ là đường thẳng và $C_2$ là parabol của @ex:lsi-parabola. Đường $C_3$ đi dọc theo trục $x$ tới $(1, 0)$ rồi đi lên P.

::: figure fig:lsi-two-fields {fig=f3-07-two-fields width=1}
Ba đường đi từ O tới P: đường thẳng $C_1$, parabol $C_2$ và hai chặng $C_3$. (a) Trong trường $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, tích phân đường bằng 2 trên mỗi đường đi. (b) Trong trường xoáy $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, nó bằng 0 trên $C_1$, $2/3$ trên $C_2$ và 2 trên $C_3$.
:::

Trong trường thứ nhất, $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, bạn đã biết từ @ex:lsi-parabola rằng tích phân đường bằng 2 trên $C_2$. Trên $C_1$, lấy $\mathbf{r} = t\,\hat{\mathbf{x}} + 2t\,\hat{\mathbf{y}}$. Khi đó $\mathbf{F} \cdot \mathbf{r}' = 4t^2 + 2t^2$, và tích phân bằng 2. Trên $C_3$, chặng thứ nhất có $y = 0$, nên $F_x = 0$ và chặng đó cho 0. Chặng thứ hai có $x = 1$ và $F_y = 1$, nên cho $1 \times 2 = 2$. Cả ba đường đi đều cho 2.

Trong trường xoáy, $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$, trường trên $C_1$ vuông góc với đường đi tại mỗi điểm, và tích phân bằng 0. Trên $C_2$, hàm dưới dấu tích phân là $-2t^2 + 4t^2$, và tích phân bằng $2/3$. Trên $C_3$, chặng thứ nhất cho 0 và chặng thứ hai cho $1 \times 2 = 2$. Ba đường đi, ba giá trị.

## Độ giảm của thế

Trường thứ nhất có một điểm đặc biệt: nó là một gradient, $\mathbf{F} = \nabla\varphi$ với $\varphi = x^2 y$. Dọc theo một đường đi bất kì $\mathbf{r}(t)$, quy tắc đạo hàm hàm hợp của @eq:grd-rate-path cho tốc độ thay đổi của $\varphi$ dọc theo đường đi:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\varphi\bigl(\mathbf{r}(t)\bigr) = \nabla\varphi \cdot \mathbf{r}'(t) . $$
Vế phải là hàm dưới dấu tích phân của @eq:lsi-parametric. Vì vậy bạn lấy tích phân của một đạo hàm, và kết quả là độ thay đổi của $\varphi$ giữa hai đầu:
$$ \int_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = \varphi(\mathrm{B}) - \varphi(\mathrm{A}) . $$ {#eq:lsi-gradient-theorem}
Đường đi giữa A và B đã biến mất khỏi kết quả. Với $\varphi = x^2 y$, độ thay đổi là $\varphi(\mathrm{P}) - \varphi(\mathrm{O}) = 2 - 0 = 2$, đúng giá trị bạn đã tìm được trên cả ba đường đi.

Một lực có thế có $\mathbf{F} = -\nabla U$ theo @eq:grd-force-potential. Khi đó công của nó từ A tới B là
$$ W = U(\mathrm{A}) - U(\mathrm{B}) , $$ {#eq:lsi-work-potential}
độ giảm của thế năng giữa hai đầu. Với $U = mgz$, đây chính là @eq:lsi-gravity-work. Một trường có **tính độc lập với đường đi** khi tích phân đường giữa hai điểm bất kì như nhau trên mọi đường đi nối hai điểm đó. Mọi gradient đều có tính chất này.

Một vòng kín bắt đầu và kết thúc tại cùng một điểm, nên với một gradient, hai giá trị của @eq:lsi-gradient-theorem triệt tiêu nhau:
$$ \oint_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = 0 . $$ {#eq:lsi-closed-zero}
Vòng tròn trên dấu tích phân cho biết đường đi là đường kín. Từng bước riêng lẻ không nhất thiết cho không. Trên một số phần của vòng kín, trường đẩy theo chiều chuyển động, còn trên các phần khác, nó cản chuyển động. Chỉ có tổng bằng không, như trong @fig:lsi-closed-loop.

::: figure fig:lsi-closed-loop {fig=f3-07-closed-loop width=1}
Một vòng kín trong một trường có thế. (a) Đường tròn bán kính 0,6 quanh $(1, 1)$, đi ngược chiều kim đồng hồ từ S, trong trường $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$. Vòng vẽ nét liền (màu nhấn) ở nơi $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} > 0$, và nét đứt ở nơi tích này âm. (b) Công cộng dần theo góc $t$ quanh vòng: lên tới 0,44, xuống tới $-2{,}41$, rồi trở lại 0 tại $t = 2\pi$.
:::

"Mọi đường đi đều cho cùng một giá trị" và "mọi vòng kín đều cho giá trị không" là hai cách nói của cùng một điều. Đi từ A tới B theo một đường rồi trở về theo đường khác, bạn được một vòng kín. Vòng kín cho hiệu của hai đường đi, nên nó cho giá trị không khi và chỉ khi hai đường đi cho kết quả bằng nhau. Trong @fig:lsi-two-fields b, hãy đi ra theo $C_3$ và trở về theo $C_1$. Vòng kín này cho $2 - 0 = 2$, nên trường xoáy không phải là một gradient.

## Tìm thế

Một gradient có tính độc lập với đường đi. Điều ngược lại cũng đúng, và nó chỉ cho bạn cách tìm thế. Cho một trường $\mathbf{F}$ có tính độc lập với đường đi. Cố định một điểm O, và gọi $\varphi(\mathrm{Q})$ là tích phân đường từ O tới Q, trên một đường đi bất kì. Một bước ngắn từ Q dọc theo $x$ làm $\varphi$ tăng thêm $F_x\,\mathrm{d}x$, nên $\partial\varphi/\partial x = F_x$, và tương tự với $y$ và $z$. Khi đó $\nabla\varphi = \mathbf{F}$, nên trường là một gradient. Đường đi nào cũng được, vậy hãy chọn đường làm cho tích phân dễ tính, chẳng hạn hai chặng dọc theo các trục trong @fig:lsi-potential-legs.

::: figure fig:lsi-potential-legs {fig=f3-07-potential-legs width=0.8}
Tìm thế của $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ dọc theo hai chặng tới điểm Q $= (1{,}2; 1{,}5)$. Trên trục $x$, trường hướng theo $y$ và chặng thứ nhất cho 0. Trên chặng thứ hai $F_y = 1{,}44$, và chặng đó cho $1{,}44 \times 1{,}5 = 2{,}16$. Các đường mảnh là các đường đồng mức của $\varphi = x^2 y$, và các mũi tên vuông góc với chúng.
:::

::: example ex:lsi-find-potential (Thế từ hai chặng)
Tìm một thế $\varphi$ của $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ với $\varphi(0, 0) = 0$, bằng tích phân đường dọc theo hai chặng.

*Ước lượng.* Trường tăng theo bình phương của khoảng cách tới O, nên $\varphi$ tăng theo lập phương. Dự đoán một hàm dạng $x^2 y$ là hợp lí.

*Các chặng.* Đi từ O dọc theo trục $x$ tới $(X, 0)$, rồi đi lên $(X, Y)$, như trong @fig:lsi-potential-legs. Trên chặng thứ nhất $y = 0$ và $\mathrm{d}\boldsymbol{\ell} = \hat{\mathbf{x}}\,\mathrm{d}x$, nên hàm dưới dấu tích phân là $F_x = 0$. Trên chặng thứ hai $x = X$ và $\mathrm{d}\boldsymbol{\ell} = \hat{\mathbf{y}}\,\mathrm{d}y$, với hàm dưới dấu tích phân $F_y = X^2$.

*Thế.* Tổng là
$$ \varphi(X, Y) = 0 + \int_0^Y X^2\,\mathrm{d}y = X^2 Y . $$
Tại Q $= (1{,}2; 1{,}5)$ ta được $1{,}44 \times 1{,}5 = 2{,}16$.

*Kiểm tra.* $\partial(x^2y)/\partial x = 2xy = F_x$ và $\partial(x^2y)/\partial y = x^2 = F_y$.
:::

Cách này chỉ dùng được khi trường có tính độc lập với đường đi. Với trường xoáy, hai chặng này cho $\varphi(X, Y) = XY$. Đi theo thứ tự ngược lại, lên dọc trục $y$ trước rồi mới đi ngang, bạn được $-XY$. Hai đáp số khác nhau nghĩa là không có thế.

## Một phép thử trong mặt phẳng

Bạn không thể thử mọi đường đi, nhưng bạn có thể thử ngay trên trường. Giả sử $\mathbf{F} = F_x\,\hat{\mathbf{x}} + F_y\,\hat{\mathbf{y}}$ là một gradient, với $F_x = \partial\varphi/\partial x$ và $F_y = \partial\varphi/\partial y$. Hai đạo hàm hỗn hợp bậc hai của $\varphi$ bằng nhau, nên
$$ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} = 0 . $$ {#eq:lsi-curl-test}
Với $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, vế trái là $2x - 2x = 0$. Với trường xoáy, nó là $1 - (-1) = 2$, nên trường xoáy không qua được phép thử và không có thế. Vế trái của @eq:lsi-curl-test là thành phần $z$ của rôta của $\mathbf{F}$ trong Chương 6.

Trường không qua được phép thử thì không phải là gradient. Trường qua được phép thử là một gradient nếu miền không có lỗ: @eq:lsi-curl-test phải đúng tại mọi điểm của miền. Chương 8 chứng minh điều này bằng định lí Green. Chỉ một lỗ cũng đủ làm kết luận này sai. Trường của một dây dẫn thẳng dài dọc theo $z$, có dạng
$$ \mathbf{F} = \frac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2} , $$ {#eq:lsi-wire-field}
qua được phép thử tại mọi điểm trừ gốc tọa độ, nơi nó không xác định. Quanh đường tròn đơn vị $\mathbf{r} = \cos t\,\hat{\mathbf{x}} + \sin t\,\hat{\mathbf{y}}$, trường là $-\sin t\,\hat{\mathbf{x}} + \cos t\,\hat{\mathbf{y}} = \mathbf{r}'(t)$. Vì vậy $\mathbf{F} \cdot \mathbf{r}' = 1$, và vòng kín cho $2\pi$ chứ không cho giá trị không. @fig:lsi-wire-loops cho thấy vòng kín này và một vòng kín thứ hai không đi quanh dây dẫn.

::: figure fig:lsi-wire-loops {fig=f3-07-wire-loops width=1 interactive=loop-test}
Trường của @eq:lsi-wire-field, với dây dẫn tại gốc tọa độ (chấm). Phép thử @eq:lsi-curl-test cho 0 tại mọi điểm trừ gốc tọa độ. (a) Vòng kín $C_1$ quanh dây dẫn, và vòng kín $C_2$ bên cạnh nó, cả hai đều ngược chiều kim đồng hồ. (b) Tích phân đường cộng dần quanh mỗi vòng theo góc: với $C_1$, tích phân tăng đều tới $2\pi$; với $C_2$, nó lên rồi xuống và kết thúc ở 0.
:::

::: example ex:lsi-wire-test (Phép thử và một lỗ)
Với trường của @eq:lsi-wire-field, (a) kiểm tra @eq:lsi-curl-test tại các điểm ngoài gốc tọa độ, và (b) giải thích vì sao trong @fig:lsi-wire-loops tích phân quanh vòng kín $C_2$ bằng không, còn quanh $C_1$ thì khác không.

*Ước lượng.* Trường đi vòng quanh gốc tọa độ, giống như trường xoáy, nên một vòng kín quanh gốc tọa độ hẳn cho một giá trị khác không.

*Phép thử.* Với $r^2 = x^2 + y^2$, quy tắc đạo hàm của một thương cho
$$ \frac{\partial F_y}{\partial x} = \frac{r^2 - 2x^2}{r^4} = \frac{y^2 - x^2}{r^4} , \qquad \frac{\partial F_x}{\partial y} = \frac{-r^2 + 2y^2}{r^4} = \frac{y^2 - x^2}{r^4} , $$
và hiệu của chúng bằng không tại mọi điểm có $r \neq 0$.

*Các vòng kín.* Hình tròn bên trong $C_2$ không có lỗ: trường và các đạo hàm của trường xác định tại mọi điểm. Trên hình tròn đó, trường là một gradient, và theo @eq:lsi-closed-zero tích phân bằng không. Hình tròn bên trong $C_1$ có một lỗ là gốc tọa độ, nơi trường không xác định. Khi đó phép thử không cho kết luận gì. Trong tọa độ cực, $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \mathrm{d}\theta$, độ thay đổi của góc cực. Đi một vòng theo $C_1$, góc tăng thêm $2\pi$. Đi một vòng theo $C_2$, góc lệch sang bên này rồi sang bên kia, và trở lại giá trị ban đầu.

*Kiểm tra.* Góc cực $\theta$ là một thế trên mọi miền không bao quanh gốc tọa độ. Trên một miền bao quanh gốc, nó không thể là thế, vì sau một vòng nó đã tăng thêm $2\pi$ tại cùng một điểm.
:::

::: check chk:lsi-conservative
1. Cho lực $\mathbf{F} = -\nabla U$ với $U = \qty{5.0}{J}$ tại A và $U = \qty{2.0}{J}$ tại B. Tìm công của lực từ A tới B, và từ B trở về A.
2. Thử trường $\mathbf{F} = y^2\,\hat{\mathbf{x}} + 2xy\,\hat{\mathbf{y}}$ bằng @eq:lsi-curl-test, và tìm một thế.
3. Một trường qua được @eq:lsi-curl-test tại mỗi điểm của mặt phẳng trừ một điểm. Tích phân đường của nó quanh mọi vòng kín có nhất thiết bằng không không?
:::
