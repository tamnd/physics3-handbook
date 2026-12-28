---
title: Ý nghĩa của hàm sóng
source: content/Q1-modern-physics/13-schrodinger-equation/02-sch-born.md
source_hash: "e3d38fd0"
translator: agent
reviewed_by: ""
---

Lúc đầu Schrödinger coi $|\Psi|^2$ là mật độ điện tích của electron, trải ra trong không gian như một đám mây. Cách hiểu ấy không đứng vững với một electron riêng lẻ, vì electron bao giờ cũng tới nguyên vẹn tại một chỗ. Vài tháng sau, Max Born đưa ra cách hiểu còn được dùng đến ngày nay [@born1926]. Mục này phát biểu cách hiểu ấy cho $\Psi(x, t)$ và rút ra ba hệ quả.

## Quy tắc Born cho hàm sóng

Chương 11 thấy rằng các electron tới từng hạt một, ở những chỗ ngẫu nhiên, và hình ảnh của nhiều lần tới tuân theo $|\psi|^2$ (@law:dbw-born-rule). Với một hạt trên một đường thẳng, quy tắc có dạng
$$
\mathrm{d}P = |\Psi(x, t)|^2\,\mathrm{d}x,
$$ {#eq:sch-born}
là xác suất tìm thấy hạt giữa $x$ và $x + \mathrm{d}x$ ở thời điểm $t$. Bình phương $|\Psi|^2 = \Psi^*\Psi$ dùng số phức liên hợp $\Psi^*$, nên nó là số thực và không bao giờ âm. Trong một chiều, $|\Psi|^2$ là xác suất trên một đơn vị độ dài, và $\Psi$ có đơn vị $\mathrm{m^{-1/2}}$.

Xác suất là một phát biểu về nhiều hạt được chuẩn bị ở cùng một trạng thái, hay về nhiều lần lặp lại với một hạt. Một phép đo cho một vị trí. Hàm sóng tiên đoán các vị trí của nhiều phép đo phân bố ra sao.

## Điều kiện chuẩn hoá

Hạt nằm ở đâu đó trên đường thẳng, nên xác suất trên cả đường thẳng cộng lại bằng 1:
$$
\int_{-\infty}^{\infty}|\Psi(x, t)|^2\,\mathrm{d}x = 1.
$$ {#eq:sch-norm}
Điều kiện này là **điều kiện chuẩn hoá** của hàm sóng. Phương trình Schrödinger không cố định độ lớn của $\Psi$. Nó tuyến tính, nên $N\Psi$ là nghiệm mỗi khi $\Psi$ là nghiệm, với mọi hằng số $N$. Ta chọn $N$ sao cho @eq:sch-norm được thoả mãn. Một thừa số $e^{i\alpha}$ có độ lớn 1 không làm thay đổi xác suất nào, nên có thể lấy $N$ là số thực dương.

Một hàm sóng đã chuẩn hoá ở một thời điểm thì vẫn chuẩn hoá về sau. Phương trình Schrödinger giữ tích phân của @eq:sch-norm không đổi trong khi $\Psi$ chuyển động và nhoè ra, miễn là $U$ là số thực. Q2 chứng tỏ điều này từ dòng xác suất (@sec:wfn-current). Hạt không bao giờ mất đi và không bao giờ sinh ra.

Không phải nghiệm nào cũng chuẩn hoá được. Một sóng phẳng có $|\Psi|^2 = |A|^2$ ở mọi nơi, và tích phân trên cả đường thẳng là vô hạn. Nó không mô tả một hạt riêng lẻ nào. Nó đại diện cho phần giữa của một bó sóng dài, như trong Chương 12, và được dùng theo nghĩa ấy. Một hàm lớn lên không giới hạn khi $|x|$ lớn cũng không chuẩn hoá được. Điều kiện này chọn ra các năng lượng của một hạt bị giữ trong Mục 3.

## Xác suất trong một khoảng

Cộng @eq:sch-born trên một khoảng. Xác suất tìm thấy hạt giữa $a$ và $b$ là
$$
P(a < x < b) = \int_a^b|\Psi(x, t)|^2\,\mathrm{d}x,
$$ {#eq:sch-interval}
tức là diện tích dưới đường cong $|\Psi|^2$ giữa $a$ và $b$, @fig:sch-born. Khi khoảng hẹp, rộng $\delta x$, và $|\Psi|^2$ hầu như không đổi trên nó, diện tích bằng $|\Psi|^2\,\delta x$.

::: figure fig:sch-born {fig=q1-13-born width=0.8}
Mật độ $|\Psi|^2$ của trạng thái trong @ex:sch-parabola, $\Psi = \sqrt{30/L^5}\,x(L - x)$ giữa hai bức tường tại $x = 0$ và $x = L$. Diện tích tô màu là xác suất $0{,}104$ tìm thấy hạt trong phần tư bên trái. Vị trí trung bình $\langle x\rangle = L/2$ vẽ bằng nét đứt.
:::

## Vị trí trung bình

Đo vị trí trên nhiều hạt ở cùng một trạng thái. Trung bình của các kết quả là
$$
\langle x\rangle = \int_{-\infty}^{\infty}x\,|\Psi(x, t)|^2\,\mathrm{d}x,
$$ {#eq:sch-mean}
tức là trung bình có trọng số của thống kê, với trọng số $|\Psi|^2$ (math3:P1, Chương 6). Chương 12 đã dùng cùng trung bình ấy cho một bó sóng ở một thời điểm, cùng với độ trải $\Delta x$ quanh nó (@eq:wpk-width-x). Ở đây $\Psi$ có thể thay đổi theo thời gian, và $\langle x\rangle$ thay đổi theo.

Giá trị trung bình không nhất thiết là một chỗ hay gặp hạt. Nếu $|\Psi|^2$ có hai bướu, mỗi bướu một bên của $x = 0$, thì trung bình có thể nằm giữa chúng, nơi hiếm khi tìm thấy hạt. Giá trị trung bình cho biết các kết quả cân bằng nhau ở đâu, chứ không cho biết một kết quả riêng lẻ rơi vào đâu.

::: example ex:sch-parabola (Một parabol giữa hai bức tường)
Một hạt giữa hai bức tường tại $x = 0$ và $x = L$, ở một thời điểm, có hàm sóng $\Psi = N\,x(L - x)$, và $\Psi = 0$ ở bên ngoài. Tìm $N$, xác suất tìm thấy hạt trong phần tư bên trái, và vị trí trung bình.

Điều kiện chuẩn hoá @eq:sch-norm đòi hỏi $N^2\int_0^Lx^2(L - x)^2\,\mathrm{d}x = 1$. Với $x = Lu$, tích phân bằng $L^5\int_0^1(u^2 - 2u^3 + u^4)\,\mathrm{d}u = L^5(1/3 - 1/2 + 1/5) = L^5/30$. Vậy $N = \sqrt{30/L^5}$.

Theo @eq:sch-interval, xác suất của phần tư bên trái là
$$
P = 30\int_0^{1/4}(u^2 - 2u^3 + u^4)\,\mathrm{d}u = 30\left(\frac{1}{192} - \frac{1}{512} + \frac{1}{5120}\right) = \frac{53}{512} = 0.104.
$$
Một hạt trải đều trong hộp sẽ được tìm thấy ở đó với xác suất $0{,}25$. Trạng thái này giữ hạt xa các bức tường. Mật độ đối xứng qua $L/2$, nên vị trí trung bình là $\langle x\rangle = L/2$.
:::

::: check chk:sch-born
1. Một hàm sóng $\Psi$ được nhân với $e^{i\pi/3}$. Những xác suất nào thay đổi?
2. Một $\Psi$ đã chuẩn hoá được nhân với 2. Khi đó $\int|\Psi|^2\,\mathrm{d}x$ bằng bao nhiêu?
3. Xác suất tìm thấy hạt của @ex:sch-parabola trong phần tư bên phải của hộp là bao nhiêu?
:::
