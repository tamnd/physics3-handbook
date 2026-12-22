---
title: Lực và khối lượng
source: content/M1-mechanics/03-newtons-laws/02-force-and-mass.md
source_hash: "35223fbe"
translator: agent:m1ch03
reviewed_by: ""
---

Định luật 1 cho biết một vật làm gì khi hợp lực tác dụng lên nó bằng không. Muốn nói một lực làm gì, trước hết ta phải đo được lực và khối lượng. Mục này đưa ra một cách đo cho mỗi đại lượng. Đó là cách đo bằng thao tác: một danh sách các việc cần làm trong phòng thí nghiệm, mà bước nào cũng kiểm tra được.

## Đo lực bằng lò xo

Ở trường phổ thông, bạn đã gặp lực như một lực đẩy hay một lực kéo (S14, Chương 8). Một lực đẩy hay lực kéo luôn đến từ một vật thứ hai: bàn tay, sợi dây, mặt sàn, Trái Đất. Nó có độ lớn và có hướng. Ta đo nó bằng một lò xo, vì lò xo kéo càng mạnh thì giãn càng nhiều.

Lấy một lò xo và đánh dấu chiều dài của nó khi không bị kéo. Khi độ giãn của lò xo có một giá trị định trước, chẳng hạn \qty{5.0}{cm}, ta gọi lực kéo của nó là một đơn vị lực. Bây giờ treo một vòng nhỏ vào hai lò xo như thế đặt cạnh nhau, mỗi lò xo cùng giãn \qty{5.0}{cm}. Lực kéo lên vòng là hai đơn vị. Với ba lò xo, lực kéo là ba đơn vị. [Lực kế]{.idx key="lực kế"} là một lò xo có độ giãn được khắc vạch theo các lực kéo như vậy, như trên @fig:spring-scale-calibration.

::: figure fig:spring-scale-calibration {fig=m1-03-spring-scale-calibration width=1 alt="Bên trái: lò xo của lực kế kéo một vòng nhỏ xuống, ngược với một, hai và ba lò xo mẫu. Bên phải: các điểm biểu diễn độ giãn theo lực, từ 0 đến 5 đơn vị, nằm trên một đường thẳng đi qua gốc, với các thanh sai số nhỏ."}
Hiệu chuẩn một lực kế. (a) Lò xo của lực kế giữ một vòng nhỏ, ngược với $n$ lò xo mẫu, mỗi lò xo mẫu giãn đúng độ dài đơn vị của nó. (b) Độ giãn của lò xo lực kế theo $n$. Các điểm được tính cho một lò xo giãn \qty{2.0}{cm} cho mỗi đơn vị, với sai số \qty{2}{mm} ở mỗi lần đọc. Đường thẳng qua gốc nằm trong các thanh sai số, nên lò xo này tuyến tính trong khoảng đo này.
:::

Phép hiệu chuẩn không dựa vào một định luật nào của lò xo. Nó chỉ dựa vào một điều: các lò xo giống nhau, giãn như nhau, thì kéo như nhau. Một lò xo tuân theo định luật Hooke, với độ giãn tỉ lệ với lực kéo, thì dễ đọc, và Chương 4 sẽ nghiên cứu nó. Một lò xo không tuân theo định luật Hooke vẫn dùng được: bạn đọc độ giãn của nó trên đường cong hiệu chuẩn.

::: definition def:force (Lực)
Một **lực** tác dụng lên một vật là lực đẩy hay lực kéo của một vật thứ hai lên nó. Lực là một vectơ. Độ lớn của nó là số chỉ của một lực kế đã hiệu chuẩn, khi lực kế đặt vào chỗ của lực đó gây ra cùng một tác dụng lên vật. Hướng của nó là hướng kéo của lực kế đó.
:::

## Cộng các lực như cộng vectơ

Hai người bạn kéo một chiếc xe trượt tuyết bằng hai sợi dây chếch nhau một góc, và xe đi thẳng về phía trước, ở giữa hai dây. Một người đứng phía trước có thể kéo thay cho cả hai. Hai lực tác dụng lên một vật gây ra cùng kết quả như một lực duy nhất, là tổng vectơ của chúng. Đây là kết quả của thí nghiệm, không phải một định nghĩa. Để kiểm tra, dùng hai lực kế kéo một vòng nhỏ theo hai hướng hợp với nhau một góc, rồi tìm một lực kế duy nhất giữ vòng đứng yên khi chống lại cả hai. Số chỉ và hướng của lực kế này là độ lớn và hướng của tổng vectơ hai lực kéo, trong phạm vi sai số của các lực kế. Từ xưa quy tắc này có tên là quy tắc hình bình hành lực, và Newton nêu nó như một hệ quả của các định luật của mình [@newton1999, Corollary 1].

::: definition def:net-force (Hợp lực)
**Hợp lực** tác dụng lên một vật là tổng vectơ của tất cả các lực mà các vật khác tác dụng lên nó:
$$ \mathbf{F}_\text{net} = \mathbf{F}_1 + \mathbf{F}_2 + \cdots + \mathbf{F}_n = \sum_{i=1}^{n} \mathbf{F}_i. $$ {#eq:net-force}
:::

Bạn cộng các lực như cộng các độ dịch chuyển (Chương 2 của tập này): cộng các thành phần $x$, cộng các thành phần $y$, rồi dựng tổng từ hai kết quả đó. @fig:force-sum cho thấy ba lực tác dụng lên một vòng nhỏ và tổng của chúng. Một vật có hợp lực tác dụng lên nó bằng không thì ở trạng thái cân bằng, dù từng lực riêng có thể lớn. Chương 10 nghiên cứu các vật cân bằng.

::: figure fig:force-sum {fig=m1-03-force-sum width=1 alt="Bên trái: ba mũi tên từ một điểm, 4,0 niutơn theo x, 3,0 niutơn theo y, và 2,0 niutơn hướng xuống dưới và sang trái. Bên phải: cũng các mũi tên đó đặt nối đuôi nhau, với tổng được vẽ từ gốc của mũi tên đầu tiên tới ngọn của mũi tên cuối cùng, 3,0 niutơn ở góc 31,5 độ phía trên trục x."}
Tổng của ba lực tác dụng lên một vòng nhỏ. (a) Các lực $\mathbf{F}_1$ (\qty{4.0}{N} theo $x$), $\mathbf{F}_2$ (\qty{3.0}{N} theo $y$) và $\mathbf{F}_3$ (\qty{2.0}{N} ở góc \qty{225}{\degree}). (b) Đặt nối đuôi nhau, tổng $\mathbf{F}_\text{net}$ đi từ gốc của mũi tên đầu tiên tới ngọn của mũi tên cuối cùng (@ex:three-forces).
:::

::: example ex:three-forces (Tổng của ba lực)
Vòng nhỏ trên @fig:force-sum chịu ba lực ghi trong chú thích hình. Các thành phần của hợp lực là tổng các thành phần của các lực:
$$ F_{\text{net},x} = F_{1x} + F_{2x} + F_{3x}, \qquad F_{\text{net},y} = F_{1y} + F_{2y} + F_{3y}. $$
Vậy $F_{\text{net},x} = \qty{4.0}{N} + 0 + \qty{2.0}{N}\cos 225^\circ = \qty{4.0}{N} - \qty{1.41}{N} = \qty{2.59}{N}$, và $F_{\text{net},y} = 0 + \qty{3.0}{N} + \qty{2.0}{N}\sin 225^\circ = \qty{3.0}{N} - \qty{1.41}{N} = \qty{1.59}{N}$. Với các thành phần trước khi làm tròn, độ lớn là $\sqrt{(\qty{2.586}{N})^2 + (\qty{1.586}{N})^2} = \qty{3.03}{N}$, và hướng ở góc $\arctan(1{,}586/2{,}586) = 31{,}5^\circ$ phía trên trục $x$. Một lực thứ tư \qty{3.03}{N} ở góc $211{,}5^\circ$ giữ vòng ở trạng thái cân bằng.
:::

## Đo khối lượng bằng gia tốc

Sút một quả bóng đá, rồi sút một quả bóng bowling mạnh như thế: quả bóng đá bay đi, còn quả bóng bowling gần như không nhúc nhích. Quả bóng bowling có quán tính lớn hơn. Khối lượng là số đo của quán tính này, và ta đo nó bằng một lực và hai gia tốc.

Dùng một lò xo có độ giãn định trước để kéo một xe mẫu, sao cho lực mỗi lần đều như nhau. Đo gia tốc $a_0$ của xe. Bây giờ dùng cùng lò xo đó, với cùng độ giãn, kéo một xe thứ hai, và đo gia tốc $a$ của nó. @fig:mass-by-acceleration cho thấy hai lần kéo. Thí nghiệm cho thấy tỉ số $a_0/a$ không phụ thuộc vào độ lớn của lực: kéo bằng hai lò xo thì cả hai gia tốc đều tăng gấp đôi. Vậy tỉ số này là một tính chất của hai xe.

::: figure fig:mass-by-acceleration {fig=m1-03-mass-by-acceleration width=1 alt="Hai hàng. Ở mỗi hàng, một bàn tay kéo một xe bằng một lò xo có cùng độ giãn. Xe ở trên là xe mẫu 1,00 kilôgam và có mũi tên gia tốc 0,60 mét trên giây bình phương. Xe ở dưới lớn hơn và có mũi tên ngắn hơn, 0,40 mét trên giây bình phương."}
Đo khối lượng bằng gia tốc. Cùng một lò xo, với cùng độ giãn, kéo một xe mẫu \qty{1.00}{kg} và một xe chưa biết khối lượng. Xe mẫu tăng tốc với \qty{0.60}{m/s^2}, xe kia với \qty{0.40}{m/s^2}, nên khối lượng chưa biết là $1{,}00 \times 0{,}60/0{,}40 = \qty{1.50}{kg}$.
:::

::: definition def:mass (Khối lượng)
**Khối lượng** $m$ của một vật là số đo quán tính của vật. Khi cùng một lực gây cho một vật mẫu khối lượng $m_0$ gia tốc $a_0$, và gây cho vật đang xét gia tốc $a$, thì khối lượng của vật là
$$ m = m_0\,\frac{a_0}{a}. $$ {#eq:mass-ratio}
:::

Thí nghiệm còn cho thấy hai điều nữa khiến khối lượng trở thành một đại lượng hữu ích. Thứ nhất, các khối lượng cộng được với nhau: hai xe buộc vào nhau có khối lượng $m_1 + m_2$. Thứ hai, khối lượng của một vật không đổi khi vật chuyển động với các tốc độ trong tập này. Ở tốc độ gần tốc độ ánh sáng, quy tắc đơn giản @eq:mass-ratio không còn đúng, và nhóm tập R xét trường hợp đó.

Khối lượng trong @eq:mass-ratio là [khối lượng quán tính]{.idx}. Một cái cân so sánh một tính chất khác: lực hút của Trái Đất lên hai vật, tức là [khối lượng hấp dẫn]{.idx}. Mọi thí nghiệm đều thấy hai khối lượng này bằng nhau, đến khoảng một phần $10^{15}$ trong các phép thử tốt nhất. Chương 11 so sánh hai khối lượng này, và Chương 13 nêu các phép thử và ý nghĩa của chúng đối với các hệ quy chiếu.

## Kilôgam

Vật mẫu trong @eq:mass-ratio cần có khối lượng bằng một đơn vị. Từ năm 1889 đến năm 2019, [kilôgam]{.idx} là khối lượng của một khối trụ kim loại bằng bạch kim và iriđi, cất giữ gần Paris. Các bản sao của nó lệch dần so với nó khoảng 50 micrôgam trong một thế kỉ, và không ai nói được khối nào đã thay đổi. Từ ngày 20 tháng 5 năm 2019, kilôgam được định nghĩa bằng một giá trị cố định của [hằng số Planck]{.idx} $h$ [@bipm2019]. Trong định nghĩa đó, mét và giây cũng được cố định, nên có thể đo khối lượng ở bất kì phòng thí nghiệm nào đo được độ dài, thời gian và các đại lượng điện với đủ độ cẩn thận.

[Cân Kibble]{.idx key="cân Kibble"} biến $h$ thành một khối lượng, như @fig:kibble-balance cho thấy. Ở chế độ thứ nhất, một cuộn dây đặt trong từ trường của một nam châm có dòng điện $I$ chạy qua. Lực từ tác dụng lên cuộn dây giữ cân bằng trọng lượng $mg$ của quả cân ở phía bên kia. Ở chế độ thứ hai, cuộn dây chuyển động qua cùng từ trường đó với tốc độ $v$, và giữa hai đầu cuộn dây xuất hiện một hiệu điện thế $U$. Từ trường và chiều dài dây triệt tiêu khi ghép hai chế độ, và
$$ mgv = UI. $$ {#eq:kibble}
Hiệu điện thế và cường độ dòng điện được đo dựa vào hai hiệu ứng lượng tử, hiệu ứng Josephson và hiệu ứng Hall lượng tử, mà các hằng số của chúng chứa $h$. Các cân tốt nhất đạt khoảng 1 phần $10^8$ [@robinson2016]. Chương 7 của tập E1 giải thích lực từ tác dụng lên cuộn dây.

::: figure fig:kibble-balance {fig=m1-03-kibble-balance width=0.8 alt="Một cái cân đòn. Một bên treo một vật nặng thử. Bên kia treo một cuộn dây nằm trong một nam châm hình vòng. Các mũi tên chỉ trọng lượng mg hướng xuống, lực từ hướng lên, và trong một hình vẽ thứ hai, cuộn dây chuyển động với tốc độ v, có hiệu điện thế U giữa hai đầu."}
Cân Kibble, không theo tỉ lệ. (a) Chế độ cân: lực từ tác dụng lên cuộn dây có dòng điện $I$ giữ cân bằng trọng lượng $mg$. (b) Chế độ chuyển động: cuộn dây chuyển động với tốc độ $v$, và hiệu điện thế $U$ xuất hiện. Ghép hai chế độ cho $mgv = UI$.
:::

::: check chk:force-and-mass
1. Một lò xo giãn \qty{3.0}{cm} dưới một đơn vị lực. Nếu lò xo tuyến tính, dưới 2,5 đơn vị lực nó giãn bao nhiêu?
2. Một lò xo gây cho một xe \qty{2.0}{kg} gia tốc \qty{0.90}{m/s^2}. Cùng lò xo đó, với cùng độ giãn, gây cho một xe thứ hai gia tốc \qty{0.30}{m/s^2}. Khối lượng của xe thứ hai là bao nhiêu?
3. Hai lực \qty{5.0}{N} tác dụng lên một vật, một lực theo chiều $+x$ và một lực hợp với nó góc \qty{120}{\degree}. Hợp lực có độ lớn và hướng thế nào?
:::
