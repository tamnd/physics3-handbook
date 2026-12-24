---
title: Các mode đa thức
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/05-stl-polynomials.md
source_hash: "fe787673"
translator: agent
reviewed_by: ""
---

Các hàm sin của Chương 7 và chuỗi của sợi xích không phải là những mode duy nhất mà vật lí gặp đi gặp lại. Ba họ đa thức quay lại trong thế gần một mặt cầu, trong dao động tử lượng tử và trong nguyên tử hiđrô. Mỗi họ là tập các mode của một bài toán Sturm-Liouville, nên mỗi họ trực giao với hàm trọng riêng của nó. Phần này cho thấy vì sao các mode ra đa thức, và vì sao chỉ riêng hàm trọng đã quyết định chúng.

## Bài toán Legendre

Lấy @eq:stl-form trên $-1 < x < 1$ với $p = 1 - x^2$, $q = 0$ và $w = 1$:
$$ \bigl((1 - x^2)\,X'\bigr)' + \lambda X = 0 . $$ {#eq:stl-legendre}
Chương 9 gặp phương trình này khi tách biến phương trình Laplace trong toạ độ cầu, với $x = \cos\theta$. Hai đầu $x = \pm 1$ là hai cực của mặt cầu, và tại đó $p = 0$. Vậy hai đầu giống đầu dưới của sợi xích trong @sec:stl-form. Biểu thức trong ngoặc của @eq:stl-green triệt tiêu tại đó với mọi cặp nghiệm hữu hạn, và không cần thêm điều kiện nào. Phần lớn nghiệm của @eq:stl-legendre tăng không giới hạn tại một cực, và đòi hỏi hữu hạn loại chúng đi.

Vì sao một mode lại là đa thức? Cho toán tử tác dụng lên luỹ thừa $x^n$:
$$ \bigl((1 - x^2)\,n x^{n-1}\bigr)' = n(n - 1)\,x^{n-2} - n(n + 1)\,x^n . $$
Toán tử biến một đa thức bậc $n$ thành một đa thức bậc $n$ khác, và nhân hệ số bậc cao nhất với $-n(n + 1)$. Vậy với mỗi $n$ có đúng một đa thức bậc $n$ mà toán tử chỉ co giãn, với giá trị riêng
$$ \lambda_n = n(n + 1) = 0,\ 2,\ 6,\ 12,\ \dots $$ {#eq:stl-legendre-eigen}
Đó là các đa thức Legendre $P_n$, chuẩn hoá sao cho $P_n(1) = 1$:
$$ P_0 = 1 , \quad P_1 = x , \quad P_2 = \tfrac{1}{2}\bigl(3x^2 - 1\bigr) , \quad P_3 = \tfrac{1}{2}\bigl(5x^3 - 3x\bigr) , \quad P_4 = \tfrac{1}{8}\bigl(35x^4 - 30x^2 + 3\bigr) . $$
Thử lại bằng cách thay $P_2$ vào @eq:stl-legendre. Số hạng đầu cho $\bigl((1 - x^2)\,3x\bigr)' = 3 - 9x^2$, còn $6P_2 = 9x^2 - 3$, nên tổng bằng không.

Mọi điều của @sec:stl-eigen vẫn đúng. Các giá trị riêng là thực, và hai $P_n$ khác nhau trực giao với hàm trọng $1$. Chẳng hạn $\int_{-1}^{1} P_2\,\mathrm{d}x = \tfrac{1}{2}(2 - 2) = 0$, chính là tích phân chồng của $P_2$ với $P_0$. Chuẩn là $N_n = \int_{-1}^{1} P_n^2\,\mathrm{d}x = 2/(2n + 1)$. Vì phép đếm bắt đầu từ $n = 0$, đa thức $P_n$ là mode $n + 1$, và nó có $n$ không điểm bên trong, đúng như phép đếm không điểm (@fig:stl-polynomials). Các không điểm của $P_3$ nằm xen giữa các không điểm của $P_4$.

::: figure fig:stl-polynomials {fig=f4-08-polynomials width=1}
Hai họ mode đa thức. (a) Các đa thức Legendre từ $P_1$ tới $P_4$ trên $-1 \le x \le 1$, với $P_2$ (màu nhấn) và các không điểm là các chấm. Mỗi $P_n$ có $n$ không điểm, và các không điểm của $P_3$ (nét đứt) nằm xen giữa các không điểm của $P_4$. (b) Các trạng thái $H_n(x)\,e^{-x^2/2}$ của dao động tử lượng tử với $n = 0$ tới $3$, mỗi trạng thái vẽ trên mức $\lambda_n + 1 = 1$, $3$, $5$ và $7$ của nó, bên trong giếng $x^2$ (nét mảnh). Mỗi trạng thái có $n$ không điểm và tắt dần ra ngoài thành giếng.
:::

## Hermite và Laguerre

Đổi hàm trọng và khoảng, và các họ khác xuất hiện. Trên cả trục số lấy $p = w = e^{-x^2}$:
$$ \bigl(e^{-x^2} X'\bigr)' + \lambda\,e^{-x^2} X = 0 , \qquad \text{hay} \qquad X'' - 2x\,X' + \lambda X = 0 . $$ {#eq:stl-hermite}
Toán tử tác dụng lên $x^n$ cho $-2n\,x^n$ cộng các luỹ thừa thấp hơn, nên các giá trị riêng là $\lambda_n = 2n$. Các mode là các đa thức Hermite $H_0 = 1$, $H_1 = 2x$, $H_2 = 4x^2 - 2$ và $H_3 = 8x^3 - 12x$. Tích phân chồng của chúng mang hàm trọng: $\int_{-\infty}^{\infty} (4x^2 - 2)\,e^{-x^2}\,\mathrm{d}x = 4 \cdot \tfrac{1}{2}\sqrt{\pi} - 2\sqrt{\pi} = 0$.

Ở đây điều kiện biên nằm ở vô cực. Phần lớn nghiệm của @eq:stl-hermite tăng như $e^{x^2}$. Chỉ các đa thức tăng đủ chậm để $X\,e^{-x^2/2}$ tắt dần khi $|x|$ lớn. Trong Q2 đây là dao động tử lượng tử. Các trạng thái của nó là $H_n(x)\,e^{-x^2/2}$, với $x$ đo theo đơn vị $\sqrt{\hbar/(m\omega)}$, và các mức năng lượng là $(n + \tfrac{1}{2})\hbar\omega$. Hàm trọng $e^{-x^2}$ là tích của hai đuôi Gauss, nên tính trực giao có trọng số chính là sự trực giao của hai trạng thái. Điều kiện ở vô cực chọn ra $\lambda = 2n$, như cái móc đã chọn ra các giá trị riêng của sợi xích. Vì thế năng lượng đi theo từng bậc.

Trên $0 < x < \infty$ lấy $p = x\,e^{-x}$ và $w = e^{-x}$. Phương trình trở thành $xX'' + (1 - x)X' + \lambda X = 0$, với $\lambda_n = n$. Các mode là các đa thức Laguerre $L_0 = 1$, $L_1 = 1 - x$ và $L_2 = \tfrac{1}{2}(x^2 - 4x + 2)$. Chúng trực giao với hàm trọng $e^{-x}$: $\int_0^\infty (1 - x)\,e^{-x}\,\mathrm{d}x = 1 - 1 = 0$. Ở đây $p = x\,e^{-x}$ triệt tiêu tại $x = 0$, như $p = x$ ở đầu dưới sợi xích. Q2 gặp họ hàng của chúng trong các trạng thái xuyên tâm của nguyên tử hiđrô.

| Họ | Khoảng | $p$ | $w$ | $\lambda_n$ | Ở đâu |
| --- | --- | --- | --- | --- | --- |
| Legendre $P_n$ | $-1 < x < 1$ | $1 - x^2$ | $1$ | $n(n + 1)$ | mặt cầu, Chương 9 |
| Hermite $H_n$ | $-\infty < x < \infty$ | $e^{-x^2}$ | $e^{-x^2}$ | $2n$ | dao động tử, Q2 |
| Laguerre $L_n$ | $0 < x < \infty$ | $x\,e^{-x}$ | $e^{-x}$ | $n$ | nguyên tử hiđrô, Q2 |

## Hàm trọng quyết định họ đa thức

Ba họ này có chung điều gì? Trong cả ba bài toán, toán tử giữ nguyên bậc của đa thức. Vậy mode bậc $n$ trực giao với mọi đa thức bậc thấp hơn, vì các đa thức ấy là tổng của các mode trước. Điều đó cho cách thứ hai để dựng cả họ mà không cần phương trình nào. Bắt đầu từ $1$, $x$, $x^2$, $x^3$, và từ mỗi luỹ thừa bỏ đi tích phân chồng với các đa thức đã dựng, dùng hàm trọng. Đa thức trực giao và cách dựng này có trong math3:N23.

::: example ex:stl-gram (Đa thức Hermite từ hàm trọng)
Làm cho $x^2$ trực giao với $1$ theo hàm trọng $e^{-x^2}$ trên cả trục số, rồi so với $H_2$.

*Ước lượng.* Đáp số phải là $x^2 - c$ với một số $c$ nhỏ hơn $1$, vì hàm trọng dồn phần lớn khối lượng vào vùng $|x| < 1$.

*Lời giải.* Trừ khỏi $x^2$ phần của nó theo $1$:
$$ x^2 - \frac{\int x^2 e^{-x^2}\,\mathrm{d}x}{\int e^{-x^2}\,\mathrm{d}x} = x^2 - \frac{\sqrt{\pi}/2}{\sqrt{\pi}} = x^2 - \frac{1}{2} . $$
Đây là $H_2/4$. Tích phân chồng với $x$ đã bằng không sẵn, vì $x^3 e^{-x^2}$ là hàm lẻ.

*Kiểm tra.* Với hàm trọng $1$ trên $-1 < x < 1$, cùng bước ấy cho $x^2 - (2/3)/2 = x^2 - 1/3$, tức là $\tfrac{2}{3}P_2$. Chỉ có hàm trọng thay đổi, và nó dời hằng số từ $1/3$ sang $1/2$. Hàm trọng rộng hơn vươn tới các giá trị $x^2$ lớn hơn, nên phải trừ đi nhiều hơn.
:::

@fig:stl-gram cho thấy bước ấy làm gì. Một đa thức trực giao với $1$ có diện tích có trọng số phía trên trục bằng phía dưới trục. Hàm trọng quyết định mỗi phần của trục số được tính nặng nhẹ ra sao.

::: figure fig:stl-gram {fig=f4-08-gram width=1}
Bước của @ex:stl-gram, làm cho $x^2$ trực giao với $1$. (a) Với hàm trọng $1$ trên $-1 \le x \le 1$: $x^2 - 1/3$ (màu nhấn), có các diện tích tô trên và dưới trục bằng nhau. (b) Với hàm trọng $e^{-x^2}$ (nét đứt): $(x^2 - 1/2)\,e^{-x^2}$ (màu nhấn), có các diện tích tô lại triệt tiêu nhau.
:::

::: check chk:stl-polynomials
1. Giá trị riêng $\lambda$ của $P_3$ trong @eq:stl-legendre là bao nhiêu? $P_3$ có bao nhiêu không điểm bên trong $-1 < x < 1$?
2. Chứng tỏ $H_1$ và $H_3$ trực giao theo hàm trọng $e^{-x^2}$. Có thể dùng $\int x^2 e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}/2$ và $\int x^4 e^{-x^2}\,\mathrm{d}x = 3\sqrt{\pi}/4$.
3. Vì sao bài toán Legendre không cần điều kiện nào tại $x = \pm 1$ ngoài tính hữu hạn?
:::
