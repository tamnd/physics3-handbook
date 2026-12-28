---
title: Các ma trận Pauli
source: content/Q2-quantum-mechanics/09-spin-one-half/02-spn-pauli.md
source_hash: "dd55aca0"
translator: agent
reviewed_by: ""
---

Mỗi nam châm đặt một câu hỏi, và theo Chương 5, mỗi câu hỏi có một ma trận. Spin một nửa chỉ có hai trạng thái cơ sở, nên các ma trận của nó có bốn số. Năm 1927, Wolfgang Pauli viết ra ba ma trận ứng với ba trục [@pauli1927]. Bây giờ ta đi tìm chúng, trước hết từ kết quả của một nam châm, rồi từ cái thang.

## Ba bảng số

Lấy nam châm dọc theo $z$. Nó cho $+\frac12\hbar$ ở trạng thái $\lvert{+z}\rangle$ và $-\frac12\hbar$ ở trạng thái $\lvert{-z}\rangle$. Trong cơ sở gồm hai trạng thái này, bảng có các kết quả nằm trên đường chéo và số không ở ngoài:
$$ \hat{S}_z = \frac{\hbar}{2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$ {#eq:spn-sz}

Với hai bảng kia, ta dùng các bước của @eq:agm-roots, bây giờ thay $l$ bằng $\frac12$.

::: derivation der:spn-steps (Bảng của $\hat{S}_x$ và $\hat{S}_y$)
*Các bước.* Có hai bậc thang, $m = \frac12$ và $m = -\frac12$. Bước lên bắt đầu từ bậc dưới. Hệ số của nó là
$$ \hbar\,\sqrt{\tfrac12 \cdot \tfrac32 - \bigl(-\tfrac12\bigr) \cdot \tfrac12} = \hbar\,\sqrt{\tfrac34 + \tfrac14} = \hbar . $$
Vậy $\hat{S}_+\lvert{-z}\rangle = \hbar\,\lvert{+z}\rangle$, và $\hat{S}_+\lvert{+z}\rangle = 0$. Bước xuống làm ngược lại. Mỗi trạng thái cơ sở biến thành gì, hãy viết điều đó vào cột của nó:
$$ \hat{S}_+ = \hbar\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} , \qquad \hat{S}_- = \hbar\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} . $$

*Các thành phần.* Từ $\hat{S}_\pm = \hat{S}_x \pm i\hat{S}_y$ ta được $\hat{S}_x = \frac12(\hat{S}_+ + \hat{S}_-)$. Hiệu của chúng cho $\hat{S}_y = \frac{1}{2i}(\hat{S}_+ - \hat{S}_-)$, và $\frac1i = -i$.
:::

Cả ba bảng đều chứa hệ số $\hbar/2$. Hãy đưa nó ra ngoài và viết
$$ \hat{S}_x = \tfrac12\hbar\,\hat{\sigma}_x , \qquad \hat{S}_y = \tfrac12\hbar\,\hat{\sigma}_y , \qquad \hat{S}_z = \tfrac12\hbar\,\hat{\sigma}_z . $$ {#eq:spn-s-sigma}
Phần còn lại là các **ma trận Pauli**:
$$ \hat{\sigma}_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \hat{\sigma}_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} , \qquad \hat{\sigma}_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$ {#eq:spn-pauli}

Hãy thử chúng với các danh sách của Mục 1. $\hat{\sigma}_x$ đổi chỗ hai con số. Danh sách $(1, 1)/\sqrt2$ giữ nguyên, còn $(1, -1)/\sqrt2$ nhận thêm dấu trừ. Vậy các giá trị là $+1$ và $-1$, và các trạng thái là $\lvert{+x}\rangle$ và $\lvert{-x}\rangle$, đúng như phải thế. $\hat{\sigma}_y$ biến $(a, b)$ thành $(-ib, ia)$. Từ $(1, i)$ nó lại cho $(1, i)$. Vậy $\lvert{+y}\rangle$ ứng với $+1$. Ở @eq:spn-y, ta đã chọn đúng. Cái thang biết chiều của các trục, vì nó sinh ra từ các giao hoán tử.

::: figure fig:spn-pauli {fig=q2-09-pauli width=1}
Ba ma trận Pauli và các trạng thái của chúng. Mỗi ô vuông là một số trong bảng, và chiếc kim trong ô cho biết độ lớn và pha của nó. Ô trống là số không. Dưới mỗi bảng là trạng thái ứng với giá trị $+1$ và trạng thái ứng với giá trị $-1$, vẽ thành từng cặp kim.
:::

Bạn đã gặp những bảng này rồi. $\hat{\sigma}_z$ là tinh thể ở $0°$ trong @sec:brk-observables, $\hat{\sigma}_x$ là tinh thể ở $45°$, và $\hat{\sigma}_y$ là bảng của @ex:brk-spin.

## Bình phương và tích

Hãy nhân $\hat{\sigma}_x$ với chính nó. Đổi chỗ hai con số hai lần thì không có gì thay đổi, nên bình phương bằng 1. Hai bình phương kia cũng bằng 1. Không thể nào khác được. Các giá trị là $+1$ và $-1$, và cả hai đều có bình phương bằng 1.

Còn tích của hai ma trận khác nhau thì sao?

::: theorem thm:spn-products (Tích của các ma trận Pauli) {lean="none: the box is planned together with the other boxes of this chapter"}
Mỗi ma trận Pauli có bình phương bằng 1. Với hai ma trận khác nhau,
$$ \hat{\sigma}_x\hat{\sigma}_y = i\,\hat{\sigma}_z , \qquad \hat{\sigma}_y\hat{\sigma}_z = i\,\hat{\sigma}_x , \qquad \hat{\sigma}_z\hat{\sigma}_x = i\,\hat{\sigma}_y , $$ {#eq:spn-products}
và nếu nhân theo thứ tự ngược lại thì dấu đổi: $\hat{\sigma}_y\hat{\sigma}_x = -i\,\hat{\sigma}_z$, và cứ thế.
:::

::: derivation der:spn-products (Một tích cho tất cả)
Hãy nhân hai bảng:
$$ \hat{\sigma}_x\hat{\sigma}_y = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} = i\,\hat{\sigma}_z . $$
Theo thứ tự ngược lại, các số trên đường chéo là $-i$ và $i$, nên dấu đổi.

Phần còn lại không cần đến bảng. Nhân $\hat{\sigma}_x\hat{\sigma}_y = i\,\hat{\sigma}_z$ từ bên trái với $\hat{\sigma}_x$. Bình phương bằng 1, nên $\hat{\sigma}_y = i\,\hat{\sigma}_x\hat{\sigma}_z$. Nhân với $-i$, ta được $\hat{\sigma}_x\hat{\sigma}_z = -i\,\hat{\sigma}_y$. Còn nếu nhân từ bên phải với $\hat{\sigma}_y$, ta được $\hat{\sigma}_z\hat{\sigma}_y = -i\,\hat{\sigma}_x$.

Hai tích này theo thứ tự ngược lại. Muốn có thứ tự như trong @eq:spn-products, hãy bắt đầu từ $\hat{\sigma}_y\hat{\sigma}_x = -i\,\hat{\sigma}_z$. Vẫn hai bước ấy, nhưng bây giờ nhân với $\hat{\sigma}_y$ từ bên trái và với $\hat{\sigma}_x$ từ bên phải. Ta được $\hat{\sigma}_y\hat{\sigma}_z = i\,\hat{\sigma}_x$ và $\hat{\sigma}_z\hat{\sigma}_x = i\,\hat{\sigma}_y$.
:::

Trừ hai thứ tự cho nhau, bạn được các giao hoán tử:
$$ [\hat{\sigma}_x, \hat{\sigma}_y] = 2i\,\hat{\sigma}_z , \qquad \text{nên} \qquad [\hat{S}_x, \hat{S}_y] = \frac{\hbar^2}{4} \cdot 2i\,\hat{\sigma}_z = i\hbar\,\hat{S}_z . $$ {#eq:spn-commutator}
Đây là quy tắc @eq:agm-algebra của mọi mômen động lượng. Ta đã đưa nó vào cùng với cái thang, và nó lại hiện ra. Bây giờ hãy cộng hai thứ tự, và bạn được số không. Điều này thật đặc biệt. Không thành phần nào của một mômen động lượng bình thường cư xử như vậy. Nó chỉ đúng cho spin một nửa, và nó làm cho các phép tính ngắn lại.

Nhân tiện, ba bình phương cộng lại thành $\hat{S}^2 = \frac{\hbar^2}{4}(1 + 1 + 1) = \frac34\hbar^2$. Đó lại là @eq:spn-length.

::: example ex:spn-spread (Câu trả lời bỏ ngỏ đến mức nào?)
Một nguyên tử có spin dọc theo $+z$. Hãy tìm độ rộng của $S_x$ và $S_y$, rồi so sánh với hệ thức bất định.

*Trung bình.* $\hat{\sigma}_x$ biến $(1, 0)$ thành $(0, 1)$. Tích trong với $(1, 0)$ bằng không, nên $\langle S_x\rangle = 0$. Tương tự, $\langle S_y\rangle = 0$.

*Độ rộng.* Bình phương của $\hat{S}_x$ là con số $\hbar^2/4$. Vậy $\Delta S_x = \hbar/2$, và $\Delta S_y$ cũng thế.

*Giới hạn.* Tích của hai độ rộng là $\hbar^2/4$. Theo @eq:agm-spreads, nó ít nhất phải bằng $\frac{\hbar}{2}\,|\langle S_z\rangle| = \frac{\hbar}{2} \cdot \frac{\hbar}{2} = \hbar^2/4$. Spin dọc theo $z$ xác định đến hết mức mà hệ thức cho phép.
:::

## Một con số và một mũi tên

Bạn có thể đặt cho một spin bao nhiêu câu hỏi khác nhau? Mỗi câu hỏi là một bảng Hermite hai hàng. Trên đường chéo của nó có hai số thực. Ngoài đường chéo là một số phức và số ấy có dấu sao. Vậy bốn số thực quyết định cả bảng. Bây giờ lấy bốn số thực $c_0$, $c_x$, $c_y$ và $c_z$, rồi lập
$$ c_0 + c_x\hat{\sigma}_x + c_y\hat{\sigma}_y + c_z\hat{\sigma}_z = \begin{pmatrix} c_0 + c_z & c_x - ic_y \\ c_x + ic_y & c_0 - c_z \end{pmatrix} . $$ {#eq:spn-any-table}
Mọi bảng Hermite hai hàng đều có dạng này. Bạn đọc được ngay bốn con số. Vậy mỗi câu hỏi đặt cho một hệ hai trạng thái gồm một con số $c_0$ và một mũi tên $\mathbf{c} = (c_x, c_y, c_z)$.

::: derivation der:spn-arrow-value (Hai giá trị của một bảng bất kì)
Hãy tạm bỏ $c_0$ ra và bình phương phần còn lại. Bình phương của các ma trận bằng 1, nên chúng cho $c_x^2 + c_y^2 + c_z^2$. Các số hạng chéo đi thành cặp, chẳng hạn $c_xc_y(\hat{\sigma}_x\hat{\sigma}_y + \hat{\sigma}_y\hat{\sigma}_x)$. Cặp nào cũng bằng không, vì hai thứ tự có dấu ngược nhau. Vậy bình phương là con số $|\mathbf{c}|^2$, và các giá trị chỉ có thể là $+|\mathbf{c}|$ và $-|\mathbf{c}|$. Hai số trên đường chéo, $c_z$ và $-c_z$, cộng lại bằng không, nên bảng này không phải chỉ là một con số, và cả hai giá trị đều có mặt. Con số $c_0$ dời cả hai đi.
:::

Hai giá trị là
$$ c_0 + |\mathbf{c}| \qquad \text{và} \qquad c_0 - |\mathbf{c}| . $$ {#eq:spn-values}
Từ nay, với một bảng hai hàng, bạn không bao giờ phải giải phương trình bậc hai nữa.

::: example ex:spn-table (Đọc một bảng)
Một bảng có các hàng $(5, 1 - 2i)$ và $(1 + 2i, 1)$. Hãy tìm các giá trị của nó.

*Con số và mũi tên.* Con số là một nửa tổng của đường chéo, $c_0 = 3$. Một nửa hiệu là $c_z = 2$. Số ở góc dưới bên trái là $1 + 2i$, nên $c_x = 1$ và $c_y = 2$.

*Các giá trị.* Mũi tên có độ dài $\sqrt{1 + 4 + 4} = 3$. Vậy các giá trị là 6 và 0.

*Kiểm tra.* Theo @eq:brk-det, tích của hai giá trị phải là $5 \times 1 - |1 + 2i|^2 = 5 - 5 = 0$. Đúng rồi.
:::

Điều này đúng cho mọi hệ hai trạng thái, không chỉ cho spin. Phân tử amoniac trong điện trường (@eq:brk-ammonia, với năng lượng của lưỡng cực trên đường chéo) có $c_0 = E_0$ và mũi tên $(-\Delta/2,\; 0,\; d\mathcal{E})$. Theo @eq:spn-values, các mức của nó là $E_0 \pm \sqrt{(\Delta/2)^2 + (d\mathcal{E})^2}$. Đó là @eq:brk-ammonia-field, mà không tốn chút công nào. Hai mức của electron trong một tinh thể, hai con đường qua một dụng cụ, hai loại neutrino: mỗi thứ là một spin một nửa cải trang, với một mũi tên trong không gian riêng của nó.

::: figure fig:spn-arrow {fig=q2-09-arrow width=1}
Amoniac trong điện trường, vẽ thành một mũi tên. (a) Mũi tên $\mathbf{c}$ với bốn độ mạnh của điện trường. Phần do hiệu ứng đường hầm giữ nguyên, còn phần do điện trường lớn dần. (b) Hai mức nằm cách $E_0$, về phía trên và phía dưới, đúng bằng độ dài của mũi tên.
:::

::: check chk:spn-pauli
1. $\hat{\sigma}_x$ làm gì với trạng thái $\lvert{+z}\rangle$? $\hat{\sigma}_y$ làm gì với nó? Hai trạng thái mới này có khác nhau không?
2. Hãy tính $\hat{\sigma}_x\hat{\sigma}_y\hat{\sigma}_z$ mà không dùng bảng.
3. Một đại lượng có bảng $4 + 3\hat{\sigma}_x$. Phép đo có thể cho những giá trị nào? Ở trạng thái nào thì chắc chắn được giá trị lớn hơn?
:::
