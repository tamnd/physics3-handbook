---
title: Bài tập
source: content/T1-thermal-physics/01-temperature/exercises.md
source_hash: "f7430b33"
translator: agent
reviewed_by: ""
---

## Cân bằng và nguyên lí thứ không

::: exercise exr:tem-predict-check {level=1 kind=computation}
Hãy xem câu trả lời bạn đã viết cho @fig:tem-predict. (a) Nó lệch bao nhiêu kelvin so với giá trị \qty{-273.2}{°C} của @ex:tem-jar-zero? (b) Nó có nằm trong độ bất định \qty{4}{K} của ví dụ đó không? (c) Bạn có nghĩ rằng đường thẳng có thể tiếp tục xuống dưới điểm nó gặp áp suất bằng không không? Hãy nói vì sao chất khí không thể làm vậy.
:::

::: exercise exr:tem-probe-two {level=1 kind=computation}
Một đầu đo ở \qty{20.0}{°C} được cho vào nước được khuấy ở \qty{80.0}{°C}. Sau \qty{5.0}{s} nó chỉ \qty{60.0}{°C}. (a) Tìm hằng số thời gian của đầu đo, bằng định luật hàm mũ của @eq:tem-lag. (b) Bao lâu sau khi được cho vào nước thì số đọc của nó cách nhiệt độ của nước không quá \qty{0.1}{K}?
:::

::: exercise exr:tem-fever {level=2 kind=estimation}
Một nhiệt kế y tế ở \qty{25}{°C} được đặt dưới lưỡi một bệnh nhân ở \qty{37}{°C}. Dưới lưỡi, hằng số thời gian của nó khoảng \qty{20}{s}. (a) Y tá đọc nó sau một phút. Nó đọc thấp bao nhiêu? (b) Y tá phải chờ bao lâu để sai số là \qty{0.1}{K}? (c) Vì sao một nhiệt kế y tế điện tử cho số đọc sau vài giây? Hãy nghĩ xem nó có thể tính được gì từ phần đầu của đường cong.
:::

::: exercise exr:tem-not-equal {level=2 kind=derivation}
Hai vật A và B cân bằng nhiệt với nhau, và B không cân bằng nhiệt với C. Dùng nguyên lí thứ không và tính đối xứng của cân bằng nhiệt để chứng tỏ rằng A không cân bằng nhiệt với C.
:::

## Nhiệt kế và thang đo

::: exercise exr:tem-column {level=1 kind=computation}
@fig:tem-exr-column cho thấy cột chất lỏng của một nhiệt kế chất lỏng trong ống thủy tinh ba lần: trong nước đá đang tan, trong nước đang sôi và trong một bể. (a) Đọc ba chiều dài. (b) Tìm số đọc của bể trên thang hai điểm của cột. (c) Cho số đọc đó theo độ Fahrenheit.
:::

::: figure fig:tem-exr-column {fig=t1-01-exr-column width=0.8}
Một nhiệt kế chất lỏng trong ống thủy tinh cho @exr:tem-column, đặt cạnh một thước chia milimét. (a) Trong nước đá đang tan. (b) Trong nước đang sôi ở một atmôtphe tiêu chuẩn. (c) Trong một bể. Cột bắt đầu từ vạch không của thước.
:::

::: exercise exr:tem-pt-room {level=2 kind=computation}
Một cảm biến Pt100 của @ex:tem-pt100 có điện trở \qty{107.790}{\Omega} trong một căn phòng. (a) Tìm số đọc của nó trên thang tuyến tính theo điện trở của nó. (b) Tìm số đọc của nó theo đường chuẩn, từ phương trình bậc hai. (c) Cho hiệu giữa hai số đọc, và so sánh với hiệu ở \qty{50}{°C}.
:::

::: exercise exr:tem-thermistor {level=2 kind=computation}
Một điện trở nhiệt có điện trở \qty{10.00}{k\Omega} ở \qty{25}{°C} và tuân theo định luật $R = R_{25}\,\exp\left(\beta\,(1/T - 1/T_{25})\right)$ với $\beta = \qty{3950}{K}$ và $T_{25} = \qty{298.15}{K}$. (a) Tìm điện trở của nó trong nước đá đang tan và trong nước đang sôi. (b) Tìm điện trở của nó ở nhiệt độ cơ thể \qty{37.0}{°C}. (c) Tìm số đọc của nó ở \qty{37.0}{°C} trên một thang hai điểm theo điện trở của nó, và trên một thang hai điểm theo lôgarit của điện trở của nó.
:::

::: exercise exr:tem-agree {level=1 kind=computation}
(a) Ở nhiệt độ nào một nhiệt kế Celsius và một nhiệt kế Fahrenheit cho cùng một con số? (b) Ở nhiệt độ nào một nhiệt kế kelvin và một nhiệt kế Fahrenheit cho cùng một con số?
:::

## Nhiệt kế khí và độ không tuyệt đối

::: exercise exr:tem-bath-data {level=2 kind=computation}
Một nhiệt kế khí đẳng tích dùng nitơ nằm trong một bình gali đang nóng chảy. @fig:tem-exr-bath-data cho thấy số đọc $T^*$ của nó với bốn lượng khí nạp, cùng áp suất nạp $p_\mathrm{tp}$ tại điểm ba. Các số đọc là mô phỏng. (a) Khớp một đường thẳng với bốn điểm. (b) Tìm nhiệt độ của bình trên thang khí lí tưởng, và độ bất định của nó từ độ phân tán của các điểm. (c) ITS-90 cho điểm nóng chảy của gali là \qty{302.9146}{K}. Hai giá trị có khớp nhau không?
:::

::: figure fig:tem-exr-bath-data {fig=t1-01-exr-bath-data width=0.8}
Số đọc $T^*$ của một nhiệt kế khí nitơ trong một bình gali đang nóng chảy, cho @exr:tem-bath-data, với các lượng khí nạp 20, 40, 60 và \qty{80}{kPa}: \qty{302.966}{K}, \qty{303.021}{K}, \qty{303.070}{K} và \qty{303.126}{K}. Số đọc mô phỏng.
:::

::: exercise exr:tem-co2 {level=2 kind=computation}
Dùng các số đọc của cacbon điôxit trong bảng của @sec:tem-gas-thermometer. (a) Tìm đường thẳng đi qua các số đọc ở 50 và \qty{100}{kPa}, và giá trị của nó tại lượng khí nạp bằng không. (b) Lượng khí nạp phải thấp đến đâu để sai số dưới \qty{0.01}{K}? (c) Vì sao các phòng thí nghiệm quốc gia dùng heli?
:::

::: exercise exr:tem-freezer {level=1 kind=computation}
Một cái lọ được đậy kín trong một căn phòng ở \qty{20}{°C}, nơi áp suất không khí là \qty{101.3}{kPa}. Rồi nó được cho vào một tủ đông ở \qty{-18}{°C}. Tìm áp suất của không khí trong lọ, nếu thể tích của nó không đổi. Vì sao nắp lọ khó mở?
:::

::: exercise exr:tem-twice {level=1 kind=computation}
Một chất khí ở thể tích cố định có nhiệt độ \qty{10}{°C}. Bạn phải đun nóng nó đến nhiệt độ Celsius nào để áp suất của nó tăng gấp đôi? Câu trả lời nói gì về khẳng định rằng \qty{20}{°C} nóng gấp đôi \qty{10}{°C}?
:::

::: exercise exr:tem-its90 {level=1 kind=computation}
Điểm ba của thủy ngân là một điểm cố định của ITS-90, ở \qty{234.3156}{K}. Hãy cho nó theo độ Celsius và theo độ Fahrenheit. Vì sao thủy ngân không dùng được trong một nhiệt kế cho mùa đông ở Bắc Cực?
:::
