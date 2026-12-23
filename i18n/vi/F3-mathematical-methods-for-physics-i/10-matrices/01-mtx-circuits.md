---
title: Một mạch điện như một hệ phương trình
source: content/F3-mathematical-methods-for-physics-i/10-matrices/01-mtx-circuits.md
source_hash: "a1921771"
translator: agent
reviewed_by: ""
---

Mắc thêm một điện trở vào một mạch có hai mạch vòng, và mọi dòng điện trong mạch đều thay đổi. Vì vậy bạn không thể tìm một dòng trước rồi mới tới các dòng kia, mà phải tìm tất cả cùng nhau. Điều bạn làm được ngay là viết ra những gì mạch phải tuân theo. Có hai quy tắc, và mỗi quy tắc cho một phương trình tuyến tính của các dòng điện. Trong mục này chúng ta viết các phương trình đó cho hai và ba mạch vòng, rồi đưa chúng về dạng ma trận.

## Hai quy tắc của một mạch điện

Quy tắc nút nói rằng điện tích không dồn lại tại một nút. Ở trạng thái ổn định, dòng điện chạy vào một nút bao nhiêu thì chạy ra bấy nhiêu:
$$ \sum_\text{in} I = \sum_\text{out} I . $$ {#eq:mtx-junction}
Quy tắc vòng nói rằng điện thế tại mỗi điểm chỉ có một giá trị. Nếu bạn đi hết một vòng kín và trở về chỗ xuất phát, các độ biến thiên của điện thế phải cộng lại bằng không. Một nguồn có suất điện động $\mathcal{E}$ nâng điện thế lên $\mathcal{E}$ từ cực $-$ tới cực $+$. Một điện trở $R$ hạ điện thế đi $RI$ theo chiều của dòng điện $I$. Quanh mỗi mạch vòng,
$$ \sum \mathcal{E} = \sum R I , $$ {#eq:mtx-loop}
với mỗi suất điện động và mỗi độ giảm thế lấy theo dấu của nó, theo chiều mà bạn đi quanh vòng. Cả hai quy tắc đều tuyến tính: các dòng điện chỉ có lũy thừa bậc nhất, nhân với một điện trở hoặc nhân với 1. E1, Chương 6 dùng hai quy tắc này cho nhiều mạch điện hơn.

## Dòng điện vòng

Bạn có thể gán cho mỗi điện trở một dòng điện riêng và viết quy tắc nút tại mỗi nút. Có một cách cần ít ẩn hơn. Gán cho mỗi mạch vòng một dòng điện chạy quanh nó, theo chiều kim đồng hồ, như trong @fig:mtx-two-loop a. Điện trở nào chỉ thuộc một mạch vòng thì mang dòng điện vòng này, còn điện trở nằm giữa hai mạch vòng thì mang hiệu của hai dòng điện vòng. Khi đó quy tắc nút tự động đúng, vì mỗi dòng điện vòng đã đi vào một nút thì cũng đi ra khỏi nút đó. Chỉ còn lại quy tắc vòng, một phương trình cho mỗi mạch vòng. Đó là **phương pháp dòng điện vòng**.

::: figure fig:mtx-two-loop {fig=f3-10-two-loop width=1}
Một mạch điện có hai mạch vòng. (a) Nguồn $\mathcal{E}_1 = \qty{9.0}{V}$, nguồn $\mathcal{E}_2 = \qty{1.5}{V}$ và ba điện trở, với các dòng điện vòng $I_1$ và $I_2$ (màu nhấn). Điện trở ở giữa $R_3$ mang dòng $I_1 - I_2$ hướng xuống. (b) Hai phương trình vòng như hai đường thẳng trong mặt phẳng $(I_1, I_2)$. Hai đường thẳng cắt nhau tại nghiệm.
:::

::: example ex:mtx-two-loop (Các dòng điện của hai mạch vòng)
Trong @fig:mtx-two-loop a, $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.0}{kΩ}$ và $R_3 = \qty{3.0}{kΩ}$. Nguồn $\mathcal{E}_2$ đẩy ngược chiều dòng điện vòng $I_2$. Tìm các dòng điện vòng và dòng điện trong $R_3$.

*Ước lượng.* Nguồn \qty{9}{V} đẩy một dòng điện qua tổng cộng khoảng \qty{3}{kΩ}, nên $I_1$ cỡ vài miliampe, và $I_2$ nhỏ hơn.

*Các phương trình.* Đo các điện trở bằng kΩ, các dòng điện bằng mA và các hiệu điện thế bằng V, vì \qty{1}{kΩ} nhân \qty{1}{mA} là \qty{1}{V}. Đi quanh mạch vòng bên trái theo chiều kim đồng hồ: nguồn thứ nhất cho $+9{,}0$, $R_1$ làm giảm thế $1{,}0\,I_1$ và $R_3$ làm giảm thế $3{,}0\,(I_1 - I_2)$. Rồi đi quanh mạch vòng bên phải theo chiều kim đồng hồ: nguồn thứ hai cho $-1{,}5$, $R_2$ làm giảm thế $2{,}0\,I_2$ và $R_3$ làm giảm thế $3{,}0\,(I_2 - I_1)$. Gom các số hạng lại:
$$ \begin{aligned} 4.0\,I_1 - 3.0\,I_2 &= 9.0 , \\ -3.0\,I_1 + 5.0\,I_2 &= -1.5 . \end{aligned} $$ {#eq:mtx-two-loop}

*Lời giải.* Nhân phương trình thứ nhất với $3/4$ và cộng nó vào phương trình thứ hai: $(5{,}0 - 2{,}25)\,I_2 = -1{,}5 + 6{,}75$, nên $I_2 = 5{,}25/2{,}75 = 1{,}909$. Khi đó $I_1 = (9{,}0 + 3{,}0 \times 1{,}909)/4{,}0 = 3{,}682$. Các dòng điện vòng là \qty{3.68}{mA} và \qty{1.91}{mA}, và $R_3$ mang dòng $I_1 - I_2 = \qty{1.77}{mA}$ hướng xuống.

*Kiểm tra.* Đi quanh vòng ngoài của mạch, qua nguồn thứ nhất, $R_1$, $R_2$ và nguồn thứ hai, một vòng mà ta chưa dùng tới. Quy tắc vòng cho $9{,}0 - 1{,}5 = 1{,}0 \times 3{,}682 + 2{,}0 \times 1{,}909 = 7{,}500$, đúng như phải có.
:::

Mỗi phương trình vòng là một đường thẳng trong mặt phẳng $(I_1, I_2)$, như trong @fig:mtx-two-loop b. Nghiệm là điểm nằm trên cả hai đường thẳng. Hai đường thẳng trong mặt phẳng cũng có thể song song hoặc trùng nhau, và @sec:mtx-elimination sẽ trở lại với các trường hợp này.

## Ba mạch vòng

@fig:mtx-three-loop cho thấy một mạch hình thang gồm ba mạch vòng với một nguồn. Mỗi điện trở $R_\mathrm{a}$ và $R_\mathrm{b}$ nằm giữa hai mạch vòng. Viết quy tắc vòng cho từng mạch vòng, với các điện trở tính bằng kΩ, ta được
$$ \begin{aligned} 4\,I_1 - 2\,I_2 &= 9 , \\ -2\,I_1 + 5\,I_2 - 2\,I_3 &= 0 , \\ -2\,I_2 + 6\,I_3 &= 0 . \end{aligned} $$ {#eq:mtx-three-loop}
Hãy nhìn quy luật ở hàng thứ nhất: $4 = R_1 + R_\mathrm{a}$ là tổng các điện trở quanh mạch vòng 1, và $-2$ là số đối của điện trở chung $R_\mathrm{a}$. Mạch vòng ở giữa giáp cả hai mạch vòng kia nên phương trình ứng với nó có cả ba dòng điện, còn mỗi mạch vòng ở ngoài chỉ giáp mạch vòng ở giữa. @sec:mtx-elimination giải hệ này.

::: figure fig:mtx-three-loop {fig=f3-10-three-loop width=1}
Một mạch hình thang gồm ba mạch vòng. Nguồn \qty{9.0}{V} cấp điện cho mạch vòng 1. Mỗi điện trở $R_1 = \qty{2.0}{kΩ}$, $R_2 = \qty{1.0}{kΩ}$ và $R_3 = \qty{4.0}{kΩ}$ thuộc một mạch vòng, còn mỗi bậc thang $R_\mathrm{a} = R_\mathrm{b} = \qty{2.0}{kΩ}$ thuộc hai mạch vòng. Các dòng điện vòng $I_1$, $I_2$ và $I_3$ chạy theo chiều kim đồng hồ.
:::

## Dạng ma trận

Các số đứng trước các ẩn của @eq:mtx-three-loop tạo thành một bảng vuông, và các vế phải tạo thành một cột. Chúng ta viết hệ dưới dạng
$$ \mathsf{A}\mathbf{x} = \mathbf{b} , \qquad \begin{pmatrix} 4 & -2 & 0 \\ -2 & 5 & -2 \\ 0 & -2 & 6 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \end{pmatrix} = \begin{pmatrix} 9 \\ 0 \\ 0 \end{pmatrix} . $$ {#eq:mtx-system}
Bảng $\mathsf{A}$ là một ma trận cỡ 3 × 3: nó có ba hàng và ba cột, và phần tử $A_{ij}$ nằm ở hàng $i$, cột $j$. Cột $\mathbf{x}$ chứa các ẩn, và $\mathbf{b}$ chứa dữ liệu. Tích $\mathsf{A}\mathbf{x}$ là cột có phần tử thứ $i$ bằng tích vô hướng của hàng $i$ của $\mathsf{A}$ với $\mathbf{x}$:
$$ (\mathsf{A}\mathbf{x})_i = \sum_j A_{ij}\, x_j . $$ {#eq:mtx-matrix-vector}
Vì vậy mỗi hàng của $\mathsf{A}\mathbf{x} = \mathbf{b}$ là một phương trình của hệ.

Với một mạch điện, bạn có thể đọc ngay $\mathsf{A}$ từ sơ đồ mà không cần viết các phương trình trước. Phần tử đường chéo $A_{kk}$ là tổng các điện trở quanh mạch vòng $k$. Phần tử $A_{jk}$ ngoài đường chéo là số đối của điện trở chung của hai mạch vòng $j$ và $k$, hoặc bằng không. Phần tử $b_k$ là tổng các suất điện động của các nguồn quanh mạch vòng $k$, mỗi suất điện động lấy theo dấu của nó. Một điện trở chung của hai mạch vòng $j$ và $k$ xuất hiện trong $A_{jk}$ và trong $A_{kj}$, nên ma trận là ma trận đối xứng: $A_{jk} = A_{kj}$.

Cũng theo cách đó, năm mạch vòng của @fig:mtx-opening cho một hệ cỡ 5 × 5. Với các điện trở tính bằng kΩ,
$$ \begin{pmatrix} 6.7 & -1.0 & 0 & -4.7 & 0 \\ -1.0 & 5.4 & -2.2 & 0 & 0 \\ 0 & -2.2 & 10.5 & -6.8 & -1.5 \\ -4.7 & 0 & -6.8 & 14.8 & -3.3 \\ 0 & 0 & -1.5 & -3.3 & 4.8 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \\ I_4 \\ I_5 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 9.0 \end{pmatrix} . $$ {#eq:mtx-opening-system}
Nguồn nằm trong mạch vòng 5, nên $b_5$ là phần tử duy nhất của $\mathbf{b}$ khác không. Nhiều phần tử của $\mathsf{A}$ bằng không, vì mỗi mạch vòng chỉ giáp một vài mạch vòng khác. Với mạng điện trên một vi mạch, có hàng triệu mạch vòng, gần như mọi phần tử của ma trận đều bằng không.

::: check chk:mtx-circuits
1. Một mạch điện có một mạch vòng: một nguồn \qty{6.0}{V} và hai điện trở \qty{1.0}{kΩ} và \qty{2.0}{kΩ}. Viết hệ cỡ 1 × 1 của mạch và tìm dòng điện.
2. Trong @eq:mtx-opening-system, điện trở nào cho phần tử $A_{34} = -6{,}8$? Dùng @fig:mtx-opening.
3. Hai mạch vòng không có điện trở chung nào. Phần tử $A_{12}$ của ma trận là bao nhiêu?
:::
