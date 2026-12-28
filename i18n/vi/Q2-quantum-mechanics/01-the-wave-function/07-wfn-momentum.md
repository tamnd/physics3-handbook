---
title: Động lượng từ hàm sóng
source: content/Q2-quantum-mechanics/01-the-wave-function/07-wfn-momentum.md
source_hash: "c3402342"
translator: agent
reviewed_by: ""
---

Mật độ cho biết hạt có thể được tìm thấy ở đâu. Còn động lượng nằm ở chỗ nào trong sóng? Không nằm trong mật độ: mục trước kết thúc với hai sóng có cùng mật độ mà chạy ngược chiều nhau. Động lượng nằm trong những gợn sóng, tức là ở chỗ mũi tên quay nhanh hay chậm khi ta đi từ vị trí này sang vị trí khác. Mục này đọc nó ra bằng hai cách.

## Một tổng của các sóng phẳng

Sóng phẳng $e^{ipx/\hbar}$ có một động lượng $p$ hoàn toàn xác định. Trong Chương 12, Q1 dựng các bó sóng bằng cách cộng nhiều sóng như vậy. Làm ngược lại cũng được: mỗi bó sóng có thể được tách thành các sóng phẳng (math3:N8). Gọi $\Phi(p)$ là biên độ mà sóng có động lượng $p$ góp vào. Tại một thời điểm,
$$ \Psi(x) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} \Phi(p)\,e^{ipx/\hbar}\,\mathrm{d}p . $$ {#eq:wfn-from-momentum}
Để tìm $\Phi$ từ một $\Psi$ cho trước, hãy lần lượt so $\Psi$ với từng sóng phẳng. Tích phân
$$ \Phi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} \Psi(x)\,e^{-ipx/\hbar}\,\mathrm{d}x $$ {#eq:wfn-to-momentum}
làm đúng việc ấy. Thừa số thứ hai quay các mũi tên của $\Psi$ ngược lại một góc $px/\hbar$. Nếu $\Psi$ có những gợn sóng ứng với động lượng $p$ thì sau khi quay, mọi mũi tên chỉ cùng một hướng, và chúng cộng lại thành một mũi tên dài. Nếu không, chúng chỉ đủ mọi hướng, và tổng rất nhỏ.

Hàm $\Phi(p)$ là **hàm sóng trong không gian động lượng**. Nó chứa đúng những thông tin như $\Psi(x)$, vì có hàm này thì tính được hàm kia. Quy tắc Born cũng đúng với nó. Xác suất tìm thấy động lượng giữa $p$ và $p + \mathrm{d}p$ là
$$ \mathrm{d}P = |\Phi(p)|^2\,\mathrm{d}p . $$ {#eq:wfn-momentum-density}
Các thừa số đứng trước tích phân được chọn sao cho diện tích dưới $|\Phi|^2$ bằng 1 khi diện tích dưới $|\Psi|^2$ bằng 1.

## Màn ở xa đo động lượng

Điều này ít lạ hơn vẻ ngoài của nó, vì bạn đã thấy một $|\Phi|^2$ rồi. Một electron rời khe với động lượng $p$ hướng về phía trước và một động lượng ngang nhỏ $p_x$. Sau đó, tính trung bình, nó bay thẳng. Trên một màn ở xa, nó rơi vào góc $\theta = p_x/p$, @fig:wfn-far-screen. Khi ấy khe rất nhỏ so với hình ảnh trên màn, nên vị trí trên màn cho biết động lượng ngang. Hình ảnh trên một màn ở xa chính là đồ thị của $|\Phi(p_x)|^2$.

::: figure fig:wfn-far-screen {fig=q2-01-far-screen width=0.8}
Màn ở xa đóng vai trò máy đo động lượng. Một electron rời hai khe với động lượng ngang $p_x$ thì rơi vào góc $p_x/p$. Vậy hình ảnh trên màn cho thấy xác suất của mỗi giá trị động lượng ngang. Đây là sơ đồ, không đúng tỉ lệ.
:::

::: example ex:wfn-slit-momentum (Động lượng ngang phía sau một khe)
Ngay phía sau một khe rộng $a = \qty{62}{nm}$, sóng đều: $\Psi = 1/\sqrt{a}$ từ $-a/2$ đến $a/2$. Tìm $\Phi$, và động lượng ngang nhỏ nhất không bao giờ xuất hiện.

Theo @eq:wfn-to-momentum, với $p$ là động lượng ngang,
$$ \Phi(p) = \frac{1}{\sqrt{2\pi\hbar a}}\int_{-a/2}^{a/2} e^{-ipx/\hbar}\,\mathrm{d}x = \frac{1}{\sqrt{2\pi\hbar a}} \times \frac{2\hbar}{p}\sin\frac{pa}{2\hbar} . $$
Nó bằng không lần đầu tiên khi $pa/(2\hbar) = \pi$. Điều đó xảy ra ở động lượng
$$ p_1 = \frac{h}{a} = \qty{1.069e-26}{kg m/s} . $$
Các electron của thí nghiệm có động lượng hướng về phía trước là $\qty{1.323e-23}{kg m/s}$. Tỉ số của hai giá trị này là $\qty{0.81}{mrad}$. Đó là góc $\lambda/a$, nơi bướu rộng của @sec:wfn-two-slits kết thúc.
:::

Khe càng hẹp thì $h/a$ càng lớn, và bướu càng rộng. Đó là hệ thức bất định Heisenberg mà bạn đã biết từ Q1. Muốn giữ một hạt trong một chỗ nhỏ, bạn cần những sóng phẳng với nhiều động lượng khác nhau.

## Động lượng trung bình mà không cần $\Phi$

Động lượng trung bình tính được từ $\Phi$ giống như vị trí trung bình tính từ $\Psi$:
$$ \langle p \rangle = \int_{-\infty}^{\infty} p\,|\Phi(p)|^2\,\mathrm{d}p . $$ {#eq:wfn-mean-p}
Muốn dùng công thức này, trước hết bạn phải tính $\Phi$. Có một đường ngắn hơn, và cả cơ học lượng tử đi theo đường ấy. Hãy xem đạo hàm làm gì với một sóng phẳng:
$$ -i\hbar\frac{\partial}{\partial x}\,e^{ipx/\hbar} = p\,e^{ipx/\hbar} . $$
Đạo hàm, nhân với $-i\hbar$, lấy động lượng ra khỏi sóng và đặt nó lên trước thành một thừa số. Chỉ dẫn "lấy đạo hàm rồi nhân với $-i\hbar$" ấy là **toán tử động lượng**
$$ \hat{p} = -i\hbar\frac{\partial}{\partial x} . $$ {#eq:wfn-p-operator}
Dấu mũ cho biết $\hat{p}$ không phải là một số. Nó là một việc phải làm với hàm đứng bên phải nó.

::: derivation der:wfn-mean-p (Động lượng trung bình từ $\Psi$)
Cho $\hat{p}$ tác dụng lên $\Psi$ viết ở dạng @eq:wfn-from-momentum. Mỗi sóng phẳng nhận thừa số $p$ của riêng nó:
$$ \hat{p}\,\Psi = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} p\,\Phi(p)\,e^{ipx/\hbar}\,\mathrm{d}p . $$
Nhân với $\Psi^*(x)$, tích phân theo $x$, và làm tích phân theo $x$ trước:
$$ \int_{-\infty}^{\infty} \Psi^*\,\hat{p}\,\Psi\,\mathrm{d}x = \int_{-\infty}^{\infty} p\,\Phi(p)\left[\frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} \Psi^*(x)\,e^{ipx/\hbar}\,\mathrm{d}x\right]\mathrm{d}p . $$
Dấu ngoặc vuông là liên hợp phức của @eq:wfn-to-momentum, nên nó bằng $\Phi^*(p)$. Vế phải là tích phân của $p\,|\Phi|^2$. Vậy
$$ \langle p \rangle = \int_{-\infty}^{\infty} \Psi^*\,\hat{p}\,\Psi\,\mathrm{d}x . $$ {#eq:wfn-mean-p-operator}
:::

Hãy để ý thứ tự. Toán tử tác dụng lên $\Psi$ ở bên phải nó, rồi bạn mới nhân với $\Psi^*$. Với $x$ thì thứ tự không quan trọng. Trong Chương 6, bạn sẽ thấy hệ thức Heisenberg sinh ra từ chỗ khác nhau này.

Trung bình của $p^2$ cũng tính như thế: cho $\hat{p}$ tác dụng hai lần. Kết quả là $-\hbar^2\,\partial^2/\partial x^2$, và $\langle p^2 \rangle/(2m)$ là động năng trung bình. Một lần tích phân từng phần làm cho nó dễ đọc hơn. Ở xa, sóng bằng không, nên hai đầu không góp gì, và
$$ \langle K \rangle = \frac{\hbar^2}{2m}\int_{-\infty}^{\infty} \left|\frac{\partial \Psi}{\partial x}\right|^2\mathrm{d}x . $$ {#eq:wfn-kinetic}
Bây giờ bạn có thể nhìn thấy động năng trong đồ thị của sóng. Ở nơi sóng dốc hoặc có nhiều gợn, tích phân lớn. Một sóng phẳng lặng thì tốn ít.

## Hẹp bên này, rộng bên kia

Lấy hàm Gauss của @eq:wfn-gaussian, với $\Delta x = s$. Nó là hàm thực, nên động lượng trung bình bằng không: @eq:wfn-mean-p-operator cho $-i\hbar$ nhân với tích phân của $\Psi\,\partial\Psi/\partial x$, và tích phân này là độ thay đổi của $\frac12\Psi^2$ từ đầu này đến đầu kia. Trung bình của $p^2$ thì khác không.

::: derivation der:wfn-gaussian-momentum (Độ tản mạn động lượng của hàm Gauss)
Đạo hàm của $e^{-x^2/(4s^2)}$ sinh ra thừa số $-x/(2s^2)$. Vậy
$$ \langle p^2 \rangle = \hbar^2\int_{-\infty}^{\infty}\left|\frac{\partial \Psi}{\partial x}\right|^2\mathrm{d}x = \frac{\hbar^2}{4s^4}\int_{-\infty}^{\infty} x^2\,|\Psi|^2\,\mathrm{d}x = \frac{\hbar^2}{4s^4} \times s^2 = \frac{\hbar^2}{4s^2} . $$
Tích phân ở giữa là $\langle x^2 \rangle$, và với một hàm Gauss quanh điểm không, nó bằng $s^2$. Vì $\langle p \rangle = 0$, độ lệch chuẩn là
$$ \Delta p = \frac{\hbar}{2s} , \qquad \Delta x\,\Delta p = \frac{\hbar}{2} . $$ {#eq:wfn-gaussian-dp}
:::

Đây là tích nhỏ nhất mà hệ thức Heisenberg cho phép. Mật độ động lượng của một hàm Gauss cũng là một hàm Gauss (math3:N8). @fig:wfn-momentum vẽ hai trường hợp. Giảm bề rộng theo vị trí xuống một nửa thì bề rộng theo động lượng tăng gấp đôi.

::: figure fig:wfn-momentum {fig=q2-01-momentum width=1}
Hai trạng thái Gauss của một electron. Bên trái: mật độ theo vị trí, với (a) $s = \qty{0.1}{nm}$ và (c) $s = \qty{0.2}{nm}$. Bên phải: mật độ theo động lượng của chính hai trạng thái ấy, (b) và (d). Mỗi mũi tên hai đầu kéo ra một độ lệch chuẩn về mỗi phía, nên nó dài $2\Delta x$ hoặc $2\Delta p$. Trạng thái hẹp theo vị trí thì rộng theo động lượng.
:::

::: example ex:wfn-gaussian-energy (Cái giá của sự nhỏ bé)
Một electron ở trạng thái Gauss có bề rộng $s = \qty{0.1}{nm}$, cỡ một nguyên tử. Khối lượng của nó là $m = \const{m_e}$. Tìm độ tản mạn động lượng và động năng trung bình của nó.

Theo @eq:wfn-gaussian-dp,
$$ \Delta p = \frac{\hbar}{2s} = \qty{5.27e-25}{kg m/s} . $$
Động lượng trung bình bằng không, nên $\langle p^2 \rangle = (\Delta p)^2$, và
$$ K = \frac{(\Delta p)^2}{2m} = \qty{0.952}{eV} . $$
Trong không gian ba chiều, mỗi chiều đều tốn như vậy, nên tổng cộng khoảng $\qty{3}{eV}$. Các electron ngoài cùng của nguyên tử có năng lượng cỡ này. Ép electron vào một phần mười bề rộng thì năng lượng tăng một trăm lần. Vì thế mà nguyên tử không sụp lại: một đám mây electron nhỏ hơn sẽ tốn quá nhiều động năng.
:::

Còn một trạng thái nữa đáng xem, đó là hộp đều ngay phía sau một khe. Trong @eq:wfn-kinetic, đạo hàm của nó bằng không ở bên trong. Ở hai mép, sóng rơi từ $1/\sqrt{a}$ xuống không trên một quãng dài bằng không. Mép càng dốc thì tích phân càng lớn, và với một mép sắc hoàn toàn thì nó lớn lên vô hạn. Mật độ động lượng của @ex:wfn-slit-momentum cũng nói như vậy: với $p$ lớn, nó chỉ giảm như $1/p^2$, nên trung bình của $p^2$ là vô hạn.

Không khe thật nào làm được như thế. Ở mỗi mép, sóng tắt dần trong một quãng nhỏ nào đó, và động năng vẫn hữu hạn. Hộp đều là một mô hình tốt cho hình ảnh trên màn, và là một mô hình tồi cho động năng trung bình. Một mô hình có thể đúng cho câu hỏi này mà vô dụng cho câu hỏi khác.

::: check chk:wfn-momentum
1. Một trạng thái Gauss được làm rộng ra gấp ba. $\Delta p$ và động năng trung bình thay đổi thế nào?
2. Nhân một hàm sóng thực $f(x)$ với $e^{ikx}$. Động lượng trung bình của trạng thái mới là bao nhiêu?
3. Một bạn nói: "Động lượng trung bình của trạng thái này bằng không, vậy hạt đứng yên." Sai ở chỗ nào?
:::
