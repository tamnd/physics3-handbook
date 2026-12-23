---
title: Phân bố Gauss
source: content/F2-measurement-and-uncertainty/04-distributions/02-dis-gaussian.md
source_hash: "f83ef62b"
translator: agent
reviewed_by: ""
---

Hình chuông của @fig:dis-opening có một công thức. Phân bố Gauss, hay phân bố chuẩn, với giá trị trung bình $\mu$ và độ lệch chuẩn $\sigma$ có mật độ
$$ f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left[ -\frac{(x - \mu)^2}{2\sigma^2} \right] . $$ {#eq:dis-gaussian}
Hai con số xác định nó. Giá trị trung bình $\mu$ đặt vị trí đỉnh, và $\sigma$ đặt độ rộng. Đường cong đổi từ lõm sang lồi tại $\mu \pm \sigma$, và độ rộng toàn phần của nó tại nửa chiều cao đỉnh là $2\sqrt{2\ln 2}\,\sigma = 2{,}355\sigma$. Chiều cao đỉnh $1/(\sigma\sqrt{2\pi})$ giảm khi độ rộng tăng, để diện tích luôn bằng 1. Với biến $z = (x - \mu)/\sigma$, mọi phân bố Gauss trở thành phân bố chuẩn tắc, có giá trị trung bình 0 và độ lệch chuẩn 1.

## Ba con số cần nhớ

Các diện tích trong phạm vi $\pm\sigma$, $\pm 2\sigma$ và $\pm 3\sigma$ quanh giá trị trung bình là
$$ P(|z| < 1) = 0.683 , \qquad P(|z| < 2) = 0.954 , \qquad P(|z| < 3) = 0.997 , $$ {#eq:dis-gaussian-fractions}
tính từ hàm sai số, $P(|z| < k) = \operatorname{erf}(k/\sqrt{2})$. @fig:dis-gaussian-bands tô màu chúng. Chúng chỉ đúng với một phân bố Gauss. Với các hình dạng khác, các tỉ lệ khác đi, như @sec:dis-uniform cho thấy với hình chữ nhật. Khoảng $\pm 1{,}960\sigma$ chứa 95,0 phần trăm, một con số sẽ trở lại cùng với các khoảng phủ trong Chương 13.

::: figure fig:dis-gaussian-bands {fig=f2-04-gaussian-bands width=1 interactive=gaussian-bands}
Mật độ Gauss chuẩn tắc theo $z = (x - \mu)/\sigma$, tính từ @eq:dis-gaussian. (a) Các dải trong phạm vi $\pm 1$, $\pm 2$ và $\pm 3$ độ lệch chuẩn, tô từ đậm đến nhạt, với các diện tích 0,683, 0,954 và 0,997. (b) Các phân bố Gauss có cùng một giá trị trung bình và ba độ lệch chuẩn, $\sigma$, $2\sigma$ và $\sigma/2$: đường cong càng rộng thì đỉnh càng thấp.
:::

Các số đọc mô phỏng của điện thoại tuân theo các tỉ lệ này. Trong 10 000 số đọc, 68,2 phần trăm nằm trong phạm vi $\pm s$ quanh giá trị trung bình của chúng và 95,6 phần trăm trong phạm vi $\pm 2s$. Có 32 số đọc nằm ngoài $\pm 3s$, nơi phân bố Gauss chờ đợi 27, với độ tản khoảng $\sqrt{27} = 5$ (@sec:dis-poisson).

## Các đuôi

Xa giá trị trung bình, phân bố Gauss giảm rất nhanh. Ngoài $\pm 3\sigma$ có 0,27 phần trăm số đọc, một trên 370. Ngoài $\pm 4\sigma$ có $6{,}3 \times 10^{-5}$, một trên 16 000. Ngoài $\pm 5\sigma$ có $5{,}7 \times 10^{-7}$, một trên 1,7 triệu. Một đồ thị tuyến tính không cho thấy gì ở vùng đó, nên @fig:dis-tails dùng một trục logarit. Trên trục đó, phân bố Gauss là một parabol lao xuống, còn các hình dạng khác thì không: hình chữ nhật dừng hẳn, và một hình dạng có đuôi nặng giảm chậm.

::: figure fig:dis-tails {fig=f2-04-tails width=0.8}
Xác suất để một số đọc cách giá trị trung bình hơn $k$ độ lệch chuẩn, trên một trục logarit, theo $k$ từ 0 đến 5, tính từ công thức cho ba phân bố có cùng một độ lệch chuẩn. Phân bố Gauss: giảm từ 0,32 tại $k = 1$ đến $5{,}7 \times 10^{-7}$ tại $k = 5$. Phân bố chữ nhật: bằng không khi vượt quá $k = \sqrt{3}$. Một phân bố $t$ Student với ba bậc tự do, co giãn về cùng độ lệch chuẩn: nó chỉ giảm đến 0,014 tại $k = 3$ và 0,0032 tại $k = 5$.
:::

Tốc độ giảm đó là một khẳng định mạnh về các sai số, và các sai số thật thường phá vỡ nó. Một lần trượt ngón tay cái, một cánh cửa đóng sầm trong lúc đọc, hay một chữ số gõ sai cho những số đọc nằm xa ở đuôi. Chúng xuất hiện thường hơn nhiều so với một trên 370. Phân bố Gauss là mô hình của nhiều sai số nhỏ ở @sec:dis-clt, không phải của các sơ suất. Trước khi dùng @eq:dis-gaussian-fractions cho các số đọc của bạn, hãy nhìn hình dạng của chúng.

::: example ex:dis-two-sigma (Hai mươi số đọc và hai độ lệch chuẩn)
Hai mươi số đọc độc lập có sai số theo phân bố Gauss với độ lệch chuẩn $\sigma$. Bạn chờ đợi bao nhiêu số đọc cách giá trị trung bình $\mu$ hơn $2\sigma$, và khả năng có ít nhất một số đọc xa như thế là bao nhiêu?

*Ước lượng.* Khoảng một trên hai mươi số đọc nằm ngoài $2\sigma$, nên khoảng một trong hai mươi số đọc.

*Giải.* Một số đọc nằm ngoài $2\sigma$ với xác suất $1 - 0{,}9545 = 0{,}0455$. Số kì vọng trong 20 số đọc là $20 \times 0{,}0455 = 0{,}91$. Cả hai mươi số đọc nằm trong $2\sigma$ với xác suất $0{,}9545^{20} = 0{,}394$, nên có ít nhất một số đọc nằm ngoài với xác suất $0{,}606$.

*Kiểm tra.* Trong hơn một nửa số trường hợp, một trong hai mươi số đọc tốt nằm ngoài $2\sigma$. Một số đọc như vậy không phải dấu hiệu của một sai lầm. Chương 3 đã giữ lại các số đọc ở xa không có nguyên nhân đã biết (@sec:rep-misconceptions).
:::

## Có phải phân bố Gauss? Đồ thị xác suất chuẩn

Một biểu đồ tần số của hai mươi số đọc quá lởm chởm để đánh giá một hình dạng. Một hình ảnh tốt hơn là đồ thị xác suất chuẩn. Xếp $n$ số đọc theo thứ tự, và vẽ số nhỏ thứ $k$ theo giá trị $z_k$ mà dưới nó một phân bố Gauss chuẩn tắc có xác suất $(k - \tfrac12)/n$. Nếu các số đọc theo phân bố Gauss, các điểm nằm gần một đường thẳng có hệ số góc $\sigma$ và giá trị $\mu$ tại $z = 0$. Nếu các đuôi ngắn, như với các số đọc được làm tròn, hai đầu uốn về phía giữa; nếu các đuôi nặng, chúng uốn ra xa. @fig:dis-normal-plot cho thấy cả hai trường hợp.

::: figure fig:dis-normal-plot {fig=f2-04-normal-plot width=1}
Các đồ thị xác suất chuẩn, mỗi đồ thị của 50 số đọc mô phỏng, vẽ số đọc theo phân vị Gauss $z_k$. (a) Các số đọc có sai số theo phân bố Gauss: các điểm nằm gần đường thẳng. (b) Các số đọc có sai số chữ nhật cùng độ lệch chuẩn: hai đầu uốn về phía giữa. (c) Các số đọc có sai số đuôi nặng, từ một phân bố $t$ Student với ba bậc tự do: hai đầu uốn ra xa đường thẳng.
:::

## Giá trị trung bình của ít số đọc

Các tỉ lệ của @eq:dis-gaussian-fractions dùng $\sigma$ thực. Trong thực hành bạn chỉ biết $s$, từ chính ít số đọc đó. Lấy $n$ số đọc độc lập có sai số theo phân bố Gauss với cùng một giá trị trung bình $\mu$ và cùng một $\sigma$, và lập
$$ t = \frac{\bar{q} - \mu}{s(\bar{q})} . $$ {#eq:dis-student-t}
Vì $s(\bar{q})$ tản từ tập số đọc này sang tập khác, $t$ tản nhiều hơn $z$. Nó tuân theo phân bố $t$ Student với $\nu = n - 1$ bậc tự do, có mật độ tỉ lệ với $(1 + t^2/\nu)^{-(\nu + 1)/2}$. Các đuôi của nó nặng hơn các đuôi của phân bố Gauss, và chúng co về phía phân bố Gauss khi $\nu$ tăng.

Vì vậy khoảng $\bar{q} \pm 2s(\bar{q})$ chứa $\mu$ ít thường xuyên hơn 95,4 phần trăm: với xác suất 0,884 cho năm số đọc, 0,923 cho mười và 0,940 cho hai mươi. Để có 95 phần trăm, mười số đọc cần $\pm 2{,}262\, s(\bar{q})$ và năm số đọc cần $\pm 2{,}776\, s(\bar{q})$. Mọi con số này đều dựa trên các điều kiện ở trên. Với các sai số không theo phân bố Gauss, định lí giới hạn trung tâm của @sec:dis-clt chỉ giúp được khi $n$ lớn. Chương 13 dùng phân bố $t$ để chọn các hệ số phủ.
