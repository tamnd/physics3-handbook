---
title: Các nhóm không thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/01-bpi-groups.md
source_hash: "26dff4c2"
translator: agent:f1
reviewed_by: ""
---

Một **nhóm không thứ nguyên** là một tích các lũy thừa của các đại lượng của một bài toán có thứ nguyên 1. Giá trị của nó không đổi khi bạn đổi đơn vị. Ví dụ, nhóm $v^{2}/(g L)$ của một tốc độ, gia tốc rơi tự do và một độ dài có thứ nguyên $(\mathsf{L}\mathsf{T}^{-1})^{2}/(\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}) = 1$. Một quả bóng chuyển động với tốc độ 3 m/s trên một sợi dây dài 1 m cho cùng một giá trị khi tính bằng mét và giây và khi tính bằng foot và phút.

Chương 3 gọi những đại lượng như vậy là không thứ nguyên (@sec:dim-dimensionless). Một nhóm là một đại lượng không thứ nguyên tạo từ danh sách của một bài toán. Một số thuần túy nhân với một nhóm, một lũy thừa của một nhóm và tích của hai nhóm cũng là các nhóm.

## Các nhóm của con lắc

Con lắc của @sec:dan-pendulum có danh sách $T$, $L$, $m$, $g$ và $\theta_0$. Từ danh sách này có hai nhóm:
$$ \Pi_1 = T\sqrt{\frac{g}{L}} , \qquad \Pi_2 = \theta_0 . $$ {#eq:bpi-pendulum-groups}
Không nhóm nào có thể chứa khối lượng $m$, vì không đại lượng nào khác trong danh sách mang $\mathsf{M}$. Định luật của Chương 4, $T = \sqrt{L/g}\,f(\theta_0)$, nói cùng điều đó bằng các nhóm: $\Pi_1 = f(\Pi_2)$. Định luật là một hệ thức giữa hai nhóm, và nó không có dạng nào khác.

@fig:bpi-collapse cho thấy điều này có ý nghĩa gì với dữ liệu. Bên trái là chu kì của ba con lắc theo biên độ: hai con lắc trên Trái Đất và một con lắc trên Mặt Trăng. Chúng cho ba đường cong. Bên phải, cùng các chu kì đó được viết theo nhóm $\Pi_1$, và ba đường cong trở thành một. Một đường cong trong mặt phẳng của hai nhóm chứa định luật cho mọi con lắc đơn.

::: figure fig:bpi-collapse {fig=f1-05-collapse width=1}
Bên trái: chu kì theo biên độ của các con lắc dài 1 m và 0,25 m trên Trái Đất và dài 1 m trên Mặt Trăng. Bên phải: cùng các chu kì đó, viết thành nhóm $T\sqrt{g/L}$. Các dấu của ba con lắc nằm trên một đường cong, bằng $2\pi$ nhân với thừa số của @fig:dan-amplitude.
:::

## Vì sao định luật là định luật của các nhóm

Vì sao một định luật vật lí phải là một hệ thức giữa các nhóm? Câu trả lời là quy tắc đồng nhất thứ nguyên của Chương 3. Mỗi vế của một định luật vật lí có một thứ nguyên, nên định luật đúng trong mọi hệ đơn vị. Lấy một đơn vị độ dài nhỏ hơn 10 lần. Các số của $L$ và $g$ lớn hơn 10 lần, còn số của $T$ giữ nguyên. Một định luật đúng vẫn phải đúng. Một nhóm có cùng giá trị trong hai hệ, nên một hệ thức giữa các nhóm đúng trong cả hai hệ. Hệ thức $T = 2\sqrt{L}$, với $T$ tính bằng giây và $L$ tính bằng mét, khớp với một con lắc trên Trái Đất, nhưng nó sai khi đơn vị độ dài thay đổi. Nó là một quy tắc cho một nơi và một bộ đơn vị, không phải một định luật của tự nhiên.

::: example ex:bpi-is-group (Tích nào là nhóm?)
Một quả bóng đường kính $D$ chuyển động với tốc độ $v$ trong một chất lưu có khối lượng riêng $\rho$ và độ nhớt $\eta$, và $F$ là lực cản lên nó. Tìm xem tích nào trong ba tích $\rho v D/\eta$, $F/(\rho v D)$ và $v^{2}/(g D)$ là không thứ nguyên.

*Các thứ nguyên.* $\dim\eta = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$ theo @chk:bpi-ready, và $\dim\rho = \mathsf{M}\mathsf{L}^{-3}$.

*Tích thứ nhất.* $\dim(\rho v D) = \mathsf{M}\mathsf{L}^{-3}\,\mathsf{L}\mathsf{T}^{-1}\,\mathsf{L} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$, là thứ nguyên của $\eta$. Vậy $\rho v D/\eta$ là một nhóm. Đó là số Reynolds $\mathrm{Re}$, và Chương 6 dùng nó cho các mô hình.

*Tích thứ hai.* $\dim F/\dim(\rho v D) = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}/(\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}) = \mathsf{L}^{2}\mathsf{T}^{-1}$. Nó không phải là một nhóm.

*Tích thứ ba.* $\dim(v^{2}/(gD)) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}) = 1$. Nó là một nhóm.
:::

::: check chk:bpi-groups
1. Chứng tỏ rằng $G M T^{2}/a^{3}$ là một nhóm, trong đó $G$ là hằng số hấp dẫn, $M$ là một khối lượng, $T$ là một thời gian và $a$ là một độ dài.
2. Một định luật viết $\Pi_1 = 3\Pi_2^{2}$. Hệ thức $\Pi_1/\Pi_2^{2} = 3$ có phải là cùng định luật đó không?
3. Vì sao một khối lượng không thể nằm trong một nhóm khi nó là đại lượng duy nhất của danh sách có $\mathsf{M}$?
:::
