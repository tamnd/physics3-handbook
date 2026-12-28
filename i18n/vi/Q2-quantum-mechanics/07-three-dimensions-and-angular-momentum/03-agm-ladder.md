---
title: Cái thang có hai đầu
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/03-agm-ladder.md
source_hash: "e812dcc6"
translator: agent
reviewed_by: ""
---

Với dao động tử, ta đã tìm ra mọi mức mà không phải giải phương trình nào (@sec:qho-ladder). Một toán tử đưa từ trạng thái này sang trạng thái kế tiếp, bằng một bước lúc nào cũng như nhau. Cái thang ấy có một bậc thấp nhất, và từ đó ta đọc ra các năng lượng. Mômen động lượng cũng có một cái thang như vậy. Thang này hết ở phía dưới, và cũng hết ở phía trên, vì một thành phần của mũi tên không bao giờ dài hơn cả mũi tên. Có hai đầu, ta biết được nhiều hơn là chỉ có một.

## Một bước lên và một bước xuống

Lấy các trạng thái chung của $\hat{L}^2$ và $\hat{L}_z$. Viết giá trị của chúng thành những số thuần tuý nhân với $\hbar^2$ và $\hbar$:
$$ \hat{L}^2\,\lvert\lambda, m\rangle = \lambda\hbar^2\,\lvert\lambda, m\rangle , \qquad \hat{L}_z\,\lvert\lambda, m\rangle = m\hbar\,\lvert\lambda, m\rangle . $$ {#eq:agm-names}
Ta chưa biết $\lambda$ và $m$ có thể là những số nào. Đó chính là câu hỏi.

Ở mục trước, hàm $x$ được ghép từ $x + iy$ và $x - iy$, và hai hàm này có giá trị xác định. Hãy làm như thế với các toán tử:
$$ \hat{L}_+ = \hat{L}_x + i\hat{L}_y , \qquad \hat{L}_- = \hat{L}_x - i\hat{L}_y . $$ {#eq:agm-ladder}
Chúng không phải là toán tử Hermite, nên không phải là những đại lượng mà bạn đo được. Chúng là dụng cụ. Giao hoán tử của chúng với $\hat{L}_z$ có ngay từ @eq:agm-algebra:
$$ [\hat{L}_z, \hat{L}_\pm] = i\hbar\,\hat{L}_y \pm i\,(-i\hbar\,\hat{L}_x) = \pm\hbar\,\hat{L}_\pm . $$ {#eq:agm-ladder-commutator}

::: derivation der:agm-step (Tác dụng của $\hat{L}_+$ lên một trạng thái)
Cho $\hat{L}_z$ tác dụng lên $\hat{L}_+\lvert\lambda, m\rangle$. Theo @eq:agm-ladder-commutator, bạn được đổi chỗ hai toán tử nếu cộng thêm $\hbar\hat{L}_+$:
$$ \hat{L}_z\,\hat{L}_+\,\lvert\lambda, m\rangle = \bigl(\hat{L}_+\hat{L}_z + \hbar\hat{L}_+\bigr)\,\lvert\lambda, m\rangle = (m + 1)\hbar\;\hat{L}_+\,\lvert\lambda, m\rangle . $$
Vậy trạng thái mới lại có $L_z$ xác định, và giá trị của nó lớn hơn một lượng $\hbar$. $\hat{L}^2$ giao hoán với cả hai phần của $\hat{L}_+$, nên $\lambda$ giữ nguyên. Với $\hat{L}_-$ thì dấu đổi, và bước đi xuống.
:::

Độ dài của mũi tên giữ nguyên, còn thành phần của nó dọc theo $z$ thay đổi từng bước $\hbar$.

## Hai đầu thang

Bạn có leo mãi được không? Không. Trong mọi trạng thái, giá trị trung bình của $L_x^2$ và $L_y^2$ không âm, vì đó là trung bình của các bình phương. Trong trạng thái $\lvert\lambda, m\rangle$ tổng của chúng là $\lambda\hbar^2 - m^2\hbar^2$. Vậy
$$ m^2 \le \lambda . $$ {#eq:agm-bound}
Thang phải dừng ở cả phía trên lẫn phía dưới. Cũng như với dao động tử, nó chỉ có một cách để dừng: ở bậc cuối cùng, bước tiếp theo cho kết quả bằng không.

::: derivation der:agm-values (Cả hai đầu cùng một lúc)
Ta cần tích của hai bước. Hãy nhân ra, và giữ đúng thứ tự:
$$ \hat{L}_-\hat{L}_+ = \hat{L}_x^2 + \hat{L}_y^2 + i\,(\hat{L}_x\hat{L}_y - \hat{L}_y\hat{L}_x) = \hat{L}^2 - \hat{L}_z^2 - \hbar\,\hat{L}_z . $$ {#eq:agm-down-up}

*Đầu trên.* Gọi số lớn nhất là $l$. Ở đó $\hat{L}_+$ cho không, nên $\hat{L}_-\hat{L}_+$ cũng cho không:
$$ 0 = \lambda - l^2 - l , \qquad \text{nên} \qquad \lambda = l\,(l + 1) . $$ {#eq:agm-top-rung}

*Đầu dưới.* Gọi số nhỏ nhất là $l'$. Theo thứ tự ngược lại, dấu cuối cùng đổi, $\hat{L}_+\hat{L}_- = \hat{L}^2 - \hat{L}_z^2 + \hbar\,\hat{L}_z$. Ở đó $\hat{L}_-$ cho không, nên $\lambda = l'(l' - 1)$.

*Ghép lại.* Cả hai biểu thức là cùng một $\lambda$, và $l(l + 1) = l'(l' - 1)$ có hai nghiệm. Một nghiệm là $l' = l + 1$. Nó nằm trên cả đầu trên, nên bị loại. Nghiệm kia là $l' = -l$.

*Các bước.* Đi từ $-l$, bạn đến $l$ bằng những bước 1. Vậy khoảng cách $2l$ là một số nguyên, bằng 0 hoặc lớn hơn.
:::

::: theorem thm:agm-values (Các giá trị của một mômen động lượng) {lean="none: the proof by a ladder in a space with a finite basis is planned as a box of this handbook"}
Nếu ba toán tử thoả mãn @eq:agm-algebra, thì các trạng thái chung của $\hat{L}^2$ và $\hat{L}_z$ có các giá trị
$$ L^2 = l\,(l + 1)\,\hbar^2 , \qquad L_z = m_l\,\hbar , \qquad m_l = -l,\, -l + 1,\, \dots,\, l , $$ {#eq:agm-values}
trong đó $l$ là một trong các số $0, \frac12, 1, \frac32, 2, \dots$ Mỗi $l$ có $2l + 1$ giá trị của $m_l$.
:::

Số $l$ là **số lượng tử quỹ đạo**. Nó định độ dài của mũi tên. Số kia là số lượng tử từ $m_l$ của @eq:stg-lz, và nó định thành phần dọc theo $z$. Bây giờ trạng thái có tên là $\lvert l, m_l\rangle$.

Chỉ có thế thôi, @fig:agm-ladder. Ba giao hoán tử đã cho ra cả danh sách, không cần hàm sóng nào, cũng không cần phương trình cho hàm sóng. Danh sách thậm chí có những cột mà ta không đòi hỏi, là các cột có số nửa nguyên. Với một hạt chuyển động trong không gian, chúng không xuất hiện, và Mục 4 cho thấy vì sao. Nhưng tự nhiên có dùng chúng. Spin của electron chính là cột có $l = \frac12$.

::: figure fig:agm-ladder {fig=q2-07-ladder width=1}
Các thang của mômen động lượng. Mỗi cột thuộc về một $l$, và mỗi bậc là một giá trị có thể có của $L_z$. Các đường cong nét đứt là $\pm\sqrt{l(l+1)}$, độ dài của mũi tên. Các bậc luôn nằm bên trong. Những cột có số nửa nguyên được vẽ bằng màu xám.
:::

## Vì sao là $l(l+1)$ mà không phải $l^2$

Hãy nhìn bậc trên cùng. Thành phần theo $z$ là $l\hbar$, còn bình phương của độ dài là $l^2\hbar^2 + l\hbar^2$. Độ dài lớn hơn thành phần. Vậy ngay cả trong trạng thái này, mũi tên cũng không chỉ dọc theo $z$. Còn thừa lại một phần cho hai thành phần kia:
$$ \langle L_x^2\rangle + \langle L_y^2\rangle = l\,\hbar^2 . $$

Có bắt buộc phải như vậy không? Giả sử mũi tên chỉ đúng theo $z$. Khi ấy $L_x$ và $L_y$ đều chắc chắn bằng không, và $L_z$ cũng xác định. Ta đã thấy rằng cả ba chỉ cùng xác định khi không có mômen động lượng nào hết. Vậy phải thừa lại một phần. Hệ thức bất định còn cho biết phần ấy là bao nhiêu. Quay trạng thái quanh $z$ thì không có gì thay đổi, nên $L_x$ và $L_y$ chia đều phần còn lại:
$$ \Delta L_x = \Delta L_y = \hbar\,\sqrt{l/2} , \qquad \Delta L_x\,\Delta L_y = \tfrac12\,l\,\hbar^2 . $$ {#eq:agm-top-spreads}
Giới hạn của @eq:agm-spreads là $\frac{\hbar}{2} \cdot l\hbar$, đúng bằng thế. Bậc trên cùng xác định đến hết mức mà hệ thức cho phép. Số $l$ thêm vào trong $l(l+1)$ là cái giá nhỏ nhất phải trả.

Bạn có thể diễn tả điều này bằng một góc. Côsin của góc giữa mũi tên và trục là $m_l/\sqrt{l(l+1)}$, và ở bậc trên cùng nó là $\sqrt{l/(l+1)}$. Với $l = 1$ góc ấy là $45°$, @fig:agm-tilt. Nó nhỏ dần khi $l$ tăng, gần như $1/\sqrt{l}$. Một bánh xe có $\qty{1}{J.s}$ thì có $l \approx 10^{34}$. Mũi tên của nó có thể chỉ dọc theo trục, chỉ lệch một góc $10^{-17}$ radian. Ở khoảng cách của Mặt Trời, độ lệch này chưa đến hai phần nghìn milimét. Chẳng lạ gì khi không ai nhận ra nó ở các bánh xe.

::: figure fig:agm-tilt {fig=q2-07-tilt width=1 interactive=agm-cone}
Mũi tên trong trạng thái có $L_z$ lớn nhất, với ba giá trị của $l$, tất cả vẽ dài bằng nhau. Góc với trục là $45°$ khi $l = 1$, $35{,}3°$ khi $l = 2$ và $17{,}5°$ khi $l = 10$. Hình elip nét đứt nói rằng hai thành phần kia không có giá trị. Mũi tên không chạy vòng trên đó. Trong hình động, hãy chọn $l$ và $m_l$, rồi đo thành phần theo $x$ nhiều lần.
:::

Bây giờ trở lại kính thiên văn. Năng lượng của một phân tử quay với mômen quán tính $I$ là $L^2/2I$. Cái thang cho
$$ E_l = \frac{\hbar^2}{2I}\,l\,(l + 1) , $$ {#eq:agm-turning}
và đó là các số 0, 2, 6, 12, 20 của @fig:agm-two-ladders. Phân tử có $l = 2$ mang năng lượng gấp ba lần phân tử có $l = 1$. Các vạch có tỉ số 1, 2, 3, 4. Bạn đang nhìn thấy hệ thức bất định trên bầu trời.

## Các thành phần ngang

Trạng thái $\lvert l, l\rangle$ có $L_z$ xác định. Nếu có người đo $L_x$ thì sao? Ta cần biết độ lớn của các bước.

::: derivation der:agm-roots (Thừa số của các bước)
$\hat{L}_+\lvert l, m_l\rangle$ là một số nhân với $\lvert l, m_l + 1\rangle$. Bình phương của số ấy là bình phương độ dài của ket mới. Khi $\hat{L}_+$ chuyển sang phía bên kia của dấu ngoặc, nó thành $\hat{L}_-$. Vậy theo @eq:agm-down-up
$$ \langle l, m_l\rvert\,\hat{L}_-\hat{L}_+\,\lvert l, m_l\rangle = \hbar^2\,\bigl(l(l + 1) - m_l^2 - m_l\bigr) . $$
:::

Lấy căn, và làm tương tự cho chiều xuống, ta được
$$ \hat{L}_\pm\,\lvert l, m_l\rangle = \hbar\,\sqrt{l(l + 1) - m_l(m_l \pm 1)}\;\lvert l, m_l \pm 1\rangle . $$ {#eq:agm-roots}
Ở bậc trên cùng căn bằng không, đúng như phải thế.

::: example ex:agm-l-one (Ba trạng thái có $l = 1$)
Hãy tìm bảng của $\hat{L}_x$ với $l = 1$, và các xác suất cho $L_x$ trong trạng thái $\lvert 1, 1\rangle$.

*Các bước.* Với $l = 1$ mọi căn đều là $\sqrt2$. $\hat{L}_+$ đưa từ $-1$ đến $0$ và từ $0$ đến $1$, còn $\hat{L}_-$ đưa ngược lại.

*Bảng.* Từ @eq:agm-ladder ta có $\hat{L}_x = \frac12(\hat{L}_+ + \hat{L}_-)$. Xếp các trạng thái theo thứ tự $m_l = 1, 0, -1$ thì
$$ \hat{L}_x = \frac{\hbar}{\sqrt2}\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} . $$ {#eq:agm-lx-table}

*Giá trị.* Bạn đã biết bảng này. Chỉ khác một thừa số, nó là năng lượng của ba cái giếng xếp hàng (@ex:cmt-three-wells). Dãy $(1, \sqrt2, 1)/2$ thuộc về $L_x = +\hbar$, dãy $(1, 0, -1)/\sqrt2$ thuộc về 0, và $(1, -\sqrt2, 1)/2$ thuộc về $-\hbar$. Vậy $L_x$ có đúng ba giá trị như $L_z$. Phải như thế, vì không gian không có trục nào đặc biệt.

*Xác suất.* Trạng thái $\lvert 1, 1\rangle$ là dãy $(1, 0, 0)$. Dấu ngoặc của nó với ba trạng thái kia là $\frac12$, $\frac{1}{\sqrt2}$ và $\frac12$. Các bình phương là $\frac14$, $\frac12$ và $\frac14$.

*Kiểm tra.* Trung bình của $L_x$ bằng không. Trung bình của $L_x^2$ là $(\frac14 + \frac14)\hbar^2 = \frac12\hbar^2$, đúng như ở @eq:agm-top-spreads.
:::

@fig:agm-sideways cho thấy điều tương tự với $l$ lớn hơn. Mọi giá trị từ $-l\hbar$ đến $l\hbar$ đều có thể xảy ra, nhưng các giá trị lớn trở nên hiếm. Các cột làm thành một cái bướu có độ tản $\hbar\sqrt{l/2}$. Tính theo đơn vị $l\hbar$ của cả độ dài, cái bướu ngày càng hẹp. Với một bánh xe, nó chẳng còn lại gì, và $L_x$ bằng không như trong cơ học.

::: figure fig:agm-sideways {fig=q2-07-sideways width=1}
Phép đo $L_x$ trong trạng thái có $L_z$ lớn nhất. Mỗi cột là xác suất của một giá trị. (a) $l = 1$. (b) $l = 4$. (c) $l = 20$. Theo phương ngang, các giá trị được chia cho giá trị lớn nhất, $l\hbar$.
:::

::: check chk:agm-ladder
1. Một mômen động lượng có $l = 3$. Hãy viết ra mọi giá trị của $L_z$, và độ dài của mũi tên theo đơn vị $\hbar$.
2. Trong một thí nghiệm, một thành phần của mômen động lượng có đúng bốn giá trị có thể có. $l$ bằng bao nhiêu?
3. Trong trạng thái $\lvert 2, 0\rangle$, thành phần theo $z$ chắc chắn bằng không. Mômen động lượng có bằng không không? $\langle L_x^2\rangle$ lớn bao nhiêu?
:::
