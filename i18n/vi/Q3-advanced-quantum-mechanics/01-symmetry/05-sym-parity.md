---
title: Tính chẵn lẻ
source: content/Q3-advanced-quantum-mechanics/01-symmetry/05-sym-parity.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chiếc gương trên tường hoán đổi phía trước và phía sau. Có một phép biến đổi đối xử với cả ba chiều như nhau: nó đưa mỗi điểm $\mathbf{r}$ đến $-\mathbf{r}$, đi thẳng qua gốc toạ độ sang phía bên kia. Cả không gian bị lộn ngược như một chiếc găng tay. Phép *nghịch đảo* này là một cái gương và nửa vòng quay gộp làm một. (Hãy lấy đối xứng gương theo $z$ trước, rồi quay $180°$ quanh $z$.) Đằng nào thì phần lớn các hệ cũng cho phép quay. Vậy hỏi về phép nghịch đảo cũng là hỏi về cái gương.

## Toán tử

Toán tử của phép nghịch đảo có tên là $\hat{\Pi}$. Ở Q2, bạn đã biết nó cho một chiều và gọi nó là $\hat{M}$. Với một hàm sóng, nó làm như sau:
$$ \hat{\Pi}\,\psi(\mathbf{r}) = \psi(-\mathbf{r}) . $$ {#eq:sym-parity}
Làm hai lần thì như không làm gì, nên $\hat{\Pi}\hat{\Pi} = 1$. Các giá trị của nó chỉ có thể là $+1$ và $-1$. Đó là [[parity|tính chẵn lẻ]] của một trạng thái. Với electron có số lượng tử mômen động lượng $l$, giá trị ấy là $(-1)^l$ (@eq:agm-parity): các trạng thái s và d là chẵn, các trạng thái p và f là lẻ.

Nó là loại toán tử nào? Không có nửa phép nghịch đảo, nên câu trả lời nhanh ở @sec:sym-wigner không giúp gì được. Trên các hàm sóng, @eq:sym-parity là tuyến tính, nhưng ta nên hỏi xem tự nhiên có đồng ý không. Hãy dùng hệ thức giữa vị trí và động lượng. Phép nghịch đảo đưa một hạt ở $x$ đến $-x$. Một hạt chạy sang phải thì sau đó chạy sang trái, nên động lượng cũng đổi dấu:
$$ \hat{\Pi}^\dagger\,\hat{x}\,\hat{\Pi} = -\hat{x} , \qquad \hat{\Pi}^\dagger\,\hat{p}\,\hat{\Pi} = -\hat{p} . $$ {#eq:sym-parity-xp}
Bây giờ hãy biến đổi cả hai vế của $[\hat{x}, \hat{p}] = i\hbar$. Ở vế trái có hai dấu trừ, và chúng triệt tiêu nhau. Vậy vế trái giữ nguyên. Khi ấy vế phải cũng phải giữ nguyên, và chữ $i$ không được nhận dấu sao. Phép nghịch đảo là unita.

Hãy nhớ lập luận này. Đoạn phim chạy ngược chỉ đổi dấu của động lượng, và khi đó chữ $i$ buộc phải thay đổi.

## Những mũi tên không quay ngược

Phép nghịch đảo làm gì với mômen động lượng? Trong $\mathbf{L} = \mathbf{r}\times\mathbf{p}$, cả hai thừa số đều đổi dấu. Vậy $\mathbf{L}$ giữ nguyên:
$$ \hat{\Pi}^\dagger\,\hat{\mathbf{L}}\,\hat{\Pi} = +\hat{\mathbf{L}} . $$ {#eq:sym-parity-l}
@fig:sym-vectors cho thấy vì sao. Hạt nhảy sang phía bên kia vòng tròn của nó, và ở đó nó chạy theo hướng ngược lại. Vậy nó vẫn đi vòng theo chiều cũ.

::: figure fig:sym-vectors {fig=q3-01-vectors width=1}
Một hạt chạy trên đường tròn. (a) Vị trí $\mathbf{r}$, động lượng $\mathbf{p}$ và mômen động lượng $\mathbf{L}$ của nó. (b) Sau phép nghịch đảo toàn bộ không gian, $\mathbf{r}$ và $\mathbf{p}$ đã quay ngược lại. Hạt vẫn đi vòng theo chiều cũ, và $\mathbf{L}$ vẫn là mũi tên cũ.
:::

Một đại lượng quay như một mũi tên, nhưng giữ nguyên dấu trong phép nghịch đảo, là một **vectơ trục**. F4 gọi nó là giả vectơ (@sec:tns-invariants), và cả hai tên đều được dùng. Một vectơ thông thường như $\mathbf{r}$ hay $\mathbf{p}$ được gọi là vectơ *cực* khi cần phân biệt. Spin không có hình ảnh dạng $\mathbf{r}\times\mathbf{p}$. Nhưng nó được cộng vào $\mathbf{L}$, và tổng được bảo toàn. Vậy nó phải cư xử như $\mathbf{L}$, và nó cũng là một vectơ trục.

Từ các dấu, ta suy ra ngay các tích. @tbl:sym-parity liệt kê những đại lượng quan trọng nhất. Hàng cuối là hàng thú vị. $\mathbf{S}\cdot\mathbf{p}$ cho biết một hạt có spin dọc theo đường đi của nó hay ngược lại. Nó chỉ là một con số, vậy mà nó đổi dấu trong phép nghịch đảo.

| Đại lượng | Sau phép nghịch đảo | Loại |
| --- | --- | --- |
| vị trí $\mathbf{r}$, động lượng $\mathbf{p}$, lực $\mathbf{F}$ | đổi dấu | vectơ cực |
| điện trường $\mathbf{E}$, lưỡng cực điện $\mathbf{d}$ | đổi dấu | vectơ cực |
| mômen động lượng $\mathbf{L}$, spin $\mathbf{S}$ | giữ nguyên | vectơ trục |
| từ trường $\mathbf{B}$, lưỡng cực từ $\boldsymbol{\mu}$ | giữ nguyên | vectơ trục |
| năng lượng, khoảng cách, điện tích, $\mathbf{r}\cdot\mathbf{p}$, $\mathbf{L}\cdot\mathbf{S}$ | giữ nguyên | số |
| $\mathbf{S}\cdot\mathbf{p}$, $\mathbf{E}\cdot\mathbf{B}$ | đổi dấu | số |

: Phép nghịch đảo $\mathbf{r} \to -\mathbf{r}$ làm gì với một số đại lượng. {#tbl:sym-parity}

## Những tích phân phải bằng không

Tính chẵn lẻ giúp bạn đỡ việc nhiều hơn mọi đối xứng khác. Nó cho bạn biết những tích trong $\langle a\rvert\,\hat{O}\,\lvert b\rangle$ nào bằng không, trước khi bạn viết ra một tích phân.

::: derivation der:sym-parity-rule (Quy tắc chẵn lẻ)
Cho $\lvert a\rangle$ và $\lvert b\rangle$ có tính chẵn lẻ $\pi_a$ và $\pi_b$, và cho đại lượng $O$ có dấu $\pi_O$ trong phép nghịch đảo, tức là $\hat{\Pi}^\dagger\hat{O}\hat{\Pi} = \pi_O\,\hat{O}$. Mỗi dấu trong ba dấu là $+1$ hoặc $-1$. Hãy nhìn các trạng thái đã biến đổi ở hai bên $\hat{O}$ theo hai cách.

*Tính theo các trạng thái.* $\hat{\Pi}\lvert b\rangle = \pi_b\lvert b\rangle$, và với $a$ cũng vậy. Vậy tích trong nhận thừa số $\pi_a\pi_b$.

*Tính theo đại lượng.* $\langle a\rvert\,\hat{\Pi}^\dagger\hat{O}\hat{\Pi}\,\lvert b\rangle$ bằng $\pi_O$ nhân với tích trong.

Hai kết quả phải bằng nhau. Nếu $\pi_a\pi_b$ và $\pi_O$ khác dấu, tích trong bằng trừ của chính nó, nên nó bằng không.
:::

Vậy quy tắc là
$$ \langle a\rvert\,\hat{O}\,\lvert b\rangle = 0 \qquad \text{trừ khi} \qquad \pi_a\,\pi_O\,\pi_b = +1 . $$ {#eq:sym-parity-rule}
Hãy đếm những thứ lẻ có trong tích trong. Nếu số của chúng là lẻ, tích trong bằng không. Trong @fig:sym-integrals, bạn thấy điều gì xảy ra với tích phân. Ứng với mỗi mảnh ở bên phải, có một mảnh bằng nó nhưng trái dấu ở bên trái.

::: figure fig:sym-integrals {fig=q3-01-integrals width=1}
Các hàm dưới ba dấu tích phân, với hai trạng thái thấp nhất $\psi_0$ và $\psi_1$ của một hạt trên lò xo. Phần diện tích dương màu đỏ, phần âm màu xám. (a) $\psi_0\,x\,\psi_0$, có một thừa số lẻ. (b) $\psi_0\,x\,\psi_1$, có hai thừa số lẻ. (c) $\psi_0\,x^2\,\psi_1$, có một thừa số lẻ. Chỉ tích phân (b) khác không.
:::

[[selection-rule|Quy tắc lọc lựa]] cho ánh sáng là một trường hợp của điều này. Lưỡng cực của một chuyển mức chứa vị trí $\mathbf{r}$, mà vị trí là lẻ. Vậy hai trạng thái phải có tính chẵn lẻ khác nhau. Ánh sáng đưa nguyên tử từ s sang p, nhưng không bao giờ từ s sang s hay từ s sang d (@eq:tdp-rule).

::: example ex:sym-six (Sáu tích trong của hiđrô)
Những tích trong nào sau đây phải bằng không vì tính chẵn lẻ?

(1) $\langle\mathrm{1s}\rvert\,\hat{x}\,\lvert\mathrm{1s}\rangle$ (2) $\langle\mathrm{1s}\rvert\,\hat{z}\,\lvert\mathrm{2p}\rangle$ (3) $\langle\mathrm{1s}\rvert\,\hat{z}^2\,\lvert\mathrm{2s}\rangle$ (4) $\langle\mathrm{1s}\rvert\,\hat{z}^2\,\lvert\mathrm{2p}\rangle$ (5) $\langle\mathrm{1s}\rvert\,\hat{z}\,\lvert\mathrm{3d}\rangle$ (6) $\langle\mathrm{2s}\rvert\,\hat{p}_x\hat{x}\,\lvert\mathrm{2p}\rangle$

*Đếm các thừa số lẻ.* Trạng thái p, vị trí và động lượng là lẻ. Trạng thái s và trạng thái d là chẵn.

(1) Một thừa số lẻ: bằng không. (2) Hai: được phép. (3) Hai: được phép. (4) Hai từ $z^2$ và một từ 2p, tất cả là ba: bằng không. (5) Một: bằng không. (6) Hai từ $p_xx$ và một từ 2p, tất cả là ba: bằng không.

*Kiểm tra.* Với trạng thái 2p có $m = 0$, tích trong (2) bằng 0,745 lần bán kính Bohr $a$. Nguyên tử có lưỡng cực cho chuyển mức này, và nó phát sáng.

*Đọc kết quả.* Quy tắc nói "phải bằng không" hoặc "có thể khác không". Nó không bao giờ hứa một giá trị. Với trạng thái 2p có $m = 1$, tích trong (2) cũng bằng không, nhưng vì một lí do khác. Các phép quay quanh $z$ cấm nó, và Chương 3 sẽ nói cấm thế nào.
:::

## Sắp xếp một bảng số

Giả sử bạn muốn biết các mức của một hệ phức tạp. Bạn chọn một số trạng thái cơ sở và viết ra bảng số của $\hat{H}$. Rồi máy tính tìm các giá trị riêng của nó. Nếu hệ có gương, trước hết hãy sắp xếp cơ sở. Đặt mọi trạng thái chẵn lên trước và mọi trạng thái lẻ ra sau. $\hat{H}$ là chẵn, nên mọi số nằm giữa một trạng thái chẵn và một trạng thái lẻ đều bằng không. Bảng tách thành hai khối, @fig:sym-blocks.

::: figure fig:sym-blocks {fig=q3-01-blocks width=1}
Cùng một bảng, vẽ hai lần. Nó thuộc về một chiếc hộp có một cái bướu ở giữa, trong cơ sở gồm tám trạng thái thấp nhất của chiếc hộp trống. Vòng tròn đỏ là số dương, vòng tròn xám là số âm, và diện tích cho biết độ lớn. (a) Các trạng thái xếp theo năng lượng. (b) Bốn trạng thái chẵn trước, rồi đến bốn trạng thái lẻ.
:::

Mỗi khối là một bài toán riêng. Thay cho một bảng 8 hàng, bạn có hai bảng 4 hàng. Công việc tìm giá trị riêng của một bảng tăng gần như theo luỹ thừa ba của số hàng. Vậy hai nửa chỉ cần $2 \times (\frac12)^3$, tức là một phần tư công việc. Càng nhiều đối xứng thì càng nhiều khối, và khối càng nhỏ. Khi bảng tách thành những khối chỉ có một hàng, đối xứng đã một mình giải xong bài toán. Đó là điều đã xảy ra với vòng nguyên tử.

## Định luật có thể có, còn trạng thái có thể không

Một trạng thái có tính chẵn lẻ xác định thì không có lưỡng cực điện. $\hat{\mathbf{d}}$ là lẻ, nên trung bình của nó bằng không theo @eq:sym-parity-rule. Nếu một mức chỉ có một trạng thái, trạng thái này có tính chẵn lẻ xác định (@eq:sym-shared). Vậy không nguyên tử nào ở một mức như thế có lưỡng cực của riêng mình.

Nhưng nhà hoá học nào cũng biết rằng amoniac có lưỡng cực. Sao lại thế được? Ở hai mức thấp nhất của amoniac, trạng thái là chẵn hoặc lẻ, và ở cả hai, lưỡng cực trung bình bằng không. Hai mức chỉ cách nhau $\qty{98.7}{\micro eV}$ (@eq:brk-ammonia). Một điện trường nhỏ của phân tử bên cạnh đã đủ để trộn chúng. Trạng thái trộn có nguyên tử nitơ phần lớn ở một phía, và nó có lưỡng cực. Định luật của phân tử có gương, còn trạng thái này thì không. Ở đây không có mâu thuẫn nào, như bạn đã thấy với electron ở nguyên tử 1 của vòng.

Có phải định luật của *mọi* hệ đều đối xứng như vậy không? Với nguyên tử và phân tử thì đúng, chừng nào chỉ xét ánh sáng và lực điện. Năng lượng của chúng chứa các khoảng cách và những tích như $\mathbf{L}\cdot\mathbf{S}$, tất cả đều giữ nguyên. Một số hạng như $\mathbf{S}\cdot\mathbf{p}$ sẽ phá vỡ cái gương, và trong lực điện không có số hạng nào như thế. Có lực nào khác của tự nhiên chứa nó không, đó không phải là câu hỏi cho một phép tính. Bạn phải hỏi tự nhiên, và trong @fig:sym-opening bạn đã thấy câu trả lời của nó.

::: check chk:sym-parity
1. Mômen lực $\mathbf{r}\times\mathbf{F}$ là vectơ cực hay vectơ trục? Còn tích $\mathbf{p}\times\mathbf{B}$?
2. Với một hạt trên lò xo, tích trong nào sau đây có thể khác không: $\langle0\rvert\,\hat{x}^3\,\lvert1\rangle$, $\langle1\rvert\,\hat{p}\,\lvert3\rangle$, $\langle2\rvert\,\hat{x}\hat{p}\,\lvert0\rangle$?
3. Bảng của một hệ có gương có 10 trạng thái cơ sở chẵn và 6 trạng thái cơ sở lẻ. Trong 256 số của bảng, bao nhiêu số chắc chắn bằng không?
:::
