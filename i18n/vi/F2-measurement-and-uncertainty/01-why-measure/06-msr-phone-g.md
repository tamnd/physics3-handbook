---
title: Một chiếc điện thoại đo g tốt đến đâu?
source: content/F2-measurement-and-uncertainty/01-why-measure/06-msr-phone-g.md
source_hash: "1e72ae7d"
translator: agent
reviewed_by: ""
---

Cuốn sách này hỏi một câu hỏi từ chương đầu đến chương cuối: một chiếc điện thoại có thể đo gia tốc rơi tự do $g$ tốt đến đâu? Mỗi chương thêm một phần của phương pháp vào câu trả lời, và chương cuối viết kết quả đầy đủ và so sánh nó với một mô hình trọng trường của Trái Đất.

Đại lượng đo đến trước tiên (@sec:msr-measurement). Giá trị của $g$ không như nhau ở mọi nơi. Nó vào khoảng 9,780 m/s² ở xích đạo và 9,832 m/s² ở hai cực, vì Trái Đất tự quay và bị dẹt. Nó giảm khoảng 3 phần $10^7$ cho mỗi mét độ cao. Một kết quả "$g = 9{,}81$ m/s²" là không đầy đủ nếu không có một địa điểm. Vì vậy đại lượng đo của cuốn sách này là gia tốc rơi tự do tại chỗ, ở nơi bạn làm thí nghiệm, vào ngày bạn làm nó. Trong một căn phòng, nó thay đổi ít hơn rất nhiều so với mức mà bất kì chiếc điện thoại nào nhận ra được.

## Hai con đường

Một chiếc điện thoại có thể đo $g$ theo hai cách, không cần dụng cụ nào khác ngoài một sợi chỉ, một thước dây và một giá treo (@fig:msr-two-routes).

Con đường thứ nhất là một con lắc. Treo điện thoại trên một sợi chỉ và để nó dao động. Với các dao động nhỏ của một chất điểm trên một sợi chỉ nhẹ và không có lực cản, chu kì là
$$ T = 2\pi\sqrt{L/g} , $$ {#eq:msr-pendulum}
trong đó $L$ là độ dài từ điểm treo đến khối tâm. Vậy $g = 4\pi^2 L/T^2$. Điện thoại tự đo thời gian các dao động của nó bằng con quay hồi chuyển, và một thước dây đo $L$. Các điều kiện của @eq:msr-pendulum không bao giờ được đáp ứng chính xác: dao động có biên độ hữu hạn, điện thoại không phải là một điểm, sợi chỉ bị giãn, và không khí cản. Mỗi điều kiện bị vi phạm là một hiệu ứng hệ thống mà Chương 12 hiệu chính.

Con đường thứ hai là rơi tự do. Một quả bóng thả không vận tốc đầu qua một độ cao $H$ mất thời gian $t$ với $H = \tfrac12 g t^2$, nếu lực cản của không khí không đáng kể, nên $g = 2H/t^2$. Điện thoại nghe tiếng tách lúc thả và tiếng đập lúc chạm đất, và đo khoảng thời gian giữa chúng bằng micrô của nó.

::: figure fig:msr-two-routes {fig=f2-01-two-routes width=1}
Hai con đường từ một chiếc điện thoại đến $g$. (a) Một con lắc: điện thoại treo trên một sợi chỉ có độ dài $L$ từ điểm treo đến khối tâm của nó và dao động với chu kì $T$; khi đó $g = 4\pi^2 L/T^2$. (b) Rơi tự do: một quả bóng rơi không vận tốc đầu qua độ cao $H$ trong thời gian $t$, mà điện thoại đo từ tiếng tách lúc thả đến tiếng đập lúc chạm đất; khi đó $g = 2H/t^2$.
:::

::: example ex:msr-pendulum-sensitivity (Một sai số nhỏ về thời gian quan trọng đến đâu?)
Một con lắc điện thoại có $L = \qty{0.800}{m}$. Hãy tìm chu kì của nó. Rồi giả sử chu kì đo được dài hơn 0,010 s, và hãy tìm giá trị của $g$ mà nó cho.

*Ước lượng.* $L/g$ vào khoảng 0,08 s², có căn bậc hai khoảng 0,28 s, nên $T$ vào khoảng 1,8 s. Một sai số 0,01 s trên 1,8 s là khoảng nửa phần trăm, và $g$ biến thiên theo $1/T^2$, nên sai số của $g$ lớn khoảng gấp đôi.

*Chu kì.* Với $g = \const{g}$, @eq:msr-pendulum cho
$$ T = 2\pi\sqrt{L/g} = \qty{1.794}{s} . $$

<!-- phb:allow N004 a period 0.010 s longer than the computed one, on purpose -->
*Một chu kì quá dài.* Lấy $T = \qty{1.804}{s}$. Khi đó
$$ 4\pi^2 L/T^2 = \qty{9.705}{m/s^2} , $$
thấp hơn 0,11 m/s² so với giá trị của $g$ đã cho chu kì đó, tức là 1,1 phần trăm.

*Kiểm tra.* Sai số tương đối của $g$, 1,1 phần trăm, gấp đôi sai số tương đối của $T$, 0,56 phần trăm, như phần ước lượng đã đoán. Một sai số thời gian 0,01 s là nhỏ đối với một bàn tay bấm đồng hồ bấm giờ, vốn lệch 0,1 s hoặc hơn. Vì vậy một con lắc đo thời gian bằng tay chỉ cho $g$ đến vài phần trăm. Điện thoại đo thời gian tốt hơn bàn tay, và đo thời gian nhiều dao động một lần chia sai số của lúc bắt đầu và lúc dừng cho số dao động (Chương 3).
:::

## Kế hoạch của cuốn sách

Ví dụ trên cho thấy khuôn mẫu của cả bài toán: mỗi đại lượng đầu vào mang một độ bất định, và công thức chuyển từng độ bất định đó sang $g$ với trọng số riêng của nó. Chương 2 cho độ bất định của việc đọc thước dây và của đồng hồ trong điện thoại. Chương 3 đo thời gian nhiều dao động và tìm độ bất định của chu kì trung bình. Chương 5 đặt mọi đại lượng đầu vào vào một bảng ngân sách và tìm đại lượng chi phối; Chương 6 tìm xem mỗi đại lượng đầu vào làm $g$ thay đổi mạnh đến đâu. Chương 7 xử lí hai độ dài đọc bằng cùng một thước dây, có sai số chung. Chương 8 kết hợp con lắc với rơi tự do, Chương 9 khớp $T^2$ theo $L$ cho nhiều độ dài, và Chương 11 kiểm tra phương pháp bằng một mô phỏng Monte Carlo. Chương 12 thêm các hiệu chính cho biên độ và cho khối tâm. Chương 13 báo cáo kết quả với một độ bất định mở rộng và so sánh nó với trọng trường mà một mô hình chuẩn của Trái Đất, WGS 84, cho ở vĩ độ và độ cao của bạn.

Mục tiêu là một độ bất định chuẩn tương đối gần 1 phần 1000, khoảng 0,01 m/s². Mức đó đủ tốt để thấy sự khác nhau giữa xích đạo và hai cực, 0,05 m/s², và để kiểm tra mô hình Trái Đất ở nơi của bạn. Sự khác nhau giữa nơi của bạn và một thành phố cách 1000 km về phía bắc hoặc phía nam thì gần giới hạn.

::: check chk:msr-phone-g
1. Vì sao "$g = 9{,}81$ m/s²" là một đại lượng đo không đầy đủ đối với cuốn sách này? Hãy nêu hai điều mà đại lượng đo đầy đủ phải xác định.
2. Một quả bóng rơi không vận tốc đầu 1,50 m trong 0,553 s. Hãy tìm $g$ từ $H = \tfrac12 g t^2$. Điều kiện nào của công thức có thể không được đáp ứng với một quả bóng bàn?
3. Trong @ex:msr-pendulum-sensitivity, nếu độ dài lệch 1 cm thay vì chu kì, thì $g$ sẽ thay đổi bao nhiêu phần trăm?
:::
