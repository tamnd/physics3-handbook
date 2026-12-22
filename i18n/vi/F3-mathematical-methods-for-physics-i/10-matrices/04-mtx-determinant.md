---
title: Định thức
source: content/F3-mathematical-methods-for-physics-i/10-matrices/04-mtx-determinant.md
source_hash: "90c91148"
translator: agent
reviewed_by: ""
---

Một ánh xạ của mặt phẳng đưa hình vuông đơn vị tới một hình bình hành. Diện tích của hình bình hành đó là cùng một hệ số cho mọi hình: một ánh xạ làm diện tích của hình vuông tăng gấp đôi thì làm diện tích của mọi miền tăng gấp đôi. Hệ số này, kèm theo một dấu, là định thức của ma trận. Trong mục này chúng ta tính nó cho các ma trận 2 nhân 2 và 3 nhân 3. Một định thức bằng không có nghĩa là một hệ không có nghiệm duy nhất.

## Diện tích và thể tích của một ánh xạ

Ma trận $\mathsf{A}$ đưa hình vuông đơn vị tới hình bình hành dựng trên các cột của nó $\mathbf{a}_1 = (a, c)$ và $\mathbf{a}_2 = (b, d)$. Diện tích của hình bình hành đó là độ lớn của tích có hướng của hai cột, @eq:vec-cross-components, với các phần $z$ bằng không. Vậy hệ số là
$$ \det \mathsf{A} = \det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc . $$ {#eq:mtx-det2}
Độ lớn $\lvert \det \mathsf{A} \rvert$ là hệ số của diện tích, và dấu cho biết thứ tự của các đỉnh. Nếu $\det \mathsf{A} > 0$, ánh xạ giữ nguyên chiều quay ngược chiều kim đồng hồ từ $\hat{\mathbf{x}}$ tới $\hat{\mathbf{y}}$. Nếu $\det \mathsf{A} < 0$, nó lật mặt phẳng lại, như một tấm gương. @fig:mtx-det-area cho thấy cả hai trường hợp. Định thức Jacobi của @eq:mul-jacobian là định thức của ma trận các đạo hàm riêng. Nó cho hệ số của diện tích của một ô nhỏ qua một phép đổi biến.

::: figure fig:mtx-det-area {fig=f3-10-det-area width=1 interactive=matrix-map}
Định thức như một hệ số của diện tích. (a) Hình vuông đơn vị, với $\mathbf{e}_1 = \hat{\mathbf{x}}$ và $\mathbf{e}_2 = \hat{\mathbf{y}}$. (b) Ảnh của nó qua ma trận có các cột $(3, 1)$ và $(1, 2)$, một hình bình hành có diện tích 5. (c) Ảnh của nó qua ma trận có các cột $(1, 3)$ và $(2, 1)$: diện tích lại là 5, nhưng các đỉnh đi vòng theo chiều ngược lại, và $\det \mathsf{A} = -5$.
:::

::: example ex:mtx-det-area (Diện tích của một hình bình hành)
Một tấm phẳng có dạng một hình bình hành với các đỉnh tại $(0, 0)$, $(\qty{3.0}{m}, \qty{1.0}{m})$, $(\qty{4.0}{m}, \qty{3.0}{m})$ và $(\qty{1.0}{m}, \qty{2.0}{m})$. Tìm diện tích của nó.

*Ước lượng.* Tấm phẳng nằm vừa trong một hình chữ nhật \qty{4}{m} nhân \qty{3}{m}, và nó chiếm ít hơn một nửa hình chữ nhật một chút, nên diện tích của nó vào khoảng \qty{5}{m^2}.

*Định thức.* Hai cạnh đi ra từ gốc tọa độ là $(3{,}0; 1{,}0)$ và $(1{,}0; 2{,}0)$, tính bằng mét. Đặt chúng làm các cột của một ma trận. Theo @eq:mtx-det2, định thức của nó là $3{,}0 \times 2{,}0 - 1{,}0 \times 1{,}0 = 5{,}0$, nên diện tích là \qty{5.0}{m^2}.

*Kiểm tra.* Lấy cạnh $(3{,}0; 1{,}0)$ làm đáy, có độ dài $\sqrt{10}\ \mathrm{m} = \qty{3.16}{m}$. Chiều cao là khoảng cách từ đỉnh $(1{,}0; 2{,}0)$ tới đường thẳng chứa đáy, $(3{,}0 \times 2{,}0 - 1{,}0 \times 1{,}0)/\sqrt{10}\ \mathrm{m} = \qty{1.58}{m}$. Đáy nhân với chiều cao là \qty{5.0}{m^2}.
:::

Trong không gian, ma trận $\mathsf{A}$ đưa hình lập phương đơn vị tới một hình hộp xiên dựng trên ba cột của nó, như trong @fig:mtx-det-volume. Thể tích của hình hộp này là tích hỗn tạp của @eq:vec-triple. Khai triển theo hàng thứ nhất:
$$ \det \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix} = a_{11} (a_{22}a_{33} - a_{23}a_{32}) - a_{12} (a_{21}a_{33} - a_{23}a_{31}) + a_{13} (a_{21}a_{32} - a_{22}a_{31}) . $$ {#eq:mtx-det3}
Mỗi số hạng là một phần tử của hàng thứ nhất nhân với định thức 2 nhân 2 còn lại khi bỏ hàng và cột của nó, với các dấu $+$, $-$, $+$. Với ba mạch vòng của @eq:mtx-system,
$$ \det \mathsf{A} = 4\,(5 \times 6 - 4) + 2\,(-2 \times 6 - 0) + 0 = 104 - 24 = 80 . $$

::: figure fig:mtx-det-volume {fig=f3-10-det-volume width=0.8}
Hình lập phương đơn vị (màu xám) và ảnh của nó qua một ma trận 3 nhân 3 (màu nhấn), một hình hộp xiên dựng trên ba cột $(2, 0, 0)$, $(0{,}6; 1{,}5; 0)$ và $(0{,}4; 0{,}5; 1{,}2)$. Thể tích của nó là định thức, $2 \times 1{,}5 \times 1{,}2 = 3{,}6$.
:::

Các phần tử trụ của phép khử trong @ex:mtx-elimination là 4, 4 và 5, và tích của chúng cũng là 80. Điều này đúng trong mọi trường hợp. Bước "cộng một bội của một hàng vào một hàng khác" không làm thay đổi định thức. Định thức của một ma trận tam giác là tích các phần tử trên đường chéo của nó. Vậy phép khử cũng là cách nhanh để tính một định thức lớn. Mỗi lần đổi chỗ hai hàng làm định thức đổi dấu. Hai quy tắc khác cũng có ích. Định thức của ma trận chuyển vị không đổi, $\det \mathsf{A}^\mathsf{T} = \det \mathsf{A}$. Định thức của một tích là tích các định thức:
$$ \det(\mathsf{A}\mathsf{B}) = \det \mathsf{A}\,\det \mathsf{B} . $$ {#eq:mtx-det-product}
Hai ánh xạ nối tiếp nhau nhân diện tích lần lượt với từng hệ số. Một phép quay có $\det \mathsf{R} = +1$, vì nó giữ nguyên diện tích và không lật mặt phẳng.

## Bằng không nghĩa là không có nghiệm duy nhất

Nếu $\det \mathsf{A} = 0$, ánh xạ ép dẹt hình vuông thành một đoạn thẳng hay một điểm, như trong @fig:mtx-det-zero. Hai điểm của mặt phẳng đi tới cùng một ảnh, nên ánh xạ không có nghịch đảo. Các cột nằm trên cùng một đường thẳng, và $\mathsf{A}\mathbf{x} = \mathbf{b}$ không có nghiệm với hầu hết các $\mathbf{b}$, và có nhiều nghiệm với các $\mathbf{b}$ còn lại. Trong @eq:mtx-inverse, thừa số $1/(ad - bc)$ cho thấy cùng điều đó. Vậy một hệ vuông có đúng một nghiệm khi và chỉ khi định thức của nó khác không.

::: figure fig:mtx-det-zero {fig=f3-10-det-zero width=1}
Một ma trận có định thức bằng không. (a) Ma trận có các cột $(2, 4)$ và $(1, 2)$ ép dẹt hình vuông đơn vị thành một đoạn của đường thẳng $y = 2x$ (màu nhấn). (b) Hệ $2x + y = 3$, $4x + 2y = 5$ của ma trận này: hai đường thẳng của nó song song, và nó không có nghiệm.
:::

Định thức bằng không là một ranh giới rõ ràng, nhưng một định thức gần không tự nó không phải là thước đo của sự khó khăn. Nhân mỗi phần tử của một ma trận 3 nhân 3 với $0{,}1$, và định thức của nó giảm đi 1000 lần, nhưng hệ không khó giải hơn. @sec:mtx-ill-conditioned cho thước đo đúng.

## Quy tắc Cramer cho hai ẩn

Với hai ẩn, ma trận nghịch đảo của @eq:mtx-inverse cho nghiệm dưới dạng tỉ số của hai định thức:
$$ x_1 = \frac{\det \begin{pmatrix} b_1 & A_{12} \\ b_2 & A_{22} \end{pmatrix}}{\det \mathsf{A}} , \qquad x_2 = \frac{\det \begin{pmatrix} A_{11} & b_1 \\ A_{21} & b_2 \end{pmatrix}}{\det \mathsf{A}} . $$ {#eq:mtx-cramer}
Để tìm $x_j$, đặt $\mathbf{b}$ vào cột $j$ của $\mathsf{A}$, lấy định thức và chia cho $\det \mathsf{A}$. Với hai mạch vòng của @eq:mtx-two-loop, $\det \mathsf{A} = 4{,}0 \times 5{,}0 - 3{,}0 \times 3{,}0 = 11{,}0$. Khi đó $I_1 = (9{,}0 \times 5{,}0 - 3{,}0 \times 1{,}5)/11{,}0 = 3{,}682$ và $I_2 = (4{,}0 \times (-1{,}5) + 3{,}0 \times 9{,}0)/11{,}0 = 1{,}909$, như trong @ex:mtx-two-loop. Quy tắc đúng với mọi cỡ, nhưng với hơn ba ẩn nó cần nhiều công sức hơn phép khử rất nhiều.

::: check chk:mtx-determinant
1. Tìm định thức của $\begin{pmatrix} 2 & 1 \\ 3 & 4 \end{pmatrix}$, và diện tích của ảnh của một hình vuông cạnh \qty{2}{cm} qua ánh xạ này.
2. Tìm $\det \mathsf{R}(\theta)$ từ @eq:mtx-rotation.
3. Với giá trị nào của $k$ thì hệ $x + 2y = 1$, $3x + ky = 2$ không có nghiệm duy nhất?
:::
