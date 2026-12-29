---
title: "Thực hành: một lon trong khay nước"
source: content/E4-electrodynamics/01-boundary-values/08-bnd-can-lab.md
source_hash: "78144c01"
translator: agent
reviewed_by: ""
---

Trong E1, hai lon trong nước muối là các điện cực, một cục pin tạo dòng điện, và que dò vẽ các đường đẳng thế giữa chúng (@lab:pot-tray-map). Ở đây lon là vật đặt trong điện trường. Các lá nhôm ở hai đầu khay là điện cực, và nguồn là một âm \qty{1}{kHz} phát ra từ đầu ra tai nghe của máy tính xách tay hoặc điện thoại. Với dòng xoay chiều, lon để trần là vật dẫn còn lon quấn băng dính là vật cách điện (@sec:bnd-cylinders). Đầu dò là một cặp ghim cách nhau \qty{5}{mm}, nên đồng hồ đo đọc thẳng ra điện trường: hiệu điện thế giữa hai ghim chia cho \qty{5}{mm}. Bài thực hành kiểm tra thừa số 2 ở mặt trước lon để trần và ở bên sườn lon quấn băng dính, cùng với vài phần trăm chênh lệch của khay thật (@sec:bnd-relaxation).

::: lab lab:bnd-can-in-tray (Một lon trong khay nước máy) {kind=home kit=maker}
*Mục tiêu.* Đo điện trường dọc theo trục phía trước một lon để trần và theo đường ngang ở bên sườn chính lon đó khi quấn băng dính, khớp mỗi đường phân bố với một đường thẳng theo $a^2/s^2$, rồi so sánh điện trường ở mặt lon với $2E_0$ và với khay tính trên lưới.

*Dụng cụ.* Một khay nhựa trong cỡ \qty{36}{cm} nhân \qty{30}{cm}, đáy phẳng, giấy nhôm nhà bếp và bốn cái kẹp phơi quần áo, nước máy, một lon đồ hộp còn nguyên chưa mở cỡ \qty{73}{mm}, một tờ giấy ráp mịn, một cuộn băng dính nhựa, một tờ giấy kẻ ô, một cây thước. Một máy tính xách tay hoặc điện thoại có đầu ra tai nghe và một ứng dụng phát âm, một sợi dây tai nghe cũ còn phích cắm, đã cắt đứt và tách vỏ. Một đồng hồ vạn năng đo giá trị hiệu dụng thật, có thang xoay chiều được ghi là dùng được tới \qty{1}{kHz}, kèm hai que đo. Hai cái ghim và một dải bìa cứng.

*Các bước.*

1. Chạm hai que đo của đồng hồ, đặt ở thang điện trở, vào hai chỗ trên thành lon. Kim loại trần cho số đọc dưới khoảng \qty{1}{\ohm}; lon có phủ sơn cho số đọc hở mạch. Với lon như vậy, hãy chà giấy ráp cho sáng phần thành lon nằm dưới mực nước. Vẽ trên giấy kẻ ô đường viền của khay, tâm khay, trục nối điểm giữa của hai đầu ngắn, và đường ngang đi qua tâm. Đặt tờ giấy dưới khay.
2. Lót mỗi đầu ngắn bằng một dải giấy nhôm, từ đáy lên vắt qua mép khay, và kẹp lại bằng hai cái kẹp. Đổ nước máy vào tới độ sâu \qty{1.0}{cm}. Khay phải đặt thăng bằng.
3. Nối đầu mũi và phần vỏ của dây tai nghe đã cắt vào hai lá nhôm. Phát một âm \qty{1}{kHz} và chỉnh âm lượng sao cho đồng hồ, ở thang xoay chiều, đọc khoảng \qty{0.9}{V} giữa hai lá nhôm.
4. Xuyên hai cái ghim qua bìa, cách nhau \qty{5.0}{mm}, và nối chúng vào hai que đo của đồng hồ. Cầm tấm bìa thẳng đứng, cả hai mũi ghim chạm đáy khay và đường nối hai mũi nằm dọc theo trục. Đó là đầu dò (@fig:bnd-lab (a)). Đặt đồng hồ ở thang xoay chiều phân giải được \qty{0.1}{mV}.
5. Khi chưa có lon trong khay, đọc đầu dò ở tâm và ở bốn điểm cách tâm \qty{5}{cm}. Trung bình của chúng là $R_0$, và điện trường của khay khi không có lon là $E_0 = R_0/\qty{5}{mm}$.
6. Dựng lon để trần ở tâm khay. Đọc đầu dò trên trục phía trước lon, với tâm đầu dò cách mặt lon $d = 5$, $7{,}5$, $10$, $15$, $20$, $30$, $40$, $60$ và \qty{80}{mm}, hai ghim vẫn nằm dọc theo trục. Đo lại ba điểm gần nhất ở phía sau lon để kiểm tra.
7. Lấy lon ra, lau khô, và quấn hai lớp băng dính từ mép đáy lên cao hẳn trên mực nước. Dựng lon lại ở tâm. Đọc đầu dò, hai ghim nằm dọc theo trục, trên đường ngang ở bên sườn lon, tại cùng các khoảng cách $d$ tính từ mặt lon.
8. Với mỗi số đọc $R$, tìm $E/E_0 = R/R_0$ và khoảng cách $s = a + d$ tới trục lon, với $a = \qty{36.5}{mm}$. Vẽ $E/E_0$ theo $a^2/s^2$ cho mỗi lon, và khớp một đường thẳng.

::: safety
Chỉ dùng đầu ra tai nghe của máy tính xách tay hoặc điện thoại, dưới \qty{2}{V}, và cho máy tính chạy bằng pin. Không bao giờ để dây điện lưới hay bộ sạc gần nước. Để máy tính xa khay, và lau ngay nước bị đổ.
:::
:::

::: figure fig:bnd-lab {fig=e4-01-lab width=1}
(a) Bố trí nhìn từ trên xuống: khay với hai lá nhôm ở hai đầu ngắn nối với đầu ra tai nghe, lon ở tâm, và đầu dò gồm hai ghim cách nhau \qty{5}{mm} nối với đồng hồ đo. Các chấm đánh dấu vị trí đầu dò ở bước 6 và bước 7, trên trục phía trước lon để trần và trên đường ngang ở bên sườn lon quấn băng dính. (b) Các số đọc mô phỏng $E/E_0$ theo $a^2/s^2$ cho lon để trần (chấm màu mực) và lon quấn băng dính (chấm màu nhấn), với các đường khớp của chúng, đường $1 + a^2/s^2$ của nước trải rộng (nét đứt), và khay tính được (đường mảnh). Các đường khớp đạt 2,07 và 1,93 ở mặt lon, $a^2/s^2 = 1$.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ điện trường của khay ở @sec:bnd-relaxation cho một đầu dò dài \qty{5}{mm}, với $R_0 = \qty{12.5}{mV}$, một sai số ngẫu nhiên \qty{0.3}{mm} ở vị trí đầu dò và \qty{0.05}{mV} ở số đọc, làm tròn tới \qty{0.1}{mV}. Khi không có lon, năm số đọc là 12,4, 12,4, 12,6, 12,5 và \qty{12.5}{mV}, nên $R_0 = \qty{12.48}{mV}$ và $E_0 = \qty{2.50}{V/m}$. Hãy tự làm khay của bạn và dùng số liệu của chính bạn.

| $d$ (\unit{mm}) | $a^2/s^2$ | lon để trần, mặt trước (\unit{mV}) | lon quấn băng dính, bên sườn (\unit{mV}) |
| --- | --- | --- | --- |
| 5 | 0,774 | 23,0 | 21,4 |
| 7,5 | 0,688 | 22,0 | 20,4 |
| 10 | 0,616 | 20,7 | 19,7 |
| 15 | 0,502 | 19,4 | 18,2 |
| 20 | 0,417 | 18,2 | 17,2 |
| 30 | 0,301 | 16,8 | 15,8 |
| 40 | 0,228 | 15,9 | 15,0 |
| 60 | 0,143 | 14,8 | 14,1 |
| 80 | 0,098 | 14,4 | 13,6 |

*Phép khớp.* Trong nước trải rộng, điện trường của lon để trần trên trục là $E_0(1 + Ka^2/s^2)$ với $K = 1$, còn điện trường ở bên sườn lon quấn băng dính là $E_0(1 - Ka^2/s^2)$ với $K = -1$ (@eq:bnd-contrast). Vậy một đường thẳng $E/E_0 = c_0 + c_1a^2/s^2$ phải có $c_0 = 1$ và $c_1 = \pm K$. Các đường bình phương tối thiểu qua chín điểm của mỗi lon [@taylor1997] là
$$ \text{bare:}\quad c_0 = 1.040(8) , \quad c_1 = 1.029(16) ; \qquad \text{taped:}\quad c_0 = 0.992(4) , \quad c_1 = 0.935(9) , $$
và các điểm tản ra quanh chúng 0,011 và 0,006. Ở mặt lon, $a^2/s^2 = 1$, các đường cho $c_0 + c_1 = 2{,}069(10)$ với lon để trần và $1{,}927(6)$ với lon quấn băng dính. Tỉ số $c_1/c_0$ bằng $0{,}99(2)$ với lon để trần, so với $K = 1$, và $0{,}94(1)$ với lon quấn băng dính, so với $-K = 1$.

*Bài thực hành cho thấy gì.* Gần các lon, điện trường gần như tăng gấp đôi: các số đọc ở \qty{5}{mm} bằng 1,84 và 1,71 lần $E_0$, và các đường khớp đạt 2,07 và 1,93 ở mặt lon. Vậy ở \qty{1}{kHz} một lon kim loại là vật dẫn, còn chính lon đó quấn băng dính là vật cách điện, đúng như @eq:bnd-surface-layer. Các số đọc còn cho thấy nhiều hơn trường hợp nước trải rộng. Ở xa lon để trần, chúng vẫn nằm trên đường $1 + a^2/s^2$: ở \qty{80}{mm} số đọc là $1{,}154E_0$, trong khi nước trải rộng cho $1{,}098E_0$ với đầu dò này, và $c_0 = 1{,}040(8)$ thay vì 1. Lon để trần là một đoạn đường tắt trong nước, nên cùng một hiệu điện thế giữa hai lá nhôm đẩy nhiều dòng điện hơn qua khay, và điện trường tăng ở mọi nơi. Với lon quấn băng dính, $c_0$ nhỏ hơn 1 vì cùng lí do đó theo chiều ngược lại. Khay tính được cho các đường $c_0 = 1{,}042$, $c_1 = 1{,}020$ và $c_0 = 0{,}987$, $c_1 = 0{,}949$, lệch khỏi các đường khớp trong phạm vi một hai lần độ bất định của chúng, và cho điện trường ở mặt lon bằng $2{,}064E_0$ và $1{,}946E_0$ (@tbl:bnd-tray). Các đường khớp lệch khỏi giá trị ở mặt lon tới 1 %, vì điện trường của khay không hoàn toàn tuyến tính theo $a^2/s^2$ và vì đầu dò \qty{5}{mm} lấy trung bình một điện trường biến đổi nhanh gần lon (@exr:bnd-probe-length). Trên một khay thật, nếu đường phân bố phía trước lon khác với phía sau, đó là dấu hiệu khay không thăng bằng, hoặc lon không ở đúng tâm.
