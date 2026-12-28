---
title: Những gì không đổi
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/06-cmt-conserved.md
source_hash: "1ac76f2d"
translator: agent
reviewed_by: ""
---

Một giá trị trung bình thuộc về một trạng thái, mà trạng thái thì biến đổi theo thời gian. Vậy giá trị trung bình cũng biến đổi, ít nhất là nói chung. Trong mục này bạn sẽ thấy nhịp biến đổi của nó là một giao hoán tử với $\hat{H}$. Từ đó cơ học Newton trở lại, và bạn biết ngay những đại lượng nào không bao giờ thay đổi.

## Nhịp biến đổi của một giá trị trung bình

::: derivation der:cmt-rate (Một giá trị trung bình biến đổi nhanh bao nhiêu?)
Trong $\langle A\rangle = \langle\psi\vert\hat{A}\vert\psi\rangle$, trạng thái có mặt hai lần, ở bên trái và ở bên phải. Phương trình Schrödinger @eq:brk-time cho biến thiên của cả hai:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\lvert\psi\rangle = -\frac{i}{\hbar}\,\hat{H}\,\lvert\psi\rangle , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\,\langle\psi\rvert = +\frac{i}{\hbar}\,\langle\psi\rvert\,\hat{H} . $$
Trong bra mọi số đều có dấu sao, nên chữ $i$ của nó đổi dấu. Bây giờ dùng quy tắc cho một tích:
$$ \frac{\mathrm{d}\langle A\rangle}{\mathrm{d}t} = \frac{i}{\hbar}\,\langle\psi\vert\hat{H}\hat{A}\vert\psi\rangle - \frac{i}{\hbar}\,\langle\psi\vert\hat{A}\hat{H}\vert\psi\rangle . $$
Trong số hạng thứ nhất, $\hat{H}$ đứng bên trái $\hat{A}$, trong số hạng thứ hai thì đứng bên phải.
:::

Hai số hạng làm thành một giao hoán tử:
$$ \frac{\mathrm{d}\langle A\rangle}{\mathrm{d}t} = \frac{i}{\hbar}\,\bigl\langle[\hat{H}, \hat{A}]\bigr\rangle . $$ {#eq:cmt-rate}
Công thức này đúng cho mọi đại lượng quan sát được mà toán tử của nó không chứa thời gian.

Hãy thử với vị trí và động lượng. Các giao hoán tử đã có sẵn trong @eq:cmt-energy, và $i \cdot (-i) = 1$:
$$ \frac{\mathrm{d}\langle x\rangle}{\mathrm{d}t} = \frac{\langle p\rangle}{m} , \qquad \frac{\mathrm{d}\langle p\rangle}{\mathrm{d}t} = -\langle U'(x)\rangle . $$
Đó là hai định luật của Ehrenfest, @eq:wfn-ehrenfest. Ở Chương 1, chúng tốn cả một trang tích phân. Bây giờ chúng chỉ còn hai dòng. Cơ học Newton đi ra từ các giao hoán tử như thế đấy.

## Để cho toán tử chuyển động

Trong @eq:brk-evolution, toán tử $\hat{U}(t)$ đưa trạng thái từ lúc 0 đến lúc $t$. Đặt nó vào giá trị trung bình:
$$ \langle A\rangle_t = \langle\psi(0)\rvert\;\hat{U}^\dagger(t)\,\hat{A}\,\hat{U}(t)\;\lvert\psi(0)\rangle . $$
Vế phải có thể đọc theo hai cách. Hoặc trạng thái chuyển động còn toán tử đứng yên, hoặc trạng thái đứng yên còn toán tử chuyển động, thành $\hat{A}_t = \hat{U}^\dagger\hat{A}\,\hat{U}$. Không phép đo nào phân biệt được hai cách đọc. Cách thứ nhất là của Schrödinger, cách thứ hai là của Heisenberg.

Theo cách đọc thứ hai, các toán tử tuân theo những phương trình chuyển động giống như của Newton. Hãy lấy một hạt tự do. $\hat{H} = \hat{p}^2/2m$ của nó giao hoán với $\hat{p}$, nên toán tử động lượng giữ nguyên. Toán tử vị trí thay đổi đều với tốc độ $\hat{p}/m$. Vậy
$$ \hat{p}_t = \hat{p} , \qquad \hat{x}_t = \hat{x} + \frac{t}{m}\,\hat{p} . $$ {#eq:cmt-free-motion}
Đó là quy tắc mà mục trước đã dùng cho chùm phân tử. Từ nó bạn tìm được bề rộng của mọi bó sóng tự do.

::: example ex:cmt-spreading (Một electron được thả khỏi hộp)
Một electron ở trạng thái thấp nhất của một chiếc hộp rộng $\qty{1.0}{nm}$. Đột nhiên các vách biến mất. Sau $\qty{1.0}{fs}$, bó sóng của nó rộng bao nhiêu?

*Bình phương.* Theo @eq:cmt-free-motion, bình phương của vị trí là
$$ \hat{x}_t^2 = \hat{x}^2 + \frac{t}{m}\,(\hat{x}\hat{p} + \hat{p}\hat{x}) + \frac{t^2}{m^2}\,\hat{p}^2 . $$
Lấy trung bình, và đo $x$ từ giữa hộp. Trạng thái là thực, nên số hạng ở giữa có trung bình bằng không. Cả $\langle x\rangle$ và $\langle p\rangle$ cũng bằng không. Còn lại là
$$ (\Delta x_t)^2 = (\Delta x)^2 + \Bigl(\frac{\Delta p\,t}{m}\Bigr)^2 . $$ {#eq:cmt-spreading}

*Các con số.* Từ @ex:cmt-box-product, bạn biết $\Delta x = 0{,}181\,a = \qty{0.18}{nm}$ và $\Delta p = \pi\hbar/a$. Vậy $\Delta p/m = \qty{3.64e5}{m/s}$, và trong $\qty{1.0}{fs}$ nó cho $\qty{0.36}{nm}$. Căn bậc hai của $0{,}18^2 + 0{,}36^2$ là 0,41.

Bó sóng rộng $\qty{0.41}{nm}$, hơn gấp đôi lúc đầu. Ta không phải tính một sóng nào. Phương trình này đúng cho mọi hình dạng thực, và với hàm Gauss nó cho lại @eq:wfn-doubling.
:::

## Những đại lượng được giữ nguyên

Nếu $\hat{A}$ giao hoán với $\hat{H}$ thì sao? Khi ấy vế phải của @eq:cmt-rate bằng không ở *mọi* trạng thái. Giá trị trung bình không đổi, dù trạng thái làm gì đi nữa. Và không chỉ trung bình được giữ nguyên. Nếu $\hat{A}$ giao hoán với $\hat{H}$, thì mọi hàm của $\hat{A}$ cũng vậy, và phép chiếu lên từng giá trị của nó cũng vậy. Vì thế từng xác suất một đều không đổi. Nếu hôm nay bạn được giá trị $a$, thì ngày mai bạn cũng được giá trị ấy. Ta nói đại lượng như thế *được bảo toàn*.

- Năng lượng luôn được bảo toàn khi bên ngoài không có gì thay đổi, vì $[\hat{H}, \hat{H}] = 0$. Ở mọi trạng thái, mỗi năng lượng giữ mãi xác suất của nó.
- Động lượng được bảo toàn với hạt tự do. Một lực làm nó thay đổi, vì $[\hat{H}, \hat{p}] = i\hbar\,U'(\hat{x})$.
- Tính chẵn lẻ $\hat{M}$ được bảo toàn nếu $U$ có một cái gương. Khi ấy nó giao hoán với $\hat{H}$, như Mục 3 đã chỉ ra.

::: example ex:cmt-parity (Một bó sóng dao động và ảnh gương của nó)
Trạng thái thấp nhất của một lò xo được dời sang bên một đoạn $x_0$ rồi được thả ra. Nó dao động. Trong các đại lượng vị trí, động lượng, năng lượng và tính chẵn lẻ, đại lượng nào biến đổi và đại lượng nào giữ nguyên?

*Biến đổi.* Vị trí trung bình đi qua đi lại giữa $+x_0$ và $-x_0$, và động lượng cũng dao động, đi trước nó một phần tư chu kì. Cả hai đều không giao hoán với $\hat{H}$.

*Năng lượng.* Nó giữ nguyên ở $\frac12\hbar\omega + \frac12m\omega^2x_0^2 = 1{,}0\,\hbar\omega$.

*Tính chẵn lẻ.* Trung bình của $\hat{M}$ là phần chồng lên nhau của bó sóng và ảnh gương của chính nó. Theo đơn vị $x_0$, nó bằng
$$ \langle M\rangle = \frac{1}{\sqrt{\pi}}\int_{-\infty}^{\infty} e^{-(x-1)^2/2}\,e^{-(x+1)^2/2}\,\mathrm{d}x = e^{-1} = 0.37 . $$
Xác suất của giá trị $+1$ là $\frac12(1 + 0{,}37) = 0{,}68$. Vậy 68 % nằm ở các mức chẵn 0, 2, 4, v.v.

*Về sau.* Bó sóng chạy sang phía bên kia, còn ảnh gương của nó lúc nào cũng chạy ngược chiều. Nhưng 0,37 vẫn là 0,37. Khi bó sóng chạy qua điểm giữa, nó nằm chồng lên ảnh của mình, và bạn chờ đợi phần chồng nhau bằng 1. Lúc ấy hai cái bướu quả thật trùng nhau. Nhưng hai sóng thì không, vì bó sóng chạy sang trái còn ảnh của nó chạy sang phải. @fig:cmt-rates vẽ điều này.
:::

::: figure fig:cmt-rates {fig=q2-06-rates width=1}
Bó sóng của @ex:cmt-parity. (a) Bó sóng (tô màu) và ảnh gương của nó (đường viền) lúc đầu, sau một phần tám chu kì và sau một phần tư chu kì. (b) Bốn giá trị trung bình trong một chu kì. Vị trí tính theo đơn vị $x_0$, động lượng theo đơn vị $\hbar/x_0$, năng lượng theo đơn vị $\hbar\omega$.
:::

## Các đại lượng bảo toàn từ đâu mà có?

Vì sao động lượng được bảo toàn trong không gian trống? Theo @eq:cmt-small-move, động lượng là toán tử dời một sóng dọc theo trục. Hãy dời một sóng sang bên, rồi chờ. Hoặc chờ trước, rồi mới dời. Nếu không gian ở đâu cũng như nhau, hai thứ tự cho cùng một kết quả, @fig:cmt-symmetry. Vậy phép dời giao hoán với $\hat{H}$, và vì thế động lượng cũng vậy.

::: figure fig:cmt-symmetry {fig=q2-06-symmetry width=1}
Dời có giao hoán với chờ không? Lúc đầu là cái bướu tô màu ở bên trái. Một đường dời nó trước (đường trên), đường kia chờ trước (đường dưới). (a) Trong không gian trống, cả hai đường kết thúc ở cùng một trạng thái. (b) Trên lò xo thì không.
:::

Đó là khuôn mẫu chung. *Ta làm một việc với một hệ, và định luật của nó vẫn như cũ. Khi ấy toán tử của việc làm này giao hoán với $\hat{H}$, và có một đại lượng được bảo toàn.* Cái gương cho tính chẵn lẻ. Phép dời cho động lượng. Phép quay cho mômen động lượng, đề tài của Chương 7. Trong tinh thể, định luật chỉ như cũ sau một bước dài bằng khoảng cách giữa hai nguyên tử, nên chỉ chính bước ấy được bảo toàn (@eq:brk-crystal). Emmy Noether chứng minh khuôn mẫu này cho cơ học cổ điển vào năm 1918 [@noether1918]. Trong cơ học lượng tử, nó chỉ cần một dòng.

Đừng lẫn điều này với một trạng thái có năng lượng xác định. Ở trạng thái như thế, *mọi* giá trị trung bình đều không đổi, cả của vị trí và động lượng. Đó là tính chất của một trạng thái. Còn một đại lượng bảo toàn thì không đổi ở mọi trạng thái.

::: check chk:cmt-conserved
1. Một quả bóng rơi, với $U = mgx$. Đại lượng nào sau đây được bảo toàn: năng lượng, động lượng, tính chẵn lẻ?
2. Một hạt ở trạng thái thấp nhất của một chiếc hộp. Động lượng trung bình của nó không đổi. Điều đó có cho thấy động lượng được bảo toàn trong hộp không?
3. Hôm nay bạn đo tính chẵn lẻ của một ion đang dao động và được $-1$. Sau 20 chu kì, bạn đo lại thì được gì?
:::
