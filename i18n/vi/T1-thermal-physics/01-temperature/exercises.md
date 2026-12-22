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

## Nhiệt độ đo cái gì

::: exercise exr:tem-kt {level=1 kind=computation}
(a) Tìm $k_\mathrm{B}T$ theo electronvôn cho bức xạ phông vi sóng vũ trụ, ở \qty{2.725}{K}, và cho lõi Mặt Trời, ở \qty{1.57e7}{K}. (b) Ở nhiệt độ nào $k_\mathrm{B}T$ bằng \qty{1}{eV}? (c) Một photon ánh sáng xanh lục mang \qty{2.3}{eV}. Ở nhiệt độ nào $k_\mathrm{B}T$ lớn bằng chừng đó? Tìm nhiệt độ đó trên @fig:tem-ladder.
:::

::: exercise exr:tem-two-gases {level=1 kind=computation}
Một căn phòng ở \qty{20}{°C} chứa một ít heli, có khối lượng mol \qty{4.0026}{g/mol}, và cacbon điôxit, có khối lượng mol \qty{44.01}{g/mol}. (a) Tìm động năng trung bình của một phân tử mỗi chất, theo @eq:tem-mean-energy. (b) Động năng trung bình bằng $\tfrac12 m$ nhân với trung bình của bình phương tốc độ. Tìm căn bậc hai của trung bình bình phương tốc độ của mỗi phân tử. (c) Heli nhanh hơn bao nhiêu lần?
:::

::: exercise exr:tem-room-energy {level=2 kind=estimation}
Một căn phòng kích thước \qty{5}{m} nhân \qty{4}{m} nhân \qty{2.5}{m} chứa không khí ở \qty{20}{°C} và \qty{101.3}{kPa}. Một chất khí ở áp suất thấp có $p V = N k_\mathrm{B} T$ với $N$ phân tử, như Chương 2 cho thấy. (a) Ước lượng số phân tử trong phòng. (b) Ước lượng động năng của chuyển động hỗn loạn của chúng. (c) So sánh nó với động năng của một chiếc ô tô \qty{1200}{kg} chạy với tốc độ \qty{30}{m/s}. (d) Năng lượng ở (b) tăng bao nhiêu khi cùng các phân tử đó nóng lên \qty{1}{K}?
:::

## Thực hành với bình kín

::: exercise exr:tem-lab-two-point {level=1 kind=computation}
Chỉ dùng hai số đọc của lần đo 1 trong @lab:tem-jar-zero: \qty{83.48}{kPa} ở \qty{10.4}{°C} và \qty{100.87}{kPa} ở \qty{69.8}{°C}. (a) Tìm nhiệt độ Celsius tại đó đường thẳng đi qua chúng gặp áp suất bằng không. (b) Mỗi áp suất có sai số \qty{0.04}{kPa}. Tìm độ bất định của điểm không, như trong @sec:tem-absolute-zero. (c) Phép khớp năm số đọc cho \qty{0.9}{K}. Vì sao nó không tốt hơn nhiều so với hai điểm đầu mút?
:::

::: exercise exr:tem-lab-dew {level=2 kind=data}
@fig:tem-exr-dew cho thấy áp suất lớn nhất mà hơi nước có thể có theo nhiệt độ, và áp suất mà hơi nước trong bình của @lab:tem-jar-zero sẽ có nếu không phần nào ngưng tụ. (a) Đọc điểm sương của không khí trong bình kín, nơi hai đường cắt nhau. (b) Tìm áp suất hơi nước thấp hơn đường thẳng bao nhiêu trong nước đá ở \qty{0.3}{°C}. (c) Một người đọc đậy kín bình trong một căn phòng khô, với \qty{0.47}{kPa} hơi nước ở \qty{20}{°C} thay vì \qty{1.17}{kPa}. Số đọc trong nước đá có còn nằm dưới đường thẳng không?
:::

::: figure fig:tem-exr-dew {fig=t1-01-exr-dew width=0.8}
Cho @exr:tem-lab-dew. Áp suất hơi bão hòa của nước từ 0 đến \qty{30}{°C} (đường cong), và áp suất của hơi nước bị đậy kín trong bình của @lab:tem-jar-zero ở \qty{70}{°C}, \qty{1.17}{kPa}, theo giá trị nó sẽ có ở mỗi nhiệt độ nếu không phần nào ngưng tụ (đường thẳng). Dưới điểm cắt, hơi nước ngưng tụ thành sương.
:::

::: exercise exr:tem-lab-glass {level=3 kind=derivation}
Một cái bình chứa một lượng khí lí tưởng cố định, nên $p V / T$ không đổi. Thể tích của nó là $V = V_\mathrm{s}\,(1 + \beta(\theta - \theta_\mathrm{s}))$, trong đó $\beta$ là độ nở thể tích cho mỗi kelvin và $V_\mathrm{s}$ là thể tích ở nhiệt độ $\theta_\mathrm{s}$ lúc đậy kín. Hai số đọc được lấy ở $\theta_1$ và $\theta_2$, với các nhiệt độ kelvin $T_1$ và $T_2$. (a) Chứng tỏ rằng, đến bậc nhất theo $\beta$, đường thẳng đi qua hai số đọc gặp áp suất bằng không tại $\theta_0 = \qty{-273.15}{°C} - \beta T_1 T_2$, dù $\theta_\mathrm{s}$ là bao nhiêu. (b) Tìm độ dời với các số đọc ở 10,4 và \qty{69.8}{°C} với $\beta = 2{,}7 \times 10^{-5}$ cho mỗi kelvin. (c) Một bình bằng thủy tinh borosilicat nở bằng một phần ba thủy tinh soda-vôi của một lọ bếp. Nó dời điểm không bao nhiêu?
:::

::: exercise exr:tem-lab-probe {level=2 kind=data}
Một người đọc kiểm tra đầu đo của bình so với một nhiệt kế đã hiệu chuẩn trong năm bể được khuấy. @fig:tem-exr-probe-cal cho thấy số đọc của đầu đo trừ đi số đọc của nhiệt kế. (a) Khớp một đường thẳng với năm điểm, và cho sai số của đầu đo ở \qty{0}{°C} và mức tăng sai số của nó cho mỗi kelvin. (b) Nếu đầu đo của @lab:tem-jar-zero có sai số này, các số đọc $\theta$ của nó sẽ bằng $0{,}058 + 1{,}0050$ lần nhiệt độ thực. Hiệu chỉnh điểm không \qty{-275.1}{°C} của phép khớp, trước khi hiệu chỉnh cho thủy tinh. (c) Phép kiểm tra loại bỏ độ bất định nào của bài thực hành?
:::

::: figure fig:tem-exr-probe-cal {fig=t1-01-exr-probe-cal width=0.8}
Cho @exr:tem-lab-probe. Số đọc của một đầu đo DS18B20 trừ đi số đọc của một nhiệt kế đã hiệu chuẩn trong năm bể được khuấy, với các thanh sai số \qty{0.02}{K}: \qty{0.06}{K} ở \qty{0.0}{°C}, 0,14 ở 17,5, 0,24 ở 35,2, 0,32 ở 52,6 và 0,41 ở \qty{70.1}{°C}. Số đọc mô phỏng.
:::

::: exercise exr:tem-lab-leak {level=2 kind=data}
Một bình thứ hai của @lab:tem-jar-zero được đậy kín ở \qty{70}{°C} với một nắp kín kém, rồi được giữ ở \qty{20.0}{°C}. @fig:tem-exr-leak cho thấy áp suất của nó trong một ngày. (a) Tìm tốc độ tăng của áp suất. Trong phần sau, coi tốc độ đó là không đổi. (b) Lần đo 1 của nó lấy số đọc ở 70, 55, 40, 25 và \qty{10}{°C}, cứ \qty{45}{min} một số đọc. Tìm lượng mà sự rò khí cộng thêm vào mỗi số đọc, và nó thay đổi hệ số góc của đường thẳng thế nào. Lấy đường thẳng của bình tốt, $p = \qty{80.448}{kPa} + \qty{0.29248}{kPa/K} \times \theta$, và tìm điểm không mới. (c) Sự rò khí cộng thêm một đường thẳng vào các số đọc. Phép khớp của lần đo 1 có thể cho thấy nó không? Cái gì cho thấy nó?
:::

::: figure fig:tem-exr-leak {fig=t1-01-exr-leak width=0.8}
Cho @exr:tem-lab-leak. Áp suất của một bình có nắp kín kém, được đậy kín ở \qty{70}{°C} và giữ ở \qty{20.0}{°C}, đọc mỗi \qty{2}{h} trong \qty{24}{h}, với các thanh sai số \qty{0.02}{kPa}. Nó tăng từ \qty{86.30}{kPa} lên \qty{87.50}{kPa}. Số đọc mô phỏng.
:::
