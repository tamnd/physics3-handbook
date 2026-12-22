---
title: Một mạch điện như một hệ phương trình
source: content/F3-mathematical-methods-for-physics-i/10-matrices/01-mtx-circuits.md
source_hash: "b5a444c2"
translator: agent
reviewed_by: ""
---

Một mạch điện gồm các nguồn và các điện trở tuân theo hai quy tắc, và mỗi quy tắc cho một phương trình tuyến tính của các dòng điện. Trong mục này chúng ta viết các phương trình đó cho các mạch có hai và ba mạch vòng, rồi viết hệ dưới dạng một ma trận.

## Hai quy tắc của một mạch điện

Quy tắc nút nói rằng điện tích không dồn lại tại một nút. Ở trạng thái ổn định, dòng điện chạy vào một nút bằng dòng điện chạy ra:
$$ \sum_\text{in} I = \sum_\text{out} I . $$ {#eq:mtx-junction}
Quy tắc vòng nói rằng điện thế tại mỗi điểm chỉ có một giá trị. Vì vậy các độ biến thiên của điện thế quanh một vòng kín cộng lại bằng không. Một nguồn có suất điện động $\mathcal{E}$ nâng điện thế lên $\mathcal{E}$ từ cực $-$ tới cực $+$ của nó. Một điện trở $R$ hạ điện thế đi $RI$ theo chiều dòng điện $I$ của nó. Quanh mỗi mạch vòng,
$$ \sum \mathcal{E} = \sum R I , $$ {#eq:mtx-loop}
với mỗi suất điện động và mỗi độ giảm thế lấy theo dấu của nó, theo chiều mà bạn đi quanh vòng. E1, Chương 6 cho hai quy tắc này với nhiều mạch điện hơn. Mỗi quy tắc là tuyến tính: các dòng điện xuất hiện với lũy thừa bậc nhất, nhân với một điện trở hoặc nhân với 1.

## Dòng điện vòng

Bạn có thể gán cho mỗi điện trở một dòng điện riêng và viết quy tắc nút tại mỗi nút. Một cách tốt hơn dùng ít ẩn hơn. Gán cho mỗi mạch vòng của mạch một dòng điện chạy quanh nó, theo chiều kim đồng hồ, như trong @fig:mtx-two-loop a. Đó là các dòng điện vòng. Một điện trở chỉ thuộc cạnh của một mạch vòng mang dòng điện của mạch vòng đó. Một điện trở nằm giữa hai mạch vòng mang hiệu của hai dòng điện vòng của chúng. Khi đó quy tắc nút tự nó đúng tại mỗi nút, vì mỗi dòng điện vòng đi vào một nút rồi lại đi ra khỏi nút đó. Chỉ còn lại quy tắc vòng, một phương trình cho mỗi mạch vòng. Đó là **phương pháp dòng điện vòng**.

::: figure fig:mtx-two-loop {fig=f3-10-two-loop width=1}
Một mạch điện có hai mạch vòng. (a) Nguồn $\mathcal{E}_1 = \qty{9.0}{V}$, nguồn $\mathcal{E}_2 = \qty{1.5}{V}$ và ba điện trở, với các dòng điện vòng $I_1$ và $I_2$ (màu nhấn). Điện trở ở giữa $R_3$ mang dòng $I_1 - I_2$ hướng xuống. (b) Hai phương trình vòng như hai đường thẳng trong mặt phẳng $(I_1, I_2)$. Hai đường thẳng cắt nhau tại nghiệm.
:::

::: example ex:mtx-two-loop (Các dòng điện của hai mạch vòng)
Trong @fig:mtx-two-loop a, $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.0}{kΩ}$ và $R_3 = \qty{3.0}{kΩ}$. Nguồn $\mathcal{E}_2$ đẩy ngược chiều dòng điện vòng $I_2$. Tìm các dòng điện vòng và dòng điện trong $R_3$.

*Ước lượng.* Nguồn \qty{9}{V} đẩy một dòng điện qua tổng cộng khoảng \qty{3}{kΩ}, nên $I_1$ cỡ vài miliampe, và $I_2$ nhỏ hơn.

*Các phương trình.* Đo các điện trở bằng kΩ, các dòng điện bằng mA và các hiệu điện thế bằng V, vì \qty{1}{kΩ} nhân \qty{1}{mA} là \qty{1}{V}. Đi quanh mạch vòng bên trái theo chiều kim đồng hồ. Nguồn thứ nhất cho $+9{,}0$, $R_1$ làm giảm thế $1{,}0\,I_1$ và $R_3$ làm giảm thế $3{,}0\,(I_1 - I_2)$. Đi quanh mạch vòng bên phải theo chiều kim đồng hồ. Nguồn thứ hai cho $-1{,}5$, $R_2$ làm giảm thế $2{,}0\,I_2$ và $R_3$ làm giảm thế $3{,}0\,(I_2 - I_1)$. Gom các số hạng lại:
$$ \begin{aligned} 4.0\,I_1 - 3.0\,I_2 &= 9.0 , \\ -3.0\,I_1 + 5.0\,I_2 &= -1.5 . \end{aligned} $$ {#eq:mtx-two-loop}

*Lời giải.* Nhân phương trình thứ nhất với $3/4$ và cộng nó vào phương trình thứ hai: $(5{,}0 - 2{,}25)\,I_2 = -1{,}5 + 6{,}75$, nên $I_2 = 5{,}25/2{,}75 = 1{,}909$. Khi đó $I_1 = (9{,}0 + 3{,}0 \times 1{,}909)/4{,}0 = 3{,}682$. Các dòng điện vòng là \qty{3.68}{mA} và \qty{1.91}{mA}, và $R_3$ mang dòng $I_1 - I_2 = \qty{1.77}{mA}$ hướng xuống.

*Kiểm tra.* Đi quanh vòng ngoài của mạch, qua nguồn thứ nhất, $R_1$, $R_2$ và nguồn thứ hai. Quy tắc vòng cho $9{,}0 - 1{,}5 = 1{,}0 \times 3{,}682 + 2{,}0 \times 1{,}909 = 7{,}500$, như phải thế.
:::

Mỗi phương trình vòng là một đường thẳng trong mặt phẳng $(I_1, I_2)$, như trong @fig:mtx-two-loop b. Nghiệm là điểm nằm trên cả hai đường thẳng. Hai đường thẳng trong mặt phẳng cũng có thể không gặp nhau, hoặc trùng nhau. @sec:mtx-elimination trở lại với các trường hợp này.

## Ba mạch vòng

@fig:mtx-three-loop cho thấy một mạch hình thang gồm ba mạch vòng với một nguồn. Mỗi điện trở $R_\mathrm{a}$ và $R_\mathrm{b}$ nằm giữa hai mạch vòng. Quy tắc vòng cho mỗi mạch vòng, với các điện trở tính bằng kΩ, cho
$$ \begin{aligned} 4\,I_1 - 2\,I_2 &= 9 , \\ -2\,I_1 + 5\,I_2 - 2\,I_3 &= 0 , \\ -2\,I_2 + 6\,I_3 &= 0 . \end{aligned} $$ {#eq:mtx-three-loop}
Trong hàng thứ nhất, $4 = R_1 + R_\mathrm{a}$ là tổng các điện trở quanh mạch vòng 1, và $-2$ là số đối của điện trở chung $R_\mathrm{a}$. Mạch vòng ở giữa tiếp giáp cả hai mạch vòng kia, nên phương trình của nó có cả ba dòng điện. Mỗi mạch vòng ở ngoài chỉ tiếp giáp một mạch vòng khác. @sec:mtx-elimination giải hệ này.

::: figure fig:mtx-three-loop {fig=f3-10-three-loop width=1}
Một mạch hình thang gồm ba mạch vòng. Nguồn \qty{9.0}{V} cấp điện cho mạch vòng 1. Mỗi điện trở $R_1 = \qty{2.0}{kΩ}$, $R_2 = \qty{1.0}{kΩ}$ và $R_3 = \qty{4.0}{kΩ}$ thuộc một mạch vòng, còn mỗi bậc thang $R_\mathrm{a} = R_\mathrm{b} = \qty{2.0}{kΩ}$ thuộc hai mạch vòng. Các dòng điện vòng $I_1$, $I_2$ và $I_3$ chạy theo chiều kim đồng hồ.
:::

## Dạng ma trận

Các số đứng trước các ẩn của @eq:mtx-three-loop tạo thành một bảng vuông, và các vế phải tạo thành một cột. Chúng ta viết hệ dưới dạng
$$ \mathsf{A}\mathbf{x} = \mathbf{b} , \qquad \begin{pmatrix} 4 & -2 & 0 \\ -2 & 5 & -2 \\ 0 & -2 & 6 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \end{pmatrix} = \begin{pmatrix} 9 \\ 0 \\ 0 \end{pmatrix} . $$ {#eq:mtx-system}
Bảng $\mathsf{A}$ là một ma trận có ba hàng và ba cột, một ma trận cỡ 3 × 3. Phần tử $A_{ij}$ của nó nằm ở hàng $i$ và cột $j$. Cột $\mathbf{x}$ chứa các ẩn, và $\mathbf{b}$ chứa dữ liệu. Tích $\mathsf{A}\mathbf{x}$ là cột có phần tử thứ $i$ bằng tích vô hướng của hàng $i$ của $\mathsf{A}$ với $\mathbf{x}$:
$$ (\mathsf{A}\mathbf{x})_i = \sum_j A_{ij}\, x_j . $$ {#eq:mtx-matrix-vector}
Vì vậy mỗi hàng của $\mathsf{A}\mathbf{x} = \mathbf{b}$ là một phương trình của hệ.

Với một mạch điện, bạn có thể viết $\mathsf{A}$ mà không cần viết các phương trình. Phần tử đường chéo $A_{kk}$ là tổng các điện trở quanh mạch vòng $k$. Phần tử $A_{jk}$ ngoài đường chéo là số đối của điện trở chung của hai mạch vòng $j$ và $k$, hoặc bằng không. Phần tử $b_k$ là tổng các suất điện động của các nguồn quanh mạch vòng $k$, mỗi suất điện động lấy theo dấu của nó. Một điện trở chung của hai mạch vòng $j$ và $k$ xuất hiện trong $A_{jk}$ và trong $A_{kj}$, nên ma trận là ma trận đối xứng: $A_{jk} = A_{kj}$.

Năm mạch vòng của @fig:mtx-opening cho một hệ cỡ 5 × 5 theo cùng cách đó. Với các điện trở tính bằng kΩ,
$$ \begin{pmatrix} 6.7 & -1.0 & 0 & -4.7 & 0 \\ -1.0 & 5.4 & -2.2 & 0 & 0 \\ 0 & -2.2 & 10.5 & -6.8 & -1.5 \\ -4.7 & 0 & -6.8 & 14.8 & -3.3 \\ 0 & 0 & -1.5 & -3.3 & 4.8 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \\ I_4 \\ I_5 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 9.0 \end{pmatrix} . $$ {#eq:mtx-opening-system}
Nguồn chỉ nằm trong mạch vòng 5, nên chỉ có $b_5$ khác không. Nhiều phần tử của $\mathsf{A}$ bằng không, vì mỗi mạch vòng chỉ tiếp giáp một vài mạch vòng khác. Một mạng điện trên một vi mạch có hàng triệu mạch vòng, và gần như mọi phần tử của ma trận của nó đều bằng không.

::: check chk:mtx-circuits
1. Một mạch điện có một mạch vòng: một nguồn \qty{6.0}{V} và hai điện trở \qty{1.0}{kΩ} và \qty{2.0}{kΩ}. Viết hệ cỡ 1 × 1 của nó và tìm dòng điện.
2. Trong @eq:mtx-opening-system, điện trở nào cho phần tử $A_{34} = -6{,}8$? Dùng @fig:mtx-opening.
3. Hai mạch vòng không có điện trở chung nào. Phần tử $A_{12}$ của ma trận của chúng là bao nhiêu?
:::
