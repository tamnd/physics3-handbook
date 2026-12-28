---
title: Phương trình cho khoảng cách
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/06-agm-radial.md
source_hash: "64f68173"
translator: agent
reviewed_by: ""
---

Sao chổi Halley rơi về phía Mặt Trời hàng chục năm mà không bao giờ đâm vào đó. Mômen động lượng làm nó quay ra. Trong cơ học, ta đã gói điều này vào một hình vẽ: thế năng hiệu dụng của @eq:effective-potential, với một bức tường quanh tâm làm bằng mômen động lượng. Chuyển động trong không gian trở thành chuyển động trên một đường thẳng. Với sóng, ta có làm được như thế không? Được, và rất đáng làm. Một phương trình có ba biến trở thành một phương trình chỉ có một biến, mà loại ấy thì bạn đã giải nhiều rồi.

## Cách bao xa, và theo hướng nào

Giả sử thế năng chỉ phụ thuộc vào khoảng cách $r$. Lực hấp dẫn là như thế, và lực mà hạt nhân kéo electron cũng vậy. Theo Mục 2, năng lượng, $L^2$ và $L_z$ có thể cùng xác định. Vậy ta tìm những trạng thái có dạng "hàm của khoảng cách nhân với hàm điều hoà cầu". Động năng làm gì với một tích như thế?

::: derivation der:agm-side-step (Động năng tại một điểm)
Hãy chọn trục $z$ sao cho nó đi qua điểm mà ta đang xét, ở khoảng cách $r$ kể từ tâm. Ta được tuỳ ý chọn các trục, nên không mất gì cả. Ta cần các đạo hàm bậc hai theo $x$, $y$ và $z$.

*Theo $z$.* Đây là hướng đi thẳng ra xa tâm. Đạo hàm là $\partial^2\psi/\partial r^2$.

*Theo $x$.* Đây là một bước sang bên, @fig:agm-side-step. Sau một bước nhỏ $s$, có hai thứ đã thay đổi. Khoảng cách bây giờ là $\sqrt{r^2 + s^2}$, tức là $r + s^2/2r$. Còn hướng đã quay một góc $\alpha = s/r$ quanh trục $y$. Vậy đến bậc $s^2$
$$ \psi(s) = \psi + \frac{s^2}{2r}\,\frac{\partial\psi}{\partial r} + \frac{s}{r}\,\frac{\partial\psi}{\partial\alpha} + \frac{s^2}{2r^2}\,\frac{\partial^2\psi}{\partial\alpha^2} . $$
Đạo hàm bậc hai bằng hai lần thừa số của $s^2$, tức là $\frac1r\,\partial\psi/\partial r + \frac{1}{r^2}\,\partial^2\psi/\partial\alpha^2$. Phép quay quanh $y$ là việc của $\hat{L}_y$, nên $\hat{L}_y^2 = -\hbar^2\,\partial^2/\partial\alpha^2$ (@eq:agm-small-turn).

*Theo $y$.* Cũng như thế, với $\hat{L}_x$ thay cho $\hat{L}_y$.

*Cộng lại.* Nhân với $-\hbar^2$ rồi cộng cả ba:
$$ \hat{p}^2\,\psi = -\hbar^2\left(\frac{\partial^2\psi}{\partial r^2} + \frac2r\,\frac{\partial\psi}{\partial r}\right) + \frac{1}{r^2}\,\bigl(\hat{L}_x^2 + \hat{L}_y^2\bigr)\,\psi . $$
Tại một điểm trên trục $z$, phép quay quanh $z$ không dời gì cả. Vậy ở đó $\hat{L}_z^2\psi$ bằng không, và ta được phép cộng nó vào. Dấu ngoặc trở thành $\hat{L}^2$, mà $\hat{L}^2$ thì không quan tâm ta đã chọn trục thế nào.
:::

::: figure fig:agm-side-step {fig=q2-07-side-step width=1}
Một bước nhỏ $s$ sang bên, ở khoảng cách $r$ kể từ tâm. Khoảng cách mới dài thêm $s^2/2r$, còn hướng đã quay một góc $s/r$. Bước này vẽ to hơn thật rất nhiều.
:::

Vậy động năng có hai phần. Một phần thuộc về chuyển động ra và vào, phần kia là $L^2/2mr^2$, giống như trong cơ học.

Phần thứ nhất có một số hạng khó chịu chứa $2/r$. Nó biến mất nếu ta viết hàm của khoảng cách dưới dạng $u(r)/r$. Khi đó
$$ \psi = \frac{u(r)}{r}\;Y_l^{m_l}(\theta, \phi) , \qquad \left(\frac{\partial^2}{\partial r^2} + \frac2r\,\frac{\partial}{\partial r}\right)\frac{u}{r} = \frac{u''}{r} . $$ {#eq:agm-u}
Hãy đặt vào $\hat{H}\psi = E\psi$. Hàm điều hoà cầu không bị động đến, và nó bị giản ước cùng với thừa số $1/r$:
$$ -\frac{\hbar^2}{2m}\,u'' + \left(U(r) + \frac{\hbar^2\,l(l + 1)}{2mr^2}\right)u = E\,u . $$ {#eq:agm-radial}

Đây đúng là phương trình của Chương 2 cho một hạt trên đường thẳng, không khác một chữ (@eq:sst-tise). Dấu ngoặc là thế năng hiệu dụng. So với một đường thẳng thật thì có hai điểm khác. Khoảng cách không bao giờ âm, nên đường thẳng bắt đầu tại $r = 0$. Và ở đó $u$ phải bằng không, vì $u/r$ phải giữ giá trị hữu hạn. Cứ như là có một bức tường cứng dựng ở tâm. Bạn đã dùng bức tường này cho deuteron trong @exr:sst-deuteron.

Ý nghĩa của $u$ cũng đơn giản. Xác suất gặp hạt ở khoảng cách từ $r$ đến $r + \mathrm{d}r$, theo hướng nào cũng được, là
$$ \mathrm{d}P = |u(r)|^2\,\mathrm{d}r . $$ {#eq:agm-shell}
Thể tích của lớp vỏ có thừa số $r^2$, và nó khử mất $1/r^2$ trong $|\psi|^2$.

Trong @eq:agm-radial có thiếu một thứ, và đó là tin vui. Không có $m_l$ trong phương trình. Vậy cả $2l + 1$ trạng thái của một cột có cùng năng lượng, trong bất kì trường nào hướng về một tâm. Tính đối xứng lại làm xong việc của nó: phép quay đưa một trong các trạng thái ấy đến một tổng của những trạng thái khác, mà quay thì không tốn năng lượng.

## Bức tường của mômen động lượng

Số hạng thứ hai trong dấu ngoặc là **hàng rào li tâm**. Đó không phải là một lực mới. Đó là động năng của chuyển động quanh tâm, viết thành hàm của $r$. Gần tâm, chuyển động này rất đắt. Với một electron có $l = 1$, số hạng ấy bằng $\qty{7.6}{eV}$ tại $r = \qty{0.1}{nm}$, và khi khoảng cách còn một nửa thì nó lớn gấp bốn.

::: figure fig:agm-centrifugal {fig=q2-07-centrifugal width=1}
Ba thế năng đã cộng thêm hàng rào li tâm, với $l = 0$, 1 và 2. (a) Một giếng tròn có tường cứng. (b) Một lò xo kéo về tâm theo mọi hướng. (c) Lực hút có thế năng $1/r$, như của một hạt nhân. Các đường cong có $l = 0$ là chính các thế năng ấy.
:::

@fig:agm-centrifugal cho thấy hàng rào làm gì với ba thế năng. Với $l = 0$ thì không có gì thay đổi. Với $l \ge 1$ thì đường vào tâm bị chặn, và chỗ thấp nhất của đường cong dời ra xa. Một giếng sâu có thể có trạng thái liên kết với $l = 0$ mà không có trạng thái nào với $l$ lớn, vì hàng rào đã nâng đáy giếng lên.

Gặp một bức tường như thế, sóng cư xử ra sao? Gần tâm, hàng rào lớn hơn $U$ và $E$ rất nhiều, nên ta hãy quên hai đại lượng này đi.

::: derivation der:agm-near-centre (Hàm ở gần tâm)
Từ @eq:agm-radial chỉ còn lại $u'' = l(l + 1)\,u/r^2$. Hãy thử một luỹ thừa, $u = r^s$. Khi đó $s(s - 1) = l(l + 1)$. Một nghiệm là $s = l + 1$, nghiệm kia là $s = -l$.

Nếu $l \ge 1$ thì nghiệm thứ hai ra vô cùng ở tâm, nên bị loại. Với $l = 0$ nó là một hằng số, và như thế thì trái với quy tắc $u(0) = 0$. Vậy
$$ u \propto r^{\,l + 1} , \qquad \psi \propto r^{\,l}\;Y_l^{m_l} \qquad \text{với các giá trị nhỏ của } r . $$ {#eq:agm-near-centre}
:::

$l$ càng lớn thì lúc đầu hàm càng nằm sát số không, @fig:agm-near-centre. Chỉ các trạng thái có $l = 0$ mới có mật độ ở ngay tại tâm. Ở mọi trạng thái khác, bạn không bao giờ gặp hạt ở đó. Điều này có một hệ quả thật. Trong nguyên tử, các electron có $l = 0$ chạm đến hạt nhân, và chúng cảm thấy kích thước cũng như từ tính của nó. Các electron khác thì hầu như không.

::: figure fig:agm-near-centre {fig=q2-07-near-centre width=0.85}
Thừa số $u/r$ của hàm sóng ở các trạng thái thấp nhất có $l = 0$, 1, 2 và 3. Hạt ở trong một giếng tròn bán kính $R$. Mọi đường cong được vẽ với cùng một giá trị lớn nhất.
:::

## Một giếng tròn

Bây giờ là một ví dụ trọn vẹn. Một hạt chuyển động tự do bên trong một quả cầu bán kính $R$ và không ra ngoài được. Đây là chiếc hộp của Mục 1 với hình dạng khác, và là một mô hình khá tốt cho một tinh thể tròn tí hon.

*Không có mômen động lượng.* Với $l = 0$, dấu ngoặc trong @eq:agm-radial bằng không ở bên trong. Vậy $-\frac{\hbar^2}{2m}u'' = Eu$ với $u = 0$ tại $r = 0$ và tại $r = R$. Đó là chiếc hộp trên đường thẳng, có độ dài $R$. Ta chép lại kết quả:
$$ u = \sqrt{\frac2R}\,\sin\frac{n\pi r}{R} , \qquad E = \frac{h^2n^2}{8mR^2} . $$ {#eq:agm-round-zero}

*Có mômen động lượng.* Với $l = 1$, nghiệm là $u = \frac{\sin kr}{kr} - \cos kr$, trong đó $E = \hbar^2k^2/2m$. Bạn kiểm tra được điều này trong @exr:agm-round-one. Nó phải bằng không ở bức tường, nên $\tan kR = kR$. Nghiệm đầu tiên là $kR = 4{,}493$. Với $l$ lớn hơn, các hàm dài hơn, nhưng cách làm vẫn thế.

::: figure fig:agm-round-well {fig=q2-07-round-well width=1}
Các mức của một giếng tròn có tường cứng, tính theo mức thấp nhất. Mỗi cột ứng với một $l$, và mỗi vạch ngắn là một trạng thái. Dưới các cột là những chữ cái thường dùng để gọi chúng.
:::

@fig:agm-round-well vẽ các mức thấp nhất. Thứ tự là $l = 0$, 1, 2, rồi lại $l = 0$. Các chữ s, p, d, f cho $l = 0$, 1, 2, 3 bắt nguồn từ tên của các vạch phổ vào thế kỉ 19. Ngày nay chúng không còn nghĩa gì, nhưng ai cũng dùng. Trước chữ cái có một con số. Ở đây nó đếm các mức trong cột, nên mức thứ hai có $l = 0$ là 2s.

::: example ex:agm-dot (Bước đầu tiên trong một tinh thể tròn)
Người ta nuôi được tinh thể cađimi selenua thành những quả cầu nhỏ. Electron ở trong đó chuyển động như thể khối lượng của nó là $0{,}13\,m_\mathrm{e}$. Hãy tìm bước từ 1s lên 1p trong một quả cầu đường kính $\qty{4.3}{nm}$ và so với phép đo.

*Mức thấp nhất.* $R = \qty{2.15}{nm}$. Với electron tự do và $\qty{1}{nm}$, đơn vị là $\qty{0.376}{eV}$. Vậy $E_\mathrm{1s} = 0{,}376/(0{,}13 \times 2{,}15^2) = \qty{0.626}{eV}$.

*Mức kế tiếp.* $E_\mathrm{1p} = E_\mathrm{1s}\,(4{,}493/\pi)^2 = 2{,}046\,E_\mathrm{1s}$. Bước nhảy là $1{,}046 \times 0{,}626 = \qty{0.65}{eV}$.

*Đo được.* Người ta đã khảo sát ba loại quả cầu như thế, đường kính trung bình 3,15; 3,8 và $\qty{4.3}{nm}$. Khi ánh sáng đã đưa một electron vào mức 1s, quả cầu hấp thụ ánh sáng hồng ngoại. Các đỉnh nằm giữa 0,5 và $\qty{0.3}{eV}$ [@guyot1998]. Với những quả cầu nhỏ nhất, công thức của ta cho $\qty{1.2}{eV}$.

*Nhận xét.* Quả cầu nhỏ đi thì bước nhảy lớn lên, đúng như phải thế. Nhưng các con số lớn hơn thực tế khoảng hai lần. Tường của một tinh thể thật không cứng. Sóng lấn ra ngoài một chút, như trong @sec:sst-finite-well, và sóng dài hơn thì có ít năng lượng hơn.
:::

Cũng các mức ấy còn xuất hiện ở một nơi khác. Trong một giọt natri nhỏ, mỗi nguyên tử góp một electron có thể chạy khắp cả giọt. @exr:agm-sodium-clusters để bạn tìm ra những giọt nào bền nhất, chỉ nhờ @fig:agm-round-well.

::: check chk:agm-radial
1. Vì sao $u(0) = 0$, trong khi $\psi$ không nhất thiết bằng không ở tâm?
2. Một hạt chuyển động tự do, với $U = 0$ ở khắp nơi. Trong @eq:agm-radial với $l = 2$ có hàng rào li tâm không? Có lực nào tác dụng lên hạt không?
3. Trong một giếng tròn, mức 1p có ba trạng thái. Điều gì xảy ra với chúng nếu bạn ép quả cầu bẹt đi một chút?
:::
