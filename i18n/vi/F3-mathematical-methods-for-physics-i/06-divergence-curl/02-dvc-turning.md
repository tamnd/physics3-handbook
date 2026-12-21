---
title: Sự quay
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/02-dvc-turning.md
source_hash: "a1d32e79"
translator: agent
reviewed_by: ""
---

Divergence đếm những gì đi qua các mặt của một hộp nhỏ. Nó không nói gì về dòng chảy dọc theo các mặt, và một dòng chảy quanh một đường tròn, như chuyển động xoáy trên một lỗ thoát, không có thành phần nào đi qua chúng. Một câu hỏi thứ hai nắm bắt được điều đó: nếu bạn đi theo dòng chảy quanh một vòng kín nhỏ, nó đẩy bạn dọc theo vòng kín hay ngược lại? Mục này biến câu hỏi đó thành đạo hàm thứ hai của chương, rôta, và chỉ ra rằng một bánh xe cánh gạt nhỏ đo được nó.

## Lưu số quanh một vòng kín nhỏ

Hãy đi quanh một vòng kín trong một dòng chảy, theo những bước nhỏ $\Delta\mathbf{l}$. Ở mỗi bước, thành phần của $\mathbf{v}$ dọc theo bước, nhân với độ dài của bước, là $\mathbf{v} \cdot \Delta\mathbf{l}$. Tổng của các tích này quanh cả vòng kín là lưu số của dòng chảy quanh vòng kín:
$$ \Gamma = \oint \mathbf{v} \cdot \mathrm{d}\mathbf{l} . $$ {#eq:dvc-circulation}
Vòng tròn trên dấu tích phân đánh dấu một vòng kín, và vòng kín có một chiều. Một dòng chảy cùng chiều với vòng kín trên mọi cạnh cho lưu số dương, một dòng chảy ngược chiều cho lưu số âm, và một dòng chảy cùng chiều với vòng kín ở một cạnh và ngược chiều ở cạnh kia có thể cho lưu số bằng không. Lưu số có đơn vị $\mathrm{m^2/s}$. Chương 7 bàn về tích phân dọc theo đường đi nói chung; ở đây các vòng kín là những hình vuông nhỏ, và tổng có bốn số hạng.

Lấy một vòng kín hình vuông trong mặt phẳng $xy$ có một đỉnh tại $(x, y)$ và các cạnh $\Delta x$ và $\Delta y$, đi ngược chiều kim đồng hồ khi nhìn từ phía $z$ dương (@fig:dvc-loop). Trên cạnh dưới bước là $+\Delta x\,\hat{\mathbf{x}}$, và cạnh này đóng góp $v_x(x, y)\,\Delta x$. Trên cạnh trên bước là $-\Delta x\,\hat{\mathbf{x}}$, và cạnh này đóng góp $-v_x(x, y + \Delta y)\,\Delta x$. Hai cạnh cùng nhau cho
$$ -\bigl[v_x(x, y + \Delta y) - v_x(x, y)\bigr]\,\Delta x \approx -\frac{\partial v_x}{\partial y}\,\Delta x\,\Delta y . $$
Cạnh phải, với bước $+\Delta y\,\hat{\mathbf{y}}$ tại $x + \Delta x$, và cạnh trái, với bước $-\Delta y\,\hat{\mathbf{y}}$ tại $x$, cho $(\partial v_y/\partial x)\,\Delta x\,\Delta y$ theo cùng cách. Chia lưu số cho diện tích $\Delta A = \Delta x\,\Delta y$ của vòng kín và cho vòng kín co lại về điểm đó:
$$ (\nabla \times \mathbf{v})_z = \lim_{\Delta A \to 0} \frac{\Gamma}{\Delta A} = \frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y} . $$ {#eq:dvc-curl-z}
Đây là thành phần $z$ của rôta của $\mathbf{v}$: lưu số trên một đơn vị diện tích quanh một vòng kín nhỏ trong mặt phẳng vuông góc với $z$, đi ngược chiều kim đồng hồ khi nhìn từ phía $z$ dương. Nó là **mật độ lưu số** của dòng chảy. Đơn vị của nó là đơn vị của trường trên mét, $\mathrm{s^{-1}}$ với một vận tốc, giống như đơn vị của divergence. Với một dòng chảy trong mặt phẳng, thành phần này là toàn bộ rôta, và nó thường được gọi là rôta vô hướng hay, với một chất lưu, là độ xoáy.

::: figure fig:dvc-loop {fig=f3-06-loop width=1}
(a) Một vòng kín hình vuông nhỏ trong mặt phẳng, đi ngược chiều kim đồng hồ, trong một dòng chảy $\mathbf{v}$. Trên mỗi cạnh, phần của $\mathbf{v}$ dọc theo cạnh được vẽ ra. (b) Một dòng chảy $v_x$ tăng theo $y$: ở cạnh trên nó ngược chiều vòng kín nhiều hơn mức nó cùng chiều ở cạnh dưới.
:::

Mỗi số hạng của @eq:dvc-curl-z ghép một thành phần với trục kia. Divergence hỏi $v_x$ có tăng dọc theo $x$ không; rôta hỏi $v_y$ có tăng dọc theo $x$ không và $v_x$ có tăng dọc theo $y$ không. Một dòng chảy $v_x$ ở cạnh trên của vòng kín lớn hơn ở cạnh dưới đẩy người đi lùi lại ở cạnh trên nhiều hơn mức nó đẩy người đó tiến lên ở cạnh dưới, và lưu số ngược chiều kim đồng hồ là âm. Đó là dấu trừ.

## Ba thành phần

Một vòng kín trong mặt phẳng $yz$ cho thành phần $x$, và một vòng kín trong mặt phẳng $zx$ cho thành phần $y$. Các chữ cái xoay vòng theo thứ tự $x \to y \to z \to x$, và mỗi vòng kín được đi ngược chiều kim đồng hồ khi nhìn từ đầu dương của trục của chính nó:
$$ \nabla \times \mathbf{v} = \left(\frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z}\right)\hat{\mathbf{x}} + \left(\frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x}\right)\hat{\mathbf{y}} + \left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right)\hat{\mathbf{z}} . $$ {#eq:dvc-curl}
Dạng này là dạng của tích có hướng trong @eq:vec-cross-components, với $\nabla$ ở vị trí của vectơ thứ nhất: mỗi thành phần của rôta là đạo hàm của một thành phần của $\mathbf{v}$ dọc theo một trục thứ hai, trừ đi đạo hàm của thành phần thứ hai dọc theo trục thứ nhất. Rôta của một trường vectơ là một trường vectơ.

Hướng của rôta tại một điểm là trục của vòng kín có nhiều lưu số nhất trên một đơn vị diện tích, và độ lớn của nó là mật độ lưu số đó. Một vòng kín nghiêng góc $\theta$ so với vòng kín tốt nhất này, với trục của nó quay đi góc $\theta$, có mật độ lưu số $|\nabla \times \mathbf{v}| \cos\theta$, thành phần của rôta dọc theo trục của nó. Dấu tuân theo quy tắc bàn tay phải mà @fig:dvc-right-hand cho thấy: nếu các ngón tay cong theo dòng chảy quanh vòng kín, ngón cái chỉ dọc theo rôta. Một dòng chảy quay ngược chiều kim đồng hồ khi nhìn từ trên xuống có rôta hướng lên.

::: figure fig:dvc-right-hand {fig=f3-06-right-hand width=0.7}
Hướng của rôta. Các ngón tay của bàn tay phải cong quanh một vòng kín nhỏ theo chiều của dòng chảy; ngón cái cho hướng của $\nabla \times \mathbf{v}$, dọc theo trục của vòng kín.
:::

## Bánh xe cánh gạt

Một bánh xe nhỏ với các cánh nhẹ, giữ tại một điểm trong dòng chảy với trục cố định và quay tự do, là phép thử của rôta (@fig:dvc-paddle-wheel). Cho bánh xe có hai cánh tay vuông góc với nhau, mỗi cánh tay có độ dài nhỏ $2\ell$, dọc theo $x$ và $y$, và cho mỗi cánh tay chuyển động cùng với nước ở hai đầu của nó.

::: figure fig:dvc-paddle-wheel {fig=f3-06-paddle-wheel width=1 interactive=paddle-wheel}
Một bánh xe cánh gạt nhỏ với hai cánh tay vuông góc, trong một dòng chảy $v_x$ tăng theo $y$. (a) Dòng chảy mang đầu trên của cánh tay thẳng đứng nhanh hơn đầu dưới, và làm cánh tay đó quay theo chiều kim đồng hồ. Cánh tay nằm ngang gặp cùng một dòng chảy ở cả hai đầu và không quay. (b) Bánh xe quay với trung bình của hai tốc độ đó, bằng một nửa sự quay của cánh tay thẳng đứng.
:::

Cánh tay dọc theo $x$ có hai đầu tại $x \pm \ell$. Nước mang đầu phải đi lên với $v_y(x + \ell, y)$ và đầu trái với $v_y(x - \ell, y)$, nên cánh tay quay ngược chiều kim đồng hồ với tốc độ
$$ \frac{v_y(x + \ell, y) - v_y(x - \ell, y)}{2\ell} \approx \frac{\partial v_y}{\partial x} . $$
Cánh tay dọc theo $y$ có hai đầu tại $y \pm \ell$. Nước mang đầu trên sang phải với $v_x(x, y + \ell)$ và đầu dưới với $v_x(x, y - \ell)$, và cánh tay quay ngược chiều kim đồng hồ với $-\partial v_x/\partial y$. Nếu hai tốc độ khác nhau, hai cánh tay nước tách xa nhau về góc, và bánh xe cứng không thể theo cả hai. Một cánh tay ở bất kì góc nào khác quay với một tốc độ pha trộn cả hai, và trung bình trên mọi hướng của các cánh tay là trung bình của hai tốc độ. Các cánh chịu lực đẩy của nước ở mọi phía, và bánh xe quay với tốc độ trung bình đó:
$$ \omega = \frac12\left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right) = \frac12\,(\nabla \times \mathbf{v})_z . $$ {#eq:dvc-paddle}
Một bánh xe cánh gạt nhỏ quay với một nửa rôta. Với trục dọc theo rôta nó quay nhanh nhất, với $\tfrac12|\nabla \times \mathbf{v}|$; với trục lệch khỏi rôta nó quay chậm hơn. Với chính nước, một phần tử nhỏ quay với cùng tốc độ, $\tfrac12\nabla \times \mathbf{v}$, trong khi nó cũng bị kéo giãn và trượt. Năm 1858, Helmholtz dùng một nửa rôta này làm tốc độ quay của các phần của một chất lưu [@helmholtz1858].

Một bánh xe không quay không có nghĩa là nước không chuyển động hay các đường dòng của nó thẳng. Nó có nghĩa là sự quay của hai cánh tay triệt tiêu nhau: một cánh tay quay theo một chiều và cánh tay kia quay ngược lại nhanh như vậy, hoặc không cánh tay nào quay. @sec:dvc-examples đưa ra các dòng chảy thuộc cả hai loại.

## Sự quay của một dòng sông

::: example ex:dvc-river (Sự quay của một dòng sông)
Dòng sông của @ex:grd-river có bề rộng $W = \qty{20}{m}$, và dòng chảy $\mathbf{v} = v_\text{max}(1 - 4y^2/W^2)\,\hat{\mathbf{x}}$ của nó có $v_\text{max} = \qty{1.5}{m/s}$, với $x$ theo chiều xuôi dòng, $y$ từ giữa sông về phía bờ trái khi bạn nhìn xuôi dòng, và $z$ hướng lên. Tìm rôta của dòng chảy, và tốc độ cùng chu kì quay của một bánh xe cánh gạt nhỏ có trục thẳng đứng ở gần bờ trái và tại $y = \qty{5.0}{m}$ (@fig:dvc-river).

*Ước lượng.* Gần bờ, tốc độ giảm từ khoảng \qty{1.5}{m/s} xuống không trên khoảng một nửa bề rộng, \qty{10}{m}, nên độ trượt vào cỡ $\qty{0.15}{s^{-1}}$; dạng vận tốc dốc nhất ở bờ, nên rôta ở đó sẽ lớn hơn, có lẽ lớn gấp đôi.

*Rôta.* Thành phần duy nhất là $v_x$, và nó chỉ phụ thuộc vào $y$. Theo @eq:dvc-curl số hạng duy nhất còn lại là
$$ (\nabla \times \mathbf{v})_z = -\frac{\partial v_x}{\partial y} = \frac{8 v_\text{max}\,y}{W^2} . $$
Ở bờ trái, $y = W/2 = \qty{10}{m}$, giá trị này là $4v_\text{max}/W = \qty{0.30}{s^{-1}}$, và tại $y = \qty{5.0}{m}$ nó là $\qty{0.15}{s^{-1}}$. Nó hướng lên: nhìn từ trên xuống, nước gần bờ trái quay ngược chiều kim đồng hồ.

*Bánh xe.* Theo @eq:dvc-paddle, một bánh xe gần bờ trái quay với $\omega = \qty{0.15}{rad/s}$, mỗi vòng mất
$$ T = \frac{2\pi}{\omega} = \frac{2\pi}{\qty{0.15}{rad/s}} = \qty{41.9}{s} , $$
và tại $y = \qty{5.0}{m}$ nó quay với \qty{0.075}{rad/s}, mỗi vòng mất \qty{83.8}{s}. Ở giữa sông, $y = 0$, nó không quay, và gần bờ phải, tại $y$ âm, nó quay theo chiều kim đồng hồ.

*Kiểm tra.* Ở phía bên trái, nước ở giữa sông chuyển động nhanh hơn nước gần bờ, nên nó đẩy mặt bánh xe hướng về giữa sông xuôi dòng nhanh hơn mặt hướng về bờ. Nhìn từ trên xuống, với dòng chảy sang phải và bờ trái ở phía trên, mặt dưới của bánh xe chuyển động sang phải nhanh hơn mặt trên, và bánh xe quay ngược chiều kim đồng hồ. Đơn vị của $v_\text{max}\,y/W^2$ là $(\mathrm{m/s})\,\mathrm{m}/\mathrm{m^2} = \mathrm{s^{-1}}$.
:::

::: figure fig:dvc-river {fig=f3-06-river width=1}
(a) Dòng chảy của một dòng sông thẳng bề rộng $W$, nhanh nhất ở giữa, với ba bánh xe cánh gạt: một ở giữa và mỗi bánh ở nửa đường tới mỗi bờ. (b) Rôta của dòng chảy theo bề ngang sông, bằng không ở giữa và lớn nhất ở hai bờ, với dấu ngược nhau ở hai phía.
:::

Các đường dòng trong một dòng sông thẳng là những đường thẳng, và mỗi đường đều làm quay một bánh xe cánh gạt trừ đường ở giữa. Sự quay đến từ sự thay đổi của tốc độ theo phương ngang dòng chảy, không phải từ một chỗ uốn của các đường dòng.

::: check chk:dvc-turning
1. Tìm rôta của $\mathbf{v} = 3y\,\hat{\mathbf{x}} + 5x\,\hat{\mathbf{y}}$. Một bánh xe cánh gạt nhỏ có trục thẳng đứng quay theo chiều nào, và với tốc độ bao nhiêu?
2. Tìm rôta của $\mathbf{v} = yz\,\hat{\mathbf{x}} + zx\,\hat{\mathbf{y}} + xy\,\hat{\mathbf{z}}$.
3. Một dòng chảy có rôta $\nabla \times \mathbf{v} = (\qty{0.40}{s^{-1}})\,\hat{\mathbf{z}}$ tại một điểm. Một bánh xe cánh gạt nhỏ ở đó có trục dọc theo $\hat{\mathbf{x}}$. Nó có quay không?
4. Lưu số quanh một hình vuông nhỏ cạnh \qty{2.0}{cm} trong một dòng chảy là \qty{6.0e-5}{m^2/s}, đi ngược chiều kim đồng hồ. Ước lượng thành phần của rôta dọc theo trục của hình vuông.
:::
