---
title: Bài tập
source: content/T1-thermal-physics/02-the-ideal-gas/exercises.md
source_hash: "d8c3dc45"
translator: agent
reviewed_by: ""
---

## Các định luật chất khí

::: exercise exr:gas-predict-check {level=1 kind=computation}
Hãy xem lại các câu trả lời bạn đã ghi cho @fig:gas-predict. (a) Số đọc bạn đoán ở \qty{-5}{°C} lệch bao nhiêu so với \qty{183}{kPa} của @ex:gas-tyre? (b) Bạn có đặt số chỉ đồng hồ ở \qty{0}{°C} gần số không không? (c) Đồng hồ của lốp sẽ chỉ số không ở nhiệt độ Celsius nào, nếu không khí vẫn là chất khí và thể tích không đổi?
:::

::: exercise exr:gas-warm-syringe {level=1 kind=computation}
Một xilanh có pit-tông chạy tự do chứa \qty{30.0}{mL} không khí ở \qty{20}{°C}. Bịt đầu ra lại rồi nhúng xilanh vào nồi nước ở \qty{80}{°C}. Không khí bên trong vẫn giữ áp suất của phòng. (a) Tìm thể tích không khí khi nó đã nóng bằng nước. (b) Thể tích tăng thêm bao nhiêu phần, còn nhiệt độ Celsius tăng thêm bao nhiêu phần?
:::

::: exercise exr:gas-syringe-data {level=3 kind=computation}
Một học sinh nối đầu ra của xilanh với cảm biến áp suất bằng một ống ngắn. Ở \qty{22}{°C}, em đẩy pit-tông vào thật chậm, từ \qty{60}{mL} đến \qty{20}{mL}. @fig:gas-exr-syringe cho thấy các số đọc. (a) Tính $pV$ cho mỗi số đọc, với $V$ là số đọc trên thang chia của xilanh. Tích này có không đổi không? (b) Ống và cảm biến còn chứa một ít không khí, thể tích $V_0$, mà thang chia không tính tới. Chứng tỏ rằng khi đó đồ thị của $1/p$ theo $V$ là đường thẳng, rồi tìm $V_0$ từ các số đọc. (c) Tìm lượng không khí trong xilanh và ống.
:::

::: figure fig:gas-exr-syringe {fig=t1-02-exr-syringe width=0.8}
Áp suất không khí trong xilanh bịt kín theo số đọc trên thang chia, cho @exr:gas-syringe-data. Các số đọc là \qty{101.2}{kPa} ở \qty{60}{mL}, \qty{120.9}{kPa} ở \qty{50}{mL}, \qty{149.5}{kPa} ở \qty{40}{mL}, \qty{196.2}{kPa} ở \qty{30}{mL} và \qty{285.2}{kPa} ở \qty{20}{mL}. Số đọc mô phỏng.
:::

::: exercise exr:gas-cycle {level=2 kind=computation}
Một lượng khí cố định đi một vòng theo đường trên @fig:gas-exr-cycle. Tại A, khí có \qty{100}{kPa}, \qty{2.0}{L} và \qty{300}{K}. Từ A đến B, khí được làm lạnh ở áp suất không đổi cho tới \qty{1.0}{L}. Từ B đến C, khí được làm nóng ở thể tích không đổi cho tới \qty{200}{kPa}. Từ C, khí theo một đường cong trở về A. (a) Tìm nhiệt độ tại B và tại C. (b) Chứng tỏ rằng đường cong từ C đến A có thể là một đường đẳng nhiệt. (c) Tìm lượng khí.
:::

::: figure fig:gas-exr-cycle {fig=t1-02-exr-cycle width=0.8}
Đường đi của một lượng khí cố định trên giản đồ $p$-$V$, cho @exr:gas-cycle. A ở \qty{100}{kPa} và \qty{2.0}{L}, B ở \qty{100}{kPa} và \qty{1.0}{L}, còn C ở \qty{200}{kPa} và \qty{1.0}{L}. Một đường cong dẫn từ C về A.
:::

## Định luật khí lí tưởng

::: exercise exr:gas-room {level=1 kind=computation}
Một căn phòng dài \qty{5.0}{m}, rộng \qty{4.0}{m} và cao \qty{2.5}{m}. Không khí trong phòng ở \qty{20}{°C} và \qty{101.3}{kPa}. (a) Tìm khối lượng không khí trong phòng. (b) Tìm số phân tử.
:::

::: exercise exr:gas-cylinder {level=2 kind=computation}
Một bình thép \qty{10}{L} chứa ôxi ở \qty{15}{MPa} và \qty{20}{°C}. (a) Coi ôxi là khí lí tưởng, tìm lượng chất và khối lượng ôxi, với $M = \qty{32.0}{g/mol}$. (b) Ở \qty{101.3}{kPa} và \qty{20}{°C}, lượng ôxi này chiếm thể tích bao nhiêu? (c) Vì sao các kết quả này kém chắc chắn hơn kết quả của @exr:gas-room?
:::

::: exercise exr:gas-molar-mass {level=2 kind=computation}
Một bình \qty{0.500}{L} được nạp đầy một chất khí ở \qty{20}{°C} và \qty{101.3}{kPa}. Khí trong bình nặng \qty{0.0831}{g}. (a) Tìm khối lượng mol của khí. (b) Đó là khí gì? (c) Vì sao cách làm này kém chính xác với chất khí ở gần điểm ngưng tụ?
:::

::: exercise exr:gas-units {level=1 kind=computation}
(a) Chứng tỏ rằng tích $pV$ có đơn vị của năng lượng. (b) Tìm $pV$ cho một mol khí lí tưởng ở \qty{300}{K}. (c) Các nhà hóa học thường cho áp suất theo atmôtphe tiêu chuẩn, \qty{101.325}{kPa}, và thể tích theo lít. Tìm $R$ theo lít nhân atmôtphe cho mỗi mol và mỗi kelvin.
:::

## Áp suất từ các phân tử

::: exercise exr:gas-mean-squares {level=1 kind=computation}
Năm phân tử có các tốc độ 200, 400, 400, 600 và \qty{800}{m/s}. (a) Tìm tốc độ trung bình. (b) Tìm căn bậc hai của trung bình các bình phương tốc độ. (c) Giá trị nào lớn hơn? Có phải lúc nào cũng vậy không?
:::

::: exercise exr:gas-hit-count {level=2 kind=estimation}
Với không khí trong phòng, hãy ước lượng số phân tử va vào mỗi xentimét vuông của thành trong mỗi giây. Lấy $2{,}5 \times 10^{25}$ phân tử trong mỗi mét khối, và cho rằng một nửa số đó chuyển động về phía thành. Mỗi phân tử ấy có thành phần vận tốc vuông góc với thành bằng $\sqrt{\overline{v^2}/3}$, với $\sqrt{\overline{v^2}} = \qty{502}{m/s}$. So sánh với giá trị chính xác ở @sec:gas-kinetic-pressure, $2{,}9 \times 10^{23}$.
:::

::: exercise exr:gas-flat-gas {level=3 kind=derivation}
Nguyên tử nằm trên một mặt phẳng có thể chạy tự do dọc theo mặt ấy, như chất khí hai chiều. Xét $N$ nguyên tử như vậy, khối lượng $m$, trên hình vuông cạnh $L$ có tường chắn ở các cạnh. (a) Tìm lực trung bình mà một nguyên tử tác dụng lên một cạnh. (b) Tìm lực của tất cả nguyên tử lên mỗi đơn vị chiều dài cạnh. Đó là áp suất trong hai chiều. Viết nó theo $N$, $m$, $L^2$ và $\overline{v^2}$.
:::

## Nhiệt độ và tốc độ của các phân tử

::: exercise exr:gas-rms-match {level=1 kind=computation}
Ở nhiệt độ nào thì các phân tử ôxi, $M = \qty{32.00}{g/mol}$, có tốc độ căn quân phương bằng các phân tử hiđrô, $M = \qty{2.016}{g/mol}$, ở \qty{300}{K}?
:::

::: exercise exr:gas-room-energy {level=2 kind=computation}
(a) Các phân tử không khí trong căn phòng của @exr:gas-room chuyển động từ chỗ này sang chỗ khác. Tìm tổng động năng của chuyển động ấy, ở \qty{101.3}{kPa}. (b) Lò sưởi làm ấm phòng từ 15 lên \qty{22}{°C}. Một phần không khí thoát ra qua khe hở quanh cửa, nên áp suất giữ nguyên. Năng lượng ở câu (a) có thay đổi không?
:::

::: exercise exr:gas-helium-escape {level=2 kind=computation}
(a) Tìm $v_\mathrm{rms}$ của nguyên tử heli, $M = \qty{4.003}{g/mol}$, ở đỉnh khí quyển, nơi nhiệt độ là \qty{1000}{K}. (b) So sánh với tốc độ thoát của Trái Đất, \qty{11.2}{km/s}, và của Mặt Trăng, \qty{2.4}{km/s}. (c) Trái Đất liên tục sinh ra heli khi urani và thori phân rã trong đất đá. Vậy mà không khí chỉ chứa 5 phần triệu heli. Vì sao?
:::

## Hỗn hợp khí và khí thực

::: exercise exr:gas-nitrox {level=1 kind=computation}
Thợ lặn thường thở nitrox, hỗn hợp gồm 32 % ôxi và 68 % nitơ tính theo số phân tử. Lấy giới hạn áp suất riêng phần của ôxi là \qty{140}{kPa}, và $\rho g = \qty{10.1}{kPa/m}$. (a) Tìm độ sâu lớn nhất khi thở nitrox. (b) Tìm độ sâu đó khi thở không khí, có 20,95 % ôxi. (c) Nitrox ít nitơ hơn không khí. Thợ lặn được lợi gì từ điều đó?
:::

::: exercise exr:gas-dew-point {level=2 kind=computation}
Không khí trong một căn phòng ở \qty{25}{°C} có độ ẩm tương đối 60 %. Áp suất hơi bão hòa của nước là \qty{3.17}{kPa} ở \qty{25}{°C}, và 1,71; 1,82; 1,94 và \qty{2.06}{kPa} ở 15, 16, 17 và \qty{18}{°C}. (a) Tìm áp suất riêng phần của hơi nước. (b) Tìm điểm sương. (c) Trong phòng này, cốc nước lạnh ở \qty{10}{°C} có bị mờ hơi nước bên ngoài không?
:::

::: exercise exr:gas-co2-volume {level=2 kind=computation}
Hệ số virial thứ hai của cacbon điôxit ở \qty{0}{°C} là \qty{-149}{cm^3/mol} [@dymond1980]. (a) Tìm thể tích của một mol cacbon điôxit ở \qty{0}{°C} và \qty{500}{kPa} từ định luật khí lí tưởng, và với hiệu chỉnh $V = RT/p + B$. (b) Tìm $Z$. (c) Ở áp suất này, bình chứa được nhiều cacbon điôxit hơn mức định luật khí lí tưởng cho bao nhiêu phần?
:::

## Bài thực hành với xilanh

::: exercise exr:gas-lab-two-readings {level=1 kind=data}
Tìm $V_\mathrm{d}$ chỉ từ số đọc đầu và số đọc cuối trong bảng của @lab:gas-syringe-count, dùng định luật Boyle có tính thể tích ẩn. So sánh với kết quả khớp cả sáu số đọc.
:::

::: exercise exr:gas-lab-bottle {level=2 kind=data}
Lần này, xilanh của @lab:gas-syringe-count, ở \qty{10}{mL} và \qty{100.80}{kPa}, được nối bằng một ống ngắn với một bình kín có cảm biến áp suất. Khi kéo pit-tông ra tới \qty{60}{mL}, cảm biến chỉ \qty{91.80}{kPa}. (a) Tìm thể tích của bình và ống. (b) Mỗi số đọc áp suất có sai số ngẫu nhiên \qty{0.02}{kPa}. Tìm độ bất định của thể tích. (c) Một xilanh \qty{10}{mL} có làm tốt được như vậy không?
:::

::: exercise exr:gas-lab-hand {level=3 kind=data}
Ở số đọc \qty{60}{mL} trong @lab:gas-syringe-count, một học sinh cầm thân xilanh trong tay, làm không khí bên trong ấm thêm \qty{2}{K}. (a) Áp suất tăng bao nhiêu? (b) Đọc sai thang chia bao nhiêu thì áp suất thay đổi chừng ấy? So sánh với sai số ngẫu nhiên \qty{0.15}{mL}.
:::
