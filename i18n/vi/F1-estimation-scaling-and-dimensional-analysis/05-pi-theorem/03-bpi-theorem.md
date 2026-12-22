---
title: Định lí pi
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/03-bpi-theorem.md
source_hash: "d300e867"
translator: agent:f1
reviewed_by: ""
---

Các nhóm của một bài toán là không gian không của ma trận thứ nguyên của nó, và đại số tuyến tính cho số chiều của một không gian không. Sự kiện đó chính là định lí.

::: theorem thm:bpi-pi (Định lí pi)
Xét một định luật vật lí $f(Q_1, \dots, Q_n) = 0$ giữa $n$ đại lượng mà ma trận thứ nguyên của chúng có hạng $r$. Giả sử danh sách chứa mọi đại lượng mà định luật phụ thuộc vào, và định luật đúng trong mọi hệ đơn vị tạo ra bằng cách đổi độ lớn của các đơn vị cơ bản. Khi đó định luật có thể viết thành một hệ thức
$$ \Phi(\Pi_1, \dots, \Pi_k) = 0 $$ {#eq:bpi-pi}
giữa $k = n - r$ nhóm không thứ nguyên độc lập $\Pi_1, \dots, \Pi_k$ của các đại lượng.
:::

Đây là **định lí pi Buckingham**. Tên gọi đến từ chữ cái $\Pi$ mà Buckingham dùng cho các nhóm năm 1914 [@buckingham1914]. Số đếm $k = n - r$ là định lí hạng và số chiều hạt nhân của đại số tuyến tính: một ma trận có $n$ cột và hạng $r$ có một không gian không với số chiều $n - r$. Vậy bài toán có $n - r$ vectơ số mũ độc lập, và mọi nhóm đều là một tích các lũy thừa của $k$ nhóm của một cơ sở.

Vì sao định luật chỉ có thể dùng các nhóm? Hãy chọn $r$ đại lượng trong danh sách có các cột độc lập. Đổi độ lớn của các đơn vị cơ bản sao cho mỗi đại lượng trong $r$ đại lượng đó có số đo 1. Điều đó luôn làm được, vì các cột độc lập. Trong các đơn vị này, mỗi đại lượng khác có số đo bằng giá trị của nhóm của nó với $r$ đại lượng đã chọn. Định luật cũng phải đúng trong các đơn vị này, nên nó là một hệ thức chỉ giữa các nhóm.

## Ba điều kiện

Mỗi điều kiện đều có thể không thỏa mãn, và khi đó số đếm sai.

- *Danh sách đầy đủ.* Một đại lượng bị thiếu là một cột bị thiếu. Định luật của một con lắc mà danh sách không có $g$ thì không có nhóm nào chứa $T$, như @sec:dan-limits đã thấy.
- *Định luật không phụ thuộc vào đơn vị.* Một quy tắc kinh nghiệm với một con số khớp theo foot chỉ đúng trong một bộ đơn vị. Nó không phải là một định luật loại này.
- *Hạng là hạng của ma trận.* Số đếm dùng $r$, không dùng số thứ nguyên cơ bản. Hai số này có thể khác nhau, như ví dụ sau cho thấy.

::: example ex:bpi-rank-two (Một ma trận có hạng 2)
Nước dâng lên đến độ cao $h$ trong một ống thủy tinh hẹp có bán kính $r_\text{t}$ (@fig:bpi-capillary). Sức căng bề mặt $\gamma_\mathrm{s}$ kéo nước lên, và trọng lượng trên một đơn vị thể tích $w = \rho g$ kéo nước xuống. Nước gặp thủy tinh theo góc tiếp xúc $\theta$. Hãy đếm các nhóm.

*Ma trận.* Với các đại lượng theo thứ tự $h$, $r_\text{t}$, $\gamma_\mathrm{s}$, $w$, $\theta$ và các hàng $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$:
$$ \mathbf{D} = \begin{pmatrix} 1 & 1 & 0 & -2 & 0 \\ 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & -2 & -2 & 0 \end{pmatrix} . $$
*Hạng.* Hàng của $\mathsf{T}$ bằng $-2$ nhân với hàng của $\mathsf{M}$, vì $\mathsf{M}$ và $\mathsf{T}$ chỉ xuất hiện dưới dạng $\mathsf{M}\mathsf{T}^{-2}$. Các hàng của $\mathsf{L}$ và $\mathsf{M}$ độc lập, nên $r = 2$.

*Số đếm.* $k = 5 - 2 = 3$, không phải $5 - 3 = 2$. Ba nhóm là $h/r_\text{t}$, $w r_\text{t}^{2}/\gamma_\mathrm{s}$ và $\theta$, nên $h/r_\text{t} = f(w r_\text{t}^{2}/\gamma_\mathrm{s}, \theta)$.

*Kiểm tra.* Nếu dùng $\rho$ và $g$ làm hai đại lượng thay cho $w$, thì $n = 6$ và hạng là 3, vì chỉ có $g$ mang $\mathsf{T}$ mà không mang $\mathsf{M}$. Số đếm lại là $6 - 3 = 3$.
:::

::: figure fig:bpi-capillary {fig=f1-05-capillary width=0.8}
Nước trong một ống thủy tinh hẹp, cho @ex:bpi-rank-two. Cột nước đứng ở độ cao $h$ so với mặt nước phẳng trong chậu. Ống có bán kính trong $r_\text{t}$, và nước gặp thủy tinh theo góc tiếp xúc $\theta$. Không theo tỉ lệ.
:::

Với một ống hẹp so với $\sqrt{\gamma_\mathrm{s}/w}$, lí thuyết đầy đủ cho định luật Jurin, $h/r_\text{t} = 2\cos\theta/(w r_\text{t}^{2}/\gamma_\mathrm{s})$. Nó có dạng của ví dụ. Với nước trong thủy tinh sạch, $\theta$ gần bằng không, và một ống có bán kính 0,5 mm cho $h = \qty{29.8}{mm}$.

## Năm bài toán

Bảng cho số đếm của các bài toán trong chương này và trong Chương 4.

| Bài toán | Các đại lượng | $n$ | $r$ | $k$ |
| --- | --- | --- | --- | --- |
| Con lắc | $T$, $L$, $m$, $g$, $\theta_0$ | 5 | 3 | 2 |
| Một quỹ đạo | $T$, $a$, $G$, $M$ | 4 | 3 | 1 |
| Lực cản lên một quả cầu | $F$, $\rho$, $v$, $D$, $\eta$ | 5 | 3 | 2 |
| Nước trong một ống | $h$, $r_\text{t}$, $\gamma_\mathrm{s}$, $w$, $\theta$ | 5 | 2 | 3 |
| Sóng nổ | $R$, $t$, $E$, $\rho_0$, $\gamma$ | 5 | 3 | 2 |

Khi $k = 1$, nhóm duy nhất phải là một hằng số, và định luật là một tích các lũy thừa với một số tự do. Đó là trường hợp của phương pháp Rayleigh trong Chương 4. Khi $k \ge 2$, còn lại một hàm tự do, và một phép đo hoặc một lí thuyết phải tìm ra nó.

::: check chk:bpi-theorem
1. Một bài toán có 7 đại lượng và một ma trận có hạng 3. Nó có bao nhiêu nhóm?
2. Thêm khối lượng $m$ của hành tinh vào danh sách của một quỹ đạo. Tìm $n$, $r$ và $k$, và cho nhóm mới.
3. Vì sao một đại lượng có cột toàn số không luôn cho một nhóm riêng của nó?
:::
