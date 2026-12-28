---
title: Tổng và trục nghiêng
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/08-agm-sum.md
source_hash: "7c47508e"
translator: agent
reviewed_by: ""
---

Mở một cuốn sách hoá học, bạn sẽ gặp ba quả tạ nằm dọc theo $x$, $y$ và $z$. Người ta gọi chúng là các obitan p. Còn trong @tbl:agm-harmonics thì dưới $l = 1$ chỉ có một quả tạ, và bên cạnh nó là hai vành đai. Sách nào đúng? Cả hai. Mỗi bộ được làm bằng những tổng của bộ kia. Phần này cho thấy cách đi từ bộ này sang bộ kia, và việc ấy có ích gì.

## Ba quả tạ

Trong mọi trường hướng về một tâm, ba hàm có $l = 1$ có cùng năng lượng. Vậy mỗi tổng của chúng cũng có năng lượng ấy. Hãy chọn hai tổng sau:
$$ p_x = \frac{Y_1^{-1} - Y_1^{1}}{\sqrt2} = \sqrt{\frac{3}{4\pi}}\;\frac{x}{r} , \qquad p_y = \frac{i\,\bigl(Y_1^{-1} + Y_1^{1}\bigr)}{\sqrt2} = \sqrt{\frac{3}{4\pi}}\;\frac{y}{r} . $$ {#eq:agm-real}
Cùng với $p_z = Y_1^0 = \sqrt{3/4\pi}\,z/r$, chúng làm thành một bộ ba bình đẳng, @fig:agm-real. Hàm nào cũng là hàm thực, và ba trục có quyền như nhau. Ở đây chữ p thay cho $l = 1$, như trong @fig:agm-round-well. Nó không phải là động lượng.

::: figure fig:agm-real {fig=q2-07-real width=1}
Ba hàm thực có $l = 1$. Theo mỗi hướng, độ dài của đoạn thẳng là $|Y|$, và như thế ta được hai quả cầu chạm nhau ở tâm. Hàm dương trong quả cầu đỏ và âm trong quả cầu trắng.
:::

Bạn đã biết bước này từ những con sóng trên đường thẳng. Từ $e^{ikx}$ và $e^{-ikx}$ có thể làm ra một côsin và một sin. Hai sóng đầu thì chạy, hai sóng sau thì đứng. Ở đây cũng vậy: $Y_1^1$ chạy quanh trục, còn $p_x$ đứng yên. Cái giá phải trả là trong $p_x$, $L_z$ không xác định. Phép đo cho $+\hbar$ trong một nửa số lần và $-\hbar$ trong nửa kia, và không bao giờ cho số không. Nhưng $L_x$ thì xác định, và nó bằng không.

Vậy nên dùng bộ nào? Hãy dùng bộ hợp với câu hỏi. Trong một từ trường dọc theo $z$, các trạng thái có $L_z$ xác định giữ được năng lượng riêng của mình. Trong một tinh thể, các nguyên tử lân cận nằm dọc theo $x$, $y$ và $z$. Ở đó, chính các quả tạ là những trạng thái có năng lượng xác định.

Một quả tạ có thể chỉ về hướng bất kì. Gọi $\mathbf{n}$ là một mũi tên dài 1 có các thành phần $n_x$, $n_y$ và $n_z$. Khi đó
$$ p_{\mathbf{n}} = n_x\,p_x + n_y\,p_y + n_z\,p_z = \sqrt{\frac{3}{4\pi}}\;\frac{\mathbf{n}\cdot\mathbf{r}}{r} $$ {#eq:agm-any-axis}
là một quả tạ nằm dọc theo $\mathbf{n}$. Với nó, thành phần của mômen động lượng dọc theo $\mathbf{n}$ bằng không. Ta không cần thêm hàm mới nào. Quay một trạng thái có $l = 1$ thì được một tổng của ba trạng thái có $l = 1$.

## Một cột đầy thì tròn

Giả sử hạt ở một trong ba trạng thái, mỗi trạng thái với cùng xác suất. Bạn hay gặp nó nhất ở hướng nào? Hãy cộng bình phương của ba quả tạ:
$$ p_x^2 + p_y^2 + p_z^2 = \frac{3}{4\pi}\;\frac{x^2 + y^2 + z^2}{r^2} = \frac{3}{4\pi} . $$
Không có hướng nào như thế cả. Các thùy lấp vừa khít chỗ trống của nhau. Điều này đúng cho mọi cột, @fig:agm-full-shell.

::: derivation der:agm-full (Tổng trên một cột)
Hãy quay các trục. Mỗi trạng thái của hệ trục mới là một tổng của $2l + 1$ trạng thái cũ, và ngược lại. Cả hai bộ đều là cơ sở của cùng một không gian $2l + 1$ chiều.

Bây giờ hãy cố định một hướng. Các số $Y_l^{m_l}$ ở hướng này, với mọi $m_l$, là các thành phần của một vectơ trong không gian ấy. Tổng các bình phương là bình phương độ dài của nó. Mà độ dài thì không phụ thuộc vào cơ sở (@sec:brk-basis). Vậy với hệ trục mới, tổng vẫn có giá trị ấy.

Nhưng nhờ quay các trục, bạn đưa được bất kì hướng nào đến chỗ của bất kì hướng nào khác. Vậy tổng như nhau ở mọi hướng. Tích phân của nó trên mọi hướng bằng $2l + 1$, vì mỗi bình phương góp 1. Cả quả cầu có góc khối $4\pi$, nên
$$ \sum_{m_l = -l}^{l} \bigl|Y_l^{m_l}(\theta, \phi)\bigr|^2 = \frac{2l + 1}{4\pi} . $$ {#eq:agm-full}
:::

::: figure fig:agm-full-shell {fig=q2-07-full-shell width=1}
Mật độ của năm trạng thái có $l = 2$ theo góc tính từ trục, xếp chồng lên nhau. Trạng thái nào cũng có đồi và thung lũng. Tổng của chúng thì phẳng.
:::

Các nguyên tử dùng đến quy tắc này. Nếu mỗi trạng thái của một cột đều có đủ electron thì nguyên tử không có thùy nào và không ưu tiên hướng nào. Nó là một quả cầu. Neon và argon là những nguyên tử như thế, và chúng hầu như không liên kết với chất nào. Một nguyên tử còn trống một trạng thái thì có chỗ khuyết ở một hướng, và một nguyên tử bên cạnh có thể bám vào đó. Chương 10 sẽ trở lại chuyện này.

## Nam châm thứ hai

Một electron chạy quanh hạt nhân là một nam châm nhỏ, và độ mạnh của nó dọc theo $z$ tỉ lệ với $L_z$ (@eq:stg-orbital-moment). Trong một từ trường mạnh dần theo $z$, nguyên tử chịu một lực tỉ lệ với $L_z$. Vậy một nam châm loại này phân loại các nguyên tử theo $m_l$. Một chùm có $l = 1$ tách làm ba, và nói chung là làm $2l + 1$ phần. Với mọi $l$ nguyên, số này là số lẻ. Thế mà chùm nguyên tử bạc lại tách làm hai (@sec:stg-experiment). Đến đây bạn thấy điều ấy lạ đến mức nào. Không một chuyển động nào trong không gian làm được như vậy. Chương 9 sẽ bàn tiếp.

Hãy lấy chùm có $m_l = 1$ và đưa nó vào một nam châm thứ hai, nghiêng một góc $\beta$. Cái gì sẽ đi ra?

::: derivation der:agm-tilted (Ba xác suất)
Gọi trục thứ hai là $\mathbf{n} = (\sin\beta,\; 0,\; \cos\beta)$.

*Chùm giữa.* Trạng thái có giá trị bằng không dọc theo $\mathbf{n}$ là quả tạ $p_{\mathbf{n}} = \sin\beta\,p_x + \cos\beta\,p_z$. Trạng thái đi vào là $Y_1^1 = -(p_x + i\,p_y)/\sqrt2$. Tích trong của hai trạng thái là $-\sin\beta/\sqrt2$. Vậy $P_0 = \frac12\sin^2\beta$.

*Hai chùm ngoài.* Ba xác suất cộng lại bằng 1, nên $P_+ + P_- = 1 - \frac12\sin^2\beta = \frac12(1 + \cos^2\beta)$. Giá trị trung bình của thành phần dọc theo $\mathbf{n}$ là $\langle L_x\rangle\sin\beta + \langle L_z\rangle\cos\beta = \hbar\cos\beta$. Vậy $P_+ - P_- = \cos\beta$. Lấy nửa tổng và nửa hiệu, ta được
$$ P_+ = \tfrac14(1 + \cos\beta)^2 , \qquad P_0 = \tfrac12\sin^2\beta , \qquad P_- = \tfrac14(1 - \cos\beta)^2 . $$ {#eq:agm-tilted}
:::

@fig:agm-beam cho thấy ba xác suất. Ở $\beta = 0$, tất cả ở lại chùm trên, đúng như phải thế. Ở $90°$, bạn được $\frac14$, $\frac12$ và $\frac14$. Đó là những con số bạn đã tìm ra bằng ma trận trong @ex:agm-l-one. Ở $180°$, nam châm bị lộn ngược, và mọi nguyên tử đi vào chùm dưới.

::: figure fig:agm-beam {fig=q2-07-beam width=1}
(a) Một chùm có $l = 1$ tách làm ba. Phần trên đi vào một nam châm thứ hai, nghiêng góc $\beta$, và lại tách ra. (b) Các xác suất của @eq:agm-tilted.
:::

::: example ex:agm-two-tilts (Một trạng thái không ai ngờ tới)
Từ nam châm thứ nhất đi ra một chùm có $m_l = 0$ dọc theo $z$. Nam châm thứ hai nghiêng $90°$, tức là nằm dọc theo $x$. Cái gì sẽ đi ra?

*Chùm giữa.* Nó cần trạng thái $p_x$. Trạng thái đi vào là $p_z$. Hai trạng thái này trực giao, nên $P_0 = 0$.

*Hai chùm ngoài.* Không có gì ưu tiên $+x$ hơn $-x$. Vậy mỗi chùm nhận một nửa.

*Đọc kết quả.* Thành phần dọc theo $z$ chắc chắn bằng không. Dọc theo $x$ thì nó không bao giờ bằng không. Nếu bạn hình dung một mũi tên có ba thành phần mà bạn chưa biết, bạn sẽ không ngờ tới điều này. Với góc nghiêng $45°$, chùm giữa nhận $\cos^2 45° = \frac12$.
:::

::: check chk:agm-sum
1. Trong trạng thái $p_y$, phép đo $L_x$ có thể cho những giá trị nào, và mỗi giá trị với xác suất bao nhiêu?
2. Trong ba trạng thái p của một nguyên tử, hai trạng thái đã đầy, còn $p_z$ thì trống. Mật độ có hình dạng gì?
3. Trong @eq:agm-tilted, hãy đặt $\beta = 60°$ và kiểm tra rằng ba xác suất cộng lại bằng 1.
:::
