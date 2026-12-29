---
title: Các trạng thái chung một mức
source: content/Q2-quantum-mechanics/11-perturbation-theory/05-ptb-degenerate.md
source_hash: "9467f365"
translator: agent
reviewed_by: ""
---

Công thức của bậc hai chia cho khoảng cách giữa hai mức. Nếu khoảng cách ấy bằng không thì sao? Hai trạng thái 2s và 2p của hiđrô có cùng năng lượng, và nhiều trạng thái của một cái hộp vuông đi thành cặp. Khi ấy @eq:ptb-second bảo bạn chia cho không. Ở đó công thức không chỉ thiếu chính xác, nó vô nghĩa. Hẳn đã có gì sai trong lập luận từ trước đó.

## Hai âm của một mặt trống vuông

Hãy lấy một mặt trống vuông. Ở M2, bạn đã thấy hai kiểu rung (2, 1) và (1, 2) của nó có cùng tần số (@sec:wsp-square). Vậy mọi hỗn hợp của hai kiểu ấy cũng là một kiểu rung với tần số này, @fig:ptb-drum. Mặt trống không ưu tiên kiểu nào.

::: figure fig:ptb-drum {fig=q2-11-drum width=1}
Một mặt trống vuông. (a) và (b) Các kiểu rung (2, 1) và (1, 2), với đường nút màu đỏ. (c) và (d) Hai hỗn hợp của chúng. Cả bốn có cùng tần số. Chấm đen là một hạt cát dính vào mặt trống. Ở (d), hạt cát nằm trên đường nút, còn ở (c), nó chuyển động nhiều hết mức có thể.
:::

Bây giờ dính một hạt cát nhỏ lên mặt trống, cách xa chính giữa. Nó phải chuyển động cùng mặt trống, và khối lượng của nó làm trống rung chậm đi. Chậm đi bao nhiêu là tuỳ mặt trống chuyển động bao nhiêu ở nơi ấy. Với một kiểu rung $u(x, y)$, thay đổi của tần số là
$$ \frac{\Delta f}{f} = -\frac12\,\frac{m}{M}\,u^2 , $$ {#eq:ptb-grain}
trong đó $m$ là khối lượng của hạt cát, $M$ là khối lượng của mặt trống và $u$ lấy tại hạt cát. Kiểu rung được đo bằng đơn vị sao cho trung bình của $u^2$ trên mặt trống bằng 1.

Bạn phải đặt $u$ nào vào? Kiểu (2, 1) cho một đáp số, và kiểu (1, 2) cho một đáp số khác. Các hỗn hợp cho mọi giá trị ở giữa và cả những giá trị ngoài đó. Nhưng mặt trống có hạt cát chỉ có hai âm rõ ràng, và chúng không thể phụ thuộc vào việc bạn thích viết các kiểu rung ra sao.

Hãy hỏi chính mặt trống. Có một hỗn hợp mà đường nút đi đúng qua hạt cát. Với kiểu rung này, hạt cát coi như không có, và âm giữ nguyên như cũ. Kiểu kia là kiểu chuyển động nhiều nhất tại hạt cát. Nó nhận toàn bộ hiệu ứng. Khi có hạt cát, mặt trống rung theo hai kiểu này, và mọi hỗn hợp khác tách ra thành hai kiểu ấy. Vậy một hạt cát dù bé tí cũng quyết định ngay hai kiểu rung nào là đúng.

::: example ex:ptb-grain (Một miếng dán trên mặt trống)
Một mặt trống vuông cạnh $\qty{40}{cm}$ có khối lượng $\qty{56}{g}$. Hai kiểu rung (2, 1) và (1, 2) của nó kêu ở $\qty{211}{Hz}$. Một miếng dán $\qty{0.50}{g}$ nằm ở $x = 0{,}2\,L$ và $y = 0{,}4\,L$. Bạn nghe thấy gì?

*Tại miếng dán.* Hai kiểu rung là $u_{21} = 2\sin2\pi x\,\sin\pi y$ và $u_{12} = 2\sin\pi x\,\sin2\pi y$, với $x$ và $y$ tính bằng đơn vị $L$. Tại miếng dán, $u_{21} = 1{,}81$ và $u_{12} = 0{,}69$.

*Các kiểu rung đúng.* Hỗn hợp $1{,}81\,u_{12} - 0{,}69\,u_{21}$ bằng không tại miếng dán. Nó giữ nguyên $\qty{211}{Hz}$. Hỗn hợp $1{,}81\,u_{21} + 0{,}69\,u_{12}$, chia cho chuẩn của nó, có giá trị $\sqrt{1{,}81^2 + 0{,}69^2} = 1{,}94$ tại miếng dán.

*Độ dịch.* $\Delta f = -\frac12 \times \frac{0{,}50}{56} \times 3{,}75 \times \qty{211}{Hz} = -\qty{3.5}{Hz}$. Bạn nghe hai âm cùng lúc, và chúng tạo phách ba hoặc bốn lần mỗi giây.

*Cách làm sai.* Nếu dùng nguyên $u_{21}$ và $u_{12}$, bạn sẽ được $-3{,}1$ và $-\qty{0.5}{Hz}$. Cả hai đều sai, dù tổng của chúng thì đúng.
:::

## Bảng số nhỏ

Trong cơ học lượng tử cũng vậy. Cho $g$ trạng thái $\lvert1\rangle$, $\lvert2\rangle$ và cứ thế tiếp tục, chung một mức $E^{(0)}$. Mọi hỗn hợp của chúng cũng là một trạng thái có năng lượng này. Khi vặn số hạng nhỏ về không, trạng thái thật không nhất thiết trở thành $\lvert1\rangle$. Nó trở thành *một* hỗn hợp nào đó, và ta không biết hỗn hợp nào. Đó chính là chỗ sai bị giấu đi. Chuỗi @eq:ptb-state-series phải bắt đầu từ trạng thái đúng.

::: derivation der:ptb-table (Cách tìm các trạng thái đúng)
Bắt đầu từ một hỗn hợp chưa biết $c_1\lvert1\rangle + c_2\lvert2\rangle$. @eq:ptb-order-one trở thành
$$ \hat{H}_0\,\lvert\chi\rangle + \hat{H}'\,\bigl(c_1\lvert1\rangle + c_2\lvert2\rangle\bigr) = E^{(0)}\,\lvert\chi\rangle + E^{(1)}\,\bigl(c_1\lvert1\rangle + c_2\lvert2\rangle\bigr) , $$
trong đó $\lvert\chi\rangle$ là thay đổi chưa biết của trạng thái. Nhân với $\langle1\rvert$. Các số hạng có $\lvert\chi\rangle$ triệt tiêu nhau, vì $\lvert1\rangle$ có năng lượng $E^{(0)}$. Với $\langle2\rvert$ cũng thế. Viết gọn $H'_{jk} = \langle j\rvert\hat{H}'\lvert k\rangle$, hai dòng là
$$ H'_{11}\,c_1 + H'_{12}\,c_2 = E^{(1)}c_1 , \qquad H'_{21}\,c_1 + H'_{22}\,c_2 = E^{(1)}c_2 . $$
Đây là bài toán giá trị riêng của một bảng số có hai hàng (@eq:brk-det).
:::

Vậy quy tắc là thế này. Viết bảng số của số hạng nhỏ cho các trạng thái chung mức, và chỉ cho chúng thôi. Các giá trị riêng của bảng là các độ dịch bậc một. Các vectơ riêng của bảng là các trạng thái đúng:
$$ \begin{pmatrix} H'_{11} & H'_{12} \\ H'_{21} & H'_{22} \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = E^{(1)}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} . $$ {#eq:ptb-table}
Với $g$ trạng thái, bảng có $g$ hàng, và có $g$ độ dịch.

::: figure fig:ptb-block {fig=q2-11-block width=1}
Bảng số đầy đủ của $\hat{H}_0 + \hat{H}'$ cho bốn trạng thái. Hai trạng thái ở giữa chung một mức, và trong khối đỏ của chúng chỉ viết số hạng nhỏ. (a) Với hai trạng thái bất kì của mức này, phải giải khối ấy một cách chính xác. (b) Với các trạng thái đúng, khối chỉ có số trên đường chéo. Các ô xám ngoài khối nối các mức khác nhau. Chúng được chia cho một khoảng cách và có vai trò ở bậc hai.
:::

Còn các chỗ nối với mọi mức khác thì sao? Chúng có mẫu số khác không, và chúng vào ở bậc hai như trước, @fig:ptb-block.

Phương pháp này có một mặt mà bạn sẽ thích. Bảng số thì nhỏ, thường có hai hoặc bốn hàng, và bạn giải nó một cách chính xác. Thay đổi của các trạng thái bên trong mức thì không nhỏ chút nào. Với mặt trống trong ví dụ, đó là một phép quay $21°$ từ hai kiểu (2, 1) và (1, 2), dù hạt cát nhỏ đến đâu.

## Để một phép đối xứng làm việc

Nhiều khi bạn thấy được các trạng thái đúng mà không cần bảng số nào. Nếu $H'_{12} = 0$, hai trạng thái $\lvert1\rangle$ và $\lvert2\rangle$ đã là các trạng thái đúng, và bậc một lại là giá trị trung bình đơn giản. Khi nào thì như vậy?

Hãy tìm một đại lượng $\hat{A}$ giao hoán với cả $\hat{H}_0$ lẫn $\hat{H}'$, và chọn hai trạng thái có các giá trị rõ và khác nhau $a_1$ và $a_2$ của nó. Khi đó
$$ 0 = \langle1\rvert\,\bigl(\hat{A}\hat{H}' - \hat{H}'\hat{A}\bigr)\,\lvert2\rangle = (a_1 - a_2)\,H'_{12} . $$ {#eq:ptb-symmetry}
Vì $a_1 \ne a_2$, ô $H'_{12}$ phải bằng không. Vậy hãy đặt tên các trạng thái chung mức theo một đại lượng mà số hạng nhỏ tôn trọng. Khi ấy bảng số đã xong trước khi bạn tính một tích phân nào.

Nếu hạt cát nằm trên đường chéo của mặt trống, phép lấy đối xứng qua đường chéo là một đại lượng như thế. Các kiểu rung đúng là tổng và hiệu của (2, 1) và (1, 2). Tổng thì chuyển động tại hạt cát, còn hiệu có đường nút nằm trên đường chéo. Với hiđrô trong một trường hướng theo $z$, đại lượng ấy là $\hat{L}_z$. Với từ tính của spin, nó sẽ là mômen động lượng toàn phần. Bạn sẽ dùng cả hai trong hai mục sau.

::: check chk:ptb-degenerate
1. Hai trạng thái chung một mức. Số hạng nhỏ có $H'_{11} = H'_{22} = 0$ và $H'_{12} = \qty{3}{meV}$. Hãy tìm các độ dịch và các trạng thái đúng.
2. Hạt cát nằm đúng chính giữa mặt trống. Điều gì xảy ra với hai âm?
3. Một số hạng nhỏ có cùng một giá trị trên đường chéo cho mọi trạng thái chung mức, và có số không ở các ô khác. Nó có tách mức ra không?
:::
