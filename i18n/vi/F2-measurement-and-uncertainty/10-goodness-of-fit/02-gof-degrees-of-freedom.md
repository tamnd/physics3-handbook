---
title: Bậc tự do
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/02-gof-degrees-of-freedom.md
source_hash: "af7df215"
translator: agent
reviewed_by: ""
---

Hai điểm luôn nằm trên một đường thẳng, nên phần dư của chúng bằng không dù độ tản là bao nhiêu, và điểm thứ ba là điểm đầu tiên có thể không khớp. Đây là ý tưởng về bậc tự do: một phép khớp dùng một số điểm cho các tham số của nó, và chỉ phần còn lại mới kiểm tra được nó.

## Cách đếm

Một phép khớp có $n_\mathrm{p}$ tham số tự do với $n$ điểm độc lập có
$$ \nu = n - n_\mathrm{p} $$ {#eq:gof-dof}
bậc tự do. Một đường thẳng có $n_\mathrm{p} = 2$, nên $\nu = n - 2$. Một trung bình có trọng số có một tham số và $\nu = n - 1$, như trong @sec:cmb-consistency. Một hàm bậc hai có ba tham số, và một đường thẳng buộc phải đi qua gốc tọa độ có một tham số.

Vì sao mỗi tham số tốn một bậc? Phép khớp dịch đường thẳng cho đến khi các phần dư thỏa hai điều kiện, $\sum_i w_i d_i = 0$ và $\sum_i w_i x_i d_i = 0$. Đây là các phương trình chuẩn của @sec:lsq-weighted, nên $n$ phần dư không tự do: hai trong số chúng được suy ra từ các phần dư còn lại. Phép khớp cũng làm $\chi^2$ nhỏ hơn tổng tính quanh đường thẳng thật. Tính trung bình, nó bớt đúng một đơn vị của $\chi^2$ cho mỗi tham số, vì thế giá trị trung bình là $n - n_\mathrm{p}$ chứ không phải $n$. Cũng vì lí do này mà @fig:gof-histograms dùng $n = \nu + 2$ điểm.

Nếu các điểm không độc lập thì sao? Khi đó cách đếm không còn đúng: hai mươi số đọc cùng chịu một sai số từ một lần hiệu chuẩn không phải là hai mươi điểm độc lập. Một tham số bạn đã cố định trước phép khớp, chẳng hạn tung độ gốc đặt bằng không, không tốn bậc nào.

## Khi bình phương rút gọn

Chia cho $\nu$ ta được một số gần 1 với mọi $\nu$, đó là **khi bình phương rút gọn** $\chi^2/\nu$. Nó là bình phương của tỉ số Birge trong Chương 8, $R_\mathrm{B}^2 = \chi^2/\nu$. Với con lắc, $\chi^2/\nu = 1{,}58/4 = 0{,}40$.

Độ tản của nó là phần mà người viết hay quên. Theo @eq:gof-mean-spread, độ lệch chuẩn của $\chi^2/\nu$ là $\sqrt{2\nu}/\nu = \sqrt{2/\nu}$. Với bốn bậc tự do, giá trị đó là 0,71, nên một khi bình phương rút gọn bằng 0,4 hay 1,7 là bình thường. @fig:gof-reduced-band cho thấy khoảng chứa 95 phần trăm các giá trị. Với $\nu = 4$, khoảng này đi từ 0,12 đến 2,79. Với $\nu = 10$, nó hẹp lại còn từ 0,32 đến 2,05, và với $\nu = 30$ còn từ 0,56 đến 1,57.

::: figure fig:gof-reduced-band {fig=f2-10-reduced-band width=0.9}
Khi bình phương rút gọn $\chi^2/\nu$ theo số bậc tự do $\nu$ từ 1 đến 50, cho một mô hình đúng với các độ bất định đúng. Dải tô màu chứa 95 phần trăm các giá trị, nằm giữa phân vị thứ 2,5 và phân vị thứ 97,5 của phân bố khi bình phương chia cho $\nu$. Đường liền là trung vị. Tại $\nu = 4$, dải đi từ 0,12 đến 2,79, tại $\nu = 10$ từ 0,32 đến 2,05, và tại $\nu = 30$ từ 0,56 đến 1,57. Một đường nét đứt đánh dấu giá trị 1. Một dấu chữ thập đánh dấu phép khớp con lắc tại $\nu = 4$, $\chi^2/\nu = 0{,}40$, nằm trong dải.
:::

Vậy khi bình phương rút gọn là một thang đo tiện lợi, nhưng tự nó không phải là một kết luận. Luôn nêu $\chi^2$ và $\nu$ cùng nhau, để người đọc có thể tìm xác suất của @sec:gof-reading.

::: check chk:gof-degrees-of-freedom
1. Một phép khớp hàm bậc hai với 15 điểm có bao nhiêu bậc tự do? Một đường thẳng buộc đi qua gốc tọa độ với 15 điểm thì sao?
2. Một phép khớp có $\chi^2/\nu = 1{,}4$ với $\nu = 4$. Điều đó có bất thường không? Với $\nu = 400$ thì sao?
3. Vì sao một đường thẳng qua hai điểm không còn bậc tự do nào?
:::
