---
title: "Thực hành: dây cao su ấm lên"
source: content/T1-thermal-physics/11-maxwell-relations/05-mxr-rubber-lab.md
source_hash: "adeef717"
translator: agent
reviewed_by: ""
---

Chỉ với một chiếc bàn bếp và hai phép thử, ta có thể thấy lực kéo của dây cao su đến từ entropy. Một đầu dò kẹp vào dây cho thấy dây ấm lên khi bị kéo và lạnh đi khi được thả. Một dây treo vật nặng ngắn lại khi bị nung nóng, và các chiều dài của nó cho độ cứng ở mỗi nhiệt độ. @fig:mxr-lab-setup vẽ bộ dụng cụ.

::: figure fig:mxr-lab-setup {fig=t1-11-lab-setup width=1}
Bộ dụng cụ của @lab:mxr-rubber-band, hình không theo tỉ lệ. (a) Phần 1: đầu dò nằm giữa hai dải cao su, được giữ bằng hai vòng chun nhỏ. Một đầu của các dải được kẹp vào bàn, và một vạch đánh dấu ở ba lần chiều dài của chúng. (b) Phần 2: một vòng dây cao su treo vào móc trong ống bìa và giữ một chai \qty{1.00}{kg}. Máy sấy tóc thổi vào đáy ống, và đầu dò thứ hai đọc nhiệt độ không khí gần dây.
:::

::: lab lab:mxr-rubber-band (Hơi ấm và lực kéo của dây cao su) {kind=home kit=maker}
*Mục tiêu.* Đo độ ấm lên của dây cao su khi bị kéo nhanh, và độ lạnh đi khi được thả. Sau đó đo chiều dài của dây dưới một tải không đổi ở năm nhiệt độ, và kiểm tra xem độ cứng của nó có tăng tỉ lệ với nhiệt độ tuyệt đối không.

*Dụng cụ.* Dùng hai đầu dò DS18B20 và Arduino của @lab:tem-jar-zero. Cần vài dây chun bản rộng bằng cao su tự nhiên, rộng khoảng \qty{6}{mm}, một chiếc kéo và vài vòng chun nhỏ. Thêm một cái kẹp, một thước đọc tới \qty{1}{mm}, một thước cặp, một cái móc, một tờ bìa và băng dính. Bạn còn cần một máy sấy tóc và một chai nhựa đựng nước nặng tổng cộng \qty{1.00}{kg}.

*Các bước.*

1. Nạp chương trình của @lab:tem-jar-zero, để nó in cả hai nhiệt độ mỗi giây với độ phân giải 12 bit. Khi đó số đọc nhảy theo bước \qty{0.0625}{K}.
2. Cắt hai dây chun thành hai dải. Đặt ống thép của đầu dò thứ nhất vào giữa hai dải, ở điểm giữa của chúng, và giữ cả ba lại bằng hai vòng chun nhỏ. Kẹp một đầu các dải vào mép bàn, rồi đánh dấu trên bàn ba lần chiều dài tự do của chúng.
3. Để số đọc ổn định trong năm phút. Rồi kéo nhanh các dải tới vạch, trong khoảng một giây, và giữ nguyên ở đó hai phút. Thả chúng về nhanh, và đọc thêm hai phút nữa. Lặp lại ba lần, nghỉ năm phút giữa các lần.
4. Đo bề rộng và bề dày của một dây chun nguyên bằng thước cặp. Treo dây thành vòng vào móc, để hai sợi cùng giữ chai. Đo chiều dài tự nhiên của một sợi khi chưa treo chai, rồi treo chai và đo lại chiều dài một sợi.
5. Cuộn tờ bìa thành ống bao quanh dây, đặt đầu dò thứ hai bên trong, cách dây khoảng \qty{1}{cm}. Thổi khí ấm vào đáy ống, và xê dịch máy sấy để không khí gần dây ở khoảng \qty{32}{°C}. Chờ ba phút đến khi đầu dò ổn định, rồi đọc đầu dò và chiều dài.
6. Lặp lại bước 5 ở gần 42, 52 và \qty{62}{°C}. Ở lần cuối, nhấc chai ra trong khi máy sấy vẫn thổi, và đo chiều dài tự nhiên của sợi đang ấm.

::: safety
Dây cao su có thể đứt và bật vào mắt. Kéo dây hướng ra xa mặt, và đeo kính. Giữ khí nóng dưới \qty{70}{°C}, vì cao su ấm thì mềm ra và có thể đứt. Để máy sấy tóc xa nước và xa Arduino, và đừng bao giờ che cửa hút gió của nó. Treo chai thấp, phía trên một tấm vải mềm, để chai rơi an toàn nếu dây đứt.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của @tbl:mxr-lab-stretch và @tbl:mxr-lab-heat là số đọc mô phỏng, không phải kết quả đo. Chúng lấy từ mô hình của @sec:mxr-rubber với $\mu = \qty{0.40}{MPa}$ ở \qty{295}{K}. Ở phần 1, dây ấm lên tức thì \qty{0.771}{K} và mất dần hơi ấm vào không khí với hằng số thời gian \qty{40}{s}. Đầu dò bám theo dây với hằng số thời gian \qty{8}{s} và đọc theo bước \qty{0.0625}{K}. Ở phần 2, cao su còn nở theo chiều dài với hệ số \qty{2.2e-4}{K^{-1}}, và thước đọc tới \qty{1}{mm}.

| $t$ (s) | đầu dò (°C) |
| --- | --- |
| 0 | 22,0000 |
| 4 | 22,3125 |
| 8 | 22,4375 |
| 12 | 22,5000 |
| 16 | 22,5000 |
| 20 | 22,5000 |
| 30 | 22,4375 |
| 60 | 22,1875 |
| 120 | 22,0625 |
| 124 | 21,7500 |
| 128 | 21,6250 |
| 136 | 21,5000 |
| 150 | 21,5625 |
| 180 | 21,8125 |
| 240 | 21,9375 |

: Đầu dò giữa các dải ở phần 1. Các dải bị kéo tới ba lần chiều dài tại $t = 0$ và được thả tại $t = \qty{120}{s}$. Số đọc mô phỏng. {#tbl:mxr-lab-stretch}

*Độ ấm lên.* Đầu dò tăng \qty{0.50}{K} trong vòng \qty{12}{s}, và ngay sau khi thả thì giảm \qty{0.56}{K} xuống dưới giá trị trước đó. @fig:mxr-lab-readings vẽ lần đo này. Độ tăng và độ giảm gần bằng nhau, đúng như mô hình của @sec:mxr-rubber. Ma sát thì làm dây ấm lên cả hai lần. Ấm lên khi kéo và lạnh đi đúng chừng ấy khi thả cho thấy thay đổi này diễn ra được theo cả hai chiều, như một thay đổi ở entropy không đổi.

Đầu dò đọc thấp hơn nhiệt độ của dây. Nó cần khoảng \qty{8}{s} để bám theo dây, và trong lúc ấy dây đã bắt đầu nguội. Trong mô hình, số đọc cao nhất bằng 0,67 độ ấm lên, nên dây đã ấm lên khoảng $0{,}50/0{,}67 = \qty{0.75}{K}$. Với độ giãn ba lần, @eq:mxr-band-work cho $\qty{1.33e6}{J/m^3}/\qty{1.73e6}{J/(m^3.K)} = \qty{0.77}{K}$.

| không khí (°C) | chiều dài sợi (cm) |
| --- | --- |
| 22 | 18,0 |
| 32 | 17,6 |
| 42 | 17,3 |
| 52 | 17,0 |
| 62 | 16,7 |

: Chiều dài một sợi của vòng dây ở phần 2, khi treo chai \qty{1.00}{kg}. Dây rộng \qty{5.8}{mm} và dày \qty{1.2}{mm}, chiều dài tự nhiên là \qty{9.0}{cm} ở \qty{22}{°C} và \qty{9.1}{cm} ở \qty{62}{°C}. Số đọc mô phỏng. {#tbl:mxr-lab-heat}

*Độ cứng.* Chai được nâng lên \qty{1.3}{cm} khi không khí ấm thêm \qty{40}{K}. Mỗi sợi giữ một nửa trọng lượng, $f = 1{,}00 \times 9{,}807/2 = \qty{4.90}{N}$, trên tiết diện $A_0 = 5{,}8 \times 1{,}2 = \qty{7.0}{mm^2}$. Theo @eq:mxr-band-law,
$$ \mu = \frac{f}{A_0(\lambda - \lambda^{-2})} . $$
Ở \qty{22}{°C}, $\lambda = 18{,}0/9{,}0 = 2{,}00$ và $\lambda - \lambda^{-2} = 1{,}75$, nên $\mu = 4{,}90/(7{,}0 \times 10^{-6} \times 1{,}75) = \qty{0.400}{MPa}$. Ở \qty{62}{°C}, $\lambda = 16{,}7/9{,}0 = 1{,}856$ và $\mu = \qty{0.448}{MPa}$.

Hình (b) của @fig:mxr-lab-readings vẽ $\mu$ theo $T$ cho cả năm số đọc. Một đường thẳng khớp với chúng, có hệ số góc \qty{1.17e-3}{MPa/K}. Nó cắt trục không ở gần \qty{-49}{K}, chứ không phải ở \qty{0}{K}. Cao su nở ra khi ấm lên, nên chiều dài tự nhiên của nó dài hơn con số \qty{9.0}{cm} đã dùng. Với chiều dài tự nhiên lúc ấm là \qty{9.1}{cm}, độ giãn ở \qty{62}{°C} là $16{,}7/9{,}1 = 1{,}835$ và $\mu = \qty{0.455}{MPa}$. Khi đó tỉ số $0{,}455/0{,}400 = 1{,}14$ khớp với $335{,}15/295{,}15 = 1{,}14$.

*Sai số.* Một lần đọc chiều dài có thể lệch \qty{0.5}{mm}. Ở độ giãn 2, sai lệch ấy làm $\mu$ xê dịch khoảng \qty{0.4}{\%}, và hệ số góc của đường thẳng xê dịch khoảng \qty{5}{\%}. Dây của hãng khác có thể có $\mu$ khác, nhưng tỉ số của nó vẫn phải theo $T$. Một độ cứng đến từ liên kết giữa các nguyên tử, như ở thép, sẽ giảm nhẹ khi ấm lên.

::: figure fig:mxr-lab-readings {fig=t1-11-lab-readings width=1}
Số đọc mô phỏng của @lab:mxr-rubber-band. (a) Đầu dò giữa các dải theo thời gian. Các dải bị kéo tại \qty{0}{s} và được thả tại \qty{120}{s}. (b) Độ cứng $\mu$ tính từ các chiều dài của @tbl:mxr-lab-heat theo nhiệt độ, với chiều dài tự nhiên \qty{9.0}{cm}, vẽ bằng chấm cùng đường khớp. Đường đứt là $\mu \propto T$ đi qua \qty{0.400}{MPa} tại \qty{295.15}{K}.
:::

::: check chk:mxr-rubber-lab
1. Vì sao đầu dò đọc thấp hơn độ ấm lên của dây?
2. Dùng @tbl:mxr-lab-heat để tìm $\mu$ ở \qty{42}{°C} với chiều dài tự nhiên lúc lạnh.
3. Vì sao đường thẳng của $\mu$ theo $T$ không đi qua \qty{0}{K} khi dùng chiều dài tự nhiên lúc lạnh?
4. Dây lạnh đi khi thả đúng bằng lượng nó ấm lên khi kéo. Nếu là ma sát thì điều gì sẽ xảy ra?
:::
