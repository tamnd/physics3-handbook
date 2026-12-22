---
title: Ma trận thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/02-bpi-matrix.md
source_hash: "3b99a6c0"
translator: agent:f1
reviewed_by: ""
---

Chương 3 viết thứ nguyên của một đại lượng thành một cột gồm ba số mũ, của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Hãy đặt các cột của mọi đại lượng của một bài toán cạnh nhau. Kết quả là **ma trận thứ nguyên** của bài toán: một cột cho mỗi đại lượng và một hàng cho mỗi thứ nguyên cơ bản. Với con lắc, khi các đại lượng theo thứ tự $T$, $L$, $m$, $g$, $\theta_0$,
$$ \mathbf{D} = \begin{pmatrix} 0 & 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & -2 & 0 \end{pmatrix} . $$ {#eq:bpi-pendulum-matrix}
Các hàng là $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Một bài toán có $n$ đại lượng và ba thứ nguyên cơ bản có một ma trận $3 \times n$. Với các đại lượng điện, có thêm một hàng cho cường độ dòng điện, và với nhiệt, có thêm một hàng cho nhiệt độ.

## Một nhóm là một vectơ

Một tích các lũy thừa $T^{x_1} L^{x_2} m^{x_3} g^{x_4} \theta_0^{x_5}$ có một vectơ số mũ, $\mathbf{x} = (x_1, \dots, x_5)$. Số mũ của $\mathsf{L}$ trong tích là hàng thứ nhất của $\mathbf{D}$ nhân với $\mathbf{x}$, và điều tương tự đúng với $\mathsf{M}$ và $\mathsf{T}$. Vậy tích là một nhóm khi
$$ \mathbf{D}\mathbf{x} = \mathbf{0} . $$ {#eq:bpi-null}
Các nhóm của một bài toán là các vectơ mà ma trận biến thành không. Các vectơ này tạo thành không gian không của ma trận, và một cơ sở của không gian không cho một cơ sở của các nhóm. Tổng của hai vectơ số mũ là tích của hai nhóm, và một bội của một vectơ là một lũy thừa của một nhóm.

::: example ex:bpi-pendulum-null (Các nhóm của con lắc từ không gian không)
Giải $\mathbf{D}\mathbf{x} = \mathbf{0}$ với ma trận của @eq:bpi-pendulum-matrix.

*Các phương trình.* Ba hàng cho
$$ \mathsf{L}:\ x_2 + x_4 = 0, \qquad \mathsf{M}:\ x_3 = 0, \qquad \mathsf{T}:\ x_1 - 2x_4 = 0 . $$
*Các số mũ tự do.* Ba phương trình xác định ba số mũ, nên còn hai số mũ tự do. Chọn $x_4$ và $x_5$ tự do. Khi đó $x_2 = -x_4$, $x_3 = 0$ và $x_1 = 2x_4$.

*Một cơ sở.* $x_4 = 1$, $x_5 = 0$ cho $\mathbf{x}_1 = (2, -1, 0, 1, 0)$, là nhóm $T^{2} g/L$. $x_4 = 0$, $x_5 = 1$ cho $\mathbf{x}_2 = (0, 0, 0, 0, 1)$, là nhóm $\theta_0$. Mọi nghiệm đều là $x_4\mathbf{x}_1 + x_5\mathbf{x}_2$.

*Kiểm tra.* $T^{2}g/L$ là bình phương của $\Pi_1$ trong @eq:bpi-pendulum-groups, nên nó mang cùng định luật.
:::

@fig:bpi-matrix cho thấy ma trận và hai vectơ bên dưới nó. Mỗi hàng của ma trận nhân với mỗi vectơ cho không.

::: figure fig:bpi-matrix {fig=f1-05-matrix width=1 interactive=bpi-matrix}
Ma trận thứ nguyên của con lắc, với một cột cho mỗi đại lượng và một hàng cho mỗi thứ nguyên cơ bản. Dưới vạch kẻ là hai vectơ số mũ của @ex:bpi-pendulum-null trong cùng các cột, và các nhóm mà chúng cho.
:::

## Hạng

Hạng $r$ của ma trận là số hàng độc lập tuyến tính của nó, cũng là số cột độc lập của nó. Với con lắc, các cột của $T$, $m$ và $L$ là $(0, 0, 1)$, $(0, 1, 0)$ và $(1, 0, 0)$, và chúng độc lập, nên $r = 3$. Hạng là số phương trình độc lập mà các số mũ của một nhóm phải thỏa mãn. Trong ví dụ, ba phương trình xác định ba số mũ, và hai số mũ còn lại vẫn tự do.

Hạng không phải lúc nào cũng bằng số thứ nguyên cơ bản. Nếu $\mathsf{M}$ và $\mathsf{T}$ chỉ xuất hiện trong tổ hợp $\mathsf{M}\mathsf{T}^{-2}$, thì hàng của $\mathsf{T}$ bằng $-2$ nhân với hàng của $\mathsf{M}$, và hạng là 2. @sec:bpi-theorem cho một bài toán như vậy.

::: check chk:bpi-matrix
1. Viết ma trận thứ nguyên của $F$, $\rho$, $v$ và $A$ trong định luật lực cản $F = C\rho v^{2} A$ của Chương 4.
2. Tìm hạng của nó.
3. Vectơ $(1, -1, -2, -1)$ nằm trong không gian không của nó. Đó là nhóm nào?
:::
