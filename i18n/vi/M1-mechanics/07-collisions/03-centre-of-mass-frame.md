---
title: Hệ quy chiếu khối tâm
source: content/M1-mechanics/07-collisions/03-centre-of-mass-frame.md
source_hash: "d429a0a4"
translator: agent:m1ch07
reviewed_by: ""
---

Trong @ex:elastic-two-carts, một xe \qty{2.0}{kg} chạy với tốc độ \qty{3.0}{m/s} đâm vào một xe \qty{1.0}{kg} đứng yên, và kết quả không dễ đoán. Bây giờ bạn hãy đi dọc đường ray với tốc độ \qty{2.0}{m/s}, nhanh bằng khối tâm của hai xe. Bạn thấy xe nặng từ phía sau tới gần với tốc độ \qty{1.0}{m/s}, còn xe nhẹ từ phía trước lao tới với tốc độ \qty{2.0}{m/s}. Sau va chạm, mỗi xe quay ngược lại với đúng tốc độ lúc nó đến. Đối với bạn, va chạm này thật đơn giản. Mục này dùng một người quan sát như vậy để giải nhanh mỗi va chạm trên một đường thẳng, và để tìm xem một va chạm có thể biến bao nhiêu động năng thành các dạng khác. Ở cuối mục, cũng ý tưởng đó đưa chuyển động của hai vật về chuyển động của một vật.

## Hệ quy chiếu gắn với khối tâm

::: definition def:centre-of-mass-frame (Hệ quy chiếu khối tâm)
**Hệ quy chiếu khối tâm** của một hệ là hệ quy chiếu chuyển động với vận tốc $\mathbf{v}_\mathrm{cm}$ của khối tâm của hệ (@eq:cm-motion). Vận tốc của một vật trong hệ quy chiếu này là
$$ \mathbf{v}' = \mathbf{v} - \mathbf{v}_\mathrm{cm} . $$ {#eq:cm-frame-velocity}
:::

Đây là một [[galilean-transformation>]] với vận tốc $\mathbf{v}_\mathrm{cm}$. Dấu phẩy trên đánh dấu một vận tốc trong hệ quy chiếu khối tâm. Khi không có ngoại lực tác dụng, $\mathbf{v}_\mathrm{cm}$ không đổi, nên hệ quy chiếu khối tâm là một hệ quy chiếu quán tính, và các định luật chuyển động đúng trong hệ này. Trong hệ này khối tâm đứng yên, nên tổng động lượng bằng không:
$$ m_1\mathbf{v}_1' + m_2\mathbf{v}_2' = \mathbf{0} . $$
Vậy trong hệ quy chiếu khối tâm, hai vật luôn có động lượng bằng nhau và ngược chiều, trước, trong và sau va chạm. @fig:lab-to-cm-frame cho thấy các xe của @ex:elastic-two-carts trong cả hai hệ quy chiếu.

::: figure fig:lab-to-cm-frame {fig=m1-07-lab-to-cm-frame width=1 interactive=lab-to-cm-frame}
Va chạm đàn hồi của @ex:elastic-two-carts trong hai hệ quy chiếu. Hình trên, trong hệ phòng thí nghiệm: xe \qty{2.0}{kg} chuyển động với tốc độ \qty{3.0}{m/s} về phía xe \qty{1.0}{kg} đứng yên. Sau va chạm, chúng chuyển động với tốc độ \qty{1.0}{m/s} và \qty{4.0}{m/s}. Khối tâm luôn chuyển động với tốc độ \qty{2.0}{m/s}. Hình dưới, trong hệ quy chiếu khối tâm: trước va chạm, các xe chuyển động về phía khối tâm với tốc độ \qty{1.0}{m/s} và \qty{2.0}{m/s}. Sau va chạm, chúng chuyển động ra xa với cùng các tốc độ đó. Động lượng của chúng là $\pm \qty{2.0}{kg m/s}$.
:::

Các động lượng này lớn bao nhiêu? Hãy dùng vận tốc tương đối $\mathbf{v}_\text{rel} = \mathbf{v}_1 - \mathbf{v}_2$. Vận tốc này như nhau trong cả hai hệ quy chiếu, vì khi lấy hiệu, vận tốc của hệ quy chiếu bị triệt tiêu.

::: derivation der:cm-momenta (Động lượng trong hệ quy chiếu khối tâm)
Với $M = m_1 + m_2$, vận tốc của khối tâm là $\mathbf{v}_\mathrm{cm} = (m_1\mathbf{v}_1 + m_2\mathbf{v}_2)/M$. Khi đó
$$ \mathbf{v}_1' = \mathbf{v}_1 - \mathbf{v}_\mathrm{cm} = \frac{m_2 (\mathbf{v}_1 - \mathbf{v}_2)}{M} , \qquad \mathbf{v}_2' = \mathbf{v}_2 - \mathbf{v}_\mathrm{cm} = -\frac{m_1 (\mathbf{v}_1 - \mathbf{v}_2)}{M} . $$
Nhân với các khối lượng:
$$ \mathbf{p}_1' = \frac{m_1 m_2}{m_1 + m_2}\,\mathbf{v}_\text{rel} , \qquad \mathbf{p}_2' = -\frac{m_1 m_2}{m_1 + m_2}\,\mathbf{v}_\text{rel} . $$ {#eq:cm-momenta}
:::

Tổ hợp các khối lượng trong @eq:cm-momenta xuất hiện lặp đi lặp lại, nên ta đặt cho nó một tên riêng.

::: definition def:reduced-mass (Khối lượng rút gọn)
**Khối lượng rút gọn** của hai vật có khối lượng $m_1$ và $m_2$ là
$$ \mu = \frac{m_1 m_2}{m_1 + m_2} , \qquad \text{hay} \qquad \frac{1}{\mu} = \frac{1}{m_1} + \frac{1}{m_2} . $$ {#eq:reduced-mass}
:::

Khối lượng rút gọn nhỏ hơn cả hai khối lượng $m_1$ và $m_2$. Với hai khối lượng bằng nhau $m$, nó bằng $m/2$. Khi một khối lượng lớn hơn rất nhiều, $\mu$ gần bằng khối lượng nhỏ hơn. Với một quả bóng \qty{0.1}{kg} và Trái Đất, $\mu$ bằng khối lượng của quả bóng với sai khác 2 phần trong $10^{26}$. Trong hệ quy chiếu khối tâm, mỗi vật có động lượng với độ lớn $\mu v_\text{rel}$.

## Động năng gồm hai phần

Chương 6 đã tách động năng của một hệ thành phần của khối tâm và phần của chuyển động tương đối so với khối tâm (@eq:k-cm-rel). Với hai vật, phần thứ hai có một dạng ngắn gọn.

::: derivation der:k-cm-mu (Động năng của hai vật)
Theo @eq:cm-momenta, trong hệ quy chiếu khối tâm cả hai vật có động lượng với độ lớn $\mu v_\text{rel}$. Với $K = p^2/(2m)$ cho mỗi vật,
$$ K_\text{rel} = \frac{\mu^2 v_\text{rel}^2}{2m_1} + \frac{\mu^2 v_\text{rel}^2}{2m_2} = \tfrac12 \mu^2 v_\text{rel}^2 \left( \frac{1}{m_1} + \frac{1}{m_2} \right) = \tfrac12 \mu v_\text{rel}^2 . $$
Kết hợp với @eq:k-cm-rel, động năng của hai vật trong hệ phòng thí nghiệm là
$$ K = \tfrac12 M v_\mathrm{cm}^2 + \tfrac12 \mu v_\text{rel}^2 . $$ {#eq:k-cm-mu}
:::

::: lean der:k-cm-mu
Lean kiểm tra @eq:k-cm-mu cho các vận tốc trong một không gian có số chiều bất kì, với $M = m_1 + m_2 \ne 0$, $\mathbf{v}_\mathrm{cm} = (m_1\mathbf{v}_1 + m_2\mathbf{v}_2)/M$, $\mu = m_1m_2/M$ và $v_\text{rel} = \lvert\mathbf{v}_1 - \mathbf{v}_2\rvert$. Mỗi động năng là $\tfrac12 m\lvert\mathbf{v}\rvert^2$, như trong @def:kinetic-energy. Lean không đi qua hệ quy chiếu khối tâm: nó viết mỗi bình phương thành một tích vô hướng rồi khai triển.
:::

Với các xe của @ex:elastic-two-carts, $\mu = 2{,}0 \times 1{,}0/3{,}0\,\mathrm{kg} = \qty{0.667}{kg}$ và $v_\text{rel} = \qty{3.0}{m/s}$. Vậy $K_\text{rel} = \tfrac12 \times 0{,}667 \times 3{,}0^2\,\mathrm{J} = \qty{3.0}{J}$, và $K_\mathrm{cm} = \tfrac12 \times 3{,}0 \times 2{,}0^2\,\mathrm{J} = \qty{6.0}{J}$. Tổng của chúng đúng bằng \qty{9.0}{J} trong ví dụ.

## Va chạm nhìn từ khối tâm

Trong một va chạm không có ngoại lực, $\mathbf{v}_\mathrm{cm}$ không đổi, nên $K_\mathrm{cm}$ cũng không đổi. Chỉ $K_\text{rel}$ có thể thay đổi. Trong hệ quy chiếu khối tâm, mỗi va chạm trên một đường thẳng đều đơn giản, vì hai động lượng luôn bằng nhau và ngược chiều. @fig:cm-frame-collision cho thấy ba trường hợp.

- *Va chạm đàn hồi.* $K_\text{rel}$ giữ nguyên, nên $v_\text{rel}$ giữ nguyên độ lớn. Mỗi vật rời đi với tốc độ lúc nó đến, theo chiều ngược lại: $v_1'$ trở thành $-v_1'$ và $v_2'$ trở thành $-v_2'$.
- *Va chạm với hệ số phục hồi $e$.* Theo @eq:restitution, vận tốc tương đối trở thành $-e$ lần giá trị ban đầu. Mỗi vận tốc trong hệ quy chiếu khối tâm trở thành $-e$ lần giá trị ban đầu.
- *Va chạm mềm.* Cả hai vật dừng lại trong hệ quy chiếu khối tâm. Trong hệ phòng thí nghiệm, chúng tiếp tục chuyển động cùng nhau với $\mathbf{v}_\mathrm{cm}$.

::: figure fig:cm-frame-collision {fig=m1-07-cm-frame-collision width=1}
Cùng một va chạm trên một đường thẳng, nhìn từ khối tâm, với ba giá trị của $e$. Trước va chạm (bên trái), các vật lại gần nhau với động lượng bằng nhau và ngược chiều. Sau va chạm (bên phải), các động lượng vẫn bằng nhau và ngược chiều. Với $e = 1$, chúng có cùng độ lớn như trước; với $e = 0{,}5$, chúng có độ lớn bằng một nửa; với $e = 0$, cả hai vật đứng yên. Các cột biểu diễn $K_\text{rel}$, đại lượng bị nhân với thừa số $e^2$.
:::

Trường hợp đàn hồi cho một cách nhanh để giải @eq:elastic-1d. Chuyển sang hệ quy chiếu khối tâm, đảo chiều mỗi vận tốc, rồi chuyển trở lại. Với $v_1' = v_{1\mathrm{i}} - v_\mathrm{cm}$,
$$ v_{1\mathrm{f}} = v_\mathrm{cm} - (v_{1\mathrm{i}} - v_\mathrm{cm}) = 2v_\mathrm{cm} - v_{1\mathrm{i}} , \qquad v_{2\mathrm{f}} = 2v_\mathrm{cm} - v_{2\mathrm{i}} . $$ {#eq:elastic-cm}
Với các xe của @ex:elastic-two-carts, $v_\mathrm{cm} = \qty{2.0}{m/s}$, nên $v_{1\mathrm{f}} = (4{,}0 - 3{,}0)\,\mathrm{m/s} = \qty{1.0}{m/s}$ và $v_{2\mathrm{f}} = (4{,}0 - 0)\,\mathrm{m/s} = \qty{4.0}{m/s}$, như trước.

Với hệ số phục hồi, độ lớn của $v_\text{rel}$ trở thành $e$ lần giá trị ban đầu, và $K_\text{rel}$ trở thành $e^2$ lần giá trị ban đầu. Va chạm biến phần động năng
$$ \Delta K_\text{lost} = (1 - e^2)\,\tfrac12 \mu v_\text{rel}^2 $$ {#eq:energy-loss-e}
thành các dạng khác. Với các xe của @fig:collision-1d-cases và $e = 0{,}5$: $\mu = \qty{0.50}{kg}$ và $v_\text{rel} = \qty{2.0}{m/s}$, nên $\Delta K_\text{lost} = 0{,}75 \times \tfrac12 \times 0{,}50 \times 2{,}0^2\,\mathrm{J} = \qty{0.75}{J}$. Kết quả này khớp với \qty{2.0}{J} và \qty{1.25}{J} của @sec:restitution.

## Năng lượng mà một va chạm có thể sử dụng

Mất mát lớn nhất xảy ra ở $e = 0$, tức va chạm mềm: nó biến toàn bộ $K_\text{rel}$ thành các dạng khác. Phần $K_\mathrm{cm}$ phải còn lại dưới dạng động năng, vì động lượng phải được bảo toàn. Vậy $K_\text{rel} = \tfrac12 \mu v_\text{rel}^2$ là năng lượng có sẵn cho một va chạm: để làm cong kim loại, để phá vỡ một liên kết hoặc để tạo ra các hạt mới. Với các ô tô của @ex:sticky-cars, $\mu = 1200 \times 1500/2700\,\mathrm{kg} = \qty{667}{kg}$ và $v_\text{rel} = \qty{15.0}{m/s}$, nên $K_\text{rel} = \tfrac12 \times 667 \times 15{,}0^2\,\mathrm{J} = \qty{75.0}{kJ}$. Kết quả đúng bằng \qty{75.0}{kJ} trong ví dụ, mà không cần tính $v_\mathrm{f}$.

Khi vật 2 đứng yên, $v_\text{rel} = v_{1\mathrm{i}}$, và [phần động năng có thể sử dụng]{.idx key="động năng!có thể sử dụng trong va chạm"} là
$$ \frac{K_\text{rel}}{K} = \frac{\mu}{m_1} = \frac{m_2}{m_1 + m_2} , $$
và ta gặp lại @eq:sticky-energy-ratio. @fig:available-energy cho thấy phần này phụ thuộc vào các khối lượng như thế nào. Các nhà vật lí cho các hạt va chạm vào nhau gặp phải giới hạn này. Bắn vào một bia nặng đứng yên thì lãng phí ít năng lượng. Nhưng hai hạt có khối lượng bằng nhau, một hạt đứng yên, chỉ có thể sử dụng một nửa động năng. Hai chùm hạt đâm vào nhau trực diện, với động lượng bằng nhau và ngược chiều, đã ở sẵn trong hệ quy chiếu khối tâm và có thể sử dụng toàn bộ động năng. Các hạt trong một máy va chạm chuyển động với tốc độ gần bằng tốc độ ánh sáng, và khi đó quy tắc còn chặt hơn (Tập R1), nhưng ý tưởng vẫn như vậy.

::: figure fig:available-energy {fig=m1-07-available-energy width=1}
Vật 1 đâm vào vật 2 đứng yên. Động năng của vật 1 được chia thành $K_\mathrm{cm}$, phần mà không va chạm nào có thể thay đổi, và $K_\text{rel}$, phần mà một va chạm có thể biến thành các dạng khác. Các cột ứng với các tỉ số khối lượng $m_2/m_1 = 0{,}25$, 1 và 4, với cùng $K$. Bia càng nặng, phần mà va chạm có thể sử dụng càng lớn: 20, 50 và 80 phần trăm.
:::

::: example ex:head-on-vs-wall (Đâm trực diện hay đâm vào tường?)
Hai ô tô giống nhau, mỗi chiếc có khối lượng $m$, chạy về phía nhau với tốc độ \qty{50}{km/h}, va chạm trực diện và dừng lại. Va chạm này giống như một ô tô đâm vào một bức tường cứng ở \qty{50}{km/h}, hay ở \qty{100}{km/h}?

*Ước lượng.* Tốc độ tương đối là \qty{100}{km/h}, nghe thật đáng sợ. Nhưng mỗi xe chỉ mất động năng của chính nó.

*Lời giải.* Tổng động lượng bằng không, nên hệ phòng thí nghiệm chính là hệ quy chiếu khối tâm, và sau va chạm cả hai xe đều đứng yên. Với $\mu = m/2$ và $v_\text{rel} = 2v$, trong đó $v = \qty{50}{km/h}$, va chạm biến
$$ K_\text{rel} = \tfrac12 \cdot \frac{m}{2} \cdot (2v)^2 = 2 \times \tfrac12 m v^2 $$
thành các dạng khác. Đó là hai lần động năng của mỗi xe ở \qty{50}{km/h}. Mỗi xe dừng lại từ \qty{50}{km/h} trên một quãng đường ngắn, như khi đâm vào một bức tường cứng. Vậy [va chạm trực diện]{.idx} giống như một cú đâm vào bức tường cứng ở \qty{50}{km/h}, đối với mỗi xe.

*Kiểm tra.* Một ô tô đâm vào tường ở \qty{100}{km/h} phải mất $\tfrac12 m (2v)^2 = 4 \times \tfrac12 m v^2$, gấp bốn lần. Các [phép thử va chạm ô tô]{.idx key="thử nghiệm va chạm"} với một rào chắn cứng ở \qty{50}{km/h} mô phỏng va chạm trực diện của hai ô tô giống nhau, mỗi chiếc chạy với tốc độ \qty{50}{km/h}. @fig:head-on-vs-wall cho thấy ba trường hợp.
:::

::: figure fig:head-on-vs-wall {fig=m1-07-head-on-vs-wall width=1}
(a) Hai ô tô giống nhau, mỗi chiếc chạy với tốc độ \qty{50}{km/h}, va chạm trực diện và dừng lại. (b) Một ô tô đâm vào một bức tường cứng ở \qty{50}{km/h}. (c) Một ô tô đâm vào một bức tường cứng ở \qty{100}{km/h}. Các cột cho biết động năng mà mỗi xe phải mất, tính theo đơn vị $\tfrac12 mv^2$ ở \qty{50}{km/h}: 1, 1 và 4. Một bức tường đứng yên có tác dụng như ảnh của chiếc xe trong gương.
:::

Trong va chạm trực diện của hai ô tô giống nhau, theo tính đối xứng, mặt phẳng ở giữa hai xe không chuyển động, và không phần nào của mỗi xe vượt qua mặt phẳng đó. Vậy mỗi xe gặp một thứ giống như một bức tường cứng tại mặt phẳng giữa. Lập luận này chỉ đúng chừng nào tính đối xứng còn đúng: khi hai xe khác nhau, xe nhẹ hơn có độ biến thiên vận tốc lớn hơn, còn xe mềm hơn bị bẹp nhiều hơn.

## Hai vật như một vật

Mặt Trăng hút Trái Đất cũng mạnh như Trái Đất hút Mặt Trăng, nên cả hai đều chuyển động. Có vẻ như ta phải theo dõi hai vật cùng một lúc. Khối lượng rút gọn giúp ta tránh việc đó. [Hai vật kéo hoặc đẩy nhau]{.idx key="bài toán hai vật"} bằng một lực chỉ phụ thuộc vào vị trí tương đối của chúng thì chuyển động giống như một vật có khối lượng $\mu$.

::: derivation der:two-body-reduction (Chuyển động của hai vật như chuyển động của một vật)
Hai vật ở $\mathbf{r}_1$ và $\mathbf{r}_2$ tác dụng lên nhau và không chịu tác dụng nào khác. Vật 2 kéo vật 1 bằng lực $\mathbf{F}(\mathbf{r})$, lực này phụ thuộc vào vị trí tương đối $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$. Theo định luật 3 Newton, vật 1 kéo vật 2 bằng lực $-\mathbf{F}$. Định luật 2 Newton cho mỗi vật cho
$$ \ddot{\mathbf{r}}_1 = \frac{\mathbf{F}}{m_1} , \qquad \ddot{\mathbf{r}}_2 = -\frac{\mathbf{F}}{m_2} . $$
Trừ phương trình thứ hai khỏi phương trình thứ nhất:
$$ \ddot{\mathbf{r}} = \left( \frac{1}{m_1} + \frac{1}{m_2} \right) \mathbf{F} , \qquad \text{nên} \qquad \mu\,\ddot{\mathbf{r}} = \mathbf{F}(\mathbf{r}) . $$ {#eq:two-body}
Vị trí tương đối biến đổi giống như một vật có khối lượng $\mu$ dưới tác dụng của lực $\mathbf{F}$ từ một tâm cố định. Khối tâm chuyển động với vận tốc không đổi.
:::

@fig:two-body-reduction đặt hai bài toán cạnh nhau. Để tìm chuyển động của hai vật, hãy giải @eq:two-body để tìm $\mathbf{r}(t)$, như với một vật. Sau đó đặt hai vật trở lại bằng $\mathbf{r}_1 = \mathbf{R} + (m_2/M)\,\mathbf{r}$ và $\mathbf{r}_2 = \mathbf{R} - (m_1/M)\,\mathbf{r}$, trong đó $\mathbf{R}$ là vị trí của khối tâm.

::: figure fig:two-body-reduction {fig=m1-07-two-body-reduction width=1}
(a) Hai vật khối lượng $m_1$ và $m_2$ kéo nhau bằng các lực bằng nhau và ngược chiều, và chuyển động quanh khối tâm của chúng. (b) Cùng chuyển động đó, xem như chuyển động của một vật khối lượng $\mu$ quanh một tâm cố định, ở vị trí tương đối $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$. Đường đi của hai vật trong (a) là các bản sao của đường đi trong (b), thu nhỏ theo các thừa số $m_2/M$ và $m_1/M$.
:::

Với hai nguyên tử argon của @ex:lennard-jones-frequency, mỗi nguyên tử có khối lượng $m = \qty{6.63e-26}{kg}$, khối lượng rút gọn là $m/2 = \qty{3.32e-26}{kg}$. Đó là khối lượng mà Chương 6 đã dùng cho dao động của cặp nguyên tử. Lò xo của liên kết tác dụng lên khoảng cách giữa hai nguyên tử, và khoảng cách đó biến đổi giống như một vật khối lượng $m/2$ gắn trên lò xo ấy.

::: example ex:earth-moon-reduced-mass (Trái Đất và Mặt Trăng như một vật)
Tỉ số giữa khối lượng của Mặt Trăng và khối lượng của Trái Đất là $m_M/M_E = 0{,}0123000371$ [@pitjeva2009], và khoảng cách trung bình giữa chúng là $r = \qty{384400}{km}$ [@williams2024], như trong @ex:earth-moon-cm. Với $GM_E = \const{GM_E}$ và $G = \const[4]{G}$, khối lượng của Trái Đất là $M_E = \qty{5.972e24}{kg}$. Tìm khối lượng rút gọn của cặp này. Với một quỹ đạo tròn, từ @eq:two-body suy ra chu kì nào của Mặt Trăng quanh Trái Đất?

*Ước lượng.* Mặt Trăng có khối lượng khoảng 1 phần trăm khối lượng Trái Đất, nên $\mu$ nhỏ hơn khối lượng Mặt Trăng khoảng 1 phần trăm. Chu kì thay đổi khoảng một nửa mức đó.

*Lời giải.* $m_M = 0{,}0123000371\,M_E = \qty{7.346e22}{kg}$, và
$$ \mu = \frac{m_M}{1 + m_M/M_E} = \qty{7.26e22}{kg} , $$
nhỏ hơn $m_M$ 1,2 phần trăm. Lực hấp dẫn cho $\mathbf{F} = -G M_E m_M\,\mathbf{r}/r^3$, và chia @eq:two-body cho $\mu$ ta được $\ddot{\mathbf{r}} = -G(M_E + m_M)\,\mathbf{r}/r^3$. Trên một đường tròn bán kính $r$, gia tốc bằng $4\pi^2 r/T^2$ và hướng vào tâm (@sec:circular-motion), nên
$$ T = 2\pi\sqrt{\frac{r^3}{G M_E (1 + m_M/M_E)}} = \qty{2.357e6}{s} . $$

*Kiểm tra.* Kết quả là \qty{27.28}{d}. Chu kì đo được của Mặt Trăng so với các ngôi sao là \qty{27.32}{d}. Một mô hình giữ Trái Đất cố định, chỉ với $GM_E$, cho \qty{27.45}{d}. Chuyển động của Trái Đất quanh khối tâm đưa mô hình về sai khác không quá 0,15 phần trăm so với phép đo. Lực hút của Mặt Trời giải thích phần lớn sai khác còn lại. Chương 12 dùng cùng bước này cho các hành tinh.
:::

::: check chk:centre-of-mass-frame
1. Một quả bóng \qty{3.0}{kg} chuyển động với tốc độ \qty{2.0}{m/s} về phía một quả bóng \qty{1.0}{kg} đứng yên. Tìm $v_\mathrm{cm}$ và vận tốc của cả hai quả bóng trong hệ quy chiếu khối tâm.
2. Tìm khối lượng rút gọn của một proton và một electron. Khối lượng của chúng là $\const[4]{m_p}$ và $\const[4]{m_e}$.
3. Hai quả bóng \qty{2.0}{kg} chuyển động về phía nhau, mỗi quả với tốc độ \qty{3.0}{m/s}, và va chạm với $e = 0{,}60$. Va chạm biến bao nhiêu động năng thành các dạng khác?
4. Dùng @eq:elastic-cm cho một va chạm đàn hồi giữa một quả bóng \qty{1.0}{kg} chuyển động với tốc độ \qty{4.0}{m/s} và một quả bóng \qty{3.0}{kg} đứng yên.
:::
