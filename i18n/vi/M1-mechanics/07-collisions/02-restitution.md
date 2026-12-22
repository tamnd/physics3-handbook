---
title: Hệ số phục hồi
source: content/M1-mechanics/07-collisions/02-restitution.md
source_hash: "cd519ffb"
translator: agent:m1ch07
reviewed_by: ""
---

Bạn thả một quả bóng quần vợt xuống nền đá. Quả bóng không dính vào nền, nhưng cũng không nảy lên đến tận tay bạn. Phần lớn các va chạm đều như vậy: chúng nằm giữa hai giới hạn của @sec:collisions-in-1d. Để mô tả một va chạm như vậy, ta cần thêm một con số nữa, và @eq:relative-velocity-reverses gợi ý đó là con số nào. Trong va chạm đàn hồi, các vật rời xa nhau cũng nhanh như khi chúng lại gần nhau. Trong va chạm mềm, chúng hoàn toàn không rời xa nhau. Ở giữa hai trường hợp đó, chúng rời xa nhau chậm hơn khi lại gần nhau.

## Định nghĩa

::: definition def:coefficient-of-restitution (Hệ số phục hồi)
Hai vật va chạm trên một đường thẳng. **Hệ số phục hồi** $e$ của va chạm là tỉ số giữa tốc độ tương đối của chúng sau va chạm và tốc độ tương đối của chúng trước va chạm:
$$ e = -\frac{v_{2\mathrm{f}} - v_{1\mathrm{f}}}{v_{2\mathrm{i}} - v_{1\mathrm{i}}} . $$ {#eq:restitution}
Đó là một số không có thứ nguyên, với $0 \le e \le 1$ trong một va chạm không có năng lượng tích trữ. Một va chạm đàn hồi có $e = 1$, và một va chạm mềm có $e = 0$.
:::

Dấu trừ làm cho $e$ dương: trước va chạm các vật lại gần nhau, còn sau va chạm chúng rời xa nhau, nên vận tốc tương đối đổi dấu. @fig:restitution-definition minh họa định nghĩa này. Giá trị của $e$ do cả hai vật cùng quyết định, chứ không do riêng một vật. Một quả [bóng quần vợt]{.idx} có một giá trị $e$ trên nền bê tông và một giá trị khác trên sân cỏ.

::: figure fig:restitution-definition {fig=m1-07-restitution-definition width=1}
Hệ số phục hồi. Hình trên: trước va chạm, vật 1 chuyển động về phía vật 2, và khoảng cách giữa chúng thu hẹp với tốc độ $|v_{2\mathrm{i}} - v_{1\mathrm{i}}|$. Hình dưới: sau va chạm, khoảng cách giãn ra với tốc độ $|v_{2\mathrm{f}} - v_{1\mathrm{f}}|$. Tỉ số của hai tốc độ này là $e$.
:::

Định luật bảo toàn động lượng @eq:momentum-1d và @eq:restitution là hai phương trình bậc nhất đối với hai vận tốc cuối. Nghiệm của chúng là
$$ v_{1\mathrm{f}} = \frac{m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}} - e\,m_2 (v_{1\mathrm{i}} - v_{2\mathrm{i}})}{m_1 + m_2} , \qquad v_{2\mathrm{f}} = \frac{m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}} + e\,m_1 (v_{1\mathrm{i}} - v_{2\mathrm{i}})}{m_1 + m_2} . $$ {#eq:collision-e}
Với $e = 1$, đây là các vận tốc của @eq:elastic-1d, và với $e = 0$, cả hai đều bằng vận tốc của @eq:sticky. Thay vào đó các xe của @fig:collision-1d-cases, mỗi xe \qty{1.0}{kg}, với xe A chạy với tốc độ \qty{2.0}{m/s} và xe B đứng yên, và $e = 0{,}5$. Khi đó $v_{1\mathrm{f}} = (2{,}0 - 0{,}5 \times 2{,}0)/2\,\mathrm{m/s} = \qty{0.5}{m/s}$ và $v_{2\mathrm{f}} = (2{,}0 + 0{,}5 \times 2{,}0)/2\,\mathrm{m/s} = \qty{1.5}{m/s}$. Động năng giảm từ \qty{2.0}{J} xuống $0{,}125 + 1{,}125 = \qty{1.25}{J}$. @fig:collision-e-family cho thấy các vận tốc cuối với mọi giá trị của $e$.

::: figure fig:collision-e-family {fig=m1-07-collision-e-family width=1 interactive=collision-e-family}
Vận tốc sau va chạm của hai xe trong @fig:collision-1d-cases, theo hệ số phục hồi $e$. Trước va chạm, xe A chạy với tốc độ \qty{2.0}{m/s} và xe B đứng yên. Ở $e = 0$, cả hai xe chuyển động với tốc độ \qty{1.0}{m/s}. Khi $e$ tăng, xe A chậm lại và xe B nhanh lên, cho đến khi ở $e = 1$ chúng đã trao đổi vận tốc cho nhau. Hai đường luôn cách đều giá trị \qty{1.0}{m/s}, vận tốc của khối tâm.
:::

## Quả bóng trên sàn

Khi một quả bóng đập xuống sàn, vật 2 là Trái Đất. Khối lượng của Trái Đất lớn đến mức vận tốc của nó vẫn bằng không, và @eq:restitution trở thành $v_\mathrm{f} = -e\,v_\mathrm{i}$. Quả bóng rời sàn với tốc độ bằng $e$ lần tốc độ lúc nó chạm sàn. Nó giữ lại phần $e^2$ động năng của mình, còn phần còn lại chuyển thành nội năng của quả bóng và sàn, và thành âm thanh.

Một quả bóng rơi từ trạng thái nghỉ qua độ cao $h_0$ chạm sàn với tốc độ $\sqrt{2gh_0}$ (@ex:fall-speed). Nó rời sàn với tốc độ $e\sqrt{2gh_0}$ và lên tới độ cao $h_1$ với $2gh_1 = e^2 \cdot 2gh_0$. Vậy
$$ h_1 = e^2 h_0 , \qquad e = \sqrt{\frac{h_1}{h_0}} . $$ {#eq:e-from-heights}
Đây là cách dễ nhất để đo $e$: thả quả bóng và đo xem nó nảy lên cao bao nhiêu. @fig:bounce-heights cho thấy đường đi của một quả bóng nảy nhiều lần. Mỗi độ cao bằng $e^2$ lần độ cao trước đó.

::: figure fig:bounce-heights {fig=m1-07-bounce-heights width=1}
Độ cao của một quả bóng theo thời gian, khi thả từ \qty{1.00}{m} với $e = 0{,}80$ và không có lực cản của không khí. Mỗi cung là một parabol. Mỗi độ cao nảy bằng $0{,}64$ lần độ cao trước đó, và mỗi khoảng thời gian giữa hai lần nảy bằng $0{,}80$ lần khoảng thời gian trước đó. Quả bóng dừng hẳn ở $T = \qty{4.06}{s}$, sau vô số lần nảy.
:::

::: example ex:tennis-ball-e (Phép thử độ nảy của bóng quần vợt)
Luật quần vợt quy định độ nảy của quả bóng [@itf2024]. Một quả bóng được thả từ độ cao \qty{254}{cm} xuống một nền cứng và phẳng, chẳng hạn bê tông, ở \qty{20}{°C}. Nó phải nảy lên tới độ cao lớn hơn \qty{134.62}{cm} và nhỏ hơn \qty{147.32}{cm}. Các độ cao này là độ cao của đáy quả bóng. Luật cho phép những giá trị nào của $e$?

*Ước lượng.* Quả bóng nảy lên cao hơn một nửa độ cao ban đầu một chút, nên $e^2 \approx 0{,}56$ và $e \approx 0{,}75$.

*Lời giải.* Theo @eq:e-from-heights, các giới hạn là
$$ e_\text{min} = \sqrt{\frac{134.62}{254}} = 0.728 , \qquad e_\text{max} = \sqrt{\frac{147.32}{254}} = 0.762 . $$
@fig:tennis-ball-test minh họa phép thử.

*Kiểm tra.* Không khí làm quả bóng chậm lại khi nó rơi và khi nó bay lên, nên $e$ thực lớn hơn $\sqrt{h_1/h_0}$ một chút. Một quả bóng quần vợt có tốc độ giới hạn khoảng \qty{22}{m/s}. Giả sử lực cản tăng theo bình phương của tốc độ. Khi đó quả bóng chạm sàn với tốc độ \qty{6.88}{m/s} thay vì \qty{7.06}{m/s}. Để lên tới cùng độ cao, nó phải rời sàn nhanh hơn khoảng 1,5 phần trăm so với khi không có không khí. Vậy khoảng thực của $e$ vào cỡ 0,76 đến 0,79, cao hơn khoảng 4 phần trăm so với các giá trị khi không có không khí. Luật của ITF tránh câu hỏi này: luật quy định các độ cao, chứ không quy định $e$.
:::

::: figure fig:tennis-ball-test {fig=m1-07-tennis-ball-test width=1}
Phép thử độ nảy của bóng quần vợt [@itf2024]. Quả bóng được thả từ \qty{254}{cm} xuống nền bê tông. Dải tô màu từ \qty{134.62}{cm} đến \qty{147.32}{cm} là khoảng độ cao nảy mà luật cho phép. Theo @eq:e-from-heights, đây là khoảng $0{,}728 \le e \le 0{,}762$, nếu ta bỏ qua không khí.
:::

## Nhịp của các lần nảy

Các khoảng thời gian giữa các lần nảy cho $e$ chính xác hơn các độ cao. Một quả bóng rời sàn với tốc độ $v$ quay lại sau thời gian bay $2v/g$. Quy luật trong @fig:opening-bounce-sound là do đó mà có.

::: derivation der:bounce-times (Các khoảng thời gian giữa các lần nảy)
Một quả bóng rơi từ trạng thái nghỉ qua độ cao $h_0$. Nó chạm sàn lần đầu tiên ở thời điểm $t_0 = \sqrt{2h_0/g}$, với tốc độ $v_0 = g t_0$. Ở mỗi lần nảy, tốc độ của nó được nhân với $e$. Vậy sau lần nảy thứ $n$, với $n = 1, 2, 3, \dots$, nó rời sàn với tốc độ $e^n v_0$. Nó bay trong thời gian
$$ \tau_n = \frac{2e^n v_0}{g} = 2e^n t_0 $$ {#eq:bounce-intervals}
rồi lại chạm sàn. Mỗi khoảng thời gian giữa hai lần nảy bằng $e$ lần khoảng thời gian trước đó.
:::

Các khoảng thời gian tạo thành một [cấp số nhân]{.idx}, và logarit của chúng nằm trên một đường thẳng theo $n$, với hệ số góc $\ln e$. @fig:restitution-geometric cho thấy điều này. Bạn có thể tìm $e$ từ hai khoảng thời gian liền kề bất kì. Một chiếc điện thoại có thể ghi thời điểm của một tiếng gõ với độ chính xác khoảng \qty{1}{ms}. Các khoảng thời gian giữa các tiếng gõ dài vài phần mười giây, nên mỗi tỉ số có độ bất định khoảng 0,5 phần trăm. Không khí làm mỗi thời gian bay thay đổi một lượng nhỏ. Trong tỉ số của hai khoảng thời gian liền kề, các lượng này triệt tiêu bớt nhau, nên đo thời gian cho $e$ tốt hơn đo độ cao. Bài thực hành tại nhà của chương này dùng phương pháp này.

::: figure fig:restitution-geometric {fig=m1-07-restitution-geometric width=1}
Các khoảng thời gian $\tau_n$ giữa các lần nảy trong @fig:bounce-heights theo số thứ tự $n$ của lần nảy, trên thang logarit. Các điểm nằm trên một đường thẳng với hệ số góc $\ln e$ cho mỗi lần nảy. Một quả bóng có $e$ nhỏ hơn cho một đường dốc hơn; đường ứng với $e = 0{,}60$ được vẽ để so sánh.
:::

Trong mô hình này không có lần nảy nào là cuối cùng, vậy mà quả bóng vẫn dừng hẳn sau một thời gian hữu hạn. Để thấy vì sao, hãy cộng các khoảng thời gian lại.

::: derivation der:total-bounce-time (Tổng thời gian của các lần nảy)
Quả bóng rơi trong thời gian $t_0$ rồi bay trong các khoảng $\tau_1, \tau_2, \dots$ Tổng thời gian là
$$ T = t_0 + \sum_{n=1}^{\infty} 2e^n t_0 = t_0 \left( 1 + \frac{2e}{1 - e} \right) = t_0\,\frac{1 + e}{1 - e} , $$ {#eq:total-bounce-time}
trong đó tổng của cấp số nhân là $e/(1 - e)$ với $0 \le e < 1$ (math3:N1, Chương 4). Vô số lần nảy chỉ mất một thời gian hữu hạn.
:::

::: example ex:bounce-total-time (Một quả bóng nảy trong bao lâu?)
Một quả bóng có $e = 0{,}80$ được thả từ độ cao $h_0 = \qty{1.00}{m}$. Nó nảy trong bao lâu, và tổng quãng đường lên xuống của nó là bao nhiêu?

*Ước lượng.* Lần rơi đầu tiên mất khoảng nửa giây. Thừa số $(1 + e)/(1 - e) = 9$, nên quả bóng nảy trong khoảng \qty{4}{s}.

*Lời giải.* Với $g = \const{g}$, lần rơi đầu tiên mất $t_0 = \sqrt{2h_0/g} = \qty{0.4515}{s}$, và theo @eq:total-bounce-time
$$ T = 0.4515\,\mathrm{s} \times \frac{1.80}{0.20} = \qty{4.06}{s} . $$
Các độ cao là $h_0, e^2 h_0, e^4 h_0, \dots$, và quả bóng đi qua mỗi độ cao nảy hai lần, lên và xuống. Tổng quãng đường là
$$ h_0 + 2h_0\,\frac{e^2}{1 - e^2} = h_0\,\frac{1 + e^2}{1 - e^2} = 1.00\,\mathrm{m} \times \frac{1.64}{0.36} = \qty{4.56}{m} . $$

*Kiểm tra.* Lần nảy đầu tiên mất $2 \times 0{,}80 \times 0{,}4515\,\mathrm{s} = \qty{0.72}{s}$, và phần lớn thời gian nằm ở vài lần nảy đầu tiên. Sau 16 lần nảy, độ cao nảy là $0{,}64^{16} \times 1{,}00\,\mathrm{m} = \qty{0.8}{mm}$, và thời gian còn lại chỉ là $\sum_{n \ge 16} \tau_n = 2 \times 0{,}80^{16} \times 0{,}4515\,\mathrm{s}/0{,}20 = \qty{0.13}{s}$.
:::

Mô hình không còn đúng với những lần nảy cuối cùng, trước khi đạt tới vô số lần nảy. Một quả bóng thật tiếp xúc với sàn trong vài mili giây ở mỗi lần nảy. Khi thời gian bay trở nên ngắn cỡ đó, quả bóng không còn bay giữa các lần nảy nữa: nó rung lạch cạch trên sàn rồi nằm yên. Dù vậy mô hình vẫn cho tổng thời gian khá đúng, vì những lần nảy cuối chiếm rất ít thời gian.

## Điều gì quyết định giá trị của e

Cùng một quả bóng nảy mạnh trên nền gạch nhưng hầu như không nảy trên thảm. Vậy hệ số phục hồi là của va chạm, không phải của riêng quả bóng. Nó phụ thuộc vào nhiều yếu tố.

- *Vật liệu của cả hai vật.* Trên thảm hoặc trên một tấm ván mỏng dễ uốn, phần lớn năng lượng truyền vào sàn. Giá trị $e$ đo trên nền đá chỉ dùng được cho những nền cứng và nặng như thế.
- *Tốc độ va chạm.* Ở tốc độ cao hơn, các vật biến dạng nhiều hơn, và phần công chuyển thành nội năng lớn hơn. Với phần lớn các quả bóng, $e$ giảm chậm khi tốc độ va chạm tăng. @fig:restitution-vs-speed cho thấy dạng của sự giảm này trong một mô hình đơn giản của quả bóng.
- *Nhiệt độ.* Một quả [bóng squash]{.idx} lạnh hầu như không nảy. Người chơi làm ấm bóng bằng cách đánh nó trong vài phút trước trận đấu, và $e$ của nó tăng lên.
- *Áp suất không khí trong quả bóng.* Phần lớn các quả bóng quần vợt chứa không khí ở áp suất cao hơn áp suất của không khí bên ngoài. Ở vùng núi cao, nơi không khí loãng, chênh lệch này lớn hơn và quả bóng nảy cao hơn. Vì vậy luật quần vợt cho phép một loại bóng thứ hai để chơi ở độ cao lớn [@itf2024]. Trong phép thử, độ cao nảy của loại bóng này phải từ \qty{121.92}{cm} đến \qty{134.62}{cm}.

::: figure fig:restitution-vs-speed {fig=m1-07-restitution-vs-speed width=1}
Hệ số phục hồi của một quả bóng theo tốc độ va chạm, trong một mô hình quả bóng mềm có vật liệu cản trở những thay đổi hình dạng nhanh [@brilliantov1996]. Ở tốc độ nhỏ, $1 - e$ tăng theo căn bậc năm của tốc độ. Đường cong được vẽ cho một quả bóng có $e = 0{,}80$ ở \qty{1}{m/s}; kết quả của mô hình là dạng của đường cong, chứ không phải các giá trị. Một quả bóng thật cần được đo riêng.
:::

Coi $e$ là hằng số chỉ là một mô hình, và ta biết giới hạn của nó. Trong một khoảng tốc độ nhỏ, chẳng hạn các lần nảy sau một lần thả, mô hình này mô tả quả bóng tốt. Trong một khoảng tốc độ lớn, chẳng hạn từ một lần thả nhẹ đến một cú giao bóng \qty{50}{m/s}, bạn cần một giá trị $e$ đo được cho mỗi tốc độ.

::: check chk:restitution
1. Một quả bóng chạm sàn với tốc độ \qty{5.0}{m/s} và rời sàn với tốc độ \qty{4.0}{m/s}. $e$ bằng bao nhiêu? Quả bóng giữ lại bao nhiêu phần động năng của nó?
2. Một quả bóng có $e = 0{,}70$ được thả từ \qty{2.0}{m}. Nó nảy lên cao bao nhiêu?
3. Một chiếc điện thoại ghi lại các tiếng gõ của một quả bóng đang nảy. Hai khoảng thời gian liền kề giữa các tiếng gõ là \qty{0.400}{s} và \qty{0.340}{s}. $e$ bằng bao nhiêu?
4. Hai xe va chạm với $e = 0$. Đó là loại va chạm gì?
:::
