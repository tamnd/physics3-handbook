---
title: Chỉnh đồng hồ
source: content/R1-special-relativity/02-the-two-postulates/03-pst-synchronising.md
source_hash: "5f64086b"
translator: agent
reviewed_by: ""
---

Mạng của @fig:pst-lattice có một đồng hồ ở mỗi góc, và mỗi đồng hồ ghi lại các sự kiện ở cạnh nó. Các bản ghi chỉ có nghĩa nếu các đồng hồ khớp nhau. Đồng hồ trong phòng bạn và đồng hồ ở cách \qty{3.0}{km} có thể chạy cùng nhịp mà vẫn chỉ giờ khác nhau. Chỉnh đồng hồ ở xa thế nào để hai đồng hồ chỉ cùng một giờ? Mục này đưa ra câu trả lời của Einstein, và thấy rằng trong câu trả lời có ẩn một sự lựa chọn.

## Hai cách không dùng được

Cách thứ nhất là đặt hai đồng hồ cạnh nhau rồi mang một chiếc tới chỗ của nó. Cách ấy dùng được trong thế giới của Newton, nơi thời gian như nhau với mọi người. Nhưng chưa ai biết đồng hồ có giữ nguyên nhịp khi chuyển động hay không. Chương 3 thấy rằng không. Vậy mang đồng hồ đi sẽ đưa một sai số chưa biết vào chính đại lượng cần đo.

Cách thứ hai là gửi một tín hiệu giờ. Lúc 12:00:00 theo đồng hồ của bạn, bạn gửi đi một chớp sáng. Đồng hồ ở xa nhận được nó, và được chỉnh về 12:00:00 cộng với thời gian ánh sáng đi trên đường. Với \qty{3.0}{km}, thời gian ấy là \qty{10.0}{\micro s}. Nhưng làm sao bạn biết thời gian ánh sáng đi từ đồng hồ của bạn tới đồng hồ ở xa? Muốn đo tốc độ theo một chiều, bạn cần một đồng hồ ở mỗi đầu, đã chỉnh về cùng một giờ. Đó lại chính là việc mà tín hiệu phải làm. Lập luận đi vòng quanh.

## Quy tắc Einstein

Einstein phá vòng luẩn quẩn bằng một tín hiệu đi và về [@einstein1905d]. Đồng hồ A gửi một chớp sáng về phía đồng hồ B vào thời điểm $t_1$ trên mặt đồng hồ của nó. Một tấm gương cạnh B phản xạ ngay chớp sáng trở lại, và đồng hồ B ghi lại thời điểm phản xạ $t_2$. Chớp sáng trở về A vào thời điểm $t_4$ trên mặt đồng hồ A. Theo tiên đề thứ hai trong hệ quy chiếu của các đồng hồ, ánh sáng đi và về mất cùng một thời gian. Vậy sự phản xạ xảy ra vào thời điểm ở chính giữa $t_1$ và $t_4$. Hai đồng hồ khớp nhau khi B chỉ thời điểm ấy:

$$
t_2 = \frac{t_1 + t_4}{2} .
$$ {#eq:pst-einstein-rule}

Nếu B chỉ giờ khác, độ lệch của nó so với A là

$$
\delta = t_2 - \frac{t_1 + t_4}{2} .
$$ {#eq:pst-offset}

Khi $\delta > 0$, ta nói B nhanh hơn A, tức là mặt đồng hồ B chỉ số lớn hơn. Chữ "nhanh" ở đây nói về số chỉ, không nói về nhịp chạy của B. Đồng hồ A chỉ cần biết ba số đọc. Nó không bao giờ cần khoảng cách tới B, hay tốc độ ánh sáng theo một chiều. @fig:pst-sync đi theo quy tắc từng bước một.

::: figure fig:pst-sync {fig=r1-02-sync width=1 interactive=pst-sync}
Từng bước của quy tắc Einstein, cho hai đồng hồ cách nhau \qty{3.0}{km}. Lúc đầu đồng hồ B nhanh hơn A \qty{4.0}{\micro s}, và ánh sáng đi mỗi chiều mất \qty{10.0}{\micro s}. (a) A gửi chớp sáng lúc $t_1 = 0$. (b) Chớp sáng tới B, và B chỉ $t_2 = \qty{14.0}{\micro s}$. (c) Chớp sáng trở về A lúc $t_4 = \qty{20.0}{\micro s}$. (d) Điểm giữa của $t_1$ và $t_4$ là \qty{10.0}{\micro s}, nên B nhanh hơn $\delta = \qty{4.0}{\micro s}$, và B được chỉnh lùi lại chừng ấy. Trong hình động, hãy chọn khoảng cách và độ lệch của B.
:::

Hãy theo dõi bốn khung của @fig:pst-sync. Ở khung (a), A gửi chớp sáng lúc $t_1 = 0$. Lúc đó B đã chỉ \qty{4.0}{\micro s}, nhưng chưa ai biết điều này. Ở khung (b), chớp sáng tới B sau \qty{10.0}{\micro s}, và B đọc mặt đồng hồ của chính nó: $t_2 = 4{,}0 + 10{,}0 = \qty{14.0}{\micro s}$. Ở khung (c), chớp sáng về tới A sau \qty{10.0}{\micro s} nữa: $t_4 = \qty{20.0}{\micro s}$. Ở khung (d), A tính điểm giữa, $(0 + 20{,}0)/2 = \qty{10.0}{\micro s}$, và @eq:pst-offset cho $\delta = 14{,}0 - 10{,}0 = \qty{4.0}{\micro s}$. Đồng hồ B được chỉnh lùi \qty{4.0}{\micro s}, và giờ hai đồng hồ khớp nhau.

::: definition def:pst-sync (Đồng bộ hoá đồng hồ theo quy tắc Einstein)
**Đồng bộ hoá đồng hồ** theo quy tắc Einstein: lấy hai đồng hồ A và B đứng yên trong cùng một hệ quy chiếu quán tính. Một tín hiệu ánh sáng rời A lúc $t_1$, phản xạ tại B lúc $t_2$ và trở về A lúc $t_4$. Hai đồng hồ chỉ cùng một giờ khi $t_2 = (t_1 + t_4)/2$, như trong @eq:pst-einstein-rule.
:::

Quy tắc có những tính chất mà một sự thỏa thuận hợp lí giữa các đồng hồ cần có. Nếu B khớp với A theo quy tắc, thì A khớp với B, khi tín hiệu được gửi theo chiều ngược lại. Nếu B và C cùng khớp với A, thì B khớp với C. Einstein đã liệt kê cả hai tính chất [@einstein1905d]. Với quy tắc này, mọi đồng hồ của mạng đều có thể chỉnh theo một đồng hồ ở gốc. Khi đó hệ quy chiếu có một thời gian duy nhất, thời gian của hệ.

## Đồng hồ trên internet và trên trời

Máy tính chỉnh đồng hồ của chúng theo cùng quy tắc ấy. Giao thức thời gian mạng (NTP) gửi một gói tin từ máy tính tới máy chủ thời gian rồi quay về [@mills1991]. Máy chủ không trả lời ngay, nên nó ghi lại hai thời điểm: $t_2$ khi gói tin tới và $t_3$ khi nó gửi trả lời. Khi đó độ lệch và thời gian trễ trên một chiều là

$$
\delta = \frac{(t_2 - t_1) - (t_4 - t_3)}{2} , \qquad t_\mathrm{d} = \frac{(t_4 - t_1) - (t_3 - t_2)}{2} .
$$ {#eq:pst-ntp}

Với $t_3 = t_2$, độ lệch lại là @eq:pst-offset.

::: example ex:pst-ntp (Độ lệch của đồng hồ từ bốn số đọc)
*Bài toán.* Một máy tính gửi gói tin lúc $t_1 = \qty{100.0}{\micro s}$ theo đồng hồ của nó. Máy chủ nhận được lúc $t_2 = \qty{250.3}{\micro s}$ và trả lời lúc $t_3 = \qty{255.3}{\micro s}$, cả hai theo đồng hồ của máy chủ. Câu trả lời tới lúc $t_4 = \qty{107.4}{\micro s}$ theo đồng hồ của máy tính. Tìm thời gian trễ trên mỗi chiều và độ lệch của máy chủ.

*Lời giải.* Gói tin đi vắng $107{,}4 - 100{,}0 = \qty{7.4}{\micro s}$, và máy chủ giữ nó $255{,}3 - 250{,}3 = \qty{5.0}{\micro s}$. Vậy hai chuyến đi mất \qty{2.4}{\micro s}, và theo quy tắc mỗi chuyến mất $t_\mathrm{d} = \qty{1.2}{\micro s}$. Độ lệch là

$$
\delta = \frac{(250.3 - 100.0) - (107.4 - 255.3)}{2} = \frac{150.3 + 147.9}{2} = \qty{149.1}{\micro s} .
$$

Máy chủ nhanh hơn máy tính \qty{149.1}{\micro s}.

*Kiểm tra.* Bỏ độ lệch ra, máy chủ nhận gói tin lúc $250{,}3 - 149{,}1 = \qty{101.2}{\micro s}$ theo giờ của máy tính. Đó là \qty{1.2}{\micro s} sau khi gói tin rời đi, rồi câu trả lời rời đi lúc \qty{106.2}{\micro s} và tới nơi \qty{1.2}{\micro s} sau đó, lúc \qty{107.4}{\micro s}.
:::

Trên internet, quy tắc có một điểm yếu. Gói tin có thể đi đường dài hơn ở chiều này so với chiều kia, và khi đó hai chuyến đi không bằng nhau. Chênh lệch \qty{1}{ms} giữa hai chiều đưa sai số \qty{0.5}{ms} vào độ lệch. Quy tắc không thấy được sai số ấy, vì nó chỉ biết tổng của hai chuyến đi.

Các vệ tinh của Hệ thống Định vị Toàn cầu (GPS) mang đồng hồ nguyên tử, mà các trạm điều khiển trên mặt đất giữ cho chỉ cùng một giờ, giờ GPS [@ashby2003]. Mỗi vệ tinh phát đi giờ và vị trí của nó. Máy thu so giờ của bốn vệ tinh với đồng hồ của chính nó. Từ bốn thời gian trễ, nó tìm ra ba tọa độ của nó và sai số của đồng hồ của nó. Việc này dùng tín hiệu theo một chiều, với tốc độ $c$. Nó dùng được vì đồng hồ của các vệ tinh đã được chỉnh về cùng một giờ trước đó, theo những quy tắc kiểu Einstein. Các phòng thí nghiệm thời gian so đồng hồ của họ qua các đại dương theo cách tương tự, với tín hiệu gửi theo cả hai chiều qua một vệ tinh.

## Tốc độ ánh sáng theo một chiều

Quy tắc Einstein mặc nhiên coi rằng ánh sáng đi và về mất cùng một thời gian. Có thí nghiệm nào kiểm tra được điều đó không? Giả sử với các đồng hồ của @fig:pst-sync, ánh sáng đi từ A tới B mất \qty{12.0}{\micro s} và quay về mất \qty{8.0}{\micro s}. Chuyến đi và về vẫn mất \qty{20.0}{\micro s}. Đồng hồ A sẽ thấy đúng các số đọc $t_1$ và $t_4$ như cũ. Muốn tìm riêng thời gian đi, cần có một đồng hồ ở B đã được chỉnh khớp với A. Chỉnh đồng hồ ấy là việc của quy tắc.

Đây không phải là lỗ hổng của một thí nghiệm nào đó. Mọi phép đo tốc độ ánh sáng hoặc đo thời gian đi và về trên một đồng hồ, hoặc dùng hai đồng hồ đã chỉnh về cùng một giờ theo một quy tắc nào đó [@anderson1998]. Quy tắc chia chuyến đi và về thành hai phần không bằng nhau sẽ cho thời gian đi khác. Nó cũng cho mọi đồng hồ của hệ những giờ khác, và các định luật viết theo những giờ ấy trông phức tạp hơn. Không thí nghiệm nào phân biệt được hai quy tắc. Quy tắc Einstein là lựa chọn làm cho ánh sáng đi với tốc độ $c$ theo mọi hướng, như tiên đề thứ hai nói. Einstein gọi nó là một định nghĩa, không phải một sự thật [@einstein1905d].

Điều mà các thí nghiệm kiểm tra được là chuyến đi và về. Ánh sáng đi ra rồi quay về theo bất kì đường nào, theo bất kì hướng nào, vào bất kì mùa nào, đều mất cùng một thời gian cho cùng một chiều dài. Đó là kết quả của Chương 1, và nó không phụ thuộc vào quy tắc chỉnh đồng hồ nào.

::: check chk:pst-sync
1. Đồng hồ A gửi chớp sáng lúc $t_1 = \qty{2.0}{\micro s}$, B phản xạ nó lúc $t_2 = \qty{5.0}{\micro s}$ theo mặt đồng hồ của B, và chớp sáng trở về A lúc $t_4 = \qty{8.0}{\micro s}$. B nhanh hơn A, chậm hơn A, hay khớp với A? Hai đồng hồ cách nhau bao xa?
2. Với cùng hai đồng hồ ấy, A gửi một chớp sáng khác lúc $t_1 = \qty{50.0}{\micro s}$. B sẽ chỉ bao nhiêu khi chớp sáng tới, và chớp sáng sẽ trở về A lúc nào?
3. Trong @ex:pst-ntp, giả sử chuyến tới máy chủ mất \qty{2.0}{\micro s} và chuyến về mất \qty{0.4}{\micro s}, với cùng các số đọc. Độ lệch thật của máy chủ là bao nhiêu, và quy tắc mắc sai số bao nhiêu?
4. Thí nghiệm của Chương 1 đo thời gian ánh sáng đi và về dọc theo mỗi nhánh. Vì sao nó không thể cho biết ánh sáng đi theo chiều này nhanh hơn chiều kia hay không?
:::
