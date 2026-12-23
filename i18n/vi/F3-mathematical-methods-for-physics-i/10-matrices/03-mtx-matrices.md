---
title: Ma trận như những ánh xạ
source: content/F3-mathematical-methods-for-physics-i/10-matrices/03-mtx-matrices.md
source_hash: "a5e0c610"
translator: agent
reviewed_by: ""
---

Mở một cánh cửa ra $30^\circ$, và mọi điểm của nó chuyển sang chỗ mới. Điểm ở gần mép đi xa, điểm ở gần bản lề đi ít, vậy mà chỉ một bảng số nhỏ cũng cho biết mỗi điểm đi tới đâu. Bảng số đó là một ma trận. Trong mục này chúng ta coi ma trận là một ánh xạ, nhận một vectơ $\mathbf{x}$ và cho một vectơ mới $\mathsf{A}\mathbf{x}$. Hai ánh xạ nối tiếp nhau cho tích của hai ma trận. Còn phép quay, như khi mở cánh cửa, là một ánh xạ giữ nguyên mọi độ dài.

## Tích ma trận với vectơ

Viết các cột của một ma trận 2 × 2 thành các vectơ $\mathbf{a}_1$ và $\mathbf{a}_2$. Khi đó @eq:mtx-matrix-vector cho
$$ \mathsf{A}\mathbf{x} = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = x_1 \begin{pmatrix} A_{11} \\ A_{21} \end{pmatrix} + x_2 \begin{pmatrix} A_{12} \\ A_{22} \end{pmatrix} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 . $$ {#eq:mtx-columns}
Vậy $\mathsf{A}\mathbf{x}$ là một tổ hợp tuyến tính của các cột của $\mathsf{A}$, với các phần tử của $\mathbf{x}$ là các trọng số. Vectơ đơn vị $\hat{\mathbf{x}} = (1, 0)$ đi tới cột thứ nhất, và $\hat{\mathbf{y}} = (0, 1)$ đi tới cột thứ hai. Vậy các cột cho bạn biết ánh xạ đưa các trục tới đâu, như trong @fig:mtx-matvec.

::: figure fig:mtx-matvec {fig=f3-10-matvec width=1}
Một ma trận như một ánh xạ. (a) Các cột $\mathbf{a}_1 = (2, 1)$ và $\mathbf{a}_2 = (-1, 1)$ của ma trận $\mathsf{A}$, với lưới mà chúng tạo ra. Vectơ $\mathbf{x} = (1, 2)$ đi tới $\mathsf{A}\mathbf{x} = 1\,\mathbf{a}_1 + 2\,\mathbf{a}_2 = (0, 3)$. (b) Lưới đơn vị và vectơ $\mathbf{x}$ trước ánh xạ.
:::

Từ đó ta có cách nhìn thứ hai về hệ $\mathsf{A}\mathbf{x} = \mathbf{b}$: bạn tìm các trọng số để tổ hợp các cột của $\mathsf{A}$ thành $\mathbf{b}$. Nếu trong mặt phẳng hai cột không nằm trên cùng một đường thẳng, chúng đạt tới được mọi $\mathbf{b}$, và chỉ theo một cách. Nếu chúng nằm trên cùng một đường thẳng, chúng chỉ đạt tới các điểm của đường thẳng đó. Đây chính là các trường hợp của @fig:mtx-lines, nhìn từ phía các cột.

## Tích của hai ma trận

Nhiều khi ánh xạ này nối tiếp ánh xạ kia: bạn quay một vật rồi kéo giãn nó. Áp dụng ánh xạ $\mathsf{B}$ rồi tới ánh xạ $\mathsf{A}$, và vectơ $\mathbf{x}$ trước hết đi tới $\mathsf{B}\mathbf{x}$, sau đó tới $\mathsf{A}(\mathsf{B}\mathbf{x})$. Hai ánh xạ gộp lại cũng là một ma trận, tích $\mathsf{A}\mathsf{B}$. Cột $j$ của nó là $\mathsf{A}$ nhân với cột $j$ của $\mathsf{B}$, và các phần tử của nó là
$$ (\mathsf{A}\mathsf{B})_{ij} = \sum_k A_{ik}\, B_{kj} . $$ {#eq:mtx-product}
Mỗi phần tử là tích vô hướng của một hàng của $\mathsf{A}$ với một cột của $\mathsf{B}$. Hãy đọc tích từ phải sang trái: $\mathsf{A}\mathsf{B}$ có nghĩa là "trước tiên $\mathsf{B}$, rồi $\mathsf{A}$", vì ma trận gần $\mathbf{x}$ nhất tác dụng trước.

Bây giờ hãy nhìn lại @fig:mtx-predict. Phép quay một phần tư vòng và phép kéo giãn là
$$ \mathsf{R} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \qquad \mathsf{S} = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix} , \qquad \mathsf{S}\mathsf{R} = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix} , \qquad \mathsf{R}\mathsf{S} = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix} . $$ {#eq:mtx-order}
Hai tích khác nhau, và hai lá cờ cũng khác nhau. Trong (b), phép quay đặt cán cờ nằm dọc theo $x$, rồi phép kéo giãn làm nó dài gấp đôi. Trong (c), phép kéo giãn tới trước, khi cán cờ còn đứng dọc theo $y$, nên cán giữ nguyên độ dài và chỉ có phần vải dài ra. Bạn sinh viên trong phần dự đoán đã sai: với ma trận, $\mathsf{A}\mathsf{B}$ và $\mathsf{B}\mathsf{A}$ nói chung không bằng nhau. Thứ tự chỉ không quan trọng trong vài trường hợp, chẳng hạn hai phép quay quanh cùng một điểm hay hai phép kéo giãn dọc theo cùng các trục.

## Phép quay trong mặt phẳng

Để tìm ma trận của một phép quay, bạn chỉ cần biết hai trục đi tới đâu. Phép quay một góc $\theta$ ngược chiều kim đồng hồ đưa $\hat{\mathbf{x}}$ tới $(\cos\theta, \sin\theta)$ và $\hat{\mathbf{y}}$ tới $(-\sin\theta, \cos\theta)$, và đó là các cột:
$$ \mathsf{R}(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} . $$ {#eq:mtx-rotation}
Quay hai lần liên tiếp thì hai góc phải cộng lại, và đúng là như vậy. Nhân $\mathsf{R}(\alpha)\mathsf{R}(\beta)$ theo @eq:mtx-product và dùng @eq:vec-addition-formulas: tích là $\mathsf{R}(\alpha + \beta)$. Đây là phép nhân các số phức của @eq:vec-product, viết bằng ma trận. @fig:mtx-rotation-square cho thấy một phép quay $30^\circ$.

::: figure fig:mtx-rotation-square {fig=f3-10-rotation-square width=1}
Một phép quay $30^\circ$ trong mặt phẳng. (a) Một hình vuông cạnh 2 (màu xám) và ảnh của nó qua $\mathsf{R}(30^\circ)$ (màu nhấn). Các cạnh và các đường chéo giữ nguyên độ dài. (b) Vectơ $\mathbf{v} = (3{,}0; 4{,}0)$ và ảnh của nó $\mathsf{R}\mathbf{v} = (0{,}598; 4{,}964)$, cả hai đều có độ dài 5.
:::

::: example ex:mtx-rotate (Một phép quay 30 độ)
Quay vectơ $\mathbf{v} = 3{,}0\,\hat{\mathbf{x}} + 4{,}0\,\hat{\mathbf{y}}$ một góc $30^\circ$ ngược chiều kim đồng hồ, và kiểm tra độ dài của nó.

*Ước lượng.* $\mathbf{v}$ hợp với trục $x$ một góc $53^\circ$. Sau phép quay, góc đó là $83^\circ$, gần như dọc theo $y$, nên phần $x$ của nó nhỏ và phần $y$ của nó gần bằng 5.

*Ánh xạ.* Với $\cos 30^\circ = 0{,}8660$ và $\sin 30^\circ = 0{,}5000$, @eq:mtx-rotation cho
$$ \mathsf{R}\mathbf{v} = \begin{pmatrix} 0.8660 \times 3.0 - 0.5000 \times 4.0 \\ 0.5000 \times 3.0 + 0.8660 \times 4.0 \end{pmatrix} = \begin{pmatrix} 0.598 \\ 4.964 \end{pmatrix} . $$

*Kiểm tra.* Độ dài là $\sqrt{0{,}598^2 + 4{,}964^2} = \sqrt{0{,}358 + 24{,}642} = 5{,}000$, bằng độ dài của $\mathbf{v}$. Góc là $\arctan(4{,}964/0{,}598) = 83{,}1^\circ$, như đã ước lượng.
:::

## Phép quay trong không gian

Trong không gian, phép quay diễn ra quanh một trục, như cánh cửa quay quanh đường bản lề. Phép quay một góc $\theta$ quanh trục $z$ thay đổi $x$ và $y$ như trong mặt phẳng và giữ nguyên $z$:
$$ \mathsf{R}_z(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:mtx-rotation-z}
Một phép quay quanh trục $x$ có cùng dạng trong các hàng và các cột của $y$ và $z$. Mọi phép quay của một vật rắn là một tích của những phép quay như vậy. Trong không gian, thứ tự của hai phép quay là quan trọng, và một quyển sách đủ để bạn thấy điều đó. Đặt sách nằm trên bàn, quay nó $90^\circ$ quanh một trục thẳng đứng, rồi $90^\circ$ quanh đường thẳng từ trái sang phải. Làm lại từ đầu với thứ tự ngược lại: quyển sách dừng ở một tư thế khác. @fig:mtx-rotation-cube làm như vậy với một hình lập phương. Hai kết quả khác nhau, nhưng trong cả hai, các cạnh giữ độ dài 1 và đường chéo giữ độ dài $\sqrt{3}$.

::: figure fig:mtx-rotation-cube {fig=f3-10-rotation-cube width=1 interactive=rotation}
Các phép quay của một hình lập phương cạnh 1 có một đỉnh tại gốc tọa độ. (a) Trước tiên là một phép quay $40^\circ$ quanh $z$, rồi một phép quay $30^\circ$ quanh $x$: ảnh là $\mathsf{R}_x\mathsf{R}_z$ nhân với mỗi đỉnh (màu nhấn). (b) Cùng hai phép quay đó theo thứ tự ngược lại, $\mathsf{R}_z\mathsf{R}_x$. Các ảnh khác nhau, và mỗi cạnh giữ độ dài 1. Hình lập phương màu xám là vị trí ban đầu.
:::

## Độ dài, ma trận chuyển vị và ma trận nghịch đảo

Cánh cửa không dài ra khi bạn mở nó. Để thấy từ các con số của một ma trận rằng nó giữ nguyên độ dài, bạn cần thêm một công cụ. Ma trận chuyển vị $\mathsf{A}^\mathsf{T}$ lấy các hàng của $\mathsf{A}$ làm cột: $(\mathsf{A}^\mathsf{T})_{ij} = A_{ji}$. Chuyển vị của một cột $\mathbf{x}$ là hàng $\mathbf{x}^\mathsf{T}$, và tích vô hướng là $\mathbf{x} \cdot \mathbf{y} = \mathbf{x}^\mathsf{T}\mathbf{y}$. Từ @eq:mtx-product, $(\mathsf{A}\mathsf{B})^\mathsf{T} = \mathsf{B}^\mathsf{T}\mathsf{A}^\mathsf{T}$. Vậy, nếu $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{I}$, bình phương độ dài của $\mathsf{R}\mathbf{x}$ là
$$ (\mathsf{R}\mathbf{x})^\mathsf{T}(\mathsf{R}\mathbf{x}) = \mathbf{x}^\mathsf{T}\,\mathsf{R}^\mathsf{T}\mathsf{R}\,\mathbf{x} = \mathbf{x}^\mathsf{T}\mathbf{x} . $$ {#eq:mtx-orthogonal}
Ở đây $\mathsf{I}$ là ma trận đơn vị, với 1 trên đường chéo và 0 ở mọi chỗ khác, và nó không làm thay đổi vectơ nào: $\mathsf{I}\mathbf{x} = \mathbf{x}$. Vậy độ dài của $\mathsf{R}\mathbf{x}$ bằng độ dài của $\mathbf{x}$. Một ma trận có $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{I}$ là ma trận trực giao: các cột của nó có độ dài 1 và vuông góc với nhau. Hãy kiểm tra điều này cho @eq:mtx-rotation. Mỗi cột có $\cos^2\theta + \sin^2\theta = 1$, và tích vô hướng của hai cột là $-\cos\theta\sin\theta + \sin\theta\cos\theta = 0$. Một ma trận trực giao cũng giữ nguyên góc giữa các vectơ.

Ma trận nghịch đảo $\mathsf{A}^{-1}$ hoàn tác ánh xạ: $\mathsf{A}^{-1}\mathsf{A} = \mathsf{A}\mathsf{A}^{-1} = \mathsf{I}$. Nếu nó tồn tại, hệ $\mathsf{A}\mathbf{x} = \mathbf{b}$ có đúng một nghiệm $\mathbf{x} = \mathsf{A}^{-1}\mathbf{b}$. Với một ma trận 2 × 2,
$$ \begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} , $$ {#eq:mtx-inverse}
và bạn có thể kiểm tra bằng cách nhân lại. Với một phép quay thì chẳng cần phép chia nào: ma trận nghịch đảo là ma trận chuyển vị, $\mathsf{R}^{-1} = \mathsf{R}^\mathsf{T}$, tức là phép quay một góc $-\theta$. Trong @eq:mtx-inverse, số $ad - bc$ phải khác không. Đó là định thức, chủ đề của mục tiếp theo.

Ma trận chuyển vị còn dùng để đổi trục. Giữ cố định một vectơ $\mathbf{v}$ và quay các trục một góc $\theta$: các thành phần của vectơ theo các trục mới là $\mathsf{R}(\theta)^\mathsf{T}\mathbf{v}$. Bạn làm việc này mỗi lần phân tích trọng lực của một vật trên mặt dốc thành một phần dọc theo dốc và một phần vuông góc với dốc, và @exr:mtx-tilted-axes làm lại bằng ma trận.

::: check chk:mtx-matrices
1. Tìm $\mathsf{A}\mathbf{x}$ với $\mathsf{A} = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ và $\mathbf{x} = (1, -1)$, theo hàng và theo cột.
2. Tìm $\mathsf{R}(90^\circ)\,\mathsf{R}(90^\circ)$. Đó là ánh xạ nào?
3. Một ma trận có các cột $(0{,}6; 0{,}8)$ và $(-0{,}8; 0{,}6)$. Nó có giữ nguyên độ dài không? Tìm ma trận nghịch đảo.
:::
