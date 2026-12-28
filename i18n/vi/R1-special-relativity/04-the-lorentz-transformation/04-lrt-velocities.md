---
title: Cộng vận tốc
source: content/R1-special-relativity/04-the-lorentz-transformation/04-lrt-velocities.md
source_hash: "edac7ff4"
translator: agent
reviewed_by: ""
---

Nếu biết vận tốc của một vật trong một hệ quy chiếu, thì trong một hệ quy chiếu khác vật ấy chuyển động nhanh đến đâu? @sec:lrt-matrix đã trả lời cho một vật mang theo một hệ quy chiếu, chẳng hạn tàu thăm dò của @fig:lrt-opening. Nhiều vật không mang theo hệ quy chiếu nào. Một viên đạn, một xung ánh sáng hay dòng nước trong ống đều có vận tốc, và ta cần quy tắc cho chúng. Mục này đọc ra quy tắc ấy từ phép biến đổi của các hiệu tọa độ.

## Vận tốc của một vật trong hai hệ quy chiếu

Cho hệ quy chiếu $S'$ chuyển động dọc theo trục $x$ của $S$ với tốc độ $v$, như trong @sec:lrt-derivation. Một vật chuyển động dọc theo cùng trục ấy với vận tốc không đổi $u'$, đo bằng thước và đồng hồ của $S'$. Ta cần tìm vận tốc $u$ của nó trong $S$.

::: derivation der:lrt-add (Vận tốc của một vật trong $S$)
Lấy hai sự kiện trên đường đi của vật, chẳng hạn hai tiếng tích tắc của một đồng hồ mà vật mang theo. Trong $S'$ chúng cách nhau $\Delta x'$ về vị trí và $\Delta t'$ về thời gian. Vật đi hết quãng đường ấy trong khoảng thời gian ấy, nên

$$
\Delta x' = u'\,\Delta t' .
$$

Quy tắc đi ngược về $S$ là @eq:lrt-differences với $v$ thay bằng $-v$. Thay $\Delta x' = u'\,\Delta t'$ vào cả hai dòng:

$$
\Delta x = \gamma\,(\Delta x' + v\,\Delta t') = \gamma\,(u' + v)\,\Delta t' ,
$$

$$
\Delta t = \gamma\left(\Delta t' + \frac{v\,\Delta x'}{c^2}\right) = \gamma\left(1 + \frac{u'v}{c^2}\right)\Delta t' .
$$

Vận tốc trong $S$ là tỉ số $\Delta x/\Delta t$. Thừa số $\gamma\,\Delta t'$ có mặt ở cả hai dòng nên triệt tiêu:

$$
u = \frac{u' + v}{1 + u'v/c^2} .
$$ {#eq:lrt-add}
:::

Quy tắc này được gọi là **công thức cộng vận tốc tương đối tính**. Tử số là tổng Galilei của @eq:gal-velocity. Mẫu số đến từ số hạng thứ hai của dòng thời gian, tức độ trễ của các đồng hồ của $S'$ khi nhìn từ $S$. Các hệ số $\gamma$ của sự giãn thời gian và sự co độ dài triệt tiêu nhau, còn độ trễ thì không.

Muốn đi theo chiều ngược lại, hãy giải @eq:lrt-add để tìm $u'$. Kết quả là

$$
u' = \frac{u - v}{1 - uv/c^2} ,
$$ {#eq:lrt-add-inverse}

tức cũng quy tắc ấy với $-v$ thay cho $v$, đúng như nguyên lí tương đối đòi hỏi.

Khi đo tốc độ theo đơn vị $c$, quy tắc có dạng $\beta_u = (\beta_{u'} + \beta)/(1 + \beta_{u'}\beta)$. Đó chính là @eq:lrt-two-boosts với các tên gọi mới. Một vật chuyển động với vận tốc không đổi thì đứng yên trong một hệ quy chiếu quán tính nào đó, nên hai quy tắc phải trùng nhau. Cách suy ra mới không cần đến hệ quy chiếu của vật, và nó đúng cả cho một xung ánh sáng, vốn không có hệ quy chiếu nghỉ.

Ở các tốc độ thường ngày, mẫu số bằng 1 tới rất nhiều chữ số. Một hành khách đi về phía trước với tốc độ \qty{1.5}{m/s} trên một máy bay bay với tốc độ \qty{250}{m/s}. Khi đó $u'v/c^2 = 1{,}5 \times 250/(2{,}998 \times 10^8)^2 = 4{,}2 \times 10^{-15}$. Tổng Galilei \qty{251.5}{m/s} chỉ lớn hơn giá trị đúng cỡ bốn phần $10^{15}$, thấp hơn rất xa mọi thứ mà một đồng hồ tốc độ có thể hiện ra. @fig:lrt-add so sánh hai quy tắc ở mọi tốc độ.

::: figure fig:lrt-add {fig=r1-04-add width=1 interactive=lrt-add}
Công thức cộng vận tốc tương đối tính so với tổng Galilei. (a) Cộng hai tốc độ bằng nhau $\beta_1 = \beta_2$. Tổng Galilei (nét đứt) vượt $c$ tại $\beta_1 = 0{,}5$; tổng tương đối tính luôn nhỏ hơn $c$. (b) Một vật chuyển động với vận tốc $u'$ trong một tên lửa chuyển động với tốc độ $0{,}6c$. Vận tốc $u$ của vật đối với Trái Đất chạy từ $-c$ tới $c$ khi $u'$ chạy từ $-c$ tới $c$.
:::

## Tốc độ ánh sáng là một giới hạn

Theo tiên đề thứ hai, ánh sáng có tốc độ $c$ trong mọi hệ quy chiếu. Quy tắc phải giữ được tính chất này, và nó giữ được. Thay $u' = c$ vào @eq:lrt-add:

$$
u = \frac{c + v}{1 + v/c} = \frac{c\,(1 + v/c)}{1 + v/c} = c .
$$

Một xung ánh sáng phát về phía trước từ tên lửa cũng chuyển động với tốc độ $c$ đối với Trái Đất, dù $v$ bằng bao nhiêu. Phát về phía sau, với $u' = -c$, phép tính y hệt cho $u = -c$.

Hai tốc độ nhỏ hơn $c$ cộng lại cho một tốc độ nhỏ hơn $c$. Đặt $\beta_1 = u'/c$ và $\beta_2 = v/c$, cả hai nằm giữa $-1$ và $1$, và đặt $\beta_u = u/c$. Khi đó

$$
1 - \beta_u = \frac{1 + \beta_1\beta_2 - \beta_1 - \beta_2}{1 + \beta_1\beta_2} = \frac{(1 - \beta_1)(1 - \beta_2)}{1 + \beta_1\beta_2} .
$$ {#eq:lrt-add-limit}

Mỗi thừa số ở tử số đều dương, và mẫu số cũng dương vì $|\beta_1\beta_2| < 1$. Vậy $\beta_u < 1$. Các bước y hệt với $1 + \beta_u$ cho $(1 + \beta_1)(1 + \beta_2)/(1 + \beta_1\beta_2)$, cũng là một số dương, nên $\beta_u > -1$. Dù cộng bao nhiêu lần các tốc độ nhỏ hơn $c$, kết quả vẫn nhỏ hơn $c$ (@fig:lrt-add).

::: example ex:lrt-probe (Tàu thăm dò và tàu thăm dò thứ hai)
*Bài toán.* Tên lửa của @fig:lrt-opening chuyển động với tốc độ $0{,}6c$ đối với Trái Đất và phóng một tàu thăm dò về phía trước với tốc độ $0{,}6c$. Tàu thăm dò này lại phóng một tàu thăm dò thứ hai về phía trước với tốc độ $0{,}6c$, đo bởi tàu thăm dò thứ nhất. Mỗi tàu thăm dò chuyển động nhanh đến đâu đối với Trái Đất?

*Lời giải.* Theo @eq:lrt-add với $u' = 0{,}6c$ và $v = 0{,}6c$, tàu thăm dò thứ nhất chuyển động với tốc độ

$$
u_1 = \frac{0.6c + 0.6c}{1 + 0.36} = \frac{1.2c}{1.36} = 0.882c .
$$

Với tàu thăm dò thứ hai, tàu thăm dò thứ nhất đóng vai tên lửa, nên $v = 0{,}882c$ và $u' = 0{,}6c$:

$$
u_2 = \frac{0.6c + 0.882c}{1 + 0.6 \times 0.8824} = \frac{1.482c}{1.529} = 0.969c .
$$

Quy tắc Galilei sẽ cho $1{,}2c$ và $1{,}8c$.

*Kiểm tra.* Theo @eq:lrt-add-limit, $1 - 0{,}882 = 0{,}4 \times 0{,}4/1{,}36 = 0{,}118$, khớp với đáp số thứ nhất.
:::

## Vận tốc theo phương ngang

Một vật không nhất thiết chuyển động dọc theo đường của phép chuyển hệ. Cho vật chuyển động trong $S'$ với thành phần $u'_x$ dọc theo $x'$ và $u'_y$ dọc theo $y'$. Theo @eq:lrt-boost, khoảng cách theo phương ngang như nhau trong cả hai hệ quy chiếu. Khoảng thời gian giữa hai sự kiện trên đường đi thì không.

::: derivation der:lrt-add-across (Thành phần theo phương ngang)
Lấy hai sự kiện trên đường đi của vật, với $\Delta x' = u'_x\,\Delta t'$ và $\Delta y' = u'_y\,\Delta t'$. Dòng dọc theo chuyển động giống như trong @der:lrt-add, và nó cho @eq:lrt-add đối với $u_x$, với $u'_x$ thay cho $u'$. Dòng thời gian cho

$$
\Delta t = \gamma\left(1 + \frac{u'_x v}{c^2}\right)\Delta t' .
$$

Dòng theo phương ngang là $\Delta y = \Delta y' = u'_y\,\Delta t'$. Chia nó cho $\Delta t$:

$$
u_x = \frac{u'_x + v}{1 + u'_x v/c^2}, \qquad u_y = \frac{u'_y}{\gamma\,(1 + u'_x v/c^2)} .
$$ {#eq:lrt-add-across}
:::

Vận tốc theo phương ngang thay đổi, dù khoảng cách theo phương ngang không đổi. Vật đi hết cùng một $\Delta y$ trong cả hai hệ quy chiếu, nhưng khoảng thời gian giữa hai sự kiện trong $S$ dài hơn. Khi $u'_x = 0$, đây chính là sự giãn thời gian, và vận tốc theo phương ngang giảm đi $\gamma$ lần.

Đồng hồ ánh sáng của @sec:pst-light-clock là một phép thử. Trong hệ quy chiếu của chính nó, ánh sáng đi thẳng lên, với $u'_x = 0$ và $u'_y = c$. Theo @eq:lrt-add-across, trên sân ga nó có $u_x = v$ và $u_y = c/\gamma$. Tốc độ của nó ở đó là

$$
\sqrt{u_x^2 + u_y^2} = \sqrt{v^2 + c^2\left(1 - \frac{v^2}{c^2}\right)} = c ,
$$

đúng như tiên đề thứ hai đòi hỏi. Đường đi xiên của @sec:pst-light-clock suy ra được từ quy tắc này.

::: example ex:lrt-sideways-probe (Tàu thăm dò phóng sang ngang)
*Bài toán.* Tên lửa của @fig:lrt-opening, chuyển động với tốc độ $0{,}6c$, phóng một tàu thăm dò với tốc độ $0{,}6c$ theo phương vuông góc với chuyển động của nó, trong hệ quy chiếu của chính nó. Hãy tìm vận tốc của tàu thăm dò đối với Trái Đất.

*Lời giải.* Ở đây $u'_x = 0$, $u'_y = 0{,}6c$ và $\gamma = 1{,}25$. Theo @eq:lrt-add-across, $u_x = 0{,}6c$ và $u_y = 0{,}6c/1{,}25 = 0{,}48c$ (@fig:lrt-across). Tốc độ là $\sqrt{0{,}36 + 0{,}2304}\,c = \sqrt{0{,}5904}\,c = 0{,}768c$. Đường đi hợp với đường của tên lửa một góc $\arctan(0{,}48/0{,}6) = 38{,}7^\circ$.

*Kiểm tra.* Quy tắc Galilei giữ nguyên $u_y = 0{,}6c$ và cho tốc độ $0{,}849c$ ở góc $45^\circ$. Ở đây cả hai đáp số đều nhỏ hơn $c$, nhưng chỉ đáp số tương đối tính vượt qua được phép thử đồng hồ ánh sáng.
:::

::: figure fig:lrt-across {fig=r1-04-across width=1}
Tàu thăm dò của @ex:lrt-sideways-probe. (a) Trong hệ quy chiếu của tên lửa, tàu thăm dò rời đi với tốc độ $0{,}6c$ theo phương vuông góc. (b) Đối với Trái Đất, nó có $0{,}6c$ dọc theo đường bay và $0{,}48c$ theo phương ngang, nên nó chuyển động với tốc độ $0{,}768c$ ở góc $38{,}7^\circ$. Quy tắc Galilei (nét đứt) giữ nguyên $0{,}6c$ theo phương ngang.
:::

::: check chk:lrt-velocities
1. Một tên lửa chuyển động với tốc độ $0{,}5c$ phóng một tàu thăm dò về phía sau với tốc độ $0{,}5c$ trong hệ quy chiếu của nó. Đối với Trái Đất, tàu thăm dò chuyển động nhanh đến đâu?
2. Một con tàu chuyển động với tốc độ $0{,}8c$ phát một xung ánh sáng về phía trước. Hãy tìm tốc độ của xung đối với Trái Đất từ @eq:lrt-add.
3. Dùng @eq:lrt-add-limit để tìm $1 - \beta_u$ khi cộng hai tốc độ $0{,}9c$.
4. Một tên lửa chuyển động với tốc độ $0{,}8c$ thả một hòn đá đứng yên trong hệ quy chiếu của nó, nên $u'_x = u'_y = 0$. Hãy tìm $u_x$ và $u_y$.
:::
