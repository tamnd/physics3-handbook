---
title: Dựng một trạng thái bất kì từ các trạng thái của hộp
source: content/Q2-quantum-mechanics/02-stationary-states/02-sst-many-states.md
source_hash: "82c728da"
translator: agent
reviewed_by: ""
---

Mỗi trạng thái của hộp có một năng lượng, và nó đứng yên. Một electron thật ít khi bắt đầu ở một trạng thái như vậy. Nó có thể bắt đầu trong một góc của hộp, hoặc với một hình dạng còn lại từ một hộp khác. Mục này cho thấy ta không cần thêm điều gì mới. Khởi đầu nào cũng là tổng của những trạng thái ta đã có.

## Tổng cũng là nghiệm

Phương trình Schrödinger là tuyến tính. Lấy hai nghiệm, nhân mỗi nghiệm với một số phức rồi cộng lại: kết quả vẫn là nghiệm (@sec:wfn-two-slits đã dùng điều này cho sóng của hai khe). Mỗi trạng thái $\psi_n$ của hộp, với đồng hồ riêng của nó, là một nghiệm. Vậy tổng
$$ \Psi(x,t) = \sum_{n=1}^{\infty} c_n\,\psi_n(x)\,e^{-iE_nt/\hbar} $$ {#eq:sst-sum}
là nghiệm với mọi số phức $c_n$. Các nhà vật lí gọi nó là một **chồng chất trạng thái**. Mỗi số hạng giữ năng lượng riêng và đồng hồ riêng của nó.

Ở đây cần một lời nhắc. Tổng này thoả mãn phương trình có thời gian, nhưng không thoả mãn phương trình của một năng lượng, @eq:sst-tise. Áp dấu ngoặc của @eq:sst-mean-energy lên $c_1\psi_1 + c_2\psi_2$, bạn được $c_1E_1\psi_1 + c_2E_2\psi_2$. Đó không phải là một con số nhân với tổng ban đầu, vì $E_1$ khác $E_2$. Một chồng chất của hai năng lượng không có năng lượng nào của riêng nó.

Tổng này tạo ra được bao nhiêu hình dạng ban đầu? Lúc $t = 0$, mọi đồng hồ cùng chỉ một hướng, và @eq:sst-sum là một tổng các hàm sin:
$$ \Psi(x,0) = \sum_{n=1}^{\infty} c_n\,\sqrt{\frac{2}{a}}\,\sin\frac{n\pi x}{a} . $$ {#eq:sst-start}
Đó chính là chuỗi Fourier của sợi dây (@sec:stw-fourier-series). Nó tạo ra được mọi hình dạng mà sợi dây có thể có. Một sợi dây vừa được gảy rung với nhiều mode cùng lúc, và mỗi mode có biên độ của nó. Cũng như thế, một electron trong hộp ở trong nhiều trạng thái cùng lúc.

## Hai trạng thái không có diện tích chung

Bây giờ là câu hỏi thực tế. Hình dạng ban đầu đã cho. Bạn tìm các số $c_n$ bằng cách nào?

Công cụ là một tính chất của các hàm sin. Nhân hai trạng thái khác nhau với nhau, rồi cộng tích ấy trên cả hộp. Kết quả là không:
$$ \int_0^a \psi_m(x)\,\psi_n(x)\,\mathrm{d}x = \begin{cases} 1 & m = n , \\ 0 & m \ne n . \end{cases} $$ {#eq:sst-orthonormal}
M2 đã tính tích phân này cho các mode của sợi dây, @eq:stw-orthogonality. Thừa số $2/a$ của các trạng thái đã chuẩn hoá biến $a/2$ ở đó thành 1. @fig:sst-products cho thấy vì sao diện tích của $\psi_1\psi_2$ bằng không. Ở nửa trái, hai sóng cùng dấu, còn ở nửa phải chúng trái dấu. Mỗi mảnh diện tích dương có một mảnh âm bằng nó.

::: figure fig:sst-products {fig=q2-02-products width=1}
Tích của hai trạng thái của hộp và diện tích dưới nó. (a) $\psi_1\psi_1$ dương ở mọi nơi, và diện tích của nó bằng 1. (b) $\psi_1\psi_2$ và (c) $\psi_1\psi_3$ có chỗ dương, có chỗ âm. Diện tích của chúng cộng lại bằng không.
:::

Các trạng thái có tính chất này được gọi là trực giao. Từ ấy có nghĩa là "vuông góc với nhau", và hình ảnh đằng sau nó rất đáng nhớ. Một mũi tên trên mặt phẳng có một phần dọc theo $x$ và một phần dọc theo $y$. Muốn tìm phần dọc theo $x$, bạn chiếu mũi tên lên trục ấy. Các trạng thái $\psi_n$ là các trục, trạng thái ban đầu là mũi tên, và $c_n$ là phần của nó dọc theo trục $n$. Tích phân làm việc chiếu ấy.

::: derivation der:sst-coefficients (Cách tìm một biên độ)
Viết khởi đầu thành $\Psi(x,0) = \sum_n c_n\psi_n(x)$. Nhân cả hai vế với trạng thái $\psi_m$ mà bạn đang hỏi, rồi lấy tích phân trên cả hộp:
$$ \int_0^a \psi_m\,\Psi(x,0)\,\mathrm{d}x = \sum_n c_n \int_0^a \psi_m\,\psi_n\,\mathrm{d}x . $$
Theo @eq:sst-orthonormal, mọi tích phân ở vế phải đều bằng không, trừ tích phân có $n = m$ thì bằng 1. Chỉ còn lại $c_m$.
:::

Vậy mỗi biên độ là một tích phân, độ chồng phủ của khởi đầu với trạng thái ấy:
$$ c_n = \int_0^a \psi_n^*(x)\,\Psi(x,0)\,\mathrm{d}x . $$ {#eq:sst-overlap}
Dấu sao không làm gì với các hàm sin thực của hộp. Ta viết nó vì ở những bài toán khác có trạng thái là hàm phức.

Các biên độ có cùng tuân theo một quy tắc nào không? Khởi đầu đã được chuẩn hoá. Thay tổng vào $\int|\Psi|^2\,\mathrm{d}x = 1$ rồi nhân ra. Mọi tích của hai trạng thái khác nhau có tích phân bằng không, và phần còn lại là
$$ \sum_{n=1}^{\infty} |c_n|^2 = 1 . $$ {#eq:sst-total}
Với sợi dây, đó là đẳng thức Parseval, @eq:stw-parseval. Ở đây nó có ý nghĩa sâu hơn. Các số $|c_n|^2$ là những số dương có tổng bằng 1, giống như các xác suất. @sec:sst-motion sẽ nói chúng là xác suất của cái gì. Còn khi tính toán, @eq:sst-total là một phép kiểm tra không mất công. Nếu các bình phương của bạn cộng lại lớn hơn 1 thì có chỗ sai.

## Một mái lều trong hộp

Cách tốt nhất để tin một phương pháp là thử nó với một hình dạng chẳng giống hàm sin chút nào.

::: example ex:sst-tent (Mái lều)
Một electron bắt đầu với hàm sóng hình mái lều: nó đi lên theo đường thẳng từ vách trái đến giữa hộp, rồi đi xuống theo đường thẳng đến vách phải. Tìm các biên độ của nó.

Trước hết là chiều cao $A$ của mái lều. Bình phương của một đường thẳng đi từ 0 lên $A$ có trung bình là $A^2/3$. Vậy điều kiện chuẩn hoá là $A^2a/3 = 1$, và $A = \sqrt{3/a}$.

Mái lều là hình dạng của sợi dây được gảy ở giữa. M2 đã có các hệ số của nó, @eq:stw-pluck-coefficients. Khi gảy ở $a/2$ với độ cao $A$, chúng là $b_n = (8A/n^2\pi^2)\sin(n\pi/2)$. Trạng thái $\psi_n$ là $\sqrt{2/a}$ nhân với một hàm sin, nên $c_n = b_n\sqrt{a/2}$:
$$ c_n = \frac{4\sqrt{6}}{\pi^2n^2}\,\sin\frac{n\pi}{2} . $$
Mọi $n$ chẵn đều cho không. Phải như vậy: mái lều soi trong một tấm gương đặt ở giữa thì vẫn như cũ, còn các trạng thái chẵn thì đổi dấu trong gương ấy. Với các $n$ lẻ, các bình phương là
$$ |c_1|^2 = \frac{96}{\pi^4} = 0.9855 , \qquad |c_3|^2 = \frac{96}{81\pi^4} = 0.0122 , \qquad |c_5|^2 = \frac{96}{625\pi^4} = 0.0016 . $$
Ba số này cộng lại được 0,9993. Phần còn lại của tổng vô hạn chia nhau 0,0007 cuối cùng.
:::

@fig:sst-tent cho thấy tổng dựng nên mái lều thế nào. Riêng trạng thái thấp nhất đã gần giống nó. Số hạng tiếp theo làm cho đỉnh nhọn hơn. Sau ba số hạng, chỉ còn góc nhọn là vẫn tròn.

::: figure fig:sst-tent {fig=q2-02-tent width=1}
Mái lều (nét đứt) và tổng của các số hạng đầu tiên (nét đậm). (a) Một số hạng. (b) Hai số hạng, $n = 1$ và 3. (c) Các xác suất $|c_n|^2$ trên một thang mà mỗi nấc là một thừa số mười.
:::

## Chiếc hộp nhảy

Bây giờ đến một khởi đầu mà thiên nhiên làm ra được. Một electron ở trạng thái thấp nhất của một hộp rộng $a$. Lúc $t = 0$, vách phải nhảy lùi ra, và hộp rộng gấp đôi.

Electron làm gì vào lúc ấy? Nếu vách nhảy đủ nhanh thì nó không làm gì cả. "Đủ nhanh" nghĩa là trong một thời gian ngắn hơn nhiều so với một vòng quay của đồng hồ, $h/E_1$. Phương trình Schrödinger cho $\Psi$ một tốc độ thay đổi hữu hạn, nên nếu không có thời gian thì nó không thay đổi được. Ngay sau cú nhảy, hàm sóng vẫn là nửa sóng cũ ở nửa trái của hộp, và bằng không ở nửa phải.

Hình dạng này là một trạng thái dừng của hộp cũ. Nó không phải là trạng thái dừng của hộp mới. Trong hộp mới, nó là một chồng chất.

::: example ex:sst-doubled (Hộp rộng gấp đôi)
Hộp mới rộng $2a$. Các trạng thái của nó là $\sqrt{1/a}\,\sin(n\pi x/2a)$, và theo @eq:sst-box, các năng lượng của nó là $E'_n = n^2E_1/4$. Tìm các xác suất $|c_n|^2$.

Độ chồng phủ chỉ cần tích phân từ 0 đến $a$, vì ra ngoài đó trạng thái cũ bằng không:
$$ c_n = \frac{\sqrt{2}}{a}\int_0^a \sin\frac{\pi x}{a}\,\sin\frac{n\pi x}{2a}\,\mathrm{d}x . $$
Với $n = 2$, hai hàm sin trùng nhau, và tích phân là $a/2$. Vậy $c_2 = 1/\sqrt{2}$, và
$$ |c_2|^2 = \frac{1}{2} = 0.500 . $$
Với các $n$ khác, dùng $\sin\alpha\sin\beta = \tfrac12[\cos(\alpha - \beta) - \cos(\alpha + \beta)]$. Kết quả là
$$ c_n = \frac{4\sqrt{2}}{\pi(4 - n^2)}\,\sin\frac{n\pi}{2} . $$
Các $n$ chẵn khác cho không. Các $n$ lẻ cho
$$ |c_1|^2 = \frac{32}{9\pi^2} = 0.360 , \qquad |c_3|^2 = \frac{32}{25\pi^2} = 0.130 , \qquad |c_5|^2 = \frac{32}{441\pi^2} = 0.007 . $$
Năm số đầu tiên cộng lại được 0,997 (@fig:sst-doubled).
:::

::: figure fig:sst-doubled {fig=q2-02-doubled width=1}
(a) Trạng thái cũ trong hộp mới, cùng với trạng thái thấp nhất mới (nét đứt). (b) Các mức của hộp cũ và của hộp mới. Mỗi mức cũ cũng là một mức của hộp mới. (c) Xác suất $|c_n|^2$ của các mức mới.
:::

@fig:sst-doubled trả lời hai câu hỏi đầu tiên ở đầu chương. Các mức của hộp rộng là $n^2E_1/4$. Với $n = 2, 4, 6$, chúng là $E_1$, $4E_1$, $9E_1$: mọi mức cũ đều còn, và các mức mới hiện ra xen giữa. Không cần công thức bạn cũng thấy được điều này. Hai nửa sóng có độ dài cũ đặt cạnh nhau thì vừa khít hộp rộng gấp đôi.

Electron có mất năng lượng khi vách nhảy không? Mức thấp nhất đã hạ xuống $E_1/4$, nên bạn có thể nghĩ là có. Nhưng năng lượng trung bình phụ thuộc vào hàm sóng (@eq:sst-mean-energy), mà hàm sóng thì không thay đổi. Năng lượng trung bình vẫn là $E_1$. Quả bóng trong hộp cũng thế. Nếu vách đã đi mất trước khi bóng đến, bóng không chạm vào vách, và nó giữ nguyên năng lượng. Chỉ một vách lùi ra từ từ, trong lúc quả bóng nảy vào nó, mới lấy bớt năng lượng.

## Hình dạng nào cũng được sao?

Còn hai điều kiện. Khởi đầu phải được chuẩn hoá, và nó phải vừa với hộp, với $\Psi = 0$ ở ngoài. Khi đó tổng trong @eq:sst-start cho lại đúng nó. Chứng minh cho mọi hình dạng như thế thuộc về toán học (math3:N8).

Một hình dạng có bước nhảy ở bên trong hộp cũng có chuỗi của nó, nhưng phải trả giá. Các biên độ của nó chỉ giảm theo $1/n$, và năng lượng trung bình $\sum_n|c_n|^2E_n$ tăng mãi không dừng. Một sườn dốc vô hạn sẽ tốn năng lượng vô hạn. Các trạng thái thật có những sườn cần một quãng đường nào đó để hạ xuống.

Ở đây không có gì là riêng của hộp có vách cứng, trừ các hàm sin. Những giếng khác có những trạng thái $\psi_n$ khác. Ở đó, các trạng thái có năng lượng khác nhau cũng trực giao với nhau, và bạn chứng minh điều này trong @exr:sst-orthogonal. Vậy @eq:sst-overlap dùng được cho mọi giếng, một khi bạn đã biết các trạng thái của nó.

::: check chk:sst-many-states
1. Một trạng thái của hộp là $\Psi = 0{,}8\,\psi_1 + c_2\,\psi_2$. Bạn nói được gì về $c_2$?
2. Khởi đầu là $\Psi(x,0) = \sqrt{2/a}\,\sin(3\pi x/a)$ trong một hộp rộng $a$. Những $c_n$ nào khác không? Không cần tính tích phân nào.
3. Trong @ex:sst-doubled, giả sử hộp rộng gấp ba thay vì gấp đôi. Mức mới nào có năng lượng $E_1$?
:::
