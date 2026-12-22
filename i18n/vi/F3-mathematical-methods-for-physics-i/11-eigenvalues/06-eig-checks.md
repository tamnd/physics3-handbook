---
title: Kiểm tra trị riêng
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/06-eig-checks.md
source_hash: "011f93c3"
translator: agent
reviewed_by: ""
---

Một chương trình cho các trị riêng với nhiều chữ số, còn một phép tính tay cho chúng kèm theo nguy cơ nhầm lẫn. Dù theo cách nào, một vài phép kiểm tra cũng bắt được phần lớn các lỗi trong một phút. Mục này tập hợp các phép kiểm tra đó.

## Vết và định thức

Với mọi ma trận $n$ nhân $n$,
$$ \lambda_1 + \lambda_2 + \dots + \lambda_n = \operatorname{tr}\mathsf{A} , \qquad \lambda_1\lambda_2\cdots\lambda_n = \det\mathsf{A} . $$ {#eq:eig-trace-det}
Lí do nằm ở đa thức đặc trưng. Các nghiệm của nó là các trị riêng, nên nó bằng $(\lambda_1 - \lambda)(\lambda_2 - \lambda)\cdots(\lambda_n - \lambda)$. Đặt $\lambda = 0$ vào biểu thức này và vào $\det(\mathsf{A} - \lambda\mathsf{I})$: hai biểu thức lần lượt cho tích các trị riêng và $\det\mathsf{A}$. Trong định thức, số hạng chứa $\lambda^{n-1}$ chỉ đến từ tích các phần tử đường chéo $(a_{11} - \lambda)\cdots(a_{nn} - \lambda)$, nên hệ số của nó là $\pm$ vết, còn trong tích các thừa số thì hệ số đó là $\pm$ tổng các trị riêng. Tòa tháp của @sec:eig-tower đã vượt qua cả hai phép kiểm tra. Một trị riêng bằng không, như ở mode không của @sec:eig-molecules, có nghĩa là $\det\mathsf{A} = 0$.

## Ước lượng từ một dạng bất kì

Hãy đoán một dạng $\mathbf{x}$ cho mode chậm nhất, và tính [thương Rayleigh]{.idx}
$$ R(\mathbf{x}) = \frac{\mathbf{x}^\mathsf{T}\mathsf{K}\,\mathbf{x}}{\mathbf{x}^\mathsf{T}\mathsf{M}\,\mathbf{x}} . $$ {#eq:eig-rayleigh}
Theo @eq:eig-energy, tử số bằng hai lần thế năng đàn hồi của dạng đó, và mẫu số, nhân với $\omega^2$, bằng hai lần động năng lớn nhất của nó. Khi $\mathbf{x}$ là một mode, $R = \omega^2$ một cách chính xác. Với mọi dạng khác, hãy viết $\mathbf{x}$ thành tổng các mode, như trong @sec:eig-symmetric: khi đó $R$ là trung bình của các $\omega_i^2$, với trọng số là bình phương của các thành phần. Một giá trị trung bình không bao giờ nhỏ hơn giá trị nhỏ nhất, nên
$$ \omega_1^2 \le R(\mathbf{x}) \quad \text{với mọi } \mathbf{x} . $$
Một dạng đoán sai một chút cho $\omega_1$ chỉ sai rất ít, vì sai số đi vào qua bình phương của các thành phần nhỏ. Rayleigh đã tìm các tần số của dây và thanh theo cách này [@rayleigh1877].

::: example ex:eig-rayleigh (Một phép kiểm tra nhanh trên tòa tháp)
Ước lượng tần số thấp nhất của tòa tháp của @ex:eig-tower từ dạng đoán rằng các tầng dời đi tỉ lệ với độ cao của chúng, $\mathbf{x} = (1, 2, 3)$.

*Ước lượng.* Dạng thật $(0{,}445, 0{,}802, 1)$ gần với $(1, 2, 3)/3 = (0{,}333, 0{,}667, 1)$, nên $R$ phải lớn hơn giá trị thật một chút.

*Thương.* $(\mathsf{K}/k)\,\mathbf{x} = (2 - 2,\ -1 + 4 - 3,\ -2 + 3) = (0, 0, 1)$, nên $\mathbf{x}^\mathsf{T}\mathsf{K}\mathbf{x} = 3k$. Với $\mathsf{M} = m\mathsf{I}$, $\mathbf{x}^\mathsf{T}\mathsf{M}\mathbf{x} = 14m$. Vậy $R = 3k/14m$, và
$$ \omega_1 \approx \sqrt{\frac{3}{14}}\times\qty{63.25}{rad/s} = \qty{29.3}{rad/s} , \qquad f_1 \approx \qty{4.66}{Hz} . $$

*Kiểm tra.* Giá trị tính từ trị riêng là \qty{4.48}{Hz}, và ước lượng lớn hơn giá trị đó \qty{4}{\%}, đúng như cận trên nói nó phải thế. Một dạng đường thẳng cho tần số thấp nhất đủ tốt để bắt được một lỗi sai một thừa số trong $\mathsf{K}$.
:::

## Một danh sách các phép kiểm tra

@fig:eig-checks gom các phép kiểm tra cho một tập các mode vào một chỗ.

::: figure fig:eig-checks {fig=f3-11-checks width=1}
Các phép kiểm tra cho các mode của $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$, lấy tòa tháp của @ex:eig-tower làm ví dụ. (a) Tính đối xứng: $\mathsf{K}$ bằng ma trận chuyển vị của nó, và mỗi hàng của một hệ tự do có tổng bằng không. (b) Vết và định thức, @eq:eig-trace-det: $0{,}198 + 1{,}555 + 3{,}247 = 5$ và $0{,}198 \times 1{,}555 \times 3{,}247 = 1$. (c) Các dạng mode: $\mathbf{a}_i^\mathsf{T}\mathsf{M}\mathbf{a}_j = 0$, và mode $j$ đổi dấu $j - 1$ lần. (d) Cận trên của @eq:eig-rayleigh: dạng thẳng cho \qty{4.66}{Hz}, cao hơn mode thấp nhất ở \qty{4.48}{Hz}.
:::

Hai phép kiểm tra nữa không cần đến đại số. Đơn vị: $\omega^2$ là $\mathsf{K}$ chia cho $\mathsf{M}$, tính bằng \unit{N/(m kg)}, tức là \unit{s^-2}. Giới hạn: cho một hệ số ghép tiến tới không, các mode phải trở thành chuyển động của các phần riêng rẽ, như với các con lắc của @eq:eig-pendulums khi $k_\mathrm{c} = 0$.

::: check chk:eig-checks
1. Một ma trận 3 nhân 3 có các trị riêng 1, 2 và $\lambda_3$, và có vết bằng 10. Tìm $\lambda_3$ và định thức.
2. Với các xe của @ex:eig-carts, tìm $R$ cho dạng $(1, 0)$, và chứng tỏ rằng nó nằm giữa $\omega_1^2$ và $\omega_2^2$.
3. Một chương trình cho các trị riêng của tòa tháp là 0,198, 1,555 và 3,427. Phép kiểm tra nào phát hiện ra lỗi?
:::
