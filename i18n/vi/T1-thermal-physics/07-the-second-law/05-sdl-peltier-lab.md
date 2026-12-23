---
title: "Thực hành: mô-đun Peltier"
source: content/T1-thermal-physics/07-the-second-law/05-sdl-peltier-lab.md
source_hash: "f684b4fd"
translator: agent
reviewed_by: ""
---

Mô-đun Peltier là một tấm gốm phẳng hình vuông, cạnh bốn xentimét, bên trong có từng cặp khối bán dẫn nhỏ. Đặt nó giữa một vật nóng và một vật lạnh, nó cho ra dòng điện: nó là một động cơ. Cho dòng điện chạy qua nó, nó chuyển nhiệt từ mặt này sang mặt kia: nó là một tủ lạnh. Cùng một mô-đun, một điện trở và chiếc Arduino của @lab:tem-jar-zero đo nó theo cả hai cách, rồi so với các giới hạn của @sec:sdl-carnot-theorem, và @fig:sdl-lab-setup vẽ bộ dụng cụ.

::: figure fig:sdl-lab-setup {fig=t1-07-lab-setup width=1}
Bộ dụng cụ của @lab:sdl-peltier, không theo tỉ lệ. Tấm tản nhiệt đặt trong bát nước, mô-đun nằm trên mặt trên của nó, và một cốc thép đựng nước đặt trên mô-đun. Đầu dò 1 trong cốc, đầu dò 2 trong bát. (a) Khi là động cơ, mô-đun cho dòng điện chạy qua một điện trở, và Arduino đọc hiệu điện thế. (b) Khi là tủ lạnh, một nguồn điện \qty{5}{V} chạy mô-đun qua một ampe kế.
:::

::: lab lab:sdl-peltier (Mô-đun Peltier làm động cơ và làm tủ lạnh) {kind=home kit=maker}
*Mục tiêu.* Cho mô-đun Peltier chạy như một động cơ giữa cốc nước nóng và bát nước lạnh, và tìm hiệu suất của nó. Sau đó chạy nó như một tủ lạnh làm lạnh cốc, và tìm nhiệt lượng nó chuyển được cho mỗi jun công. So cả hai với các giới hạn thuận nghịch.

*Dụng cụ.* Cần một mô-đun loại TEC1-12706, điện trở khoảng \qty{2}{\ohm} [@hebei2004tec]. Cần thêm tấm tản nhiệt bằng nhôm của chip máy tính và một ít keo tản nhiệt. Thêm một cốc thép đáy phẳng, một bát chứa được \qty{2}{L} nước và một miếng xốp. Cần một điện trở \qty{3.3}{\ohm} chịu được \qty{5}{W}, một nguồn \qty{5.0}{V} cho được \qty{3}{A}, và một ampe kế có thang đo \qty{10}{A}. Thêm cân nhà bếp, ấm đun nước và hai đầu dò DS18B20 nối với Arduino.

*Các bước, phần 1.*

1. Nhúng cả hai đầu dò vào cùng một cốc nước ở nhiệt độ phòng, và ghi số đọc trong một phút. Ghi lại hiệu số đọc của chúng, để sau này trừ đi.
2. Đặt tấm tản nhiệt vào bát, cánh tản nhiệt hướng xuống. Đổ vào \qty{2.0}{kg} nước ở khoảng \qty{15}{°C}, tới hơi thấp hơn mặt trên của nó. Phết keo tản nhiệt lên cả hai mặt của mô-đun, và ấn nó lên tấm tản nhiệt.
3. Nối điện trở vào hai dây ra của mô-đun, và nối hai đầu điện trở vào chân A0 và GND của Arduino.
4. Cân \qty{150}{g} nước ở khoảng \qty{80}{°C} vào cốc. Đặt đầu dò 1 vào cốc, đầu dò 2 vào bát, rồi đặt cốc lên mô-đun.
5. Ghi hai nhiệt độ và hiệu điện thế giữa hai đầu điện trở mỗi \qty{10}{s}, trong \qty{10}{min}. Nếu hiệu điện thế đọc bằng không, hãy đổi chỗ hai dây ở Arduino.
6. Cân lại \qty{150}{g} nước ở khoảng \qty{71}{°C} vào cốc, và đặt cốc lên miếng xốp. Ghi số đọc trong \qty{4}{min}. Lần chạy này cho nhiệt lượng cốc mất vào không khí.

*Các bước, phần 2.*

7. Tháo điện trở ra. Đổ vào cốc \qty{150}{g} nước mới và vào bát \qty{2.0}{kg}, cả hai ở nhiệt độ phòng. Đặt cốc lên mô-đun.
8. Nối nguồn điện với mô-đun qua ampe kế. Bật nguồn, và theo dõi đầu dò 1 trong phút đầu. Nếu cốc ấm lên, hãy tắt nguồn và đổi chỗ hai dây.
9. Ghi hai nhiệt độ trong \qty{10}{min}, và cứ hai phút ghi cường độ dòng điện một lần.

::: safety
Không bao giờ chạy mô-đun khi tấm tản nhiệt không nằm trong nước. Khi ấy mặt nóng sẽ sớm vượt \qty{100}{°C}, và mô-đun hỏng. Chỉ dùng \qty{5}{V}. Nước từ ấm có thể gây bỏng, nên hãy đặt bát trên một mặt bàn phẳng và chắc. Để nước tránh xa Arduino, nguồn điện và ampe kế, và lau khô tay trước khi chạm vào chúng.
:::
:::

## Phân tích phần 1

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải kết quả đo thật. Chúng được tạo từ một mô hình của mô-đun với hệ số Seebeck \qty{0.048}{V/K}, điện trở \qty{2.0}{\ohm} và độ dẫn nhiệt \qty{0.54}{W/K}. Mỗi chỗ tiếp xúc với cốc và với tấm tản nhiệt thêm một nhiệt trở cho dòng nhiệt. Cốc mất nhiệt vào căn phòng ở \qty{21}{°C}. Mỗi nhiệt độ được làm tròn theo bước của đầu dò, \qty{0.0625}{K}.

| $t$ (min) | cốc (°C) | bát (°C) | $V$ (V) |
| --- | --- | --- | --- |
| 0 | 80,0000 | 15,0000 | 1,206 |
| 1 | 76,7500 | 15,1875 | 1,143 |
| 2 | 73,7500 | 15,3750 | 1,083 |
| 3 | 70,8125 | 15,5000 | 1,027 |
| 4 | 68,1250 | 15,6875 | 0,973 |
| 5 | 65,5000 | 15,8125 | 0,923 |
| 6 | 63,0625 | 16,0000 | 0,875 |
| 7 | 60,7500 | 16,1250 | 0,830 |
| 8 | 58,5625 | 16,2500 | 0,787 |
| 9 | 56,4375 | 16,3750 | 0,746 |
| 10 | 54,5000 | 16,5000 | 0,707 |

: Mô-đun làm động cơ: cốc, bát và hiệu điện thế giữa hai đầu điện trở. Số đọc mô phỏng. {#tbl:sdl-lab-engine}

*Nhiệt lượng vào.* Lấy hiệu suất ở phút thứ 3. Từ phút 2 tới phút 4, cốc nguội đi \qty{5.625}{K}. Nước trong cốc có nhiệt dung $0{,}150 \times 4186 = \qty{628}{J/K}$, nên nó mất $628 \times 5{,}625/120 = \qty{29.4}{W}$. Không phải tất cả lượng ấy đi vào mô-đun. Trên miếng xốp, ở bước 6, cốc nguội với tốc độ \qty{0.57}{K/min} quanh \qty{71}{°C}, cao hơn nhiệt độ phòng \qty{50}{K}. Tức là $628 \times 0{,}57/60 = \qty{6.0}{W}$ đi vào không khí. Vậy mô-đun nhận vào $\Phi_\mathrm{h} = 29{,}4 - 6{,}0 = \qty{23.4}{W}$.

*Công ra.* Ở phút thứ 3, hiệu điện thế là \qty{1.027}{V}, nên điện trở nhận công suất $P = V^2/R = 1{,}027^2/3{,}3 = \qty{0.320}{W}$. Công suất ấy là công của động cơ trong mỗi giây. Hiệu suất là
$$ \eta = \frac{P}{\Phi_\mathrm{h}} = \frac{0.320}{23.4} = 0.0137 . $$

*So với Carnot.* Cốc ở \qty{343.96}{K} và bát ở \qty{288.65}{K}. Theo @eq:sdl-limit, không động cơ nào giữa hai nhiệt độ ấy vượt được $1 - 288{,}65/343{,}96 = 0{,}161$. Mô-đun đạt $0{,}0137/0{,}161 = 0{,}085$ giới hạn, chưa tới một phần mười. Phần nhiệt còn lại đi đâu? Phần lớn đi qua mô-đun bằng dẫn nhiệt thông thường, từ mặt nóng sang mặt lạnh. Đó là nhiệt chảy qua một độ chênh hữu hạn, quá trình không thuận nghịch của @sec:sdl-irreversible, và nó không cho công. Dòng điện cũng làm nóng điện trở của chính mô-đun, gây thêm hao phí. @fig:sdl-lab-readings vẽ số đọc của cả hai phần.

::: figure fig:sdl-lab-readings {fig=t1-07-lab-readings width=1}
Số đọc mô phỏng của @lab:sdl-peltier. (a) Phần 1: nhiệt độ của cốc và của bát theo thời gian. (b) Phần 1: hiệu điện thế giữa hai đầu điện trở. (c) Phần 2: mô-đun chạy như tủ lạnh. Cốc xuống dưới nhiệt độ của bát sau vài giây và kết thúc ở \qty{10.5}{°C}, còn bát ấm lên tới \qty{22.5}{°C}.
:::

*Các sai số.* Đầu dò đọc theo bước \qty{0.0625}{K}, bằng \qty{1}{\%} của độ giảm \qty{5.625}{K}. Mỗi đầu dò có thể lệch tới \qty{0.5}{K} [@maxim2019ds18b20], nhưng độ giảm là hiệu hai số đọc của cùng một đầu dò, nên độ lệch triệt tiêu. Nhiệt lượng mất vào không khí là chỗ đáng ngờ hơn. Trên miếng xốp, cốc còn mất nhiệt qua đáy, còn trên mô-đun thì không. Nếu lượng mất là \qty{4}{W} chứ không phải \qty{6}{W}, ta được $\eta = 0{,}320/25{,}4 = 0{,}0126$, vẫn chưa tới một phần mười giới hạn. Mô hình của các số đọc này chỉ tính nước. Một cốc thép thật nặng \qty{100}{g} có thêm nhiệt dung khoảng \qty{50}{J/K}, bằng \qty{8}{\%} của \qty{628}{J/K} của nước, nên hãy cân cốc rỗng của bạn và cộng thêm nhiệt dung của nó.

## Phân tích phần 2

| $t$ (min) | cốc (°C) | bát (°C) | $I$ (A) |
| --- | --- | --- | --- |
| 0 | 21,0000 | 21,0000 | 2,080 |
| 2 | 18,3125 | 21,3125 | 2,041 |
| 4 | 16,0000 | 21,6875 | 2,006 |
| 6 | 13,9375 | 21,9375 | 1,975 |
| 8 | 12,1250 | 22,2500 | 1,948 |
| 10 | 10,5000 | 22,5000 | 1,923 |

: Mô-đun làm tủ lạnh ở \qty{5.0}{V}: cốc, bát và cường độ dòng điện. Số đọc mô phỏng. {#tbl:sdl-lab-fridge}

*Nhiệt lượng được chuyển.* Trong \qty{10}{min}, cốc nguội đi \qty{10.5}{K}, nên nước trong cốc mất $628 \times 10{,}5 = \qty{6594}{J}$. Cùng lúc ấy, không khí trong phòng làm cốc ấm lên. Bước 6 cho lượng mất vào không khí là $6{,}0/50 = \qty{0.12}{W/K}$, và trung bình cốc thấp hơn nhiệt độ phòng \qty{5.25}{K}. Vậy không khí truyền cho cốc $0{,}12 \times 5{,}25 \times 600 = \qty{378}{J}$, lượng mà mô-đun cũng phải chuyển đi. Tổng cộng, $Q_\mathrm{c} = 6594 + 378 = \qty{6972}{J}$.

*Công vào.* Cường độ dòng điện giảm từ \qty{2.08}{A} xuống \qty{1.92}{A}, trung bình khoảng \qty{2.00}{A}. Nguồn điện thực hiện công $W_\mathrm{in} = 5{,}00 \times 2{,}00 \times 600 = \qty{6000}{J}$. Vậy mô-đun chuyển được
$$ \frac{Q_\mathrm{c}}{W_\mathrm{in}} = \frac{6972}{6000} = 1.16 $$
jun nhiệt cho mỗi jun công.

*So với giới hạn.* Lúc cuối, cốc ở \qty{283.65}{K} và bát ở \qty{295.65}{K}. Theo @eq:sdl-fridge-limit, tủ lạnh thuận nghịch giữa hai nhiệt độ ấy chuyển được $283{,}65/12{,}0 = 23{,}6$ jun cho mỗi jun công. Lúc đầu, độ chênh nhỏ hơn nên giới hạn lớn hơn. Vậy mô-đun đạt nhiều nhất $1{,}16/23{,}6 = 0{,}049$ mức tốt nhất, khoảng \qty{5}{\%}. Nguyên lí thứ nhất có được nghiệm đúng không? Bát cho phép kiểm tra: nước và tấm tản nhiệt trong bát có nhiệt dung \qty{8572}{J/K}, và chúng ấm lên \qty{1.5}{K}, tức \qty{12.9}{kJ}. Nguyên lí thứ nhất đòi $Q_\mathrm{c} + W_\mathrm{in} = \qty{13.0}{kJ}$.

*Câu trả lời cho phần Dự đoán.* Cốc trở nên lạnh hơn bát, và tiếp tục nguội trong khi bát ấm lên. Nhiệt chảy từ vật lạnh hơn sang vật ấm hơn. Điều đó không vi phạm phát biểu Clausius, vì đó không phải kết quả duy nhất. Nguồn điện thực hiện \qty{6.0}{kJ} công, và toàn bộ công ấy cuối cùng thành nhiệt trong bát. Tắt nguồn đi, nhiệt sẽ tự chảy ngược từ bát về cốc.

::: check chk:sdl-peltier-lab
1. Tìm công suất điện của mô-đun ở phút 0 và ở phút 10 của phần 1.
2. Vì sao phải trừ lượng mất vào không khí khỏi sự nguội đi của cốc ở phần 1?
3. Kể tên hai quá trình bên trong mô-đun làm nó không thuận nghịch.
4. Ở phần 2, giả sử bạn đổi chỗ hai dây của nguồn điện. Điều gì xảy ra với cốc và với bát? Điều đó có vi phạm định luật nào không?
:::
