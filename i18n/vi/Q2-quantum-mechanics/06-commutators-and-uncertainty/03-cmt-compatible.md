---
title: Những đại lượng có thể cùng xác định
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/03-cmt-compatible.md
source_hash: "78a8f9df"
translator: agent
reviewed_by: ""
---

Một electron trong không gian trống có thể có động lượng xác định. Khi đó năng lượng của nó là $p^2/2m$, cũng xác định. Hãy nhốt electron vào một chiếc hộp, thì ở trạng thái thấp nhất chỉ còn năng lượng là xác định. Động lượng của nó hướng sang phải hoặc sang trái, mỗi bên một nửa. Vậy ở nơi này năng lượng và động lượng có thể cùng xác định, còn ở nơi kia thì không. Có thể biết trước điều ấy mà không cần xem từng trạng thái không? Giao hoán tử cho ta biết.

## Một cơ sở cho hai đại lượng

Một đại lượng có giá trị chắc chắn ở các vectơ riêng của nó, và chỉ ở đó. Để hai đại lượng cùng xác định, trạng thái phải là vectơ riêng của cả hai toán tử. Trong trường hợp tốt nhất, có đủ những trạng thái như thế để làm thành cả một cơ sở. Khi đó hai đại lượng gọi là **các đại lượng quan sát được tương thích**.

Trong một cơ sở như vậy, cả hai bảng chỉ có số trên đường chéo. Hai bảng loại này giao hoán, vì tích của chúng nhân số với số, theo thứ tự nào cũng được. Vậy giao hoán tử của hai đại lượng tương thích bằng không. Chiều ngược lại mới là chiều có ích, và nó cũng đúng.

::: theorem thm:cmt-common (Cơ sở chung) {lean="none: Mathlib has the theorem for commuting diagonalizable operators; the box for this handbook is not written yet"}
Hai đại lượng quan sát được có các toán tử $\hat{A}$ và $\hat{B}$ có một cơ sở chung gồm các vectơ riêng khi và chỉ khi
$$ [\hat{A}, \hat{B}] = 0 . $$ {#eq:cmt-compatible}
:::

::: derivation der:cmt-common (Từ số không đến cơ sở chung)
Lấy một vectơ riêng của đại lượng thứ nhất, $\hat{A}\,\lvert a\rangle = a\,\lvert a\rangle$. Cho $\hat{B}$ tác dụng lên nó, rồi hỏi $\hat{A}$ làm gì với kết quả. Hai toán tử giao hoán, nên
$$ \hat{A}\,\bigl(\hat{B}\,\lvert a\rangle\bigr) = \hat{B}\,\hat{A}\,\lvert a\rangle = a\,\bigl(\hat{B}\,\lvert a\rangle\bigr) . $$
$\hat{B}\,\lvert a\rangle$ lại ứng với giá trị $a$. $\hat{B}$ không bao giờ dẫn ra khỏi các trạng thái có cùng một giá trị của $A$.

*Một trạng thái cho giá trị này.* Nếu chỉ có một trạng thái ứng với $a$, thì $\hat{B}\,\lvert a\rangle$ phải là một bội của nó, $b\,\lvert a\rangle$. Vậy $\lvert a\rangle$ cũng là vectơ riêng của $\hat{B}$, và không còn gì phải làm.

*Nhiều trạng thái cho giá trị này.* Nếu có hai trạng thái trở lên ứng với $a$, thì các tổng của chúng cũng ứng với $a$. Gộp lại, chúng lấp đầy một mặt phẳng hay một không gian lớn hơn. $\hat{B}$ biến không gian này thành chính nó. Vậy bên trong không gian ấy, $\hat{B}$ là một bảng Hermite nhỏ hơn. Một bảng như thế có một cơ sở gồm các vectơ riêng. Chúng là vectơ riêng của $\hat{B}$, và vì nằm trong không gian ấy, tất cả đều có giá trị $a$. Hãy làm như vậy với mỗi giá trị của $A$, và bạn có cơ sở chung.
:::

Chứng minh này viết cho những bảng hữu hạn. Với những đại lượng như $\hat{p}$, chữ "cơ sở" cần sự cẩn thận của @sec:brk-continuous, nhưng kết quả vẫn thế.

Bây giờ trở lại với electron. Trong không gian trống, $\hat{H} = \hat{p}^2/2m$ giao hoán với $\hat{p}$. Các sóng phẳng là cơ sở chung. Trong một chiếc hộp hay trên một lò xo, $[\hat{H}, \hat{p}] = i\hbar\,U'(\hat{x})$ khác không, và không có cơ sở chung. Có lực thì không được.

::: example ex:cmt-three-wells (Ba giếng thành một hàng)
Một electron có thể ngồi trong một trong ba giếng giống nhau, xếp thành một hàng. Nó chui hầm giữa hai giếng cạnh nhau. Với một đơn vị thích hợp, và tính từ năng lượng của một giếng, bảng của năng lượng là
$$ \hat{H} = \begin{pmatrix} 0 & -1 & 0 \\ -1 & 0 & -1 \\ 0 & -1 & 0 \end{pmatrix} , \qquad \hat{M} = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix} . $$
$\hat{M}$ là chiếc gương, nó đổi chỗ giếng đầu và giếng cuối. Hãy tìm các trạng thái chung.

*Giao hoán tử.* $\hat{M}$ ở bên trái đổi chỗ hai hàng ngoài của $\hat{H}$, còn $\hat{M}$ ở bên phải đổi chỗ hai cột ngoài. Cả hai đều cho các hàng $(0, -1, 0)$, $(-1, 0, -1)$ và $(0, -1, 0)$. Vậy $[\hat{H}, \hat{M}] = 0$, và có một cơ sở chung.

*Các trạng thái.* Gương có giá trị $+1$ với các danh sách $(u, v, u)$ và $-1$ với $(u, 0, -u)$. Loại thứ hai chỉ là một trạng thái duy nhất, $(1, 0, -1)/\sqrt2$. $\hat{H}$ biến nó thành ba số không, nên năng lượng của nó là 0. Với loại thứ nhất, $\hat{H}$ cho $(-v, -2u, -v)$. Danh sách này phải bằng $E\,(u, v, u)$. Vậy $-v = Eu$ và $-2u = Ev$, tức là $E^2 = 2$. Các trạng thái là $(1, \sqrt2, 1)/2$ với $E = -\sqrt2$ và $(1, -\sqrt2, 1)/2$ với $E = +\sqrt2$.

@fig:cmt-three-wells vẽ ba trạng thái ấy. Ta đã không cần đến một phương trình bậc ba. Gương đã phân loại các trạng thái trước khi ta bắt đầu.
:::

::: figure fig:cmt-three-wells {fig=q2-06-three-wells width=1}
Các trạng thái chung của năng lượng và gương với ba giếng thành một hàng. Các cột là biên độ ứng với ba giếng. Đơn vị của năng lượng là độ lớn của các số nằm cạnh đường chéo, và $M$ là giá trị của gương.
:::

Hãy nhìn lại @der:sst-parity. Các trạng thái của một giếng có gương ở chính giữa thì chẵn hoặc lẻ. Đó chính là định lí này, áp dụng cho năng lượng và gương. Một mức chỉ có một trạng thái thì phải có một giá trị của gương.

## Tên gọi của các trạng thái

Trong ví dụ vừa rồi, riêng năng lượng đã đủ để phân biệt các trạng thái. Thường thì không đủ. Hãy đặt bốn giếng giống nhau vào bốn đỉnh của một hình vuông, electron chui hầm dọc theo bốn cạnh. Ở đây có hai chiếc gương: $\hat{M}_1$ đổi trái với phải, và $\hat{M}_2$ đổi trên với dưới. Chúng giao hoán với năng lượng và giao hoán với nhau. @fig:cmt-labels vẽ bốn trạng thái chung.

::: figure fig:cmt-labels {fig=q2-06-labels width=0.9}
Một electron trong bốn giếng ở các đỉnh của một hình vuông. Mỗi ô vuông nhỏ là một giếng, dấu cộng hay trừ là dấu của biên độ tại đó, và cả bốn biên độ đều có độ lớn $\frac12$. Các cột là giá trị của gương $M_1$, trái so với phải. Các hàng là giá trị của $M_2$, trên so với dưới. $E$ là năng lượng, theo đơn vị của @fig:cmt-three-wells.
:::

Giả sử bạn đo năng lượng và được 0. Đó là trạng thái nào? Bạn không nói được, vì có hai trạng thái mang năng lượng này. Tổng nào của hai trạng thái ấy cũng mang nó. Bây giờ hãy đo thêm $M_1$. Nếu bạn được $+1$, thì đó là trạng thái ở góc dưới bên trái, và không còn gì chưa biết nữa. Cặp giá trị "năng lượng 0, gương thứ nhất $+1$" chỉ ứng với một trạng thái. Vậy nó có thể là tên của trạng thái ấy:
$$ \lvert E, M_1\rangle = \lvert 0, +1\rangle . $$ {#eq:cmt-label}

Hai chiếc gương mà không có năng lượng cũng làm được việc này. Mỗi ô của @fig:cmt-labels có một cặp riêng. Nhưng một chiếc gương thì không đủ, vì mỗi giá trị của nó có hai trạng thái dùng chung.

Một danh sách các đại lượng tương thích là đầy đủ nếu mỗi bộ giá trị chỉ ứng với một trạng thái. Khi đó các giá trị là tên của trạng thái, và không còn gì hơn để biết. Đại lượng nào khác mà giao hoán với tất cả chúng thì là một hàm của chúng. Cần bao nhiêu đại lượng là tuỳ hệ. Với tám đỉnh của một hình lập phương, năng lượng và một chiếc gương vẫn chưa phân biệt được một số trạng thái, và phải có đại lượng thứ ba (@exr:cmt-cube). Với electron trong nguyên tử hiđrô, bạn sẽ cần bốn: năng lượng, hai số cho mômen động lượng, và một số cho spin. Các số lượng tử của hoá học từ đây mà ra.

## Tương thích trong phòng thí nghiệm

Giao hoán tử bằng không có nghĩa gì đối với các phép đo? Đo $A$ và được $a$. Rồi đo $B$. Rồi lại đo $A$. Nếu hai đại lượng tương thích, bạn chắc chắn được lại đúng số $a$. Phép đo thứ hai hỏi một câu ở bên trong không gian của $a$, và trạng thái vẫn ở trong không gian ấy. Trong @fig:cmt-labels, hãy đo năng lượng, rồi một chiếc gương, rồi năng lượng. Kết quả cuối lặp lại kết quả đầu.

Nếu hai đại lượng không giao hoán, phép đo ở giữa có thể làm hỏng giá trị ban đầu. Đó là dãy tinh thể trong @fig:brk-tree. Tinh thể ở $45°$ đã biến kết quả chắc chắn của tinh thể thứ nhất trở lại thành chuyện may rủi.

Vị trí theo hai phương thì tương thích, $[\hat{x}, \hat{y}] = 0$. Vì thế một hạt có thể ở tại một điểm. Vị trí theo phương này và động lượng theo phương kia cũng tương thích, $[\hat{y}, \hat{p}_x] = 0$. Đạo hàm theo $x$ không bận tâm đến một thừa số $y$. Điều này có một hệ quả mà bạn nhìn thấy được với một chiếc bút laser. Cho ánh sáng đi qua một khe hẹp theo chiều ngang và dài theo chiều dọc, @fig:cmt-cross. Khe làm cho $x$ khá xác định, còn $y$ thì ít hơn. Vệt sáng trên tường loe ra theo chiều ngang, và hầu như không loe theo chiều dọc. Một khe cao cho một vệt rộng và dẹt.

::: figure fig:cmt-cross {fig=q2-06-cross width=1}
Mỗi phương có hệ thức riêng của nó. (a) Một khe có chiều cao gấp bốn lần bề rộng. (b) Ánh sáng ở xa phía sau khe, được tính ra và vẽ đen trên nền trắng. Vệt ở giữa có bề rộng gấp bốn lần chiều cao. Các vệt yếu bên cạnh được vẽ đậm hơn thực tế.
:::

## Nếu giao hoán tử khác không thì sao?

Khi đó không có cơ sở chung. Điều này chưa có nghĩa là không có trạng thái chung nào cả. Giả sử một trạng thái $\lvert\psi\rangle$ có cả hai đại lượng cùng xác định, với các giá trị $a$ và $b$. Khi đó $\hat{A}\hat{B}\,\lvert\psi\rangle = ab\,\lvert\psi\rangle$, và thứ tự kia cũng cho như vậy. Vậy
$$ [\hat{A}, \hat{B}]\,\lvert\psi\rangle = 0 . $$ {#eq:cmt-one-state}
Giao hoán tử phải biến trạng thái này thành không. Đó là phép thử cho từng trạng thái.

Với vị trí và động lượng, phép thử luôn thất bại. $i\hbar\,\lvert\psi\rangle$ khác không với mọi trạng thái. Không một trạng thái nào có cả vị trí xác định lẫn động lượng xác định. Với những cặp khác thì có thể có vài trạng thái.

::: example ex:cmt-common-vector (Một trạng thái chung, và chỉ một)
Hai đại lượng quan sát được của một hệ có ba trạng thái cơ sở có các bảng
$$ \hat{A} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 2 \end{pmatrix} , \qquad \hat{B} = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 5 \end{pmatrix} . $$
Ở những trạng thái nào thì cả hai cùng xác định?

Góc trên bên trái chứa hai tinh thể của @ex:cmt-crystals. Vậy giao hoán tử có các hàng $(0, 2, 0)$, $(-2, 0, 0)$ và $(0, 0, 0)$. Nó khác không, và không có cơ sở chung.

Cho nó tác dụng lên danh sách $(u, v, w)$. Kết quả là $(2v, -2u, 0)$, và chỉ bằng không khi $u = v = 0$. Vậy còn lại một trạng thái, $(0, 0, 1)$. Ở đó $A$ chắc chắn bằng 2, và $B$ chắc chắn bằng 5.
:::

Bạn sẽ còn gặp lại một trạng thái như thế. Trong nguyên tử, hai thành phần của mômen động lượng không giao hoán, nhưng ở một số trạng thái, cả hai chắc chắn bằng không.

::: check chk:cmt-compatible
1. Với một hạt trong không gian, những cặp nào sau đây có thể cùng xác định: $x$ và $p_y$; $p_x$ và $p_y$; $x$ và $p_x^2$?
2. Trong @fig:cmt-labels, bạn đo $M_2$ và được $-1$. Phép đo tiếp theo có thể cho những năng lượng nào? Bạn cần biết gì để chắc chắn về năng lượng?
3. $\hat{A}$ giao hoán với $\hat{B}$, và $\hat{B}$ giao hoán với $\hat{C}$. $\hat{A}$ có nhất thiết giao hoán với $\hat{C}$ không? Hãy tìm một ví dụ trong $\hat{x}$, $\hat{y}$ và $\hat{p}_x$.
:::
