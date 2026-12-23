---
title: Phép biến đổi
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/01-lpl-transform.md
source_hash: "5b5de109"
translator: agent
reviewed_by: ""
---

Vì sao cần phép biến đổi mới, khi Chương 3 đã biến tín hiệu thành phổ? Tích phân Fourier chạy trên toàn bộ thời gian, cả quá khứ lẫn tương lai. Vì thế nó thất bại với tín hiệu lớn dần hay không bao giờ tắt. Thế nhưng mạch điện được bật tại một thời điểm và được quan sát từ đó trở đi. Điện áp có thể lớn dần, và điều kiện ban đầu quan trọng ngang với quy luật chuyển động. Biến đổi Laplace chỉ nhìn về phía trước từ $t = 0$, và nó chế ngự sự lớn dần bằng trọng số tắt dần.

## Định nghĩa

Với hàm $f(t)$, biến đổi Laplace là
$$ F(s) = \mathcal{L}\{f\}(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,\mathrm{d}t , $$ {#eq:lpl-definition}
trong đó $s = \sigma + i\omega$ là số phức. Các giá trị của $f$ trước $t = 0$ không bao giờ tham gia, nên phép biến đổi coi mọi tín hiệu như được bật tại $t = 0$, đúng như mạch điện có khóa. Cận dưới $0^-$ là thời điểm ngay trước số không, để hàm delta tại $t = 0$ được tính trọn vẹn. Chữ in hoa đánh dấu biến đổi: $v(t)$ thành $V(s)$, còn $x(t)$ thành $X(s)$.

Với $s > 0$ thực, phép biến đổi là diện tích. Nhân tín hiệu với trọng số $e^{-st}$, bắt đầu từ $1$ rồi tắt dần, và lấy diện tích dưới tích. @fig:lpl-weight làm điều này cho $f = \sin t$ tại $s = 0{,}5$. Hàm sin có trọng số có bướu đầu lớn và các hõm ngày càng nhỏ, còn diện tích dưới nó là $0{,}8$. Khi $s$ lớn hơn, tín hiệu bị dập sớm hơn, nên $F(s)$ giảm khi $s$ tăng.

::: figure fig:lpl-weight {fig=f4-05-weight width=1}
Phép biến đổi như diện tích. (a) Tín hiệu $f = \sin t$ (nét đứt), trọng số $e^{-st}$ với $s = 0{,}5$ (nét chấm) và tích của chúng (màu nhấn). Diện tích tô dưới tích là $F(0{,}5) = 0{,}8$. (b) Biến đổi $F(s) = 1/(1 + s^2)$ của $\sin t$ với $s$ từ $0$ đến $4$, có dấu chấm tại $s = 0{,}5$ và độ cao $0{,}8$.
:::

$F$ mang đơn vị gì? Tích $st$ là số thuần túy, nên $s$ đo bằng $\unit{s^{-1}}$, giống như một tốc độ. Tích phân thêm thừa số thời gian, nên điện áp tính bằng vôn có biến đổi tính bằng $\unit{V.s}$.

## Những biến đổi đầu tiên

Biến đổi của hằng số là gì? Với $f = 1$,
$$ \int_0^\infty e^{-st}\,\mathrm{d}t = \frac{1}{s} , \qquad \operatorname{Re}s > 0 . $$
Điều kiện trên $s$ làm $e^{-st}$ tắt đi khi $t$ lớn. Sự tắt dần $e^{-at}$ cho một hàm mũ dưới dấu tích phân, và cùng bước ấy cho
$$ \mathcal{L}\{e^{-at}\} = \int_0^\infty e^{-(s + a)t}\,\mathrm{d}t = \frac{1}{s + a} , \qquad \operatorname{Re}s > -\operatorname{Re}a . $$ {#eq:lpl-exp}
Hằng số $a$ có thể là số phức. Sự tắt dần với tốc độ $a$ trở thành cực tại $s = -a$, điểm duy nhất ở đó $1/(s + a)$ vô hạn.

Tích phân là tuyến tính, nên biến đổi của tổng là tổng các biến đổi. Với $a = -i\omega$, @eq:lpl-exp cho
$$ \mathcal{L}\{e^{i\omega t}\} = \frac{1}{s - i\omega} = \frac{s + i\omega}{s^2 + \omega^2} . $$
Vì $\cos\omega t$ là trung bình của $e^{i\omega t}$ và $e^{-i\omega t}$, biến đổi của hàm cos là trung bình của hai phân thức. Với $\sin\omega t$ cũng vậy, nhưng lấy hiệu chia cho $2i$. Vậy
$$ \mathcal{L}\{\cos\omega t\} = \frac{s}{s^2 + \omega^2} , \qquad \mathcal{L}\{\sin\omega t\} = \frac{\omega}{s^2 + \omega^2} . $$ {#eq:lpl-trig}
Dao động ở $\omega$ cho cặp cực tại $s = \pm i\omega$, nằm trên trục ảo.

Hai quy tắc lập nên phần còn lại của bảng. Quy tắc thứ nhất, phép dịch theo $s$, đến từ thừa số $e^{-at}$ dưới dấu tích phân, thừa số này nhập vào trọng số và biến $s$ thành $s + a$:
$$ \mathcal{L}\{e^{-at}f(t)\} = F(s + a) . $$ {#eq:lpl-s-shift}
Vậy hàm cos tắt dần $e^{-at}\cos\omega t$ thành $(s + a)/\bigl((s + a)^2 + \omega^2\bigr)$. Các cực nằm tại $-a \pm i\omega$, dời sang trái một đoạn bằng tốc độ tắt dần.

Quy tắc thứ hai là phép nhân với $t$. Lấy đạo hàm @eq:lpl-definition theo $s$ dưới dấu tích phân. Trọng số cho thừa số $-t$, nên
$$ \mathcal{L}\{t\,f(t)\} = -F'(s) . $$ {#eq:lpl-times-t}
Từ $1/s$, quy tắc này cho $1/s^2$ ứng với $t$, rồi $2/s^3$ ứng với $t^2$, và mỗi bước thêm một thừa số. Với số nguyên $n$,
$$ \mathcal{L}\{t^n\} = \frac{n!}{s^{n + 1}} , \qquad \operatorname{Re}s > 0 . $$ {#eq:lpl-power}
Cuối cùng là hàm delta của Chương 4. Quy tắc chọn lọc lấy trọng số tại $t = 0$, tức là $1$, nên $\mathcal{L}\{\delta(t)\} = 1$ với mọi $s$. Cú hích lúc đầu chứa mọi tốc độ cùng lúc.

::: example ex:lpl-t-exp (Biến đổi của $t\,e^{-at}$)
Tìm biến đổi của $f(t) = t\,e^{-at}$ với $a > 0$. Tính nó tại $a = \qty{2}{s^{-1}}$ và $s = \qty{1}{s^{-1}}$, với $t$ tính bằng giây.

*Ước lượng.* Tích $t\,e^{-(s + a)t}$ là một cái bướu. Nó đạt đỉnh tại $t = 1/(s + a)$, với độ cao $1/\bigl(e\,(s + a)\bigr)$, và bề rộng cỡ vài lần $1/(s + a)$. Vậy diện tích phải vào cỡ $1/(s + a)^2$, gần $\qty{0.1}{s^2}$ khi $s + a = \qty{3}{s^{-1}}$.

*Lời giải.* Có ba cách, và chúng cho cùng kết quả. Quy tắc nhân @eq:lpl-times-t áp dụng cho @eq:lpl-exp cho $-\frac{\mathrm{d}}{\mathrm{d}s}(s + a)^{-1} = (s + a)^{-2}$. Quy tắc dịch @eq:lpl-s-shift áp dụng cho $\mathcal{L}\{t\} = 1/s^2$ cũng cho như vậy. Tích phân từng phần như trong F3, Chương 3, cho trực tiếp $\int_0^\infty t\,e^{-(s + a)t}\,\mathrm{d}t = 1/(s + a)^2$. Vậy
$$ \mathcal{L}\{t\,e^{-at}\} = \frac{1}{(s + a)^2} , \qquad \operatorname{Re}s > -a . $$
Tại $a = \qty{2}{s^{-1}}$ và $s = \qty{1}{s^{-1}}$, giá trị này là $1/9 = \qty{0.111111}{s^2}$, khớp với ước lượng. Biến đổi có cực kép tại $s = -a$.

*Kiểm tra.* Tại $s = 0$ trọng số bằng $1$, và biến đổi là diện tích thường $\int_0^\infty t\,e^{-at}\,\mathrm{d}t = 1/a^2$. Với $a = 2$ giá trị này là $1/4$, đáp số của câu 3 trong phần kiểm tra sẵn sàng. Đơn vị cũng khớp: $t$ tính bằng giây nhân $\mathrm{d}t$ tính bằng giây cho $\unit{s^2}$, và $1/(s + a)^2$ cũng vậy.
:::

## Biến đổi tồn tại ở đâu

Tích phân hội tụ với những $s$ nào? Lấy $f = e^{at}$ với $a$ thực và $a > 0$, tín hiệu lớn dần. Tín hiệu có trọng số là $e^{(a - s)t}$. @fig:lpl-converge vẽ nó với $a = 1$. Với $s < 1$, nó lớn mãi và diện tích là vô hạn. Với $s = 1$, nó giữ nguyên ở $1$, và diện tích vẫn vô hạn. Với $s > 1$, nó tắt dần, và diện tích là $1/(s - 1)$. Vậy biến đổi của $e^{at}$ tồn tại khi $\operatorname{Re}s > a$, tức nửa mặt phẳng bên phải cực.

::: figure fig:lpl-converge {fig=f4-05-converge width=1}
Nơi biến đổi của $e^{t}$ tồn tại. (a) Tín hiệu có trọng số $e^{(1 - s)t}$ với $s = 0{,}5$ (nét đứt), lớn dần, với $s = 1$ (nét chấm), giữ ở $1$, và với $s = 2$ (màu nhấn), tắt dần. Diện tích tô dưới đường cuối là $1/(s - 1) = 1$. (b) Mặt phẳng $s$ với cực tại $s = 1$ (dấu chéo) và nửa mặt phẳng $\operatorname{Re}s > 1$, nơi tích phân hội tụ (tô màu).
:::

Điều này đúng với mọi tín hiệu của vật lí. Nếu $|f(t)| \le M e^{ct}$ với các hằng số $M$ và $c$ nào đó, trọng số $e^{-st}$ thắng khi $\operatorname{Re}s > c$, và $F(s)$ tồn tại trong nửa mặt phẳng ấy. Trên bờ trái nửa mặt phẳng là cực xa nhất về bên phải của $F$. Công thức, như $1/(s - a)$, có nghĩa ở mọi nơi trừ các cực. Đó là thác triển giải tích của Chương 1, và các mục sau dùng nó trên toàn mặt phẳng. Chỉ tín hiệu lớn nhanh hơn mọi hàm mũ, như $e^{t^2}$, mới không có biến đổi.

## Bảng biến đổi

Các quy tắc đến giờ lấp đầy bảng dưới đây, và phần còn lại của chương đọc bảng theo cả hai chiều. @fig:lpl-table vẽ bốn dòng của bảng thành các cặp đồ thị. Tín hiệu kéo dài cho biến đổi lớn khi $s$ nhỏ, còn tín hiệu tắt nhanh cho biến đổi luôn nhỏ.

| $f(t)$ với $t > 0$ | $F(s)$ | Tồn tại khi |
| --- | --- | --- |
| $\delta(t)$ | $1$ | mọi $s$ |
| $1$ | $1/s$ | $\operatorname{Re}s > 0$ |
| $t^n$ | $n!/s^{n + 1}$ | $\operatorname{Re}s > 0$ |
| $e^{-at}$ | $1/(s + a)$ | $\operatorname{Re}s > -a$ |
| $t\,e^{-at}$ | $1/(s + a)^2$ | $\operatorname{Re}s > -a$ |
| $\cos\omega t$ | $s/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ |
| $\sin\omega t$ | $\omega/(s^2 + \omega^2)$ | $\operatorname{Re}s > 0$ |
| $e^{-at}\cos\omega t$ | $(s + a)/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ |
| $e^{-at}\sin\omega t$ | $\omega/\bigl((s + a)^2 + \omega^2\bigr)$ | $\operatorname{Re}s > -a$ |

::: figure fig:lpl-table {fig=f4-05-table width=1}
Bốn dòng của bảng. Bên trái mỗi ô là tín hiệu $f(t)$ với $t$ từ $0$ đến $6$ (màu mực). Bên phải là biến đổi $F(s)$ với $s$ từ $0$ đến $4$ (màu nhấn). (a) $1$ và $1/s$. (b) $e^{-t}$ và $1/(s + 1)$. (c) $\sin t$ và $1/(s^2 + 1)$. (d) $t$ và $1/s^2$.
:::

Có đọc ngược bảng được không? Hai tín hiệu liên tục có cùng biến đổi thì bằng nhau với $t > 0$, theo định lí Lerch. Vậy biến đổi xác định tín hiệu, và tìm $f$ từ $F$ nghĩa là tìm $F$ trong bảng. Cũng có tích phân cho phép nghịch đảo, chạy dọc đường thẳng đứng trong mặt phẳng $s$, mà @sec:lpl-partial-fractions gặp qua các thặng dư.

## Laplace và Fourier

Phép biến đổi mới liên hệ thế nào với phép cũ? Đặt $s = i\omega$ vào @eq:lpl-definition. Với tín hiệu bằng không trước $t = 0$, tích phân trở thành biến đổi Fourier @eq:ftr-transform:
$$ F(i\omega) = \tilde{f}(\omega) . $$
Điều này đúng khi trục ảo nằm trong nửa mặt phẳng nơi $F$ tồn tại. Sự tắt dần $e^{-\gamma t}$ cho $1/(\gamma + i\omega)$, chính là @eq:ftr-decay với $\omega_0 = 0$. Với $\sin t$, các cực nằm ngay trên trục, và biến đổi Fourier cần đến các hàm delta của Chương 4. Với $s = \sigma + i\omega$, biến đổi Laplace là biến đổi Fourier của $f(t)\,e^{-\sigma t}$. Phần thực của $s$ là sự tắt dần ta thêm vào bằng tay, và nó làm tích phân hội tụ.

::: check chk:lpl-transform
1. Tìm biến đổi của $f(t) = 3 - 2e^{-4t}$ và nói nó tồn tại ở đâu.
2. Biến đổi của $e^{5t}\cos t$ tồn tại với những $s$ nào? Các cực nằm ở đâu?
3. Tín hiệu nào có biến đổi $6/s^4$?
:::
