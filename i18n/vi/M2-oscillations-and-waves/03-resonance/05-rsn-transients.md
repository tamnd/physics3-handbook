---
title: Sự bắt đầu của chuyển động
source: content/M2-oscillations-and-waves/03-resonance/05-rsn-transients.md
source_hash: "5184da9d"
translator: agent
reviewed_by: ""
---

Đẩy một cái thì xích đu chưa lên cao. Phải đẩy nhiều cái, cái nào cũng đúng lúc, xích đu mới lên tới mức cao nhất của nó. Cho tới giờ, ta đã bỏ qua lúc bắt đầu này và chỉ xét chuyển động khi lực cưỡng bức đã tác dụng từ lâu. Một lực cưỡng bức thật được bật lên vào một thời điểm nào đó, và dao động tử cần thời gian để đạt trạng thái ổn định. Trong mục này, ta theo dõi lúc bắt đầu, và thấy rằng thời gian cần thiết gắn liền với độ rộng của cộng hưởng.

## Bắt đầu tại cộng hưởng

Bật lực cưỡng bức $F_0\cos\omega_0t$ tại $t = 0$ khi vật đang đứng yên tại $x = 0$. Theo @eq:rsn-general, chuyển động là trạng thái ổn định cộng với một chuyển động tự do. Tại $\omega_0$, trạng thái ổn định là $Q(F_0/k)\cos(\omega_0t - \pi/2) = Q(F_0/k)\sin\omega_0t$. Nó có $x = 0$ lúc bắt đầu, nhưng có vận tốc $Q\omega_0F_0/k$. Chuyển động tự do phải triệt tiêu vận tốc đó mà không làm thay đổi vị trí ban đầu, nên nó là một hàm sin tắt dần có vận tốc ban đầu ngược dấu:
$$ x(t) = Q\frac{F_0}{k}\left(\sin\omega_0t - \frac{\omega_0}{\omega_\mathrm{d}}e^{-\gamma t/2}\sin\omega_\mathrm{d}t\right) . $$ {#eq:rsn-start}
Khi tắt dần yếu, $\omega_\mathrm{d} \approx \omega_0$, và hai hàm sin gần như nhập làm một:
$$ x(t) \approx Q\frac{F_0}{k}\left(1 - e^{-\gamma t/2}\right)\sin\omega_0t . $$ {#eq:rsn-buildup}
Chuyển động lớn dần bên trong đường bao $Q(F_0/k)(1 - e^{-\gamma t/2})$, như @fig:rsn-buildup cho thấy. Lúc đầu $1 - e^{-\gamma t/2} \approx \gamma t/2$, và biên độ tăng một lượng như nhau trong mỗi chu kì, $\pi F_0/k$ mỗi chu kì, bất kể sự tắt dần. Lực cản còn nhỏ, và mỗi cú đẩy đều làm dao động lớn thêm. Biên độ tăng chậm lại khi lực cản lớn dần lên, và đường bao đạt $1 - 1/e = 63$ phần trăm của biên độ ổn định tại
$$ t = \frac{2}{\gamma} = \frac{2Q}{\omega_0} , $$ {#eq:rsn-rise-time}
cũng là thời gian để biên độ tự do giảm đi $e$ lần (@eq:dmp-tau). Sau vài khoảng thời gian như vậy, quá trình quá độ không còn nữa.

::: figure fig:rsn-buildup {fig=m2-03-buildup width=1}
Một dao động tử có $f_0 = \qty{1}{Hz}$ và $Q = 10$, đang đứng yên, được cưỡng bức ở $\omega_0$ từ $t = 0$. Chuyển động (nét liền) lớn dần bên trong đường bao $Q(F_0/k)(1 - e^{-\gamma t/2})$ (nét đứt) tới biên độ ổn định $Q\,F_0/k$ (nét chấm). Đường bao đạt 63 phần trăm giá trị đó tại $t = 2Q/\omega_0 = \qty{3.18}{s}$. Mô phỏng `driven` cho thấy các điểm quay lui đạt mức 63 phần trăm tại $\qty{3.19}{s}$.
:::

Quy tắc "một [cộng hưởng nhọn]{.idx key="cộng hưởng!nhọn, là chậm"} là một cộng hưởng chậm" bắt nguồn từ đây. Một $\gamma$ nhỏ cho một đỉnh cao, nhưng dao động tử cần một thời gian cỡ $2/\gamma$ để đạt tới đỉnh đó. Một tòa nhà cao tầng có $Q$ cao vẫn an toàn trước một cơn gió giật ngắn ở đúng tần số của nó, vì cơn gió kết thúc trước khi sự đung đưa kịp lớn lên. Một loạt dài các cơn gió giật ở tần số đó lại là chuyện khác.

## Phách gần cộng hưởng

Khi lực cưỡng bức lệch khỏi cộng hưởng, lúc bắt đầu có hai tần số. Trạng thái ổn định chuyển động với tần số cưỡng bức $\omega$, còn quá trình quá độ chuyển động với $\omega_\mathrm{d}$, gần $\omega_0$. Trong khi cả hai còn tồn tại, chúng cộng lại như hai âm của một cặp âm thoa: chúng lần lượt cùng nhịp rồi lệch nhịp với [tần số phách]{.idx key="phách!gần cộng hưởng"} $|\omega - \omega_\mathrm{d}|$. Khi chúng cùng nhịp, chuyển động lớn hơn trạng thái ổn định, và khi chúng lệch nhịp, nó nhỏ hơn. Trong lúc đó quá trình quá độ tắt dần, và phách yếu dần cho tới khi chỉ còn trạng thái ổn định.

@fig:rsn-beats cho thấy một lúc bắt đầu như vậy với $Q = 30$ và $\omega = 0{,}9\,\omega_0$, với $f_0 = \qty{1}{Hz}$. Phách lặp lại sau mỗi $1/(f_\mathrm{d} - f) = \qty{10.0}{s}$, và chúng yếu dần với thang thời gian $2Q/\omega_0 = \qty{9.5}{s}$. Dao động lớn nhất, trong phách đầu tiên, gấp 1,6 lần biên độ ổn định. Vậy một hệ có $Q$ cao được bật lên gần cộng hưởng của nó có thể dao động vượt xa chuyển động ổn định của nó trong một thời gian. Điều này quan trọng với bất kì ai thiết kế một cỗ máy khởi động và dừng.

::: figure fig:rsn-beats {fig=m2-03-beats width=1 interactive=rsn-transient}
Một dao động tử có $f_0 = \qty{1}{Hz}$ và $Q = 30$, đang đứng yên, được cưỡng bức ở $0{,}9\,\omega_0$ từ $t = 0$. Chuyển động ổn định ở tần số cưỡng bức và chuyển động tự do gần $\omega_0$ tạo phách với chu kì $\qty{10}{s}$. Phách yếu dần khi chuyển động tự do tắt đi, và cuối cùng biên độ dừng ở mức 5,20 $F_0/k$ (nét đứt). Dao động lớn nhất là 8,34 $F_0/k$, gấp 1,6 lần biên độ ổn định.
:::

## Nhọn nghĩa là chậm

Độ rộng của đường cong công suất là $\Delta\omega = \gamma$ theo @eq:rsn-width. Thời gian tắt dần của năng lượng là $\tau = 1/\gamma$ theo @eq:dmp-tau, và biên độ tăng lên hay tắt đi trong thời gian $2\tau$. Tích của độ rộng và thời gian không phụ thuộc vào dao động tử:
$$ \Delta\omega\,\tau = 1 , \qquad \text{hay} \qquad \Delta f\,\tau = \frac{1}{2\pi} . $$ {#eq:rsn-width-time}
@fig:rsn-sharp-slow cho thấy hai mặt của quy tắc này với $Q = 5$ và $Q = 20$. Dao động tử có $Q$ gấp bốn lần có cộng hưởng hẹp hơn bốn lần, và cần thời gian dài gấp bốn lần để đáp ứng.

::: figure fig:rsn-sharp-slow {fig=m2-03-sharp-slow width=1 interactive=rsn-power}
Nhọn nghĩa là chậm. (a) Đường cong công suất của hai dao động tử có cùng $\omega_0$ và $Q = 5$ (nét liền) và $Q = 20$ (nét đứt). (b) Đường bao biên độ của chúng sau khi một lực cưỡng bức ở $\omega_0$ được bật lên, theo đơn vị biên độ ổn định, theo thời gian tính bằng chu kì $T_0$. Cộng hưởng hẹp hơn đạt 63 phần trăm biên độ ổn định của nó muộn hơn bốn lần, sau $Q/\pi$ chu kì.
:::

Quy tắc này đúng theo cả hai chiều. Một dao động tử chỉ đáp lại một dải hẹp $\Delta f$ cần một thời gian khoảng $1/\Delta f$ để đáp lại. Và để xác định một tần số với sai số $\Delta f$, bạn phải nghe trong một thời gian khoảng $1/\Delta f$. Một bộ dò đài phải chọn một đài trong số các đài cách nhau $\qty{10}{kHz}$ không thể đáp ứng nhanh hơn khoảng $\qty{0.1}{ms}$. Sự [đánh đổi]{.idx key="cộng hưởng!độ rộng và thời gian đáp ứng"} này giữa độ rộng về tần số và thời gian là một tính chất của mọi sóng và mọi tín hiệu. Các chương sau của tập này, về sóng và phân tích Fourier, cho thấy nó đúng với mọi xung, không chỉ với đáp ứng của một dao động tử.

::: example ex:rsn-wine-glass (Làm một chiếc li rượu ngân lên)
Giả sử một chiếc [li rượu]{.idx} có $f_0 = \qty{800}{Hz}$ và $Q = 1000$. Một ca sĩ muốn làm nó ngân lên bằng giọng hát. Cô phải giữ nốt nhạc gần $f_0$ tới mức nào, và trong bao lâu?

Độ rộng cộng hưởng là $\Delta f = f_0/Q = \qty{0.80}{Hz}$, nên nốt nhạc phải nằm trong khoảng $\qty{0.4}{Hz}$ quanh $\qty{800}{Hz}$, tức là một phần 2000. Biên độ cần $2Q/\omega_0 = 2000/(2\pi\times\qty{800}{Hz}) = \qty{0.40}{s}$ để đạt 63 phần trăm giá trị ổn định, và lâu gấp khoảng bốn lần để chỉ còn cách giá trị đó 2 phần trăm. Vậy cô phải giữ một nốt nhạc đơn ở đúng cao độ trong một hay hai giây. Một nốt nhạc chao đi quá độ rộng này, hay một nốt chỉ giữ một phần mười giây, cho một đáp ứng nhỏ. Một chiếc điện thoại phát một âm đều làm tốt hơn, và bài thực hành ở cuối chương này dùng một chiếc như vậy.
:::

::: check chk:rsn-transients
1. Một dao động tử có $f_0 = \qty{50}{Hz}$ và $Q = 100$ được cưỡng bức ở $f_0$ từ trạng thái nghỉ. Biên độ của nó cần bao lâu để đạt 63 phần trăm giá trị ổn định?
2. Khi bắt đầu từ trạng thái nghỉ ở $\qty{0.95}{Hz}$, một dao động tử có $f_0 = \qty{1.00}{Hz}$ và tắt dần yếu tạo phách. Chu kì phách là bao nhiêu?
3. Một máy dò phải phân biệt hai âm cách nhau $\qty{2}{Hz}$. Nó phải nghe trong khoảng bao lâu?
:::
