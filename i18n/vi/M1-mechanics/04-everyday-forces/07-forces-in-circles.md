---
title: Lực trong chuyển động tròn
source: content/M1-mechanics/04-everyday-forces/07-forces-in-circles.md
source_hash: "37f4f4e1"
translator: agent:m1ch04
reviewed_by: ""
---

Buộc một quả bóng mềm vào sợi dây rồi quay nó đều theo một vòng tròn. Tay bạn phải kéo dây liên tục, dù quả bóng không nhanh lên cũng không chậm lại. Quả bóng không ở trạng thái cân bằng. Vận tốc của nó đổi hướng liên tục, nên nó có gia tốc, và định luật 2 Newton nói rằng phải có hợp lực gây ra gia tốc đó. Mục này tìm xem lực nào trong chương đóng vai trò hợp lực ấy. Với quả bóng, đó là lực căng của dây. Với ô tô trên đường phẳng, đó là lực ma sát; trên đường nghiêng, có thêm một phần của phản lực pháp tuyến. Ở đỉnh vòng nhào lộn, trọng lượng cũng góp phần.

## Hợp lực hướng vào tâm

Trong @sec:circular-motion bạn đã tìm gia tốc của một vật chuyển động với tốc độ $v$ trên đường tròn bán kính $r$. Gia tốc này hướng vào tâm đường tròn và có độ lớn $a = v^2/r$. Khi đó định luật 2 Newton cho độ lớn của hợp lực tác dụng lên vật:
$$ F_\text{net} = \frac{mv^2}{r}, \qquad \text{toward the centre}. $$ {#eq:centripetal-force}
Hợp lực giữ một vật trên đường tròn là **lực hướng tâm**. Cái tên này nói lực hướng về đâu, không nói lực đó là gì. Nó không phải một loại lực mới, và không bao giờ được vẽ thêm thành một mũi tên riêng trên giản đồ lực. Bạn vẽ các lực thật (trọng lượng, phản lực pháp tuyến, lực ma sát, lực căng), rồi hỏi lực nào, hay thành phần nào của chúng, hướng vào tâm. Tổng của chúng phải bằng $mv^2/r$.

Với một vật chuyển động trên đường tròn nằm ngang, phương pháp vẫn là phương pháp của Chương 3, với một trục hướng vào tâm, dọc theo gia tốc, và một trục hướng lên. Theo trục hướng vào tâm, tổng các thành phần bằng $mv^2/r$. Theo trục thẳng đứng, tổng các thành phần bằng không, vì vật không đi lên hay đi xuống.

Trong hệ quy chiếu gắn với mặt đất, không có lực nào đẩy vật ra ngoài. Một hành khách trong ô tô rẽ trái cảm thấy bị đẩy sang phải, nhưng không có vật nào đẩy anh ta. Cơ thể anh ta có xu hướng đi thẳng, và chiếc xe rẽ bên dưới anh ta. Phần quan niệm sai ở cuối chương sẽ quay lại "lực li tâm" này.

## Ô tô trên khúc cua phẳng

Một ô tô chạy quanh một khúc cua phẳng bán kính $r$ với tốc độ không đổi $v$. @fig:flat-curve vẽ các lực. Trọng lượng và phản lực pháp tuyến có phương thẳng đứng, nên chúng không thể hướng vào tâm. Lực nằm ngang duy nhất là lực ma sát của mặt đường lên lốp xe. Vậy ở đây lực ma sát là lực hướng tâm: $F_f = mv^2/r$.

::: figure fig:flat-curve {fig=m1-04-flat-curve width=1.0}
(a) Một ô tô trên khúc cua phẳng, nhìn từ trên xuống. Vận tốc $\mathbf{v}$ dọc theo mặt đường, và lực ma sát $\mathbf{F}_{f,s}$ của mặt đường hướng vào tâm khúc cua. (b) Giản đồ lực trong mặt phẳng thẳng đứng đi qua tâm: trọng lượng, phản lực pháp tuyến, và lực ma sát hướng vào tâm.
:::

Lực ma sát ở đây là ma sát nghỉ. Một lốp xe đang lăn không trượt trên mặt đường, cả sang ngang lẫn về phía trước, nên [chỗ tiếp xúc của lốp]{.idx} đứng yên trên mặt đường trong lúc nó chạm đường. Lực ma sát nghỉ có thể lớn đến $\mu_s F_N = \mu_s mg$. Xe giữ được khúc cua khi $mv^2/r \le \mu_s mg$, và điều này cho tốc độ lớn nhất
$$ v_\text{max} = \sqrt{\mu_s g r}. $$ {#eq:flat-curve-vmax}
Khối lượng triệt tiêu: một xe tải và một xe con có cùng tốc độ lớn nhất trên cùng một khúc cua, nếu lốp của chúng có cùng $\mu_s$. Với khúc cua bán kính 100 m trên mặt đường khô có $\mu_s = 0{,}8$, ta có $v_\text{max} = \sqrt{0{,}8 \times \const{g} \times \qty{100}{m}} = \qty{28}{m/s}$, khoảng 100 km/h. Trên mặt băng, $\mu_s$ giảm xuống khoảng 0,1, và $v_\text{max}$ giảm $\sqrt{8} \approx 2{,}8$ lần. Một xe chạy nhanh hơn $v_\text{max}$ sẽ trượt, và lực ma sát trượt, nhỏ hơn, không thể đưa nó trở lại khúc cua.

## Khúc cua nghiêng

Mặt đường có thể làm phản lực pháp tuyến nghiêng vào tâm. Trên một [khúc cua nghiêng]{.idx}, mặt đường nghiêng về phía tâm một góc $\theta$, như trên @fig:banked-curve. Phản lực pháp tuyến vuông góc với mặt đường, nên nó nghiêng về phía tâm, và thành phần nằm ngang $F_N\sin\theta$ của nó hướng vào tâm.

::: figure fig:banked-curve {fig=m1-04-banked-curve width=1.0 interactive=banked-curve}
Một ô tô trên khúc cua nghiêng góc $\theta = 10°$, bán kính 200 m, nhìn từ phía sau, tâm khúc cua ở bên trái. Giản đồ lực ở ba tốc độ. (a) Dưới tốc độ thiết kế, lực ma sát hướng lên dọc mặt nghiêng. (b) Ở tốc độ thiết kế 18,6 m/s, không cần lực ma sát. (c) Trên tốc độ thiết kế, lực ma sát hướng xuống dọc mặt nghiêng. Trong hình động, bạn chọn tốc độ và góc nghiêng, và lực ma sát thay đổi cả độ lớn lẫn chiều.
:::

Trước hết xét mặt đường không có ma sát. Các lực là trọng lượng và phản lực pháp tuyến. Theo phương thẳng đứng, $F_N\cos\theta = mg$. Theo phương hướng vào tâm, $F_N\sin\theta = mv^2/r$. Chia phương trình thứ hai cho phương trình thứ nhất:
$$ \tan\theta = \frac{v^2}{gr}. $$ {#eq:banked-curve}
Ở đúng tốc độ này, [tốc độ thiết kế]{.idx} $v_d = \sqrt{gr\tan\theta}$, một ô tô có thể đi qua khúc cua ngay cả trên mặt băng. Các kĩ sư chọn góc nghiêng sao cho dòng xe trên đường cần ít lực ma sát.

Ở tốc độ khác, lực ma sát bù phần chênh lệch. Dưới tốc độ thiết kế, riêng phản lực pháp tuyến cho lực hướng vào tâm quá lớn, và xe có xu hướng trượt xuống dọc mặt nghiêng. Khi đó lực ma sát nghỉ hướng lên dọc mặt nghiêng. Trên tốc độ thiết kế, phản lực pháp tuyến cho lực quá nhỏ, và lực ma sát hướng xuống dọc mặt nghiêng, về phía tâm. Gọi $F_f$ là lực ma sát hướng xuống dọc mặt nghiêng. Khi đó hai phương trình là $F_N\sin\theta + F_f\cos\theta = mv^2/r$ theo phương hướng vào tâm và $F_N\cos\theta - F_f\sin\theta = mg$ theo phương thẳng đứng. Nghiệm của chúng là
$$ F_N = m\left(g\cos\theta + \frac{v^2}{r}\sin\theta\right), \qquad F_f = m\left(\frac{v^2}{r}\cos\theta - g\sin\theta\right). $$ {#eq:banked-friction}
Một giá trị $F_f$ âm nghĩa là lực ma sát hướng lên dọc mặt nghiêng. Xe ở lại trên khúc cua khi $|F_f| \le \mu_s F_N$, nên một mặt đường có ma sát cho một khoảng tốc độ an toàn quanh $v_d$.

::: example ex:banked-curve (Tốc độ thiết kế của khúc cua nghiêng)
Một khúc cua trên đường có bán kính $r = \qty{200}{m}$ và nghiêng 10°. Tìm tốc độ thiết kế. Sau đó tìm lực ma sát tác dụng lên một ô tô 1200 kg ở tốc độ 10 m/s và 25 m/s, và giá trị $\mu_s$ nhỏ nhất mà mỗi tốc độ cần.

@fig:banked-curve cho các giản đồ lực. @eq:banked-curve cho tốc độ thiết kế:
$$ v_d = \sqrt{gr\tan\theta} = \sqrt{\const{g} \times \qty{200}{m} \times 0.1763} = \qty{18.6}{m/s}, $$
khoảng 67 km/h.

Ở $v = \qty{10}{m/s}$, $v^2/r = \qty{0.50}{m/s^2}$. @eq:banked-friction cho $F_f = \qty{1200}{kg} \times (\qty{0.50}{m/s^2} \times 0{,}9848 - \const{g} \times 0{,}1736) = \qty{-1450}{N}$, nên lực ma sát 1450 N hướng lên dọc mặt nghiêng. Phản lực pháp tuyến là $F_N = \qty{11700}{N}$, và xe cần $\mu_s \ge 1450/11\,700 = 0{,}12$.

Ở $v = \qty{25}{m/s}$, $v^2/r = \qty{3.125}{m/s^2}$, và $F_f = \qty{1200}{kg} \times (\qty{3.125}{m/s^2} \times 0{,}9848 - \const{g} \times 0{,}1736) = \qty{+1650}{N}$, hướng xuống dọc mặt nghiêng. Lúc này $F_N = \qty{12200}{N}$, và xe cần $\mu_s \ge 0{,}13$.

Kiểm tra: tại $v = v_d$, $F_f = m(g\tan\theta\cos\theta - g\sin\theta) = 0$, đúng như phải thế. Mặt đường khô có hệ số khoảng 0,7, nên cả ba tốc độ đều an toàn ở đó. Trên mặt băng, hệ số có thể nhỏ tới 0,10. Khi đó xe chỉ an toàn trong khoảng từ 44 km/h đến 85 km/h. Xe chậm hơn trượt xuống dọc mặt nghiêng, còn xe nhanh hơn trượt lên và văng khỏi khúc cua.
:::

## Con lắc nón

Buộc một quả bóng nhỏ vào một sợi dây dài $L$, rồi quay nó trên một đường tròn nằm ngang, sao cho sợi dây quét thành một mặt nón, lệch góc $\alpha$ so với phương thẳng đứng. @fig:conical-pendulum vẽ [con lắc nón]{.idx} này. Hai lực tác dụng lên quả bóng: trọng lượng và lực căng của sợi dây. Lực căng là lực duy nhất có thành phần nằm ngang, $F_T\sin\alpha$, và thành phần này hướng vào tâm đường tròn, có bán kính $r = L\sin\alpha$.

::: figure fig:conical-pendulum {fig=m1-04-conical-pendulum width=1.0}
(a) Một con lắc nón: quả bóng treo trên sợi dây dài $L$ chuyển động trên đường tròn nằm ngang bán kính $r = L\sin\alpha$. (b) Giản đồ lực của quả bóng: trọng lượng và lực căng. Thành phần nằm ngang $F_T\sin\alpha$ của lực căng hướng vào tâm, còn thành phần thẳng đứng $F_T\cos\alpha$ giữ trọng lượng.
:::

Theo phương thẳng đứng, $F_T\cos\alpha = mg$. Theo phương hướng vào tâm, $F_T\sin\alpha = mv^2/r$. Giống như với khúc cua nghiêng, tỉ số của chúng cho $\tan\alpha = v^2/(gr)$. Với $v = 2\pi r/T$ và $r = L\sin\alpha$, chu kì của một vòng quay là
$$ T = 2\pi\sqrt{\frac{L\cos\alpha}{g}}. $$ {#eq:conical-pendulum}
Chu kì không phụ thuộc vào khối lượng. Với $L = \qty{1.0}{m}$ và $\alpha = 30°$, ta có $T = \qty{1.87}{s}$, và lực căng là $mg/\cos 30° = 1{,}15\,mg$. Quay nhanh hơn thì góc lớn hơn và chu kì ngắn hơn. Sợi dây không bao giờ nằm ngang được: thành phần thẳng đứng của lực căng phải giữ trọng lượng, nên $\cos\alpha$ không thể bằng không.

## Đỉnh của vòng nhào lộn

Một toa tàu lượn đi quanh một [vòng nhào lộn thẳng đứng]{.idx} bán kính $r$, ở mặt trong của đường ray. Ở đỉnh vòng, như trên @fig:loop-top, toa bị lộn ngược và tâm vòng ở bên dưới nó. Cả trọng lượng và phản lực pháp tuyến của đường ray đều hướng xuống, về phía tâm:
$$ F_N + mg = \frac{mv^2}{r}. $$ {#eq:loop-top}
Đường ray chỉ có thể đẩy, nên $F_N \ge 0$. Toa bám đường ray khi $mv^2/r \ge mg$, tức là $v \ge \sqrt{gr}$. Ở tốc độ nhỏ nhất này, đường ray không tác dụng lực nào, và riêng trọng lượng là lực hướng tâm. Một toa chậm hơn sẽ rời đường ray và rơi vào phía trong.

::: figure fig:loop-top {fig=m1-04-loop-top width=1.0}
(a) Một toa tàu lượn ở mặt trong của một vòng nhào lộn thẳng đứng bán kính $r$, tại đỉnh vòng. (b) Giản đồ lực của toa ở đó: trọng lượng và phản lực pháp tuyến của đường ray đều hướng xuống, về phía tâm vòng.
:::

Với vòng nhào lộn bán kính 5,0 m, tốc độ nhỏ nhất ở đỉnh là $\sqrt{\const{g} \times \qty{5.0}{m}} = \qty{7.0}{m/s}$. Ở 10 m/s, @eq:loop-top cho $F_N = m(v^2/r - g) = 1{,}04\,mg$. Ghế đẩy người ngồi xuống với một lực cỡ trọng lượng của chính người đó, nên khi lộn ngược người đó thấy mình nặng như lúc đứng yên. Chương 6 tìm tốc độ ở đỉnh vòng từ năng lượng.

::: check chk:forces-in-circles
1. Một ô tô đi quanh một khúc cua phẳng với tốc độ không đổi. Lực nào hướng vào tâm khúc cua, và đó là ma sát nghỉ hay ma sát trượt?
2. Ô tô tăng gấp đôi tốc độ trên cùng khúc cua. Lực hướng vào tâm thay đổi bao nhiêu lần?
3. Bạn quay một xô nước trên một đường tròn thẳng đứng bán kính 0,90 m. Tốc độ nhỏ nhất ở đỉnh là bao nhiêu để nước không đổ khỏi xô?
4. Hai con lắc nón có cùng chiều dài dây và cùng góc lệch, nhưng một quả bóng có khối lượng gấp đôi quả kia. So sánh chu kì và lực căng của chúng.
:::
