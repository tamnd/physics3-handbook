---
title: Bài tập
source: content/T1-thermal-physics/14-statistics/exercises.md
source_hash: "50221d33"
translator: agent
reviewed_by: ""
---

## Đếm

::: exercise exr:stt-six-coins {level=1 kind=computation}
Tung sáu đồng xu. (a) Có bao nhiêu trạng thái vi mô? (b) Tìm số trạng thái vi mô có ba mặt ngửa và xác suất của nó. (c) Tìm xác suất có từ năm mặt ngửa trở lên.
:::

::: exercise exr:stt-dice {level=1 kind=context}
Trong nhiều trò chơi trên bàn, tổng của hai con xúc xắc quyết định bạn đi bao xa. (a) Hai con xúc xắc có bao nhiêu trạng thái vi mô? (b) Tìm số trạng thái vi mô của các tổng 2, 7 và 9. Tổng nào dễ gặp nhất? (c) Một câu đố cũ của dân cờ bạc dùng ba con xúc xắc. Tổng 9 có thể tạo bởi sáu bộ số, chẳng hạn 1, 2, 6, và tổng 10 cũng thế. Vậy mà 10 ra nhiều hơn một chút. Hãy đếm trạng thái vi mô của cả hai và giải thích vì sao.
:::

::: exercise exr:stt-deck {level=2 kind=estimation}
Bạn xáo kĩ một cỗ bài 52 lá. (a) Ước lượng số thứ tự mà các lá bài có thể nằm. Dùng *công thức Stirling*, $\ln N! \approx N\ln N - N + \tfrac12\ln(2\pi N)$. (b) Giả sử tám tỉ người, mỗi người xáo một cỗ bài mỗi giây một lần kể từ khi Vũ trụ bắt đầu, cách đây $4{,}4 \times 10^{17}$ giây. Bao nhiêu phần của các thứ tự đã xuất hiện? (c) Việc xáo bài làm entropy của cỗ bài tăng bao nhiêu? So sánh nó với phần entropy mà cỗ bài nhận được nếu \qty{1}{J} nhiệt truyền vào nó từ tay bạn ở \qty{300}{K}.
:::

::: exercise exr:stt-fluctuation {level=2 kind=estimation}
Ở \qty{20}{°C} và \qty{1}{atm}, một mét khối không khí chứa $2{,}5 \times 10^{25}$ phân tử. Hãy hình dung một khối lập phương nhỏ ở đâu đó trong không khí, rồi cắt nó thành hai nửa bằng một bức tường tưởng tượng. (a) Có bao nhiêu phân tử trong khối nếu cạnh của nó là \qty{1}{µm}, và số phân tử trong một nửa thường lệch khỏi giá trị trung bình bao nhiêu phần trăm? (b) Trả lời như thế với cạnh \qty{10}{nm}. (c) Với cạnh nào thì độ lệch lên tới \qty{0.1}{\%}? (d) Ánh sáng xanh lam có bước sóng khoảng \qty{0.45}{µm}. Nó bị tán xạ ở những chỗ không khí hơi quá đặc hoặc hơi quá loãng. Bầu trời sẽ trông thế nào nếu không khí đều tuyệt đối?
:::

## Entropy

::: exercise exr:stt-mixing {level=2 kind=derivation}
Trong đồng thau nóng, các nguyên tử đồng và kẽm nằm ở các chỗ của cùng một tinh thể, không theo trật tự nào. Lấy $N$ nguyên tử mỗi loại trên $2N$ chỗ. (a) Có bao nhiêu cách xếp chúng, nếu các nguyên tử cùng loại giống hệt nhau? (b) Dùng công thức Stirling chứng tỏ rằng với $N$ lớn, *entropy trộn* này là $2Nk_\mathrm{B}\ln 2$. (c) Tìm giá trị của nó khi có tổng cộng một mol nguyên tử. (d) Nó bằng bao nhiêu nếu mọi nguyên tử đều là đồng? Dựa vào đó, hãy cho biết vì sao entropy chẳng thay đổi gì khi bạn mở cửa giữa hai căn phòng có cùng một thứ không khí.
:::

::: exercise exr:stt-two-small-solids {level=1 kind=computation}
Hai chất rắn Einstein, mỗi cái có hai dao động tử, chia nhau bốn lượng tử. (a) Lập bảng $q_\mathrm{A}$, $\Omega_\mathrm{A}$, $\Omega_\mathrm{B}$ và tích của chúng. (b) Kiểm tra tổng các tích bằng @eq:stt-einstein cho một chất rắn duy nhất có bốn dao động tử. (c) Tìm xác suất để phép chia là đều, và xác suất để chất rắn A không giữ gì. (d) Lúc đầu A không có gì. Bạn có nói rằng nhiệt nhất định phải truyền sang A không?
:::

::: exercise exr:stt-solid-heat {level=2 kind=data}
(a) Từ @eq:stt-solid, chứng tỏ rằng một mol chất rắn Einstein có $3N_\mathrm{A}$ dao động tử có nhiệt dung
$$ C = 3R\,\frac{x^2 e^x}{(e^x - 1)^2} , \qquad x = \frac{\varepsilon}{k_\mathrm{B}T} . $$
(b) Với đồng, lấy $\varepsilon/k_\mathrm{B} = \qty{240}{K}$. Tìm $C$ ở 100 và \qty{200}{K}. Các bảng số cho 16,0 và \qty{22.6}{J/(mol.K)} [@chase1998]. (c) Trung bình một dao động tử giữ bao nhiêu lượng tử ở \qty{300}{K}, và ở \qty{30}{K}? (d) Liên kết trong kim cương cứng và nguyên tử của nó nhẹ. $\varepsilon$ của nó lớn hơn hay nhỏ hơn của đồng? Điều này cho biết gì về nhiệt dung của nó trong phòng bạn?
:::

::: exercise exr:stt-magnets {level=3 kind=derivation}
Một tinh thể có $N$ nam châm tí hon trong một từ trường. Mỗi nam châm chỉ theo chiều của từ trường với năng lượng 0, hoặc ngược chiều với năng lượng $\varepsilon$. Gọi $n$ là số nam châm ngược chiều. (a) Viết $\Omega$ và năng lượng $U$. (b) Lật thêm một nam châm nữa và chứng tỏ rằng
$$ \frac1T = \frac{k_\mathrm{B}}{\varepsilon}\ln\frac{N - n}{n} $$
khi các số là lớn. (c) Giải nó theo $n/N$. Bao nhiêu phần chỉ ngược chiều từ trường khi gần không độ tuyệt đối, và bao nhiêu phần khi $k_\mathrm{B}T$ lớn hơn $\varepsilon$ rất nhiều? (d) Bằng các xung sóng vô tuyến, người ta có thể lật hơn một nửa số nam châm cho ngược chiều từ trường. Khi đó công thức nói gì về nhiệt độ? Một tinh thể như thế chạm vào một vật bình thường. Nhiệt truyền theo chiều nào?
:::

## Tốc độ của các phân tử

::: exercise exr:stt-helium {level=1 kind=computation}
Một quả bóng bay chứa heli, $M = \qty{4.003}{g/mol}$, ở \qty{300}{K}. (a) Tìm tốc độ dễ gặp nhất, tốc độ trung bình và tốc độ căn quân phương của các nguyên tử. (b) Ở nhiệt độ nào thì heli có cùng các tốc độ như nitơ ở \qty{300}{K}? (c) Bao nhiêu phần các nguyên tử nhanh hơn \qty{2.23}{km/s}?
:::

::: exercise exr:stt-name-the-gas {level=1 kind=data}
@fig:stt-exr-gases cho phân bố tốc độ trong bốn khí hiếm ở \qty{300}{K}. (a) Đọc tốc độ dễ gặp nhất của mỗi đường và tìm khối lượng mol. (b) Gọi tên các khí. (c) Đường nào có đỉnh cao nhất? Giải thích mà không dùng công thức.
:::

::: figure fig:stt-exr-gases {fig=t1-14-exr-gases width=0.9}
Tốc độ trong bốn khí hiếm ở \qty{300}{K}, cho @exr:stt-name-the-gas.
:::

::: exercise exr:stt-tail-derive {level=3 kind=derivation}
(a) Với $u = v/v_\mathrm{p}$, chứng tỏ rằng phân bố Maxwell-Boltzmann trở thành $\frac{4}{\sqrt\pi}u^2e^{-u^2}$, trong đó không còn chất khí nào và không còn nhiệt độ. (b) Lấy tích phân từng phần từ $u$ tới vô cùng và dẫn ra @eq:stt-tail. (c) Với $u$ lớn, hàm sai số có $\operatorname{erfc}(u) \approx e^{-u^2}/(u\sqrt\pi)$. Tìm một công thức ngắn cho $F$, và thử nó ở $u = 4$.
:::

::: exercise exr:stt-reaction {level=2 kind=estimation}
Người nấu bếp và nhà hoá học có một quy tắc: gần nhiệt độ phòng, nhiều phản ứng chạy nhanh khoảng gấp đôi khi ấm thêm \qty{10}{K}. Giả sử một phản ứng chỉ xảy ra khi một va chạm mang tới năng lượng $E$, và tốc độ phản ứng tỉ lệ với thừa số Boltzmann $e^{-E/(k_\mathrm{B}T)}$. (a) $E$ nào làm tốc độ phản ứng tăng gấp đôi từ 300 lên \qty{310}{K}? Viết nó theo electronvôn, và so sánh với $k_\mathrm{B}T$. (b) Thừa số Boltzmann ở \qty{300}{K} bằng bao nhiêu? (c) Sữa chua đi trong một ngày ở \qty{25}{°C}. Nó giữ được bao lâu trong tủ lạnh ở \qty{4}{°C}, nếu cùng $E$ ấy đúng cho nó?
:::

## Chùm nguyên tử và hạt cườm

::: exercise exr:stt-drum {level=1 kind=computation}
Một cái trống có $L = \qty{0.25}{m}$ và các rãnh quấn một góc $\varphi = 6{,}0°$. Heli, $M = \qty{4.003}{g/mol}$, đi ra từ một bình ở \qty{300}{K}. (a) Đỉnh phía sau trống nằm ở tốc độ nào? (b) Khi đó trống phải quay bao nhiêu vòng trong một phút? (c) Các rãnh cho một nguyên tử lọt qua nếu góc lệch không quá $0{,}30°$. Ở tốc độ quay này, những tốc độ nào lọt qua? (d) Bình được làm lạnh xuống \qty{75}{K}. Bây giờ đỉnh nằm ở bao nhiêu vòng trong một phút?
:::

::: exercise exr:stt-stern {level=2 kind=derivation}
Năm 1920, Otto Stern đo tốc độ của các nguyên tử bạc, $M = \qty{107.9}{g/mol}$, rời khỏi một sợi dây nóng. Ông tìm được khoảng \qty{650}{m/s}. Ông coi bạc ở đúng điểm nóng chảy của nó, \qty{961}{°C} [@toennies2011]. (a) Tìm tốc độ căn quân phương trong một chất khí bạc ở nhiệt độ này. Kết quả của ông lệch bao nhiêu? (b) Trong một chùm, các tốc độ phân bố như $v^3e^{-v^2/v_\mathrm{p}^2}$. Chứng tỏ rằng động năng trung bình của các nguyên tử trong chùm là $2k_\mathrm{B}T$. (c) Tìm tốc độ căn quân phương trong chùm, và so với kết quả của ông. (d) Một chất khí rò qua một lỗ nhỏ vào chân không, và không có nhiệt truyền vào. Phần khí ở lại ấm lên hay lạnh đi?
:::

::: exercise exr:stt-exponent {level=2 kind=data}
Số mũ của $v$ trong @eq:stt-beam có đúng là bốn, như phép đếm nói không? Giả sử cường độ thay đổi như $v^n e^{-v^2/v_\mathrm{p}^2}$. (a) Chứng tỏ rằng với $y = v/v_\mathrm{m}$, đường cong là
$$ \frac{I}{I_\mathrm{m}} = \left(y^2e^{1 - y^2}\right)^{n/2} . $$
(b) Lần đo 57 của Miller và Kusch có $I = 4{,}77$ ở $y = 0{,}477$ và $I = 7{,}84$ ở $y = 1{,}514$, với $I_\mathrm{m} = 20$. Tìm $n$ từ mỗi điểm. (c) Điểm thứ nhất sẽ là bao nhiêu nếu $n = 3$, và nếu $n = 5$? (d) Vì sao một điểm ở gần $y = 1$ không cho biết gì về $n$?
:::

::: exercise exr:stt-tray {level=2 kind=estimation}
Các hạt cườm của @lab:stt-beads tuân theo @eq:stt-lab-plane với $v_\mathrm{rms} = \qty{11.7}{cm/s}$. (a) Bao nhiêu phần trong số chúng nhanh hơn gấp đôi tốc độ này? Với một chất khí trong không gian thì tỉ lệ ấy là bao nhiêu? (b) Ước lượng tốc độ cao nhất trong 240 hạt. (c) Mỗi hạt có khối lượng \qty{0.10}{g}. Một chất khí trong mặt phẳng phải ở nhiệt độ nào để mỗi hạt của nó có năng lượng trung bình như thế? (d) Vì sao cái khay không phát sáng?
:::

::: exercise exr:stt-neon-leak {level=2 kind=estimation}
Neon có hai loại nguyên tử thường gặp, với 20,0 và \qty{22.0}{g/mol}. Trong không khí, cứ mỗi nguyên tử nặng có 9,8 nguyên tử nhẹ. Neon rò qua một cái vách có những lỗ rất nhỏ vào một bình rỗng. (a) Loại nào rò nhanh hơn, và theo thừa số nào? (b) Người ta cho một ít khí đi qua, rồi cho một ít của phần ấy qua vách kế tiếp, và cứ thế. Cần bao nhiêu vách để 99 % số nguyên tử thuộc loại nhẹ? (c) Thừa số ấy có lớn hơn không nếu chất khí nóng hơn?
:::
