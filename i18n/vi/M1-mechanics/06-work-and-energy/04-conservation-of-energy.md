---
title: Định luật bảo toàn cơ năng
source: content/M1-mechanics/06-work-and-energy/04-conservation-of-energy.md
source_hash: "2cef5ca7"
translator: agent:m1ch06
reviewed_by: ""
---

Hãy quan sát một quả nặng đung đưa ở đầu một sợi dây dài. Nó chạy nhanh ở điểm thấp nhất, dừng lại trong khoảnh khắc ở hai đầu, và lần nào cũng lên gần đến độ cao cũ. Tốc độ và độ cao thay đổi, nhưng có một cái gì đó được giữ nguyên. Ta đã có hai kết quả cần thiết để tìm ra nó. Công toàn phần thực hiện lên một vật làm thay đổi động năng của vật, theo @thm:work-energy. Công của một lực thế bằng số đối của độ biến thiên thế năng của lực đó, theo @eq:work-minus-delta-u. Ghép hai kết quả lại, ta được một đại lượng không đổi trong khi vật chuyển động.

## Cân bằng năng lượng

::: derivation der:energy-balance (Cân bằng năng lượng của một vật)
Chia các lực tác dụng lên vật thành các lực thế và phần còn lại, tức các [lực không thế]{.idx} như lực ma sát, lực cản và lực đẩy của bàn tay. Công toàn phần cũng được chia theo cùng cách: $W_\text{net} = W_\text{c} + W_\text{nc}$. Công của các lực thế là $W_\text{c} = -\Delta U$, trong đó $U$ là tổng thế năng của chúng. Định lí động năng cho $\Delta K = -\Delta U + W_\text{nc}$, hay
$$ \Delta K + \Delta U = W_\text{nc} . $$ {#eq:energy-balance}
:::

::: definition def:mechanical-energy (Cơ năng)
**Cơ năng** của một vật là tổng động năng và thế năng của vật:
$$ E = K + U . $$ {#eq:mechanical-energy}
:::

::: lean der:energy-balance
Lean kiểm tra @eq:energy-balance cho một vật tuân theo định luật 2 Newton với hợp lực $\mathbf{F}_\text{c} + \mathbf{F}_\text{nc}$. Lực thế là $\mathbf{F}_\text{c} = -\nabla U$ tại mỗi điểm, và $U$ có gradient tại mỗi điểm. Công $W_\text{nc}$ là tích phân của công suất $\mathbf{F}_\text{nc}\cdot\mathbf{v}$ từ $t_A$ đến $t_B$, và Lean giả thiết rằng tích phân này tồn tại.
:::

::: lean def:mechanical-energy
Lean định nghĩa cơ năng của một vật khối lượng $m$ tại vị trí $\mathbf{r}$ có vận tốc $\mathbf{v}$ là $\tfrac12 m v^2 + U(\mathbf{r})$, trong đó thế năng $U$ là một hàm của vị trí.
:::

Khi đó @eq:energy-balance trở thành $\Delta E = W_\text{nc}$. Các lực không thế là những lực duy nhất làm thay đổi cơ năng. Khi chúng không thực hiện công, $E$ không đổi.

::: theorem thm:conservation-of-mechanical-energy (Định luật bảo toàn cơ năng)
Khi chỉ có các lực thế thực hiện công lên một vật, cơ năng của vật như nhau tại mọi điểm trên đường đi của nó:
$$ K_A + U_A = K_B + U_B . $$ {#eq:energy-conservation}
:::

::: lean thm:conservation-of-mechanical-energy
Lean kiểm tra @eq:energy-conservation trong mô hình của @der:energy-balance, với điều kiện là công suất $\mathbf{F}_\text{nc}\cdot\mathbf{v}$ của lực không thế bằng không tại mỗi thời điểm. Vậy một lực vuông góc với vận tốc tại mỗi thời điểm không làm thay đổi $E$.
:::

Ta gọi @thm:conservation-of-mechanical-energy là **định luật bảo toàn cơ năng**. Vật vẫn có thể chịu thêm các lực khác, miễn là chúng không thực hiện công. Phản lực pháp tuyến của một đường ray cố định vuông góc với chuyển động tại mọi điểm. Vì thế một toa chạy trên đường ray nhẵn giữ nguyên cơ năng của nó, dù đường ray uốn lượn thế nào. Đó là lí do tàu lượn siêu tốc trên @fig:coaster-opening không cần động cơ sau ngọn đồi đầu tiên. Toa chuyển thế năng thành động năng khi đi xuống, và chuyển ngược lại thành thế năng khi đi lên. Toa không bao giờ lên cao hơn được độ cao mà tại đó $K$ trở thành âm, và trên đường ray không ma sát, đó chính là độ cao lúc xuất phát. @fig:coaster-track-energy theo dõi năng lượng của một toa dọc theo đường ray.

::: figure fig:coaster-track-energy {fig=m1-06-coaster-track-energy width=1 interactive=coaster-track-energy}
Một toa trên đường ray tàu lượn siêu tốc, tại năm điểm. Các cột cho thấy động năng $K$, thế năng $U$ và nội năng do ma sát sinh ra, mỗi đại lượng tính theo tỉ lệ so với cơ năng lúc xuất phát. Ở đây một lực ma sát yếu lấy đi 12 phần trăm năng lượng trên cả đường ray. Khi không có ma sát, tổng của $K$ và $U$ như nhau tại mọi điểm. Trên trang web, bạn di chuyển toa dọc theo đường ray và đặt độ lớn của ma sát.
:::

Định luật này trả lời câu hỏi thứ hai của mục “Dự đoán”. Hai vật xuất phát với cùng $K$ và cùng $U$, và kết thúc ở cùng một độ cao, nên chúng có cùng tốc độ tại B. Câu hỏi thứ nhất cần nhiều hơn năng lượng. Trên máng cong, vật xuống thấp hơn ngay từ đầu, nên nó nhanh hơn tại mọi điểm trên đường đi. Vật này đi một quãng đường dài hơn, nhưng với tốc độ lớn hơn. Với hai máng của @fig:predict-two-tracks, vật trên máng cong đến trước. Một máng võng xuống thấp hơn nhiều làm đường đi dài đến mức vật của nó lại đến sau. Năng lượng cho bạn biết tốc độ tại mỗi điểm. Năng lượng không cho bạn biết thời gian, trừ khi bạn cộng thời gian trên từng đoạn của đường đi, như @sec:energy-diagrams sẽ làm.

::: example ex:frictionless-track (Tốc độ ở điểm thấp nhất của đường ray)
Một toa tàu lượn đi qua đỉnh ngọn đồi đầu tiên, nơi xích vừa nhả ra, ở độ cao \qty{45}{m} so với mặt đất với tốc độ \qty{3.0}{m/s}. Toa chạy xuống điểm thấp nhất của đường ray, ở độ cao \qty{2.0}{m} so với mặt đất. Bỏ qua ma sát và không khí. Tại đó toa chạy nhanh bao nhiêu?

*Ước lượng.* Độ cao giảm khoảng \qty{43}{m}, và $\sqrt{2 \times 10 \times 43} \approx \qty{29}{m/s}$. Tốc độ \qty{3}{m/s} ở đỉnh đóng góp rất ít.

*Lời giải.* Chỉ có trọng lượng thực hiện công. Chọn gốc của $U$ tại mặt đất. @eq:energy-conservation cho $\tfrac12 mv_A^2 + mgy_A = \tfrac12 mv_B^2 + mgy_B$, nên
$$ v_B = \sqrt{v_A^2 + 2g(y_A - y_B)} = \sqrt{(\qty{3.0}{m/s})^2 + 2 \times \const{g} \times \qty{43}{m}} = \qty{29.2}{m/s} . $$

*Kiểm tra.* Khối lượng lại bị triệt tiêu. Hình dạng của đường ray không có mặt, chỉ có hai độ cao. Tốc độ \qty{3.0}{m/s} ở đỉnh chỉ thêm \qty{0.15}{m/s} ở điểm thấp nhất, vì các tốc độ cộng với nhau theo bình phương.
:::

## Vòng nhào lộn

Một toa tàu lượn hay một vật nhỏ trượt quanh một [vòng nhào lộn thẳng đứng]{.idx sub="độ cao nhỏ nhất cho"} bán kính $R$, như trên @fig:loop-least-height. Ở đỉnh vòng, toa bị lộn ngược. Cả trọng lượng và phản lực pháp tuyến của đường ray đều hướng xuống, về phía tâm. Toa chuyển động tròn, nên hợp lực hướng vào tâm phải bằng $mv^2/R$ (Chương 4):
$$ F_N + mg = \frac{mv^2}{R} . $$
Đường ray có thể đẩy nhưng không thể kéo, nên $F_N \ge 0$. Toa chỉ bám được đường ray khi $v^2 \ge gR$ ở đỉnh. Năng lượng cho bạn biết điểm xuất phát phải cao bao nhiêu để có tốc độ đó.

::: figure fig:loop-least-height {fig=m1-06-loop-least-height width=1}
(a) Một vật xuất phát từ trạng thái nghỉ ở độ cao $h$ và trượt không ma sát quanh một vòng nhào lộn bán kính $R$. (b) Giản đồ lực ở đỉnh vòng: trọng lượng $\mathbf{F}_g$ và phản lực pháp tuyến $\mathbf{F}_N$ đều hướng xuống, về phía tâm.
:::

::: example ex:loop-least-height (Độ cao nhỏ nhất để đi hết vòng nhào lộn)
Một vật xuất phát từ trạng thái nghỉ ở độ cao $h$ so với điểm thấp nhất của một vòng nhào lộn bán kính $R = \qty{5.0}{m}$. Không có ma sát. Giá trị nhỏ nhất của $h$ là bao nhiêu để vật đi hết vòng?

*Lời giải.* Chọn gốc của $U$ tại điểm thấp nhất của vòng. Đỉnh vòng ở độ cao $2R$. @eq:energy-conservation cho $mgh = \tfrac12 mv^2 + mg(2R)$ tại đỉnh. Tốc độ nhỏ nhất ở đó ứng với $v^2 = gR$, nên $mgh = \tfrac12 mgR + 2mgR$, và
$$ h_\text{min} = \tfrac52 R = \qty{12.5}{m} . $$ {#eq:loop-height}

*Kiểm tra.* $h$ phải lớn hơn $2R$, độ cao của đỉnh vòng, và quả thật $h$ lớn hơn, thêm $R/2$. Vật cần phần độ cao dôi ra này để vẫn còn chuyển động ở đỉnh vòng.
:::

Một vòng nhào lộn thật không phải là đường tròn. Đường cong của nó gắt hơn ở đỉnh so với ở hai bên, nhờ đó có được lực cần thiết ở đỉnh với tốc độ thấp hơn. Khi đó người ngồi trên tàu chịu lực nhỏ hơn ở điểm thấp nhất, nơi tốc độ lớn nhất.

## Khi có ma sát

Lực ma sát tác dụng lên một vật đang chuyển động thực hiện công âm, nên nó lấy đi cơ năng: $\Delta E = W_\text{nc} < 0$. @fig:friction-energy-bars cho thấy một cái hộp trượt xuống một mặt dốc nhám rồi dừng lại trên một mặt sàn nhám. Các cột $K$ và $U$ ngắn dần cho đến khi cả hai bằng không. Năng lượng không hề mất đi. Lực ma sát đã làm cái hộp và mặt sàn nóng lên một chút. Năng lượng mà các bề mặt giờ đây có trong chuyển động hỗn loạn của các nguyên tử được gọi là nội năng. Chương 7 và tập T1 về nhiệt sẽ bàn kĩ điều này. Bây giờ, hãy viết phương trình cân bằng với cả ba dạng năng lượng:
$$ \Delta K + \Delta U + \Delta E_\text{int} = 0 , \qquad \Delta E_\text{int} = F_{f,k}\,s , $$ {#eq:energy-with-friction}
trong đó $s$ là quãng đường mà cái hộp trượt ngược chiều lực ma sát $F_{f,k}$. @sec:energy-of-systems xem xét kĩ hơn năng lượng này đi đâu.

::: figure fig:friction-energy-bars {fig=m1-06-friction-energy-bars width=1}
Một cái hộp \qty{2.0}{kg} trượt từ trạng thái nghỉ xuống một mặt dốc cao \qty{1.0}{m} nghiêng 30°, rồi trượt dọc theo sàn và dừng lại. Hệ số ma sát trượt bằng 0,25 trên mặt dốc và trên sàn. Các cột cho thấy $K$, $U$ và nội năng $E_\text{int}$ tại bốn điểm. Tổng của ba cột như nhau tại mọi điểm, bằng \qty{19.6}{J}.
:::

::: example ex:coaster-gap (Khoảng hụt dưới đường thẳng)
Trên @fig:coaster-opening, tàu lượn [Fury 325]{.idx} có đoạn đổ dốc cao \qty{97.5}{m} và tốc độ lớn nhất \qty{152.9}{km/h}, tức \qty{42.47}{m/s} [@rcdb2026]. Lực ma sát và không khí lấy đi bao nhiêu phần năng lượng của đoạn đổ dốc?

*Lời giải.* Khi không có ma sát, @eq:energy-conservation với vật xuất phát từ trạng thái nghỉ cho $v = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{97.5}{m}} = \qty{43.7}{m/s}$. Tỉ số giữa động năng ở chân dốc và độ giảm thế năng là
$$ \frac{\tfrac12 mv^2}{mgh} = \frac{(\qty{42.47}{m/s})^2}{2 \times \const{g} \times \qty{97.5}{m}} = 0.94 . $$
Vậy lực ma sát và không khí lấy đi khoảng 6 phần trăm năng lượng của đoạn đổ dốc. Mỗi kilôgam của đoàn tàu mất $gh - \tfrac12 v^2 \approx \qty{55}{J}$.

*Kiểm tra.* Với 14 tàu lượn trên @fig:coaster-opening, tỉ số này nằm trong khoảng từ 0,89 đến 1,00. Đoàn tàu qua đỉnh với tốc độ vài mét trên giây, điều này làm tỉ số tăng lên một chút, và các tốc độ đã được làm tròn. Vậy hao hụt vào cỡ 10 phần trăm hoặc ít hơn.
:::

Quy tắc $\Delta E = W_\text{nc}$ cũng áp dụng cho các lực cung cấp thêm năng lượng. Khi một bàn tay đẩy một chiếc xe đẩy, hay một động cơ phóng đưa tàu lượn lên ngọn đồi đầu tiên, $W_\text{nc}$ dương và cơ năng tăng.

::: check chk:conservation
1. Quả nặng của một con lắc đi qua điểm thấp nhất với tốc độ \qty{2.0}{m/s}. Quả nặng lên được độ cao bao nhiêu so với điểm đó?
2. Một vận động viên trượt tuyết \qty{60}{kg} xuất phát từ trạng thái nghỉ trên một ngọn đồi cao \qty{30}{m} và đến chân đồi với tốc độ \qty{20}{m/s}. Cô ấy đã mất bao nhiêu cơ năng?
3. Trong @ex:loop-least-height, vật xuất phát ở độ cao \qty{12.5}{m}. Phản lực pháp tuyến tác dụng lên vật ở điểm thấp nhất của vòng bằng bao nhiêu lần trọng lượng của vật?
4. Cơ năng của một vật có thể tăng khi có lực ma sát tác dụng lên vật không? Cho một ví dụ.
:::
