---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/08-lsq-misconceptions.md
source_hash: "17765c25"
translator: agent
reviewed_by: ""
---

Chương trình khớp một đường thẳng chỉ trong chớp mắt, nên sai lầm đến từ những gì đưa vào và cách đọc kết quả ra. Sáu ý sai kiểu này hay gặp trong báo cáo thực hành. Bằng chứng dưới đây giải quyết từng ý, và gộp lại, chúng trả lời phần Dự đoán.

::: misconception mis:lsq-end-points (Đường thẳng qua hai điểm đầu mút tốt ngang một phép khớp)
Hai điểm đầu mút mang trọn sai số của chính chúng, còn các điểm ở giữa không được tính chút nào. Với lò xo của @ex:lsq-spring, đường qua hai đầu mút có hệ số góc 0,490 m/kg, so với 0,487 m/kg của phép khớp. Tổng bình phương phần dư của nó là $10{,}0 \times 10^{-6}$ m², so với $5{,}9 \times 10^{-6}$ m². Khi năm điểm có $u$ bằng nhau, hệ số góc của đường qua hai đầu mút có độ bất định gấp 1,118 lần của phép khớp (@sec:lsq-parameter-uncertainty). Bình phương tối thiểu là đường thẳng có tổng bình phương nhỏ nhất, và không đường kẻ bằng mắt nào hơn được nó.
:::

::: misconception mis:lsq-origin (Định luật không có số hạng hằng số thì cần đường thẳng đi qua gốc tọa độ)
Định luật $T^2 = (4\pi^2/g)\,\ell$ không có số hạng hằng số, nhưng $L$ đo được không phải là $\ell$. Độ lệch $c$ làm tung độ gốc bằng $4\pi^2 c/g$, khác không. Khi bị buộc đi qua gốc tọa độ, con lắc cho $g_0 = \qty{9.053}{m/s^2}$, thấp hơn phép khớp tự do 41 lần $u$ của nó. $\chi^2$ của nó là 2608 với năm bậc tự do (@ex:lsq-origin trong @sec:lsq-residuals). Các phần dư đi đều từ $+40$ xuống $-20$. Đây là lời giải cho câu hỏi thứ ba của phần Dự đoán. Hãy khớp đường thẳng tự do, và chỉ bỏ $A$ khi nó tương thích với không và vật lí đòi hỏi nó bằng không.
:::

::: misconception mis:lsq-more-points (Càng nhiều điểm thì hệ số góc càng tốt)
Hệ số góc phụ thuộc vào độ trải của các điểm theo $x$, qua $S_{xx}$ trong @eq:lsq-u-b, nhiều hơn là vào số điểm. Đây là lời giải cho câu hỏi thứ hai của phần Dự đoán. Thêm mười hai điểm trong khoảng 0,8 m đến 1,0 m vào sáu điểm của bài thực hành, với cùng $u(T^2)$, thì $u(B)$ chỉ giảm 2,3 phần trăm (@sec:lsq-parameter-uncertainty). Mười tám điểm trải giống như sáu điểm kia sẽ làm nó giảm $\sqrt{3}$ lần. Riêng mười hai điểm từ 0,8 m đến 1,0 m cho $u(B)$ gấp 4,6 lần của sáu điểm. Hãy trải các điểm trên khoảng rộng nhất mà định luật cho phép.
:::

::: misconception mis:lsq-scatter-only (Độ bất định của hệ số góc đến từ độ tản của các điểm)
Nó đến từ độ bất định của các điểm, qua trọng số của chúng, và từ độ trải của chúng theo $x$. Một phép khớp có trọng số lấy $u(B)$ từ các $u(y_i)$ theo @eq:lsq-u-b, bất kể độ tản ra sao. Độ tản chỉ đi vào qua $s$, trong phép khớp có $u$ bằng nhau và chưa biết, và với ba bậc tự do, bản thân $s$ bất định cỡ 40 phần trăm (@sec:lsq-parameter-uncertainty). Không phép khớp nào thấy được sai số chung của mọi điểm. Một thước dây có thang chia lệch 0,1 phần trăm dời $g$ đi 0,1 phần trăm, tức $\qty{0.0098}{m/s^2}$, bằng nửa $u(g)$, mà các phần dư vẫn y nguyên (@sec:lsq-pendulum-lengths-lab).
:::

::: misconception mis:lsq-independent (Hệ số góc và tung độ gốc là hai kết quả độc lập)
Chúng đến từ cùng các điểm, và sai số của chúng tương quan mỗi khi trọng tâm của các điểm không nằm ở $x = 0$. Với con lắc, $r(A, B) = -0{,}88$, và đường thẳng cắt $L = 0$ ở xa các điểm (@sec:lsq-parameter-uncertainty). Đây là lời giải cho câu hỏi thứ nhất của phần Dự đoán: dải hẹp nhất tại trọng tâm có trọng số, $L = \qty{0.74}{m}$. Điểm đó nằm bên trái điểm giữa của các điểm, vì các chiều dài ngắn có trọng số lớn nhất. Nếu coi $g$ và $c$ của bài thực hành là độc lập, chu kì dự đoán ở 0,900 m nhận $u = \qty{0.00255}{s}$ thay vì $\qty{0.00081}{s}$, lớn gấp ba (@sec:lsq-pendulum-lengths-lab).
:::

::: misconception mis:lsq-high-r (Hệ số tương quan gần 1 nghĩa là phép khớp tốt)
Hệ số $r$ của các điểm đo xem chúng nằm gần một đường thẳng nào đó đến đâu, nhưng nó không kiểm tra đường thẳng so với các độ bất định. Chu kì $T$ theo $L$ có $r = 0{,}9948$, vậy mà các phần dư tạo thành hình vòm từ $-36$ đến $+27$ lần $u$ của chúng. $\chi^2$ của chúng là 3293 với bốn bậc tự do (@sec:lsq-residuals). Mô hình sai, vì $T$ biến thiên theo căn bậc hai. Hãy đánh giá phép khớp bằng đồ thị phần dư và $\chi^2$ của nó, đừng bao giờ bằng $r$.
:::
