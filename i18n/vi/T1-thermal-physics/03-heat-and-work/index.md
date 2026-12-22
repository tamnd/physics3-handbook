---
title: Nhiệt và công
source: content/T1-thermal-physics/03-heat-and-work/index.md
source_hash: "54336391"
translator: agent
reviewed_by: ""
---

::: figure fig:hwk-opening {fig=t1-03-opening width=1 interactive=hwk-paddle}
Bộ dụng cụ bánh guồng của Joule, vẽ theo bài báo năm 1850 của ông và không theo tỉ lệ [@joule1850]. Hai quả nặng rơi xuống, kéo dây làm quay một tang trống. Tang trống quay một bánh guồng trong một bình nước kín, còn các cánh cố định trên thành bình giữ cho nước không quay theo. Một nhiệt kế đo độ tăng nhiệt độ của nước.
:::

Rót cốc trà đã nguội tới nhiệt độ phòng vào cốc giữ nhiệt, rồi khuấy mạnh trong mười phút. Nhiệt kế đọc được tới phần trăm độ sẽ cho thấy trà ấm hơn lúc trước vài phần trăm độ. Chiếc thìa đã thực hiện công lên trà, vì lực của nó đẩy trà đi một quãng. Năng lượng ấy đã đi đâu, và độ ấm nó để lại có khác gì độ ấm do ấm đun nước đem lại không?

Năm 1845, James Joule đem câu hỏi này ra kiểm tra cẩn thận [@joule1845]. Các quả nặng rơi xuống làm quay bánh guồng trong bình nước (@fig:hwk-opening). Ông đo công mà các quả nặng thực hiện và độ ấm lên của nước. Tới năm 1850, ông đã làm 40 lần thử với nước [@joule1850]. Cùng một lượng công luôn làm nước ấm lên như nhau, dù công được thực hiện theo cách nào. Vậy năng lượng của các quả nặng rơi không mất đi, mà đã vào nước, thành năng lượng của các phân tử nước.

Chương này đi theo năng lượng ấy. Ta bắt đầu với nội năng, tức năng lượng của các phân tử bên trong vật. Rồi ta phân biệt nhiệt với công, hai cách truyền năng lượng cho vật, và gộp chúng lại trong nguyên lí thứ nhất của nhiệt động lực học. Tiếp theo là thí nghiệm của Joule, với chính các số liệu của ông. Sau đó ta tính công mà chất khí thực hiện khi giãn nở, dưới dạng diện tích trên đồ thị áp suất theo thể tích. Cuối cùng là bài thực hành, trong đó các viên bi thép rơi trong ống và ấm lên một lượng đo được.

Chương này dùng công và năng lượng của M1 và nhiệt độ của Chương 1. Từ Chương 2, chương dùng định luật khí lí tưởng và động năng trung bình của phân tử.

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt nhiệt với công như hai cách truyền năng lượng cho một hệ, và coi nội năng là một hàm trạng thái;
- phát biểu nguyên lí thứ nhất, $\Delta U = Q + W$, và áp dụng nó cho một quá trình;
- tính công của một quá trình chuẩn tĩnh từ giản đồ $p$-$V$, cho các quá trình đẳng tích, đẳng áp, đẳng nhiệt và đoạn nhiệt của khí lí tưởng;
- chỉ ra rằng nhiệt và công phụ thuộc vào đường đi, còn độ biến thiên nội năng thì không;
- phân tích thí nghiệm bánh guồng của Joule, và tìm đương lượng cơ của nhiệt từ số liệu của ông;
- đo độ ấm lên của các viên bi thép rơi trong một ống.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Câu nào sai thì đọc lại phần về công và năng lượng trong M1, hoặc @sec:gas-ideal-law và @sec:gas-kinetic-temperature.

::: check chk:hwk-ready
1. Một lực \qty{20}{N} đẩy một cái hộp đi \qty{3.0}{m} theo đúng hướng của lực. Tìm công của lực.
2. Một khối lượng \qty{2.0}{kg} rơi xuống \qty{1.5}{m}. Tìm công của trọng lực tác dụng lên nó, với $g = \qty{9.81}{m/s^2}$.
3. Tìm diện tích dưới đồ thị $y = 4$ từ $x = 1$ đến $x = 3$, và dưới đồ thị $y = 2x$ từ $x = 0$ đến $x = 3$.
4. Một mol khí lí tưởng ở \qty{300}{K} chiếm \qty{24.9}{L}. Tìm áp suất của khí.
5. Tìm động năng trung bình của một phân tử khí ở \qty{300}{K}.
:::

## Dự đoán

::: figure fig:hwk-predict {fig=t1-03-predict width=0.85}
Hai cốc cùng một thứ trà, lúc đầu đều ở \qty{20}{°C}. (a) Một cốc được khuấy trong một thời gian dài. (b) Cốc kia đặt trên một tấm đế ấm. Cả hai cùng kết thúc ở \qty{25}{°C}.
:::

Trước khi đọc tiếp, hãy nhìn @fig:hwk-predict. Hai cốc chứa cùng một lượng trà như nhau. Chúng bắt đầu ở cùng nhiệt độ và kết thúc ở cùng nhiệt độ, nhưng bằng những cách khác nhau. Lúc cuối, có người đưa bạn một trong hai cốc. Có phép đo nào trên trà cho bạn biết đó là cốc nào không, và giờ đây có cốc nào chứa nhiều năng lượng hơn cốc kia không? Hãy ghi lại câu trả lời, rồi @sec:hwk-internal-energy sẽ trả lời.
