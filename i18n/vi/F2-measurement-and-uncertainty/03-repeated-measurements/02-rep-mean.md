---
title: Giá trị trung bình
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/02-rep-mean.md
source_hash: "ad7ff2c6"
translator: agent
reviewed_by: ""
---

Bạn có $n$ số đọc $q_1, q_2, \ldots, q_n$ của một đại lượng, lấy trong điều kiện lặp lại. Bạn nên báo cáo giá trị đơn lẻ nào? GUM lấy trung bình cộng [@jcgm2008gum]:
$$ \bar{q} = \frac{1}{n} \sum_{k=1}^{n} q_k . $$ {#eq:rep-mean}
Với mười lần bấm giờ đầu tiên của @fig:rep-opening, 1,76, 1,74, 1,75, 1,81, 1,59, 1,88, 1,78, 1,86, 1,77 và 1,80 s, tổng là 17,74 s và giá trị trung bình là $\bar{q} = 1{,}774$ s.

Giá trị trung bình có một tính chất mà các mục sau dùng đi dùng lại. Các độ lệch $q_k - \bar{q}$ có tổng bằng không, vì $\sum_k (q_k - \bar{q}) = \sum_k q_k - n\bar{q} = 0$. Giá trị trung bình là điểm cân bằng của biểu đồ chấm.

## Giá trị trung bình làm tổng bình phương nhỏ nhất

Tại sao lại là giá trị trung bình mà không phải một tâm nào khác? Một câu trả lời: giá trị trung bình là giá trị $c$ làm cho tổng bình phương các độ lệch
$$ S(c) = \sum_{k=1}^{n} (q_k - c)^2 $$
nhỏ nhất. Để thấy điều đó, cho đạo hàm bằng không:
$$ \frac{\mathrm{d}S}{\mathrm{d}c} = -2 \sum_{k=1}^{n} (q_k - c) = -2 \left( \sum_{k=1}^{n} q_k - n c \right) = 0 , $$
nên $c = \bar{q}$. Đạo hàm cấp hai là $2n > 0$, nên đây là một cực tiểu. Một chút đại số cho cả đường cong:
$$ S(c) = S(\bar{q}) + n (c - \bar{q})^2 . $$ {#eq:rep-squares}
Để kiểm tra, viết $q_k - c = (q_k - \bar{q}) + (\bar{q} - c)$ rồi bình phương. Số hạng chéo là $2(\bar{q} - c)\sum_k (q_k - \bar{q})$, bằng không vì các độ lệch có tổng bằng không.

@eq:rep-squares nói rằng $S$ là một parabol theo $c$ với điểm thấp nhất tại giá trị trung bình, và nó tăng thêm $n$ lần bình phương khoảng cách đến giá trị trung bình (@fig:rep-squares). Giá trị trung bình là ước lượng bình phương tối thiểu của một hằng số, trường hợp đầu tiên của phương pháp mà Chương 9 dùng để khớp một đường thẳng.

::: figure fig:rep-squares {fig=f2-03-squares width=1 interactive=least-squares-mean}
Tổng bình phương các độ lệch cho năm lần bấm giờ mô phỏng. (a) Năm lần bấm giờ trên một đường thẳng, một giá trị thử $c$ là một đường thẳng đứng. Bình phương độ lệch của mỗi lần bấm được vẽ thành một hình vuông có cạnh bằng khoảng cách của nó đến $c$. (b) Tổng $S(c)$ theo $c$: một parabol có điểm thấp nhất tại giá trị trung bình $\bar{q}$, nơi các hình vuông của hình (a) có tổng diện tích nhỏ nhất.
:::

Điều này đúng với mọi danh sách số. Có một lí do mạnh hơn khi các số đọc có sai số độc lập với cùng một tâm và cùng một phương sai. Khi đó, trong mọi trung bình có các trọng số cộng lại bằng 1, giá trị trung bình có phương sai nhỏ nhất (@exr:rep-weights).

## Trung vị

Trung vị là một tâm khác: xếp các số đọc theo thứ tự và lấy số ở giữa, hoặc trung bình của hai số ở giữa khi $n$ chẵn. Với mười lần bấm giờ ở trên, sau khi xếp, hai số ở giữa là 1,77 s và 1,78 s, và trung vị là 1,775 s, gần với giá trị trung bình.

Bây giờ giả sử bạn lỡ một lần dừng, và lần bấm 1,59 s trở thành 2,59 s. Giá trị trung bình dịch đi $(2{,}59 - 1{,}59)/10 = 0{,}10$ s, đến 1,874 s. Trung vị chỉ dịch đến 1,79 s (@fig:rep-median). Một số đọc hỏng có thể kéo giá trị trung bình đi xa bao nhiêu cũng được, nhưng chỉ kéo trung vị đi một bậc trong thứ tự.

::: figure fig:rep-median {fig=f2-03-median width=1}
Giá trị trung bình và trung vị của mười lần bấm giờ mô phỏng một dao động. (a) Mười lần bấm giờ dưới dạng một biểu đồ chấm, với giá trị trung bình 1,774 s và trung vị 1,775 s được đánh dấu. (b) Cùng các lần bấm đó với 1,59 s thay bằng 2,59 s, như khi lỡ một lần dừng: giá trị trung bình dịch đến 1,874 s, trung vị đến 1,79 s.
:::

Vậy tại sao không luôn dùng trung vị? Khi các số đọc không có số hỏng, trung vị tản nhiều hơn giá trị trung bình từ tập số đọc này sang tập khác. Với các sai số theo phân bố chuẩn và $n$ lớn, phương sai của nó lớn hơn $\pi/2 \approx 1{,}57$ lần. GUM dùng giá trị trung bình. Hãy dùng trung vị để kiểm tra. Nếu hai giá trị chênh nhau nhiều hơn độ bất định của giá trị trung bình, hãy tìm một số đọc hỏng. Rồi tìm nguyên nhân của nó trước khi bạn thay đổi bất cứ điều gì (@sec:rep-misconceptions).
