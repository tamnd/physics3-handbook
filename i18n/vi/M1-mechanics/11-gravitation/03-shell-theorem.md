---
title: Định lí vỏ cầu
source: content/M1-mechanics/11-gravitation/03-shell-theorem.md
source_hash: "29af0140"
translator: agent:m1ch11
reviewed_by: ""
---

Một quả táo nằm trên mặt đất. Lớp đất ngay bên dưới chỉ cách nó vài xentimét, còn phía bên kia của Trái Đất cách nó hai lần bán kính, mà bán kính là \const{R_E_mean}. Mỗi phần của Trái Đất đều hút quả táo. Thế nhưng phép thử Mặt Trăng chỉ dùng một khoảng cách duy nhất, tính từ tâm Trái Đất, như thể toàn bộ khối lượng nằm ở đó. Mục này chứng tỏ rằng điều đó đúng với một quả cầu có khối lượng riêng chỉ phụ thuộc vào khoảng cách đến tâm. Newton đã chứng minh điều này trong cuốn [Principia]{.idx} [@newton1999, Quyển 1, Mệnh đề 70 đến 76], và ông mất nhiều năm mới tìm ra cách chứng minh.

## Trường của một vỏ cầu mỏng

Xét một vỏ cầu mỏng bán kính $R$ và khối lượng $M$, với khối lượng phân bố đều trên mặt của nó. Khối lượng trên một đơn vị diện tích là $M/(4\pi R^2)$. Ta cần tìm trường tại một điểm P cách tâm O một khoảng $r$. Do tính đối xứng, trường tại P hướng dọc theo đường thẳng OP. Với mỗi mẩu nhỏ của vỏ cầu, có một mẩu ở vị trí đối xứng gương qua đường thẳng OP. Các thành phần lực hút của hai mẩu vuông góc với đường thẳng đó triệt tiêu nhau.

Để cộng các lực hút, ta cắt vỏ cầu thành các vành quanh đường thẳng OP, như trên @fig:shell-ring-slicing. Vì sao lại là vành? Mọi điểm của một vành đều cách P cùng một khoảng $s$. Vì thế cộng cả một vành cũng dễ như tính cho một điểm.

::: figure fig:shell-ring-slicing {fig=m1-11-shell-ring-slicing width=0.85}
Một vỏ cầu mỏng bán kính $R$ được cắt thành các vành quanh đường thẳng nối tâm O của nó với điểm P. Vành ở góc $\theta$ có bán kính $R\sin\theta$ và bề rộng $R\,\mathrm{d}\theta$. Mỗi điểm của vành cách P một khoảng $s$, và đường thẳng nối P với điểm đó hợp với đường thẳng PO một góc $\alpha$.
:::

::: derivation der:shell-theorem (Trường của một vỏ cầu mỏng đồng nhất)
*Giả thiết.* Vỏ cầu mỏng, khối lượng $M$ của nó phân bố đều trên mặt cầu bán kính $R$, và P không nằm trên vỏ, nên $r \ne R$. Mỗi mẩu nhỏ của vỏ hút như một chất điểm, theo @eq:gravitation.

*Vành.* Vành ở góc $\theta$ so với đường thẳng OP có bán kính $R\sin\theta$ và bề rộng $R\,\mathrm{d}\theta$. Diện tích của nó là $2\pi R\sin\theta \cdot R\,\mathrm{d}\theta$, nên khối lượng của nó là
$$ \mathrm{d}M = \frac{M}{4\pi R^2}\, 2\pi R^2 \sin\theta\,\mathrm{d}\theta = \frac{M}{2}\sin\theta\,\mathrm{d}\theta . $$
Theo định lí côsin trong tam giác có các đỉnh O, P và một điểm của vành,
$$ s^2 = R^2 + r^2 - 2Rr\cos\theta . $$ {#eq:shell-cosine}

*Lực hút của một vành.* Mỗi mẩu của vành hút P về phía nó với trường $G\,\mathrm{d}m/s^2$. Các thành phần vuông góc với đường thẳng OP triệt tiêu nhau trên cả vòng vành. Thành phần dọc theo PO bằng trường nhân với $\cos\alpha$, trong đó $\alpha$ là góc tại P giữa đường thẳng nối với mẩu đó và đường thẳng PO. Từ tam giác, $s\cos\alpha = r - R\cos\theta$. Vậy vành cho trường hướng về O bằng
$$ \mathrm{d}g = \frac{G\,\mathrm{d}M}{s^2}\cos\alpha = \frac{G M}{2}\,\frac{(r - R\cos\theta)\sin\theta\,\mathrm{d}\theta}{s^3} . $$

*Đổi biến.* Dùng $s$ thay cho $\theta$. Lấy đạo hàm @eq:shell-cosine, ta được $2s\,\mathrm{d}s = 2Rr\sin\theta\,\mathrm{d}\theta$, nên $\sin\theta\,\mathrm{d}\theta = s\,\mathrm{d}s/(Rr)$. Cũng phương trình đó cho $R\cos\theta = (R^2 + r^2 - s^2)/(2r)$, nên $r - R\cos\theta = (r^2 - R^2 + s^2)/(2r)$. Thay cả hai vào $\mathrm{d}g$:
$$ \mathrm{d}g = \frac{GM}{2}\,\frac{r^2 - R^2 + s^2}{2r}\,\frac{s\,\mathrm{d}s}{Rr\,s^3} = \frac{GM}{4Rr^2}\left(1 + \frac{r^2 - R^2}{s^2}\right)\mathrm{d}s . $$

*Bên ngoài, $r > R$.* Khi $\theta$ đi từ 0 đến $\pi$, $s$ đi từ $r - R$ đến $r + R$. Hai tích phân là
$$ \int_{r-R}^{r+R} \mathrm{d}s = 2R , \qquad \int_{r-R}^{r+R} \frac{\mathrm{d}s}{s^2} = \frac{1}{r - R} - \frac{1}{r + R} = \frac{2R}{r^2 - R^2} . $$
Vậy biểu thức trong ngoặc cho $2R + (r^2 - R^2)\cdot 2R/(r^2 - R^2) = 4R$, và
$$ g = \frac{GM}{4Rr^2}\cdot 4R = \frac{GM}{r^2} . $$

*Bên trong, $r < R$.* Lúc này $s$ đi từ $R - r$ đến $R + r$. Các tích phân là $2r$ và $1/(R - r) - 1/(R + r) = 2r/(R^2 - r^2)$. Biểu thức trong ngoặc cho $2r + (r^2 - R^2)\cdot 2r/(R^2 - r^2) = 2r - 2r = 0$, nên $g = 0$.
:::

::: lean der:shell-theorem
Lean kiểm tra @der:shell-theorem từ trường của các vành sau phép đổi biến: nó lấy $g = \frac{GM}{4Rr^2} \int_{|r-R|}^{r+R} \left(1 + \frac{r^2 - R^2}{s^2}\right) \mathrm{d}s$, với $R > 0$ và $r > 0$, và chứng minh rằng $g = GM/r^2$ khi $r > R$ và $g = 0$ khi $r < R$. Trường hợp $r = R$, một điểm nằm trên vỏ, bị bỏ ra ngoài, như trong phần suy luận.
:::

Kết quả này là **định lí vỏ cầu**:
$$ \mathbf{g}(\mathbf{r}) = \begin{cases} -\dfrac{GM}{r^2}\,\hat{\mathbf{r}} & \text{for } r > R, \\[1ex] \mathbf{0} & \text{for } r < R . \end{cases} $$ {#eq:shell-theorem}
Ở bên ngoài, một vỏ cầu đồng nhất hút như thể toàn bộ khối lượng của nó tập trung ở tâm. Ở bên trong, nó hoàn toàn không hút, và điều này đúng tại mọi điểm chứ không chỉ tại tâm. @fig:shell-field-vs-r vẽ trường theo $r$, và kiểm tra kết quả bằng một tổng trên 2000 vành do máy tính thực hiện.

::: figure fig:shell-field-vs-r {fig=m1-11-shell-field-vs-r width=0.85 interactive=shell-field-vs-r}
Trường của một vỏ cầu mỏng đồng nhất theo khoảng cách đến tâm của nó, tính theo đơn vị $GM/R^2$. Đường liền là @eq:shell-theorem: bằng không ở bên trong, bằng $GM/r^2$ ở bên ngoài, và nhảy vọt tại vỏ. Các chấm là tổng lực hút của 2000 vành, mỗi chấm ứng với một vị trí của khối lượng thử. Chúng nằm trên đường liền.
:::

## Vì sao trường bằng không ở bên trong

Tích phân cho kết quả bằng không, nhưng không cho thấy vì sao. Newton có một hình ảnh ngắn gọn để giải thích điều đó. Đặt P ở một chỗ bất kì bên trong vỏ cầu và vẽ một hình nón kép hẹp có đỉnh tại P, như trên @fig:inside-shell-cones. Hình nón cắt ra hai mảnh nhỏ trên vỏ, cách P các khoảng $r_1$ và $r_2$. Diện tích mỗi mảnh tỉ lệ với bình phương khoảng cách của nó, nên khối lượng của hai mảnh có tỉ số $r_1^2 : r_2^2$. Lực hút của mỗi mảnh bằng khối lượng của nó chia cho bình phương khoảng cách của nó. Vậy hai lực hút bằng nhau, và chúng ngược chiều nhau. Mỗi hình nón kép qua P cho một cặp như vậy, nên cả vỏ cầu cho trường bằng không.

::: figure fig:inside-shell-cones {fig=m1-11-inside-shell-cones width=0.5}
Một hình nón kép hẹp xuất phát từ một điểm P bên trong vỏ cầu. Mảnh gần thì nhỏ và ở gần; mảnh xa thì lớn và ở xa. Khối lượng của chúng có tỉ số $r_1^2 : r_2^2$, và lực hút của chúng lên P bằng nhau và ngược chiều.
:::

Hai mảnh cắt vỏ cầu dưới những góc bằng nhau, vì dây cung qua P hợp với vỏ cầu cùng một góc ở hai đầu của nó. Đó là lí do diện tích của chúng có tỉ số đúng bằng $r_1^2 : r_2^2$. Lập luận này dùng [định luật nghịch đảo bình phương]{.idx} ở một bước: với một lực kiểu $1/r^3$, mảnh gần sẽ hút mạnh hơn, và trường bên trong sẽ khác không.

::: example ex:shell-field (Trường của một vỏ cầu ở bên ngoài và bên trong)
Một vỏ cầu mỏng đồng nhất có khối lượng $M = \qty{5.00e3}{kg}$ và bán kính $R = \qty{2.00}{m}$. Tìm trường tại các điểm cách tâm của nó $r = \qty{3.00}{m}$ và $r = \qty{1.00}{m}$.

*Lời giải.* Với $G = \const[3]{G}$, tại $r = \qty{3.00}{m}$ điểm nằm bên ngoài, và theo @eq:shell-theorem
$$ g = \frac{GM}{r^2} = \qty{3.71e-8}{m/s^2} , $$
hướng về tâm. Tại $r = \qty{1.00}{m}$ điểm nằm bên trong, và $g = 0$.

*Kiểm tra.* Tại mặt vỏ cầu, ở phía ngoài, trường bằng $GM/R^2 = \qty{8.34e-8}{m/s^2}$. Tại $r = \qty{3.00}{m}$ nó phải nhỏ hơn với hệ số $(2{,}00/3{,}00)^2 = 4/9$, và $8{,}34 \times 4/9 = 3{,}71$.
:::

## Quả cầu đặc

Hãy nghĩ đến một củ hành. Một quả cầu đặc gồm nhiều vỏ cầu mỏng, vỏ này lồng trong vỏ kia. Nếu khối lượng riêng chỉ phụ thuộc vào khoảng cách đến tâm, mỗi vỏ đều đồng nhất, và định lí vỏ cầu đúng với từng vỏ. Ta cộng trường của mọi vỏ.

- Tại một điểm bên ngoài quả cầu, mỗi vỏ hút như thể khối lượng của nó tập trung ở tâm. Vậy quả cầu hút như thể toàn bộ khối lượng $M$ của nó tập trung ở tâm: $g = GM/r^2$.
- Tại một điểm bên trong quả cầu, cách tâm một khoảng $r$, các vỏ nằm ngoài $r$ cho trường bằng không. Các vỏ nằm trong $r$ hút như thể khối lượng của chúng tập trung ở tâm. Vậy
$$ g(r) = \frac{G\,m(r)}{r^2} , $$ {#eq:field-inside-ball}
trong đó $m(r)$ là khối lượng nằm trong bán kính $r$.

Kết quả thứ nhất cho ta quyền làm phép thử Mặt Trăng như trên, và cả cách tính các hành tinh ở Chương 12: với Trái Đất, Mặt Trăng và Mặt Trời, $r$ là khoảng cách giữa các tâm. Nó cũng đúng giữa hai quả cầu, vì mỗi quả cầu hút từng vỏ của quả cầu kia như hút một điểm đặt tại tâm của vỏ đó.

Với một quả cầu đồng nhất có khối lượng riêng $\rho$, khối lượng nằm trong $r$ là $m(r) = \tfrac43\pi\rho r^3 = M r^3/R^3$. Theo @eq:field-inside-ball,
$$ g(r) = \frac{GM}{R^3}\,r = g_\text{s}\,\frac{r}{R} \qquad (r \le R) , $$ {#eq:field-uniform-ball}
trong đó $g_\text{s} = GM/R^2$ là trường tại bề mặt. Bên trong một quả cầu đồng nhất, trường tăng tỉ lệ với khoảng cách đến tâm. Nó bằng không tại tâm và lớn nhất tại bề mặt.

## Trường bên trong Trái Đất

Trái Đất không đồng nhất. Khối lượng riêng trung bình của nó là \qty{5513}{kg/m^3}, nhưng đất đá ở bề mặt chỉ có khoảng \qty{2700}{kg/m^3}. Các sóng động đất truyền qua Trái Đất cho thấy khối lượng riêng tăng theo độ sâu. Chúng cũng cho thấy khối lượng riêng nhảy vọt tại ranh giới của lõi sắt, cách tâm \qty{3480}{km}. [Mô hình tham chiếu sơ bộ của Trái Đất]{.idx key="mô hình tham chiếu sơ bộ của Trái Đất"}, PREM, cho khối lượng riêng như một hàm của $r$ [@dziewonski1981]. Với @eq:field-inside-ball, ta có thể tìm $g(r)$ từ đó: cộng khối lượng của các vỏ để có $m(r)$, rồi chia cho $r^2$.

Có thể bạn nghĩ rằng trường giảm khi đi từ bề mặt xuống, như trong một quả cầu đồng nhất. Trên @fig:field-inside-earth thì không phải vậy. Trường giữ ở gần \qty{10}{m/s^2} suốt lớp phủ và đạt giá trị lớn nhất, \qty{10.7}{m/s^2}, ở mặt trên của lõi. Nguyên nhân là cái lõi rất đặc, chứa 32 phần trăm khối lượng của Trái Đất trong 16 phần trăm thể tích của nó. Khi ta đi xuống qua lớp phủ, $r^2$ giảm nhanh hơn $m(r)$, nên trường tăng một chút. Chỉ khi vào trong lõi, trường mới giảm dần về không tại tâm.

::: figure fig:field-inside-earth {fig=m1-11-field-inside-earth width=0.9}
Trường $g$ theo khoảng cách $r$ đến tâm Trái Đất. Nét đứt: một quả cầu đồng nhất có khối lượng và bán kính của Trái Đất, với @eq:field-uniform-ball ở bên trong. Nét liền: khối lượng riêng của PREM [@dziewonski1981] đưa vào @eq:field-inside-ball. Bên ngoài Trái Đất, hai đường trùng nhau và bằng $GM_\oplus/r^2$. Đỉnh của PREM, \qty{10.7}{m/s^2}, nằm ở ranh giới giữa lõi và lớp phủ.
:::

## Đường hầm xuyên qua Trái Đất

Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Đào một [đường hầm]{.idx key="đường hầm xuyên Trái Đất"} thẳng đi qua tâm Trái Đất và thả một quả bóng vào đó, không có không khí và không có ma sát. Gọi $x$ là vị trí của quả bóng dọc theo đường hầm, tính từ tâm. Với một Trái Đất đồng nhất, @eq:field-uniform-ball cho lực tác dụng lên quả bóng
$$ F_x = -\frac{m g_\text{s}}{R}\,x . $$ {#eq:tunnel-force}
Đây là lực của một lò xo có độ cứng $k = m g_\text{s}/R$, và định luật 2 Newton cho @eq:oscillator của Chương 4. Vậy theo @der:oscillator-solution, quả bóng dao động điều hòa: $x = R\cos(\omega t)$ khi nó bắt đầu từ trạng thái nghỉ tại $x = R$. Tần số góc là $\omega = \sqrt{k/m}$, và chu kì là
$$ \omega = \sqrt{\frac{g_\text{s}}{R}} , \qquad T = 2\pi\sqrt{\frac{R}{g_\text{s}}} . $$ {#eq:tunnel-period}
Vậy lực hút lớn nhất ở hai đầu đường hầm và bằng không ở tâm. Nhưng quả bóng không dừng ở đó. Nó tăng tốc suốt quãng đường đến tâm, đi qua tâm với tốc độ lớn nhất, rồi chậm dần và dừng lại ở đầu bên kia. Sau đó nó quay trở lại. Nếu không có ma sát, nó chuyển động qua lại mãi mãi.

Một đường hầm không đi qua tâm cũng cho cùng chu kì. Gọi $d$ là khoảng cách từ tâm đến đường hầm, và $x$ là vị trí dọc theo đường hầm tính từ điểm giữa của nó. Trường hướng về tâm với độ lớn $g_\text{s} r/R$. Thành phần của nó dọc theo đường hầm là $g_\text{s} (r/R)(x/r) = g_\text{s} x/R$, giống như trong @eq:tunnel-force. @fig:tunnel-components vẽ hai thành phần của trường. Thành đường hầm chịu thành phần vuông góc với đường hầm. Vậy mọi đường hầm thẳng xuyên qua một Trái Đất đồng nhất đều cho cùng một thời gian đi qua, dù chúng dài hay ngắn. @fig:tunnel-through-earth vẽ một đường hầm như vậy.

::: figure fig:tunnel-components {fig=m1-11-tunnel-components width=1.0 alt="(a) Mặt cắt của Trái Đất với một đường hầm thẳng cách tâm O một khoảng d về phía trên. Một quả bóng tại điểm P trong đường hầm, cách điểm giữa M của đường hầm một khoảng x và cách tâm một khoảng r. Trường tại P, g s r chia cho R, hướng về tâm. Khi vẽ g s bằng độ dài R, trường là mũi tên từ P đến O, tổng của mũi tên từ P đến M dọc theo đường hầm, g s x chia cho R, và mũi tên từ M đến O cắt ngang đường hầm, g s d chia cho R. (b) Đồ thị vị trí dọc theo đường hầm, theo đơn vị R, theo thời gian tính bằng phút, cho ba đường hầm với d = 0, d = 0,6 R và d = 0,8 R. Ba đường côsin có độ cao khác nhau, nhưng mỗi đường đều đến đầu bên kia sau 42,2 phút."}
Trường hấp dẫn trong một đường hầm không đi qua tâm. (a) Trường tại P hướng về tâm O. Thành phần của nó dọc theo đường hầm, $g_\text{s} x/R$, chỉ phụ thuộc vào khoảng cách $x$ tới điểm giữa M, giống như trong một đường hầm qua tâm. Thành đường hầm chịu thành phần vuông góc với đường hầm. (b) Vị trí dọc theo đường hầm theo thời gian, cho ba đường hầm. Biên độ khác nhau, nhưng mỗi quả bóng đều đến đầu bên kia sau 42,2 phút.
:::

::: example ex:tunnel-period (Đường hầm xuyên qua một Trái Đất đồng nhất)
Xét một Trái Đất đồng nhất với $R = \const{R_E_mean}$ và $g_\text{s} = \qty{9.82}{m/s^2}$. Tìm thời gian rơi qua đường hầm và tốc độ tại tâm.

*Lời giải.* Theo @eq:tunnel-period,
$$ T = 2\pi\sqrt{\frac{R}{g_\text{s}}} = \qty{5.06e3}{s} , $$
khoảng 84 phút. Quả bóng đến phía bên kia sau nửa chu kì, khoảng 42 phút. Trong dao động điều hòa, tốc độ lớn nhất bằng $\omega$ nhân với biên độ, nên tại tâm
$$ v = \omega R = \sqrt{g_\text{s} R} = \qty{7.91e3}{m/s} . $$

*Kiểm tra.* Đây chính là chu kì và tốc độ của một vệ tinh trên quỹ đạo tròn sát mặt đất, ở @sec:law-of-gravitation. Đó không phải là chuyện ngẫu nhiên: chuyển động của vệ tinh, nhìn từ bên cạnh, chính là dao động điều hòa đó dọc theo một đường thẳng.
:::

::: figure fig:tunnel-through-earth {fig=m1-11-tunnel-through-earth width=1 interactive=tunnel-through-earth}
Một quả bóng được thả vào một đường hầm xuyên qua Trái Đất, không có ma sát. (a) Một đường hầm cách tâm một khoảng $d$. Các chấm cho vị trí của quả bóng ở những thời điểm cách đều nhau $T/16$, trong một Trái Đất đồng nhất: dày ở gần hai đầu, nơi quả bóng chậm, và thưa ở giữa. (b) Vị trí $x$ dọc theo một đường hầm đi qua tâm, tính theo đơn vị $R$, theo thời gian. Với một Trái Đất đồng nhất, quả bóng đến phía bên kia sau 42,2 phút. Với Trái Đất của PREM, nó đến sau 38,2 phút.
:::

Qua Trái Đất thật, chuyến đi ngắn hơn. Với trường của PREM, lực hút vẫn gây gia tốc gần \qty{10}{m/s^2} ở rất sâu, nên quả bóng được tăng tốc nhiều hơn. Một máy tính giải chuyển động theo từng bước thời gian, với trường của @eq:field-inside-ball. Nó cho thấy quả bóng đến phía bên kia sau 38,2 phút và đi qua tâm với tốc độ \qty{9.9}{km/s}.

::: remark rem:gauss-gravity (Phương trình trường)
Định lí vỏ cầu có một dạng cục bộ ngắn gọn. Với mọi phân bố khối lượng có khối lượng riêng $\rho(\mathbf{r})$, trường thỏa mãn
$$ \nabla\cdot\mathbf{g} = -4\pi G\rho . $$
Theo định lí Gauss (math3:N2, Chương 15), thông lượng của $\mathbf{g}$ đi ra khỏi một mặt cầu bán kính $r$ bằng $-4\pi G$ nhân với khối lượng bên trong. Với một vật đối xứng cầu, trường trên mặt cầu có cùng một độ lớn ở mọi điểm, nên $4\pi r^2 g = 4\pi G\,m(r)$. Đó chính là @eq:field-inside-ball. Điện trường tuân theo cùng định luật này, với điện tích thay cho khối lượng, và tập E1 dùng nó nhiều lần.
:::

::: check chk:shell-theorem
1. Một khối lượng thử nằm bên trong một vỏ cầu mỏng đồng nhất, ở giữa tâm và vỏ. Trường của vỏ cầu tại đó bằng bao nhiêu?
2. Một hành tinh là một quả cầu đồng nhất có trường $g_\text{s}$ tại bề mặt. Trường tại điểm cách tâm của nó $R/2$ và tại điểm cách tâm $2R$ bằng bao nhiêu?
3. Một hành tinh thứ hai là một quả cầu đồng nhất, có cùng khối lượng riêng với hành tinh thứ nhất và bán kính gấp đôi. Chu kì của một đường hầm xuyên qua nó so với chu kì ở hành tinh thứ nhất thế nào?
4. Vì sao trường của Trái Đất thật tăng một chút khi ta đi xuống qua lớp phủ, trong khi trường của một quả cầu đồng nhất lại giảm?
:::
