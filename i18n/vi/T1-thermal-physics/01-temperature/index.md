---
title: Nhiệt độ
source: content/T1-thermal-physics/01-temperature/index.md
source_hash: "82ebc8d8"
translator: agent
reviewed_by: ""
---

::: figure fig:tem-opening {fig=t1-01-opening width=1}
Một cốc nước ấm có ba nhiệt kế nhúng trong đó, hình vẽ không theo tỉ lệ. Mỗi nhiệt kế được chỉnh để chỉ 0 trong nước đá đang tan và 100 trong nước đang sôi. Nhiệt kế khí chỉ \qty{50.00}{°C}, một cảm biến bạch kim dùng thang tuyến tính theo điện trở của nó chỉ \qty{50.37}{°C}, và một cặp nhiệt điện loại K dùng thang tuyến tính theo hiệu điện thế của nó chỉ \qty{49.39}{°C}. Các số đọc này lấy từ các đường chuẩn của cảm biến bạch kim và của cặp nhiệt điện tại nhiệt độ \qty{50.00}{°C} trên thang của khí.
:::

Hãy đặt ba nhiệt kế tốt vào cùng một cốc nước ấm và chờ đến khi số đọc của chúng thôi thay đổi. Nhiệt kế thứ nhất là một nhiệt kế khí: một bầu chứa khí nitơ có thể tích cố định, áp suất được đọc trên một đồng hồ đo. Nhiệt kế thứ hai là một sợi dây bạch kim, điện trở của nó tăng khi dây nóng lên. Nhiệt kế thứ ba là một cặp nhiệt điện, gồm hai dây bằng hai kim loại khác nhau, chỗ nối của chúng tạo ra một hiệu điện thế nhỏ. Trước khi thử, mỗi nhiệt kế được chỉnh theo cùng một cách. Trong nước đá đang tan, số đọc của nó được ghi là 0, trong nước đang sôi là 100, và khoảng ở giữa được chia thành 100 bước bằng nhau của chính áp suất, điện trở hay hiệu điện thế của nó.

Trong cốc, khí chỉ \qty{50.00}{°C}, bạch kim chỉ \qty{50.37}{°C} và cặp nhiệt điện chỉ \qty{49.39}{°C} (@fig:tem-opening). Ba số đọc lệch nhau gần một độ, và mỗi nhiệt kế đều đúng ở 0 và ở 100. Không nhiệt kế nào bị hỏng. Vậy nhiệt độ của nước là bao nhiêu? Và trước hết, một nhiệt kế đo cái gì?

Chương này trả lời các câu hỏi đó theo đúng thứ tự mà vật lí đã tìm ra câu trả lời. Bàn tay phân biệt được ấm với lạnh, nhưng nó là một giám khảo kém. Hai vật tiếp xúc nhau đi đến một trạng thái chung, gọi là cân bằng nhiệt, và nguyên lí thứ không của nhiệt động lực học nói rằng trạng thái này có thể được gắn nhãn bằng một con số: nhiệt độ. Một nhiệt kế là một vật có một tính chất thay đổi theo nhãn đó, và một thang đo là một quy tắc biến tính chất đó thành một con số. Các tính chất khác nhau cho các thang khác nhau, như cái cốc cho thấy. Có một loại nhiệt kế cho một thang không phụ thuộc vào chất khí bên trong: khí ở áp suất thấp. Thang của nó chỉ ra một nhiệt độ thấp nhất, độ không tuyệt đối, và nó là cơ sở của kelvin.

Chương này dùng năng lượng và công của M1 và đường thẳng đi qua hai điểm. Chương không cần đến phần vật lí nào khác.

## Mục tiêu

Sau chương này bạn có thể:

- nói khi nào hai vật ở trạng thái cân bằng nhiệt, và ước lượng một đầu đo cần bao lâu để đạt đến nhiệt độ của một bể;
- phát biểu nguyên lí thứ không, và nói vì sao nó làm cho nhiệt độ thành một đại lượng mà nhiệt kế đo được;
- xây dựng một thang hai điểm từ một tính chất nhiệt kế, và tính số đọc của một cảm biến bạch kim, một cặp nhiệt điện và một điện trở nhiệt trên thang riêng của nó;
- nói vì sao một nhiệt kế khí ở áp suất thấp cho một thang không phụ thuộc vào chất khí, và dùng thang nhiệt độ khí lí tưởng;
- tìm độ không tuyệt đối từ áp suất của một chất khí có thể tích cố định, kèm theo độ bất định, và đổi giữa các thang Celsius, kelvin và Fahrenheit;
- nói kelvin được định nghĩa thế nào từ năm 2019, và Thang nhiệt độ quốc tế 1990 làm gì.

## Bạn đã sẵn sàng chưa?

Chương này dùng đường thẳng đi qua hai điểm, hàm mũ và áp suất của chất khí như một lực tác dụng lên mỗi mét vuông. Hãy thử trả lời các câu hỏi. Nếu bạn trả lời sai, hãy đọc lại phần về công và năng lượng của M1, hoặc phần về hàm mũ và lôgarit của math3:N1.

::: check chk:tem-ready
1. Một đường thẳng đi qua các điểm $(0, 100)$ và $(100, 136{,}6)$. Tìm hệ số góc của nó và giá trị của $x$ tại đó nó cắt $y = 0$.
2. Một lực \qty{50}{N} ép lên một diện tích \qty{5}{cm^2}. Tìm áp suất theo kilôpascal.
3. Tìm $\mathrm{e}^{-3}$ với hai chữ số, và giải $\mathrm{e}^{-x} = 0{,}01$ để tìm $x$.
4. Một khối kim loại và một khối gỗ nằm trong cùng một phòng suốt đêm. Sáng hôm sau khối nào ấm hơn?
5. Đổi \qty{1.0}{bar} ra kilôpascal.
:::

## Dự đoán

::: figure fig:tem-predict {fig=t1-01-predict width=0.8}
Áp suất của không khí trong một bình thủy tinh kín theo nhiệt độ Celsius của nước bao quanh bình. Hai số đọc: \qty{100.0}{kPa} trong nước đá đang tan ở \qty{0.0}{°C} và \qty{136.6}{kPa} trong nước đang sôi ở \qty{100.0}{°C}. Các trục kéo dài xuống đến áp suất bằng không và xuống rất xa dưới không độ.
:::

Trước khi đọc tiếp, hãy nhìn @fig:tem-predict. Một bình thủy tinh chứa không khí được đậy kín, nên thể tích của nó không đổi. Trong nước đá đang tan, không khí bên trong có áp suất \qty{100.0}{kPa}, và trong nước đang sôi là \qty{136.6}{kPa}. Hãy vẽ đường thẳng đi qua hai điểm, và tiếp tục kéo dài nó sang trái. Ở nhiệt độ nào thì áp suất của không khí sẽ bằng không? Nhiệt độ đó có gì đặc biệt không, hay bạn có thể tiếp tục làm lạnh bình xuống dưới nó? Hãy viết ra các câu trả lời của bạn. @sec:tem-absolute-zero vẽ đường thẳng đó, và @lab:tem-jar-zero làm thí nghiệm với một bình thật.
