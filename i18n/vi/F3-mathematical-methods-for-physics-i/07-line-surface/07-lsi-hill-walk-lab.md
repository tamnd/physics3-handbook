---
title: "Thực hành: hai tuyến đường lên một ngọn đồi"
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/07-lsi-hill-walk-lab.md
source_hash: "42b7da98"
translator: agent
reviewed_by: ""
---

@sec:lsi-conservative nói rằng công của trọng lực trên một chuyến đi bộ chỉ phụ thuộc vào hai đầu, và @fig:lsi-opening cho thấy điều đó với một ngọn đồi mô hình. Bài thực hành này kiểm tra điều đó trên một ngọn đồi thật bằng khí áp kế của một điện thoại. Bạn đi lên một lần theo các bậc thang và một lần theo một lối đi dài, và bạn tìm độ cao của đỉnh từ mỗi lần leo. Nếu trọng lực có thế, hai độ cao khớp nhau trong phạm vi nhiễu, và hai công của trọng lực cũng vậy. @fig:lsi-lab-setup cho thấy kế hoạch.

::: figure fig:lsi-lab-setup {fig=f3-07-lab-setup width=1}
Kế hoạch của bài thực hành. (a) Một ngọn đồi trong công viên nhìn từ trên xuống, với chân đồi A và đỉnh B, cao hơn khoảng \qty{24}{m}. Các bậc thang (màu mực) đi gần như thẳng lên, dài \qty{62}{m}, với các mốc S1, S2 và S3 cách nhau \qty{15.5}{m}. Lối đi (màu nhấn) vòng quanh ngọn đồi, dài \qty{360}{m}, với các mốc P1 đến P4 cách nhau \qty{72}{m}. (b) Các lần dừng theo thứ tự thời gian: lên theo các bậc thang, xuống, lên theo lối đi và xuống, với ba lần dừng ở A.
:::

::: lab lab:lsi-two-routes (Hai tuyến đường lên một ngọn đồi) {kind=home kit=phone}
*Mục tiêu.* Tìm độ cao của đỉnh một ngọn đồi so với chân đồi từ hai lần leo theo hai tuyến đường khác nhau, bằng khí áp kế của một điện thoại. Sau đó so sánh công của trọng lực lên bạn dọc theo hai tuyến đường.

*Dụng cụ.* Một điện thoại có khí áp kế và ứng dụng phyphox [@staacks2018], có thí nghiệm "Pressure". Một ngọn đồi nhỏ hay một bờ dốc cao có các bậc thang và một lối đi dài hơn giữa cùng một chân và cùng một đỉnh, với độ chênh cao từ 10 đến \qty{30}{m}. Một ứng dụng bản đồ hay một bánh xe đo để đo chiều dài của các tuyến đường, một nhiệt kế và một đồng hồ.

*Các bước.*

1. Chọn chân đồi A và đỉnh B ở những chỗ bạn có thể tìm lại với sai lệch \qty{0.5}{m}. Trên mỗi tuyến đường, chọn ba hay bốn mốc giữa A và B, và đo chiều dài của tuyến đường từ A đến mỗi mốc.
2. Bắt đầu một bản ghi trong phyphox ở A. Giữ điện thoại yên ở độ cao của ngực trong \qty{30}{s}, và ghi lại thời điểm.
3. Leo lên các bậc thang. Dừng \qty{30}{s} ở mỗi mốc và ở B, giữ điện thoại theo cùng một cách, và ghi lại thời điểm của mỗi lần dừng.
4. Đi xuống các bậc thang về A, và lấy một số đọc thứ hai trong \qty{30}{s} ở đó.
5. Leo lên theo lối đi, dừng \qty{30}{s} ở mỗi mốc và ở B. Đi xuống theo lối đi về A và lấy một số đọc cuối ở đó. Dừng bản ghi, và ghi lại nhiệt độ của không khí.
6. Với mỗi lần dừng, lấy giá trị trung bình của áp suất trong \qty{20}{s} ở giữa.

Gió thổi vào điện thoại và sự thay đổi của thời tiết làm số đọc lệch khoảng \qty{1}{Pa}, tức một độ cao khoảng \qty{9}{cm}. Ở mỗi lần dừng, dùng thân mình che gió cho điện thoại. Ba số đọc ở A đo sự thay đổi của thời tiết, và phần phân tích loại bỏ nó.

::: safety
Hãy đi bộ, đừng chạy, và để một tay rảnh trên các bậc thang. Đừng đọc màn hình khi bạn đang đi: hãy dừng lại trước. Tránh các bậc thang khi chúng ướt, và đi cùng một người bạn nếu nơi đó vắng người.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho một ngọn đồi cao \qty{24.0}{m}, không khí có khối lượng riêng \qty{1.147}{kg/m^3}, thời tiết thay đổi \qty{0.30}{Pa} mỗi phút, và mỗi giá trị trung bình có sai số ngẫu nhiên \qty{0.8}{Pa}. Hãy tự leo và dùng các số của chính bạn.

Bảng cho áp suất trung bình $p$ ở mỗi lần dừng, chiều dài $s$ của tuyến đường từ A đến chỗ dừng, áp suất sau khi bỏ độ trôi, và độ cao $h$ so với A theo @eq:lsi-lab-height ở dưới.

| Lần dừng | Tuyến đường | Thời điểm (phút) | $s$ (m) | $p$ (Pa) | $p$ sau khi bỏ độ trôi (Pa) | $h$ (m) |
| --- | --- | --- | --- | --- | --- | --- |
| A | | 0 | 0 | 100900,3 | 100900,3 | 0,00 |
| S1 | bậc thang | 1 | 15,5 | 100833,5 | 100833,2 | 5,97 |
| S2 | bậc thang | 2 | 31,0 | 100765,9 | 100765,3 | 12,00 |
| S3 | bậc thang | 3 | 46,5 | 100697,4 | 100696,5 | 18,12 |
| B | bậc thang | 4 | 62,0 | 100632,0 | 100630,8 | 23,96 |
| A | | 6 | 0 | 100902,2 | 100900,4 | $-0{,}01$ |
| P1 | lối đi | 8 | 72 | 100845,7 | 100843,3 | 5,07 |
| P2 | lối đi | 10 | 144 | 100796,6 | 100793,6 | 9,49 |
| P3 | lối đi | 12 | 216 | 100810,5 | 100806,8 | 8,31 |
| P4 | lối đi | 14 | 288 | 100724,5 | 100720,2 | 16,01 |
| B | lối đi | 16 | 360 | 100634,9 | 100630,0 | 24,03 |
| A | | 22 | 0 | 100907,0 | 100900,3 | 0,00 |

*Độ trôi.* Ở cuối, A đọc nhiều hơn lúc bắt đầu \qty{6.7}{Pa}, sau \qty{22}{min}. Chúng ta coi độ trôi là đều, \qty{0.305}{Pa} mỗi phút, và trừ $0{,}305\,t$ pascal khỏi mỗi số đọc, với $t$ tính bằng phút. Khi đó số đọc ở giữa tại A khớp với số đọc đầu tiên đến \qty{0.1}{Pa}, nên một độ trôi đều là phù hợp.

*Các độ cao.* Định luật khí ở \qty{30}{°C}, \qty{100.9}{kPa} và độ ẩm 70 phần trăm cho khối lượng riêng của không khí $\rho = \qty{1.147}{kg/m^3}$. Trên \qty{24}{m} nó thay đổi 0,3 phần trăm, và chúng ta coi nó là hằng số. Theo @eq:grd-pressure-force, áp suất giảm theo chiều lên $\rho g$ trên mỗi mét, nên độ cao so với A là
$$ h = -\frac{p - p_A}{\rho g} , $$ {#eq:lsi-lab-height}
với $p_A = \qty{100900.3}{Pa}$, số đọc đầu tiên ở A, và $\rho g = \qty{11.25}{Pa/m}$ với $g = \const{g}$.

*Đỉnh đồi theo hai tuyến đường.* Các bậc thang cho đỉnh B ở độ cao \qty{23.96}{m} so với A, và lối đi cho \qty{24.03}{m}. Mỗi độ cao có độ bất định \qty{0.10}{m}, từ các sai số \qty{0.8}{Pa} của các số đọc ở B và ở A. Hiệu, \qty{0.07(11)}{m}, nhỏ hơn một độ bất định chuẩn. Trong phạm vi nhiễu, độ cao của B không phụ thuộc vào tuyến đường (@fig:lsi-lab-results).

::: figure fig:lsi-lab-results {fig=f3-07-lab-results width=1}
Số đọc mô phỏng của @lab:lsi-two-routes. (a) Áp suất theo thời gian, như được đọc. Ba số đọc ở A (chấm rỗng) nằm trên đường của độ trôi (nét đứt), và hai số đọc ở B nằm dưới đường đó khoảng \qty{270}{Pa}. (b) Công của trọng lực lên một người đi bộ \qty{60}{kg}, $-mgh$, ở mỗi lần dừng theo chiều dài đã đi từ A. Các bậc thang (màu mực) và lối đi (màu nhấn) kết thúc ở cùng một công, \qty{-14.1}{kJ}, trong phạm vi các thanh sai số \qty{0.06}{kJ}.
:::

*Công của trọng lực.* Với một người đi bộ \qty{60}{kg}, @eq:lsi-track-work cho $W = -mg\,h_B$. Các bậc thang cho $W = \qty{-14.10}{kJ}$ và lối đi cho $W = \qty{-14.14}{kJ}$, mỗi giá trị có độ bất định \qty{0.06}{kJ}. Khối lượng riêng của không khí được biết đến khoảng 0,5 phần trăm, từ \qty{1.5}{K} của nhiệt độ. Sai số này thay đổi cả hai công theo cùng một hệ số, nên nó không ảnh hưởng đến phép so sánh.

*Các chiều dài.* Lối đi dài \qty{360}{m}, gần gấp sáu lần \qty{62}{m} của các bậc thang. Độ lên cao trên mỗi mét đi là 0,39 trên các bậc thang và 0,067 trên lối đi. Phần của trọng lực dọc theo tuyến đường bằng $mg$ nhân với độ lên cao trên mỗi mét này, khoảng \qty{230}{N} trên các bậc thang và \qty{39}{N} trên lối đi. Một lực lớn trên một tuyến đường ngắn và một lực nhỏ trên một tuyến đường dài cho cùng một công.

*Tổng độ cao leo được.* Lối đi đi xuống \qty{1.2}{m} giữa P2 và P3. Các đoạn lên giữa các lần dừng trên lối đi cộng lại được \qty{25.2}{m}, và các đoạn xuống cộng lại được \qty{1.2}{m}. Công của trọng lực chỉ dùng hiệu của chúng, độ lên cao ròng \qty{24.0}{m}, như trong @ex:lsi-track-work.

*Bài thực hành cho thấy gì.* Trọng lực gần mặt đất là một trường có thế năng $mgh$, như @sec:lsi-conservative nói. Hai tuyến đường khác nhau sáu lần về chiều dài, và các công của trọng lực của chúng khớp nhau đến 0,3 phần trăm, trong phạm vi nhiễu. Đôi chân của bạn làm nhiều công hơn thế trên lối đi dài, vì mỗi bước mất một ít năng lượng trong các cơ, và công đó phụ thuộc vào tuyến đường. @exr:lsi-lab-heights yêu cầu bạn làm phần phân tích, @exr:lsi-lab-noise hỏi bài thực hành thấy được một hiệu nhỏ đến mức nào, và @exr:lsi-lab-drag thêm lực cản của không khí.
