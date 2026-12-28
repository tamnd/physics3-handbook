---
title: Một đại lượng là một ma trận
source: content/Q2-quantum-mechanics/05-the-formalism/04-brk-observables.md
source_hash: "44740d64"
translator: agent
reviewed_by: ""
---

Tấm phim chỉ nói có hoặc không. Phần lớn dụng cụ nói được nhiều hơn: đồng hồ đo chỉ một con số, chiếc cân chỉ khối lượng, quang phổ chỉ năng lượng. Các trạng thái và tích trong ở những mục trước chưa chứa những con số như thế. Mục này đưa chúng vào. Cuối cùng, cả một phép đo, với mọi kết quả có thể có và mọi xác suất, nằm gọn trong một bảng bốn số.

## Dụng cụ có hai lối ra

Tấm phim có một điểm yếu. Những photon bị nó chặn thì mất luôn. Một tinh thể canxit làm tốt hơn. Trên mặt nó có một vạch, và nó tách một chùm sáng thành hai. Photon có hướng dọc theo vạch thì đi ra ở lối trên. Photon có hướng vuông góc với vạch thì đi ra ở lối dưới. E3 giải thích tinh thể làm điều đó thế nào. Với chúng ta, chỉ kết quả là quan trọng: không photon nào bị mất, và mỗi photon chọn một trong hai lối ra.

Hãy đặt sau mỗi lối ra một máy dò, @fig:brk-crystal. Khi máy trên kêu, hãy ghi $+1$. Khi máy dưới kêu, hãy ghi $-1$. Bây giờ ta có một đại lượng, gọi là $A$, đo được trên mọi photon và có hai giá trị. Các con số này do ta chọn. Với một dụng cụ đo năng lượng, thiên nhiên sẽ chọn thay ta.

::: figure fig:brk-crystal {fig=q2-05-crystal width=1}
Một đại lượng có hai giá trị. (a) Tinh thể canxit gửi mỗi photon tới một trong hai máy dò. Vạch trên mặt nó đứng ở góc $\theta$. (b) Kết quả của ba mươi photon với $P_+ = 0{,}8$, được mô phỏng. Trung bình của chúng gần 0,6, dù không kết quả nào bằng 0,6.
:::

Cho vạch đứng ở $0°$. Photon ở trạng thái $a\,\lvert\mathrm{H}\rangle + b\,\lvert\mathrm{V}\rangle$ cho $+1$ với xác suất $|a|^2$ và cho $-1$ với xác suất $|b|^2$. Vậy trung bình của nhiều kết quả là
$$ \langle A\rangle = (+1)\,|a|^2 + (-1)\,|b|^2 . $$ {#eq:brk-two-values}
Với photon có hướng $\alpha$, nó bằng $\cos^2\alpha - \sin^2\alpha = \cos 2\alpha$, tức là đường cong trong @fig:brk-mean.

::: figure fig:brk-mean {fig=q2-05-mean width=0.85}
Giá trị trung bình của tinh thể ở $0°$ đối với các photon có hướng $\alpha$. Đường cong là $\cos 2\alpha$. Mỗi chấm là trung bình của 100 kết quả bằng $+1$ hoặc $-1$, được mô phỏng. Các chấm ít tản mạn nhất ở nơi kết quả là chắc chắn.
:::

## Các con số chuyển vào một bảng

*Ma trận* là một bảng số biến một danh sách thành một danh sách mới. Mỗi hàng cho một số mới: nhân hàng với cột, từng cặp số một, rồi cộng lại. Ví dụ
$$ \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 2\cdot1 + 1\cdot2 \\ 0\cdot1 + 3\cdot2 \end{pmatrix} = \begin{pmatrix} 4 \\ 6 \end{pmatrix} . $$
Bây giờ hãy nhìn lại giá trị trung bình. Ta có thể viết nó với một ma trận chứa hai kết quả:
$$ \langle A\rangle = \begin{pmatrix} a^* & b^* \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} . $$
Ma trận biến cột thành $(a, -b)$, và hàng biến nó thành $a^*a - b^*b$. Trong ngôn ngữ của ket, ma trận là một toán tử $\hat{A}$. Nó nhận một ket và trả lại một ket khác. Ở đây nó làm như sau:
$$ \hat{A}\,\lvert\mathrm{H}\rangle = \lvert\mathrm{H}\rangle , \qquad \hat{A}\,\lvert\mathrm{V}\rangle = -\lvert\mathrm{V}\rangle . $$
Vậy giá trị trung bình là một bra, một toán tử và một ket:
$$ \langle A\rangle = \langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle . $$ {#eq:brk-mean}
Bạn đã gặp dạng này rồi, ở động lượng trung bình trong @eq:wfn-mean-p-operator. Ở đó, toán tử là $-i\hbar\,\partial/\partial x$, còn hàng nhân cột là một tích phân.

Một đại lượng đo được gọi là một **đại lượng quan sát được**. Toán tử của nó là một nơi cất các câu trả lời. Nó biết các giá trị có thể có, và với mỗi giá trị, nó biết trạng thái chắc chắn cho ra giá trị ấy.

Làm sao tìm được ma trận của một toán tử? Hãy cho nó tác dụng lên ket cơ sở thứ nhất, rồi viết các thành phần của kết quả vào cột thứ nhất. Ket cơ sở thứ hai cho cột thứ hai. Đánh số các ket cơ sở là 1 và 2, thì số ở hàng $j$ và cột $k$ là
$$ A_{jk} = \langle j\rvert\,\hat{A}\,\lvert k\rangle . $$ {#eq:brk-elements}
Nó được gọi là một *phần tử ma trận*.

## Xoay tinh thể

Bây giờ hãy xoay tinh thể để vạch của nó đứng ở góc $\theta$. Đại lượng đã thay đổi. Nó chắc chắn cho $+1$ ở trạng thái $\lvert\theta\rangle$, và cho $-1$ ở trạng thái $\lvert\theta + 90°\rangle$. Trong cơ sở dọc theo vạch, ma trận của nó vẫn như cũ. Trong cơ sở của ta, đó là một ma trận khác.

::: derivation der:brk-crystal (Ma trận của tinh thể đã xoay)
Trong @der:brk-turn, ta đã viết $\lvert\mathrm{H}\rangle$ bằng các ket của cơ sở đã xoay. Thay $\beta$ bằng $\theta$, nó là $\cos\theta\,\lvert\theta\rangle - \sin\theta\,\lvert\theta + 90°\rangle$. Toán tử giữ nguyên ket thứ nhất và đổi dấu ket thứ hai:
$$ \hat{A}\,\lvert\mathrm{H}\rangle = \cos\theta\,\lvert\theta\rangle + \sin\theta\,\lvert\theta + 90°\rangle . $$
Hãy trở về cơ sở của ta nhờ @eq:brk-alpha. Dọc theo $\lvert\mathrm{H}\rangle$, kết quả này có thành phần $\cos^2\theta - \sin^2\theta = \cos 2\theta$, còn dọc theo $\lvert\mathrm{V}\rangle$ là $2\sin\theta\cos\theta = \sin 2\theta$. Đây là cột thứ nhất.

Tương tự, $\hat{A}\,\lvert\mathrm{V}\rangle = \sin\theta\,\lvert\theta\rangle - \cos\theta\,\lvert\theta + 90°\rangle$ có các thành phần $\sin 2\theta$ và $-\cos 2\theta$. Đây là cột thứ hai.
:::

Vậy ma trận của tinh thể đã xoay là
$$ \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix} . $$ {#eq:brk-crystal}
Hãy thử nó với một photon ở trạng thái $\lvert\mathrm{H}\rangle$. @eq:brk-mean lấy ra số ở góc trên bên trái, $\cos 2\theta$. Và thế là đúng, vì góc giữa photon và vạch bằng $\theta$.

## Những giá trị nằm trong ma trận

Ta thường phải đi theo chiều ngược lại. Ai đó đưa cho bạn một ma trận, và bạn muốn biết dụng cụ có thể chỉ những số nào. Những trạng thái nào cho một kết quả chắc chắn?

Hãy xem toán tử làm gì với một trạng thái chắc chắn cho giá trị $\lambda$. Với tinh thể, nó nhân trạng thái với kết quả, tức là với $+1$ hoặc với $-1$. Vậy ta tìm những trạng thái thoả mãn
$$ \hat{A}\,\lvert\psi\rangle = \lambda\,\lvert\psi\rangle . $$ {#eq:brk-eigen}
Một số $\lambda$ mà với nó phương trình này có nghiệm gọi là một *giá trị riêng* của toán tử, và trạng thái ấy gọi là một *vectơ riêng*. Ket không thì không tính. @fig:brk-ellipse cho thấy điều gì đặc biệt ở đây. Ma trận xoay hầu hết các mũi tên sang hướng khác. Dọc theo một vài hướng, nó chỉ kéo dài hoặc co ngắn chúng.

::: figure fig:brk-ellipse {fig=q2-05-ellipse width=1}
Ma trận làm gì với các mũi tên. (a) Tám mũi tên có độ dài 1. (b) Cũng những mũi tên ấy sau khi qua ma trận có các hàng $(1;\ 0{,}5)$ và $(0{,}5;\ 1)$. Đường tròn đã thành một elip. Hai mũi tên đậm vẫn nằm trên đường thẳng cũ. Một mũi tên đã dài ra thành 1,5, mũi tên kia đã co lại còn 0,5, và đó là các giá trị riêng.
:::

Với ma trận hai hàng, bạn tìm được các giá trị riêng bằng tay. Với các thành phần $(a, b)$, @eq:brk-eigen nói rằng
$$ (A_{11} - \lambda)\,a + A_{12}\,b = 0 , \qquad A_{21}\,a + (A_{22} - \lambda)\,b = 0 . $$
Mỗi phương trình cho biết tỉ số giữa $a$ và $b$. Hai phương trình phải cho cùng một tỉ số, nếu không thì chỉ còn $a = b = 0$. Nhân phương trình thứ nhất với $A_{22} - \lambda$, phương trình thứ hai với $A_{12}$, rồi trừ. Các số hạng có $b$ mất đi, và hệ số đứng trước $a$ phải bằng không:
$$ (A_{11} - \lambda)(A_{22} - \lambda) - A_{12}\,A_{21} = 0 . $$ {#eq:brk-det}
Vế trái gọi là định thức của bảng: tích trên đường chéo này trừ đi tích trên đường chéo kia. Đây là một phương trình bậc hai theo $\lambda$, nên có hai giá trị riêng.

::: example ex:brk-eigen (Dụng cụ này có thể chỉ những số nào?)
Một dụng cụ dành cho photon có ma trận với các hàng $(0{,}6;\ 0{,}8)$ và $(0{,}8;\ -0{,}6)$. Hãy tìm các giá trị của nó, và các xác suất đối với một photon ở trạng thái $\lvert\mathrm{H}\rangle$.

*Các giá trị.* $(0{,}6 - \lambda)(-0{,}6 - \lambda) - 0{,}64 = \lambda^2 - 0{,}36 - 0{,}64 = 0$. Vậy $\lambda = +1$ hoặc $\lambda = -1$.

*Các trạng thái.* Với $\lambda = +1$, phương trình thứ nhất cho $-0{,}4a + 0{,}8b = 0$, nên $a = 2b$. Với độ dài 1, trạng thái là $(2, 1)/\sqrt5 = (0{,}894;\ 0{,}447)$. Với $\lambda = -1$, ta được $1{,}6a + 0{,}8b = 0$, và trạng thái là $(-1, 2)/\sqrt5$. Hai trạng thái vuông góc với nhau.

*Các xác suất.* Tích trong của trạng thái thứ nhất với $\lvert\mathrm{H}\rangle$ là 0,894, vậy $+1$ xuất hiện với xác suất 0,8, còn $-1$ với xác suất 0,2. Trung bình là $0{,}8 - 0{,}2 = 0{,}6$. Số ở góc trên bên trái cũng nói thế.

Dụng cụ này chính là tinh thể của ta. Trạng thái $(0{,}894;\ 0{,}447)$ có hướng $26{,}6°$. Với góc $\theta$ này, @eq:brk-crystal cho $\cos 2\theta = 0{,}6$.
:::

Bạn đã giải @eq:brk-eigen nhiều lần rồi. Phương trình Schrödinger của trạng thái dừng là $\hat{H}\psi = E\psi$. Các mức của hộp và của lò xo là các giá trị riêng của năng lượng, còn các trạng thái dừng là các vectơ riêng của nó. Ở @sec:sst-matrix, máy tính đã tìm chúng từ một ma trận, và bây giờ bạn biết vì sao được phép làm thế.

Đây là quy tắc tổng quát. Một phép đo $A$ cho một trong các giá trị riêng $a_n$ của $\hat{A}$. Gọi $\lvert a_n\rangle$ là vectơ riêng ứng với $a_n$. Khi hệ ở trạng thái $\lvert\psi\rangle$, xác suất của $a_n$ là
$$ P(a_n) = \bigl|\langle a_n\vert\psi\rangle\bigr|^2 . $$ {#eq:brk-prob}
Từ đó suy ra @eq:brk-mean.

::: derivation der:brk-mean (Trung bình từ các giá trị riêng)
Giả sử các vectơ riêng là một cơ sở. Như trong @eq:brk-parts, $\lvert\psi\rangle$ là tổng của mọi $\lvert a_n\rangle\,\langle a_n\vert\psi\rangle$. Toán tử nhân mỗi vectơ riêng với giá trị riêng của nó:
$$ \hat{A}\,\lvert\psi\rangle = \sum_n a_n\,\lvert a_n\rangle\,\langle a_n\vert\psi\rangle . $$
Bây giờ hãy nhân với bra $\langle\psi\rvert$. Trước mỗi số hạng xuất hiện $\langle\psi\vert a_n\rangle$, tức là $\langle a_n\vert\psi\rangle$ có dấu sao. Vậy
$$ \langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle = \sum_n a_n\,\bigl|\langle a_n\vert\psi\rangle\bigr|^2 = \sum_n a_n\,P(a_n) . $$
Đây là tổng của mỗi giá trị nhân với xác suất của nó, tức là giá trị trung bình.
:::

## Những bảng nào được phép

Không phải bảng bốn số nào cũng mô tả một dụng cụ. Đồng hồ đo chỉ những số thực. Và hai kết quả khác nhau loại trừ nhau, nên hai trạng thái ứng với chúng phải trực giao. Có một tính chất đơn giản bảo đảm cả hai điều. Hãy lấy đối xứng bảng qua đường chéo của nó, rồi đặt dấu sao vào mỗi số. Nếu bảng vẫn như trước, nó được gọi là *Hermite*:
$$ A_{jk} = A_{kj}^* . $$ {#eq:brk-hermitian}
Khi đó, các số trên đường chéo là số thực. Bảng trong @ex:brk-eigen có tính chất này, và @eq:brk-crystal có nó với mọi góc.

Đối với tích trong, tính chất này nói rằng bạn được đổi chỗ hai trạng thái nếu thêm một dấu sao. Hãy viết $\langle\phi\rvert\,\hat{A}\,\lvert\psi\rangle$ thành tổng của mọi $\phi_j^*A_{jk}\psi_k$. Thêm dấu sao, nó thành tổng của mọi $\phi_jA_{jk}^*\psi_k^* = \psi_k^*A_{kj}\phi_j$. Vậy
$$ \langle\phi\rvert\,\hat{A}\,\lvert\psi\rangle^* = \langle\psi\rvert\,\hat{A}\,\lvert\phi\rangle . $$ {#eq:brk-hermitian-bracket}

::: derivation der:brk-real (Các giá trị riêng là số thực)
Cho $\hat{A}\,\lvert\lambda\rangle = \lambda\,\lvert\lambda\rangle$, và cho $\lvert\lambda\rangle$ có độ dài 1. Nhân với bra $\langle\lambda\rvert$:
$$ \langle\lambda\rvert\,\hat{A}\,\lvert\lambda\rangle = \lambda\,\langle\lambda\vert\lambda\rangle = \lambda . $$
Đặt dấu sao vào cả hai vế. Theo @eq:brk-hermitian-bracket, vế trái không đổi khi hai trạng thái là một. Vậy vế phải cũng không đổi: $\lambda^* = \lambda$, và $\lambda$ là số thực.
:::

::: derivation der:brk-orthogonal (Các vectơ riêng vuông góc với nhau)
Cho $\lvert\lambda\rangle$ và $\lvert\mu\rangle$ là hai vectơ riêng có giá trị riêng $\lambda$ và $\mu$ khác nhau. Hãy tính $\langle\mu\rvert\,\hat{A}\,\lvert\lambda\rangle$ theo hai cách. Trước hết, cho toán tử tác dụng lên $\lvert\lambda\rangle$:
$$ \langle\mu\rvert\,\hat{A}\,\lvert\lambda\rangle = \lambda\,\langle\mu\vert\lambda\rangle . $$
Sau đó dùng @eq:brk-hermitian-bracket, và cho nó tác dụng lên $\lvert\mu\rangle$. Ta đã biết $\mu$ là số thực:
$$ \langle\mu\rvert\,\hat{A}\,\lvert\lambda\rangle = \langle\lambda\rvert\,\hat{A}\,\lvert\mu\rangle^* = \bigl(\mu\,\langle\lambda\vert\mu\rangle\bigr)^* = \mu\,\langle\mu\vert\lambda\rangle . $$
Hai kết quả bằng nhau, nên $(\lambda - \mu)\,\langle\mu\vert\lambda\rangle = 0$. Thừa số thứ nhất khác không. Vậy thừa số thứ hai bằng không.
:::

Vài dòng này đúng cho những bảng có kích thước bất kì. Với các trạng thái có vô số thành phần thì cần cẩn thận đôi chút, và ta sẽ trở lại điều đó. Còn một sự thật nữa mà ta chỉ nêu ra: một ma trận Hermite có $N$ hàng luôn có $N$ vectơ riêng trực giao, đủ để làm một cơ sở (math3:A2, Chương 9). Vậy mọi trạng thái đều viết được qua chúng, và xác suất của mọi kết quả cộng lại bằng 1.

Ở Chương 2, bạn đã phải tính một tích phân dài để thấy các trạng thái của hộp trực giao với nhau. Bây giờ bạn thấy đó không phải là chuyện tình cờ. Chúng là các vectơ riêng của năng lượng, với những giá trị riêng khác nhau.

::: example ex:brk-spin (Một bảng có số $i$)
Các hàng $(0, -i)$ và $(i, 0)$ tạo thành một bảng Hermite. Điều kiện định thức của nó là $\lambda^2 - (-i)(i) = \lambda^2 - 1 = 0$. Vậy đại lượng này cũng có các giá trị $+1$ và $-1$.

Hãy cho nó tác dụng lên $\lvert\mathrm{C}_+\rangle$, có thành phần $(1, i)/\sqrt2$. Số mới thứ nhất là $-i \cdot i/\sqrt2 = 1/\sqrt2$, số thứ hai là $i/\sqrt2$. Trạng thái trở lại nguyên vẹn. Vậy $\lvert\mathrm{C}_+\rangle$ là vectơ riêng ứng với $+1$, và tương tự, $\lvert\mathrm{C}_-\rangle$ là vectơ riêng ứng với $-1$.

Đại lượng này hỏi ánh sáng quay theo chiều nào. Nhân nó với $\hbar$, bạn có mômen động lượng của photon dọc theo đường đi của nó. Richard Beth đã đo nó năm 1936. Ông cho ánh sáng phân cực tròn đi qua một bản nhỏ treo trên một sợi dây mảnh, và ánh sáng làm bản ấy xoay [@beth1936]. Một photon ở trạng thái $\lvert\mathrm{H}\rangle$ có giá trị trung bình bằng không. Thế nhưng mỗi phép đo riêng lẻ cho $+\hbar$ hoặc $-\hbar$, và không bao giờ cho không.
:::

Cuối cùng là một lời cảnh báo. $\hat{A}\,\lvert\psi\rangle$ không phải là trạng thái sau phép đo. Phép đo cho một kết quả ngẫu nhiên. Toán tử thì làm một việc không có chút ngẫu nhiên nào: nó nhân mỗi phần với giá trị riêng của phần ấy, rồi cộng tất cả lại. Nó là công cụ để tính trung bình và để tìm các giá trị. Phép đo làm gì với trạng thái là câu hỏi tiếp theo.

::: check chk:brk-observables
1. Một ma trận có các hàng $(3, 1)$ và $(1, 3)$. Hãy tìm các giá trị riêng của nó. Dọc theo những hướng nào nó chỉ kéo dài các mũi tên?
2. Một đại lượng quan sát được có hai giá trị 0 và 5. Ở một trạng thái nào đó, giá trị trung bình của nó là 2. Hai xác suất bằng bao nhiêu?
3. Bảng nào sau đây có thể thuộc về một đại lượng quan sát được? Bảng thứ nhất có các hàng $(1, i)$ và $(i, 1)$. Bảng thứ hai có $(1, i)$ và $(-i, 1)$. Bảng thứ ba có $(1, 2)$ và $(3, 1)$.
:::
