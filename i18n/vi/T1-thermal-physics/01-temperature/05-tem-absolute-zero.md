---
title: Độ không tuyệt đối và kelvin
source: content/T1-thermal-physics/01-temperature/05-tem-absolute-zero.md
source_hash: "d2d4c528"
translator: agent
reviewed_by: ""
---

Phần Dự đoán của chương này đã yêu cầu bạn vẽ một đường thẳng đi qua hai số đọc của một bình kín và kéo nó xuống đến áp suất bằng không. Mục này vẽ đường thẳng đó, tìm chỗ nó gặp không, và theo dõi ý tưởng này từ thang của Kelvin năm 1848 đến kelvin ngày nay.

## Đường thẳng đi qua hai số đọc

Giữ một chất khí ở thể tích cố định và thay đổi nhiệt độ của nó. Trên thang khí lí tưởng của @sec:tem-gas-thermometer, áp suất tỉ lệ với $T$, nên trên mọi thang có cùng bước, như thang Celsius, áp suất là một đường thẳng theo số đọc. Trong những năm 1840, Henri Victor Regnault đã đo rất cẩn thận đường thẳng này cho không khí. Giữa nước đá đang tan và nước đang sôi, áp suất của không khí tăng lên 1,366 lần, gần như như nhau với mọi chất khí mà ông thử.

Hãy vẽ đường thẳng cho ba bầu khí với các lượng khí nạp khác nhau (@fig:tem-absolute-zero). Mỗi đường thẳng có hệ số góc riêng, vì mỗi bầu chứa một lượng khí khác nhau. Kéo mỗi đường thẳng xuống quá khoảng của các phép đo. Cả ba đạt áp suất bằng không tại một điểm, \qty{-273.15}{°C}. Điểm này không phụ thuộc vào lượng khí nạp, cũng không phụ thuộc vào chất khí, miễn là áp suất thấp.

::: figure fig:tem-absolute-zero {fig=t1-01-absolute-zero width=0.8 interactive=tem-zero}
Áp suất của ba lượng khí nạp của một chất khí ở thể tích cố định theo nhiệt độ Celsius. Các phần nét liền trải trên khoảng của các phép đo, từ \qty{0}{°C} đến \qty{100}{°C}. Các phần nét đứt kéo dài các đường thẳng xuống dưới. Cả ba đường thẳng gặp áp suất bằng không tại \qty{-273.15}{°C}. Một chất khí thực ngưng tụ trước khi đạt đến điểm đó.
:::

::: definition def:tem-absolute-zero (Độ không tuyệt đối)
**Độ không tuyệt đối** là nhiệt độ $T = 0$ của thang khí lí tưởng, tại đó áp suất của một khí lí tưởng ở thể tích cố định sẽ giảm về không. Nó bằng \qty{-273.15}{°C}.
:::

Không chất khí nào đạt đến độ không tuyệt đối. Mọi chất khí thực đều ngưng tụ thành chất lỏng trên đường đi, và đường thẳng của @fig:tem-absolute-zero thôi là một đường thẳng từ lâu trước khi đến không. Độ không tuyệt đối là một giới hạn của thang đo, không phải một trạng thái mà một vật đạt đến. Chương 14 cho nó một ý nghĩa không cần đến chất khí: trạng thái có năng lượng thấp nhất, với các phân tử đứng yên nhất mà vật lí lượng tử cho phép. Các phòng thí nghiệm đã làm lạnh nguyên tử xuống dưới một nanokelvin, nhưng chưa bao giờ đến không.

## Độ không tuyệt đối từ hai số đọc

Cái bình trong phần Dự đoán là một nhiệt kế khí với một đồng hồ đo rẻ tiền. Hai số đọc cho một đường thẳng, và đường thẳng cho độ không tuyệt đối.

::: example ex:tem-jar-zero (Độ không tuyệt đối từ một bình kín)
Một bình thủy tinh kín chứa không khí có số đọc $p_1 = \qty{100.0}{kPa}$ trong nước đá đang tan ở $\theta_1 = \qty{0.0}{°C}$, và $p_2 = \qty{136.6}{kPa}$ trong nước đang sôi ở $\theta_2 = \qty{100.0}{°C}$. Tìm nhiệt độ Celsius $\theta_0$ tại đó đường thẳng đi qua hai số đọc gặp áp suất bằng không.

*Đường thẳng.* Hệ số góc của đường thẳng là $(p_2 - p_1)/(\theta_2 - \theta_1) = \qty{0.366}{kPa/K}$. Từ số đọc thứ nhất, áp suất giảm một lượng $p_1$ khi nhiệt độ giảm một lượng bằng $p_1$ chia cho hệ số góc.

*Giải.*
$$ \theta_0 = \theta_1 - p_1 \frac{\theta_2 - \theta_1}{p_2 - p_1} = \qty{-273.2}{°C} . $$
*Kiểm tra.* Áp suất tăng 36,6 % giá trị của nó ở \qty{0}{°C} trên 100 kelvin, nên nó giảm về không sau $100/0{,}366 = 273$ kelvin dưới \qty{0}{°C}.
:::

Con số này tốt đến đâu? Một đồng hồ đo rẻ tiền đọc được đến khoảng \qty{0.3}{kPa}. Một thay đổi nhỏ của $p_1$ làm $\theta_0$ dịch $-10{,}2$ kelvin cho mỗi kilôpascal, và một thay đổi nhỏ của $p_2$ làm nó dịch $+7{,}5$ kelvin cho mỗi kilôpascal (math3:P1). Các sai số \qty{0.3}{kPa} ở mỗi số đọc, độc lập với nhau, cộng theo căn của tổng bình phương thành một độ bất định
$$ 0.3 \times \sqrt{10.2^2 + 7.5^2} = 3.8 $$
kelvin. Vậy cái bình cho $\theta_0 = -273 \pm 4$ °C. Phép ngoại suy này dài: đường thẳng chạy 273 kelvin quá các số đọc chỉ trải trên 100 kelvin. Một sai số nhỏ của hệ số góc trở thành một sai số lớn tại không. @fig:tem-jar-extrapolate cho thấy dải các đường thẳng mà các số đọc cho phép. Bài thực hành của phần 2 dùng nhiều số đọc hơn để thu hẹp dải đó.

::: figure fig:tem-jar-extrapolate {fig=t1-01-jar-extrapolate width=0.8}
Hai số đọc của @ex:tem-jar-zero với các thanh sai số \qty{0.3}{kPa}, đường thẳng đi qua chúng, cùng đường dốc nhất và đường thoải nhất đi qua các thanh sai số. Đường dốc nhất gặp áp suất bằng không ở khoảng \qty{-268}{°C} và đường thoải nhất ở khoảng \qty{-279}{°C}. Số đọc mô phỏng.
:::

## Thang của Kelvin

Năm 1848 William Thomson, sau này là Lord Kelvin, đề xuất một thang có điểm không tại chỗ đường thẳng của nhiệt kế không khí gặp áp suất bằng không [@thomson1848]. Với hệ số 1,366 của Regnault, điểm đó ở $-100/0{,}366$, khoảng \qty{-273}{°C}. Thomson không muốn một thang gắn với không khí. Ông xây dựng thang của mình trên hiệu suất của một động cơ hoàn hảo, như Chương 7 làm, và trong những năm 1850 ông và Joule đã chỉ ra rằng nó khớp với nhiệt kế không khí sai khác một hiệu chỉnh nhỏ. Nhiệt độ của phần còn lại của cuốn sách này là nhiệt độ của Thomson.

Đơn vị của thang đó đã có ba định nghĩa. Năm 1954, Hội nghị toàn thể về Cân đo lần thứ 10 ấn định nhiệt độ của điểm ba của nước đúng bằng \qty{273.16}{K}. Con số này làm cho một bước của thang mới bằng một bước của thang Celsius, khi đó được xác định bởi nước đá đang tan và nước đang sôi. Năm 1967 đơn vị này có tên hiện nay, kelvin, với kí hiệu K và không có dấu độ. Từ ngày 20 tháng 5 năm 2019, kelvin dựa trên một hằng số của tự nhiên: hằng số Boltzmann có giá trị chính xác $k_\mathrm{B} = \const{k_B}$ [@bipm2019]. Một kelvin là độ thay đổi nhiệt độ làm năng lượng nhiệt $k_\mathrm{B} T$ thay đổi một lượng bằng giá trị của $k_\mathrm{B}$ tính theo jun. Phần 2 của chương này giải thích năng lượng đó là gì. Điểm ba của nước bây giờ là một giá trị đo được, \qty{273.16}{K} với độ bất định khoảng \qty{0.1}{mK}.

Thang Celsius ngày nay được định nghĩa từ kelvin, không phải từ nước đá và nước đang sôi.

::: definition def:tem-celsius (Nhiệt độ Celsius)
Nhiệt độ Celsius $\theta$ của một vật là nhiệt độ nhiệt động lực học $T$ của nó trừ đi \qty{273.15}{K}:
$$ \theta = T - \qty{273.15}{K} . $$ {#eq:tem-celsius}
:::

Một bước một độ Celsius là một bước một kelvin. Nước đá đang tan ở một atmôtphe tiêu chuẩn cách \qty{0}{°C} không quá vài milikelvin, và nước sôi ở khoảng \qty{99.97}{°C}, cả hai giá trị bây giờ đều là đo được, không phải được định nghĩa. Thang Fahrenheit được định nghĩa từ thang Celsius: một số đọc theo độ Fahrenheit là $1{,}8\,\theta + 32$ với $\theta$ tính theo độ Celsius. @fig:tem-three-scales đặt ba thang cạnh nhau.

::: figure fig:tem-three-scales {fig=t1-01-three-scales width=1}
Các thang kelvin, Celsius và Fahrenheit đặt cạnh nhau, với độ không tuyệt đối, điểm sôi của nitơ lỏng, điểm ba của nước, nhiệt độ của cơ thể người và điểm sôi của nước ở một atmôtphe tiêu chuẩn.
:::

Tỉ số của hai nhiệt độ chỉ có nghĩa trên thang kelvin. Một ngày \qty{20}{°C} không nóng gấp đôi một ngày \qty{10}{°C}: tỉ số nhiệt độ của chúng là $293{,}15/283{,}15 = 1{,}035$. Một hiệu nhiệt độ có cùng ý nghĩa trên thang kelvin và thang Celsius, và cuốn sách này viết hiệu nhiệt độ theo kelvin.

## Thang nhiệt độ quốc tế

Một nhiệt kế khí chậm và khó dùng. Các phòng thí nghiệm và nhà máy cần một thang mà phòng thí nghiệm tốt nào cũng thực hiện được bằng các cảm biến bạch kim và vài bình kim loại tinh khiết. **Thang nhiệt độ quốc tế** 1990, ITS-90, chính là thang đó [@prestonthomas1990]. Nó gán các nhiệt độ chính xác cho mười bảy điểm cố định, như các điểm ba của hiđrô (\qty{13.8033}{K}), neon, ôxi, argon, thủy ngân và nước (\qty{273.16}{K}), điểm nóng chảy của gali, và các điểm đông đặc của indi, thiếc, kẽm, nhôm, bạc (\qty{1234.93}{K}), vàng và đồng. Giữa các điểm cố định, nó chỉ định dụng cụ và công thức. Từ \qty{13.8033}{K} đến điểm đông đặc của bạc, dụng cụ là một nhiệt kế điện trở bạch kim với các hàm tham chiếu cố định. Trên điểm của bạc, đó là bức xạ của một vật nóng, theo định luật Planck. Dưới \qty{13.8}{K}, đó là áp suất hơi bão hòa của heli và một nhiệt kế khí heli.

Các giá trị của ITS-90 là các phép đo tốt nhất của nhiệt độ nhiệt động lực học vào năm 1990. Các phép đo sau này, bằng nhiệt kế khí âm học và các nhiệt kế khí khác, cho thấy ITS-90 khác $T$ vài milikelvin gần nhiệt độ phòng và nhiều hơn ở hai đầu. Kelvin năm 2019 cho phép một phòng thí nghiệm đo $T$ trực tiếp, không cần các điểm cố định, nhưng với hầu hết công việc ITS-90 vẫn là thang thực dụng. Một cảm biến bạch kim trong nhà máy được hiệu chuẩn theo nó, và đường cong IEC của @ex:tem-pt100 xấp xỉ hàm tham chiếu của nó.

::: check chk:tem-absolute-zero
1. Một lốp xe chứa không khí ở \qty{20}{°C} và \qty{300}{kPa}, đo từ áp suất bằng không. Trên một con đường nóng, không khí nóng lên đến \qty{50}{°C} với thể tích gần như không đổi. Tìm áp suất mới.
2. Đổi \qty{77}{K}, điểm sôi của nitơ, ra độ Celsius và ra độ Fahrenheit.
3. Trong @ex:tem-jar-zero, độ bất định của $\theta_0$ phụ thuộc nhiều hơn vào số đọc nào, $p_1$ hay $p_2$? Vì sao?
4. Từ năm 2019, điểm ba của nước có còn đúng bằng \qty{273.16}{K} không? Thay vào đó cái gì là chính xác?
:::
