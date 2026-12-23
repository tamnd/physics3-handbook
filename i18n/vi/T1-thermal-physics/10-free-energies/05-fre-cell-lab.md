---
title: "Thí nghiệm: năng lượng của viên pin AA"
source: content/T1-thermal-physics/10-free-energies/05-fre-cell-lab.md
source_hash: "f212aeb1"
translator: agent
reviewed_by: ""
---

Đây là một câu đố cho bữa cơm tối. Nếu viên pin AA dùng hết công của nó để leo thẳng lên cao thì nó tự nâng mình lên được bao nhiêu? Một mét, bằng nóc nhà, hay tới đỉnh núi? Hãy ghi lại điều bạn đoán. Một điện trở và một ngày kiên nhẫn sẽ cho câu trả lời (@fig:fre-lab-setup).

::: figure fig:fre-lab-setup {fig=t1-10-lab-setup width=0.9}
Bộ dụng cụ của @lab:fre-aa-cell, vẽ không theo tỉ lệ. Viên pin cho dòng điện chạy qua điện trở. Arduino đọc điện áp ở hai đầu điện trở rồi gửi sang máy tính.
:::

::: lab lab:fre-aa-cell (Năng lượng của viên pin AA) {kind=home kit=maker}
*Mục tiêu.* Cho một viên pin AA mới phóng cạn qua một điện trở và ghi lại điện áp của nó. Cộng dồn công mà nó sinh ra, rồi so sánh với năng lượng Gibbs của phản ứng.

*Dụng cụ.* Bạn cần một viên pin kiềm AA mới và một đế pin có hai dây nối. Lấy một điện trở \qty{10}{Ω} chịu được ít nhất \qty{1}{W}, mạch Arduino ở @lab:tem-jar-zero và một đồng hồ vạn năng. Arduino phải nối với một máy tính thức suốt một ngày.

*Các bước.*

1. Dùng đồng hồ vạn năng đo giá trị $R$ của điện trở. Đo cả điện áp lúc nghỉ của viên pin mới.
2. Đo điện áp giữa chân 5V và chân GND của Arduino. Mọi số đọc của nó đều là phần chia của điện áp này, mà điện áp này thường không đúng \qty{5.00}{V}.
3. Nối một đầu điện trở với GND, đầu kia với chân A0. Dùng hai đoạn dây ngắn nối riêng từ hai đầu điện trở tới mạch, để dòng điện của pin không chạy qua chúng.
4. Nạp một chương trình đọc A0 hai mươi lần trong mỗi phút, lấy trung bình rồi gửi sang máy tính cùng với thời gian.
5. Nối đế pin với điện trở, phía cực âm ở GND. Lắp pin vào và ghi giờ.
6. Sau chừng nửa ngày, rút một dây của đế pin ra trong hai phút và đọc điện áp lúc nghỉ của pin. Sau đó cắm dây lại.
7. Dừng khi điện áp có tải đã xuống tới \qty{0.80}{V}. Lấy pin ra.

::: safety
Đừng bao giờ nối hai cực của pin bằng một sợi dây trần. Dòng điện khi ấy tới vài ampe, dây và pin nóng tới mức làm bỏng tay. Thí nghiệm này chỉ dùng pin kiềm, không dùng pin lithi hay pin sạc. Điện trở sẽ ấm lên, nên đặt nó trên đĩa, đừng đặt trên giấy. Pin cạn phải lấy ra ngay, vì pin phóng xuống dưới \qty{0.8}{V} có thể chảy nước. Hãy bỏ nó vào hộp thu gom pin ở cửa hàng.
:::
:::

## Đếm từng jun

Ở điện áp $V$, điện trở nhận công suất $V^2/R$. Trong khoảng thời gian ngắn $\Delta t$, viên pin sinh công $V^2\,\Delta t/R$, và điện tích $V\,\Delta t/R$ đi hết vòng. Cộng tất cả lại cho cả lần phóng.

*Số đo mô phỏng.* Các số dưới đây là mô phỏng, không phải đo thật. Viên pin trong mô phỏng chứa \qty{2.65}{A.h}, và điện trở trong của nó tăng từ \qty{0.24}{Ω} lên khoảng \qty{2.4}{Ω} khi pin cạn dần. Mô phỏng được chỉnh cho khớp với các đường cong mà một hãng công bố cho pin của mình [@energizer2026]. Điện trở có giá trị \qty{10.1}{Ω}, và chân 5V có \qty{5.02}{V}. Arduino đọc theo từng nấc \qty{4.9}{mV}.

| $t$ (h) | $V$ (V) | công đã sinh ra (kJ) |
| --- | --- | --- |
| 0 | 1,562 | 0 |
| 4 | 1,383 | 3,03 |
| 8 | 1,268 | 5,54 |
| 12 | 1,147 | 7,62 |
| 16 | 1,028 | 9,31 |
| 20 | 0,905 | 10,65 |
| 22,4 | 0,800 | 11,24 |

Lấy hai giờ đầu làm mẫu. Điện áp giảm từ \qty{1.562}{V} xuống \qty{1.441}{V}, và công suất từ \qty{0.242}{W} xuống \qty{0.206}{W}. Trung bình là \qty{0.224}{W}, và trong \qty{7200}{s} nó thành \qty{1.61}{kJ}. Máy tính làm đúng phép cộng ấy cho từng phút, và được \qty{11.24}{kJ} cho cả lần phóng (@fig:fre-lab-curves).

::: figure fig:fre-lab-curves {fig=t1-10-lab-curves width=1 interactive=fre-cell}
Số đo mô phỏng của @lab:fre-aa-cell. (a) Điện áp có tải theo thời gian. (b) Vẫn điện áp ấy, theo điện tích đã đi hết vòng. Diện tích dưới đường cong là công ở điện trở. Đường đứt nét là điện áp của viên pin lúc nghỉ. Dải hẹp bên dưới nó là công bị mất trong pin.
:::

Trở lại câu đố. Viên pin nặng \qty{23}{g} [@energizer2026]. Độ cao là $11\,240/(0{,}023 \times 9{,}81) = \qty{49.8}{km}$, hơn năm lần chiều cao của đỉnh Everest. Nếu bạn đoán là đỉnh núi thì vẫn còn quá thấp. Một jun thì nhỏ, nhưng viên pin chứa rất nhiều jun mà lại nhẹ.

*Con số này tốt tới đâu?* Điện trở được biết chính xác tới khoảng \qty{1}{\%}. Điện áp được biết tới khoảng \qty{0.5}{\%}, và phải tính hai lần, vì nó được bình phương. Gộp lại là \qty{1.4}{\%}, nên ta ghi $W = \qty{11.2(2)}{kJ}$. Một viên khác trong cùng vỉ có thể khác hơn thế.

## So với phản ứng

Điện tích đã đi hết vòng là \qty{2.59}{A.h}, tức \qty{9340}{C}. Cứ một mol kẽm thì có hai mol electron, nên
$$ n = \frac{\qty{9340}{C}}{2 \times \qty{96485}{C/mol}} = \qty{0.0484}{mol} $$
kẽm đã biến thành oxit. Đó là \qty{3.2}{g}, một phần bảy khối lượng viên pin. Theo @ex:fre-cell-voltage, năng lượng Gibbs của phản ứng này đã giảm $0{,}0484 \times 272{,}4 = \qty{13.2}{kJ}$.

Điện trở nhận được \qty{11.2}{kJ} trong số đó, tức \qty{85}{\%}. \qty{2}{kJ} còn lại thành nhiệt trong pin, như ở @fig:fre-opening. Khoảng một nửa là dải hẹp ở @fig:fre-lab-curves, phần công mà dòng điện mất đi khi chạy qua viên pin. Nửa kia không phải do dòng điện làm mất. Khi lớp bột đen đầy dần sản phẩm của phản ứng, chính điện áp lúc nghỉ hạ xuống, từ \qty{1.6}{V} tới khoảng \qty{1.0}{V}. Trung bình của nó là \qty{1.30}{V}, kém \qty{1.41}{V} của các chất rắn tinh khiết trong bảng.

Bạn đã thấy dải hẹp ấy ở bước 6. Sau mười hai giờ, viên pin cho \qty{1.147}{V} khi có tải. Khi rút dây ra, trong hai phút điện áp lên tới \qty{1.26}{V}. Ở thời điểm đó, khoảng chín phần mười công tới được điện trở, còn một phần mười bị mất.

Phóng chậm hơn thì có được nhiều hơn không? Có. Với một điện trở lớn hơn, dòng điện nhỏ hơn và bên trong pin mất ít hơn. Ở @fig:fre-lab-curves, dải hẹp mỏng đi. Nếu dòng điện tiến tới không, toàn bộ diện tích dưới đường đứt nét là của bạn, nhưng bạn phải chờ mãi mãi. Đó là quy tắc của cả chương. Năng lượng Gibbs đặt ra một giới hạn, và cái giá để tới gần nó là thời gian.

::: check chk:fre-cell-lab
1. Vì sao phải có hai sợi dây riêng nối từ điện trở tới Arduino? Nếu đo cả những sợi dây mảnh của đế pin thì sai ở đâu?
2. Chân 5V chỉ có \qty{4.75}{V}, nhưng chương trình của bạn coi nó là \qty{5.00}{V}. Công tính ra sai bao nhiêu, và lệch về phía nào?
3. Trong giờ thứ ba, điện áp trung bình là \qty{1.426}{V}. Trong giờ ấy điện trở \qty{10.1}{Ω} nhận bao nhiêu công?
4. Điện ở ổ cắm giá khoảng 30 cent một kilôoát giờ, còn một viên pin giá khoảng 50 cent. Một kilôoát giờ lấy từ pin AA giá bao nhiêu?
:::
