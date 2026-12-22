---
title: "Chọn các nhóm"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/04-bpi-choosing.md
source_hash: "ed112144"
translator: agent:f1
reviewed_by: ""
---

Định lí pi cho số nhóm của một bài toán. Nó không nói nên dùng những nhóm nào. Mục này cho một phương pháp luôn tìm được một tập các nhóm, và ba quy tắc để chọn tập này thay cho tập khác.

## Các đại lượng lặp lại

Phương pháp các đại lượng lặp lại có ba bước.

1. Chọn $r$ đại lượng của danh sách có các cột độc lập trong ma trận thứ nguyên. Đó là các đại lượng lặp lại, và mọi nhóm đều có thể dùng chúng.
2. Với mỗi đại lượng $Q$ còn lại, tìm tích lũy thừa $P$ của các đại lượng lặp lại có thứ nguyên của $Q$. Khi đó $Q/P$ là một nhóm.
3. $n - r$ đại lượng còn lại cho $n - r$ nhóm.

Bước 2 có đúng một nghiệm, vì $r$ cột là độc lập và ma trận có hạng $r$. Các nhóm là độc lập, vì mỗi nhóm chứa một đại lượng mà các nhóm khác không chứa. Vậy các nhóm là một cơ sở của không gian không. Đừng dùng đại lượng mà bạn muốn tìm làm đại lượng lặp lại. Khi đó nó chỉ có mặt trong một nhóm, và định luật cho nó dưới dạng một hàm của các nhóm khác.

::: example ex:bpi-repeating (Các nhóm của lực cản lên một quả cầu)
Một quả cầu nhẵn đường kính $D$ chuyển động với tốc độ $v$ qua một chất lưu có khối lượng riêng $\rho$ và độ nhớt $\eta$. Chất lưu đẩy lên quả cầu một lực cản $F$. Tìm một tập các nhóm.

*Số nhóm.* Danh sách $F$, $\rho$, $v$, $D$, $\eta$ có $n = 5$. Trong các hàng $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, các cột của $\rho$, $v$ và $D$ là $(-3, 1, 0)$, $(1, 0, -1)$ và $(1, 0, 0)$. Chúng độc lập, nên $r = 3$ và $k = 2$.

*Các đại lượng lặp lại.* Lấy $\rho$, $v$ và $D$. Lực là đại lượng cần tìm, nên nó không nằm trong số đó.

*Nhóm của $F$.* Tích $\rho^{x} v^{y} D^{z}$ có thứ nguyên $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ của một lực khi $x = 1$ cho $\mathsf{M}$, $-y = -2$ cho $\mathsf{T}$ và $-3x + y + z = 1$ cho $\mathsf{L}$. Vậy $x = 1$, $y = 2$, $z = 2$, và nhóm là $F/(\rho v^{2} D^{2})$.

*Nhóm của $\eta$.* Các phương trình là $x = 1$, $-y = -1$ và $-3x + y + z = -1$, nên $z = 1$. Nhóm là $\eta/(\rho v D)$.

*Định luật.* $F/(\rho v^{2} D^{2}) = f\bigl(\eta/(\rho v D)\bigr)$, với một hàm chưa biết $f$.

*Kiểm tra.* Nhóm thứ hai là $1/\mathrm{Re}$ của @ex:bpi-is-group, nên định luật cũng có thể dùng $\mathrm{Re}$.
:::

## Đổi cơ sở

Một không gian không có nhiều cơ sở, nên một bài toán có nhiều tập nhóm. Lấy $\eta$, $v$ và $D$ làm các đại lượng lặp lại cho lực cản. Khi đó các nhóm là $F/(\eta v D)$ và $\rho v D/\eta$. Chúng là tích của các nhóm của @ex:bpi-repeating:
$$ \frac{F}{\eta v D} = \frac{F}{\rho v^{2} D^{2}} \cdot \frac{\rho v D}{\eta} . $$
Hai nhóm độc lập bất kì của một bài toán chứa cùng một thông tin. Một định luật viết theo một tập nhóm có thể viết lại theo một tập khác.

@fig:bpi-bases cho thấy điều này với lực cản. Viết một nhóm dưới dạng $F^{a}\eta^{b}\rho^{x}v^{y}D^{z}$. Khi $a$ và $b$ đã cho, ba phương trình của các thứ nguyên xác định $x$, $y$ và $z$. Vậy mỗi nhóm là một điểm $(a, b)$ của một mặt phẳng, và các nhóm có số mũ nguyên là các điểm của một lưới. Cặp $C_\mathrm{D}$, $\mathrm{Re}$ là một cơ sở của mặt phẳng. Cặp $C_\mathrm{D}\mathrm{Re}^{2}$, $\mathrm{Re}$ là một cơ sở khác. Mỗi điểm của lưới là một tổ hợp của mỗi cặp, với các hệ số nguyên.

::: figure fig:bpi-bases {fig=f1-05-bases width=0.8}
Các nhóm của lực cản lên một quả cầu dưới dạng các điểm $(a, b)$, trong đó $a$ là số mũ của $F$ và $b$ là số mũ của $\eta$. Hai cơ sở của mặt phẳng được vẽ bằng các mũi tên: $C_\mathrm{D}$ và $\mathrm{Re}$, và $C_\mathrm{D}\mathrm{Re}^{2}$ và $\mathrm{Re}$.
:::

## Các nhóm có ý nghĩa

Tập nào là tốt nhất? Ba quy tắc giúp chọn.

- *Đặt đại lượng chưa biết vào một nhóm.* Khi đó định luật cho đại lượng chưa biết. Với lực cản, $F = \rho v^{2} D^{2} f(\mathrm{Re})$.
- *Dùng các nhóm có ý nghĩa vật lí.* Số Reynolds $\rho v D/\eta$ là tỉ số giữa bậc độ lớn của lực quán tính của chất lưu, $\rho v^{2} D^{2}$, và bậc độ lớn của lực nhớt, $\eta v D$.
- *Dùng các số mũ nguyên nhỏ.* Một nhóm có các số mũ 1, 2 và $-1$ dễ đọc và dễ đo hơn một nhóm có $\frac{7}{3}$.

Với lực cản, nhóm có ý nghĩa thường dùng là hệ số cản
$$ C_\mathrm{D} = \frac{F}{\frac{1}{2}\rho v^{2} A} . $$ {#eq:bpi-cd}
Nó so sánh lực cản với áp suất $\frac{1}{2}\rho v^{2}$ của chất lưu chuyển động lên diện tích chính diện $A$. Với một quả cầu $A = \pi D^{2}/4$. Các thừa số $\frac{1}{2}$ và $\pi/4$ là các số thuần túy, nên chúng không làm thay đổi nhóm.

Một nhóm mới cũng có thể loại bỏ một đại lượng. Tích $C_\mathrm{D}\mathrm{Re}^{2}$ bằng một số nhân với $\rho F/\eta^{2}$, nên nó không chứa $v$ và không chứa $D$. Đó là nhóm thích hợp khi tốc độ là đại lượng chưa biết, như với một hạt cát rơi trong nước ở tốc độ cuối của nó.

::: check chk:bpi-choosing
1. Với con lắc, lấy $L$, $m$ và $g$ làm các đại lượng lặp lại. $T$ và $\theta_0$ cho những nhóm nào?
2. Với lực cản, lấy $\eta$, $\rho$ và $D$ làm các đại lượng lặp lại. Tìm nhóm của $F$.
3. Tìm lũy thừa $n$ để $C_\mathrm{D}\mathrm{Re}^{n}$ không chứa $\rho$.
:::
