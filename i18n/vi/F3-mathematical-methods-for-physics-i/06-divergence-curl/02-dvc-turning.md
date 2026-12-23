---
title: Sự quay
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/02-dvc-turning.md
source_hash: "d805b1e2"
translator: agent
reviewed_by: ""
---

Hãy lấy que khuấy một xô nước rồi rút que ra. Nước vẫn tiếp tục quay. Không có nước nào thêm vào hay mất đi, nên divergence bằng không tại mọi điểm và không cho bạn biết gì về chuyển động này. Divergence chỉ tính lượng nước đi qua các mặt của một hộp nhỏ, mà ở đây nước lại chảy dọc theo các mặt đó.

Để nhận ra sự quay, hãy tưởng tượng bạn bơi một vòng quanh xô. Bơi xuôi dòng, nước đẩy bạn tới trên suốt vòng. Bơi ngược dòng, nước cản bạn trên suốt vòng. Trong mục này ta cộng dồn chính tác dụng xuôi hay ngược đó quanh một vòng kín. Với một vòng kín nhỏ, ta được đạo hàm thứ hai của chương, rôta, và một bánh xe cánh gạt nhỏ đo được nó.

## Lưu số quanh một vòng kín nhỏ

Hãy đi quanh một vòng kín trong một dòng chảy, theo những bước nhỏ $\Delta\mathbf{l}$. Ở mỗi bước, nhân thành phần của $\mathbf{v}$ dọc theo bước với độ dài của bước: đó là $\mathbf{v} \cdot \Delta\mathbf{l}$. Tổng của các tích này trên cả vòng kín là lưu số của dòng chảy quanh vòng kín:
$$ \Gamma = \oint \mathbf{v} \cdot \mathrm{d}\mathbf{l} . $$ {#eq:dvc-circulation}
Vòng tròn trên dấu tích phân cho biết đây là một vòng kín, và vòng kín có một chiều. Nếu dòng chảy cùng chiều với vòng kín trên mọi cạnh, lưu số dương; nếu ngược chiều, lưu số âm. Nếu dòng chảy cùng chiều ở cạnh này và ngược chiều ở cạnh kia, hai phần có thể triệt tiêu nhau. Lưu số có đơn vị $\mathrm{m^2/s}$. Chương 7 bàn về tích phân dọc theo một đường bất kì. Ở đây các vòng kín là những hình vuông nhỏ, và tổng có bốn số hạng.

Lấy một vòng kín hình vuông trong mặt phẳng $xy$ có một đỉnh tại $(x, y)$ và các cạnh $\Delta x$ và $\Delta y$, đi ngược chiều kim đồng hồ khi nhìn từ phía $z$ dương (@fig:dvc-loop). Trên cạnh dưới bước là $+\Delta x\,\hat{\mathbf{x}}$, và cạnh này đóng góp $v_x(x, y)\,\Delta x$. Trên cạnh trên bước là $-\Delta x\,\hat{\mathbf{x}}$, và cạnh này đóng góp $-v_x(x, y + \Delta y)\,\Delta x$. Tổng của hai cạnh là
$$ -\bigl[v_x(x, y + \Delta y) - v_x(x, y)\bigr]\,\Delta x \approx -\frac{\partial v_x}{\partial y}\,\Delta x\,\Delta y . $$
Cạnh phải, với bước $+\Delta y\,\hat{\mathbf{y}}$ tại $x + \Delta x$, và cạnh trái, với bước $-\Delta y\,\hat{\mathbf{y}}$ tại $x$, đóng góp $(\partial v_y/\partial x)\,\Delta x\,\Delta y$ theo cách tương tự. Chia lưu số cho diện tích $\Delta A = \Delta x\,\Delta y$ của vòng kín và cho vòng kín co lại về điểm đó:
$$ (\nabla \times \mathbf{v})_z = \lim_{\Delta A \to 0} \frac{\Gamma}{\Delta A} = \frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y} . $$ {#eq:dvc-curl-z}
Đây là thành phần $z$ của rôta của $\mathbf{v}$: lưu số trên một đơn vị diện tích quanh một vòng kín nhỏ vuông góc với $z$, đi ngược chiều kim đồng hồ khi nhìn từ phía $z$ dương. Nó là **mật độ lưu số** của dòng chảy. Đơn vị của nó là đơn vị của trường chia cho mét, giống như divergence: với vận tốc là $\mathrm{s^{-1}}$. Với một dòng chảy trong mặt phẳng, một thành phần này đã là toàn bộ rôta. Nó thường được gọi là rôta vô hướng, hay độ xoáy khi nói về chất lưu.

::: figure fig:dvc-loop {fig=f3-06-loop width=1}
(a) Một vòng kín hình vuông nhỏ trong mặt phẳng, đi ngược chiều kim đồng hồ, trong một dòng chảy $\mathbf{v}$. Trên mỗi cạnh có vẽ phần của $\mathbf{v}$ dọc theo cạnh đó. (b) Một dòng chảy $v_x$ tăng theo $y$: phần ngược chiều vòng kín ở cạnh trên lớn hơn phần cùng chiều ở cạnh dưới.
:::

Mỗi số hạng của @eq:dvc-curl-z ghép một thành phần với trục kia. Divergence cho biết $v_x$ có tăng dọc theo $x$ không. Rôta cho biết $v_y$ có tăng dọc theo $x$ không và $v_x$ có tăng dọc theo $y$ không. Dấu trừ có ý nghĩa đơn giản. Giả sử $v_x$ ở cạnh trên của vòng kín lớn hơn ở cạnh dưới. Khi đi ngược chiều kim đồng hồ, bạn bị đẩy lùi ở cạnh trên nhiều hơn được đẩy tới ở cạnh dưới, nên lưu số âm.

## Ba thành phần

Trong không gian, nước có thể quay quanh một trục bất kì, và một con số không đủ. Một vòng kín trong mặt phẳng $yz$ cho thành phần $x$ của rôta, và một vòng kín trong mặt phẳng $zx$ cho thành phần $y$. Các chữ cái xoay vòng theo thứ tự $x \to y \to z \to x$, và mỗi vòng kín đi ngược chiều kim đồng hồ khi nhìn từ đầu dương của trục tương ứng:
$$ \nabla \times \mathbf{v} = \left(\frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z}\right)\hat{\mathbf{x}} + \left(\frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x}\right)\hat{\mathbf{y}} + \left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right)\hat{\mathbf{z}} . $$ {#eq:dvc-curl}
Công thức này có dạng của tích có hướng trong @eq:vec-cross-components, với $\nabla$ ở vị trí của vectơ thứ nhất. Chẳng hạn thành phần $x$ của rôta chỉ dùng $v_y$ và $v_z$, và mỗi thành phần được lấy đạo hàm dọc theo trục của thành phần kia. Rôta của một trường vectơ là một trường vectơ.

Để thấy vectơ này có ý nghĩa gì, hãy giữ một vòng kín nhỏ tại một điểm và nghiêng nó cho đến khi lưu số trên một đơn vị diện tích lớn nhất. Khi đó trục của vòng kín là hướng của rôta, và mật độ lưu số lớn nhất ấy là độ lớn của rôta. Nghiêng trục đi một góc $\theta$, mật độ lưu số giảm còn $|\nabla \times \mathbf{v}| \cos\theta$, tức là thành phần của rôta dọc theo trục mới. Dấu tuân theo quy tắc bàn tay phải (@fig:dvc-right-hand): nếu các ngón tay cong theo dòng chảy quanh vòng kín, ngón cái chỉ hướng của rôta. Nhìn từ trên xuống, nếu dòng chảy quay ngược chiều kim đồng hồ thì rôta hướng lên.

::: figure fig:dvc-right-hand {fig=f3-06-right-hand width=0.7}
Hướng của rôta. Các ngón tay của bàn tay phải cong quanh một vòng kín nhỏ theo chiều của dòng chảy; ngón cái chỉ hướng của $\nabla \times \mathbf{v}$, dọc theo trục của vòng kín.
:::

## Bánh xe cánh gạt

Bạn có thể thử rôta bằng một bánh xe nhỏ có các cánh nhẹ (@fig:dvc-paddle-wheel). Giữ nó tại một điểm trong dòng chảy, trục cố định, và để nó quay tự do. Giả sử bánh xe có hai cánh tay vuông góc với nhau, mỗi cánh tay có độ dài nhỏ $2\ell$, một dọc theo $x$ và một dọc theo $y$. Mỗi cánh tay chuyển động cùng với nước ở hai đầu của nó.

::: figure fig:dvc-paddle-wheel {fig=f3-06-paddle-wheel width=1 interactive=paddle-wheel}
Một bánh xe cánh gạt nhỏ với hai cánh tay vuông góc, trong một dòng chảy $v_x$ tăng theo $y$. (a) Dòng chảy mang đầu trên của cánh tay thẳng đứng nhanh hơn đầu dưới, và làm cánh tay đó quay theo chiều kim đồng hồ. Cánh tay nằm ngang gặp cùng một dòng chảy ở cả hai đầu và không quay. (b) Bánh xe quay với trung bình của hai tốc độ đó, tức là bằng một nửa tốc độ quay của cánh tay thẳng đứng.
:::

Cánh tay dọc theo $x$ có hai đầu tại $x \pm \ell$. Nước đưa đầu phải đi lên với tốc độ $v_y(x + \ell, y)$ và đầu trái với tốc độ $v_y(x - \ell, y)$, nên cánh tay quay ngược chiều kim đồng hồ với tốc độ
$$ \frac{v_y(x + \ell, y) - v_y(x - \ell, y)}{2\ell} \approx \frac{\partial v_y}{\partial x} . $$
Cánh tay dọc theo $y$ có hai đầu tại $y \pm \ell$. Nước đưa đầu trên sang phải với tốc độ $v_x(x, y + \ell)$ và đầu dưới với tốc độ $v_x(x, y - \ell)$, nên cánh tay quay ngược chiều kim đồng hồ với tốc độ $-\partial v_x/\partial y$. Nếu hai tốc độ quay khác nhau, bánh xe cứng không thể theo cả hai. Một cánh tay ở góc khác sẽ quay với một tốc độ nằm giữa hai giá trị đó hay lệch khỏi chúng, nhưng trung bình trên mọi hướng vẫn là trung bình của hai tốc độ. Nước đẩy vào các cánh từ mọi phía, và bánh xe quay với tốc độ trung bình đó:
$$ \omega = \frac12\left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right) = \frac12\,(\nabla \times \mathbf{v})_z . $$ {#eq:dvc-paddle}
Một bánh xe cánh gạt nhỏ quay với tốc độ góc bằng một nửa rôta. Nó quay nhanh nhất khi trục dọc theo rôta, với tốc độ $\tfrac12|\nabla \times \mathbf{v}|$, và chậm hơn khi trục nghiêng đi. Một phần tử nước nhỏ cũng quay với tốc độ đó, $\tfrac12\nabla \times \mathbf{v}$, đồng thời bị kéo giãn và bị trượt. Năm 1858, Helmholtz dùng một nửa rôta này làm tốc độ quay của các phần của một chất lưu [@helmholtz1858].

Khi bánh xe không quay, nước vẫn có thể chảy, và các đường dòng vẫn có thể cong. Bánh xe chỉ cho biết sự quay của hai cánh tay triệt tiêu nhau: cánh tay này muốn quay theo một chiều còn cánh tay kia muốn quay ngược lại cũng nhanh như vậy, hoặc không cánh tay nào quay. @sec:dvc-examples có các dòng chảy thuộc cả hai loại.

## Sự quay của một dòng sông

::: example ex:dvc-river (Sự quay của một dòng sông)
Dòng sông của @ex:grd-river có bề rộng $W = \qty{20}{m}$, và vận tốc dòng chảy là $\mathbf{v} = v_\text{max}(1 - 4y^2/W^2)\,\hat{\mathbf{x}}$ với $v_\text{max} = \qty{1.5}{m/s}$. Ở đây $x$ hướng xuôi dòng, $y$ hướng từ giữa sông về bờ trái khi bạn nhìn xuôi dòng, và $z$ hướng lên. Tìm rôta của dòng chảy. Một bánh xe cánh gạt nhỏ có trục thẳng đứng. Tìm tốc độ góc và chu kì quay của nó ở gần bờ trái và tại $y = \qty{5.0}{m}$ (@fig:dvc-river).

*Ước lượng.* Từ giữa sông vào bờ, tốc độ giảm từ \qty{1.5}{m/s} xuống không trên một nửa bề rộng, \qty{10}{m}, nên trung bình tốc độ thay đổi $\qty{0.15}{s^{-1}}$ theo bề ngang. Đồ thị vận tốc dốc nhất ở bờ, nên rôta ở đó phải lớn hơn, có lẽ gấp đôi.

*Rôta.* Thành phần duy nhất là $v_x$, và nó chỉ phụ thuộc vào $y$. Theo @eq:dvc-curl số hạng duy nhất còn lại là
$$ (\nabla \times \mathbf{v})_z = -\frac{\partial v_x}{\partial y} = \frac{8 v_\text{max}\,y}{W^2} . $$
Ở bờ trái, $y = W/2 = \qty{10}{m}$, giá trị này là $4v_\text{max}/W = \qty{0.30}{s^{-1}}$, và tại $y = \qty{5.0}{m}$ nó là $\qty{0.15}{s^{-1}}$. Nó hướng lên: nhìn từ trên xuống, nước gần bờ trái quay ngược chiều kim đồng hồ.

*Bánh xe.* Theo @eq:dvc-paddle, một bánh xe gần bờ trái quay với tốc độ góc $\omega = \qty{0.15}{rad/s}$, mỗi vòng mất
$$ T = \frac{2\pi}{\omega} = \frac{2\pi}{\qty{0.15}{rad/s}} = \qty{41.9}{s} , $$
và tại $y = \qty{5.0}{m}$ nó quay với tốc độ góc \qty{0.075}{rad/s}, mỗi vòng mất \qty{83.8}{s}. Ở giữa sông, $y = 0$, nó không quay, và gần bờ phải, tại $y$ âm, nó quay theo chiều kim đồng hồ.

*Kiểm tra.* Hãy nhìn từ trên xuống, với dòng nước chảy sang phải và bờ trái ở phía trên. Càng gần giữa sông nước càng nhanh, nên nước đẩy phía dưới của bánh xe sang phải nhanh hơn phía trên. Bánh xe quay ngược chiều kim đồng hồ, đúng như dấu của rôta. Đơn vị của $v_\text{max}\,y/W^2$ là $(\mathrm{m/s})\,\mathrm{m}/\mathrm{m^2} = \mathrm{s^{-1}}$.
:::

::: figure fig:dvc-river {fig=f3-06-river width=1}
(a) Dòng chảy của một dòng sông thẳng bề rộng $W$, nhanh nhất ở giữa, với ba bánh xe cánh gạt: một ở giữa và mỗi bánh ở nửa đường tới mỗi bờ. (b) Rôta của dòng chảy theo bề ngang sông, bằng không ở giữa và lớn nhất ở hai bờ, với dấu ngược nhau ở hai phía.
:::

Trong một dòng sông thẳng, các đường dòng đều thẳng, vậy mà bánh xe cánh gạt đặt ở đường nào cũng quay, trừ đường ở giữa. Nó quay vì tốc độ thay đổi theo bề ngang của dòng chảy. Các đường dòng không cần phải cong.

::: check chk:dvc-turning
1. Tìm rôta của $\mathbf{v} = 3y\,\hat{\mathbf{x}} + 5x\,\hat{\mathbf{y}}$. Một bánh xe cánh gạt nhỏ có trục thẳng đứng quay theo chiều nào, và với tốc độ bao nhiêu?
2. Tìm rôta của $\mathbf{v} = yz\,\hat{\mathbf{x}} + zx\,\hat{\mathbf{y}} + xy\,\hat{\mathbf{z}}$.
3. Một dòng chảy có rôta $\nabla \times \mathbf{v} = (\qty{0.40}{s^{-1}})\,\hat{\mathbf{z}}$ tại một điểm. Một bánh xe cánh gạt nhỏ ở đó có trục dọc theo $\hat{\mathbf{x}}$. Nó có quay không?
4. Lưu số quanh một hình vuông nhỏ cạnh \qty{2.0}{cm} trong một dòng chảy là \qty{6.0e-5}{m^2/s}, đi ngược chiều kim đồng hồ. Ước lượng thành phần của rôta dọc theo trục của hình vuông.
:::
