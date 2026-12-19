---
title: Chuyển động tịnh tiến và chuyển động quay cùng lúc
source: content/M1-mechanics/08-rotation/07-translation-and-rotation.md
source_hash: "c4984984"
translator: agent:m1ch08
reviewed_by: ""
---

Một chiếc cờ lê bị ném đi lộn vòng trong không khí, và một con yo-yo quay tít khi rơi theo sợi dây của nó. Không vật nào quay quanh một trục cố định. Tuy vậy, chuyển động của mỗi vật lại đơn giản nếu ta nhìn nó theo đúng cách. Khối tâm chuyển động như một chất điểm, theo Chương 5, và vật quay quanh khối tâm của nó. Mục này cho thấy hai chuyển động tuân theo hai định luật riêng, và động năng tách thành hai phần riêng.

## Hai chuyển động của một vật rắn

Ta xét một vật rắn chuyển động trong một mặt phẳng: mỗi hạt chuyển động song song với một mặt phẳng cố định, và vật quay quanh một trục vuông góc với mặt phẳng đó. Một bánh xe, một con yo-yo và một quả cầu lăn trên một đường thẳng chuyển động theo cách này. Gọi $\mathbf{R}_\mathrm{cm}$ là vị trí của khối tâm, và viết vị trí của hạt $i$ là $\mathbf{r}_i = \mathbf{R}_\mathrm{cm} + \mathbf{r}_i'$. Khi đó $\mathbf{r}_i'$ là vị trí của hạt nhìn từ khối tâm. Trong hệ quy chiếu khối tâm, vật là rắn, và nó quay quanh trục đi qua khối tâm với vận tốc góc $\omega$. Vậy mỗi hạt có vận tốc $\mathbf{v}_i = \mathbf{v}_\mathrm{cm} + \mathbf{v}_i'$, với $v_i' = \omega r_{\perp i}'$, trong đó $r_{\perp i}'$ là khoảng cách từ hạt đến trục đó.

**Chuyển động của tâm.** Khối tâm chuyển động như một chất điểm khối lượng $M$ dưới tác dụng của tổng các ngoại lực, @eq:cm-motion:
$$ M\mathbf{a}_\mathrm{cm} = \mathbf{F}_\text{ext} . $$
Định luật này không quan tâm các lực đặt ở đâu trên vật. Một lực đặt ở vành và cùng lực đó đặt ở tâm cho khối tâm cùng một gia tốc.

**Động năng.** @eq:k-cm-rel của Chương 6 tách động năng của một hệ bất kì thành hai phần. Đó là năng lượng $\tfrac12Mv_\mathrm{cm}^2$ của chuyển động của khối tâm và năng lượng $K_\text{rel}$ của chuyển động so với khối tâm. Với một vật rắn, chuyển động so với khối tâm là chuyển động quay quanh nó, nên $K_\text{rel} = \sum_i \tfrac12m_i\omega^2r_{\perp i}'^2 = \tfrac12I_\mathrm{cm}\omega^2$. Vậy
$$ K = \tfrac12Mv_\mathrm{cm}^2 + \tfrac12I_\mathrm{cm}\omega^2 . $$ {#eq:kinetic-energy-split}
Với một vật lăn, đây là @eq:rolling-energy. Nhưng @eq:kinetic-energy-split đúng với mọi chuyển động trong mặt phẳng, kể cả khi vật trượt.

## Định luật quay đối với khối tâm

Định luật $\tau = I\alpha$ của @eq:tau-i-alpha đúng với một trục cố định. Khối tâm của con yo-yo có gia tốc, nên trục của nó không cố định. Nhưng định luật vẫn đúng đối với trục đi qua khối tâm.

::: derivation der:tau-cm (Định luật quay đối với khối tâm)
Với hạt $i$, định luật II là $m_i\mathbf{a}_i = \mathbf{F}_i + \sum_j \mathbf{F}_{ij}$, với ngoại lực $\mathbf{F}_i$ và các nội lực $\mathbf{F}_{ij}$. Nhân có hướng từ bên trái với $\mathbf{r}_i'$ và cộng trên mọi hạt:
$$ \sum_i \mathbf{r}_i'\times\mathbf{F}_i + \sum_{i,j} \mathbf{r}_i'\times\mathbf{F}_{ij} = \sum_i m_i\,\mathbf{r}_i'\times\mathbf{a}_i . $$
Tổng thứ nhất là mômen $\boldsymbol{\tau}_\mathrm{cm}$ của các ngoại lực đối với khối tâm. Trong tổng thứ hai, các lực giữa hai hạt bằng nhau, ngược chiều và cùng giá, nên mômen của chúng triệt tiêu đối với mọi điểm, như trong @der:tau-i-alpha.

Ở vế phải, viết $\mathbf{a}_i = \mathbf{a}_\mathrm{cm} + \mathbf{a}_i'$, trong đó $\mathbf{a}_i'$ là gia tốc của hạt nhìn từ khối tâm. Vế phải trở thành
$$ \Big(\sum_i m_i\mathbf{r}_i'\Big)\times\mathbf{a}_\mathrm{cm} + \sum_i m_i\,\mathbf{r}_i'\times\mathbf{a}_i' . $$
Tổng thứ nhất bằng không, vì trong hệ quy chiếu của chính nó, khối tâm ở $\mathbf{r}' = 0$: $\sum_i m_i\mathbf{r}_i' = 0$ theo @def:centre-of-mass. Trong tổng thứ hai, mỗi hạt chuyển động trên một đường tròn quanh trục đi qua khối tâm, trục này cố định trong hệ quy chiếu đó. Vậy tổng thứ hai giống như trong @der:tau-i-alpha, và thành phần của nó dọc theo trục là $I_\mathrm{cm}\alpha$. Vậy
$$ \tau_{\mathrm{cm},z} = I_\mathrm{cm}\alpha . $$ {#eq:tau-cm}
:::

Gia tốc của khối tâm biến mất nhờ một tính chất của khối tâm: khối lượng cân bằng quanh nó. Đối với một điểm chuyển động khác, định luật $\tau = I\alpha$ nói chung là sai. Vậy với một vật chuyển động trong mặt phẳng, ta dùng hai định luật: @eq:cm-motion cho khối tâm, và @eq:tau-cm cho chuyển động quay quanh nó. Cùng với một điều kiện như @eq:rolling-condition, chúng cho ta chuyển động của vật.

## Ba ví dụ

::: example ex:yo-yo (Con yo-yo)
Một con yo-yo khối lượng $M = \qty{0.050}{kg}$ gần giống một đĩa đồng chất bán kính $R = \qty{3.0}{cm}$. Dây của nó quấn quanh một trục bán kính $r = \qty{0.50}{cm}$, và đầu trên của dây được giữ yên. Con yo-yo rơi từ trạng thái nghỉ, và dây tháo ra mà không trượt, như trong @fig:yo-yo-fbd. Tìm gia tốc của con yo-yo, lực căng của dây, và tốc độ cùng tốc độ quay sau khi rơi được $\qty{0.80}{m}$.

*Lời giải.* Có hai lực tác dụng: trọng lực $Mg$ hướng xuống đặt tại tâm, và lực căng $F_T$ hướng lên, ở khoảng cách $r$ đến tâm. Chọn chiều dương hướng xuống. @eq:cm-motion và @eq:tau-cm cho
$$ Mg - F_T = Ma , \qquad F_Tr = I_\mathrm{cm}\alpha . $$
Dây không trượt trên trục, và đầu trên của nó cố định. Vậy con yo-yo lăn xuống theo dây giống như một bánh xe bán kính $r$ lăn trên mặt đất, và $a = \alpha r$. Với $I_\mathrm{cm} = \tfrac12MR^2$, phương trình thứ hai cho $F_T = \tfrac12(R/r)^2Ma$, và phương trình thứ nhất cho
$$ a = \frac{g}{1 + I_\mathrm{cm}/Mr^2} = \frac{g}{1 + \tfrac12(R/r)^2} = \frac{\const{g}}{19} = \qty{0.516}{m/s^2} . $$
Lực căng là $F_T = M(g - a) = \qty{0.050}{kg} \times (\const{g} - \qty{0.516}{m/s^2}) = \qty{0.46}{N}$, nhỏ hơn trọng lượng $\qty{0.49}{N}$ một chút. Sau $\qty{0.80}{m}$, $v = \sqrt{2 \times 0{,}516 \times 0{,}80}\,\mathrm{m/s} = \qty{0.91}{m/s}$, và $\omega = v/r = \qty{182}{rad/s}$, khoảng 1740 vòng/phút.

*Kiểm tra.* @eq:rolling-acceleration có cùng dạng với $\theta = \qty{90}{°}$ và bán kính $r$ của trục thay cho $R$. Một trục nhỏ cho tỉ số $I_\mathrm{cm}/Mr^2$ lớn, ở đây là 18. Vậy con yo-yo rơi chậm và quay nhanh: $\tfrac{18}{19}$ động năng của nó, 95 phần trăm, nằm trong chuyển động quay. Ở cuối dây, con yo-yo vẫn tiếp tục quay, và một con yo-yo tốt "ngủ" ở đó.
:::

::: figure fig:yo-yo-fbd {fig=m1-08-yo-yo-fbd width=0.8}
(a) Một con yo-yo rơi khi dây của nó tháo ra khỏi trục bán kính $r$. (b) Giản đồ lực của nó: trọng lực $M\mathbf{g}$ tại tâm và lực căng $\mathbf{F}_T$ ở khoảng cách $r$ đến tâm. Lực căng làm chậm sự rơi, và mômen của nó đối với tâm làm con yo-yo quay nhanh dần.
:::

Ví dụ tiếp theo là một quả cầu bị trượt. Ở đây điểm tiếp xúc trượt, nên lực ma sát là ma sát trượt, và @eq:rolling-condition không đúng cho đến khi sự trượt dừng lại.

::: example ex:bowling-ball (Quả bóng bowling trượt rồi lăn)
Một người chơi bowling ném một quả bóng bán kính $R = \qty{0.11}{m}$ dọc theo đường lăn với tốc độ $v_0 = \qty{8.0}{m/s}$, không có chuyển động quay. Quả bóng gần giống một quả cầu đặc đồng chất, và hệ số ma sát trượt giữa quả bóng và đường lăn là $\mu_k = \qty{0.10}{}$. Tìm thời điểm quả bóng bắt đầu lăn không trượt, quãng đường nó đã đi, và tốc độ của nó khi đó.

*Lời giải.* Lúc đầu, đáy của quả bóng trượt về phía trước trên đường lăn, nên lực ma sát trượt $F_f = \mu_kMg$ hướng về phía sau. Nó làm tâm chậm lại: theo @eq:cm-motion, $v = v_0 - \mu_kgt$. Mômen $F_fR$ của nó đối với tâm làm quả bóng quay nhanh dần: theo @eq:tau-cm, $\mu_kMgR = \tfrac25MR^2\alpha$, nên $\alpha = \tfrac52\mu_kg/R$ và $\omega R = \tfrac52\mu_kgt$. @fig:skid-to-roll cho thấy hai tốc độ này. Sự trượt dừng lại khi $v = \omega R$:
$$ v_0 - \mu_kgt_1 = \tfrac52\mu_kgt_1 , \qquad t_1 = \frac{2v_0}{7\mu_kg} = \frac{2 \times \qty{8.0}{m/s}}{7 \times 0.10 \times \const{g}} = \qty{2.33}{s} . $$
Khi đó $v_1 = v_0 - \mu_kgt_1 = \tfrac57v_0 = \qty{5.7}{m/s}$. Quả bóng đã đi được $\tfrac12(v_0 + v_1)t_1 = \qty{16.0}{m}$, gần cuối một đường lăn dài $\qty{18.3}{m}$. Từ đó trở đi nó lăn không trượt, và trên đường lăn nằm ngang, lực ma sát bằng không.

*Kiểm tra.* Tốc độ cuối $\tfrac57v_0$ không phụ thuộc vào $\mu_k$, khối lượng hay bán kính. Lực ma sát chỉ quyết định sự trượt kéo dài bao lâu. Động năng giảm từ $\tfrac12Mv_0^2$ xuống $\tfrac12Mv_1^2 \times \tfrac75 = \tfrac57 \times \tfrac12Mv_0^2$. Vậy $\tfrac27$ năng lượng biến thành nhiệt trong lúc quả bóng trượt trên đường lăn. Chương 9 tìm ra $\tfrac57v_0$ chỉ trong một dòng nhờ mômen động lượng.
:::

::: figure fig:skid-to-roll {fig=m1-08-skid-to-roll width=1}
Một quả bóng bowling được ném với tốc độ $\qty{8.0}{m/s}$ không quay, với $\mu_k = \qty{0.10}{}$. Tốc độ $v$ của tâm giảm, và tốc độ $\omega R$ của vành quanh tâm tăng, cả hai đều tuyến tính. Chúng gặp nhau tại $t_1 = \qty{2.33}{s}$, ở $\tfrac57v_0 = \qty{5.7}{m/s}$. Từ đó trở đi quả bóng lăn không trượt với tốc độ không đổi.
:::

Trên một mặt dốc, lực ma sát có thêm một việc. @fig:slip-then-roll cho thấy cùng quả bóng đó được đặt xuống với tốc độ $\qty{3.0}{m/s}$ không quay trên một dốc $\qty{10}{°}$, với $\mu_k = \qty{0.10}{}$. Khi quả bóng trượt, lực ma sát hướng lên dốc. Khi đó tâm chỉ tăng tốc với gia tốc $g(\sin\theta - \mu_k\cos\theta)$, còn $\omega R$ tăng với tốc độ $\tfrac52\mu_kg\cos\theta$. Hai đại lượng gặp nhau tại $t_1 = \qty{1.79}{s}$, ở $\qty{4.32}{m/s}$. Từ đó trở đi quả bóng lăn với gia tốc $\tfrac57g\sin\theta$ của @eq:rolling-acceleration. Lực ma sát biến $\qty{2.59}{J}$ cho mỗi kilôgam của quả bóng thành nhiệt, tất cả trước $t_1$. Chương trình sims/M1/slip-roll tính chuyển động này từng bước một.

::: figure fig:slip-then-roll {fig=m1-08-slip-then-roll width=1}
Một quả cầu đặc được đặt xuống với tốc độ $\qty{3.0}{m/s}$ không quay trên một dốc $\qty{10}{°}$, với $\mu_k = \qty{0.10}{}$. (a) Tốc độ $v$ của tâm và tốc độ $\omega R$ của vành quanh tâm gặp nhau tại $t^* = \qty{1.79}{s}$, rồi quả cầu lăn. (b) Động năng tịnh tiến và động năng quay, và năng lượng mà lực ma sát biến thành nhiệt. Sự mất năng lượng dừng tại $t^*$.
:::

Ví dụ cuối cùng có một trục cố định, bản lề của một cây thước đang rơi. Bản lề đẩy lên cây thước, và ta tìm lực này từ chuyển động của khối tâm.

::: example ex:falling-stick (Cây thước rơi nhanh hơn hòn đá)
Một cây thước mét khối lượng $M = \qty{0.10}{kg}$ và chiều dài $L = \qty{1.00}{m}$ quay trên một bản lề ở một đầu, như trong @fig:falling-stick. Bạn giữ nó nằm ngang rồi thả ra. Tìm gia tốc của đầu tự do và lực của bản lề tại thời điểm đầu tiên.

*Lời giải.* Trọng lực đặt tại tâm, cách bản lề $L/2$, và @eq:tau-i-alpha đối với bản lề cho $Mg\,L/2 = \tfrac13ML^2\alpha$. Vậy $\alpha = 3\const{g}/(2L) = \qty{14.7}{rad/s^2}$. Tại thời điểm đầu tiên $\omega = 0$, nên cây thước không có gia tốc hướng về bản lề. Đầu tự do có gia tốc $\alpha L = \tfrac32\const{g} = \qty{14.7}{m/s^2}$, hướng thẳng xuống. Tâm có gia tốc $\alpha L/2 = \tfrac34g$, và @eq:cm-motion cho lực $F$ của bản lề, hướng lên: $Mg - F = M\,\tfrac34g$, nên $F = \tfrac14M\const{g} = \qty{0.25}{N}$.

*Kiểm tra.* Đầu cây thước rơi nhanh hơn một hòn đá rơi tự do. Một đồng xu đặt ở đầu thước bị bỏ lại phía sau, và nó rơi tự do trong khi cây thước rơi xa khỏi nó. Tâm rơi chậm hơn $g$, vì bản lề đỡ cây thước với một phần tư trọng lượng của nó.
:::

::: figure fig:falling-stick {fig=m1-08-falling-stick width=1}
(a) Một cây thước trên bản lề, được thả từ trạng thái nghỉ ở góc $\varphi$ phía trên phương ngang. (b) Gia tốc hướng xuống của đầu tự do tại thời điểm đầu tiên, $\tfrac32g\cos^2\varphi$, theo $\varphi$. Dưới $\qty{35}{°}$, đầu thước rơi nhanh hơn $g$, nên một đồng xu ở đầu thước bị bỏ lại phía sau.
:::

Nếu cây thước bắt đầu từ trạng thái nghỉ ở góc $\varphi$ phía trên phương ngang, cánh tay đòn của trọng lực là $\tfrac12L\cos\varphi$, và đầu thước chuyển động vuông góc với thước với gia tốc $\tfrac32g\cos\varphi$. Thành phần hướng xuống của nó là $\tfrac32g\cos^2\varphi$. Thành phần này lớn hơn $g$ nếu $\cos^2\varphi > \tfrac23$, tức là khi $\varphi < \qty{35.3}{°}$.

::: check chk:translation-and-rotation
1. Một chiếc cờ lê trượt trên một mặt bàn nhẵn và quay. Điểm nào của nó chuyển động thẳng đều?
2. Một quả cầu đặc lăn không trượt với tốc độ $\qty{2.0}{m/s}$. Khối lượng của nó là $\qty{0.50}{kg}$. Tìm động năng của nó và phần nằm trong chuyển động quay.
3. Với con yo-yo của @ex:yo-yo, gia tốc bằng bao nhiêu nếu trục có bán kính $\qty{1.0}{cm}$?
4. Trong @ex:bowling-ball, lực ma sát tác dụng theo chiều nào khi quả bóng trượt? Nó có tác dụng gì lên chuyển động quay?
5. Vì sao $\tau = I\alpha$ đúng đối với khối tâm của một vật có gia tốc, nhưng không đúng đối với một điểm bất kì của vật?
:::
