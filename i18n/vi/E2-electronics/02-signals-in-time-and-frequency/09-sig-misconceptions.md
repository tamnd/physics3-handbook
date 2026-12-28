---
title: Quan niệm sai
source: content/E2-electronics/02-signals-in-time-and-frequency/09-sig-misconceptions.md
source_hash: "6db7144a"
translator: agent
reviewed_by: ""
---

Có sáu ý tưởng sai hay gặp về bộ lọc, đêxiben, pha và dây dẫn. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:sig-sharp-cut (Một bộ lọc cho qua mọi thứ dưới tần số gãy và chặn mọi thứ phía trên)
Tần số gãy của một bộ lọc không phải là một bức tường. Tại tần số gãy của bộ lọc thông thấp RC, hệ số khuếch đại là $0{,}707$, nên một hàm sin ở đó còn giữ bảy phần mười biên độ và một nửa công suất. Ở tần số gấp đôi tần số gãy, hệ số khuếch đại là $1/\sqrt{5} = 0{,}447$, tức $-7{,}0$ dB, và phải đến tần số gấp mười lần tần số gãy nó mới giảm còn một phần mười, $-20$ dB (@sec:sig-bode). Một sóng vuông ở tần số gãy của bộ lọc thông thấp vẫn giữ gần đủ biên độ dao động, và chỉ mất các sườn dựng đứng của nó (@ex:sig-predict-square). Một bộ lọc bậc hai giảm nhanh gấp đôi, $40$ dB mỗi đêcac, và một bộ lọc bậc cao hơn còn giảm nhanh hơn nữa, nhưng cắt gọn thì phải trả giá: theo @sec:sig-time-and-frequency, một mép dải dốc đứng và có đỉnh trong đáp ứng tần số đi kèm với một dao động ngân kéo dài trong đáp ứng bậc thang.
:::

::: misconception mis:sig-db-loudness (Đêxiben đo độ to của âm thanh)
Đêxiben là một tỉ số, không phải một độ to. $20\log_{10}$ của một tỉ số hiệu điện thế và $10\log_{10}$ của một tỉ số công suất cho cùng một con số khi hai hiệu điện thế đặt lên cùng một điện trở, và con số đó cho biết tín hiệu đã tăng hay giảm bao nhiêu lần (@def:sig-decibel ở @sec:sig-bode). Hệ số khuếch đại $-3$ dB làm công suất giảm một nửa, và $-6$ dB làm hiệu điện thế giảm một nửa, dù tín hiệu là gì: một âm thanh, số chỉ của một cảm biến hay tín hiệu ra của một máy thu vô tuyến. Mức âm tính theo đêxiben cũng là một tỉ số, so với một áp suất nhỏ cố định, gần với âm thanh nhỏ nhất mà ta nghe được; còn âm thanh nghe to đến đâu là một câu hỏi khác, về tai, chứ không phải về tín hiệu.
:::

::: misconception mis:sig-phase-delay (Độ lệch pha là một độ trễ thời gian)
Pha chỉ là một độ trễ khi xét từng hàm sin một, và các hàm sin khác nhau bị trễ những khoảng khác nhau (@sec:sig-frequency-response). Bộ lọc thông thấp RC của @fig:sig-two-pictures, với $RC = \qty{100}{\mu s}$, làm một hàm sin chậm trễ một khoảng $RC = \qty{100}{\mu s}$; tại tần số gãy $\qty{1.59}{kHz}$ của nó, độ lệch pha là $-45^\circ$, một phần tám chu kì, tức $\qty{79}{\mu s}$; ở tần số gấp mười lần tần số gãy, độ lệch pha là $-84^\circ$, ứng với độ trễ chỉ còn $\qty{15}{\mu s}$. Vì thế một tín hiệu gồm nhiều hàm sin không đi ra như một bản sao muộn của chính nó; dạng của nó thay đổi, như các sóng vuông ở @fig:sig-square-filters cho thấy. Bộ lọc thông cao cho thấy mặt kia của vấn đề: tín hiệu ra của nó sớm pha hơn tín hiệu vào, tới $90^\circ$, vậy mà không có gì đi ra trước khi tín hiệu vào bắt đầu. Pha mô tả một hàm sin đã có mặt từ rất lâu, chứ không mô tả khoảnh khắc đầu tiên của một tín hiệu.
:::

::: misconception mis:sig-gain-above-one (Điện trở, tụ điện và cuộn cảm không thể cho ra một hiệu điện thế lớn hơn hiệu điện thế chúng nhận vào)
Chúng không thể cho ra công suất lớn hơn công suất chúng nhận vào, nhưng hiệu điện thế thì có thể lớn hơn. Bộ lọc thông thấp của @fig:sig-rlc-circuits(b), với $Q = 3{,}16$, có hệ số khuếch đại $3{,}16$ tại $f_0$: $\qty{1}{V}$ ở đầu vào cho $\qty{3.16}{V}$ trên tụ điện (@sec:sig-second-order). Sau một bước nhảy $\qty{1}{V}$, cũng hiệu điện thế đó vọt lố lên $\qty{1.60}{V}$ (@fig:sig-rlc-step). Năng lượng dao động qua lại giữa cuộn cảm và tụ điện, nguồn bù thêm năng lượng trong mỗi chu kì, còn điện trở biến nó thành nhiệt. Đây không phải chuyện lạ chỉ để biết cho vui: bài thực hành của chương này lấy tín hiệu ra trên điện trở của bộ lọc thông dải, vì trên tụ điện hiệu điện thế sẽ bằng $Q$ lần tín hiệu vào và có thể làm card âm thanh xén đỉnh (@lab:sig-bode).
:::

::: misconception mis:sig-wire-is-wire (Ở tần số nào thì dây dẫn cũng chỉ là dây dẫn)
Một sợi dây chỉ là một nút, với cùng một hiệu điện thế trên suốt chiều dài, khi nó ngắn so với bước sóng của tín hiệu nó mang, $\ell < \lambda/10$ (@def:sig-lumped). Một sợi cáp $\qty{5}{m}$ là một nút đối với âm thanh, vì khi đó nó chỉ dài $5 \times 10^{-4}$ bước sóng, nhưng không còn là một nút ở $\qty{100}{MHz}$, khi nó chứa $2{,}5$ bước sóng (@ex:sig-two-cables). Với các sườn nhanh, phép thử dựa vào độ trễ: một đường mạch in dài $\qty{10}{cm}$ mang các sườn có thời gian tăng $\qty{1}{ns}$ là quá dài (@fig:sig-lumped-map). Ngay cả khi mô hình mạch thông số tập trung còn đúng, sợi dây vẫn là một linh kiện có điện trở và độ tự cảm riêng: cáp loa ở @sec:sig-lumped lấy mất $0{,}24$ dB của một loa $\qty{8}{Ω}$, còn một sợi dây chuông điện dài và mảnh lấy mất $3{,}0$ dB.
:::

::: misconception mis:sig-card-voltmeter (Card âm thanh ghi lại hiệu điện thế ở giắc cắm của nó)
Card âm thanh ghi lại hiệu điện thế ở giắc cắm sau khi chính các mạch của nó đã làm hiệu điện thế ấy thay đổi (@fig:sig-card-input). Tụ ghép và điện trở vào của nó tạo thành một bộ lọc thông cao có tần số gãy gần $\qty{8}{Hz}$, nên một hiệu điện thế không đổi được ghi thành số không, và một sóng vuông tần số thấp bị sụt ở đỉnh. Toàn thang của nó vào khoảng $\qty{1}{V}$, và một tín hiệu lớn hơn được ghi lại với đỉnh bị cắt bằng, chứ không thành một con số lớn hơn. Nó lấy 48 nghìn mẫu mỗi giây và cắt bỏ mọi thứ phía trên khoảng $\qty{20}{kHz}$, và các con số nó ghi là những phần của toàn thang, chưa phải vôn, cho đến khi được hiệu chuẩn theo một đồng hồ đo (@sec:sig-sound-card). Bài thực hành tránh được phần lớn những điều này bằng cách đọc tín hiệu vào và tín hiệu ra của bộ lọc trên hai kênh rồi lấy tỉ số của chúng, nhờ đó đáp ứng của card bị triệt tiêu (@lab:sig-bode).
:::
