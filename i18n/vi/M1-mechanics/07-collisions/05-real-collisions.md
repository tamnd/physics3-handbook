---
title: Va chạm thực tế
source: content/M1-mechanics/07-collisions/05-real-collisions.md
source_hash: "873ce096"
translator: agent:m1ch07
reviewed_by: ""
---

Một quả bóng đập xuống sàn, một viên đạn găm vào khối gỗ, một tàu thăm dò lượn qua Sao Mộc, một tàu vũ trụ đâm vào một tiểu hành tinh. Cả bốn đều là va chạm, và mỗi va chạm cho bạn thấy một điều mà các xe trên đường ray không cho thấy. Quả bóng cho thấy lực của một va chạm lớn đến đâu, và vì sao ta được phép bỏ qua các lực khác trong lúc đó. Với viên đạn, ta cần động lượng cho một giai đoạn của chuyển động và năng lượng cho giai đoạn tiếp theo. Tàu thăm dò va chạm với hành tinh mà không chạm vào nó. Còn khi một tàu vũ trụ đâm vào một tiểu hành tinh năm 2022, các mảnh vỡ đã đẩy tiểu hành tinh mạnh hơn cả chính con tàu.

## Lực tiếp xúc

Một lần nảy kết thúc trước khi bạn kịp nhìn thấy quả bóng chạm sàn ra sao. Quả bóng quần vợt tiếp xúc với sàn cứng trong khoảng \qty{5}{ms}, còn viên bi thép nhỏ tiếp xúc với khối thép trong vài chục micrô giây [@cross1999]. Trong thời gian này, lực giữa hai vật tăng từ không tới một giá trị đỉnh rồi giảm trở về không, như @fig:contact-force-time cho thấy. Xung lượng của lực là diện tích dưới đường cong, và theo Chương 5 nó bằng độ biến thiên động lượng của mỗi vật. Lực tiếp xúc trung bình là xung lượng chia cho thời gian tiếp xúc:
$$ \bar{F} = \frac{J}{\Delta t} = \frac{\Delta p}{\Delta t} . $$ {#eq:mean-contact-force}
Lực đỉnh lớn hơn lực trung bình. Nếu lực tăng rồi giảm như nửa một sóng sin, diện tích dưới nó là $2F_\text{max}\Delta t/\pi$, nên $F_\text{max} = \pi\bar{F}/2$.

::: figure fig:contact-force-time {fig=m1-07-contact-force-time width=1}
Lực của một sàn cứng lên một quả bóng quần vợt trong một lần nảy, theo một mô hình. Lực tăng rồi giảm như nửa một sóng sin trong thời gian tiếp xúc $\Delta t = \qty{5.0}{ms}$. Diện tích tô đậm là xung lượng $J$. Đường gạch là lực trung bình $\bar{F} = J/\Delta t$, và đường chấm gần trục là trọng lượng của quả bóng, nhỏ hơn giá trị đỉnh khoảng 400 lần.
:::

::: example ex:tennis-ball-force (Lực lên một quả bóng quần vợt đang nảy)
Một quả bóng quần vợt có khối lượng $m = \qty{57}{g}$ được thả từ độ cao $h = \qty{2.54}{m}$ xuống nền bê tông, như trong @ex:tennis-ball-e. Nó nảy lên với $e = 0{,}75$, và sự tiếp xúc kéo dài $\Delta t = \qty{5.0}{ms}$. Tìm xung lượng, lực trung bình và lực đỉnh của sàn lên quả bóng. So sánh chúng với trọng lượng của quả bóng.

*Ước lượng.* Quả bóng chạm sàn với tốc độ khoảng \qty{7}{m/s} và rời đi với tốc độ khoảng \qty{5}{m/s}, nên động lượng của nó thay đổi khoảng $(0{,}06 \times 12)\,\mathrm{N\,s} = \qty{0.7}{N s}$. Trong \qty{5}{ms}, điều này ứng với một lực khoảng \qty{140}{N}.

*Lời giải.* Với $g = \const{g}$, quả bóng chạm sàn với tốc độ $v_1 = \sqrt{2gh} = \qty{7.06}{m/s}$ và rời đi với tốc độ $e v_1$ hướng lên. Động lượng thay đổi một lượng
$$ J = m(1 + e)v_1 = \qty{0.704}{N s} , $$
nên lực trung bình và lực đỉnh là
$$ \bar{F} = \frac{J}{\Delta t} = \qty{141}{N} , \qquad F_\text{max} = \frac{\pi \bar{F}}{2} = \qty{221}{N} . $$
Trọng lượng của quả bóng là $mg = \qty{0.559}{N}$. Lực đỉnh lớn hơn khoảng 400 lần.

*Kiểm tra.* Trong lúc tiếp xúc, trọng lượng cho xung lượng $mg\,\Delta t = \qty{0.0028}{N s}$, chỉ bằng 0,4 phần trăm của $J$. Vậy ta có lí khi coi lần nảy là một va chạm không có ngoại lực và dùng các vận tốc ngay trước và ngay sau nó.
:::

Nhờ thế mà các định luật va chạm cho kết quả tốt đến vậy. Lực giữa các vật lớn hơn trọng lượng, lực ma sát hay lực đẩy của bàn tay hàng trăm lần. Trong [thời gian tiếp xúc]{.idx} ngắn, xung lượng của các ngoại lực này nhỏ, nên tổng động lượng của các vật ngay trước và ngay sau va chạm gần như bằng nhau. Trước và sau đó thì ta lại phải tính đến các ngoại lực.

## Con lắc đạn đạo

Một viên đạn bay nhanh đến đâu? Năm 1742, [Benjamin Robins]{.idx key="Robins, Benjamin"} trả lời câu hỏi này bằng [một khối gỗ nặng treo như một con lắc]{.idx key="con lắc đạn đạo"}. Viên đạn đập vào khối gỗ và nằm lại trong đó, rồi khối gỗ đung đưa lên tới một độ cao $h$ dễ đo. @fig:ballistic-pendulum cho thấy hai giai đoạn.

::: figure fig:ballistic-pendulum {fig=m1-07-ballistic-pendulum width=1}
Con lắc đạn đạo. (a) Một viên đạn khối lượng $m$ với tốc độ $v$ đập vào một khối gỗ khối lượng $M$ đứng yên, treo trên hai sợi dây. (b) Ngay sau va chạm, trước khi khối gỗ kịp dịch chuyển, khối gỗ và viên đạn chuyển động cùng nhau với tốc độ $V$. (c) Khối gỗ đung đưa lên tới khi dừng lại ở độ cao $h$. Động lượng giữ nguyên trong va chạm, từ (a) đến (b). Cơ năng giữ nguyên trong lúc đung đưa, từ (b) đến (c).
:::

Mỗi giai đoạn giữ nguyên một đại lượng nhưng không giữ đại lượng kia. Va chạm là va chạm mềm. Nó ngắn đến mức khối gỗ không dịch chuyển trong lúc đó, nên các sợi dây vẫn thẳng đứng, và không có ngoại lực nằm ngang nào tác dụng. Vậy động lượng giữ nguyên, theo @eq:sticky:
$$ m v = (m + M)\,V . $$
Trong lúc đung đưa, các sợi dây kéo vuông góc với đường đi nên không sinh công, chỉ có trọng lực sinh công. Vậy cơ năng giữ nguyên, theo Chương 6: $\tfrac12 (m + M)V^2 = (m + M)\,g h$, và $V = \sqrt{2gh}$. Kết hợp hai kết quả, ta được
$$ v = \frac{m + M}{m}\,\sqrt{2gh} . $$ {#eq:ballistic-pendulum}
Bạn phải dùng đúng định luật cho mỗi giai đoạn. Động lượng của khối gỗ và viên đạn không giữ nguyên trong lúc đung đưa, vì các sợi dây và trọng lực kéo chúng. Động năng không giữ nguyên trong lúc va chạm. Một học sinh dùng năng lượng cho cả hai giai đoạn, $\tfrac12 m v^2 = (m + M)\,g h$, sẽ nhận được một tốc độ quá nhỏ.

::: example ex:ballistic-pendulum (Một con lắc đạn đạo trong phòng thí nghiệm)
Một viên đạn khối lượng $m = \qty{10.0}{g}$ đập vào một khối gỗ khối lượng $M = \qty{2.00}{kg}$ và nằm lại trong đó. Khối gỗ lên cao thêm $h = \qty{5.0}{cm}$. Tìm tốc độ của viên đạn và phần động năng của nó còn lại sau va chạm.

*Ước lượng.* Khối gỗ đung đưa lên vài xentimét, nên sau va chạm nó chuyển động với tốc độ khoảng \qty{1}{m/s}. Viên đạn nhẹ hơn 200 lần, nên trước đó nó bay nhanh hơn khoảng 200 lần.

*Lời giải.* Với $g = \const{g}$, khối gỗ bắt đầu đung đưa với tốc độ $V = \sqrt{2gh} = \qty{0.990}{m/s}$, và theo @eq:ballistic-pendulum
$$ v = \frac{m + M}{m}\,V = \qty{199}{m/s} . $$
Theo @eq:sticky-energy-ratio, phần động năng còn lại sau va chạm là
$$ \frac{m}{m + M} = 0.0050 . $$
Chỉ 0,50 phần trăm động năng của viên đạn còn lại. Phần còn lại làm nóng và làm biến dạng viên đạn và khối gỗ.

*Kiểm tra.* Nếu chỉ dùng định luật bảo toàn năng lượng, ta sẽ được $v = \sqrt{2(m + M)gh/m} = \qty{14}{m/s}$, quá chậm đối với một viên đạn. Đáp số \qty{199}{m/s} là tốc độ của một viên đạn súng hơi: hợp lí.
:::

## Trợ lực hấp dẫn

Một tàu thăm dò vũ trụ bay sát qua một hành tinh không chạm vào nó, nhưng vẫn va chạm với nó. Tàu đến từ rất xa, hành tinh kéo nó vào một đường cong, và tàu lại rời đi. Trước và sau đó, hai vật ở xa nhau và không tác dụng lên nhau. Chỉ trạng thái đầu và trạng thái cuối có ý nghĩa đối với các định luật về động lượng và năng lượng, nên đây là một va chạm.

::: definition def:gravity-assist (Trợ lực hấp dẫn)
**Trợ lực hấp dẫn** là một lần bay sát qua một hành tinh của một tàu thăm dò vũ trụ, làm thay đổi tốc độ và hướng của tàu trong hệ quy chiếu gắn với Mặt Trời. Hành tinh truyền năng lượng cho tàu, hoặc lấy năng lượng của tàu, chỉ thông qua lực hấp dẫn.
:::

Hãy xét lần bay qua trong hệ quy chiếu gắn với hành tinh. Lực hấp dẫn là một lực thế, nên tàu rời đi với cùng tốc độ $u$ mà nó có khi đến. Va chạm là đàn hồi, và hành tinh nặng đến mức hầu như không dịch chuyển. Chỉ có hướng của tàu thay đổi, theo một góc phụ thuộc vào việc tàu bay qua gần đến đâu. Đây là trường hợp $m_1 \ll m_2$ của @fig:velocity-diagram-cm: khối tâm chuyển động cùng hành tinh, và vận tốc của tàu quay trên một đường tròn bán kính $u$ quanh nó.

Bây giờ hãy xét cùng lần bay qua đó trong hệ quy chiếu gắn với Mặt Trời, trong đó hành tinh chuyển động với vận tốc $\mathbf{U}$. Theo @eq:cm-frame-velocity, vận tốc của tàu là $\mathbf{U} + \mathbf{u}$ trước lần bay qua và $\mathbf{U} + \mathbf{u}'$ sau đó, với $\lvert\mathbf{u}'\rvert = \lvert\mathbf{u}\rvert$. Hai vận tốc khác nhau về hướng và cả về độ lớn, như @fig:gravity-assist-frames cho thấy. Mức tăng lớn nhất đạt được khi tàu gặp hành tinh trực diện và bị bật thẳng trở lại. Khi đó va chạm đàn hồi của @eq:elastic-1d, với $m_2 \gg m_1$, cho $v_{1\mathrm{f}} = -v_{1\mathrm{i}} + 2v_{2\mathrm{i}}$. Một tàu đến với tốc độ $v$ về phía một hành tinh có tốc độ $U$ sẽ rời đi với
$$ v_\mathrm{f} = v + 2U . $$ {#eq:gravity-assist-head-on}
Một quả bóng quần vợt gặp trực diện một cây vợt đang vung tới cũng tăng tốc theo đúng cách đó.

::: figure fig:gravity-assist-frames {fig=m1-07-gravity-assist-frames width=1}
Một lần trợ lực hấp dẫn tại Sao Mộc. (a) Trong hệ quy chiếu gắn với Sao Mộc, tàu đến và rời đi với cùng tốc độ $u$, và đường đi của nó quay $90^\circ$. (b) Trong hệ quy chiếu gắn với Mặt Trời, Sao Mộc chuyển động với vận tốc $\mathbf{U}$. Vận tốc của tàu là $\mathbf{U} + \mathbf{u}$ trước lần bay qua và $\mathbf{U} + \mathbf{u}'$ sau đó. Mũi tên thứ hai dài hơn: tàu đã tăng tốc.
:::

::: example ex:jupiter-assist (Một tàu thăm dò bay qua Sao Mộc)
Sao Mộc chuyển động quanh Mặt Trời với tốc độ $U = \qty{13.06}{km/s}$ [@williams2024jupiter]. Một tàu thăm dò khối lượng $m = \qty{1000}{kg}$ đến với tốc độ $u = \qty{10.0}{km/s}$ so với Sao Mộc, vuông góc với vận tốc của Sao Mộc. Sao Mộc làm đường đi của tàu quay $90^\circ$, để tàu rời đi theo hướng chuyển động của Sao Mộc. Tìm tốc độ của tàu so với Mặt Trời trước và sau lần bay qua, và năng lượng mà tàu nhận thêm.

*Ước lượng.* Trước lần bay qua, hai vận tốc vuông góc với nhau, và sau đó chúng cùng hướng. Vậy tốc độ tăng từ hơn \qty{13}{km/s} một chút lên $(13 + 10)\,\mathrm{km/s} = \qty{23}{km/s}$.

*Lời giải.* Trước lần bay qua, theo định lí Pythagoras,
$$ v_\mathrm{i} = \sqrt{U^2 + u^2} = \qty{16.45}{km/s} , $$
và sau đó
$$ v_\mathrm{f} = U + u = \qty{23.06}{km/s} . $$
Tàu tăng tốc thêm $\qty{6.61}{km/s}$. Động năng của nó tăng thêm
$$ \Delta K = \tfrac12 m (v_\mathrm{f}^2 - v_\mathrm{i}^2) = \qty{1.306e11}{J} . $$

*Kiểm tra.* Năng lượng đến từ Sao Mộc. Động lượng của tàu thay đổi một lượng $m\,\Delta\mathbf{u}$, có độ lớn $m u\sqrt{2}$, và Sao Mộc, có khối lượng $M = \qty{1.898e27}{kg}$, nhận độ biến thiên ngược lại. Tốc độ của nó thay đổi $\Delta V = \sqrt{2}\,m u/M = \qty{7.5e-21}{m/s}$. Lượng này quá nhỏ để đo được, nhưng năng lượng của Sao Mộc thay đổi một lượng $M\,\mathbf{U} \cdot \Delta\mathbf{V}$. Góc giữa $\mathbf{U}$ và $\Delta\mathbf{V}$ là $135^\circ$, nên độ biến thiên này là $\qty{-1.306e11}{J}$, đúng bằng năng lượng mà tàu nhận thêm. Để quay $90^\circ$ ở tốc độ này, tàu bay qua ở khoảng cách chừng 7,3 lần bán kính Sao Mộc tính từ tâm của nó, trên một hypebol (Chương 12, @sec:conic-kinds).
:::

Một tàu thăm dò cũng có thể mất tốc độ trong một lần trợ lực hấp dẫn, nếu nó bay qua phía trước hành tinh, để đường đi của nó quay theo chiều ngược lại. Các tàu thăm dò tới Sao Thủy làm như vậy để xuống gần Mặt Trời hơn. Hai [tàu Voyager]{.idx key="Voyager"}, phóng năm 1977, đã dùng Sao Mộc và Sao Thổ để tới các hành tinh bên ngoài sớm hơn nhiều so với khi chỉ dùng tên lửa của chúng.

## Một tàu vũ trụ đâm vào một tiểu hành tinh

Ngày 26 tháng 9 năm 2022 lúc 23:14 UTC, tàu vũ trụ của [Thử nghiệm Chuyển hướng Tiểu hành tinh Đôi (DART)]{.idx key="DART (Thử nghiệm Chuyển hướng Tiểu hành tinh Đôi)"} của NASA đâm vào [Dimorphos]{.idx}, một tiểu hành tinh nhỏ quay quanh một tiểu hành tinh lớn hơn, [Didymos]{.idx} [@cheng2023]. Đây là lần thử đầu tiên một cách đẩy một tiểu hành tinh ra khỏi một đường đi hướng về Trái Đất. DART có khối lượng $\qty{579.4}{kg}$ và đâm vào với tốc độ $\qty{6.14}{km/s}$ so với Dimorphos. Dimorphos dài khoảng \qty{177}{m}, và khối lượng của nó gần tám triệu lần khối lượng của DART. @fig:dart-geometry cho thấy các hướng chuyển động trong vụ va chạm.

::: figure fig:dart-geometry {fig=m1-07-dart-geometry width=1}
Vụ va chạm DART, không theo tỉ lệ. Dimorphos quay quanh Didymos ở khoảng cách \qty{1.206}{km}, mỗi vòng 11,92 giờ. DART đâm vào Dimorphos gần như trực diện, ngược chiều chuyển động trên quỹ đạo của nó, ở góc $14^\circ$ so với hướng của quỹ đạo. Các mảnh vỡ, tức vật chất bắn ra, bay ra từ miệng hố, ngược trở lại theo đường đi của DART. Lực đẩy của cú đâm và của vật chất bắn ra làm Dimorphos chậm lại trên quỹ đạo của nó.
:::

Nếu DART chỉ cắm vào Dimorphos, va chạm sẽ là va chạm mềm, và @eq:sticky sẽ cho độ biến thiên vận tốc của Dimorphos. Nhưng cú đâm đã bắn ra một đám mây lớn gồm đá và bụi ngược về phía mà DART đã đến. Theo định luật 3 Newton, vật chất bắn ra đẩy Dimorphos theo chiều kia, theo hướng mà DART chuyển động. Vậy động lượng mà Dimorphos nhận được lớn hơn động lượng mà DART mang tới.

::: definition def:momentum-enhancement (Hệ số khuếch đại động lượng)
Trong một cú [va chạm động năng]{.idx} lên một tiểu hành tinh, **hệ số khuếch đại động lượng** $\beta$ là động lượng mà tiểu hành tinh nhận được chia cho động lượng của vật va chạm. Khi không có vật chất bắn ra, $\beta = 1$.
:::

Trong mô hình đơn giản nhất, [vật chất bắn ra]{.idx} bay thẳng ngược lại theo đường đi của vật va chạm. Dọc theo hướng của quỹ đạo,
$$ M\,\Delta v_T = \beta\, m\, U_T , $$ {#eq:momentum-enhancement}
trong đó $M$ là khối lượng của tiểu hành tinh và $m$ là khối lượng của vật va chạm. $U_T$ là thành phần vận tốc của vật va chạm dọc theo quỹ đạo, và $\Delta v_T$ là độ biến thiên tốc độ quỹ đạo của tiểu hành tinh.

::: example ex:dart-beta (Vật chất bắn ra đã đẩy mạnh đến đâu?)
DART, khối lượng $m = \qty{579.4}{kg}$, đâm vào Dimorphos với thành phần vận tốc $U_T = \qty{5.961}{km/s}$ ngược chiều quỹ đạo của Dimorphos. Tốc độ quỹ đạo của Dimorphos giảm $\Delta v_T = \qty{2.70}{mm/s}$ [@cheng2023]. Dimorphos gần với một ellipsoid có các trục \qty{177}{m}, \qty{174}{m} và \qty{116}{m}. Nếu khối lượng riêng của nó là $\qty{2400}{kg/m^3}$, thể tích của nó là $\tfrac{\pi}{6} \times 177 \times 174 \times 116\,\mathrm{m^3} = \qty{1.87e6}{m^3}$ và khối lượng của nó là $M = \qty{4.49e9}{kg}$. Tìm $\beta$.

*Ước lượng.* Không có vật chất bắn ra, Dimorphos sẽ chậm đi khoảng $\qty{600}{kg} \times \qty{6000}{m/s} / \qty{4.5e9}{kg} = \qty{0.8}{mm/s}$. Độ biến thiên đo được lớn hơn ba đến bốn lần.

*Lời giải.* Khi không có vật chất bắn ra, độ biến thiên sẽ là
$$ \Delta v_0 = \frac{m U_T}{M} = \qty{0.769}{mm/s} . $$
Theo @eq:momentum-enhancement,
$$ \beta = \frac{M\,\Delta v_T}{m U_T} = 3.51 . $$

*Kiểm tra.* Phân tích đầy đủ của @cheng2023 tính đến hướng đo được của vật chất bắn ra và hình dạng của cả hai tiểu hành tinh. Giá trị $\beta$ của phân tích đó với cùng khối lượng riêng là 3,61, với độ bất định khoảng 0,2. Kết quả của mô hình đơn giản gần với giá trị đó. Vật chất bắn ra mang khoảng hai lần rưỡi động lượng của chính DART. Khối lượng riêng của Dimorphos chưa được biết rõ, và $\beta$ tăng theo nó: @lab:dart và @exr:dart-density khảo sát điều này.
:::

Giá trị $\beta$ lớn hơn 1 nhiều là tin tốt cho việc [bảo vệ Trái Đất]{.idx key="bảo vệ Trái Đất"}: với một tiểu hành tinh xốp, giống như một đống đá vụn, một tàu vũ trụ có thể truyền cho nó động lượng lớn hơn nhiều so với động lượng của chính tàu. Độ biến thiên \qty{2.7}{mm/s} trông rất nhỏ, nhưng nó đã làm chu kì quỹ đạo của Dimorphos quanh Didymos thay đổi hơn nửa giờ, và các kính thiên văn trên Trái Đất đã đo được sự thay đổi đó [@thomas2023]. @lab:dart dùng phép đo này.

::: check chk:real-collisions
1. Một quả bóng $\qty{0.16}{kg}$ đập vào một cây gậy với tốc độ $\qty{40}{m/s}$ và rời đi với tốc độ $\qty{50}{m/s}$ theo chiều ngược lại. Sự tiếp xúc kéo dài $\qty{1.0}{ms}$. Tìm lực trung bình.
2. Trong con lắc đạn đạo, vì sao ta không được dùng định luật bảo toàn động lượng cho lúc đung đưa?
3. Một tàu thăm dò bay với tốc độ $\qty{10}{km/s}$ gặp trực diện Sao Thổ, đang chuyển động với tốc độ $\qty{9.7}{km/s}$, và bị bật thẳng trở lại. Nó rời đi nhanh đến đâu so với Mặt Trời?
4. Nếu $\beta$ bằng 1 đối với DART, độ biến thiên tốc độ quỹ đạo của Dimorphos sẽ lớn hơn hay nhỏ hơn giá trị đo được, và khác bao nhiêu lần?
:::
