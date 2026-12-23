---
title: Khớp có trọng số
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/03-lsq-weighted.md
source_hash: "049f5754"
translator: agent
reviewed_by: ""
---

Sáu điểm của con lắc có độ bất định chênh nhau tới hai lần. Một điểm được biết tốt gấp đôi nên được tính gấp đôi, gấp bốn, hay ngang bằng? Chương 8 đã trả lời câu này cho một giá trị đơn lẻ, và câu trả lời ấy chuyển sang được cho một đường thẳng.

## Trọng số trong tổng

Cho mỗi điểm trọng số $w_i = 1/u^2(y_i)$, như trong trung bình có trọng số (@eq:cmb-weights), và làm cực tiểu tổng có trọng số của bình phương các phần dư,
$$ \chi^2(A, B) = \sum_{i=1}^{n} w_i (y_i - A - B x_i)^2 = \sum_{i=1}^{n} \left( \frac{y_i - A - B x_i}{u(y_i)} \right)^2 . $$ {#eq:lsq-chi2}
Giờ mỗi phần dư được đo bằng đơn vị độ bất định chuẩn của chính nó, nên một điểm có độ bất định bằng một nửa được tính gấp bốn. Đường thẳng làm cực tiểu @eq:lsq-chi2 là **phép khớp bình phương tối thiểu có trọng số**. Khi mọi $u(y_i)$ bằng nhau, các trọng số giản ước và phép khớp trở thành phép khớp của @sec:lsq-least-squares.

Với $W = \sum w_i$, các bước như trước cho hệ phương trình chuẩn có trọng số:
$$ A W + B \sum_i w_i x_i = \sum_i w_i y_i , \qquad A \sum_i w_i x_i + B \sum_i w_i x_i^2 = \sum_i w_i x_i y_i . $$ {#eq:lsq-normal-w}
Phương trình thứ nhất, chia cho $W$, nói rằng đường thẳng đi qua trọng tâm có trọng số,
$$ \bar{x}_\mathrm{w} = \frac{\sum w_i x_i}{W} , \qquad \bar{y}_\mathrm{w} = \frac{\sum w_i y_i}{W} . $$ {#eq:lsq-centroid-w}
Vậy $A = \bar{y}_\mathrm{w} - B \bar{x}_\mathrm{w}$, và phương trình thứ hai cho hệ số góc:
$$ B = \frac{\sum_i w_i (x_i - \bar{x}_\mathrm{w})(y_i - \bar{y}_\mathrm{w})}{S_{xx}} , \qquad S_{xx} = \sum_i w_i (x_i - \bar{x}_\mathrm{w})^2 . $$ {#eq:lsq-b-w}
$S_{xx}$ đo độ trải của các điểm dọc theo $x$, mỗi điểm tính theo trọng số của nó. Một đường nằm ngang, $B = 0$, có $A = \bar{y}_\mathrm{w}$: trung bình có trọng số của Chương 8 chính là phép khớp có trọng số của một hằng số.

## Một điểm kéo ít hơn

Trọng số quan trọng nhất khi một điểm kém hơn hẳn các điểm khác. Lấy năm chiều dài của lò xo, và giả sử bạn đọc chiều dài thứ tư bằng một cách kém hơn. Khi đó $u$ của nó là 6 mm, so với 1,5 mm của các điểm khác. Trọng số của nó giảm 16 lần, còn 1,5 phần trăm tổng trọng số, và phép khớp đi theo bốn điểm kia. Hệ số góc chuyển từ 0,487 sang 0,4895 m/kg (@fig:lsq-weighted).

::: figure fig:lsq-weighted {fig=f2-09-weighted width=0.8 interactive=lsq-weights}
Năm chiều dài mô phỏng của lò xo. Trục đứng cho chiều dài trừ đi đường tham chiếu $L_\mathrm{r} = \qty{0.250}{m} + (\qty{0.490}{m/kg})\,m$, tính bằng milimét. Điểm thứ tư mang thanh 6 mm, các điểm khác mang thanh 1,5 mm. Đường nét đứt là phép khớp với trọng số bằng nhau, có hệ số góc 0,487 m/kg. Đường liền là phép khớp có trọng số, có hệ số góc 0,4895 m/kg. Nó đi sát bốn điểm có thanh nhỏ và để điểm thứ tư nằm thấp hơn nó 2,6 mm. Trong hình động, một thanh trượt thay đổi độ bất định của điểm thứ tư, và đường có trọng số xoay theo.
:::

Một $u$ lớn không phải lí do để bỏ một điểm: điểm ấy vẫn vào phép khớp, chỉ có ít tiếng nói hơn. Một điểm nằm xa các điểm khác cũng không phải lí do để gán cho nó $u$ lớn. Trọng số phải đến từ hiểu biết của bạn về từng phép đo, và được cố định trước khi bạn thấy các phần dư.

## Các điều kiện

Phép khớp có trọng số cho đường tốt nhất, cùng các độ bất định của mục sau, với bốn điều kiện:

1. Các $x_i$ được biết tốt hơn các $y_i$ nhiều. Phép kiểm tra là $\lvert B \rvert\, u(x_i) \ll u(y_i)$: sai số của $x$, chuyển dọc theo đường thẳng, nhỏ so với sai số của $y$. @sec:lsq-residuals xét trường hợp điều này không đúng.
2. Sai số của các $y_i$ độc lập. Các điểm đọc bằng cùng một dụng cụ hiệu chuẩn sai thì chung một sai số, và khi đó phép khớp cần đến hiệp phương sai của chúng (Chương 7).
3. Các $u(y_i)$ đã biết. Đường thẳng chỉ phụ thuộc vào tỉ số giữa các trọng số, nhưng độ bất định của nó phụ thuộc vào độ lớn của chúng.
4. Định luật là một đường thẳng theo các biến đã chọn, điều mà chỉ các phần dư mới kiểm tra được.

Với các điều kiện này, phép khớp có trọng số có phương sai nhỏ nhất trong mọi ước lượng của $A$ và $B$ tuyến tính theo các $y_i$ và không chệch. Nếu sai số còn theo phân bố Gauss, nó cũng là đường có xác suất lớn nhất. Cả hai kết quả được chứng minh trong math3:P2, Chương 10.

::: example ex:lsq-pendulum-weighted (Phép khớp có trọng số của con lắc)
Khớp đường thẳng $T^2 = A + BL$ với sáu điểm mô phỏng của @sec:lsq-linear-laws, với trọng số $1/u^2(T^2)$. Tìm $g$ từ hệ số góc.

*Ước lượng.* Từ điểm đầu đến điểm cuối, $T^2$ tăng 4,83 s² trên 1,2 m, nên $B \approx 4{,}02$ s²/m và $g = 4\pi^2/B \approx 9{,}8$ m/s².

*Giải.* Các trọng số là $1/0{,}0051176^2 = \qty{38182}{s^{-4}}$ ở 0,300 m, giảm xuống $\qty{9414}{s^{-4}}$ ở 1,260 m. Tổng của chúng là $W = \qty{119749}{s^{-4}}$, và chiều dài ngắn nhất chiếm 31,9 phần trăm tổng trọng số. Trọng tâm có trọng số là $\bar{x}_\mathrm{w} = \qty{0.73665}{m}$ và $\bar{y}_\mathrm{w} = \qty{3.28991}{s^2}$, và $S_{xx} = \qty{19211.45}{m^2 s^{-4}}$. Theo @eq:lsq-b-w,
$$ B = \qty{4.02241}{s^2/m} , \qquad A = \bar{y}_\mathrm{w} - B \bar{x}_\mathrm{w} = \qty{0.3268}{s^2} . $$
Khi đó $g = 4\pi^2/B = 39{,}4784/4{,}02241 = \qty{9.8146}{m/s^2}$. @sec:lsq-parameter-uncertainty cho $u(B) = 1/\sqrt{S_{xx}} = \qty{0.0072147}{s^2/m}$, nên $u(g)/g = u(B)/B$ và $u(g) = 9{,}8146 \times 0{,}0072147/4{,}02241 = \qty{0.0176}{m/s^2}$.

*Kiểm tra.* Đường qua điểm đầu và điểm cuối có hệ số góc $(6{,}35695 - 1{,}53017)/1{,}2 = \qty{4.0223}{s^2/m}$, gần với phép khớp. Phép khớp với trọng số bằng nhau cho $B = \qty{4.01995}{s^2/m}$ và $g = \qty{9.8206}{m/s^2}$, chênh với giá trị có trọng số một phần ba $u(g)$.

*Ý nghĩa.* Các số đọc mô phỏng được tạo với $g = \qty{9.8100}{m/s^2}$, và phép khớp tìm ra $\qty{9.8146}{m/s^2}$ với $u = \qty{0.0176}{m/s^2}$, chênh 0,26 độ bất định chuẩn. Tung độ gốc khác không. Tỉ số $A/B$ là $0{,}3268/4{,}02241 = \qty{0.0812}{m}$, khoảng cách từ đỉnh túi đến khối tâm của điện thoại.
:::

@fig:lsq-pendulum-fit vẽ phép khớp cùng các phần dư.

::: figure fig:lsq-pendulum-fit {fig=f2-09-pendulum-fit width=1}
Phép khớp có trọng số của sáu điểm mô phỏng của con lắc. (a) $T^2$ theo $L$ với đường thẳng $T^2 = 0{,}32679 + 4{,}02241\,L$; các thanh độ bất định chuẩn nhỏ hơn các chấm. Trọng tâm có trọng số được đánh dấu bằng một dấu chữ thập tại 0,737 m. (b) Các phần dư tính theo đơn vị $u(T^2)$ của chúng, mỗi phần dư mang một thanh dài 1. Chúng nằm giữa $-0{,}7$ và $+1{,}0$ và đổi dấu bốn lần.
:::

::: check chk:lsq-weighted
1. Một điểm có $u = 2$ và một điểm khác có $u = 0{,}5$. Tỉ số trọng số của chúng là bao nhiêu?
2. Chứng minh rằng phép khớp với trọng số $w_i = 1/u^2$, tất cả bằng nhau, cho đường thẳng của @eq:lsq-ab.
3. Một điểm nằm xa đường thẳng của các điểm khác. Có đúng không khi tăng $u$ của nó cho đến khi phần dư nhỏ đi? Vì sao?
:::
