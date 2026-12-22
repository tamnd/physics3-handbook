---
title: Mômen lực
source: content/M1-mechanics/08-rotation/04-torque.md
source_hash: "56e1a61a"
translator: agent:m1ch08
reviewed_by: ""
---

Đẩy một cánh cửa ở gần mép ngoài, cửa mở ra dễ dàng. Cũng lực đó mà đẩy ở gần bản lề thì cửa gần như không nhúc nhích. Còn nếu đẩy vào mép cửa theo hướng về phía bản lề thì cửa hoàn toàn không quay. Vậy chỉ biết độ lớn của lực thì chưa biết vật sẽ bắt đầu quay nhanh đến đâu. Bạn còn phải biết lực đặt ở đâu và hướng về phía nào. Đại lượng kết hợp cả ba điều này là mômen lực.

## Mômen của một lực

::: definition def:torque (Mômen lực)
Một lực $\mathbf{F}$ tác dụng tại một điểm có vị trí $\mathbf{r}$ tính từ một điểm O. **Mômen lực** của lực đó đối với O là
$$ \boldsymbol{\tau} = \mathbf{r}\times\mathbf{F} . $$ {#eq:torque}
Đơn vị của nó là [niutơn mét]{.idx}, N m.
:::

Độ lớn của tích có hướng là $\tau = rF\sin\phi$, trong đó $\phi$ là góc giữa $\mathbf{r}$ và $\mathbf{F}$. @fig:lever-arm cho thấy ba cách hiểu tích này. (a) Lấy tích của hai độ dài và sin của góc giữa chúng. (b) Vẽ giá của lực, đường thẳng đi qua điểm đặt theo phương $\mathbf{F}$. Khoảng cách từ O đến đường này là $r_\perp = r\sin\phi$. Khi đó $\tau = r_\perp F$. (c) Tách lực thành một phần dọc theo $\mathbf{r}$ và một phần $F_\perp = F\sin\phi$ vuông góc với nó. Phần dọc theo $\mathbf{r}$ kéo vào điểm tựa và không có mômen. Khi đó $\tau = rF_\perp$.

::: figure fig:lever-arm {fig=m1-08-lever-arm width=1.0}
Ba cách hiểu mômen của một lực đối với O. (a) $\tau = rF\sin\phi$. (b) $\tau = r_\perp F$, với cánh tay đòn $r_\perp$ từ O đến giá của lực. (c) $\tau = rF_\perp$, với phần của lực vuông góc với $\mathbf{r}$.
:::

Ta gọi khoảng cách $r_\perp$ từ O đến [giá của lực]{.idx} là **cánh tay đòn** của lực. Một lực không có mômen đối với O nếu giá của nó đi qua O. Nếu cho lực trượt dọc theo giá của nó, mômen vẫn giữ nguyên, vì cánh tay đòn không đổi.

Mômen lực là một vectơ. Theo quy tắc của tích có hướng, nó vuông góc với cả $\mathbf{r}$ và $\mathbf{F}$, như trong @fig:torque-cross-product. Khum các ngón tay phải theo chiều mà lực có xu hướng làm vật quay quanh O, thì ngón cái chỉ theo $\boldsymbol{\tau}$. Đây cũng chính là quy tắc bàn tay phải đã dùng cho $\boldsymbol{\omega}$ trong @fig:right-hand-rule.

::: figure fig:torque-cross-product {fig=m1-08-torque-cross-product width=0.65}
Lực $\mathbf{F}$ tác dụng tại P, ở vị trí $\mathbf{r}$ tính từ O. Mômen lực $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ vuông góc với mặt phẳng chứa $\mathbf{r}$ và $\mathbf{F}$.
:::

Đơn vị của mômen lực, niutơn mét, là tích của cùng những đơn vị tạo nên jun. Nhưng mômen lực không phải là năng lượng. Mômen lực là một vectơ, và chỉ phần lực vuông góc với $\mathbf{r}$ có tác dụng. Công là một số, và chỉ phần lực dọc theo độ dịch chuyển có tác dụng. Ta luôn viết đơn vị của mômen lực là N m, không bao giờ là J. @sec:work-in-rotation cho thấy mômen lực và công liên hệ với nhau như thế nào.

::: example ex:wrench (Cờ lê đặt nghiêng)
Bạn kéo đầu một cờ lê dài $r = \qty{0.25}{m}$ với lực $F = \qty{50}{N}$, hợp với tay cầm một góc $\phi = \qty{30}{°}$, như trong @fig:wrench-30. Tìm mômen lực đối với tâm của bulông. Lực vuông góc với tay cầm bằng bao nhiêu thì cho cùng mômen lực?

*Lời giải.* Điểm O là tâm của bulông, và $\mathbf{r}$ đi từ O đến đầu tay cầm.

Độ lớn của mômen lực là
$$ \tau = rF\sin\phi = \qty{0.25}{m} \times \qty{50}{N} \times \sin\qty{30}{°} = \qty{6.25}{N m} \approx \qty{6.3}{N m} . $$
Cánh tay đòn là $r\sin\phi = \qty{0.125}{m}$. Một lực vuông góc với tay cầm có cánh tay đòn $\qty{0.25}{m}$, nên nó chỉ cần $\qty{6.25}{N m}/\qty{0.25}{m} = \qty{25}{N}$.

*Kiểm tra.* Ở góc $\qty{30}{°}$, chỉ một nửa lực làm quay bulông. Phần còn lại kéo dọc theo tay cầm và ép cờ lê vào bulông.
:::

::: figure fig:wrench-30 {fig=m1-08-wrench-30 width=0.75}
Một cờ lê dài $\qty{0.25}{m}$ trên bulông O. Một lực $\qty{50}{N}$ kéo hợp với tay cầm một góc $\qty{30}{°}$. Cánh tay đòn là khoảng cách từ O đến giá của lực, vẽ bằng nét đứt.
:::

## Mômen lực đối với một trục cố định

Với một vật trên một trục cố định, chỉ phần mômen lực dọc theo trục mới làm vật quay được. Các phần khác có xu hướng làm nghiêng trục, và các ổ trục giữ không cho trục nghiêng. Cho trục là trục $z$, và lấy điểm O trên trục. Khi đó chỉ phần của lực trong mặt phẳng vuông góc với trục mới có mômen theo $z$, và trong mômen này chỉ có khoảng cách đến trục. Ta viết $\tau_z$, hoặc $\tau$ khi trục đã rõ. Dấu của nó theo dấu của $\theta$: một mômen lực có xu hướng làm vật quay ngược chiều kim đồng hồ là dương.

Hai loại lực không có mômen đối với trục. Loại thứ nhất là lực có giá đi qua trục, chẳng hạn lực của trục quay hay một lực dọc theo bán kính từ trục. Loại thứ hai là lực song song với trục. Chỉ phần của lực tiếp tuyến với đường tròn của điểm đặt, vuông góc với bán kính, mới làm vật quay.

## Định luật 2 Newton cho chuyển động quay

Mômen lực càng lớn, cửa quay nhanh lên càng mau, và bây giờ ta tìm xem mau đến mức nào. Để làm việc này ta không cần một định luật mới của tự nhiên, chỉ cần các định luật Newton cho các hạt của vật.

::: derivation der:tau-i-alpha (Định luật quay quanh một trục cố định)
Một vật rắn quay quanh trục cố định $z$ với gia tốc góc $\alpha$. Chia nó thành các hạt khối lượng $m_i$ ở khoảng cách $r_i$ đến trục, như trong @fig:torque-derivation-particles. Hạt $i$ chuyển động trên một đường tròn, và @eq:v-omega-r cho gia tốc của nó dọc theo đường tròn: $a_{\parallel,i} = r_i\alpha$. Theo định luật 2, hợp lực lên hạt dọc theo đường tròn là
$$ F_{\parallel,i} = m_i r_i\alpha . $$
Nhân với $r_i$. Vế trái, $r_iF_{\parallel,i}$, là mômen theo $z$ của tất cả các lực lên hạt $i$, vì các phần khác của lực không có mômen theo $z$. Vậy $\tau_{z,i} = m_i r_i^2\alpha$. Cộng trên mọi hạt:
$$ \sum_i \tau_{z,i} = \Big(\sum_i m_i r_i^2\Big)\alpha = I\alpha . $$
Vế trái chứa mômen của các ngoại lực và của các nội lực. Theo định luật 3, hai hạt $i$ và $j$ đẩy hoặc kéo nhau bằng hai lực bằng nhau và ngược chiều. Ta giả thiết rằng các lực này tác dụng dọc theo đường nối hai hạt. Khi đó hai lực có cùng giá, cùng cánh tay đòn và ngược chiều, nên mômen của chúng triệt tiêu nhau. Chỉ còn lại các mômen ngoại lực.
:::

Vậy với một vật rắn trên một trục cố định,
$$ \tau_{\text{ext},z} = I\alpha . $$ {#eq:tau-i-alpha}
@eq:tau-i-alpha có [dạng của định luật 2]{.idx key="định luật 2 Newton!cho chuyển động quay"}. Tổng mômen ngoại lực thay cho hợp lực, mômen quán tính thay cho khối lượng, và gia tốc góc thay cho gia tốc. Muốn vận tốc góc của một vật có mômen quán tính lớn thay đổi nhanh, ta cần một mômen lực lớn.

::: figure fig:torque-derivation-particles {fig=m1-08-torque-derivation-particles width=0.65}
Hai hạt $i$ và $j$ của một vật trên trục O kéo nhau bằng hai lực bằng nhau và ngược chiều dọc theo đường nối chúng.
:::

Giả thiết về nội lực đúng với các lực tiếp xúc trong chất rắn và với lực hấp dẫn. Chương 9 nêu lại giả thiết này cho mômen động lượng của một hệ. Các lực của trục quay không có mômen, nhưng chúng giữ trục tại chỗ và giữ khối tâm trên quỹ đạo của nó.

**Mômen của trọng lượng.** Lực hấp dẫn tác dụng lên mỗi hạt của vật. Trong một trường đều $\mathbf{g}$, tổng mômen của trọng lượng các hạt đối với O là
$$ \sum_i \mathbf{r}_i\times m_i\mathbf{g} = \Big(\sum_i m_i\mathbf{r}_i\Big)\times\mathbf{g} = \mathbf{R}_\mathrm{cm}\times M\mathbf{g} , $$
với @def:centre-of-mass. Vậy [trọng lượng của một vật có cùng mômen]{.idx key="trọng lượng!mômen của"} như một lực $M\mathbf{g}$ đặt tại khối tâm. Nếu trục quay đi qua khối tâm, trọng lượng không có mômen, và vật đứng yên được ở mọi vị trí. Một bánh xe lần nào dừng lại cũng có cùng một điểm ở dưới cùng là bánh xe mất cân bằng: khối tâm của nó không nằm trên trục.

## Hai ví dụ

::: example ex:door (Đẩy cửa ở đâu)
Một cánh cửa khối lượng $M = \qty{20}{kg}$ và rộng $w = \qty{0.80}{m}$ quay trên bản lề. Bạn đẩy vuông góc với cửa bằng lực $F = \qty{10}{N}$, lần đầu ở $\qty{0.75}{m}$ tính từ bản lề và sau đó ở $\qty{0.20}{m}$. Tìm gia tốc góc trong mỗi trường hợp. Bỏ qua ma sát của bản lề.

*Lời giải.* Cánh cửa là một tấm đồng chất rộng $w$ quay quanh một cạnh. Mỗi dải thẳng đứng của cửa ở cùng khoảng cách đến bản lề như mẩu tương ứng của một thanh dài $w$. Vậy mômen quán tính của cửa giống như của một thanh đối với đầu của nó, từ @ex:rod-end: $I = \tfrac13Mw^2$. Chiều cao của cửa không có mặt trong kết quả.

Mômen quán tính là $I = \tfrac13 \times \qty{20}{kg} \times (\qty{0.80}{m})^2 = \qty{4.27}{kg m^2}$. Trọng lượng và các lực của bản lề không có mômen đối với trục thẳng đứng. Ở $\qty{0.75}{m}$, $\tau = \qty{0.75}{m} \times \qty{10}{N} = \qty{7.5}{N m}$, và
$$ \alpha = \frac{\tau}{I} = \frac{\qty{7.5}{N m}}{\qty{4.27}{kg m^2}} = \qty{1.76}{rad/s^2} . $$
Ở $\qty{0.20}{m}$, $\tau = \qty{0.20}{m} \times \qty{10}{N} = \qty{2.0}{N m}$, và $\alpha = \tau/I = \qty{0.47}{rad/s^2}$.

*Kiểm tra.* Cùng một cú đẩy cho gia tốc góc lớn gần gấp bốn lần ở mép cửa, bằng tỉ số $0{,}75/0{,}20$ của các cánh tay đòn. @fig:door-push cho thấy mômen lực tăng dọc theo cửa như thế nào và giảm như thế nào khi cú đẩy không vuông góc.
:::

::: figure fig:door-push {fig=m1-08-door-push width=0.95}
(a) Một cánh cửa nhìn từ trên xuống, với cùng một cú đẩy ở $\qty{0.75}{m}$ và ở $\qty{0.20}{m}$ tính từ bản lề O. (b) Mômen của một cú đẩy $\qty{10}{N}$ theo khoảng cách đến bản lề, ở ba góc với cửa. Ở mép cửa, nó là $\qty{8.0}{N m}$ ở $\qty{90}{°}$, $\qty{6.9}{N m}$ ở $\qty{60}{°}$ và $\qty{4.0}{N m}$ ở $\qty{30}{°}$.
:::

::: example ex:atwood-heavy-pulley (Máy Atwood với ròng rọc nặng)
Một sợi dây nhẹ [vắt qua một ròng rọc]{.idx key="máy Atwood!với ròng rọc nặng"} là một đĩa đồng chất khối lượng $M = \qty{0.50}{kg}$ trên một trục cố định không ma sát. Một vật $m_1 = \qty{1.0}{kg}$ treo bên trái và một vật $m_2 = \qty{1.2}{kg}$ treo bên phải, như trong @fig:atwood-heavy-pulley. Dây không trượt trên ròng rọc. Tìm gia tốc của các vật và lực căng trong hai đoạn dây.

*Lời giải.* Ròng rọc quay, nên lực căng ở hai bên của nó không bằng nhau: hiệu của chúng cho mômen lực làm ròng rọc quay nhanh dần. Ta viết định luật 2 cho mỗi vật và @eq:tau-i-alpha cho ròng rọc. Dây không trượt, nên một điểm trên vành chuyển động cùng dây: $a = \alpha R$, theo @eq:v-omega-r.

Lấy chiều chuyển động là chiều dương: $m_2$ đi xuống, $m_1$ đi lên, và ròng rọc quay theo chiều kim đồng hồ. Các giản đồ lực của @fig:atwood-heavy-pulley (b) cho
$$ F_{T1} - m_1g = m_1a , \qquad m_2g - F_{T2} = m_2a , \qquad (F_{T2} - F_{T1})R = \tfrac12MR^2\,\frac{a}{R} . $$
Phương trình cuối cho $F_{T2} - F_{T1} = \tfrac12Ma$. Cộng ba phương trình. Các lực căng triệt tiêu, và
$$ a = \frac{(m_2 - m_1)g}{m_1 + m_2 + \tfrac12M} = \frac{\qty{0.20}{kg} \times \const{g}}{\qty{2.45}{kg}} = \qty{0.80}{m/s^2} . $$
Khi đó $F_{T1} = m_1(\const{g} + a) = \qty{10.6}{N}$ và $F_{T2} = m_2(\const{g} - a) = \qty{10.8}{N}$.

*Kiểm tra.* Bán kính của ròng rọc không có mặt trong kết quả: một ròng rọc cỡ bất kì với $I = \tfrac12MR^2$ tác dụng như một khối lượng thêm $\tfrac12M$ cần được kéo theo. Với ròng rọc nhẹ, $a_0 = \qty{0.20}{kg} \times \const{g}/\qty{2.2}{kg} = \qty{0.89}{m/s^2}$, nên ròng rọc nặng làm các vật chậm đi khoảng 10 phần trăm. Hiệu các lực căng, $\tfrac12Ma = \qty{0.20}{N}$, nhỏ nhưng không bằng không.
:::

::: figure fig:atwood-heavy-pulley {fig=m1-08-atwood-heavy-pulley width=0.9}
(a) Một máy Atwood với ròng rọc nặng: $m_1 = \qty{1.0}{kg}$, $m_2 = \qty{1.2}{kg}$ và một đĩa $\qty{0.50}{kg}$. (b) Các giản đồ lực. Trục giữ ròng rọc ở trên.
:::

::: check chk:torque
1. Một lực $\qty{20}{N}$ tác dụng ở $\qty{0.50}{m}$ tính từ một trục, vuông góc với bán kính. Tìm mômen lực. Mômen lực bằng bao nhiêu nếu lực hướng thẳng vào trục?
2. Lực $\mathbf{F} = (0, 3, 0)\,\mathrm{N}$ tác dụng tại $\mathbf{r} = (2, 0, 0)\,\mathrm{m}$. Tìm $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$.
3. Một bánh xe với $I = \qty{0.40}{kg m^2}$ chịu tổng mômen lực $\qty{2.0}{N m}$. Gia tốc góc của nó bằng bao nhiêu? Mất bao lâu để nó đạt $\qty{50}{rad/s}$ từ trạng thái nghỉ?
4. Một thanh được treo ở một đầu và giữ nằm ngang. Khi tính mômen đối với điểm treo, trọng lượng của thanh đặt ở đâu?
5. Trong @ex:atwood-heavy-pulley, vì sao hai lực căng không bằng nhau, trong khi chúng bằng nhau với ròng rọc nhẹ?
:::
