---
title: Độ phù hợp của phép khớp
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/index.md
source_hash: "3ff7b0bf"
translator: agent
reviewed_by: ""
---

::: figure fig:gof-opening {fig=f2-10-opening width=1}
Hai bộ mười chiều dài dưới mười tải, từ các số đọc mô phỏng, mỗi chiều dài có độ bất định chuẩn 1,0 mm. (a) Chiều dài $L$ của một lò xo thép (hình tròn) và của một sợi dây cao su (hình vuông) theo khối lượng tải $m$. Hai bộ được tạo để cho cùng một đường bình phương tối thiểu có trọng số, $L = \qty{200.0}{mm} + (\qty{401.7}{mm/kg})\,m$, đường này chạy qua cả hai bộ. (b) Phần dư của hai bộ theo đơn vị $u$ của chúng, với một dải xám từ $-1$ đến $+1$. Lò xo tản quanh số không trong khoảng từ $-1{,}5$ đến $+1{,}3$. Dây cao su tạo thành một hình vòm, từ $-4{,}3$ ở tải nhẹ nhất lên tới $+2{,}6$ rồi xuống $-3{,}8$ ở tải nặng nhất.
:::

Bạn treo mười tải lên một lò xo thép và đọc chiều dài của nó mỗi lần. Một người bạn làm như vậy với một sợi dây cao su. Cả hai cùng khớp một đường thẳng, và hai đường thẳng trùng nhau tới một phần mười milimét (@fig:gof-opening). Trên đồ thị chiều dài, cả hai bộ đều trông thẳng. Thế nhưng ai từng kéo một sợi dây chun đều biết rằng nó không tuân theo định luật Hooke.

Các phần dư phân biệt được hai bộ. Phần dư của lò xo tản quanh số không trong phạm vi độ bất định của chúng, còn phần dư của dây cao su tạo thành một hình vòm, lớn tới bốn lần $u$ của chúng. Vậy một phép khớp luôn trả về một đường thẳng, và bản thân đường thẳng không thể nói mô hình có đúng hay không. Làm sao để chính dữ liệu nói được điều đó?

Câu trả lời có hai phần. Phần thứ nhất là một con số: khi bình phương của phép khớp, so sánh các phần dư với độ bất định của chúng. Với lò xo, nó bằng 11,6 với 8 bậc tự do, còn với dây cao su là 50,2. Phần thứ hai là một hình, đồ thị phần dư, cho thấy con số kia đã tìm ra loại thất bại nào. Không phần nào đủ nếu thiếu phần kia, và cả hai đều dựa trên các độ bất định đúng.

Ta bắt đầu với khi bình phương và phân bố của nó khi mọi thứ đều ổn. Sau đó ta đếm số bậc tự do và học cách đọc một khi bình phương quá lớn hoặc quá nhỏ. Tiếp theo là các dạng của đồ thị phần dư, và việc chọn giữa đường thẳng và đường cong. Một bộ dữ liệu NIST của một cảm biến lực cần đến đường cong, và bài thực hành khớp tiếng ngân nhỏ dần của một chiếc cốc bị gõ.

## Mục tiêu

Sau chương này bạn có thể:

- tính khi bình phương của một phép khớp từ các phần dư và độ bất định của chúng, và cho giá trị kì vọng và độ tản của nó khi mô hình và các độ bất định đều đúng;
- đếm số bậc tự do của một phép khớp, và dùng khi bình phương rút gọn cùng các điều kiện của nó;
- tìm xác suất của một khi bình phương lớn hơn, và nêu các nguyên nhân của một khi bình phương quá lớn hoặc quá nhỏ;
- đọc các dạng của một đồ thị phần dư: đường cong, hình phễu, bậc nhảy, điểm lẻ loi và các loạt dấu;
- chọn giữa đường thẳng và đường cong theo độ thay đổi của khi bình phương và theo vật lí, và khớp sự tắt dần của một chiếc cốc đang ngân.

## Bạn đã sẵn sàng chưa?

Chương này dùng khi bình phương của một trung bình có trọng số và tỉ số Birge (@sec:cmb-consistency), đường bình phương tối thiểu có trọng số (@sec:lsq-weighted) và đồ thị phần dư (@sec:lsq-residuals). Nó cũng dùng phân bố Gauss (@sec:dis-gaussian). Hãy thử các câu hỏi sau.

::: check chk:gof-ready
1. Ba kết quả có độ lệch $+1{,}0$, $-2{,}0$ và $+0{,}5$ so với trung bình có trọng số của chúng, mỗi độ lệch tính theo đơn vị $u$ của chính nó. Tìm $\chi^2$ và tỉ số Birge. (@sec:cmb-consistency)
2. Một đường thẳng có trọng số có các phần dư $d_i = 0{,}02$, $-0{,}03$ và $0{,}01$, mỗi phần dư có $u(y_i) = 0{,}02$. Tìm $\sum_i w_i d_i^2$. (@sec:lsq-weighted)
3. Một biến Gauss có $\mu = 0$ và $\sigma = 1$. Tỉ lệ giá trị của nó nằm ngoài $\pm 2$ là bao nhiêu? (@sec:dis-gaussian)
4. Các phần dư của một đường thẳng, theo đơn vị $u$ của chúng, đi đều từ $+40$ xuống $-20$. Điều đó nói gì về mô hình? (@sec:lsq-residuals)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một đường thẳng khớp mười điểm, mỗi điểm có $u$ đúng. Bạn đoán tổng bình phương các phần dư theo đơn vị $u$ lớn cỡ nào: 1, 8, 10 hay 100? (2) Phép khớp của một người bạn cho khi bình phương rút gọn bằng 0,2. Đó có phải tin tốt không? (3) Bạn thêm một số hạng bậc hai vào phép khớp đường thẳng, và khi bình phương giảm. Điều đó có chứng tỏ đường cong là mô hình tốt hơn không? @sec:gof-degrees-of-freedom, @sec:gof-reading và @sec:gof-model-choice cho câu trả lời, và @exr:gof-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
