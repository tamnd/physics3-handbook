---
title: Định luật hàm mũ
source: content/E2-electronics/03-diodes/02-dio-shockley.md
source_hash: "db9f3e2a"
translator: agent
reviewed_by: ""
---

Các số đo của điốt 1N4148 ở @sec:dio-one-way ẩn chứa một quy luật. Từ $\qty{0.1}{mA}$ đến $\qty{1}{mA}$, hiệu điện thế tăng $\qty{0.13}{V}$; từ $\qty{1}{mA}$ đến $\qty{10}{mA}$, nó tăng $\qty{0.11}{V}$; từ $\qty{10}{mA}$ đến $\qty{100}{mA}$, nó tăng $\qty{0.14}{V}$. Cứ mỗi lần dòng điện tăng mười lần, hiệu điện thế lại tăng thêm gần như cùng một lượng. Quy luật kiểu này có tên gọi: hiệu điện thế là logarit của dòng điện, còn dòng điện là hàm mũ của hiệu điện thế. Mục này đưa ra định luật hàm mũ của điốt và cho biết nó từ đâu mà có. Sau đó mục này trả lời ba câu hỏi: hiệu điện thế thay đổi theo dòng điện thế nào, điốt xử lí tín hiệu nhỏ ra sao, và nhiệt độ gây ra điều gì.

## Một đường thẳng trên thang logarit

::: figure fig:dio-log-curve {fig=e2-03-log-curve width=0.9}
Dòng điện thuận của điốt 1N4148 ở $\qty{25}{°C}$, vẽ trên thang logarit từ $\qty{1}{\mu A}$ đến $\qty{100}{mA}$, theo hiệu điện thế trên nó. Các điểm được đọc từ bảng thông số [@vishay2024diode]. Đường liền là @eq:dio-shockley với $n = 2{,}0$ và $I_\mathrm{S} = \qty{6.8}{nA}$, kèm một điện trở nối tiếp $\qty{0.2}{Ω}$ làm nó cong đi ở phía trên. Trên gần hết khoảng đo, đường này thẳng: hiệu điện thế tăng $\qty{118}{mV}$ mỗi khi dòng điện tăng mười lần. Đường nét đứt có độ dốc của điốt lí tưởng, $n = 1$: $\qty{59}{mV}$ cho mỗi lần tăng mười lần.
:::

Hãy vẽ dòng điện trên thang logarit, như ở @fig:dio-log-curve. Đường cong vốn gập gắt trên thang tuyến tính nay trở thành một đường thẳng. Nó trải qua bốn nấc mười lần của dòng điện, từ $\qty{1}{\mu A}$ đến $\qty{10}{mA}$, và chỉ cong ở trên cùng. Ở đó, điện trở của khối silic và của các chân dẫn bắt đầu chiếm một phần hiệu điện thế. Một đường thẳng trên đồ thị này nghĩa là $\ln I = a + bV$, nên $I$ là hàm mũ của $V$. Định luật ấy đúng cho mọi điốt silic, và cả cho các điốt làm từ vật liệu khác, mỗi loại với hai con số riêng.

::: law law:dio-shockley (Định luật điốt) {lean="none: an empirical law with a fitted ideality factor; the evidence is the measured curve of each diode, as in the data sheet of the 1N4148"}
Khi hiệu điện thế trên điốt là $V_\mathrm{D}$, dòng điện qua nó bằng
$$ I_\mathrm{D} = I_\mathrm{S}\left(\mathrm{e}^{V_\mathrm{D}/(nV_\mathrm{T})} - 1\right) , \qquad V_\mathrm{T} = \frac{k_\mathrm{B}T}{e} , $$ {#eq:dio-shockley}
trong đó $T$ là nhiệt độ của lớp chuyển tiếp và $V_\mathrm{T}$ là *điện áp nhiệt*. $I_\mathrm{S}$ là dòng bão hoà của điốt, còn **hệ số lí tưởng** $n$ là một số thuần tuý nằm giữa 1 và 2.
:::

Mỗi phần của định luật đều có ý nghĩa riêng. Điện áp nhiệt là năng lượng chuyển động nhiệt $k_\mathrm{B}T$ tính ra vôn: ở $\qty{25}{°C}$, nó bằng $\const{k_B} \times \qty{298.15}{K}/\const{e} = \qty{25.7}{mV}$. *Dòng bão hoà* $I_\mathrm{S}$ rất nhỏ, chỉ vài nanôampe với một điốt silic nhỏ, và nó quyết định vị trí của đường cong dọc theo trục hiệu điện thế. Hệ số lí tưởng $n$ quyết định độ dốc của đường cong. Với điện áp thuận vài phần mười vôn, hàm mũ rất lớn, và số hạng $-1$ không đáng kể. Với điện áp ngược lớn hơn vài lần $nV_\mathrm{T}$, hàm mũ gần bằng không, và dòng điện bằng $-I_\mathrm{S}$ dù hiệu điện thế là bao nhiêu. Đó là dòng ngược nhỏ của điốt, và cũng là lí do của cái tên "bão hoà".

Vì sao lại là hàm mũ? Hãy nhớ lại hàng rào thế ở @sec:dio-one-way. Các hạt tải điện ở mỗi bên lớp chuyển tiếp có năng lượng trải trên một khoảng rộng, và số hạt có năng lượng lớn hơn $E$ giảm theo $\mathrm{e}^{-E/(k_\mathrm{B}T)}$. Chỉ những hạt có năng lượng vượt quá đỉnh hàng rào mới đi qua được. Điện áp thuận $V_\mathrm{D}$ hạ hàng rào xuống một lượng $eV_\mathrm{D}$, nên số hạt đi qua được nhân lên $\mathrm{e}^{eV_\mathrm{D}/(k_\mathrm{B}T)} = \mathrm{e}^{V_\mathrm{D}/V_\mathrm{T}}$ lần. Dòng hạt theo chiều ngược lại không phụ thuộc vào hiệu điện thế, và nó cho số hạng $-I_\mathrm{S}$. William Shockley tính ra điều này năm 1949 và được $n = 1$ [@shockley1949]. Trong điốt thật, một số hạt tải điện gặp nhau rồi cùng mất đi ngay trong vùng nghèo, và phần dòng điện đó tăng theo $\mathrm{e}^{V_\mathrm{D}/(2V_\mathrm{T})}$. Vì vậy điốt thật có $n$ nằm giữa 1 và 2, và giá trị này được tìm bằng cách khớp với đường đặc trưng. Với 1N4148, phép khớp ở @fig:dio-log-curve cho $n = 2{,}0$.

## Sáu mươi milivôn cho mỗi mười lần

Định luật dễ dùng hơn khi viết theo chiều ngược lại. Với dòng thuận lớn hơn nhiều so với $I_\mathrm{S}$, ta bỏ số hạng $-1$ rồi lấy logarit:
$$ V_\mathrm{D} = nV_\mathrm{T}\ln\frac{I_\mathrm{D}}{I_\mathrm{S}} . $$ {#eq:dio-voltage}
Khi đó hai dòng $I_1$ và $I_2$ cho hai hiệu điện thế chênh nhau $nV_\mathrm{T}\ln(I_2/I_1)$, và $I_\mathrm{S}$ bị triệt tiêu. Với tỉ số mười lần,
$$ \Delta V_\mathrm{D} = nV_\mathrm{T}\ln 10 = n \times \qty{59.2}{mV} \qquad \text{tại } \qty{25}{°C} . $$ {#eq:dio-decade}
Điốt lí tưởng tăng thêm khoảng $\qty{60}{mV}$ mỗi khi dòng điện qua nó tăng mười lần, còn điốt có $n = 2$ tăng khoảng $\qty{120}{mV}$. Đây là con số hữu ích nhất về điốt. Nó cho biết hiệu điện thế trên một điốt đang dẫn hầu như không phụ thuộc vào dòng điện, và cho biết sự phụ thuộc ấy lớn đến đâu.

::: example ex:dio-decade (Từ 1 mA đến 10 mA)
*Bài toán.* Bảng thông số của 1N4148 cho khoảng $\qty{0.62}{V}$ ở $\qty{1}{mA}$ và $\qty{0.73}{V}$ ở $\qty{10}{mA}$, tại $\qty{25}{°C}$. Từ hai số liệu này, hãy tìm hệ số lí tưởng và dòng bão hoà. Sau đó dự đoán hiệu điện thế ở $\qty{3}{mA}$.

*Lời giải.* Theo @eq:dio-decade, $n = (\qty{0.73}{V} - \qty{0.62}{V})/(\qty{25.69}{mV} \times \ln 10) = 1{,}86$. Khi đó @eq:dio-voltage cho
$$ I_\mathrm{S} = I_\mathrm{D}\,\mathrm{e}^{-V_\mathrm{D}/(nV_\mathrm{T})} = \qty{1.0}{mA} \times \mathrm{e}^{-\qty{0.62}{V}/(1.86 \times \qty{25.69}{mV})} = \qty{2.3}{nA} . $$
Ở $\qty{3}{mA}$, $V_\mathrm{D} = \qty{0.62}{V} + 1{,}86 \times \qty{25.69}{mV} \times \ln 3 = \qty{0.67}{V}$.

*Kiểm tra.* Dòng điện tăng mười lần làm hiệu điện thế tăng thêm $\qty{0.11}{V}$, chứ không làm hiệu điện thế tăng mười lần. Đó là câu trả lời cho câu hỏi ở @fig:dio-predict. Mỗi số liệu chính xác đến khoảng $\qty{0.01}{V}$, nên hiệu của chúng chính xác đến khoảng $\qty{0.014}{V}$, và $n$ chỉ chính xác đến khoảng $\pm 0{,}2$. Phép khớp qua cả bốn số liệu, có tính điện trở nối tiếp, cho $n = 2{,}0$, nằm trong khoảng đó. Còn $I_\mathrm{S}$ thay đổi nhiều hơn hẳn: phép khớp cho $\qty{6.8}{nA}$, gấp ba lần. $I_\mathrm{S}$ là con số làm cho phép khớp đúng với số liệu, chứ không phải một dòng điện mà ta đo được.
:::

Câu cuối của phần kiểm tra đáng được xem lại. Dòng ngược của một điốt 1N4148 thật vào khoảng $\qty{10}{nA}$ ở $\qty{20}{V}$ [@vishay2024diode]. Nó cùng cỡ với $I_\mathrm{S}$, nhưng không phải cùng một con số. Một phần dòng ngược đến từ bề mặt tinh thể và từ các hạt tải điện sinh ra trong lớp chuyển tiếp. Giá trị $I_\mathrm{S}$ tìm bằng phép khớp chỉ thuộc về đường đặc trưng thuận.

## Tín hiệu nhỏ trên điốt

::: figure fig:dio-small-signal {fig=e2-03-small-signal width=0.9}
Đường đặc trưng của 1N4148 gần $\qty{1}{mA}$, trên các thang tuyến tính. Tiếp tuyến tại điểm làm việc, $\qty{1.02}{mA}$ và $\qty{0.613}{V}$, có độ dốc $1/r_\mathrm{d}$ với $r_\mathrm{d} = nV_\mathrm{T}/I_\mathrm{D} = \qty{50}{Ω}$. Với thay đổi vài milivôn, không thể phân biệt đường cong với tiếp tuyến của nó.
:::

Nhiều mạch giữ điốt ở một dòng điện không đổi và chồng lên đó một thay đổi nhỏ. Điốt làm gì với thay đổi ấy? Chương 1 đã hứa trước câu trả lời: gần một điểm làm việc, hãy thay đường cong bằng tiếp tuyến của nó (@fig:dio-small-signal). Độ dốc của @eq:dio-shockley là
$$ \frac{\mathrm{d}I_\mathrm{D}}{\mathrm{d}V_\mathrm{D}} = \frac{I_\mathrm{S}}{nV_\mathrm{T}}\,\mathrm{e}^{V_\mathrm{D}/(nV_\mathrm{T})} \approx \frac{I_\mathrm{D}}{nV_\mathrm{T}} , \qquad\text{nên}\qquad r_\mathrm{d} = \frac{nV_\mathrm{T}}{I_\mathrm{D}} . $$ {#eq:dio-rd}
Với các thay đổi nhỏ, điốt hoạt động như một điện trở $r_\mathrm{d}$, gọi là *điện trở động*. Nó chỉ phụ thuộc vào dòng điện và vào $n$, không phụ thuộc vào kích thước hay hãng sản xuất điốt. Một điốt 1N4148 ở $\qty{1}{mA}$, với $n = 2{,}0$, có $r_\mathrm{d} = \qty{51}{Ω}$, còn ở $\qty{10}{mA}$ thì có $\qty{5.1}{Ω}$. Đường thẳng của mô hình thứ ba ở @sec:dio-one-way có $r = \qty{12}{Ω}$. Đó là độ dốc của một dây cung nối hai điểm cách xa nhau; còn $r_\mathrm{d}$ là độ dốc tại một điểm.

::: example ex:dio-small-signal (Điốt giữ hiệu điện thế ổn định)
*Bài toán.* Một điốt 1N4148 được cấp điện từ nguồn $\qty{5.0}{V}$ qua điện trở $\qty{4.3}{kΩ}$. Hiệu điện thế nguồn tăng thêm $\qty{0.50}{V}$. Hiệu điện thế trên điốt thay đổi bao nhiêu?

*Lời giải.* Ở $\qty{5.0}{V}$, đường tải cắt đường đặc trưng tại $\qty{0.613}{V}$ và $I_\mathrm{D} = (\qty{5.0}{V} - \qty{0.613}{V})/\qty{4.3}{kΩ} = \qty{1.02}{mA}$. Tại đó $r_\mathrm{d} = 2{,}0 \times \qty{25.69}{mV}/\qty{1.02}{mA} = \qty{50}{Ω}$. Đối với phần thay đổi, nguồn thấy một mạch chia điện áp gồm $\qty{4.3}{kΩ}$ ở trên và $r_\mathrm{d}$ ở dưới, nên
$$ \Delta V_\mathrm{D} = \qty{0.50}{V} \times \frac{\qty{50}{Ω}}{\qty{4300}{Ω} + \qty{50}{Ω}} = \qty{5.8}{mV} . $$

*Kiểm tra.* Chính đường đặc trưng cho $\qty{0.618}{V}$ ở $\qty{5.5}{V}$, tức thay đổi $\qty{5.5}{mV}$. Ở đây tiếp tuyến chính xác đến 5 %, vì dòng điện đã thay đổi 11 % và đường đặc trưng hơi cong trên khoảng đó. Nguồn thay đổi 10 % chỉ làm hiệu điện thế trên điốt dịch đi 1 %: điốt là một nguồn điện áp chuẩn thô sơ.
:::

## Nhiệt độ của lớp chuyển tiếp

::: figure fig:dio-temperature {fig=e2-03-temperature width=0.9}
Điện áp thuận của 1N4148 theo nhiệt độ lớp chuyển tiếp, từ $\qty{-40}{°C}$ đến $\qty{150}{°C}$, ở bốn dòng điện không đổi, đọc từ bảng thông số [@vishay2024diode]. Mỗi đường đều đi xuống: giảm $\qty{2.2}{mV}$ mỗi kelvin ở $\qty{0.1}{mA}$, $\qty{1.8}{mV/K}$ ở $\qty{1}{mA}$, $\qty{1.5}{mV/K}$ ở $\qty{10}{mA}$ và $\qty{1.1}{mV/K}$ ở $\qty{100}{mA}$.
:::

Trong định luật, $T$ xuất hiện hai lần. Vậy ở cùng một dòng điện, điốt nóng cần hiệu điện thế lớn hơn hay nhỏ hơn? Điện áp nhiệt tăng theo nhiệt độ, nên điốt nóng lẽ ra cần hiệu điện thế lớn hơn. Nhưng $I_\mathrm{S}$ tăng nhanh hơn nhiều, vì nhiệt giải phóng thêm hạt tải điện. Trong silic, $I_\mathrm{S}$ tăng chừng một phần mười cho mỗi kelvin, và tăng gấp đôi sau mỗi 5 đến 10 kelvin. Vì vậy, ở dòng điện cố định, hiệu điện thế trên điốt giảm khi nó nóng lên. Bảng thông số của 1N4148 cho thấy điều đó (@fig:dio-temperature). Ở $\qty{1}{mA}$, hiệu điện thế giảm khoảng $\qty{1.8}{mV}$ mỗi kelvin, và ở dòng nhỏ hơn thì giảm nhiều hơn một chút. Quy tắc kinh nghiệm cho mọi điốt silic là $\qty{-2}{mV/K}$.

Nhờ đó điốt trở thành một nhiệt kế rẻ tiền. Cấp cho điốt 1N4148 một dòng không đổi $\qty{1}{mA}$, và một đồng hồ đọc được đến $\qty{1}{mV}$ sẽ phân biệt được khoảng nửa kelvin. Nhiều vi mạch đo nhiệt độ của chính chúng theo cách này. Hai dòng điện có tỉ số cố định còn cho kết quả tốt hơn. Theo @eq:dio-voltage, độ chênh hiệu điện thế giữa chúng là $nV_\mathrm{T}\ln(I_2/I_1)$: nó tỉ lệ với chính $T$, và $I_\mathrm{S}$ không còn xuất hiện.

Nhiệt độ cần tính là nhiệt độ của lớp chuyển tiếp, không phải của căn phòng. Điốt tự làm nóng mình bằng công suất $I_\mathrm{D}V_\mathrm{D}$. Bảng thông số cho nhiệt trở từ lớp chuyển tiếp ra không khí, $\qty{350}{K/W}$ với một điốt 1N4148 có chân ngắn. Mỗi oát tiêu thụ trong điốt làm lớp chuyển tiếp nóng hơn không khí $\qty{350}{K}$.

::: example ex:dio-self-heating (Điốt tự làm nóng mình)
*Bài toán.* Một điốt 1N4148 mang dòng không đổi $\qty{100}{mA}$ trong không khí ở $\qty{25}{°C}$. Lúc đầu, hiệu điện thế trên nó là $\qty{0.87}{V}$. Tìm công suất tiêu thụ trong điốt, độ tăng nhiệt độ của lớp chuyển tiếp, và hiệu điện thế khi điốt đã nóng lên.

*Lời giải.* Công suất là $\qty{100}{mA} \times \qty{0.87}{V} = \qty{87}{mW}$. Lớp chuyển tiếp nóng thêm $\qty{87}{mW} \times \qty{350}{K/W} = \qty{30}{K}$, lên $\qty{55}{°C}$. Ở $\qty{100}{mA}$, hiệu điện thế giảm $\qty{1.1}{mV/K}$, nên nó giảm $\qty{30}{K} \times \qty{1.1}{mV/K} = \qty{0.033}{V}$, còn $\qty{0.84}{V}$.

*Kiểm tra.* Công suất bằng khoảng một phần sáu giới hạn $\qty{500}{mW}$, và lớp chuyển tiếp còn thấp hơn xa giới hạn $\qty{175}{°C}$ của nó. Thay đổi của hiệu điện thế nhỏ, nhưng xấp xỉ tác dụng của việc tăng gấp đôi dòng điện, $2{,}0 \times \qty{25.69}{mV} \times \ln 2 = \qty{0.036}{V}$. Số đo trên điốt ở dòng lớn bị trôi trong vài giây khi lớp chuyển tiếp nóng lên. Vì lí do đó, bài thực hành của chương này giữ các dòng điện ở mức nhỏ.
:::

Việc hiệu điện thế giảm theo nhiệt độ ẩn chứa một mối nguy. Hai điốt mắc song song để chia nhau một dòng điện không bao giờ chia đều. Điốt mang dòng lớn hơn sẽ nóng hơn, hiệu điện thế trên nó giảm, và nó lại nhận thêm dòng. Vì vậy, khi cần tải dòng lớn hơn, người ta chỉ mắc song song các điốt nếu mỗi điốt có một điện trở nhỏ mắc nối tiếp.

::: check chk:dio-shockley
1. Tìm điện áp nhiệt ở $\qty{0}{°C}$ và ở $\qty{100}{°C}$.
2. Một điốt có $n = 1{,}0$ mang dòng $\qty{2.0}{mA}$ ở $\qty{0.600}{V}$. Tìm hiệu điện thế trên nó ở $\qty{20}{mA}$ và ở $\qty{0.20}{mA}$, tại $\qty{25}{°C}$.
3. Tìm điện trở động của một điốt có $n = 1{,}5$ ở $\qty{0.10}{mA}$ và ở $\qty{5.0}{mA}$, tại $\qty{25}{°C}$.
4. Một điốt 1N4148 cho $\qty{0.615}{V}$ ở $\qty{1}{mA}$ trong một căn phòng lạnh $\qty{15}{°C}$. Ở $\qty{35}{°C}$, với cùng dòng điện, nó cho bao nhiêu?
:::
