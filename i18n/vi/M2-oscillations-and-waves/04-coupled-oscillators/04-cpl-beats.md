---
title: Phách và sự truyền năng lượng
source: content/M2-oscillations-and-waves/04-coupled-oscillators/04-cpl-beats.md
source_hash: "26e126aa"
translator: agent:e1ch02
reviewed_by: ""
---

Bây giờ ta có thể quay lại với hai cái chai và câu hỏi của chương. Bạn kéo một chai sang bên và để chai kia đứng yên. Khi bắt đầu như vậy, hệ không ở trong một mode chuẩn, nên chuyển động là tổng của hai mode của @sec:cpl-normal-modes, với hai tần số khác nhau. Trong mục này, ta cộng hai mode ấy, và thấy rằng hai dao động tử trao đổi chuyển động cho nhau một cách chậm rãi.

## Cho một dao động tử bắt đầu

Cho vật 1 bắt đầu tại $x_1 = A$ và vật 2 tại $x_2 = 0$, cả hai đứng yên. @sec:cpl-normal-modes đã tìm được $q_1 = A\cos\omega_1 t$ và $q_2 = A\cos\omega_2 t$, nên theo @eq:cpl-general
$$ x_1 = \tfrac12 A(\cos\omega_1 t + \cos\omega_2 t), \qquad x_2 = \tfrac12 A(\cos\omega_1 t - \cos\omega_2 t). $$
Tổng của hai côsin viết được thành tích của hai côsin.

::: derivation der:cpl-beat-sum (Tổng của hai côsin)
Viết $\omega_1 t = \bar\omega t - \tfrac12(\omega_2 - \omega_1)t$ và $\omega_2 t = \bar\omega t + \tfrac12(\omega_2 - \omega_1)t$. Các công thức $\cos(\theta \mp \phi) = \cos\theta\cos\phi \pm \sin\theta\sin\phi$ cho côsin của một hiệu và của một tổng cho
$$ \cos\omega_1 t + \cos\omega_2 t = 2\cos\bar\omega t\,\cos\tfrac12(\omega_2 - \omega_1)t, \qquad \cos\omega_1 t - \cos\omega_2 t = 2\sin\bar\omega t\,\sin\tfrac12(\omega_2 - \omega_1)t. $$
Vậy chuyển động của hai vật là
$$ x_1 = A\cos\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big)\cos\bar\omega t, \qquad x_2 = A\sin\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big)\sin\bar\omega t, \qquad \bar\omega = \frac{\omega_1 + \omega_2}{2}. $$ {#eq:cpl-beats}
:::

::: lean der:cpl-beat-sum
Lean kiểm tra hai công thức cho tổng và hiệu của hai cosin, với mọi $\omega_1$, $\omega_2$ và $t$ thực. Với mọi $A$ thực, nó cũng kiểm tra rằng $\tfrac12 A(\cos\omega_1 t + \cos\omega_2 t)$ và $\tfrac12 A(\cos\omega_1 t - \cos\omega_2 t)$ là hai tích của @eq:cpl-beats. Nó dùng các công thức của Mathlib cho cosin của một tổng và của một hiệu.
:::

Khi hai tần số chuẩn gần nhau, mỗi dòng của @eq:cpl-beats là một dao động nhanh với tần số góc trung bình $\bar\omega$, nhân với một thừa số chậm. Thừa số chậm đóng vai trò một biên độ thay đổi theo thời gian, gọi là [đường bao]{.idx} của chuyển động. Đường bao của vật 1 bắt đầu từ $A$ và giảm về không, trong khi đường bao của vật 2 bắt đầu từ không và tăng lên $A$. Sau đó hai vật đổi vai trò cho nhau. Hiện tượng hai vật trao đổi chuyển động chậm như vậy được gọi là **phách**. @fig:cpl-beats cho thấy điều này với hai con lắc.

::: figure fig:cpl-beats {fig=m2-04-beats width=1}
Phách của hai con lắc dài \qty{1.00}{m} với tỉ số liên kết $\varepsilon = 0.05$, khi con lắc 1 bắt đầu tại \qty{5}{cm} và con lắc 2 đứng yên. Các đường nét đứt là các đường bao $\pm A\cos\frac{(\omega_2 - \omega_1)t}{2}$ và $\pm A\sin\frac{(\omega_2 - \omega_1)t}{2}$. Một chu kì phách $T_\mathrm{b}$ được đánh dấu.
:::

## Chu kì phách

Đường bao của vật 1 là $|A\cos\frac12(\omega_2 - \omega_1)t|$. Nó về không rồi trở lại $A$ trong khoảng thời gian mà $\frac12(\omega_2 - \omega_1)t$ tăng thêm $\pi$. Khoảng thời gian này là [chu kì phách]{.idx}:
$$ T_\mathrm{b} = \frac{2\pi}{\omega_2 - \omega_1}, \qquad f_\mathrm{b} = \frac{1}{T_\mathrm{b}} = f_2 - f_1 . $$ {#eq:cpl-beat-period}
[Tần số phách]{.idx key="tần số phách"} $f_\mathrm{b}$ là hiệu của hai tần số của các mode. Vật 1 đứng yên, và toàn bộ chuyển động nằm ở vật 2, tại $t = T_\mathrm{b}/2$, và lại như vậy sau mỗi chu kì phách.

Không vật nào dao động chỉ với $\omega_1$ hay chỉ với $\omega_2$. Mỗi vật dao động nhanh với $\bar\omega$, và biên độ thay đổi chậm. Tần số phách không phải là tần số thứ ba của chuyển động. Nó cho biết hai mode trở lại cùng pha bao nhiêu lần mỗi giây. Tại $t = 0$, hai mode cộng nhau ở vật 1 và triệt tiêu nhau ở vật 2. Mode 2 nhanh hơn, nên nó vượt dần mode 1, và sau nửa chu kì phách nó đi trước nửa chu kì. Khi đó hai mode triệt tiêu nhau ở vật 1 và cộng nhau ở vật 2.

::: example ex:cpl-one-block (Cho một vật bắt đầu)
Các vật của @ex:cpl-modes có $\omega_1 = \qty{10.0}{rad/s}$ và $\omega_2 = \qty{11.83}{rad/s}$. Vật 1 bắt đầu tại \qty{2.0}{cm} và vật 2 đứng yên. Tìm chu kì phách, và số dao động nhanh trước khi vật 1 dừng lần đầu.

$T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1) = \qty{3.43}{s}$. Tần số góc trung bình là $\bar\omega = \qty{10.92}{rad/s}$, nên một dao động nhanh kéo dài $2\pi/\bar\omega = \qty{0.575}{s}$. Đường bao của vật 1 về không lần đầu tại $T_\mathrm{b}/2 = \qty{1.72}{s}$, sau khoảng 3 dao động. Tại thời điểm đó $x_1 = 0$, nhưng vận tốc của nó khác không: đạo hàm của @eq:cpl-beats cho $\dot x_1 = -A\,\frac12(\omega_2 - \omega_1)\cos\bar\omega t \approx \qty{-1.8}{cm/s}$. Giá trị này bằng \qty{8}{\%} tốc độ lớn nhất $A\bar\omega = \qty{22}{cm/s}$. Liên kết mạnh, nên thừa số chậm thay đổi một chút trong một dao động, và vật 1 không dừng hẳn.
:::

Liên kết càng yếu thì hai tần số càng gần nhau, và chu kì phách càng dài. Với liên kết yếu, $k_\mathrm{c} \ll k$, viết [tỉ số liên kết]{.idx} của hai con lắc là $\varepsilon = k_\mathrm{c}/k = k_\mathrm{c}L/(mg)$. Khi đó $\omega_2 = \omega_1\sqrt{1 + 2\varepsilon} \approx \omega_1(1 + \varepsilon)$, và
$$ \omega_2 - \omega_1 \approx \varepsilon\,\omega_1, \qquad T_\mathrm{b} \approx \frac{T_0}{\varepsilon}, $$ {#eq:cpl-weak}
trong đó $T_0 = 2\pi/\omega_1$ là chu kì của một con lắc khi không có liên kết. Với liên kết bằng một phần trăm, chu kì phách dài khoảng một trăm dao động. Vậy một liên kết yếu có tác dụng lớn, nếu ta chờ đủ lâu. Dù liên kết yếu đến đâu, toàn bộ năng lượng của con lắc 1 vẫn truyền sang con lắc 2. Chỉ có thời gian truyền là phụ thuộc vào liên kết.

::: example ex:cpl-pendulums (Hai con lắc với liên kết một phần trăm)
Hai con lắc giống nhau có chiều dài $L = \qty{1.00}{m}$ được nối bằng một lò xo với $\varepsilon = 0.010$. Tìm các tần số chuẩn và chu kì phách, và so sánh với @eq:cpl-weak.

$\omega_1 = \sqrt{\const{g}/L} = \qty{3.132}{rad/s}$, và $\omega_2 = \omega_1\sqrt{1 + 2\varepsilon} = \qty{3.163}{rad/s}$. @eq:cpl-beat-period cho $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1) = \qty{202}{s}$, hơn ba phút. Chu kì của một con lắc là $T_0 = 2\pi/\omega_1 = \qty{2.006}{s}$, và @eq:cpl-weak cho $T_0/\varepsilon = \qty{201}{s}$, sai khác dưới \qty{0.5}{\%}. Trong một chu kì phách, mỗi con lắc dao động khoảng 100 lần.
:::

@fig:cpl-beat-vs-coupling vẽ chu kì phách theo tỉ số liên kết cho ba chiều dài. Trên các trục có thang logarit, các đường là đường thẳng có hệ số góc $-1$, như @eq:cpl-weak cho biết. Bài thực hành của chương này (@sec:cpl-coupled-pendulums) đo đường thẳng đó cho hai cái chai treo trên một sợi dây.

::: figure fig:cpl-beat-vs-coupling {fig=m2-04-beat-vs-coupling width=1}
Chu kì phách $T_\mathrm{b}$ của hai con lắc giống nhau theo tỉ số liên kết $\varepsilon$, với các chiều dài \qty{0.5}{m}, \qty{1}{m} và \qty{2}{m}, trên các thang logarit. Chấm tròn ứng với @ex:cpl-pendulums.
:::

::: check chk:cpl-coupling-from-beats
Hai con lắc giống nhau có chu kì dao động \qty{1.5}{s} cho chu kì phách \qty{60}{s}. Tìm tỉ số liên kết $\varepsilon$.
:::

## Năng lượng của mỗi con lắc

Gọi $E_1$ là năng lượng của con lắc 1, gồm động năng và thế năng của dao động riêng của nó, và $E_2$ là năng lượng của con lắc 2. Với liên kết yếu, năng lượng của liên kết nhỏ, và $E_1 + E_2 \approx E$, năng lượng toàn phần. Trong một dao động nhanh, đường bao hầu như không đổi, nên con lắc 1 có năng lượng của một dao động tử với biên độ $A\cos\frac12(\omega_2 - \omega_1)t$, và con lắc 2 có biên độ $A\sin\frac12(\omega_2 - \omega_1)t$. Năng lượng của một dao động tử tỉ lệ với bình phương biên độ của nó, nên
$$ E_1 \approx E\cos^2\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big), \qquad E_2 \approx E\sin^2\!\Big(\frac{\omega_2 - \omega_1}{2}\,t\Big). $$ {#eq:cpl-beat-energy}
Năng lượng truyền từ con lắc 1 sang con lắc 2 và trở lại một lần trong mỗi chu kì phách (@fig:cpl-beat-energy). Năng lượng của lò xo liên kết là $\tfrac12 k_\mathrm{c}(x_2 - x_1)^2 = \tfrac12 k_\mathrm{c}q_2^2$. Với điều kiện ban đầu của mục này, nó lớn nhất tại $t = 0$, khi nó bằng phần $k_\mathrm{c}/(k + k_\mathrm{c})$ của năng lượng toàn phần, một phần trăm với @ex:cpl-pendulums.

::: figure fig:cpl-beat-energy {fig=m2-04-beat-energy width=1 interactive=cpl-beats-energy}
Các năng lượng $E_1$ và $E_2$ của hai con lắc ở @fig:cpl-beats theo thời gian, tính theo phần của năng lượng toàn phần $E$, trong hai chu kì phách. Đường nét đứt là tổng $E_1 + E_2$.
:::

Năng lượng truyền từ con lắc này sang con lắc kia bằng cách nào, khi ở mỗi thời điểm con lắc nào cũng chỉ tuân theo định luật Newton? Lò xo liên kết sinh công lên mỗi con lắc. Lúc đầu, con lắc 2 đứng yên, và lò xo đẩy nó một chút ở mỗi dao động của con lắc 1, vào đúng những lúc làm dao động của nó lớn dần. Đây là sự [cộng hưởng]{.idx} ở Chương 3: con lắc 2 chịu một lực cưỡng bức có đúng tần số của nó. Lực của lò xo lên con lắc 2 sớm pha một phần tư chu kì so với độ dịch chuyển của nó, như lực cưỡng bức khi cộng hưởng, nên lực này sinh công dương trong mỗi dao động. Sau đó con lắc 2 kéo ngược lại con lắc 1 và lấy năng lượng của nó. Khi chuyển động của con lắc 2 lớn và chuyển động của con lắc 1 bằng không, pha của lực đẩy đã đổi nửa chu kì, và sự truyền năng lượng đổi chiều.

Nhìn theo các tọa độ chuẩn thì không có gì thay đổi. Theo @eq:cpl-mode-energy, $E_{q_1}$ và $E_{q_2}$ không đổi, mỗi đại lượng bằng một nửa năng lượng toàn phần với điều kiện ban đầu này. Năng lượng di chuyển giữa các con lắc, nhưng không di chuyển giữa các mode. Có phách chỉ vì hai mode lúc cùng pha, lúc lệch pha.

## Trả lời các câu dự đoán

::: example ex:cpl-predict (Những cái chai ở phần mở đầu)
Trả lời ba câu hỏi dự đoán ở phần mở đầu của chương.

(a) Chai 2 bắt đầu dao động, với dao động lớn dần trong nửa chu kì phách. Tại $t = T_\mathrm{b}/2$, chai 2 có toàn bộ dao động, và chai 1 treo gần như đứng yên. Sau đó chuyển động truyền trở lại. (b) Không. Chai 1 dao động với tần số góc trung bình $\bar\omega$, với biên độ tăng và giảm theo chu kì phách. Nó không bao giờ dao động chỉ với $\omega_1$ hay chỉ với $\omega_2$. (c) Kéo cả hai chai cùng một khoảng về cùng một phía là điều kiện ban đầu của mode 1. Sợi dây giữ nguyên hình dạng, hai chai dao động cùng nhau với $\omega_1$, và không có năng lượng truyền giữa chúng. Kéo cùng một khoảng về hai phía ngược nhau, chúng bắt đầu mode 2, và mode này cũng không có sự truyền năng lượng.
:::

## Phách trong âm thanh

Hãy thổi cùng một nốt trên hai cây sáo hơi lệch nhau, bạn nghe âm to lên rồi nhỏ đi, dù không có gì nối hai cây sáo. Phách không cần liên kết. Tổng của hai dao động bất kì có tần số gần nhau đều có phách. Hai nốt \qty{440}{Hz} và \qty{444}{Hz} chơi cùng lúc nghe như một nốt \qty{442}{Hz}, có [độ to]{.idx} tăng và giảm bốn lần mỗi giây (@fig:cpl-sound-beats). Tai nghe thấy đường bao như một nhịp đập chậm. Với âm thanh, @eq:cpl-beat-period cho tần số phách $f_\mathrm{b} = |f_2 - f_1|$, với dấu giá trị tuyệt đối vì nốt nào cũng có thể là nốt cao hơn.

::: figure fig:cpl-sound-beats {fig=m2-04-sound-beats width=1}
Tổng của hai âm có biên độ bằng nhau ở \qty{440}{Hz} và \qty{444}{Hz}. (a) \qty{10}{ms} đầu tiên: tổng trông như một âm duy nhất. (b) Giây đầu tiên: đường bao tăng và giảm với chu kì phách $T_\mathrm{b} = \qty{0.25}{s}$.
:::

::: example ex:cpl-guitar (Lên dây đàn guitar bằng phách)
Dây La của một cây [đàn guitar]{.idx key="đàn guitar!lên dây bằng phách"} phải phát ra âm \qty{110}{Hz}. Một [máy chỉnh âm]{.idx} phát một âm đúng \qty{110}{Hz}, và hai âm phát cùng lúc cho tần số phách \qty{0.50}{Hz}. Tìm các tần số có thể có của dây đàn, và nêu cách tìm ra tần số nào là đúng.

Dây đàn có $f = \qty{110}{Hz} \pm f_\mathrm{b}$, nên là \qty{109.5}{Hz} hoặc \qty{110.5}{Hz}. Độ to tăng và giảm một lần trong $T_\mathrm{b} = 1/f_\mathrm{b} = \qty{2.0}{s}$. Sai số là $f_\mathrm{b}/(\qty{110}{Hz}) = \qty{0.45}{\%}$ của tần số. Để tìm dấu, hãy lên dây căng hơn một chút, khi đó tần số của dây tăng. Nếu phách chậm lại, lúc đầu dây bị thấp, ở \qty{109.5}{Hz}. Nếu phách nhanh hơn, lúc đầu dây bị cao. Người chơi đàn vặn khóa đàn cho đến khi hết phách.
:::

::: check chk:cpl-sound-beats
Hai âm thoa \qty{256}{Hz} và \qty{259}{Hz} phát âm cùng lúc. Tìm tần số phách, chu kì phách và tần số mà ta nghe thấy.
:::
