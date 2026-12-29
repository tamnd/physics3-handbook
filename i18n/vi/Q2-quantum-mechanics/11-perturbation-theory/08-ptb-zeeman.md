---
title: Từ trường yếu và từ trường mạnh
source: content/Q2-quantum-mechanics/11-perturbation-theory/08-ptb-zeeman.md
source_hash: "3e880e80"
translator: agent
reviewed_by: ""
---

Ở Q1, từ trường tách một vạch làm ba (@eq:stg-zeeman-levels). Phần lớn các vạch không nghe theo. Hai vạch vàng của natri tách thành bốn và sáu phần, và hơn hai mươi lăm năm không ai biết vì sao. Bây giờ bạn có đủ mọi mảnh ghép: một quỹ đạo có một loại từ tính, một spin có loại từ tính khác, và tương tác giữa hai thứ. Trong một từ trường $B$ dọc theo $z$, số hạng nhỏ là
$$ \hat{H}' = \xi\,\frac{\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}}{\hbar^2} + \frac{\mu_\mathrm{B}B}{\hbar}\,\bigl(\hat{L}_z + 2\hat{S}_z\bigr) . $$ {#eq:ptb-zeeman}
Số 2 là thừa số g của spin. Năng lượng $\xi$ là độ mạnh của tương tác spin-quỹ đạo. Với 2p trong hiđrô, nó là $\qty{30.2}{\micro eV}$, bằng hai phần ba độ tách. Có hai trường hợp dễ, và một trường hợp ở giữa.

## Trường yếu

Nếu $\mu_\mathrm{B}B$ nhỏ hơn $\xi$ nhiều, tương tác spin-quỹ đạo được xét trước. Các trạng thái đúng có $j$ và $m_j$ rõ, và từ trường là một số hạng nhỏ thêm vào. Mỗi mức tách thành $2j + 1$ vạch cách đều nhau:
$$ \Delta E = g_j\,m_j\,\mu_\mathrm{B}B . $$ {#eq:ptb-weak}
Số $g_j$ lớn bao nhiêu? Với 2p, bạn tìm được nó mà không cần tích phân nào.

::: example ex:ptb-lande (Hai con số từ hai trạng thái dễ)
Hãy tìm $g_j$ cho $2\mathrm{p}_{3/2}$ và $2\mathrm{p}_{1/2}$.

*Trạng thái trên cùng.* Với $j = \frac32$, $m_j = \frac32$, cả hai mũi tên hướng lên, $m_l = 1$ và $m_s = \frac12$. Từ trường cho $(1 + 2 \times \frac12)\,\mu_\mathrm{B}B = 2\mu_\mathrm{B}B$. Số này phải bằng $\frac32g_{3/2}\,\mu_\mathrm{B}B$, nên $g_{3/2} = \frac43$.

*Các trạng thái có $m_j = \frac12$.* Có hai trạng thái như thế, mỗi $j$ một. Chúng là các hỗn hợp của $m_l = 1$ với spin xuống và $m_l = 0$ với spin lên. Từ trường cho hai trạng thái sau các độ dịch $0$ và $1$, tính bằng đơn vị $\mu_\mathrm{B}B$. Tổng các số trên đường chéo của một bảng số thì như nhau trong mọi cơ sở. Vậy $\frac12g_{3/2} + \frac12g_{1/2} = 0 + 1$, và $g_{1/2} = \frac23$.

*So sánh.* Với $2\mathrm{s}_{1/2}$, chỉ spin góp phần, và $g = 2$.
:::

Ba mức của $n = 2$ có ba con số khác nhau: $2$, $\frac43$ và $\frac23$. Vậy các vạch giữa hai mức không còn chồng khít lên nhau nữa. Vì thế hình vạch có nhiều hơn ba vạch. Người ta từng gọi nó là hiệu ứng Zeeman dị thường, và nó đã dẫn Uhlenbeck và Goudsmit đến spin [@uhlenbeck1926].

## Trường mạnh

Nếu $\mu_\mathrm{B}B$ lớn hơn $\xi$ nhiều, từ trường được xét trước. Nó tách hai mũi tên rời nhau ra, và mỗi mũi tên giữ thành phần dọc theo $z$ của riêng mình. Các trạng thái đúng có $m_l$ và $m_s$ rõ, và
$$ \Delta E = (m_l + 2m_s)\,\mu_\mathrm{B}B + \xi\,m_l\,m_s . $$ {#eq:ptb-strong}
Số hạng cuối là giá trị trung bình của tương tác spin-quỹ đạo, bây giờ là bên yếu hơn. Sáu trạng thái ở đây cho năm vạch, vì $m_l = 1$ với spin xuống và $m_l = -1$ với spin lên gần như gặp nhau.

## Ở giữa

Ở giữa, không số hạng nào nhỏ so với số hạng kia. Nhưng $\hat{J}_z$ giao hoán với cả hai, nên chỉ các trạng thái có cùng $m_j$ mới trộn được vào nhau. Bảng số sáu hàng chia ra thành các khối một hàng và hai hàng, và bạn giải được nó một cách chính xác. @fig:ptb-zeeman cho thấy kết quả.

::: figure fig:ptb-zeeman {fig=q2-11-zeeman width=1}
Sáu trạng thái của 2p trong hiđrô theo từ trường. Các đường đứt nét đỏ là phép gần đúng cho trường yếu ở bên trái và phép gần đúng cho trường mạnh ở bên phải. Đường đứt nét thẳng đứng đánh dấu trường $\qty{0.52}{T}$.
:::

Sự thay đổi xảy ra ở đâu? Cho $\mu_\mathrm{B}B = \xi$, và bạn được $B = \qty{0.52}{T}$. Đó là trường bên trong của mục trước. Điều này có lí: trường bên ngoài thắng khi nó mạnh hơn trường của dòng điện do proton tạo ra. Trong các nguyên tử nặng, trường bên trong mạnh hơn nhiều, vì electron lặn sâu đến gần một điện tích lớn. Với mức 3p của natri, nó khoảng $\qty{25}{T}$. Vậy trong mọi nam châm thông thường, natri ở trong trường yếu, còn hiđrô thì ở giữa.

::: check chk:ptb-zeeman
1. Trong trường yếu, $2\mathrm{p}_{3/2}$ tách thành bao nhiêu vạch? Ở $\qty{10}{mT}$, chúng cách nhau bao xa?
2. Trong trường mạnh, 2p có bao nhiêu năng lượng khác nhau, nếu bạn bỏ hẳn $\xi$?
3. Trong @fig:ptb-zeeman, có hai đường thẳng tắp từ đầu đến cuối. Chúng là những trạng thái nào, và vì sao?
:::
