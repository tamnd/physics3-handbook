---
title: Bản lệch pha
source: content/E3-optics/05-polarization/05-pol-wave-plates.md
source_hash: "e3489f77"
translator: agent
reviewed_by: ""
---

Dán vài dải băng dính trong suốt lên tấm kính, có dải chồng lên dải khác. Rồi cầm tấm kính giữa hai kính phân cực bắt chéo. Dưới ánh sáng ban ngày băng dính trong suốt, nhưng giờ nó ánh lên màu vàng, tím và lam. Các màu đến từ độ lệch pha ở @sec:pol-birefringence, mà lớp mỏng vật liệu lưỡng chiết tạo ra giữa hai sóng. Mục này dùng độ lệch pha đó một cách có chủ ý, để biến trạng thái phân cực này thành trạng thái khác.

## Bản cắt cho một độ lệch pha

Bản tinh thể có quang trục nằm trong mặt bản, làm ra để cho độ lệch pha $\Gamma$ đã chọn, là **bản lệch pha**. Khi trục nhanh theo $x$, ma trận Jones của bản là $\mathsf{W}(\Gamma)$ ở @eq:pol-plate-matrix. Khi trục nhanh ở góc $\theta$, ma trận là $\mathsf{R}(\theta)\,\mathsf{W}(\Gamma)\,\mathsf{R}(-\theta)$, như với mọi phần tử bị xoay (@sec:pol-jones).

Có hai loại bản thông dụng. Bản một phần tư bước sóng có $\Gamma = 90^\circ$, nên sóng chậm ra khỏi bản trễ hơn sóng nhanh một phần tư chu kì. Bản nửa bước sóng có $\Gamma = 180^\circ$. Khi trục nhanh theo $x$, ma trận của hai bản là
$$ \mathsf{W}(90^\circ) = \begin{pmatrix} 1 & 0 \\ 0 & -i \end{pmatrix} , \qquad \mathsf{W}(180^\circ) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$ {#eq:pol-qwp-hwp}
Ở cùng bước sóng, độ lệch pha lớn hơn một số nguyên lần bước sóng tác dụng như cũ. Vì vậy bản thạch anh dày \qty{17.5}{\micro m} và bản dày \qty{997.5}{\micro m} đều là bản một phần tư bước sóng ở \qty{632.8}{nm}. Bản mỏng là bản bậc không, còn bản dày là bản nhiều bậc.

## Từ phân cực thẳng sang phân cực tròn

Chiếu ánh sáng phân cực thẳng ở $45^\circ$ vào bản một phần tư bước sóng có trục nhanh theo $x$ (@fig:pol-quarter-wave). Ánh sáng có hai thành phần bằng nhau và cùng pha, dọc theo trục nhanh và trục chậm. Bản giữ thành phần chậm lại một phần tư chu kì:
$$ \mathsf{W}(90^\circ)\,\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -i \end{pmatrix} . $$
Theo @tbl:pol-jones-vectors, đây là ánh sáng phân cực tròn trái. Ánh sáng phân cực thẳng ở $-45^\circ$ ra khỏi bản thành phân cực tròn phải. Bản không hấp thụ chút ánh sáng nào, nên ánh sáng phân cực tròn ra khỏi bản có cùng độ rọi năng lượng.

::: figure fig:pol-quarter-wave {fig=e3-05-quarter-wave width=1}
Bản một phần tư bước sóng có trục nhanh theo $x$, như người nhận thấy. (a) Ánh sáng phân cực thẳng ở $45^\circ$ phía trước bản. Hai thành phần dọc theo trục nhanh và trục chậm bằng nhau và cùng pha. (b) Bản giữ thành phần chậm lại một phần tư chu kì. (c) Phía sau bản, đầu mút của $\mathbf{E}$ chạy trên đường tròn ngược chiều kim đồng hồ, nên ánh sáng phân cực tròn trái.
:::

Cũng bản đó làm việc theo chiều ngược lại. Ánh sáng phân cực tròn đi vào bản sẽ ra thành phân cực thẳng ở $\pm 45^\circ$ so với trục nhanh. Khi đó kính phân cực đặt sau bản phân biệt được phải và trái: một chiều quay đi qua, còn chiều kia bị chặn. Mắt của tôm tít làm việc theo cách này, như @sec:pol-nature cho thấy.

Giữa hai trường hợp này, ánh sáng phân cực elip. @fig:pol-plate-states cho trạng thái phía sau bản với $\Gamma$ từ $0$ đến $180^\circ$, khi phía trước bản là ánh sáng phân cực thẳng ở $45^\circ$. Ánh sáng ra là $(1,\ e^{-i\Gamma})/\sqrt{2}$, nên $\delta = -\Gamma$. Đầu mút vẽ đoạn thẳng, rồi elip, đường tròn, elip khác, và sau cùng đoạn thẳng ở $-45^\circ$.

::: figure fig:pol-plate-states {fig=e3-05-plate-states width=1}
Trạng thái sau bản có trục nhanh theo $x$, như người nhận thấy, khi ánh sáng tới phân cực thẳng ở $45^\circ$. Từ trái sang phải, $\Gamma = 0$, $45^\circ$, $90^\circ$, $135^\circ$ và $180^\circ$. Ánh sáng lần lượt phân cực thẳng ở $45^\circ$, elip trái, tròn trái, elip trái, và sau cùng phân cực thẳng ở $-45^\circ$. Các mũi tên cho chiều chạy của đầu mút.
:::

::: example ex:pol-qwp-colour (Bản một phần tư bước sóng trong ánh sáng vàng)
Bản thạch anh bậc không dày \qty{17.5}{\micro m} là bản một phần tư bước sóng ở \qty{632.8}{nm}. Ánh sáng phân cực thẳng \qty{589.3}{nm}, ở $45^\circ$ so với trục nhanh, chiếu vào bản. Ánh sáng phía sau bản gần phân cực tròn đến mức nào? Tìm độ rọi năng lượng lớn nhất và nhỏ nhất phía sau kính phân cực quay đặt sau bản.

*Ước lượng.* Bước sóng ngắn hơn \qty{7}{\%} và $\lvert\Delta n\rvert$ lớn hơn một chút. Vì vậy độ lệch pha lớn hơn $90^\circ$ khoảng \qty{8}{\%}, tức gần $97^\circ$. Ánh sáng gần phân cực tròn, nên kính phân cực quay phía sau cho qua hơn hoặc kém một nửa một chút.

*Lời giải.* @eq:pol-retardance với $\lvert\Delta n\rvert = 0{,}00910$ lấy từ @tbl:pol-indices cho $\Gamma/2\pi = 0{,}00910 \times 17{,}5 \times 10^{-6}/589{,}3 \times 10^{-9} = 0{,}270$ bước sóng, nên $\Gamma = 97{,}3^\circ$. Ánh sáng ra là $(1,\ e^{-i\Gamma})/\sqrt{2}$. Kính phân cực dọc theo $\mathbf{u} = (\cos\varphi,\ \sin\varphi)$ cho qua tỉ lệ $\lvert \mathbf{u}\cdot\mathbf{J} \rvert^2 = \tfrac12(1 + \sin 2\varphi\cos\Gamma)$ của ánh sáng. Vậy tỉ lệ đi qua nằm giữa $\tfrac12(1 - \lvert\cos\Gamma\rvert) = 0{,}437$ và $\tfrac12(1 + \lvert\cos\Gamma\rvert) = 0{,}563$.

*Kiểm tra.* Với $\Gamma = 90^\circ$, hai giới hạn trùng nhau ở $\tfrac12$, đúng như với ánh sáng phân cực tròn. Các trục của elip nằm ở $\pm 45^\circ$, với tỉ số $\sqrt{0{,}437/0{,}563} = 0{,}88$. Bản bậc không giữ gần giá trị thiết kế trên một khoảng màu khá rộng. Bản nhiều bậc dày \qty{997.5}{\micro m} cho 15,40 bước sóng ở \qty{589.3}{nm}. Vậy ở màu này nó gần bản nửa bước sóng hơn là bản một phần tư bước sóng.
:::

## Bản nửa bước sóng xoay ánh sáng phân cực thẳng

Ma trận $\mathsf{W}(180^\circ)$ đổi dấu $E_y$ và giữ nguyên $E_x$. Đó là phép đối xứng gương cho hướng của $\mathbf{E}$, với trục nhanh là đường của gương. Khi trục nhanh ở góc $\theta$, ma trận là
$$ \mathsf{R}(\theta)\,\mathsf{W}(180^\circ)\,\mathsf{R}(-\theta) = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix} . $$ {#eq:pol-half-wave}
Ma trận này biến ánh sáng phân cực thẳng ở góc $\alpha$ thành ánh sáng phân cực thẳng ở $2\theta - \alpha$. Vậy bản nửa bước sóng xoay ánh sáng phân cực thẳng mà không làm mất ánh sáng. Bản xoay đi bao nhiêu thì ánh sáng xoay gấp đôi góc đó. Với $\theta = 22{,}5^\circ$, bản xoay ánh sáng theo $x$ thành ánh sáng ở $45^\circ$. Các phòng thí nghiệm laser dùng những bản như vậy để chỉnh sự phân cực của chùm sáng. Bản cũng biến ánh sáng phân cực tròn phải thành phân cực tròn trái, vì mọi gương đều đổi chiều quay.

## Màu sắc giữa hai kính phân cực

Đặt bản có trục nhanh ở góc $\theta$ giữa hai kính phân cực bắt chéo, có trục theo $x$ và theo $y$. Tích của ba ma trận cho tỉ lệ đi qua, như @der:pol-crossed-plate chỉ ra:
$$ T = \sin^2 2\theta\,\sin^2\frac{\Gamma}{2} . $$ {#eq:pol-crossed-plate}
Bản tối khi các trục của bản nằm dọc theo các trục của kính phân cực, ở $\theta = 0$ hoặc $90^\circ$. Bản sáng nhất ở $\theta = 45^\circ$, khi đó $T = \sin^2(\Gamma/2)$.

::: derivation der:pol-crossed-plate (Bản giữa hai kính phân cực bắt chéo)
Phía sau kính phân cực thứ nhất, ánh sáng là $(1,\ 0)$. $\mathsf{R}(-\theta)$ biến nó thành $(\cos\theta,\ -\sin\theta)$, và $\mathsf{W}(\Gamma)$ biến tiếp thành $(\cos\theta,\ -\sin\theta\,e^{-i\Gamma})$. Thành phần $y$ sau $\mathsf{R}(\theta)$ là
$$ J_y = \sin\theta\cos\theta\left(1 - e^{-i\Gamma}\right) . $$
Kính phân cực thứ hai chỉ giữ lại $J_y$. Với $\lvert 1 - e^{-i\Gamma} \rvert^2 = 2 - 2\cos\Gamma = 4\sin^2(\Gamma/2)$ và $2\sin\theta\cos\theta = \sin 2\theta$, tỉ lệ $\lvert J_y \rvert^2$ chính là @eq:pol-crossed-plate.
:::

$\Gamma$ phụ thuộc vào bước sóng qua $2\pi\lvert\Delta n\rvert d/\lambda$. Trong ánh sáng trắng, mỗi màu đi qua với tỉ lệ riêng, nên ánh sáng đi qua có màu (@fig:pol-colours). Bản có $\lvert\Delta n\rvert d = \qty{550}{nm}$ cho độ lệch pha đúng một bước sóng với ánh sáng lục. Bản chặn màu lục và cho qua màu đỏ và màu lam, nên trông có màu đỏ tía. Xoay một kính phân cực đi $90^\circ$, mỗi màu sẽ đi qua với tỉ lệ $1 - T$: bản trông có màu lục. Hai màu này là màu bù của nhau, và gộp lại cho màu trắng.

::: figure fig:pol-colours {fig=e3-05-colours width=1}
Màu của bản ở $45^\circ$ giữa hai kính phân cực trong ánh sáng trắng. Màu được tính từ @eq:pol-crossed-plate cho nguồn có công suất bằng nhau ở mọi bước sóng. (a) Tỉ lệ $\sin^2(\pi\lvert\Delta n\rvert d/\lambda)$ mà hai kính phân cực bắt chéo cho qua, theo bước sóng, với $\lvert\Delta n\rvert d = \qty{275}{nm}$ và \qty{550}{nm}. Bản \qty{550}{nm} chặn màu lục gần \qty{550}{nm}. (b) Màu của ánh sáng đi qua theo $\lvert\Delta n\rvert d$ từ 0 đến \qty{1600}{nm}, với hai kính phân cực bắt chéo và song song.
:::

Nhựa bị kéo căng có tính lưỡng chiết. Các phân tử dài của nhựa xếp dọc theo hướng kéo. Vì vậy băng dính, túi đựng thực phẩm và thước kẻ trong suốt đều có trục nhanh và trục chậm. Nhựa chịu ứng suất cũng như vậy, với $\Delta n$ tỉ lệ với ứng suất. Hiệu ứng này gọi là hiệu ứng quang đàn hồi. Giữa hai kính phân cực bắt chéo, mỗi phần của vật nhựa trong suốt cho màu ứng với $\lvert\Delta n\rvert d$ riêng của phần đó. Các dải màu dồn lại ở chỗ ứng suất lớn, như gần các lỗ của thước kẻ đúc. Trước đây các kĩ sư kiểm tra hình dạng của cây cầu hay bánh răng bằng mô hình nhựa theo cách này. Bài thực hành ở @sec:pol-malus-lab cho thấy các màu này bằng màn hình máy tính xách tay.

::: check chk:pol-wave-plates
1. Ánh sáng phân cực thẳng theo $x$ đi qua bản một phần tư bước sóng. Tìm trạng thái phía sau bản khi trục nhanh theo $x$, và khi trục nhanh ở $45^\circ$.
2. Bản nửa bước sóng có trục nhanh ở $30^\circ$. Ánh sáng phân cực thẳng ở $10^\circ$ chiếu vào bản. Tìm hướng của ánh sáng phía sau bản.
3. Bản có $\Gamma = 60^\circ$ nằm ở $45^\circ$ giữa hai kính phân cực bắt chéo. Tỉ lệ nào đi qua? Tỉ lệ nào đi qua nếu xoay bản về $0^\circ$?
4. Bản trông có màu vàng giữa hai kính phân cực bắt chéo. Bản cho màu gì giữa hai kính phân cực song song?
:::
