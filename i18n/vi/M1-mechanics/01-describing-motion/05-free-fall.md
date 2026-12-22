---
title: Rơi tự do
source: content/M1-mechanics/01-describing-motion/05-free-fall.md
source_hash: "f205fe81"
translator: agent:m1ch01
reviewed_by: ""
---

Cầm một quả bóng và một tờ giấy ở cùng độ cao rồi thả chúng ra. Quả bóng chạm đất trước. Bây giờ vo tờ giấy thành một viên chặt rồi làm lại: hai vật chạm đất cùng lúc. Tờ giấy vẫn có khối lượng như trước, nên không phải khối lượng làm nó rơi chậm. Không khí làm nó rơi chậm. Khi không có không khí, mọi vật rơi như nhau, và mục này đo xem chúng rơi như thế nào.

## Mô hình rơi tự do {#sec:model-of-free-fall}

::: model mod:free-fall (Rơi tự do) {lean="none: an empirical model; the data of this section test it"}
Một vật **rơi tự do** khi trọng lực là lực duy nhất làm thay đổi chuyển động của nó. Gần mặt đất, gia tốc của nó như nhau với mọi vật, không đổi và hướng xuống. Với trục $y$ hướng lên,
$$ a_y = -g. $$ {#eq:free-fall}
Mô hình giả thiết rằng lực của không khí nhỏ so với trọng lượng, và độ cao thay đổi ít hơn nhiều so với bán kính Trái Đất.
:::

Số $g$ là [gia tốc rơi tự do]{.idx}. Nó vào khoảng $\qty{9.78}{m/s^2}$ ở xích đạo và $\qty{9.83}{m/s^2}$ ở hai cực, ở mực nước biển [@moritz2000]. Nó giảm khoảng 0,003 phần trăm khi lên cao mỗi \qty{100}{m}. Sách này dùng $g = \qty{9.81}{m/s^2}$ khi không nêu địa điểm. Chương 3 nói lực là gì, và Chương 11 nói vì sao $g$ như nhau với mọi vật.

@fig:free-fall-strobe cho thấy một quả bóng được thả rơi, vẽ sau những bước thời gian bằng nhau. Các khoảng cách tăng dần, vì vận tốc tăng thêm một lượng như nhau sau mỗi bước.

::: figure fig:free-fall-strobe {fig=m1-01-free-fall-strobe width=0.7}
Một quả bóng thả rơi từ trạng thái nghỉ, vẽ sau mỗi \qty{0.1}{s} trong \qty{0.5}{s}. Quãng đường tính từ điểm thả là $\tfrac12 g t^2$: 4,9; 19,6; 44,1; 78,5 và \qty{122.6}{cm}. Vận tốc (các mũi tên bên trái) tăng thêm $\qty{0.98}{m/s}$ sau mỗi bước. Gia tốc (các mũi tên bên phải) như nhau tại mọi điểm.
:::

Dấu cần được chú ý. Kí hiệu $g$ là một số dương, độ lớn của gia tốc. Bản thân gia tốc là $a_y = -g$, vì nó hướng xuống còn trục hướng lên. Với trục hướng xuống, như với quãng đường rơi $d$ ở @sec:velocity, gia tốc là $+g$.

## Rơi và ném {#sec:falls-and-throws}

Rơi tự do là chuyển động có gia tốc không đổi, nên @der:constant-acceleration áp dụng được với $a = -g$ và $y$ thay cho $x$:
$$ v_y = v_{0y} - g t, \qquad y = y_0 + v_{0y} t - \tfrac12 g t^2, \qquad v_y^2 = v_{0y}^2 - 2 g (y - y_0). $$ {#eq:free-fall-equations}

Một chiếc điện thoại tuột khỏi tay ở độ cao \qty{1.0}{m} so với sàn. Nó bắt đầu từ trạng thái nghỉ, nên $v_{0y} = 0$, và nó chạm sàn khi $y - y_0 = -\qty{1.0}{m}$. Phương trình thứ hai cho thời gian rơi, $t = \sqrt{2h/g} = \qty{0.45}{s}$, với $h$ là độ cao. Phương trình thứ ba cho tốc độ khi chạm sàn, $\sqrt{2gh} = \qty{4.4}{m/s}$, tức \qty{16}{km/h}. Nửa giây là rất ngắn. Tay bạn không thể bắt lại chiếc điện thoại khi nó đã rời khỏi các ngón tay.

::: example ex:throw-up (Quả bóng ném lên)
Bạn ném một quả bóng thẳng lên với tốc độ \qty{12}{m/s}. Nó lên cao bao nhiêu, khi nào nó đến điểm cao nhất, và khi nào nó trở về tay bạn?

Chọn $y_0 = 0$ tại bàn tay. Ở điểm cao nhất, vận tốc bằng không trong một khoảnh khắc. Phương trình thứ nhất của @eq:free-fall-equations cho $0 = \qty{12}{m/s} - g t$, nên $t = \qty{12}{m/s} / \const{g} = \qty{1.22}{s}$. Phương trình thứ ba cho độ cao, $y = v_{0y}^2 / 2g = (144/19{,}62)\ \mathrm{m} = \qty{7.34}{m}$. Quả bóng trở về tay khi $y = 0$, nên $(\qty{12}{m/s})\,t - \tfrac12 g t^2 = 0$, và $t = 2 \times \qty{12}{m/s} / \const{g} = \qty{2.45}{s}$. Khi đó $v_y = \qty{12}{m/s} - \const{g} \times \qty{2.45}{s} = -\qty{12}{m/s}$. Quả bóng trở về với tốc độ bằng tốc độ lúc rời tay, và thời gian đi lên bằng thời gian đi xuống.
:::

@fig:ball-up-down-graphs vẽ cú ném này. Đây là câu trả lời đầy đủ cho câu hỏi ở phần mở đầu. Ở điểm cao nhất, $v_y = 0$ và $a_y = -\const{g}$. Gia tốc như nhau tại mọi điểm của chuyển động: khi đi lên, ở điểm cao nhất và khi đi xuống. Đồ thị $v$-$t$ là một đường thẳng. Nó đi qua không ở điểm cao nhất mà không bị gãy, và độ dốc của nó ở đó là $-g$, như ở mọi chỗ khác. @mis:zero-at-the-top bàn về lỗi thường gặp này.

::: figure fig:ball-up-down-graphs {fig=m1-01-ball-up-down-graphs width=0.85}
Quả bóng ở @ex:throw-up. Độ cao là một parabol có đỉnh tại \qty{7.34}{m} và \qty{1.22}{s}. Vận tốc là một đường thẳng đi qua không ở điểm cao nhất. Gia tốc bằng $-\const{g}$ trong suốt chuyển động, kể cả ở điểm cao nhất, nơi đường nét đứt cắt cả ba đồ thị.
:::

## Thứ nguyên và ước lượng {#sec:dimensions-and-estimates}

Bạn có thể tìm dạng của thời gian rơi trước khi giải bất cứ điều gì. Thời gian có thể phụ thuộc vào độ cao $h$, vào $g$ và vào khối lượng $m$. Thứ nguyên của chúng là một độ dài L, một độ dài chia cho bình phương thời gian $\mathrm{L\,T^{-2}}$, và một khối lượng M. Một thời gian phải có thứ nguyên T. Tỉ số $h/g$ có thứ nguyên $\mathrm{T^2}$, nên $\sqrt{h/g}$ là một thời gian. Không đại lượng nào khác chứa khối lượng, nên $m$ không thể có mặt trong một thời gian. Vậy
$$ t = C \sqrt{h/g}, $$
với một số $C$ mà thứ nguyên không cho được. Các phương trình ở @sec:falls-and-throws cho $C = \sqrt{2}$. [Phân tích thứ nguyên]{.idx} cho dạng của một định luật và cho biết khối lượng không thể có mặt, nhưng nó không cho con số.

Kết quả đó cũng nói rằng trong chân không, một cái búa và một chiếc lông chim rơi cùng nhau. Năm 1971, phi hành gia David Scott làm thí nghiệm này trên Mặt Trăng, nơi không có không khí, trong chuyến [Apollo 15]{.idx}. Ông thả một cái búa và một chiếc lông chim ưng từ cùng một độ cao, và chúng chạm đất cùng một lúc. Trên Mặt Trăng $g$ vào khoảng $\qty{1.62}{m/s^2}$, nên rơi \qty{1.6}{m} mất $\sqrt{2 \times 1{,}6/1{,}62}\ \mathrm{s} = \qty{1.4}{s}$. Trên Trái Đất, cùng quãng rơi đó mất \qty{0.57}{s}. @fig:fall-time-vs-height vẽ $t = \sqrt{2h/g}$ cho Trái Đất và cho Mặt Trăng.

::: figure fig:fall-time-vs-height {fig=m1-01-fall-time-vs-height width=0.8}
Thời gian rơi từ trạng thái nghỉ theo độ cao, $t = \sqrt{2h/g}$, trên Trái Đất và trên Mặt Trăng. Các điểm là năm thời gian trung bình ở @sec:measuring-g. Độ cao gấp bốn lần thì thời gian gấp đôi. Thời gian không phụ thuộc vào khối lượng, nên một đường cong dùng được cho mọi vật trên mỗi thiên thể.
:::

::: estimate est:fall-ten-floors (Rơi từ tầng mười)
Một chậu hoa rơi từ ban công tầng mười. Hãy ước lượng thời gian rơi và tốc độ của nó khi chạm đất.

Mỗi tầng cao khoảng \qty{3}{m}, nên $h \approx \qty{30}{m}$. Với $g \approx \qty{10}{m/s^2}$, thời gian là $\sqrt{2 \times 30/10}\ \mathrm{s} \approx \qty{2.4}{s}$ và tốc độ là $\sqrt{2 \times 10 \times 30}\ \mathrm{m/s} \approx \qty{24}{m/s}$, khoảng \qty{90}{km/h}. Không khí làm thời gian dài hơn một chút và tốc độ thấp hơn một chút.
:::

Một [ước lượng]{.idx} dùng các số tròn và cho một hoặc hai chữ số có nghĩa. Nó trả lời những câu hỏi như "vài giây hay vài phút?" trước khi bạn đo. Mỗi ước lượng trong sách này nêu rõ số liệu đầu vào, để bạn có thể thay đổi chúng.

## Khi nào không khí đáng kể {#sec:where-air-matters}

@mod:free-fall bỏ qua không khí. Với một viên bi thép đường kính \qty{2}{cm}, sau khi rơi \qty{1.4}{m}, lực của không khí nhỏ hơn 1 phần trăm trọng lượng. Nó làm thời gian rơi dài thêm chưa tới 0,1 phần trăm. Với chậu hoa ở @est:fall-ten-floors, không khí làm thời gian rơi dài thêm khoảng 5 phần trăm và tốc độ khi chạm đất thấp đi khoảng 10 phần trăm. Với một tờ giấy hay một chiếc lông chim, mô hình không còn đúng: lực của không khí sớm bằng trọng lượng, và vật rơi với tốc độ đều khoảng \qty{1}{m/s}. @fig:air-drag-falls so sánh bốn trường hợp. Chương 4 thêm lực của không khí vào mô hình.

::: figure fig:air-drag-falls {fig=m1-01-air-drag-falls width=0.8}
Tốc độ của một vật rơi từ trạng thái nghỉ theo thời gian. Đường thẳng là rơi tự do. Một viên bi thép bám sát đường thẳng trong suốt khoảng thời gian được vẽ. Một chậu hoa nặng rời khỏi đường thẳng một cách chậm rãi, còn một tờ giấy đạt ngay tốc độ đều khoảng \qty{1}{m/s}. Các đường cong theo mô hình lực của không khí tăng theo bình phương tốc độ.
:::

## Đo g {#sec:measuring-g}

Harnsoongnoen và ba đồng nghiệp đã đo $g$ bằng một chiếc điện thoại [@harnsoongnoen2024]. Một nam châm điện giữ một viên bi thép đường kính \qty{9.5}{mm}. Một công tắc cơ ngắt dòng điện, và viên bi rơi xuống mặt bàn. Micro của điện thoại nghe tiếng tách của công tắc và sau đó là tiếng viên bi chạm bàn. Khoảng thời gian giữa hai âm thanh là thời gian rơi. Họ thả viên bi ba lần từ mỗi độ cao trong năm độ cao $H$, đo từ đáy viên bi đến mặt bàn. Bảng sau cho thời gian trung bình của họ và độ lệch chuẩn (SD) của mỗi bộ ba lần đo.

| $H$ (m) | $t$ trung bình (s) | SD (s) | $g = 2H/t^2$ ($\mathrm{m/s^2}$) |
| --- | --- | --- | --- |
| 0,60 | 0,330 | 0,011 | $11{,}0 \pm 0{,}4$ |
| 0,80 | 0,392 | 0,005 | $10{,}4 \pm 0{,}2$ |
| 1,00 | 0,448 | 0,012 | $10{,}0 \pm 0{,}3$ |
| 1,20 | 0,482 | 0,002 | $10{,}33 \pm 0{,}05$ |
| 1,40 | 0,522 | 0,002 | $10{,}28 \pm 0{,}05$ |

Cách đơn giản là dùng $H = \tfrac12 g t^2$ ở mỗi độ cao, nên $g = 2H/t^2$. [Độ bất định chuẩn]{.idx} của giá trị trung bình của ba thời gian là SD chia cho $\sqrt 3$. Thời gian được bình phương, nên độ bất định tương đối của nó được tính hai lần:
$$ \frac{\delta g}{g} = \sqrt{\left( \frac{\delta H}{H} \right)^2 + \left( 2\,\frac{\delta t}{t} \right)^2}. $$ {#eq:uncertainty-of-g}
Ở \qty{1.00}{m}, $\delta t = \qty{0.012}{s}/\sqrt 3 = \qty{0.0069}{s}$, tức 1,5 phần trăm của $t$. Một độ cao biết chính xác đến \qty{1}{mm} hầu như không thêm gì, nên $\delta g/g = 3{,}1$ phần trăm và $g = 10{,}0 \pm 0{,}3\ \mathrm{m/s^2}$. Cột cuối của bảng cho cả năm kết quả, và @fig:fall-g-per-height vẽ chúng.

::: figure fig:fall-g-per-height {fig=m1-01-fall-g-per-height width=0.8}
Giá trị $g = 2H/t^2$ từ mỗi độ cao trong bảng, cùng độ bất định của nó. Đường nằm ngang là giá trị $g$ tại phòng thí nghiệm, $\qty{9.784}{m/s^2}$. Cả năm điểm đều nằm phía trên đường đó, và điểm cao nhất ứng với lần rơi ngắn nhất.
:::

Bây giờ hãy so sánh với giá trị tại chỗ. Phòng thí nghiệm ở Thái Lan, tại vĩ độ 16 độ và độ cao \qty{176}{m}, nơi công thức của @moritz2000 cho $g = \qty{9.784}{m/s^2}$. Cả năm giá trị đều quá cao, và hai giá trị tốt nhất cao hơn khoảng 10 lần độ bất định của chúng. [Sai số ngẫu nhiên]{.idx key="sai số ngẫu nhiên"} không gây ra điều đó. Các điểm cho thấy một quy luật: lần rơi ngắn nhất cho giá trị cao nhất, và hai lần rơi dài nhất cho các giá trị phù hợp với nhau. Đây là dấu hiệu của một [sai số hệ thống]{.idx}, một sai số như nhau ở mọi lần thả. Giả sử mỗi thời gian đo được đều ngắn đi cùng vài mili giây, hoặc mỗi độ cao đều dài thêm cùng vài xentimét. Khi đó sai số lớn nhất ở lần rơi ngắn nhất, như trên hình.

Một cách phân tích tốt hơn để số liệu tự tìm ra sai số như vậy. Viết $H = \tfrac12 g t^2 + H_0$, trong đó hằng số $H_0$ chứa một sai số của độ cao như nhau ở mọi lần thả, chẳng hạn một độ cao đo từ một điểm sai. Khi đó $H$ là một đường thẳng theo $t^2$, với độ dốc $\tfrac12 g$. Một sai số không đổi làm dịch đường thẳng nhưng không thay đổi độ dốc của nó. Khớp bình phương tối thiểu năm điểm, mỗi điểm có cùng trọng số, cho
$$ g = 9.81 \pm 0.37\ \mathrm{m/s^2}, \qquad H_0 = 5.0 \pm 3.8\ \mathrm{cm}. $$
@fig:fall-data-fit cho thấy đường khớp. Giá trị này phù hợp với giá trị tại chỗ $\qty{9.784}{m/s^2}$. Độ bất định lớn hơn so với khi dùng một độ cao, vì bây giờ hai số được rút ra từ năm điểm. Bài báo khớp cùng đường thẳng đó và công bố $\qty{9.827}{m/s^2}$.

::: figure fig:fall-data-fit {fig=m1-01-fall-data-fit width=0.8}
Độ cao của mỗi lần rơi theo bình phương thời gian trung bình của nó, với độ bất định của $t^2$ là một vạch nằm ngang. Đường liền là đường khớp $H = \tfrac12 g t^2 + H_0$, với độ dốc $\tfrac12 g = \qty{4.91}{m/s^2}$. Đường nét đứt đi qua gốc tọa độ với giá trị $g$ tại chỗ; các điểm nằm phía trên nó từ 2 đến \qty{7}{cm}.
:::

Vì sao mỗi điểm có cùng trọng số? Bản thân SD của ba lần thả là một con số thô. Hai trong năm SD là \qty{0.002}{s}, nhỏ hơn năm lần so với các SD khác, và ba lần thả không cho biết điều đó có thật hay không. Một phép khớp tin vào chúng sẽ phụ thuộc vào chỉ hai điểm. Mục nhỏ này là một mẫu báo cáo thí nghiệm: một giá trị, độ bất định của nó, một bước kiểm tra quy luật của số liệu, và một phép so sánh với một giá trị độc lập.

## Độ bất định và chữ số có nghĩa {#sec:significant-figures}

Máy tính cho kết quả khớp $g = 9{,}8135 \pm 0{,}3747\ \mathrm{m/s^2}$. Phần lớn các chữ số này không có ý nghĩa. Bản thân độ bất định chỉ được biết với sai số khoảng 40 phần trăm: năm điểm trừ đi hai số được khớp còn lại 3 bậc tự do, và $1/\sqrt{2 \times 3} \approx 0{,}4$. Vì vậy hãy ghi nó với một hoặc hai [chữ số có nghĩa]{.idx}, và làm tròn giá trị đến cùng hàng thập phân:
$$ g = 9.8 \pm 0.4\ \mathrm{m/s^2}. $$
Cùng quy tắc đó cho $10{,}0 \pm 0{,}3$ trong bảng, và $10{,}33 \pm 0{,}05$ cho độ cao \qty{1.20}{m}. Một kết quả không có độ bất định không phải là một phép đo. Một kết quả có quá nhiều chữ số khẳng định một độ chính xác mà số liệu không có. Một cách viết gọn đặt độ bất định của các chữ số cuối trong ngoặc: $9{,}8(4)\ \mathrm{m/s^2}$ nghĩa là $9{,}8 \pm 0{,}4\ \mathrm{m/s^2}$, và $9{,}807(3)$ nghĩa là $9{,}807 \pm 0{,}003$.

Bình phương trong @eq:uncertainty-of-g cũng cho bạn biết cách lên kế hoạch cho một phép đo. Thời gian quan trọng gấp đôi độ cao. Một đồng hồ bấm giờ bằng tay có sai số khoảng \qty{0.05}{s}, tức 11 phần trăm của một lần rơi \qty{1}{m} và 22 phần trăm của $g$. Âm thanh ghi bằng điện thoại giảm sai số xuống còn vài mili giây. @fig:timing-error cho thấy độ bất định của $g$ với hai cách đo thời gian. @lab:free-fall-g dùng âm thanh ghi bằng điện thoại.

::: figure fig:timing-error {fig=m1-01-timing-error width=0.8}
Độ bất định tương đối của $g$ từ một lần rơi được đo thời gian, $2\,\delta t/t$, theo độ cao. Với đồng hồ bấm giờ bằng tay ($\delta t = \qty{0.05}{s}$), nó giảm từ 31 phần trăm ở \qty{0.5}{m} xuống 13 phần trăm ở \qty{3}{m}. Với âm thanh ghi bằng điện thoại ($\delta t = \qty{0.005}{s}$), nó nhỏ hơn 10 lần. Thả từ cao hơn có lợi, nhưng chỉ theo $1/\sqrt h$.
:::

::: check chk:free-fall
1. Bạn thả một hòn đá xuống giếng và nghe tiếng nước bắn lên sau \qty{2.0}{s}. Bỏ qua thời gian truyền âm và tìm độ sâu. Độ sâu thật lớn hơn hay nhỏ hơn?
2. Một quả bóng được ném thẳng lên với tốc độ \qty{8.0}{m/s}. Tìm thời gian lên đến điểm cao nhất và độ cao của điểm đó so với bàn tay.
3. Một lần thả từ $H = \qty{0.600}{m}$ kéo dài $t = 0{,}348 \pm 0{,}005\ \mathrm{s}$. Tìm $g$ cùng độ bất định của nó, với số chữ số có nghĩa đúng.
4. Dùng thứ nguyên để chứng tỏ rằng tốc độ của một vật ở cuối quãng rơi từ trạng thái nghỉ qua độ cao $h$ là $C\sqrt{gh}$, với $C$ là một số. Tìm $C$ từ @eq:free-fall-equations.
:::
