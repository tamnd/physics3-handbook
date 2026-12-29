---
title: Vật quay như thế nào
source: content/M3-analytical-mechanics/07-rigid-bodies/01-rgd-angular-velocity.md
source_hash: "7b83486e"
translator: agent:m1ch12
reviewed_by: ""
---

Chiếc điện thoại được tung lên bay theo một parabol trong khi quay, và mỗi điểm của nó chuyển động theo cách riêng. Một góc máy có thể đi vài mét mỗi giây trong khi tâm gần như đứng yên ở đỉnh đường bay. Dẫu vậy, điện thoại là vật rắn. Vậy các vận tốc ấy khớp với nhau ra sao? Mục này chỉ ra rằng sáu con số xác định vị trí của một vật rắn. Khi đó một vectơ duy nhất, vận tốc góc, cho phần quay của mọi vận tốc cùng một lúc.

## Sáu con số

[[rigid-body|Vật rắn]] có sáu bậc tự do (@sec:cns-degrees-of-freedom). Ba bậc cho vị trí của một điểm trên vật, và ba bậc cho cách vật bị xoay. Chọn một điểm $C$ của vật, thường là khối tâm. Rồi chọn ba trục vuông góc với nhau, gắn chặt vào vật và quay cùng vật. Mỗi điểm của vật có tọa độ $\mathbf{s}$ cố định trong hệ trục gắn với vật này. Trong hệ trục của căn phòng, vị trí của điểm ấy là

$$ \mathbf{r} = \mathbf{r}_C + \mathsf{R}\,\mathbf{s} , $$ {#eq:rgd-place}

trong đó $\mathsf{R}$ là ma trận quay đưa các trục của vật về các trục của phòng. Các cột của nó là ba trục của vật, viết theo tọa độ của phòng. Chúng là các vectơ đơn vị vuông góc với nhau, nên $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{1}$, và chúng vẫn là một bộ ba thuận, nên $\det\mathsf{R} = 1$. Chín phần tử của $\mathsf{R}$ phải thỏa sáu điều kiện: ba về độ dài và ba về góc vuông. Như vậy còn ba con số cho phép quay và ba cho $\mathbf{r}_C$, tổng cộng sáu.

Chọn ba con số của phép quay thế nào là tùy ý. Chương 8 dùng ba góc Euler. Để tính vận tốc thì không cần góc nào cả.

## Vận tốc góc

Lấy đạo hàm theo thời gian của @eq:rgd-place. Tọa độ $\mathbf{s}$ cố định, nên $\dot{\mathbf{r}} = \dot{\mathbf{r}}_C + \dot{\mathsf{R}}\,\mathbf{s}$. Viết $\mathbf{s} = \mathsf{R}^\mathsf{T}(\mathbf{r} - \mathbf{r}_C)$, vận tốc của điểm trở thành

$$ \mathbf{v} = \mathbf{v}_C + \mathsf{W}(\mathbf{r} - \mathbf{r}_C) , \qquad \mathsf{W} = \dot{\mathsf{R}}\,\mathsf{R}^\mathsf{T} . $$

Ma trận $\mathsf{W}$ có một dạng đặc biệt, và dạng ấy chính là mấu chốt.

::: derivation der:rgd-omega (Phần quay của vận tốc là một tích có hướng)
Lấy đạo hàm theo thời gian của $\mathsf{R}\mathsf{R}^\mathsf{T} = \mathsf{1}$. Ta được $\dot{\mathsf{R}}\mathsf{R}^\mathsf{T} + \mathsf{R}\dot{\mathsf{R}}^\mathsf{T} = 0$, tức là $\mathsf{W} + \mathsf{W}^\mathsf{T} = 0$. Vậy $\mathsf{W}$ phản đối xứng. Đường chéo của nó bằng không, và các phần tử dưới đường chéo bằng các phần tử phía trên đổi dấu. Chỉ còn lại ba con số. Gọi chúng là $\omega_1$, $\omega_2$, $\omega_3$ và đặt chúng như sau
$$ \mathsf{W} = \begin{pmatrix} 0 & -\omega_3 & \omega_2 \\ \omega_3 & 0 & -\omega_1 \\ -\omega_2 & \omega_1 & 0 \end{pmatrix} . $$
Nhân $\mathsf{W}\mathbf{x}$ ra với một vectơ $\mathbf{x}$ bất kì. Phần tử thứ nhất là $\omega_2x_3 - \omega_3x_2$, đúng bằng thành phần thứ nhất của $\boldsymbol\omega\times\mathbf{x}$, và hai phần tử kia cũng vậy. Vậy $\mathsf{W}\mathbf{x} = \boldsymbol\omega\times\mathbf{x}$ với mọi $\mathbf{x}$.
:::

Vectơ $\boldsymbol\omega$ là vận tốc góc của vật, và mọi điểm của vật chuyển động với

$$ \mathbf{v} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C) . $$ {#eq:rgd-velocity}

Số hạng thứ nhất như nhau với mọi điểm. Số hạng thứ hai là một phép quay quanh trục đi qua $C$ dọc theo $\boldsymbol\omega$, với tốc độ góc $\lvert\boldsymbol\omega\rvert$ (@fig:rgd-velocity (a)). Với phép quay quanh trục cố định $z$ một góc $\varphi(t)$, ma trận $\mathsf{W}$ chỉ có các phần tử $\mp\dot\varphi$ ở góc của nó, nên $\boldsymbol\omega = (0, 0, \dot\varphi)$. Một điểm cách trục $\rho$ khi đó có tốc độ $\dot\varphi\rho$, đó là quy tắc $v = \omega r$ của M1 (@eq:v-omega-r).

Vectơ $\boldsymbol\omega$ thuộc về vật, không thuộc về điểm $C$. Lấy một điểm khác $C'$ của vật. Theo @eq:rgd-velocity, điểm ấy chuyển động với $\mathbf{v}_{C'} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r}_{C'} - \mathbf{r}_C)$. Thay vào $\mathbf{v}_{C'} + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_{C'})$, các số hạng chứa $\mathbf{r}_{C'}$ triệt tiêu. Phần còn lại lại là @eq:rgd-velocity, với cùng $\boldsymbol\omega$. Đổi điểm thì số hạng thứ nhất đổi, còn vận tốc góc giữ nguyên.

## Các vận tốc góc cộng được

Vật thường quay bên trong một thứ cũng đang quay: bánh xe trên ô tô vào khúc cua, con quay hồi chuyển đặt trên một bàn xoay. Cho khung quay theo $\mathsf{R}_\mathrm{f}(t)$ và vật quay trong khung theo $\mathsf{R}_\mathrm{b}(t)$, sao cho $\mathsf{R} = \mathsf{R}_\mathrm{f}\mathsf{R}_\mathrm{b}$. Khi đó

$$ \dot{\mathsf{R}}\mathsf{R}^\mathsf{T} = \dot{\mathsf{R}}_\mathrm{f}\mathsf{R}_\mathrm{f}^\mathsf{T} + \mathsf{R}_\mathrm{f}\bigl(\dot{\mathsf{R}}_\mathrm{b}\mathsf{R}_\mathrm{b}^\mathsf{T}\bigr)\mathsf{R}_\mathrm{f}^\mathsf{T} . $$

Số hạng thứ nhất là vận tốc góc $\boldsymbol\Omega$ của khung. Số hạng thứ hai là vận tốc góc của vật trong khung, viết theo các trục của phòng. Vậy hai vận tốc góc cộng như vectơ, $\boldsymbol\omega = \boldsymbol\Omega + \boldsymbol\omega_\mathrm{rel}$. M1 đã dùng cùng quy tắc ấy cho một điểm trong hệ quy chiếu quay, $\mathbf{v} = \mathbf{v}' + \boldsymbol\Omega\times\mathbf{r}$ (@eq:rotating-velocity). Các phép quay hữu hạn không cộng như vậy, vì hai phép quay quanh hai trục khác nhau cho kết quả khác nhau khi đổi thứ tự. Tốc độ quay thì cộng được, vì trong một khoảng thời gian ngắn mỗi phép quay đều nhỏ.

::: figure fig:rgd-velocity {fig=m3-07-velocity width=1}
(a) Vận tốc của bốn điểm trên chiếc điện thoại đang bay. Mỗi vận tốc là vận tốc $\mathbf{v}_C$ của tâm cộng với phần quay $\boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C)$, phần này tăng theo khoảng cách tới trục. (b) Một bánh xe bán kính \qty{0.30}{m} lăn với \qty{15}{m/s} trên khúc cua bán kính \qty{50}{m}, nhìn từ phía sau. Vận tốc góc của nó là sự quay dọc theo trục bánh cộng với sự quay chậm quanh trục thẳng đứng của khúc cua. Các điểm của bánh xe đứng yên ở thời điểm này nằm trên đường đứt nét. Đường ấy chạy từ điểm tiếp xúc tới trục của khúc cua, ở độ cao của moay ơ.
:::

::: example ex:rgd-wheel (Bánh xe trên khúc cua)
*Bài toán.* Một ô tô chạy với $v = \qty{15}{m/s}$ trên khúc cua bán kính $\rho = \qty{50}{m}$ rẽ trái. Một bánh xe có bán kính $r = \qty{0.30}{m}$ và lăn không trượt. Tìm vận tốc góc của bánh xe và vận tốc của điểm cao nhất trên bánh. Những điểm nào của bánh đứng yên ở thời điểm này?

*Ước lượng.* Bánh xe quay với $v/r = \qty{50}{rad/s}$, còn ô tô quay với $v/\rho = \qty{0.30}{rad/s}$. Sự quay của ô tô nhỏ, nên $\boldsymbol\omega$ gần như nằm dọc theo trục bánh.

*Lời giải.* Lấy $x$ hướng về phía trước, $y$ sang trái, về phía tâm khúc cua, và $z$ hướng lên, với gốc tại điểm tiếp xúc. Sự quay của bánh là $(0, v/r, 0)$: với dấu này, đáy bánh chuyển động lùi so với moay ơ. Ô tô rẽ trái quanh phương thẳng đứng, với $(0, 0, v/\rho)$. Cộng lại, ta được
$$ \boldsymbol\omega = \Bigl(0, \frac{v}{r}, \frac{v}{\rho}\Bigr) = (0, 50, 0.30)\,\unit{rad/s} . $$
Vectơ này chếch lên trên trục bánh một góc $\arctan(0{,}30/50) = 0{,}34^\circ$. Lấy điểm tiếp xúc làm $C$. Điểm ấy đứng yên, nên $\mathbf{v}_C = \mathbf{0}$, và điểm cao nhất tại $(0, 0, 2r)$ chuyển động với
$$ \boldsymbol\omega\times(0, 0, 2r) = \Bigl(\frac{v}{r}\,2r, 0, 0\Bigr) = (30, 0, 0)\,\unit{m/s} , $$
gấp đôi tốc độ của ô tô. Một điểm đứng yên khi $\boldsymbol\omega\times\mathbf{r} = \mathbf{0}$, tức là khi $\mathbf{r}$ nằm dọc theo $\boldsymbol\omega$. Các điểm ấy tạo thành đường thẳng qua điểm tiếp xúc dọc theo $\boldsymbol\omega$. Đường này lên cao $r/\rho$ trên mỗi đơn vị theo phương ngang. Vì vậy nó gặp trục của khúc cua, cách \qty{50}{m} về bên trái, ở độ cao $\rho\times r/\rho = r$, đúng độ cao của moay ơ (@fig:rgd-velocity).

*Kiểm tra.* Moay ơ tại $(0, 0, r)$ chuyển động với $\boldsymbol\omega\times(0, 0, r) = (v, 0, 0)$, đúng tốc độ của ô tô. Trên đường thẳng, $\rho \to \infty$, đường các điểm đứng yên nằm dọc mặt đất và vận tốc góc nằm dọc trục bánh, như trong M1 (@sec:rolling). Đơn vị: $\unit{rad/s}\times\unit{m} = \unit{m/s}$.
:::

## Định lí Chasles

Điểm $C$ trong @eq:rgd-velocity có thể là điểm bất kì. Có cách chọn làm chuyển động trông đơn giản hơn cách khác, và có một cách chọn làm nó đơn giản nhất. Tách $\mathbf{v}_C$ thành một phần dọc theo $\boldsymbol\omega$ và một phần vuông góc với nó. Phần vuông góc luôn có thể bỏ đi nhờ chọn $C$ khéo hơn. Chuyển từ $C$ sang điểm $P$ với

$$ \mathbf{r}_P - \mathbf{r}_C = \frac{\boldsymbol\omega\times\mathbf{v}_C}{\omega^2} . $$

Theo @eq:rgd-velocity, $P$ chuyển động với $\mathbf{v}_C + \boldsymbol\omega\times(\boldsymbol\omega\times\mathbf{v}_C)/\omega^2$. Tích có hướng kép bằng $\boldsymbol\omega(\boldsymbol\omega\cdot\mathbf{v}_C) - \omega^2\mathbf{v}_C$, nên $\mathbf{v}_P = \boldsymbol\omega(\boldsymbol\omega\cdot\mathbf{v}_C)/\omega^2$, nằm dọc theo $\boldsymbol\omega$. Mọi điểm trên đường thẳng qua $P$ dọc theo $\boldsymbol\omega$ chuyển động với cùng vận tốc ấy. Khi đó cả vật chuyển động như một con vít.

::: theorem thm:rgd-chasles (Định lí Chasles)
Tại mỗi thời điểm, chuyển động của vật rắn là một phép quay quanh một đường thẳng, gọi là trục vít, kèm theo một phép trượt dọc theo đường ấy. Phép trượt có tốc độ $\boldsymbol\omega\cdot\mathbf{v}_C/\omega$, như nhau với mọi cách chọn $C$.
:::

Đây là **định lí Chasles**. Tỉ số giữa trượt và quay, $p = \boldsymbol\omega\cdot\mathbf{v}_C/\omega^2$, là bước vít, tức quãng đường con vít tiến được sau một radian. Với một vật chuyển động trong một mặt phẳng, như bánh xe trên đường thẳng, $\mathbf{v}_C$ vuông góc với $\boldsymbol\omega$ và bước vít bằng không. Khi đó trục vít là đường các điểm đứng yên, tức đường đi qua điểm tiếp xúc. Chiếc điện thoại ở đỉnh đường bay có $\mathbf{v}_\mathrm{cm} = \mathbf{0}$, và trục vít của nó đi qua khối tâm. Trên đường bay lên, tâm của nó đi lên trong khi máy quay quanh một trục nằm ngang. Khi đó trục vít nằm lệch sang một bên của tâm.

::: check chk:rgd-angular-velocity
1. Một vật quay với $\boldsymbol\omega = (0, 0, 2)\,\unit{rad/s}$ quanh gốc tọa độ. Tìm vận tốc của điểm $(0{,}5; 0; 0{,}3)$, tính bằng mét, và giải thích vì sao độ cao của điểm không đóng góp.
2. Trong @ex:rgd-wheel, vận tốc của điểm trên bánh xe ở độ cao moay ơ, phía trước, là bao nhiêu?
3. Hai phép quay quanh hai trục khác nhau cho kết quả khác nhau khi đổi thứ tự. Hãy chứng tỏ điều đó bằng một cuốn sách: quay nó $90^\circ$ quanh một trục thẳng đứng rồi quanh một trục nằm ngang, sau đó làm theo thứ tự ngược lại.
:::
