---
title: Những phương không bị quay
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/01-eig-directions.md
source_hash: "4b8f051f"
translator: agent
reviewed_by: ""
---

Vẽ một đường tròn lên một tấm cao su, kẻ các mũi tên từ tâm ra đường tròn, rồi kéo cho tấm cao su méo đi. Đường tròn thành một elip. Phần lớn các mũi tên bây giờ chỉ theo phương khác. Nhưng có hai cặp thì không: chúng dài ra hoặc ngắn lại mà vẫn nằm trên đúng đường thẳng bạn đã kẻ. Một ma trận là một phép biến đổi như vậy, như trong Chương 10. Các phương đặc biệt và hệ số giãn theo các phương đó nói về phép biến đổi nhiều hơn bốn phần tử của ma trận.

## Một tấm bị kéo giãn

Xem ma trận
$$ \mathsf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} $$ {#eq:eig-sheet}
như phép biến đổi của tấm cao su. @fig:eig-sheet vẽ trên tấm cao su một đường tròn bán kính 1 và ảnh của đường tròn đó, một elip. Vectơ $(1, 0)$ biến thành cột thứ nhất, $(2, 1)$, nên bị quay một góc $27^\circ$. Vectơ $(0, 1)$ biến thành $(1, 2)$ và bị quay theo chiều ngược lại. Ở giữa hai vectơ đó, vectơ $(1, 1)/\sqrt{2}$ biến thành $(3, 3)/\sqrt{2}$: nó dài gấp ba mà không đổi phương. Vectơ $(1, -1)/\sqrt{2}$ thì giữ nguyên. Hai phương này là trục dài và trục ngắn của elip.

::: figure fig:eig-sheet {fig=f3-11-sheet width=1 interactive=special-directions}
Phép biến đổi $\mathsf{A}$ của @eq:eig-sheet trên một tấm cao su. (a) Một đường tròn đơn vị với tám vectơ trên đó. (b) Ảnh của cùng các vectơ đó, với các vectơ ban đầu vẽ mờ: đường tròn trở thành một elip. Sáu trong tám vectơ bị quay. Hai vectơ trên các đường $y = x$ và $y = -x$ (màu nhấn) vẫn nằm trên đường của chúng, bị kéo giãn 3 lần và 1 lần.
:::

@fig:eig-turn-or-stay theo dõi một vectơ khi nó đi vòng quanh đường tròn. Góc giữa vectơ và ảnh của nó bằng không tại $45^\circ$ và tại $135^\circ$, và nó đổi dấu khi đi qua mỗi góc đó. Mọi vectơ khác đều bị quay về phía đường $y = x$, phương có độ giãn lớn hơn, và ra xa đường $y = -x$.

::: figure fig:eig-turn-or-stay {fig=f3-11-turn-or-stay width=1}
Những vectơ nào bị quay. (a) Góc mà $\mathsf{A}$ của @eq:eig-sheet quay một vectơ đơn vị, theo góc của vectơ đó, từ $0^\circ$ đến $180^\circ$. Góc quay bằng không tại $45^\circ$ và $135^\circ$ (các chấm màu nhấn), hai phương vẫn nằm trên đường của chúng. (b) Độ giãn $|\mathsf{A}\mathbf{v}|$ của cùng các vectơ đơn vị đó: 3 tại $45^\circ$, lớn nhất, và 1 tại $135^\circ$, nhỏ nhất.
:::

## Trị riêng và vectơ riêng

Một vectơ $\mathbf{v}$ khác không mà ma trận $\mathsf{A}$ không làm đổi phương là một [vectơ riêng]{.idx} của $\mathsf{A}$ (math3:A1, Chương 8):
$$ \mathsf{A}\mathbf{v} = \lambda\mathbf{v} . $$ {#eq:eig-definition}
Số $\lambda$ là [trị riêng]{.idx} của nó. "Eigen" trong tiếng Đức nghĩa là "riêng": vectơ giữ phương riêng của nó. Với tấm cao su, $(1, 1)$ có trị riêng 3 và $(1, -1)$ có trị riêng 1.

Từ @eq:eig-definition suy ra ba điều. Mọi bội $c\mathbf{v}$, với $c$ khác không, cũng là vectơ riêng với cùng $\lambda$. Vậy vectơ riêng cho biết một phương chứ không cho biết một độ dài, và ta thường chuẩn hóa nó về độ dài 1. Nếu $\lambda$ âm, vectơ bị lật sang phía bên kia gốc tọa độ, vẫn trên đường thẳng cũ. Và $\lambda$ có thể bằng không: khi đó $\mathsf{A}\mathbf{v} = \mathbf{0}$, và phép biến đổi ép dẹt phương đó.

## Phương trình đặc trưng

Với tấm cao su, bạn nhìn hình là thấy các phương đặc biệt. Với các ma trận khác, bạn cần một cách tính. Chuyển $\lambda\mathbf{v}$ sang vế trái của @eq:eig-definition, và viết nó thành $\lambda\mathsf{I}\mathbf{v}$:
$$ (\mathsf{A} - \lambda\mathsf{I})\,\mathbf{v} = \mathbf{0} . $$
Đây là một hệ tuyến tính có vế phải bằng không. Nó luôn có nghiệm $\mathbf{v} = \mathbf{0}$, nhưng nghiệm này không giúp gì. Ta cần một nghiệm thứ hai, và theo Chương 10, hệ chỉ có nhiều hơn một nghiệm khi định thức bằng không:
$$ \det(\mathsf{A} - \lambda\mathsf{I}) = 0 . $$ {#eq:eig-characteristic}
Đây là [phương trình đặc trưng]{.idx} của $\mathsf{A}$. Với một ma trận $n$ nhân $n$, nó là một phương trình đa thức bậc $n$ theo $\lambda$. Vậy ma trận có $n$ trị riêng, tuy một số có thể trùng nhau hoặc là số phức.

Với một ma trận 2 × 2, @eq:mtx-det2 cho
$$ \det\begin{pmatrix} a - \lambda & b \\ c & d - \lambda \end{pmatrix} = \lambda^2 - (a + d)\,\lambda + (ad - bc) = 0 . $$ {#eq:eig-char2}
Tổng $a + d$ của các phần tử trên đường chéo là [vết]{.idx} của ma trận, $\operatorname{tr}\mathsf{A}$. Vậy phương trình là $\lambda^2 - (\operatorname{tr}\mathsf{A})\,\lambda + \det\mathsf{A} = 0$. Tổng hai nghiệm của nó bằng vết, và tích của chúng bằng định thức. @sec:eig-checks dùng điều này làm một phép kiểm tra cho các ma trận có kích thước bất kì.

Khi đã có một trị riêng, hãy thay nó trở lại vào $(\mathsf{A} - \lambda\mathsf{I})\mathbf{v} = \mathbf{0}$. Các hàng của hệ này là bội của nhau, nên một hàng cho phương của $\mathbf{v}$.

::: example ex:eig-two-by-two (Các trị riêng của tấm cao su)
Tìm các trị riêng và vectơ riêng của $\mathsf{A}$ trong @eq:eig-sheet.

*Ước lượng.* @fig:eig-sheet gợi ý một độ giãn 3 lần dọc theo $y = x$ và 1 lần dọc theo $y = -x$.

*Trị riêng.* Vết bằng $2 + 2 = 4$ và định thức bằng $2 \times 2 - 1 \times 1 = 3$. @eq:eig-char2 cho $\lambda^2 - 4\lambda + 3 = (\lambda - 1)(\lambda - 3) = 0$, nên $\lambda_1 = 1$ và $\lambda_2 = 3$.

*Vectơ riêng.* Với $\lambda_1 = 1$, hàng thứ nhất của $\mathsf{A} - \mathsf{I}$ cho $v_1 + v_2 = 0$, nên $\mathbf{v}_1 = (1, -1)/\sqrt{2}$. Với $\lambda_2 = 3$, hàng đó cho $-v_1 + v_2 = 0$, nên $\mathbf{v}_2 = (1, 1)/\sqrt{2}$.

*Kiểm tra.* $\mathsf{A}(1, 1) = (3, 3)$ và $\mathsf{A}(1, -1) = (1, -1)$. Tổng $1 + 3$ bằng vết 4, và tích $1 \times 3$ bằng định thức 3. Tích vô hướng của hai vectơ riêng bằng không: chúng vuông góc với nhau, và là các trục của elip.
:::

## Một phép biến đổi không có phương đặc biệt

Quay cả tấm cao su một góc $30^\circ$ mà không kéo giãn. Mọi mũi tên đều quay theo, không mũi tên nào ở lại trên đường thẳng cũ. Phương trình cũng phải cho thấy điều này. Phép quay $\mathsf{R}(\theta)$ của @eq:mtx-rotation có vết $2\cos\theta$ và định thức 1, nên @eq:eig-char2 cho
$$ \lambda^2 - 2\lambda\cos\theta + 1 = 0 , \qquad \lambda = \cos\theta \pm i\sin\theta = \mathrm{e}^{\pm i\theta} . $$ {#eq:eig-rotation}
Với $\theta = 30^\circ$ các nghiệm là số phức, và không có vectơ thực nào là vectơ riêng. Chỉ với $0^\circ$ và $180^\circ$ mới lại có nghiệm thực. @fig:eig-char-poly vẽ hai đa thức đặc trưng. Parabol của tấm cao su cắt trục hoành tại 1 và 3. Parabol của phép quay luôn nằm phía trên trục hoành. Các nghiệm phức $\mathrm{e}^{\pm i\theta}$ của nó là phép quay viết dưới dạng một phép nhân các số phức, như trong Chương 1.

::: figure fig:eig-char-poly {fig=f3-11-char-poly width=0.8}
Đa thức đặc trưng $p(\lambda) = \det(\mathsf{A} - \lambda\mathsf{I})$ của hai phép biến đổi. Tấm cao su của @eq:eig-sheet (màu nhấn) cho $\lambda^2 - 4\lambda + 3$, bằng không tại các trị riêng 1 và 3 (các chấm). Phép quay $30^\circ$ cho $\lambda^2 - 1{,}732\,\lambda + 1$ (nét đứt), có giá trị nhỏ nhất 0,25 tại $\lambda = 0{,}866$ và không bao giờ bằng không: không có trị riêng thực.
:::

## Các ma trận lớn hơn

Với một ma trận 3 × 3, @eq:eig-characteristic là một phương trình bậc ba. Bạn có thể tìm các nghiệm của nó bằng tay khi ma trận có nhiều số không, như trong @exr:eig-three-masses. Với các ma trận lớn hơn, chương trình máy tính không hề giải đa thức. Nó quay một ma trận đối xứng từng bước cho đến khi thành ma trận đường chéo, rồi đọc các trị riêng trên đường chéo. Chương trình `sims/M2/chain` của M2 làm việc này bằng các phép quay Jacobi, và gói `examples/F3/towermodes` làm việc đó cho các tòa tháp của @sec:eig-tower. Trong Python, `numpy.linalg.eigh` làm điều tương tự cho một ma trận đối xứng.

::: check chk:eig-directions
1. $(2, 1)$ có phải là một vectơ riêng của $\begin{pmatrix} 4 & -2 \\ 1 & 1 \end{pmatrix}$ không? Nếu phải, hãy tìm trị riêng của nó.
2. Tìm các trị riêng của $\begin{pmatrix} 5 & 0 \\ 0 & -2 \end{pmatrix}$ mà không cần tính toán, và cho biết phép biến đổi làm gì với tấm cao su.
3. Một ma trận có vết 7 và định thức 10. Tìm các trị riêng của nó.
:::
