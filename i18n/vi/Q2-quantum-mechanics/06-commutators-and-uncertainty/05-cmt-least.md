---
title: Độ tản nhỏ nhất, và một chùm phân tử
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/05-cmt-least.md
source_hash: "eafe4344"
translator: agent
reviewed_by: ""
---

Những trạng thái nào xác định đến hết mức mà hệ thức cho phép? Chứng minh đã chứa sẵn câu trả lời, vì bạn biết nó bị mất ở những chỗ nào. Sau đó ta trở lại với chùm phân tử ở đầu chương. Vì sao nó không mảnh thêm được nữa? Một phần câu trả lời nằm ở tự nhiên, phần còn lại nằm ở thiết bị.

## Hai chỗ mất cần tránh

Trong @fig:cmt-proof, một trạng thái có thể bị mất ở hai bước. Ở bước 2, nó không mất gì nếu $\lvert f\rangle$ và $\lvert g\rangle$ nằm trên một đường thẳng. Khi ấy $\lvert g\rangle$ bằng một số nhân với $\lvert f\rangle$. Ở bước 3, nó không mất gì nếu $z$ không có phần thực. Mà $z = \langle f\vert g\rangle$ bằng chính số ấy nhân với $\langle f\vert f\rangle$, nên số ấy phải thuần ảo. Viết nó là $i\gamma$, với $\gamma$ thực. Một trạng thái chạm tới giới hạn khi và chỉ khi
$$ \bigl(\hat{B} - \langle B\rangle\bigr)\,\lvert\psi\rangle = i\gamma\,\bigl(\hat{A} - \langle A\rangle\bigr)\,\lvert\psi\rangle . $$ {#eq:cmt-equality}
So độ dài hai vế, bạn được $\Delta B = |\gamma|\,\Delta A$. Vậy $\gamma$ cho biết trạng thái chia độ tản cho hai đại lượng như thế nào.

::: derivation der:cmt-gaussian (Các trạng thái có tích nhỏ nhất của vị trí và động lượng)
Lấy $x$ làm $A$ và $p$ làm $B$, và cho cả hai giá trị trung bình bằng không. Khi ấy @eq:cmt-equality là
$$ -i\hbar\,\frac{\mathrm{d}\psi}{\mathrm{d}x} = i\gamma\,x\,\psi , \qquad \text{hay} \qquad \psi' = -\frac{\gamma}{\hbar}\,x\,\psi . $$
Sai khác một thừa số, độ dốc bằng $-x$ nhân với chính hàm ấy. Bạn đã gặp nghiệm này ở trạng thái thấp nhất của dao động tử: $\psi$ tỉ lệ với $e^{-\gamma x^2/2\hbar}$. Nếu $\gamma$ âm thì hàm tăng mãi không dừng, nên $\gamma$ phải dương.

Bình phương của $\psi$ là $e^{-\gamma x^2/\hbar}$. Hãy so nó với $e^{-x^2/2s^2}$, hàm Gauss có độ tản $s$. Vậy $s^2 = \hbar/2\gamma$.

Nếu hai trung bình khác không, cái bướu đứng tại $\langle x\rangle$, và nó có thêm thừa số $e^{i\langle p\rangle x/\hbar}$, tức là sóng của động lượng trung bình.
:::

Vậy dấu bằng chỉ thuộc về hàm Gauss, không thuộc về hình dạng nào khác. Q1 đã nói điều này trong @thm:wpk-heisenberg, còn đây là lí do. @fig:cmt-least đặt nó cạnh hai trạng thái có chỗ mất. Trạng thái thứ hai có cùng cái bướu ấy, nhưng sóng của nó ngắn dần khi ra phía ngoài. Chỉ nhìn cái bướu thì bạn không thấy chỗ mất này. Trạng thái thứ ba có hai cái bướu.

::: figure fig:cmt-least {fig=q2-06-least width=1 interactive=cmt-states}
Ba trạng thái, tính theo đơn vị là một độ dài $\ell$. Ở trên là mật độ của vị trí cùng với phần thực của $\psi$ (nét mảnh), ở dưới là mật độ của động lượng theo đơn vị $\hbar/\ell$. Mỗi thanh dài bằng hai lần độ tản. (a) Một hàm Gauss. (b) Cùng cái bướu ấy, nhưng sóng ngắn dần khi ra phía ngoài. (c) Hai cái bướu. Trong hình động, bạn hãy tự nặn trạng thái và theo dõi tích.
:::

::: example ex:cmt-spin (Hai thành phần của một spin)
Ở Chương 9, spin của electron có ba thành phần với các toán tử $\hat{S}_x = \frac12\hbar\,\hat{B}$, $\hat{S}_y = \frac12\hbar\,\hat{C}$ và $\hat{S}_z = \frac12\hbar\,\hat{A}$. Đó là các bảng của @ex:cmt-crystals. Một electron ở trạng thái $(1, 0)$, tức là chắc chắn có $S_z = +\frac12\hbar$. $S_x$ và $S_y$ xác định đến mức nào?

*Giới hạn.* Làm như ở @eq:cmt-circle, bạn tìm được $[\hat{B}, \hat{C}] = 2i\hat{A}$. Vậy $[\hat{S}_x, \hat{S}_y] = i\hbar\,\hat{S}_z$, và ở trạng thái này
$$ \Delta S_x\,\Delta S_y \ge \tfrac12\hbar\,|\langle S_z\rangle| = \tfrac14\hbar^2 . $$ {#eq:cmt-spin}

*Độ tản.* $\hat{B}$ biến trạng thái thành $(0, 1)$, còn $\hat{C}$ biến nó thành $(0, i)$. Cả hai mũi tên đều vuông góc với trạng thái. Vậy cả hai trung bình bằng không, và cả hai độ tản bằng $\frac12\hbar$. Tích là $\frac14\hbar^2$, đúng ở giới hạn.

*Vì sao?* Mũi tên thứ hai bằng $i$ nhân mũi tên thứ nhất. Đó là @eq:cmt-equality với $\gamma = 1$. Một spin chắc chắn hướng lên thì, theo mọi phương vuông góc, cho kết quả cộng hay trừ với cơ hội ngang nhau.
:::

## Trạng thái nén

Không có gì ấn định con số $\gamma$. Hãy xét một hạt gắn vào lò xo, với độ dài $x_0$ của @eq:qho-length. Ở trạng thái thấp nhất, hai độ tản bằng nhau, nếu bạn đo $x$ theo đơn vị $x_0$ và đo $p$ theo đơn vị $\hbar/x_0$. Cả hai đều bằng 0,71. Bạn có thể làm một độ tản nhỏ đi, và độ tản kia sẽ lớn lên. Một trạng thái có một trong hai độ tản nhỏ hơn ở trạng thái thấp nhất gọi là **trạng thái nén**. Những trạng thái nén tốt nhất vẫn có tích bằng $\hbar/2$.

@fig:cmt-squeezed vẽ trạng thái như một mảng trong mặt phẳng của vị trí và động lượng. Cái bóng của mảng trên mỗi trục dài bằng hai lần độ tản. Với trạng thái thấp nhất, mảng là một đĩa tròn. Với trạng thái nén, nó là một hình elip dẹt có cùng diện tích. Thời gian làm nó quay, mỗi chu kì một vòng trọn. Vì vậy trạng thái nào lúc này hẹp thì sau một phần tư chu kì sẽ rộng, và sau nửa chu kì lại hẹp. Đó là kiểu "thở" của @eq:qho-breathing. Ở khoảng giữa, hình elip nằm nghiêng, và cả hai cái bóng đều lớn. Diện tích vẫn như cũ, nhưng tích của hai độ tản thì ở trên giới hạn.

::: figure fig:cmt-squeezed {fig=q2-06-squeezed width=1}
Hai trạng thái trên lò xo, vẽ thành những mảng trong mặt phẳng của vị trí và động lượng, theo đơn vị $x_0$ và $\hbar/x_0$. (a) Trạng thái thấp nhất. (b) Một trạng thái nén có độ tản của vị trí bằng một nửa. (c) Vẫn trạng thái ấy sau một phần tám chu kì. (d) Sau một phần tư chu kì. Các thanh là những cái bóng.
:::

::: example ex:cmt-squeezed-ion (Một ion bị nén)
Nhóm ở Boulder, những người đã tạo ra trạng thái kết hợp của @sec:qho-coherent, cũng đã nén ion berili của mình. Họ thấy *bình phương* của một độ tản nhỏ hơn ở trạng thái thấp nhất $40 \pm 10$ lần [@meekhof1996]. Ở trạng thái thấp nhất, vị trí có độ tản $\qty{7.1}{nm}$. Ion dao động với tần số $\qty{11.2}{MHz}$. Sóng hẹp lại đến đâu, và rộng ra đến đâu?

*Lúc hẹp.* Độ tản nhỏ đi $\sqrt{40} = 6{,}3$ lần. Vậy nó bằng $\qty{1.1}{nm}$.

*Lúc rộng.* Động lượng phải trả giá bằng thừa số 6,3. Sau một phần tư chu kì, động lượng đã thành vị trí, và $\Delta x$ bằng $6{,}3 \times \qty{7.1}{nm} = \qty{45}{nm}$. Việc ấy mất một phần tư của $\qty{89}{ns}$, tức là $\qty{22}{ns}$.

Sóng của một ion duy nhất "thở" giữa 1 và $\qty{45}{nm}$, 22 triệu lần trong mỗi giây.
:::

## Một chùm có thể mảnh đến đâu?

Bây giờ trở lại với các phân tử. Ta muốn chùm mảnh ở khe, và đến máy dò vẫn còn mảnh. Một phân tử xuất phát ở $x$ với động lượng $p$ thì sau thời gian $t$ ở tại $x + pt/m$. Với hạt tự do, điều này cũng đúng cho các toán tử, như Mục 6 sẽ chỉ ra. Vậy vị trí tại máy dò có toán tử $\hat{x}_t = \hat{x} + \hat{p}\,t/m$. Giao hoán tử của nó với vị trí tại khe chỉ cần một dòng, vì $\hat{x}$ giao hoán với chính nó:
$$ [\hat{x}, \hat{x}_t] = \frac{t}{m}\,[\hat{x}, \hat{p}] = \frac{i\hbar\,t}{m} , \qquad \text{nên} \qquad \Delta x\;\Delta x_t \ge \frac{\hbar\,t}{2m} . $$ {#eq:cmt-two-places}
Vị trí bây giờ và vị trí về sau không tương thích với nhau. Chùm càng mảnh ở khe thì ở máy dò nó càng phải rộng. Không thấu kính nào tránh được điều này. Thấu kính có thể gom chùm lại, nhưng khi ấy chùm phải rộng ở chỗ thấu kính. @fig:cmt-two-places vẽ ba chùm đều chạm tới giới hạn.

::: figure fig:cmt-two-places {fig=q2-06-two-places width=1}
Ba chùm C70 giữa một khe và một máy dò đặt sau khe $\qty{1.33}{m}$. Mỗi chùm là một bó sóng Gauss đi sang phải với tốc độ $\qty{200}{m/s}$. Dải màu rộng một độ tản về phía trên và một độ tản về phía dưới. (a) Hai đầu mảnh như nhau. (b) Mảnh hơn ở khe. (c) Mảnh hơn ở máy dò, như sau một thấu kính.
:::

::: example ex:cmt-thin-beam (Chùm C70 mảnh nhất)
Một phân tử C70 có khối lượng $\qty{1.39e-24}{kg}$. Ở $\qty{200}{m/s}$, bước sóng của nó là $h/mv = \qty{2.4}{pm}$. Một chùm có bề rộng ở khe bằng bề rộng ở cách đó $\qty{1.33}{m}$ thì có thể mảnh đến đâu?

*Thời gian.* Chuyến bay kéo dài $t = \qty{1.33}{m}/\qty{200}{m/s} = \qty{6.65}{ms}$.

*Giới hạn.* $\hbar t/2m = \qty{1.055e-34}{J.s} \times \qty{6.65e-3}{s}/\qty{2.79e-24}{kg} = \qty{2.5e-13}{m^2}$. Nếu hai độ tản bằng nhau, mỗi độ tản là căn bậc hai của số này, $\qty{0.50}{\micro m}$.

*So sánh.* Chùm đo được không lúc nào mảnh hơn $\qty{16.6}{\micro m}$ ở nửa chiều cao. Với hàm Gauss, bề rộng toàn phần ở nửa chiều cao bằng 2,35 độ tản, nên $\qty{0.50}{\micro m}$ ứng với $\qty{1.2}{\micro m}$. Chùm thật rộng gấp 14 lần như thế.
:::

## Cái khe làm gì?

Phần còn lại là do các khe và máy dò. Trước hết là chính cái khe. Sau khe, sóng có hai mép sắc, nên nó không phải là hàm Gauss. Hình nhiễu xạ $(\sin u/u)^2$ của nó có các đỉnh phụ chỉ giảm như $1/p^2$ (@eq:wpk-slit-pattern). Hãy nhân với $p^2$ rồi cộng lại, tổng sẽ tăng mãi không dừng. Vậy độ lệch chuẩn của động lượng là vô hạn. Hệ thức của @thm:cmt-robertson vẫn đúng, nhưng nó không cho bạn biết gì cả.

Vì thế nhóm ở Viên đo các bề rộng theo cách khác. Họ lấy cả bề rộng $a$ của khe làm $\Delta x$. Họ lấy khoảng từ giữa hình nhiễu xạ đến chỗ tối đầu tiên làm $\Delta p$, và khoảng ấy bằng $h/a$ (@eq:wpk-slit). Với hai bề rộng này, một sóng có
$$ a \cdot \frac{h}{a} = h . $$
Đây không phải là một giới hạn dưới. Đây là việc mà sóng làm sau một khe có mép sắc, và phép đo kiểm tra việc ấy. Ai lấy bề rộng toàn phần ở nửa chiều cao thì được $0{,}89\,h$ từ cùng hình nhiễu xạ này. Vậy trước khi so một con số với $\hbar/2$, hãy luôn hỏi đó là bề rộng nào.

Trên màn bạn thấy gì? Trước hết hãy lấy một chùm song song, @fig:cmt-slit. Sau một khe rộng, vệt rộng chừng bằng cái bóng của khe. Sau một khe hẹp, sóng loe ra, và ở nửa chiều cao vệt có bề rộng
$$ w \approx \frac{0.89\,\lambda L}{a} , $$ {#eq:cmt-beam}
trong đó $L$ là khoảng cách đến màn. Khe hẹp lại thì cái bóng nhỏ đi, còn độ loe của sóng lớn lên. Hai cái bằng nhau khi $a = \sqrt{0{,}89\,\lambda L}$. Với các phân tử này, $0{,}89\,\lambda L$ bằng $\qty{2.8}{\micro m^2}$, nên chuyện ấy xảy ra ở $\qty{1.7}{\micro m}$. Vệt mảnh nhất phải tìm ở gần khe này. Nếu cộng sóng một cách đầy đủ, bạn tìm được $\qty{1.1}{\micro m}$ sau một khe $\qty{3}{\micro m}$.

Vệt này mảnh hơn chính cái khe. Ở giữa vệt, sóng từ mọi phần của khe vẫn đến gần như cùng nhịp. Lệch sang bên một chút, chúng đã triệt tiêu nhau. Mọi máy ảnh lỗ kim đều dùng cỡ lỗ tốt nhất này.

::: figure fig:cmt-slit {fig=q2-06-slit width=1 interactive=cmt-slit}
Khe và vệt của nó, với một chùm C70 song song có tốc độ $\qty{200}{m/s}$ và một màn đặt cách $\qty{1.33}{m}$. Các cột xám là cái bóng của khe. (a) Khe $\qty{10}{\micro m}$. (b) Khe $\qty{3}{\micro m}$. (c) Khe $\qty{0.5}{\micro m}$. Trong hình động, bạn khép khe của thiết bị thật.
:::

Chùm thật không song song. Các phân tử của nó đến từ một khe thứ nhất rộng $\qty{10}{\micro m}$, và khe này in ảnh của chính nó qua khe thứ hai, rộng $10 \times 1{,}33/1{,}13 = \qty{11.8}{\micro m}$. Chùm laser phát hiện phân tử góp thêm $\qty{13.5}{\micro m}$. Gộp lại, chúng tạo thành một cái đáy $\qty{16}{\micro m}$. Bạn thấy nó ở phần nằm ngang của đường chấm chấm trong @fig:cmt-opening. Vậy phần đáy phẳng của thung lũng là của thiết bị. Khe thứ nhất hẹp hơn và chùm laser mảnh hơn sẽ hạ nó xuống.

Đoạn đi lên ở bên trái thì không phải của thiết bị. Với khe $\qty{0.067}{\micro m}$, sóng cho $2{,}8/0{,}067 = \qty{42}{\micro m}$. Đó đúng là bề rộng đo được. Không thiết bị tốt hơn nào làm cho chùm này mảnh đi.

::: check chk:cmt-least
1. Một bó sóng Gauss có $\gamma = \Delta p/\Delta x$. $\gamma$ thay đổi thế nào nếu bạn làm bó sóng hẹp đi một nửa?
2. Một trạng thái nén có $\Delta x = 0{,}35\,x_0$ và tích bằng $\hbar/2$. Sau một phần tư chu kì, hai độ tản bằng bao nhiêu?
3. Bạn tăng gấp đôi tốc độ của các phân tử. Khe tốt nhất cho một chùm song song thay đổi thế nào?
:::
