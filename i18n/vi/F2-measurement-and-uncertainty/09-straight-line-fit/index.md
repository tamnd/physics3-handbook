---
title: Khớp một đường thẳng
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/index.md
source_hash: "77a843d4"
translator: agent
reviewed_by: ""
---

::: figure fig:lsq-opening {fig=f2-09-opening width=1}
Con lắc điện thoại ở sáu chiều dài, từ các số đọc mô phỏng. (a) Bình phương chu kì, $T^2$, theo chiều dài $L$ từ điểm treo đến đỉnh túi. Các thanh độ bất định chuẩn nhỏ hơn các chấm. Đường bình phương tối thiểu có trọng số chạy qua các điểm. Dải xám rộng bằng một độ bất định chuẩn của đường thẳng, vẽ đúng bề rộng thật, mảnh hơn cả nét đường thẳng. Đường thẳng cắt trục $L = 0$ ở phía trên số không. (b) Phần dư của sáu điểm, tính theo đơn vị độ bất định chuẩn của từng điểm. Chúng tản quanh số không, và không phần dư nào lớn hơn 1.
:::

Bạn treo điện thoại vào một sợi chỉ, cho nó dao động, rồi đổi chiều dài sáu lần trong khi điện thoại tự đo chu kì của mình. Đồ thị chu kì theo chiều dài thì cong, nhưng đồ thị bình phương chu kì lại là một đường thẳng (@fig:lsq-opening). Hệ số góc của nó là $4\pi^2/g$, nên đường thẳng ấy chứa một giá trị của $g$.

Nhưng đường thẳng nào? Sáu điểm có độ tản thì không bao giờ nằm trên cùng một đường. Đặt thước bằng mắt cho một hệ số góc, thước của bạn cùng lớp cho một hệ số góc khác. Mỗi điểm có độ bất định riêng, và những lần dao động dài nhất lại kém chắc chắn nhất. Đường thẳng cũng không đi qua gốc, vì điện thoại treo thấp hơn đầu sợi chỉ. Vậy có ba điều cần tìm: hệ số góc tốt nhất, ta biết nó chắc đến đâu, và nó nói gì về $g$.

Câu trả lời là phương pháp bình phương tối thiểu, chọn đường thẳng có tổng bình phương các phần dư nhỏ nhất. Chương 8 đã dùng chính quy tắc này cho một giá trị đơn lẻ, vì trung bình có trọng số là phép khớp bình phương tối thiểu có trọng số đơn giản nhất. Ở đây quy tắc cho cùng lúc hai tham số, hệ số góc và tung độ gốc. Độ bất định của chúng suy ra từ độ bất định của các điểm theo định luật lan truyền. Hai tham số còn chung nhau sai số, nên chúng có hiệp phương sai, và mọi kết quả dùng cả hai đều cần đến nó.

Ta mở đầu với những định luật trở thành đường thẳng khi ta chọn trục. Tiếp theo là hệ phương trình chuẩn và nghiệm của nó, trước hết với trọng số bằng nhau, sau đó với trọng số $1/u^2$. Rồi đến độ bất định của hệ số góc và tung độ gốc, hiệp phương sai của chúng, và dải của đường thẳng. Các phần dư kiểm tra phép khớp và cho thấy khi nào một đường thẳng qua gốc là sai. Sau đó hai trường hợp thật thử phương pháp: hằng số Planck từ các số đọc năm 1916 của Millikan, và một bộ dữ liệu của NIST có đáp số được chứng nhận. Bài thực hành khớp chính con lắc của bạn và tìm cả $g$ lẫn vị trí của điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- biến một định luật thành đường thẳng bằng cách chọn trục, và truyền độ bất định sang các biến mới, như $u(T^2) = 2T\,u(T)$;
- suy ra đường bình phương tối thiểu từ hệ phương trình chuẩn, và kiểm tra rằng nó đi qua trọng tâm của các điểm;
- khớp một đường thẳng với trọng số $1/u^2(y_i)$, và nêu các điều kiện để phép khớp đúng;
- cho độ bất định chuẩn của hệ số góc, của tung độ gốc và hiệp phương sai của chúng, và dùng chúng cho một giá trị dự đoán;
- đọc một đồ thị phần dư, và kiểm tra chương trình của bạn với các giá trị được chứng nhận của một bộ dữ liệu NIST tới 13 chữ số có nghĩa.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật lan truyền (@sec:prp-law) và định luật có hiệp phương sai (@sec:cov-law). Nó cũng dùng giá trị trung bình như giá trị có tổng bình phương nhỏ nhất (@sec:rep-mean) và trung bình có trọng số (@sec:cmb-weighted-mean). Hãy thử các câu hỏi sau.

::: check chk:lsq-ready
1. Một chu kì có $T = \qty{2.00}{s}$ với $u(T) = \qty{0.01}{s}$. Tìm $u(T^2)$. (@sec:prp-one-input)
2. Giá trị $c$ nào làm $\sum_k (q_k - c)^2$ nhỏ nhất, và tổng ấy lớn bao nhiêu với $q_k = 1$, 2 và 6? (@sec:rep-mean)
3. Hai kết quả là $x_1 = 4{,}0$ với $u = 0{,}5$ và $x_2 = 5{,}0$ với $u = 1{,}0$. Tìm trung bình có trọng số của chúng và $u$ của nó. (@sec:cmb-weighted-mean)
4. Hai ước lượng có $u(x_1) = 2$, $u(x_2) = 3$ và hiệp phương sai $u(x_1, x_2) = -5$. Tìm $u(x_1 + x_2)$. (@sec:cov-law)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Bạn khớp một đường thẳng qua các điểm trải từ $L = \qty{0.3}{m}$ đến $\qty{1.5}{m}$. Độ bất định của đường thẳng nhỏ nhất ở đâu: tại $L = 0$, gần giữa các điểm, hay tại chiều dài lớn nhất? (2) Bạn thêm mười hai điểm nữa, tất cả nằm giữa $\qty{0.8}{m}$ và $\qty{1.0}{m}$. Độ bất định của hệ số góc giảm nhiều, giảm ít, hay không giảm? (3) Đường thẳng của con lắc lệch khỏi gốc một chút. Có nên buộc nó đi qua số không? @sec:lsq-parameter-uncertainty, @sec:lsq-residuals và @sec:lsq-misconceptions cho câu trả lời, và @exr:lsq-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
