---
title: "Thực hành: đồng hồ bấm giờ của điện thoại có độ chụm đến đâu?"
source: content/S14-motion-and-newtons-laws/01-measuring-motion/05-msr-stopwatch-lab.md
source_hash: "c8e3d917"
translator: agent
reviewed_by: ""
---

Câu hỏi của chương là đồng hồ bấm giờ của điện thoại có độ chụm đến đâu. Trong bài thực hành này, bạn đo thời gian của cùng một sự kiện ngắn theo hai cách. Cách thứ nhất là bấm tay bằng đồng hồ bấm giờ của điện thoại. Cách thứ hai là dùng đồng hồ bấm giờ âm thanh của ứng dụng phyphox [@staacks2018]. Đồng hồ bấm giờ âm thanh bắt đầu chạy ở một tiếng động lớn và dừng ở tiếng tiếp theo, không có bàn tay nào tham gia. Vì vậy nó cho thấy bàn tay thêm vào điều gì.

Sự kiện là một quả bóng rơi từ mép bàn xuống sàn. Một cú gõ bằng thước đẩy quả bóng ra khỏi mép bàn, và quả bóng chạm sàn khoảng 0,4 s sau đó. Cú gõ và cú chạm sàn là hai tiếng động sắc. Cú rơi ngắn, nên độ trễ của bàn tay là một phần lớn của mỗi thời gian đo.

## Bài thực hành

::: lab lab:msr-stopwatch (Đồng hồ bấm giờ của điện thoại có độ chụm đến đâu?) {kind=home kit=phone}
*Mục tiêu.* Đo thời gian rơi của một quả bóng hai mươi lần bằng tay và hai mươi lần bằng đồng hồ bấm giờ âm thanh. Hãy tìm giá trị trung bình và độ bất định của mỗi bộ số đo, và so sánh chúng.

*Dụng cụ.* Một điện thoại có ứng dụng miễn phí phyphox và thí nghiệm "Acoustic stopwatch" (đồng hồ bấm giờ âm thanh) của nó. Đồng hồ bấm giờ của một điện thoại thứ hai, hoặc của cùng điện thoại đó giữa các lần đo âm thanh. Một quả bóng nhỏ và cứng, như một quả bóng bàn hoặc một quả bóng cao su. Một cái thước. Một cái bàn có sàn cứng bên dưới, bằng gạch hoặc gỗ. Một thước dây, một cuốn vở và một người thứ hai.

*Lắp đặt.* @fig:msr-lab-setup cho thấy cách lắp đặt. Hãy đặt quả bóng ở mép bàn và điện thoại chạy phyphox trên sàn, cách chỗ quả bóng chạm sàn khoảng \qty{1}{m}. Trong phần cài đặt của đồng hồ bấm giờ âm thanh, hãy đặt ngưỡng sao cho một cú gõ thước lên bàn làm nó chạy và tiếng nói chuyện thì không. Hãy đặt độ trễ nhỏ nhất là \qty{0.1}{s}, để tiếng vọng của cú gõ không làm nó dừng. Hãy đo độ cao của mặt bàn so với sàn.

::: figure fig:msr-lab-setup {fig=s14-01-lab-setup width=0.9}
Cách lắp đặt của bài thực hành (không theo tỉ lệ). Một cú gõ thước đẩy quả bóng ra khỏi mép bàn. Điện thoại trên sàn chạy đồng hồ bấm giờ âm thanh, đồng hồ này bắt đầu ở cú gõ và dừng khi quả bóng chạm sàn. Người đứng bên cạnh đo thời gian của cùng cú rơi đó bằng tay với một điện thoại thứ hai.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn: khoảng biến thiên của các thời gian bấm tay sẽ lớn đến đâu, và khoảng biến thiên của các thời gian đo bằng âm thanh sẽ lớn đến đâu?
2. Thời gian âm thanh. Hãy gõ quả bóng ra khỏi mép bàn bằng thước, với một cú gõ ngắn và gọn. Hãy đọc thời gian trên màn hình và ghi lại tới một phần nghìn giây. Hãy bắt quả bóng, đặt nó lại đúng chỗ cũ và lặp lại, cho đến khi bạn có 20 thời gian.
3. Thời gian bấm tay. Bạn cùng nhóm gõ quả bóng ra khỏi mép bàn. Bạn bấm cho đồng hồ của điện thoại chạy ở cú gõ và bấm dừng khi quả bóng chạm sàn. Đừng nhìn màn hình cho đến khi bạn dừng đồng hồ. Hãy ghi lại 20 thời gian tới một phần trăm giây.
4. Hãy vẽ một biểu đồ tần số cho mỗi bộ số đo: đếm số thời gian rơi vào mỗi khoảng \qty{0.02}{s} đối với các thời gian bấm tay, và mỗi khoảng \qty{0.002}{s} đối với các thời gian đo bằng âm thanh.
5. Hãy tìm giá trị trung bình, khoảng biến thiên và độ bất định của mỗi bộ số đo, như ở @sec:msr-how-sure.

::: safety
Hãy làm việc trên một sàn không có túi, dây điện và đồ chơi, và giữ người khác và vật nuôi tránh xa chỗ quả bóng chạm sàn. Hãy gõ quả bóng nhẹ nhàng dọc theo mặt bàn, không hướng về phía một người hoặc một cửa sổ. Hãy dùng một quả bóng nhỏ và nhẹ, không dùng hòn đá hoặc quả bóng kim loại. Đừng đứng hoặc quỳ trên bàn hoặc trên ghế để thay đổi độ cao. Hãy nhặt quả bóng sau mỗi lần rơi, để không ai giẫm lên nó và trượt ngã.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: một máy tính đã tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả gì, với một cú rơi từ độ cao \qty{0.76}{m}. Các số đọc của chính bạn sẽ khác. @fig:msr-lab-histogram cho thấy hai biểu đồ tần số.

::: figure fig:msr-lab-histogram {fig=s14-01-lab-histogram width=1}
Biểu đồ tần số của 20 thời gian bấm tay và 20 thời gian đo bằng âm thanh của cùng một cú rơi từ mặt bàn (số đọc mô phỏng). (a) Các thời gian bấm tay trải trên \qty{0.17}{s}. (b) Các thời gian đo bằng âm thanh, trên cùng trục thời gian, tạo thành một đỉnh hẹp, rộng \qty{0.014}{s}. Đường thẳng đứng trong mỗi hình là giá trị trung bình.
:::

20 thời gian bấm tay đi từ \qty{0.31}{s} đến \qty{0.48}{s}, và tổng của chúng là \qty{7.96}{s}. Giá trị trung bình là $\qty{7.96}{s} / 20 = \qty{0.398}{s}$, và khoảng biến thiên là $\qty{0.48}{s} - \qty{0.31}{s} = \qty{0.17}{s}$. Một nửa khoảng biến thiên, \qty{0.085}{s}, làm tròn thành \qty{0.09}{s}, nên kết quả bấm tay là
$$ t_\text{hand} = \qty{0.40}{s} \pm \qty{0.09}{s}. $$
20 thời gian đo bằng âm thanh đi từ \qty{0.386}{s} đến \qty{0.400}{s}, và tổng của chúng là \qty{7.867}{s}. Giá trị trung bình là $\qty{7.867}{s} / 20 = \qty{0.393}{s}$, và khoảng biến thiên là \qty{0.014}{s}. Một nửa khoảng biến thiên là \qty{0.007}{s}, nên kết quả âm thanh là
$$ t_\text{acoustic} = \qty{0.393}{s} \pm \qty{0.007}{s}. $$

## Bài thực hành cho thấy điều gì

Hai kết quả phù hợp với nhau: khoảng của kết quả âm thanh, từ \qty{0.386}{s} đến \qty{0.400}{s}, nằm bên trong khoảng của kết quả bấm tay, từ \qty{0.31}{s} đến \qty{0.49}{s}. Vậy các thời gian bấm tay là chính xác khi tính trung bình. Tay bạn bấm muộn ở lúc bắt đầu và muộn ở lúc kết thúc, và hai độ trễ phần lớn triệt tiêu nhau trong hiệu số. Chúng không triệt tiêu hoàn toàn, và phần còn lại thay đổi từ lần thử này sang lần thử khác. Phần đó là độ phân tán của các thời gian bấm tay.

Các thời gian bấm tay kém chụm hơn nhiều. Độ bất định của chúng lớn hơn mười lần độ bất định của các thời gian đo bằng âm thanh. Màn hình điện thoại hiện tới phần trăm giây, nhưng một thời gian bấm tay chỉ chắc chắn tới khoảng một phần mười giây. Đó là câu trả lời cho câu hỏi của chương. Với một sự kiện ngắn dưới một giây, một thời gian bấm tay có một hoặc hai chữ số có nghĩa mà bạn tin được. Cùng con số \qty{0.1}{s} đó áp dụng cho một sự kiện dài hơn, như cuộc chạy 100 m ở @sec:msr-how-sure, ở đó nó là một phần nhỏ hơn của thời gian.

Độ phân tán của các thời gian bấm tay có cùng cỡ với một thời gian phản xạ. Trong trận chung kết ở Berlin, các cảm biến trong bàn đạp đã đo thời gian phản xạ của tám vận động viên [@graubner2011]. Chúng nằm giữa \qty{0.119}{s} và \qty{0.165}{s}, với giá trị trung bình \qty{0.139}{s}. Đây là những vận động viên chạy nước rút đã được huấn luyện và chờ một tiếng động duy nhất. Phản xạ của bạn với cú gõ và với cú chạm sàn chậm hơn, và nó thay đổi vài phần trăm giây từ lần thử này sang lần thử khác. Đây là lí do các cuộc đua được bấm giờ bằng máy. Bấm tay khó có thể tách Powell và Bailey ở Berlin, với \qty{9.84}{s} và \qty{9.93}{s}. Bailey và Thompson cùng có \qty{9.93}{s}, và máy ảnh ở vạch đích xếp Bailey thứ tư và Thompson thứ năm.

Trong báo cáo của bạn, hãy cho độ cao của bàn, hai kết quả của bạn với độ bất định của chúng, hai biểu đồ tần số và một câu trả lời cho câu hỏi. Nếu các thời gian đo bằng âm thanh của bạn trải rộng hơn \qty{0.01}{s}, hãy xem lại ngưỡng: một cú gõ quá nhẹ có thể làm đồng hồ bấm giờ bắt đầu chạy muộn.
