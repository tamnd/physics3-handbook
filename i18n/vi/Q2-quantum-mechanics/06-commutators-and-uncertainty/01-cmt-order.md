---
title: Khi thứ tự là quan trọng
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/01-cmt-order.md
source_hash: "0f7e0ce1"
translator: agent
reviewed_by: ""
---

Bạn có thể cho sữa vào trà rồi cho đường, hoặc cho đường trước rồi mới cho sữa. Tách trà không bận tâm. Nhưng mở cửa sổ rồi thò đầu ra thì không giống như thò đầu ra rồi mới mở cửa sổ. Cơ học lượng tử đầy những mệnh lệnh thuộc loại thứ hai. Trước khi xem đến $x$ và $p$, ta tập với những thứ cầm được trong tay.

## Hai phép quay của một quyển sách

Đặt một quyển sách lên bàn trước mặt, gấp lại, bìa trước ngửa lên. Hãy học hai mệnh lệnh. $T$ là xoay một phần tư vòng trên mặt bàn, ngược chiều kim đồng hồ khi bạn nhìn từ trên xuống. $K$ là lật: nâng mép ở xa bạn và kéo nó về phía mình, cho đến khi sách đứng. Đó cũng là một phần tư vòng, quanh một trục đi từ trái sang phải.

Trước hết hãy làm $T$ rồi $K$. Đặt sách về chỗ cũ, rồi làm $K$ trước và $T$ sau. @fig:cmt-book vẽ cả hai cách. Ở cách thứ nhất, sách đứng trên gáy, và bìa nhìn vào bạn. Ở cách thứ hai, nó đứng trên cạnh ngắn, và bìa nhìn sang phải. Vẫn hai phép quay ấy mà dẫn đến hai tư thế khác nhau.

::: figure fig:cmt-book {fig=q2-06-book width=1 interactive=cmt-order}
Một quyển sách và hai phép quay một phần tư vòng: xoay $T$ trên mặt bàn và lật $K$ về phía bạn. (a) Trước $T$, sau $K$. (b) Trước $K$, sau $T$. Mặt có hai vạch là bìa trước, và chấm đỏ đánh dấu góc trên bên trái của bìa. Trong hình động, hãy tự chọn hai góc quay, và xem chỗ khác nhau co lại thế nào khi các góc nhỏ.
:::

Có phải phép quay nào cũng thế không? Hai phép quay quanh cùng một trục thì đổi chỗ được. Hai phép quay nửa vòng quanh hai trục vuông góc cũng vậy, và điều này hơi bất ngờ (@exr:cmt-half-turns). Với phần lớn các cặp, thứ tự là quan trọng. Và nếu cả hai góc đều nhỏ, nó chỉ quan trọng một chút. Với hai phép quay $10°$, hai kết quả chỉ khác nhau một góc chừng $1{,}7°$. Với $1°$, chỗ khác nhau là $0{,}017°$. Nó co lại như tích của hai góc. Ta sẽ cần điều này ở Chương 7.

Ta viết hai mệnh lệnh thành một tích. Như ở Chương 4, cái đứng bên phải được làm trước. Vậy $KT$ nghĩa là: xoay, rồi lật. Hai thứ tự là hai tích $KT$ và $TK$.

## Hai tấm phim theo hai thứ tự

Bây giờ làm như vậy với một photon. Một tấm phim lí tưởng nhận trạng thái của photon và chỉ giữ lại phần dọc theo trục của nó. Đây là phép chiếu của chương trước (@eq:brk-projection). Tấm phim ở $0°$ giữ thành phần thứ nhất và bỏ thành phần thứ hai. Tấm phim ở $45°$ giữ hình chiếu lên hướng $45°$. Trong cơ sở $\lvert\mathrm{H}\rangle$ và $\lvert\mathrm{V}\rangle$, hai tấm có các ma trận
$$ \hat{P}_0 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} , \qquad \hat{P}_{45} = \frac12\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} . $$ {#eq:cmt-films}

Hãy cho các photon có hướng $0°$ đi vào cặp phim, @fig:cmt-films. Nếu tấm phim ở $0°$ đứng trước, mọi photon đều qua nó, và một nửa số ấy qua tấm ở $45°$. Nếu tấm phim ở $45°$ đứng trước, chỉ một nửa qua nó, và chỉ một nửa số này qua tấm ở $0°$. Còn lại một phần tư. Thứ tự quyết định số photon, và quyết định cả trạng thái của chúng. Ở trường hợp thứ nhất chúng đi ra với hướng $45°$, ở trường hợp thứ hai với hướng $0°$.

::: figure fig:cmt-films {fig=q2-06-films width=1}
Hai tấm phim theo hai thứ tự. Các photon đến từ bên trái với hướng $0°$. Các con số là phần photon vẫn còn lại. (a) Tấm phim ở $0°$ đứng trước. (b) Tấm phim ở $45°$ đứng trước.
:::

Các ma trận biết điều này. Nhân hai ma trận như thế nào? Tích phải làm với mỗi cột đúng những gì hai ma trận làm lần lượt. Vậy hãy cho ma trận bên trái tác dụng lên từng cột của ma trận bên phải, rồi đặt các kết quả cạnh nhau:
$$ \hat{P}_{45}\,\hat{P}_0 = \frac12\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix} , \qquad \hat{P}_0\,\hat{P}_{45} = \frac12\begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix} . $$ {#eq:cmt-two-films}
Tích thứ nhất biến cột $(1, 0)$ thành $\frac12(1, 1)$. Mũi tên này có hướng $45°$, và bình phương độ dài của nó là $\frac12$. Tích thứ hai cho $\frac12(1, 0)$, có bình phương là $\frac14$. Cả hai đều khớp với số đếm.

Tích của hai ma trận có thể nhìn thấy được, @fig:cmt-square. Hãy lấy ma trận $\hat{S}$ kéo một hình vẽ rộng ra gấp đôi, và $\hat{R}$ xoay nó một phần tư vòng. Kéo trước rồi xoay thì hình vuông thành một chiếc hộp cao. Xoay trước rồi kéo thì nó thành một chiếc hộp bẹt.

::: figure fig:cmt-square {fig=q2-06-square width=1}
Hai ma trận tác dụng lên một hình vuông có đánh dấu ở một góc. $\hat{S}$ kéo rộng gấp đôi, và $\hat{R}$ xoay một phần tư vòng. (a) Trước $\hat{S}$, sau $\hat{R}$: tích $\hat{R}\hat{S}$. (b) Trước $\hat{R}$, sau $\hat{S}$: tích $\hat{S}\hat{R}$.
:::

## Đặt tên cho chỗ khác nhau

Thứ tự có quan trọng hay không là một câu hỏi chỉ có hai câu trả lời, có và không. Hỏi nó quan trọng đến mức nào thì có ích hơn. Vì thế ta làm phép trừ. Toán tử
$$ [\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A} $$ {#eq:cmt-define}
gọi là **giao hoán tử của hai toán tử**, ở đây là $\hat{A}$ và $\hat{B}$. Từ nay ta nói gọn là giao hoán tử. Nếu nó bằng không thì thứ tự không quan trọng, và ta nói hai toán tử giao hoán với nhau. "Giao hoán" nghĩa là đổi chỗ cho nhau, như trong tính chất giao hoán của phép cộng mà bạn học ở lớp nhỏ. Hai số thì luôn giao hoán. Hai toán tử thì không phải lúc nào cũng vậy.

Với hai tấm phim, nó là
$$ [\hat{P}_0, \hat{P}_{45}] = \frac12\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} . $$
Giao hoán tử lại là một toán tử, không phải một số. Nó có thể tác dụng lên một trạng thái, và nó có giá trị trung bình.

::: example ex:cmt-crystals (Hai tinh thể và một đại lượng thứ ba)
Tinh thể ở $0°$ và tinh thể ở $45°$ có các ma trận theo @eq:brk-crystal:
$$ \hat{A} = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \qquad \hat{B} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Hãy tìm giao hoán tử của chúng.

*Các tích.* $\hat{A}$ đổi dấu hàng thứ hai, còn $\hat{B}$ đổi chỗ hai hàng. Vậy
$$ \hat{A}\hat{B} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} , \qquad \hat{B}\hat{A} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} . $$
Bảng này là bảng kia với dấu ngược lại.

*Hiệu.* Giao hoán tử có các hàng $(0, 2)$ và $(-2, 0)$. Hãy đưa thừa số $2i$ ra ngoài, và xem còn lại gì:
$$ [\hat{A}, \hat{B}] = 2i\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = 2i\,\hat{C} . $$ {#eq:cmt-circle}
Bạn đã biết bảng này. Đó là đại lượng của @ex:brk-spin, đại lượng hỏi ánh sáng quay theo chiều nào. Hai câu hỏi về hướng có một giao hoán tử hỏi về vòng tròn. Ở Chương 9, chính ba bảng này mô tả spin của electron.
:::

## Các quy tắc

Bạn có thể tính với các giao hoán tử mà không cần nhìn vào bên trong. Viết đầy đủ các tích trong @eq:cmt-define, bạn sẽ thấy
$$ [\hat{A}, \hat{A}] = 0 , \qquad [\hat{B}, \hat{A}] = -[\hat{A}, \hat{B}] , \qquad [\hat{A}, \hat{B} + \hat{C}] = [\hat{A}, \hat{B}] + [\hat{A}, \hat{C}] . $$ {#eq:cmt-rules}
Một con số bình thường có thể đứng ở bất cứ đâu trong một tích. Vì thế nó giao hoán với mọi thứ, và bạn có thể đưa nó ra ngoài làm thừa số. Với các tích, có một quy tắc mà bạn sẽ dùng nhiều hơn mọi quy tắc khác.

::: derivation der:cmt-product (Giao hoán tử với một tích)
Ta cần tìm $[\hat{A}, \hat{B}\hat{C}] = \hat{A}\hat{B}\hat{C} - \hat{B}\hat{C}\hat{A}$. Trong số hạng thứ nhất, $\hat{A}$ đứng ở đầu bên trái, còn trong số hạng thứ hai nó đứng ở đầu bên phải. Hãy cho nó đi qua theo hai bước. Bớt đi tích có $\hat{A}$ ở giữa, rồi thêm lại chính tích ấy:
$$ \hat{A}\hat{B}\hat{C} - \hat{B}\hat{A}\hat{C} + \hat{B}\hat{A}\hat{C} - \hat{B}\hat{C}\hat{A} . $$
Hai số hạng đầu là $[\hat{A}, \hat{B}]\,\hat{C}$. Hai số hạng cuối là $\hat{B}\,[\hat{A}, \hat{C}]$. Mỗi lần bước qua một toán tử bên cạnh thì phải trả một giao hoán tử.
:::

Vậy
$$ [\hat{A}, \hat{B}\hat{C}] = [\hat{A}, \hat{B}]\,\hat{C} + \hat{B}\,[\hat{A}, \hat{C}] . $$ {#eq:cmt-product}
Nó trông giống quy tắc đạo hàm của một tích. Hãy để ý thứ tự: $\hat{C}$ vẫn ở bên phải, và $\hat{B}$ vẫn ở bên trái. Từ @eq:cmt-rules, bạn được quy tắc cho một tích đứng ở vị trí thứ nhất, $[\hat{A}\hat{B}, \hat{C}] = \hat{A}\,[\hat{B}, \hat{C}] + [\hat{A}, \hat{C}]\,\hat{B}$.

Mục 4 còn cần thêm một điều. Trong @eq:cmt-circle, một chữ $i$ đi ra ngoài, và phần còn lại là một đại lượng quan sát được. Đây không phải là tình cờ. Lấy đối xứng một tích qua đường chéo rồi thêm dấu sao, thì hai thừa số đổi chỗ cho nhau: từ $\hat{A}\hat{B}$ bạn được $\hat{B}\hat{A}$, nếu cả hai là Hermite. Vì thế giao hoán tử đổi dấu. Một bảng có tính chất ấy là $i$ nhân với một bảng Hermite. Giao hoán tử của hai đại lượng quan sát được luôn là
$$ [\hat{A}, \hat{B}] = i\,\hat{G} , \qquad \text{với } \hat{G} \text{ là toán tử Hermite} . $$ {#eq:cmt-hermitian}
Khi đó giá trị trung bình của nó là $i$ nhân với một số thực.

::: check chk:cmt-order
1. Trong @fig:cmt-films, bây giờ hãy cho vào các photon có hướng $45°$. Theo mỗi thứ tự, bao nhiêu phần đi qua được?
2. Tìm $[\hat{A}, \hat{B}]$ với $\hat{A} = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ và $\hat{B} = \begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix}$. Bạn nhận thấy gì về mọi bảng đường chéo?
3. Có người tính $[\hat{A}, \hat{B}^2] = 2\hat{B}\,[\hat{A}, \hat{B}]$. Khi nào thì đúng, và kết quả tổng quát là gì?
:::
