---
title: Vị trí và động lượng cũng là cơ sở
source: content/Q2-quantum-mechanics/05-the-formalism/07-brk-continuous.md
source_hash: "ddd7f57f"
translator: agent
reviewed_by: ""
---

Photon có hai thành phần, còn một hạt trên đường thẳng có vô số thành phần. Ở @sec:brk-kets, ta đã cắt đường thẳng thành các ô, và từ đó đến nay ta luôn dè dặt. Bây giờ ta cho các ô co lại đến không. Tổng trở thành tích phân, và gần như thế là xong. Nhưng dọc đường có vài thứ không còn đúng, và ta nên biết đó là những gì.

## Một vị trí là một trạng thái

Trong @eq:brk-grid, thành phần của trạng thái ứng với ô $j$ là $\psi_j\sqrt h$. Khi các ô co lại, nó càng lúc càng nhỏ, dù $\psi$ không đổi. Vậy ta chia bỏ thừa số ấy và định nghĩa
$$ \lvert x_j\rangle = \frac{1}{\sqrt h}\,\lvert j\rangle , \qquad\text{khi đó}\quad \langle x_j\vert\psi\rangle = \psi_j . $$
Bây giờ không còn gì phụ thuộc vào $h$ nữa, và ta có thể lấy giới hạn:
$$ \langle x\vert\psi\rangle = \psi(x) . $$ {#eq:brk-place}
Hàm sóng là tích trong của một vị trí với trạng thái. Vậy $\psi(x)$ không phải là trạng thái. Nó là danh sách các thành phần của $\lvert\psi\rangle$ trong một cơ sở, cơ sở của các vị trí.

Số 1 của @eq:brk-closure cũng trở thành một tích phân. Tổng của mọi $\lvert j\rangle\langle j\rvert$ là tổng của mọi $\lvert x_j\rangle\langle x_j\rvert\,h$, và khi các ô nhỏ thì đó là
$$ \int \lvert x\rangle\langle x\rvert\,\mathrm{d}x = 1 . $$ {#eq:brk-place-closure}
Đặt nó vào giữa tích trong $\langle\phi\vert\psi\rangle$, bạn được $\int\phi^*\psi\,\mathrm{d}x$, tức là @eq:brk-integral của ta.

## Cái bướu hẹp nhất

Ta phải trả giá gì cho điều đó? Các trạng thái $\lvert j\rangle$ có độ dài 1, và hai trạng thái khác nhau thì trực giao. Vậy tích trong của $\lvert x_j\rangle$ với chính nó là $1/h$, còn với một $\lvert x_k\rangle$ khác thì bằng 0. Khi $h$ tiến đến không, số thứ nhất lớn lên vô hạn. Ta viết kết quả bằng một kí hiệu mới:
$$ \langle x\vert x'\rangle = \delta(x - x') . $$ {#eq:brk-delta}
$\delta$ này gọi là *delta Dirac*. Hãy hình dung một chiếc hộp có bề rộng $h$ và chiều cao $1/h$ đứng ở gốc, @fig:brk-delta. Diện tích của nó bằng 1 với mọi $h$. Nhân nó với một hàm trơn $f$ rồi lấy tích phân, bạn được trung bình của $f$ trên bề rộng của hộp. Khi hộp hẹp, đó là giá trị tại không, vậy
$$ \int f(x)\,\delta(x)\,\mathrm{d}x = f(0) . $$ {#eq:brk-sift}
Với $f = \cos x$, hộp có $h = 1$ cho 0,9589. Với $h = 0{,}1$, nó đã cho 0,9996. Người ta không bao giờ dùng gì khác ngoài @eq:brk-sift. Một $\delta$ đứng ngoài tích phân là lời hứa rằng tích phân sẽ đến.

::: figure fig:brk-delta {fig=q2-05-delta width=1}
Delta Dirac là một giới hạn. (a) Ba chiếc hộp có diện tích 1. (b) Tích của chiếc hộp hẹp nhất với một đường cong trơn. Diện tích của nó gần bằng giá trị của đường cong tại không, vì trên một chiếc hộp hẹp, đường cong hầu như không thay đổi.
:::

Vậy $\lvert x\rangle$ không có độ dài hữu hạn, và không hạt nào ở trong trạng thái ấy. Một hạt ở một vị trí chính xác cần đến các sóng phẳng có mọi động lượng, và một năng lượng vô hạn. $\lvert x\rangle$ là bước cuối cùng của một máy dò ngày càng tinh. Mọi kết quả kiểm tra được đều đến từ tích phân trên một đoạn nhỏ của trục. Ở đó, tất cả đều hữu hạn.

## Động lượng là một cơ sở

Các trạng thái có một động lượng chính xác là những sóng phẳng của Chương 1. Trong ngôn ngữ của ta, toán tử động lượng có các vectơ riêng $\lvert p\rangle$ với $\hat{p}\,\lvert p\rangle = p\,\lvert p\rangle$. Danh sách của chúng trong cơ sở của các vị trí là
$$ \langle x\vert p\rangle = \frac{1}{\sqrt{2\pi\hbar}}\,e^{ipx/\hbar} . $$ {#eq:brk-xp}
Độ lớn của nó như nhau ở mọi nơi: một hạt có động lượng chính xác có thể ở bất kì đâu với khả năng như nhau. Vậy $\lvert p\rangle$ cũng không có độ dài hữu hạn, và $\langle p\vert p'\rangle = \delta(p - p')$. Thừa số đứng trước được chọn để cho đúng kết quả này.

Bây giờ hãy đổi từ vị trí sang động lượng. Như ở mục trước, bạn đặt số 1 vào giữa tích trong:
$$ \langle p\vert\psi\rangle = \int \langle p\vert x\rangle\,\langle x\vert\psi\rangle\,\mathrm{d}x = \frac{1}{\sqrt{2\pi\hbar}}\int e^{-ipx/\hbar}\,\psi(x)\,\mathrm{d}x = \Phi(p) . $$ {#eq:brk-to-momentum}
Đây là @eq:wfn-to-momentum. Biến đổi Fourier chẳng qua là một phép đổi cơ sở, và các sóng phẳng là các phần tử trong bảng của nó. Dấu sao trong tích trong biến $e^{ipx/\hbar}$ thành $e^{-ipx/\hbar}$. Đường về là @eq:wfn-from-momentum, với số 1 làm từ các động lượng. @tbl:brk-continuous đặt hai loại cơ sở cạnh nhau.

| | Danh sách đếm được | Các vị trí trên một đường thẳng |
| --- | --- | --- |
| cơ sở | $\lvert a_n\rangle$ | $\lvert x\rangle$ |
| thành phần | $\langle a_n\vert\psi\rangle$ | $\langle x\vert\psi\rangle = \psi(x)$ |
| trực giao | $\langle a_m\vert a_n\rangle = 1$ hoặc 0 | $\langle x\vert x'\rangle = \delta(x - x')$ |
| số 1 | $\sum_n \lvert a_n\rangle\langle a_n\rvert$ | $\int \lvert x\rangle\langle x\rvert\,\mathrm{d}x$ |
| quy tắc Born | $P(a_n) = \lvert\langle a_n\vert\psi\rangle\rvert^2$ | $\mathrm{d}P = \lvert\langle x\vert\psi\rangle\rvert^2\,\mathrm{d}x$ |

: Từ tổng sang tích phân. Với động lượng, hãy viết $p$ thay cho $x$. {#tbl:brk-continuous}

::: example ex:brk-box-momentum (Động lượng trong một chiếc hộp là bao nhiêu?)
Một hạt ở trong trạng thái thấp nhất của một chiếc hộp có bề rộng $a$. Năng lượng của nó là $E = \pi^2\hbar^2/(2ma^2)$. Nhiều người nói: vậy động lượng của nó là $+\pi\hbar/a$ hoặc $-\pi\hbar/a$. Có đúng không?

Đặt chính giữa hộp tại $x = 0$, khi đó $\psi = \sqrt{2/a}\,\cos(\pi x/a)$. Hai sóng phẳng trong hàm cosin cho hai số hạng trong @eq:brk-to-momentum, và cộng lại ta được
$$ |\Phi(p)|^2 = \frac{4\pi a}{\hbar}\,\frac{\cos^2(pa/2\hbar)}{\bigl(\pi^2 - (pa/\hbar)^2\bigr)^2} . $$ {#eq:brk-box-momentum}
@fig:brk-box-momentum vẽ kết quả này. Chỉ có một cái bướu rộng, cao nhất tại $p = 0$. Ở các động lượng $\pm\pi\hbar/a$ không có gì đặc biệt. Khoảng 70 phần trăm số kết quả nằm giữa chúng. Cái bướu kết thúc tại $\pm3\pi\hbar/a$, và chứa 99,5 phần trăm tổng số kết quả.

Giữa hai bức tường, sóng chỉ có nửa bước sóng. Chừng ấy là quá ít để nói được một động lượng chính xác.
:::

::: figure fig:brk-box-momentum {fig=q2-05-box-momentum width=0.85}
Các động lượng trong trạng thái thấp nhất của một chiếc hộp. Các đường đứt nét đứng tại $\pm\pi\hbar/a$, là động lượng của một quả bóng có cùng năng lượng. Một phép đo có thể cho bất kì động lượng nào dưới đường cong.
:::

Có một điều lạ trong ví dụ này. Năng lượng thì sắc nét, còn $p^2/(2m)$ thì không. Tính trung bình thì hai bên khớp nhau: $\langle p^2\rangle = (\pi\hbar/a)^2$. Phần còn lại là việc của các bức tường. Tại tường, sóng bị gãy góc, và chỗ gãy thêm vào những sóng có động lượng lớn. Chúng hiếm, nhưng trung bình của $p^4$ thì đã vô hạn.

## Chỗ nào cần cẩn thận

Với động lượng, có một cái bẫy ở nơi đường thẳng bị chặn lại. Hãy lấy một hạt chỉ có thể ở bên phải một bức tường đặt tại $x = 0$. Ở đó, $\hat{p} = -i\hbar\,\partial/\partial x$ có phải là một đại lượng quan sát được không?

::: derivation der:brk-half-line (Đầu mút của đường thẳng)
Hãy tính hiệu hai vế của @eq:brk-hermitian-bracket. Dấu sao đổi dấu của $i$, nên hai đạo hàm có cùng một dấu:
$$ \langle\phi\rvert\,\hat{p}\,\lvert\psi\rangle - \langle\psi\rvert\,\hat{p}\,\lvert\phi\rangle^* = -i\hbar\int_0^\infty \frac{\mathrm{d}}{\mathrm{d}x}\bigl(\phi^*\psi\bigr)\,\mathrm{d}x = i\hbar\,\phi^*(0)\,\psi(0) . $$
Với một đại lượng quan sát được, hiệu này phải bằng không. Trên cả đường thẳng thì đúng như vậy, vì sóng triệt tiêu ở cả hai đầu. Còn ở đây, đầu mút tại $x = 0$ để lại một số hạng.
:::

Khi không có điều kiện nào ở tường, toán tử này còn có cả nghiệm $e^{-\kappa x}$ với "động lượng" $i\hbar\kappa$. Không dụng cụ nào chỉ một số như thế. Nếu mọi sóng phải bằng không tại tường thì số hạng đầu mút mất đi, nhưng không còn vectơ riêng nào: một sóng phẳng không bằng không ở đâu cả. Vậy trên nửa đường thẳng, động lượng không phải là một đại lượng quan sát được. Năng lượng thì không gặp rắc rối ấy, vì bức tường đưa mỗi sóng trở về với động lượng ngược lại.

Đó chính là sự cẩn thận mà ta đã hứa. Với một bảng có $N$ hàng, phép thử @eq:brk-hermitian là đủ. Với vô số thành phần, bạn còn phải nói các sóng làm gì ở hai đầu, rồi hỏi xem có còn đủ vectơ riêng hay không. Với các hệ trong cuốn sách này, đã có người kiểm tra điều đó. Câu chuyện đầy đủ nằm trong math3:N12.

::: check chk:brk-continuous
1. $\int x^2\,\delta(x)\,\mathrm{d}x$ bằng bao nhiêu? Còn $\int \cos x\;\delta(x - \pi)\,\mathrm{d}x$?
2. $\langle x\vert\psi\rangle$ được đo bằng đơn vị nào, và $\langle p\vert\psi\rangle$ bằng đơn vị nào? Vì sao chúng không phải là những số thuần tuý như các thành phần của photon?
3. Một người bạn nói: "Hạt trong hộp có động lượng $\pi\hbar/a$, chỉ là ta không biết dấu của nó." Phép đo nào sẽ cho thấy điều đó sai?
:::
