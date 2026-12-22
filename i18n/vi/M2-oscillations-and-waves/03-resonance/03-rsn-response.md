---
title: Đường cong đáp ứng
source: content/M2-oscillations-and-waves/03-resonance/03-rsn-response.md
source_hash: "517d518c"
translator: agent
reviewed_by: ""
---

Hãy lấy lại chiếc đai ốc treo trên dây chun, và đưa tay chậm lúc đầu rồi nhanh dần lên. Đai ốc đi theo tay bạn, rồi nó dao động thật mạnh, và cuối cùng nó gần như đứng yên. Hai con số của trạng thái ổn định trong @sec:rsn-driven, biên độ $A$ và độ trễ $\delta$, mô tả những gì bạn thấy. Trong mục này, ta quét $\omega$ từ không tới vượt xa $\omega_0$ và theo dõi chúng. Khi quét, ta đi qua ba vùng, và trong mỗi vùng, một lực khác nhau cân bằng với lực cưỡng bức.

## Các đường cong đáp ứng

@fig:rsn-amplitude vẽ $A/(F_0/k)$ của @eq:rsn-scaled theo $u = \omega/\omega_0$ với năm giá trị của $Q$, trên thang lôga để cả các đỉnh cao lẫn các đuôi nhỏ đều hiện ra. @fig:rsn-lag vẽ độ trễ. Mọi đường cong đều bắt đầu ở $A = F_0/k$ và $\delta = 0$, đều đi qua $\delta = 90^\circ$ ở $\omega_0$, và đều giảm theo $1/u^2$ với $\delta$ gần $180^\circ$ ở tần số cao. Giữa hai đầu đó, sự tắt dần quyết định biên độ leo cao đến đâu và độ trễ thay đổi nhanh đến đâu.

::: figure fig:rsn-amplitude {fig=m2-03-amplitude width=1 interactive=rsn-response}
Biên độ của trạng thái ổn định, theo đơn vị độ giãn tĩnh $F_0/k$, theo $\omega/\omega_0$ với $Q = 1$, 2, 5, 10 và 30, trên thang lôga. Một chấm rỗng đánh dấu giá trị $Q$ ở $\omega_0$, và một chấm đặc đánh dấu đỉnh, nằm hơi thấp hơn $\omega_0$. Ở xa phía trên $\omega_0$, mọi đường cong đều theo $(\omega_0/\omega)^2$ (nét đứt), bất kể sự tắt dần.
:::

::: figure fig:rsn-lag {fig=m2-03-lag width=1}
Độ trễ pha $\delta$ của chuyển động so với lực, với cùng năm giá trị của $Q$. Mọi đường cong đều đi qua $90^\circ$ ở $\omega_0$; $Q$ càng lớn, độ trễ chuyển từ $0$ sang $180^\circ$ càng đột ngột. Hai chấm trên đường cong $Q = 5$, ở $45^\circ$ và $135^\circ$, là các điểm nửa công suất của nó trong @sec:rsn-power.
:::

## Ba vùng

Bốn số hạng của @eq:rsn-equation là lực cưỡng bức, lực lò xo, lực cản và tích của khối lượng với gia tốc, mà ta gọi là số hạng quán tính. Trong trạng thái ổn định, độ lớn của chúng là $F_0$, $kA$, $b\omega A$ và $m\omega^2A$. Theo đơn vị $F_0$, chúng là 1, $A/(F_0/k)$, $(u/Q)\,A/(F_0/k)$ và $u^2A/(F_0/k)$. @fig:rsn-regions vẽ chúng với $Q = 5$ trong mỗi vùng.

::: figure fig:rsn-regions {fig=m2-03-regions width=1}
Độ lớn của bốn số hạng trong phương trình chuyển động ở trạng thái ổn định, theo đơn vị biên độ lực cưỡng bức $F_0$, với $Q = 5$. (a) Ở xa phía dưới cộng hưởng, lực lò xo gần bằng lực cưỡng bức. (b) Tại cộng hưởng, số hạng lò xo và số hạng quán tính bằng nhau và triệt tiêu nhau, và riêng lực cản cân bằng với lực cưỡng bức. (c) Ở xa phía trên cộng hưởng, số hạng quán tính gần bằng lực cưỡng bức. Các số hạng không cộng như những con số thông thường, vì chúng hướng theo những phương khác nhau trong @fig:rsn-phasor.
:::

*Dưới cộng hưởng*, $\omega \ll \omega_0$. Lực cưỡng bức thay đổi chậm tới mức vật gần như cân bằng tại mỗi thời điểm, với lực lò xo bằng và ngược chiều với lực cưỡng bức. Khi đó $x = (F_0/k)\cos\omega t$: biên độ bằng độ giãn tĩnh, và chuyển động đi cùng nhịp với lực, $\delta \approx 0$. Chỉ có độ cứng $k$ là quan trọng, và vùng này được gọi là [vùng do độ cứng chi phối]{.idx key="dao động tử cưỡng bức!vùng do độ cứng chi phối"}. Khi ô tô đi qua một quả đồi dài và thoải, các lò xo của nó làm việc theo cách này.

*Tại cộng hưởng*, $\omega = \omega_0$. Khi đó $m\omega^2 = k$, và số hạng lò xo và số hạng quán tính triệt tiêu nhau tại mọi thời điểm. Lực cản là lực duy nhất còn lại chống lại lực cưỡng bức, nên $b\omega_0A = F_0$, hay
$$ A(\omega_0) = \frac{F_0}{b\omega_0} = Q\,\frac{F_0}{k} . $$ {#eq:rsn-amplitude-at-resonance}
Số hạng lực cản cùng pha với vận tốc, nên vận tốc cùng pha với lực, và vị trí trễ sau lực một phần tư chu kì, $\delta = 90^\circ$. Vùng này được gọi là [vùng do sự tắt dần chi phối]{.idx key="dao động tử cưỡng bức!vùng do sự tắt dần chi phối"}: độ lớn của chuyển động chỉ do lực cản quyết định, và một dao động tử có $Q = 100$ dịch chuyển xa gấp một trăm lần độ giãn tĩnh.

*Trên cộng hưởng*, $\omega \gg \omega_0$. Lực cưỡng bức thay đổi nhanh tới mức lò xo hầu như không kịp tác dụng, và vật đáp ứng như một khối lượng tự do: $m\ddot{x} \approx F_0\cos\omega t$. Lấy tích phân hai lần cho $x = -(F_0/m\omega^2)\cos\omega t$, một biên độ giảm theo $1/\omega^2$ và một chuyển động ngược chiều với lực, $\delta \approx 180^\circ$. Chỉ có khối lượng là quan trọng, và vùng này được gọi là [vùng do khối lượng chi phối]{.idx key="dao động tử cưỡng bức!vùng do khối lượng chi phối"}.

@fig:rsn-motion cho thấy lực và chuyển động trong hai chu kì ở mỗi vùng. Độ trễ $90^\circ$ tại cộng hưởng có nghĩa là lực lớn nhất khi vật đi qua tâm với tốc độ lớn nhất. Bạn đẩy một đứa trẻ trên xích đu cũng theo cách đó: bạn đẩy khi xích đu đang đi ra xa bạn, nên lực đẩy luôn sinh công dương.

::: figure fig:rsn-motion {fig=m2-03-motion width=1}
Lực cưỡng bức $F/F_0$ (nét đứt) và chuyển động ổn định $x/A$ (nét liền) trong hai chu kì của lực cưỡng bức, với $Q = 5$. (a) Dưới cộng hưởng, chuyển động đi cùng nhịp với lực. (b) Tại cộng hưởng, chuyển động trễ một phần tư chu kì, và lực lớn nhất khi vật đi qua tâm. (c) Trên cộng hưởng, chuyển động gần như ngược chiều với lực.
:::

::: example ex:rsn-hand-spring (Lắc một lò xo bằng tay)
Một vật $\qty{0.20}{kg}$ treo vào một lò xo mềm có $k = \qty{8.0}{N/m}$, và bạn di chuyển đầu trên của lò xo lên xuống theo $X\cos\omega t$ với $X = \qty{1.0}{cm}$. Lực cản của không khí cho $Q = 20$. Vật chuyển động thế nào ở $\qty{0.50}{Hz}$, ở tần số riêng của nó và ở $\qty{2.0}{Hz}$?

Đo $x$ từ vị trí cân bằng của vật khi tay ở vị trí trung bình. Lò xo bị giãn thêm $x - X\cos\omega t$ so với trạng thái cân bằng của nó, và lực cản của không khí chỉ phụ thuộc vào vận tốc của vật, nên
$$ m\ddot{x} + b\dot{x} + kx = kX\cos\omega t . $$
Đây là @eq:rsn-equation với $F_0 = kX$, nên độ giãn tĩnh $F_0/k$ là $X$. Với $k = \qty{8.0}{N/m}$ và $m = \qty{0.20}{kg}$, tần số riêng là $\omega_0 = \sqrt{k/m} = \qty{6.32}{rad/s}$, hay $f_0 = \qty{1.01}{Hz}$.

Ở $\qty{0.50}{Hz}$, $u = 0{,}497$, và @eq:rsn-scaled cho $A = 1{,}33X = \qty{1.3}{cm}$ với $\delta = 1{,}9^\circ$: vật đi theo tay. Ở $f_0$, $A = QX = \qty{20}{cm}$ với $\delta = 90^\circ$; trong thực tế, lò xo có thể chạm tới giới hạn của nó trước. Ở $\qty{2.0}{Hz}$, $u = 1{,}99$, $A = 0{,}34X = \qty{3.4}{mm}$ và $\delta = 178^\circ$: vật hầu như không chuyển động, và nó đi xuống khi tay đi lên.
:::

## Đỉnh

Các đường cong biên độ của @fig:rsn-amplitude đạt đỉnh hơi thấp hơn $\omega_0$, không phải đúng tại đó. Để tìm đỉnh, đặt $s = u^2$. Biên độ lớn nhất ở nơi biểu thức dưới căn trong @eq:rsn-scaled,
$$ D(s) = (1 - s)^2 + \frac{s}{Q^2} , $$
nhỏ nhất. Hệ số góc $D'(s) = -2(1 - s) + 1/Q^2$ của nó bằng không tại $s = 1 - 1/2Q^2$, và ở đó $D = 1/Q^2 - 1/4Q^4$. Vậy đỉnh nằm ở
$$ \omega_\mathrm{peak} = \omega_0\sqrt{1 - \frac{1}{2Q^2}} , \qquad A_\mathrm{max} = \frac{Q}{\sqrt{1 - 1/4Q^2}}\,\frac{F_0}{k} . $$ {#eq:rsn-peak}
Với $Q = 10$, đỉnh ở $0{,}9975\,\omega_0$ và cao gấp $1{,}0013$ lần $Q$. Với một cộng hưởng nhọn, độ dịch quá nhỏ để thấy được, và "[tần số cộng hưởng]{.idx key="cộng hưởng!tần số"}" có nghĩa là $\omega_0$. Với $Q = 1$, đỉnh ở $0{,}71\,\omega_0$ và chỉ cao gấp 1,15 lần độ giãn tĩnh. Với $Q < 1/\sqrt{2} = 0{,}71$, hệ số góc dương tại $s = 0$, và biên độ giảm ngay từ đầu, hoàn toàn không có đỉnh.

Đỉnh của biên độ dịch xuống khi tắt dần tăng, nhưng các đỉnh khác thì không. Biên độ vận tốc $\omega A$ đạt đỉnh đúng tại $\omega_0$ với mọi $Q$, vì $\omega A = (F_0/m)/\sqrt{(\omega_0^2/\omega - \omega)^2 + \gamma^2}$ và số hạng thứ nhất dưới căn bằng không ở đó. Công suất của @sec:rsn-power đạt đỉnh tại $\omega_0$ vì cùng lí do. Tần số của dao động tự do, $\omega_\mathrm{d} = \omega_0\sqrt{1 - 1/4Q^2}$ của @eq:dmp-omega-d, là một tần số thứ ba. Với một cộng hưởng nhọn, cả ba trùng với $\omega_0$ với sai lệch tương đối không quá $1/4Q^2$.

::: definition def:rsn-resonance (Cộng hưởng)
**Cộng hưởng** là đáp ứng ổn định lớn của một dao động tử cưỡng bức đối với một lực cưỡng bức có tần số gần tần số riêng $\omega_0$ của nó. Tại $\omega_0$, biên độ bằng $Q$ lần độ giãn tĩnh, và chuyển động trễ sau lực $90^\circ$. Cộng hưởng nhọn khi $Q$ lớn, và $Q$ càng lớn thì dải tần số cưỡng bức cho đáp ứng lớn càng hẹp.
:::

Một đứa trẻ trên [xích đu]{.idx} cho thấy tất cả những điều này. Hãy đẩy mỗi lần đưa một cái, vào đúng lúc, và mỗi cú đẩy thêm vào một ít năng lượng. Nếu hoàn toàn không có ma sát, năng lượng sẽ tăng không giới hạn: $Q$ là vô cùng và biên độ ổn định cũng vậy. Khi có ma sát, xích đu đưa lớn dần cho tới khi năng lượng mất đi trong mỗi lần đưa bằng năng lượng mà một cú đẩy cung cấp, và đó là trạng thái ổn định. Nếu đẩy sai nhịp, các cú đẩy lúc thì cùng chiều chuyển động, lúc thì ngược chiều, và xích đu hầu như không chuyển động.

::: check chk:rsn-response
1. Một màng loa có $f_0 = \qty{50}{Hz}$. Chuyển động của nó ở $\qty{5}{kHz}$ do độ cứng, sự tắt dần hay khối lượng chi phối? Biên độ của màng loa thay đổi thế nào khi tần số tăng gấp đôi?
2. Tìm tần số và độ cao của đỉnh biên độ với $Q = 2$.
3. Một lực cưỡng bức ở $\omega_0$ được tăng lên để $F_0$ gấp đôi, và cùng lúc đó hệ số cản cũng gấp đôi. Biên độ thay đổi thế nào?
:::
