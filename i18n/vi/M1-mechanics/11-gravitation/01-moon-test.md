---
title: Phép thử Mặt Trăng
source: content/M1-mechanics/11-gravitation/01-moon-test.md
source_hash: "0fa24715"
translator: agent:m1ch11
reviewed_by: ""
---

Một vật chuyển động với tốc độ không đổi trên đường tròn bán kính $r$ với chu kì $T$ có tốc độ $v = 2\pi r/T$. Gia tốc của nó hướng về tâm và có độ lớn $v^2/r$, đó là gia tốc hướng tâm của Chương 2. Viết theo chu kì,
$$ a = \frac{v^2}{r} = \frac{4\pi^2 r}{T^2} . $$ {#eq:moon-acceleration}
Quỹ đạo của Mặt Trăng gần như là một đường tròn. Vì thế @eq:moon-acceleration cho gia tốc của Mặt Trăng từ hai con số mà các nhà thiên văn đo được chính xác: khoảng cách và chu kì của nó. Mục này so sánh gia tốc đó với gia tốc $g$ của một quả táo gần mặt đất.

## Gia tốc của Mặt Trăng

Khoảng cách trung bình từ tâm Trái Đất đến tâm Mặt Trăng là $r = \qty{3.844e8}{m}$ [@williams2024]. Mặt Trăng đi hết một vòng quanh Trái Đất, đo so với các ngôi sao, trong $T = \qty{27.3217}{d}$. Đó là [tháng thiên văn]{.idx}. Tháng của các tuần trăng, từ một lần trăng non đến lần sau, dài hơn, bằng 29,5 ngày. Lí do là trong cùng thời gian đó Trái Đất chuyển động trên quỹ đạo của chính nó, nên Mặt Trời không phải là một mốc cố định. @fig:sidereal-month minh hoạ điều này. Với tháng thiên văn, @eq:moon-acceleration cho
$$ a_\text{Moon} = \frac{4\pi^2 \times \qty{3.844e8}{m}}{(\qty{27.3217}{d})^2} = \qty{2.72e-3}{m/s^2} . $$
Đó là một gia tốc nhỏ. Xét một vật lúc đầu không có vận tốc theo phương nối với Trái Đất. Trong một phút, nó rơi về phía Trái Đất một quãng $\tfrac12 a t^2 = \qty{4.90}{m}$, chính là khoảng hở trên @fig:moon-falls.

::: figure fig:sidereal-month {fig=m1-11-sidereal-month width=0.85 alt="A view from above, not to scale: the Sun in the middle, and an arc of the orbit of the Earth. At t = 0 the Moon lies between the Earth and the Sun: a new Moon. After 27.3 days the Earth has moved 26.9 degrees along its orbit. The Moon points again to the same far star, but it is not yet on the line to the Sun: it must turn 26.9 degrees more. The next new Moon comes after 29.5 days."}
Tháng thiên văn và tháng của các tuần trăng, nhìn từ trên xuống, không theo tỉ lệ. Trong 27,3 ngày, Mặt Trăng quay một vòng so với các ngôi sao, nhưng trong cùng thời gian đó Trái Đất đi được $26{,}9^\circ$ trên quỹ đạo của nó. Mặt Trăng phải quay thêm $26{,}9^\circ$ nữa mới lại nằm giữa Trái Đất và Mặt Trời, nên lần trăng non tiếp theo đến sau 29,5 ngày.
:::

Gia tốc của một quả táo gần mặt đất là $g$, khoảng \qty{9.8}{m/s^2}. Tỉ số của hai gia tốc là
$$ \frac{g}{a_\text{Moon}} \approx 3600 . $$
Tỉ số của hai khoảng cách đến tâm Trái Đất là $r/R_\oplus$, với bán kính trung bình của Trái Đất $R_\oplus = \const{R_E_mean}$. Tỉ số này bằng 60,3. Bình phương của nó bằng 3640. Hai con số khớp nhau đến khoảng một phần trăm: gia tốc giảm theo nghịch đảo bình phương khoảng cách đến tâm Trái Đất.

::: experiment xp:moon-test (Phép thử Mặt Trăng)
Nếu lực hút của Trái Đất lên một vật giảm theo $1/r^2$, với $r$ là khoảng cách đến tâm Trái Đất, thì gia tốc của Mặt Trăng phải là
$$ a_\text{Moon} = g \left( \frac{R_\oplus}{r} \right)^2 . $$ {#eq:moon-test}
Newton đã làm phép thử này trong Quyển 3 của *Principia* [@newton1999, Quyển 3, Mệnh đề 4]. Ông lấy khoảng cách đến Mặt Trăng bằng 60 lần bán kính Trái Đất, và tháng thiên văn bằng 27 ngày 7 giờ 43 phút. Với chu vi Trái Đất, ông lấy 123 249 600 bộ Paris, theo cuộc đo đạc của Pháp thời đó. Từ các số liệu này, ông tìm được quãng đường Mặt Trăng rơi về phía Trái Đất trong một phút: khoảng 15 bộ Paris. Gần mặt đất, định luật nghịch đảo bình phương làm gia tốc lớn hơn $60^2$ lần. Quãng đường rơi tỉ lệ với tích của gia tốc và bình phương thời gian. Vì thế một vật gần mặt đất phải rơi cũng 15 bộ đó trong một giây, một thời gian ngắn hơn 60 lần. [Huygens]{.idx} đã đo chiều dài của một con lắc đếm giây ở Paris. Từ đó Newton tìm được rằng một vật gần mặt đất rơi 15 bộ Paris, 1 insơ và $1\tfrac79$ ligne trong giây đầu tiên. Hai quãng đường rơi khớp nhau tốt hơn một phần trăm.
:::

Ta gọi phép so sánh này là **phép thử Mặt Trăng**. @fig:moon-test-numbers trình bày nó với các số liệu ngày nay và với các khoảng cách theo đúng tỉ lệ.

::: figure fig:moon-test-numbers {fig=m1-11-moon-test-numbers width=1}
Phép thử Mặt Trăng với các số liệu ngày nay. Trái Đất và Mặt Trăng được vẽ đúng tỉ lệ trên một đường thẳng, cách nhau 60,3 lần bán kính Trái Đất. Gia tốc rơi tự do ở mặt đất bằng 3600 lần gia tốc hướng tâm của Mặt Trăng, và bình phương tỉ số các khoảng cách bằng 3640.
:::

::: example ex:moon-test (Phép thử Mặt Trăng với các số tròn)
Hãy làm phép thử Mặt Trăng với các số tròn mà Newton đã dùng: Mặt Trăng ở cách 60 lần bán kính Trái Đất, với bán kính Trái Đất $R = \const[3]{R_E_mean}$, và tháng $T = \qty{27.3}{d}$. Lấy $g = \qty{9.80}{m/s^2}$.

*Lời giải.* Khoảng cách đến Mặt Trăng là $60R$, nên $r = \qty{3.82e8}{m}$. Theo @eq:moon-acceleration, gia tốc của nó là
$$ a = \frac{4\pi^2 r}{T^2} = \qty{2.71e-3}{m/s^2} . $$
Định luật nghịch đảo bình phương dự đoán
$$ a_\text{pred} = \frac{g}{60^2} = \qty{2.72e-3}{m/s^2} . $$
Hai giá trị sai khác nhau chưa đến một phần trăm.

*Kiểm tra.* Tỉ số $g/a$ phải gần bằng $60^2 = 3600$. Ở đây nó bằng $9{,}80/0{,}00271 = 3{,}62 \times 10^3$.
:::

Vì sao các giá trị không khớp nhau hoàn toàn? Số liệu chính xác đến nhiều chữ số, tốt hơn mức một phần trăm rất nhiều. Lí do là Trái Đất không đứng yên. Mặt Trăng hút Trái Đất như Trái Đất hút Mặt Trăng, và cả hai chuyển động quanh khối tâm chung của chúng. Chương 12 cho thấy khi đó gia tốc của Mặt Trăng so với Trái Đất là $G(M + m)/r^2$. Ở đây $m$ là khối lượng của Mặt Trăng, bằng một phần tám mươi mốt khối lượng Trái Đất. Điều đó làm giá trị dự đoán tăng thêm 1,2 phần trăm. Mặt Trời cũng hút cả hai vật, và nó làm quỹ đạo của Mặt Trăng thay đổi một chút. Newton biết cả hai hiệu chỉnh này và đã bàn về chúng trong *Principia*. @fig:moon-test-correction cho thấy giá trị đo được và hai giá trị dự đoán.

::: figure fig:moon-test-correction {fig=m1-11-moon-test-correction width=1.0 alt="(a) The Earth as a disc, with the common centre of mass C of the Earth and the Moon inside it, 4670 kilometres from the centre of the Earth. A dashed circle about C is the path of the centre of the Earth. The Moon is to the right, at 60.3 Earth radii, not to scale. (b) Three values of the acceleration of the Moon, in units of 0.001 metres per second squared: measured from the orbit, 2.723; predicted with the Earth fixed, GM over r squared, 2.698, 0.9 percent low; predicted with the Earth free to move, G times M plus m over r squared, 2.731, 1.2 percent higher and 0.3 percent above the measured value."}
Vì sao phép thử Mặt Trăng không khớp hoàn toàn. (a) Trái Đất và Mặt Trăng cùng chuyển động quanh khối tâm chung C. Điểm này cách tâm Trái Đất 4670 km, nằm bên trong Trái Đất. (b) Giá trị dự đoán $GM/r^2$ nhỏ hơn 0,9 phần trăm so với gia tốc đo được $4\pi^2 r/T^2$. Giá trị dự đoán $G(M + m)/r^2$ lớn hơn 1,2 phần trăm, cao hơn giá trị đo được 0,3 phần trăm. Phần lớn chênh lệch còn lại đến từ lực hút của Mặt Trời.
:::

## Định luật nghịch đảo bình phương từ số liệu

Phép thử Mặt Trăng chỉ dùng hai điểm: mặt đất và Mặt Trăng. Hai điểm thì khớp với nhiều định luật. Một phép thử tốt hơn dùng nhiều vật chuyển động quanh cùng một tâm ở những khoảng cách khác nhau. Sao Mộc có bốn vệ tinh lớn, do Galileo tìm ra năm 1610. Với mỗi vệ tinh, @eq:moon-acceleration cho gia tốc hướng về Sao Mộc từ bán kính và chu kì quỹ đạo của nó.

Giả sử gia tốc tuân theo một quy luật lũy thừa, $a = C r^n$. Khi đó $\log a = \log C + n \log r$, và trên các trục log-log, các điểm nằm trên một đường thẳng có hệ số góc $n$. Định luật nghịch đảo bình phương dự đoán $n = -2$. @fig:inverse-square-check trình bày phép thử này. Bốn vệ tinh của Sao Mộc nằm trên một đường thẳng có hệ số góc $-2{,}000$. Quả táo và Mặt Trăng nằm trên một đường thẳng thứ hai có hệ số góc $-2$. Đường này thấp hơn vì Trái Đất có khối lượng nhỏ hơn Sao Mộc.

::: figure fig:inverse-square-check {fig=m1-11-inverse-square-check width=0.9}
Gia tốc hướng về tâm theo khoảng cách đến tâm, trên các trục log-log. Với Trái Đất, đường thẳng có hệ số góc $-2$ đi qua quả táo ở mặt đất cũng đi qua Mặt Trăng. Với Sao Mộc, bán kính và chu kì quỹ đạo của bốn vệ tinh Galileo được khớp với các vị trí năm 2024 của JPL Horizons [@horizons2026]. Bốn vệ tinh này nằm trên một đường thẳng có hệ số góc khớp được là $-2{,}000$.
:::

Cũng kết quả này suy ra được từ định luật III Kepler, $T^2 \propto r^3$ cho các quỹ đạo quanh cùng một tâm. Thay $T^2 = k r^3$ vào @eq:moon-acceleration: $a = 4\pi^2/(k r^2)$, nên $a \propto 1/r^2$. Newton cũng đã đi theo con đường này. Chương 12 đi theo chiều ngược lại, từ định luật hấp dẫn đến ba định luật Kepler, và cho cả các quỹ đạo không phải là đường tròn.

Số liệu cho thấy gia tốc hướng về một vật giảm theo $1/r^2$. Chúng chưa cho biết lực phụ thuộc vào những gì. @sec:law-of-gravitation trả lời câu hỏi đó.

::: check chk:moon-test
1. Một vệ tinh chuyển động trên đường tròn bán kính $2R_\oplus$ quanh tâm Trái Đất. Theo định luật nghịch đảo bình phương, gia tốc của nó bằng bao nhiêu, tính theo $g$?
2. Vì sao phép thử Mặt Trăng dùng chu kì \qty{27.3}{d} mà không dùng khoảng thời gian \qty{29.5}{d} từ một lần trăng tròn đến lần sau?
3. Mỗi phút, Mặt Trăng rơi \qty{4.9}{m} về phía Trái Đất. Vì sao nó không đến gần Trái Đất hơn?
4. Trên một đồ thị log-log của $a$ theo $r$, các điểm của một số vệ tinh nằm trên một đường thẳng có hệ số góc $-3$. Gia tốc của chúng phụ thuộc vào $r$ như thế nào?
:::
