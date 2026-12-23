---
title: Gia tốc rơi tự do
source: content/S14-motion-and-newtons-laws/04-falling-bodies/02-ffa-g.md
source_hash: "36a6f947"
translator: agent
reviewed_by: ""
---

Kết quả của Galileo nói rằng mọi vật rơi tự do có cùng một gia tốc không đổi, nhưng gia tốc ấy lớn bao nhiêu? Mục này cho giá trị của nó, đưa nó vào các phương trình của Chương 3, và trả lời câu hỏi của chương.

## Giá trị của g

Độ lớn gia tốc của một vật rơi tự do ở gần bề mặt Trái Đất là **gia tốc rơi tự do**, $g$. Giá trị thường dùng của nó là
$$ g = \const{g}. $$
Vận tốc của một vật đang rơi tăng theo hướng xuống khoảng \qty{9.8}{m/s} trong mỗi giây. Giá trị này thay đổi một chút từ nơi này sang nơi khác: nó là \qty{9.780}{m/s^2} ở xích đạo và \qty{9.832}{m/s^2} ở hai cực [@moritz2000]. Chương 9 cho một phần lí do. Trong cuốn sách này $g = \const{g}$, trừ khi một bài toán cho một giá trị khác.

Kí hiệu $g$ chỉ một độ lớn, nên nó luôn dương, còn bản thân gia tốc thì hướng xuống, về phía tâm Trái Đất. Dấu của gia tốc trong một phương trình đến từ trục mà bạn chọn, không phải từ $g$.

## Một trục hướng lên

Một vật rơi tự do đi dọc một đường thẳng đứng, nên đó là một chuyển động trên một đường thẳng, như ở Chương 2 và 3. Gọi trục là $y$, và cho nó hướng lên. Khi đó $y$ là vị trí theo phương thẳng đứng, $v_y$ là vận tốc dọc theo trục, và $a_y$ là gia tốc dọc theo trục. $v_y$ dương nghĩa là vật đi lên, còn $v_y$ âm nghĩa là vật đi xuống. Gia tốc hướng xuống, nên
$$ a_y = -g . $$
Điều này đúng khi vật đi lên, khi vật đi xuống và ở điểm cao nhất, cho vật được thả cũng như cho vật bị ném. Nó chỉ cần hai điều kiện: không khí không đáng kể, và vật ở gần bề mặt Trái Đất, để $g$ không đổi.

Gia tốc không đổi, nên bốn phương trình của @sec:acc-equations áp dụng được. Viết $y$ thay cho $x$, $v_y$ thay cho $v$ và $-g$ thay cho $a$. Với một vật được thả từ trạng thái đứng yên, đặt gốc tọa độ tại điểm buông vật, và bắt đầu tính giờ ở đó. Khi đó $v_0 = 0$, và @eq:acc-v và @eq:acc-x cho
$$ v_y = -g t , $$ {#eq:ffa-drop-v}
$$ y = -\frac{1}{2} g t^2 . $$ {#eq:ffa-drop-y}
Cả hai đều âm khi $t > 0$: vật ở dưới điểm buông, và nó đi xuống. @fig:ffa-drop-graphs cho thấy hai phương trình này cho một chiếc điện thoại được thả từ \qty{1.0}{m}. Đồ thị vị trí theo thời gian là một parabol bắt đầu nằm ngang rồi cong xuống. Đồ thị vận tốc theo thời gian là một đường thẳng đi qua gốc tọa độ với độ dốc $-g$.

::: figure fig:ffa-drop-graphs {fig=s14-04-drop-graphs width=1}
Một chiếc điện thoại được thả từ trạng thái đứng yên ở độ cao \qty{1.0}{m} trên sàn, với trục $y$ hướng lên và gốc tọa độ ở bàn tay. (a) Vị trí $y$ theo thời gian $t$, một parabol bắt đầu nằm ngang và chạm sàn tại $y = \qty{-1.0}{m}$. (b) Vận tốc $v_y$ theo thời gian, một đường thẳng đi qua gốc tọa độ với độ dốc $-g$.
:::

## Thời gian rơi

Một vật được thả từ trạng thái đứng yên rơi một độ cao $h$. Với gốc tọa độ tại điểm buông và trục $y$ hướng lên, vật chạm đất tại $y = -h$. Thay điều này vào @eq:ffa-drop-y: $-h = -\frac{1}{2} g t^2$, nên $t^2 = 2h/g$. Thời gian là dương, nên lấy căn dương:
$$ t = \sqrt{\frac{2h}{g}} . $$ {#eq:ffa-fall-time}
Thời gian rơi tăng theo căn bậc hai của độ cao, nên độ cao gấp bốn lần cho thời gian gấp hai lần, không phải gấp bốn lần. Phương trình đúng khi vật bắt đầu từ trạng thái đứng yên, không có không khí đáng kể. Nó không đúng cho một vật bị ném lên hoặc ném xuống; @sec:ffa-throw-up nói về một cú ném.

::: example ex:ffa-phone-time (Một chiếc điện thoại rơi 1,0 m mất bao lâu)
Một chiếc điện thoại tuột khỏi tay và rơi $h = \qty{1.0}{m}$ xuống sàn, như ở @fig:ffa-opening. Nó mất bao lâu? Không khí không đáng kể đối với một chiếc điện thoại trên độ cao này.

Chiếc điện thoại bắt đầu từ trạng thái đứng yên. Đặt gốc tọa độ ở bàn tay, với trục $y$ hướng lên. Chiếc điện thoại chạm sàn tại $y = -h$, nên @eq:ffa-fall-time áp dụng được:
$$ t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times \qty{1.0}{m}}{\const{g}}} = \qty{0.45}{s} . $$

Kiểm tra: trong @fig:ffa-drop-graphs đường cong đạt $y = \qty{-1.0}{m}$ vào khoảng \qty{0.45}{s}. Một người cần khoảng \qty{0.2}{s} để bắt đầu cử động bàn tay sau khi thấy một sự thay đổi, và một lần bắt cần nhiều thời gian hơn thế. Vì vậy một chiếc điện thoại rơi từ mặt bàn đã nằm trên sàn trước khi phần lớn chúng ta kịp đưa tay ra.
:::

Các phương trình cũng cho tốc độ ở cuối lần rơi. @eq:acc-v2, với $v_0 = 0$, $a = -g$ và độ dịch chuyển $\Delta y = -h$, cho $v_y^2 = 2gh$. Vật đi xuống, nên $v_y$ âm, và tốc độ của nó là
$$ |v_y| = \sqrt{2gh} . $$ {#eq:ffa-fall-speed}

::: example ex:ffa-phone-speed (Tốc độ của chiếc điện thoại khi chạm sàn)
Chiếc điện thoại của @ex:ffa-phone-time chuyển động nhanh đến đâu khi nó chạm sàn?

Chiếc điện thoại rơi $h = \qty{1.0}{m}$. Với gốc tọa độ ở bàn tay và trục $y$ hướng lên, độ dịch chuyển của nó là $\Delta y = \qty{-1.0}{m}$. @eq:ffa-fall-speed cho
$$ |v_y| = \sqrt{2 \times \const{g} \times \qty{1.0}{m}} = \qty{4.4}{m/s} , $$
nên $v_y = \qty{-4.4}{m/s}$, hướng xuống. Tốc độ này vào khoảng \qty{16}{km/h}.

Kiểm tra: @eq:ffa-drop-v với thời gian rơi của @ex:ffa-phone-time cho $v_y = -g t = -\const{g} \times \qty{0.4515}{s} = \qty{-4.4}{m/s}$. Đường thẳng ở hình (b) của @fig:ffa-drop-graphs kết thúc tại cùng giá trị đó.
:::

## Một ảnh chụp hoạt nghiệm của một lần rơi

Galileo lấy quy luật cho sự rơi từ máng nghiêng, @sec:ffa-galileo, còn một đèn chớp có thể kiểm tra quy luật đó trên một lần rơi thật. Đèn chớp sáng sau những khoảng thời gian bằng nhau, ở đây là mỗi \qty{0.1}{s}, và một máy ảnh mở màn trập ghi lại quả bóng một lần ở mỗi lần chớp. @fig:ffa-strobe-ruler cho thấy các vị trí mà các phương trình cho đối với một quả bóng được thả từ trạng thái đứng yên bên cạnh một cây thước.

::: figure fig:ffa-strobe-ruler {fig=s14-04-strobe-ruler width=0.9 interactive=ffa-strobe}
Các vị trí của một quả bóng được thả từ trạng thái đứng yên, tại các lần chớp cách nhau \qty{0.1}{s}, bên cạnh một cây thước đo quãng đường đã rơi. Được tính với $g = \const{g}$, không phải một bức ảnh. Các dấu ngoặc ở bên phải cho các khoảng cách giữa các vị trí; chúng tăng thêm \qty{9.8}{cm} từ mỗi lần chớp sang lần sau.
:::

Các quãng đường đã rơi tính từ điểm xuất phát là \qty{4.9}{cm}, \qty{19.6}{cm}, \qty{44.1}{cm}, \qty{78.5}{cm} và \qty{122.6}{cm}. Chúng tỉ lệ với 1, 4, 9, 16 và 25, bình phương của thời gian, như @eq:ffa-drop-y nói. Các khoảng cách giữa các vị trí là \qty{4.9}{cm}, \qty{14.7}{cm}, \qty{24.5}{cm}, \qty{34.3}{cm} và \qty{44.1}{cm}. Chúng tỉ lệ với các số lẻ 1, 3, 5, 7 và 9, @fig:ffa-odd-gaps. Galileo đã phát biểu quy luật này cho chuyển động từ trạng thái đứng yên với gia tốc không đổi [@galilei1914, pp. 174-175], và @fig:acc-galileo-strips giải thích nó bằng diện tích.

::: figure fig:ffa-odd-gaps {fig=s14-04-odd-gaps width=0.9}
Các khoảng cách của @fig:ffa-strobe-ruler. (a) Quãng đường rơi trong mỗi khoảng thời gian \qty{0.1}{s}. (b) Mỗi khoảng cách chia cho khoảng cách đầu cho 1, 3, 5, 7 và 9. Các chấm là các số lẻ của Galileo cho các quãng đường trong những khoảng thời gian bằng nhau của một chuyển động từ trạng thái đứng yên với gia tốc không đổi [@galilei1914, pp. 174-175].
:::

Quy luật này suy ra từ @eq:ffa-drop-y. Gọi $\Delta t$ là thời gian giữa hai lần chớp. Sau $n$ lần chớp, vật đã rơi $\frac{1}{2} g (n\,\Delta t)^2$, nên khoảng cách giữa lần chớp $n-1$ và lần chớp $n$ là
$$ \frac{1}{2} g (\Delta t)^2 \left( n^2 - (n-1)^2 \right) = \frac{1}{2} g (\Delta t)^2 \, (2n - 1) . $$ {#eq:ffa-odd-gaps}
Với $n = 1, 2, 3, 4$ thừa số $2n - 1$ là 1, 3, 5, 7. Hai khoảng cách liền nhau chênh nhau $g (\Delta t)^2$, cùng một lượng mỗi lần. Với $\Delta t = \qty{0.1}{s}$ lượng này là $\const{g} \times (\qty{0.1}{s})^2 = \qty{9.8}{cm}$, như ở @fig:ffa-strobe-ruler. Vì vậy một ảnh chụp hoạt nghiệm cho $g$: đo hiệu của hai khoảng cách liền nhau và chia cho $(\Delta t)^2$. Điều này đúng với mọi bước thời gian, từ trạng thái đứng yên, với một gia tốc không đổi.

Với $\Delta t = \qty{1}{s}$, một hòn đá được thả từ trạng thái đứng yên rơi \qty{4.9}{m} trong giây thứ nhất, \qty{14.7}{m} trong giây thứ hai và \qty{24.5}{m} trong giây thứ ba. Sau ba giây nó đã rơi \qty{44.1}{m}, và nó chuyển động với tốc độ \qty{29}{m/s}, nếu không khí vẫn không đáng kể.

## Độ sâu của một cái giếng

Thời gian rơi cũng dùng được theo chiều ngược lại: một thời gian cho một độ cao. Thả một hòn đá xuống giếng và đo thời gian đến khi nghe tiếng nước bắn, @fig:ffa-well. Âm thanh của tiếng nước bắn cần thời gian để đi lên, và ví dụ cho thấy điều này làm câu trả lời thay đổi bao nhiêu.

::: figure fig:ffa-well {fig=s14-04-well width=0.9}
Một hòn đá được thả xuống một cái giếng, không theo tỉ lệ. Thời gian mà bạn đo tính từ lúc buông tới lúc nghe tiếng nước bắn. Nó bằng thời gian rơi cộng với thời gian âm thanh cần để đi lên hết độ sâu $h$.
:::

::: example ex:ffa-well (Độ sâu của một cái giếng từ âm thanh của một hòn đá)
Bạn thả một hòn đá từ trạng thái đứng yên ở miệng một cái giếng, và bạn nghe tiếng nước bắn sau $T = \qty{2.00}{s}$. Giếng sâu bao nhiêu? Dùng $c = \qty{343}{m/s}$ cho tốc độ âm thanh trong không khí khô ở \qty{20}{°C} [@cramer1993], và coi không khí không đáng kể đối với hòn đá.

Trước hết bỏ qua thời gian của âm thanh, để lần rơi kéo dài $T$. Đặt gốc tọa độ ở miệng giếng, với trục $y$ hướng lên. @eq:ffa-drop-y cho độ sâu
$$ h = \frac{1}{2} g T^2 = \frac{1}{2} \times \const{g} \times (\qty{2.00}{s})^2 = \qty{19.6}{m} . $$
Âm thanh cần khoảng $h/c = \qty{0.057}{s}$ để đi lên hết độ sâu này. Thời gian đó nhỏ so với \qty{2.00}{s}, nhưng không bằng không, nên lần rơi ngắn hơn $T$ một chút và giếng nông hơn một chút.

Bây giờ tính cả âm thanh. Gọi $t_f$ là thời gian rơi. Khi đó $h = \frac{1}{2} g t_f^2$, và âm thanh cần $h/c$, nên
$$ T = t_f + \frac{g t_f^2}{2c} , \quad \text{hay} \quad \frac{g}{2c}\, t_f^2 + t_f - T = 0 . $$
Đây là một phương trình bậc hai theo $t_f$, như ở @ex:acc-quadratic. Công thức nghiệm cho hai nghiệm; hãy loại nghiệm âm, vì đó là một thời điểm trước lúc buông. Nghiệm dương là
$$ t_f = \frac{c}{g} \left( \sqrt{1 + \frac{2gT}{c}} - 1 \right) = \frac{\qty{343}{m/s}}{\const{g}} \left( \sqrt{1 + \frac{2 \times \const{g} \times \qty{2.00}{s}}{\qty{343}{m/s}}} - 1 \right) = \qty{1.946}{s} . $$
Độ sâu là
$$ h = \frac{1}{2} g t_f^2 = \frac{1}{2} \times \const{g} \times (\qty{1.946}{s})^2 = \qty{18.6}{m} . $$

Kiểm tra: âm thanh cần $h/c = \qty{18.57}{m} / \qty{343}{m/s} = \qty{0.054}{s}$, và $\qty{1.946}{s} + \qty{0.054}{s} = \qty{2.00}{s}$. Khi bỏ qua âm thanh, độ sâu tính ra lớn hơn \qty{1.0}{m}, khoảng 6 phần trăm của độ sâu thật.
:::

::: check chk:ffa-g
1. Một quả bóng được thả từ trạng thái đứng yên, với trục $y$ hướng lên và gốc tọa độ tại điểm buông. Trong lúc rơi, $y$, $v_y$ và $a_y$ có dấu gì?
2. Một hòn đá rơi từ trạng thái đứng yên trong \qty{3.0}{s}. Nó rơi được bao xa trong giây thứ ba? Hãy dùng các số lẻ.
3. Một hòn đá rơi từ trạng thái đứng yên từ độ cao $h$, và một hòn đá thứ hai từ $4h$. Thời gian rơi của chúng so với nhau thế nào?
:::
