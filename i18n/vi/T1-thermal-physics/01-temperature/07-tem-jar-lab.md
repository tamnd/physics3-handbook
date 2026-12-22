---
title: "Thực hành: độ không tuyệt đối từ một bình kín"
source: content/T1-thermal-physics/01-temperature/07-tem-jar-lab.md
source_hash: "735a24e5"
translator: agent
reviewed_by: ""
---

@ex:tem-jar-zero đã tìm độ không tuyệt đối từ hai số đọc của một bình kín, $-273 \pm 4$ °C, và @fig:tem-jar-extrapolate đã cho thấy vì sao độ bất định lớn như vậy: đường thẳng chạy 273 kelvin quá các số đọc chỉ trải trên 100 kelvin. Bài thực hành này đo đường thẳng đó ở nhà, với một cảm biến áp suất và một đầu đo bên trong một cái bình (@fig:tem-lab-setup), ở sáu nhiệt độ từ \qty{70}{°C} xuống đến nước đá đang tan. Nó khớp một đường thẳng với các số đọc, tìm điểm không của đường thẳng kèm theo độ bất định, và kiểm tra xem bình có bị rò khí không bằng một lần đo thứ hai. Từ các số đọc lộ ra hai hiệu ứng mà một người đọc thiếu cẩn thận bỏ qua: hơi nước trong không khí, và sự nở của thủy tinh.

::: figure fig:tem-lab-setup {fig=t1-01-lab-setup width=0.9}
Cái bình của @lab:tem-jar-zero, hình vẽ không theo tỉ lệ. Một cảm biến áp suất BMP280 và một đầu đo DS18B20 treo bên trong một bình thủy tinh khoảng \qty{0.5}{L}; dây cáp của chúng đi qua một lỗ trên nắp kim loại, được bịt kín bằng epoxy, đến một Arduino. Bình đứng trong một nồi nước, được giữ xuống bởi một vật nặng đặt trên nắp, và một DS18B20 thứ hai đọc nhiệt độ của nước trong nồi.
:::

::: lab lab:tem-jar-zero (Độ không tuyệt đối từ một bình kín) {kind=home kit=maker}
*Mục tiêu.* Đo áp suất của không khí trong một bình kín ở sáu nhiệt độ từ \qty{70}{°C} đến \qty{0}{°C}, khớp một đường thẳng, và tìm nhiệt độ Celsius tại đó đường thẳng gặp áp suất bằng không, kèm theo độ bất định của nó.

*Dụng cụ.* Một bình thủy tinh khoảng \qty{0.5}{L} có nắp kim loại vặn ren; một bo mạch cảm biến áp suất BMP280 và hai đầu đo DS18B20 chống nước; một Arduino Uno hoặc một ESP32 với cáp USB, dây nối và một điện trở \qty{4.7}{k\Omega}; keo epoxy và một mũi khoan \qty{5}{mm}; một cái nồi lớn, một vật nặng khoảng \qty{1}{kg}, nước đá, ấm đun nước và một miếng vải.

*Các bước.*

1. Khoan một lỗ \qty{5}{mm} ở giữa nắp. Luồn bốn dây của BMP280 và dây cáp của một DS18B20 qua lỗ, sao cho cả hai cảm biến treo ở khoảng giữa chiều cao của bình, không chạm thủy tinh. Trám lỗ bằng epoxy ở cả hai mặt của nắp, và để keo khô trong một ngày.
2. Nối BMP280 với Arduino qua các chân I2C của nó, và nối cả hai đầu đo vào một chân với điện trở \qty{4.7}{k\Omega}. Nạp một chương trình in ra, cứ mỗi \qty{2}{s}, áp suất theo kilôpascal với hai chữ số thập phân, với chế độ lấy mẫu quá mức cao nhất của BMP280, và hai nhiệt độ với độ phân giải 12 bit. Đặt đầu đo thứ hai vào nồi; nó đọc nhiệt độ của bể.
3. Lau khô bên trong bình. Đổ nước khoảng \qty{70}{°C} từ ấm đun và từ vòi vào nồi, và đặt bình đang mở vào đó, ngập đến cổ bình, với nắp đặt hờ phía trên. Sau \qty{15}{min}, khi đầu đo trong bình chỉ cách nhiệt độ của bể không quá \qty{0.5}{K}, dùng miếng vải vặn chặt nắp mà không nhấc bình ra. Đặt vật nặng lên nắp.
4. Thỉnh thoảng khuấy bể, và chờ đến khi đầu đo trong bình khớp với bể trong khoảng \qty{0.2}{K} và áp suất thay đổi ít hơn \qty{0.01}{kPa} trong một phút. Ghi lại nhiệt độ trong bình và áp suất.
5. Làm lạnh bể khoảng \qty{15}{K} bằng nước lạnh, múc bớt nước nóng ra, và lại chờ như ở bước 4. Lấy số đọc ở gần 55, 40, 25 và \qty{10}{°C}, và cuối cùng trong nước đầy đá, được khuấy cho đến khi nó chỉ dưới \qty{0.5}{°C}.
6. Để bình đóng kín qua đêm. Ngày hôm sau, lấy lại số đọc trong nước đá, ở gần \qty{40}{°C} và ở gần \qty{70}{°C}, làm nóng theo từng bước không quá \qty{20}{K}.

Bình được đậy kín khi còn nóng là có chủ ý. BMP280 đọc được từ 30 đến \qty{110}{kPa} [@bosch2021bmp280], và không khí được đậy kín ở áp suất phòng và \qty{20}{°C} sẽ vượt \qty{110}{kPa} ở gần \qty{45}{°C}. Không khí được đậy kín ở \qty{70}{°C} có áp suất bằng hoặc thấp hơn áp suất phòng ở mọi số đọc, và không khí trong phòng ép chặt nắp. Mỗi số đọc cần 10 đến \qty{20}{min}, vì không khí trong bình đạt đến nhiệt độ của bể với hằng số thời gian vài phút, như đầu đo của @sec:tem-equilibrium đã làm trong vài giây.

::: safety
Nước ở \qty{70}{°C} gây bỏng. Đặt nồi trên một cái bàn vững, giữ dây cáp và Arduino xa mép bàn và xa nước, và đóng nắp bằng một miếng vải. Thủy tinh nứt khi nhiệt độ của nó thay đổi nhanh: mỗi lần chỉ thay đổi nhiệt độ của bể không quá \qty{20}{K}, và không bao giờ chuyển bình nóng vào nước đá. Bình kín có áp suất thấp hơn áp suất phòng, nên nắp của nó khó mở; làm ấm bình trong nước ở \qty{60}{°C} thì nắp lại mở được. Không bao giờ dùng dao để nạy nắp.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng đến từ một bình không khí được đậy kín ở \qty{70.0}{°C} và \qty{100.90}{kPa}, với hơi nước của không khí trong phòng ở \qty{20}{°C} và độ ẩm tương đối 50 %, và một bình thủy tinh có thể tích tăng 27 phần triệu cho mỗi kelvin. Mỗi số đọc áp suất có một sai số ngẫu nhiên \qty{0.04}{kPa}, cỡ độ trôi trong lúc không khí ổn định.

| Lần đo | $\theta$ (°C) | $p$ (kPa) |
| --- | --- | --- |
| 1 | 69,8 | 100,87 |
| 1 | 55,2 | 96,55 |
| 1 | 40,3 | 92,29 |
| 1 | 25,1 | 87,78 |
| 1 | 10,4 | 83,48 |
| 1 | 0,3 | 80,27 |
| 2 | 0,2 | 80,23 |
| 2 | 40,1 | 92,16 |
| 2 | 69,9 | 100,90 |

*Phép khớp.* Khớp một đường thẳng với năm số đọc đầu tiên của lần đo 1 bằng phương pháp bình phương tối thiểu. Hệ số góc của nó là \qty{0.2925(9)}{kPa/K}, và các điểm phân tán quanh nó \qty{0.04}{kPa}, bằng sai số ngẫu nhiên. Đường thẳng gặp áp suất bằng không tại $\theta_0 = -275{,}1$ °C. Độ bất định của điểm không đến từ độ bất định của hệ số góc, như trong @sec:tem-absolute-zero, và bằng \qty{0.9}{K}.

*Hơi nước.* Số đọc trong nước đá nằm dưới đường thẳng \qty{0.27}{kPa}, lớn hơn sáu lần độ phân tán (@fig:tem-lab-fit (b)). Không khí trong bình chứa hơi nước, \qty{1.17}{kPa} hơi nước lúc bình được đậy kín. Khi được làm lạnh đến \qty{0.3}{°C}, hơi nước sẽ có \qty{0.93}{kPa}, nhưng hơi nước ở \qty{0.3}{°C} không thể có quá \qty{0.62}{kPa}: phần còn lại ngưng tụ thành sương trên thủy tinh, và áp suất giảm xuống dưới đường thẳng \qty{0.31}{kPa}. Hơi nước của không khí trong bình ngưng tụ dưới khoảng \qty{6}{°C} (@exr:tem-lab-dew), nên năm số đọc trên nhiệt độ đó không bị ảnh hưởng. Phép khớp bỏ qua số đọc trong nước đá.

::: figure fig:tem-lab-fit {fig=t1-01-lab-fit width=1}
Số đọc mô phỏng của @lab:tem-jar-zero. (a) Áp suất của không khí trong bình kín theo nhiệt độ Celsius, với đường thẳng khớp với năm số đọc từ \qty{10}{°C} đến \qty{70}{°C} và kéo dài xuống đến áp suất bằng không tại \qty{-275.1}{°C}; điểm rỗng là số đọc trong nước đá. (b) Mỗi số đọc trừ đi đường thẳng, với các thanh sai số \qty{0.04}{kPa}: lần đo 1 (điểm đặc) và lần đo 2, một ngày sau (điểm rỗng). Các số đọc trong nước đá thấp hơn \qty{0.27}{kPa}, ở nhiệt độ mà hơi nước ngưng tụ.
:::

*Thủy tinh.* Thể tích của bình không cố định. Thủy tinh của nó nở khoảng 9 phần triệu chiều dài cho mỗi kelvin, nên thể tích tăng 27 phần triệu cho mỗi kelvin. Trong nước đá, bình nhỏ hơn \qty{0.19}{\%} so với ở \qty{70}{°C}, và áp suất cao hơn \qty{0.19}{\%} so với trong một bình cứng. Độ cong nhỏ đó làm nghiêng đường thẳng và dời điểm không của nó xuống khoảng \qty{2.7}{K} với các số đọc của bảng (@exr:tem-lab-glass). Với hiệu chỉnh này, điểm không ở $-275{,}1 + 2{,}7 = -272{,}4$ °C.

*Rò khí.* Lần đo 2, một ngày sau, nằm trên đường thẳng của lần đo 1 trong khoảng \qty{0.03}{kPa} ở 40 và \qty{70}{°C}, và số đọc trong nước đá của nó khớp với số đọc của lần đo 1. Vì áp suất trong bình thấp hơn, nếu có rò thì không khí sẽ lọt vào và làm tăng mọi số đọc; trong 14 giờ, nó làm các số đọc tăng ít hơn \qty{0.03}{kPa}. Trong ba giờ của lần đo 1, sự rò khí dời điểm không ít hơn \qty{0.1}{K}.

*Các sai số khác.* DS18B20 chính xác đến \qty{0.5}{K} từ $-10$ đến \qty{85}{°C} [@maxim2019ds18b20]. Một sai số của đầu đo tăng đến \qty{0.5}{K} ở \qty{70}{°C} làm hệ số góc thay đổi 0,7 % và dời điểm không \qty{2.0}{K}; đây là sai số lớn nhất của bài thực hành. Một sai số \qty{0.1}{kPa} ở mọi áp suất dời điểm không \qty{0.3}{K}, và một sai số một phần mười ở độ nở của thủy tinh cũng vậy. Cộng theo căn bậc hai của tổng bình phương với \qty{0.9}{K} của phép khớp, độ bất định là \qty{2.3}{K}.

*Kết quả.* Cái bình cho độ không tuyệt đối tại $\theta_0 = -272{,}4 \pm 2{,}3$ °C. Giá trị này khớp với \qty{-273.15}{°C} trong phạm vi một phần ba độ bất định của nó, và độ bất định của nó nhỏ hơn \qty{3.8}{K} của hai số đọc trong @ex:tem-jar-zero.

*Bài thực hành cho thấy gì.* Một cái bình, một cảm biến áp suất giá ba đô la và một đầu đo tìm ra một nhiệt độ thấp hơn mọi thứ trong bếp 273 kelvin, chính xác đến một phần trăm. Đường thẳng của khí lí tưởng mang các số đọc vượt qua khoảng cách đó. Nhiều số đọc hơn thu hẹp dải của @fig:tem-jar-extrapolate một chút, nhưng phần lợi chủ yếu đến từ độ chụm của mỗi số đọc: hai điểm đầu mút xác định hệ số góc, như @exr:tem-lab-two-point cho thấy. Cái bình là một nhiệt kế khí giống như nhiệt kế của @sec:tem-gas-thermometer, với các sai số của nó: hơi nước là một chất khí không giữ nguyên là chất khí, và bầu thay đổi thể tích. Một đầu đo tốt hơn, được kiểm tra tại một điểm cố định thứ hai, là bước tiếp theo (@exr:tem-lab-probe).
