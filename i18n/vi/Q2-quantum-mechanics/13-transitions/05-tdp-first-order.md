---
title: Những xác suất nhỏ
source: content/Q2-quantum-mechanics/13-transitions/05-tdp-first-order.md
source_hash: "5482d751"
translator: agent
reviewed_by: ""
---

Một cái gõ nhẹ vào chiếc cốc, một electron bay ngang qua, một chớp sáng yếu: hầu hết các cú đẩy trong tự nhiên gần như chẳng làm được gì. Với một cú đẩy như thế, bạn không cần lời giải chính xác. Một tích phân là đủ, và nó dùng được cho mọi hệ và mọi hình dạng của cú đẩy. Cái giá phải trả là kết quả phải nhỏ.

## Một tích phân

Một hệ có các trạng thái $\lvert1\rangle, \lvert2\rangle, \lvert3\rangle, \dots$ với năng lượng xác định. Nó xuất phát từ trạng thái 1. Bây giờ một cú đẩy đến rồi đi. Nó thêm một số hạng $\hat{H}'(t)$ vào $\hat{H}$. Sau đó, xác suất tìm thấy hệ ở trạng thái 2 là bao nhiêu?

::: derivation der:tdp-first-order (Bậc một theo thời gian)
*Tách các kim ra.* Khi không có cú đẩy, mỗi biên độ chỉ quay. Hãy viết $c_n(t) = a_n(t)\,e^{-iE_nt/\hbar}$. Khi ấy mọi thay đổi của $a_n$ đều do cú đẩy gây ra.

*Thế vào.* Với trạng thái 2, phương trình Schrödinger cho
$$ i\hbar\,\frac{\mathrm{d}a_2}{\mathrm{d}t} = \sum_n H'_{2n}(t)\,e^{i(E_2 - E_n)t/\hbar}\,a_n , \qquad H'_{2n} = \langle2\rvert\hat{H}'\lvert n\rangle . $$
Phương trình này vẫn chính xác, và vẫn khó, vì mọi $a_n$ dính vào nhau.

*Dùng điều cú đẩy yếu.* Lúc đầu, $a_1 = 1$ và mọi số khác bằng 0. Nếu cú đẩy chỉ làm được ít việc, điều này gần như vẫn đúng. Vậy hãy đặt $a_1 = 1$, và với mọi trạng thái khác $a_n = 0$, vào vế phải. Chỉ còn lại một số hạng. Lấy tích phân của nó theo thời gian.
:::

$$ a_2 = -\frac{i}{\hbar}\int H'_{21}(t)\,e^{i\omega_0t}\,\mathrm{d}t , \qquad \hbar\omega_0 = E_2 - E_1 , \qquad P_2 = |a_2|^2 . $$ {#eq:tdp-first}

Đây là *lí thuyết nhiễu loạn bậc một* theo thời gian. Nó là anh em với @sec:ptb-first. Ở đó, một số hạng nhỏ dời các mức. Ở đây, nó làm hệ đổi từ mức này sang mức khác.

Hãy đọc tích phân ấy. Nó tháo cú đẩy ra thành các nhịp, như khi bạn tháo một âm thanh ra thành các âm đơn (@sec:stw-fourier-series). Nó hỏi: *trong cú đẩy có bao nhiêu phần nhịp $\omega_0$?* Một cú đẩy không có nhịp này thì chẳng làm được gì, dù nó kéo dài bao lâu. Ngay cả một cú đẩy chỉ đến một lần cũng chứa nhiều nhịp. Điều đáng kể là nó đến và đi nhanh đến đâu.

## Gõ vào một ion

Hãy lấy một hạt ở trạng thái thấp nhất của một lò xo, với tần số góc $\omega$. Một lực $F(t)$ đẩy nó trong một thời gian ngắn rồi mất đi. Năng lượng của cú đẩy là $-F(t)\,x$. Cho bước từ $\psi_0$ lên $\psi_1$, bạn cần số hạng của $x$ trong bảng số, và @eq:qho-neighbours cho $x_0/\sqrt2$. Vậy
$$ P_1 = \frac{x_0^2}{2\hbar^2}\,\Bigl|\int F(t)\,e^{i\omega t}\,\mathrm{d}t\Bigr|^2 . $$ {#eq:tdp-kick}

*Một cái gõ đột ngột.* Lực đã hết trước khi chiếc kim $e^{i\omega t}$ kịp nhúc nhích. Khi ấy tích phân là xung lượng toàn phần $p = \int F\,\mathrm{d}t$. Đó là động lượng mà một quả bóng sẽ nhận được. Với $x_0^2 = \hbar/(m\omega)$, bạn tìm được
$$ P_1 = \frac{p^2}{2m} \cdot \frac{1}{\hbar\omega} . $$
Xác suất chính là năng lượng mà cái gõ sẽ truyền cho một quả bóng đứng yên, đếm theo bước $\hbar\omega$.

*Một cú đẩy chậm.* Lực tăng rồi giảm theo dạng $e^{-t^2/\tau^2}$. Xung lượng toàn phần vẫn như trước. Nhưng trong thời gian này chiếc kim quay nhiều vòng, và tích phân triệt tiêu dần. Kết quả là kết quả cũ nhân với $e^{-\omega^2\tau^2/2}$.

::: figure fig:tdp-kick {fig=q2-13-kick width=1}
Một cú đẩy đột ngột và một cú đẩy chậm có cùng xung lượng toàn phần. (a) Hai lực theo thời gian, tính bằng chu kì của lò xo. (b) Xác suất của bước từ $\psi_0$ lên $\psi_1$ theo độ dài của cú đẩy. Xác suất của cú đẩy đột ngột được lấy bằng 1.
:::

@fig:tdp-kick cho thấy xác suất này tụt nhanh đến đâu. Nếu một cú đẩy tăng rồi giảm đều đặn và kéo dài hơn khoảng một chu kì, hạt đi theo nó rồi trở về. Nó kết thúc ở nơi nó bắt đầu, trong trạng thái thấp nhất. Đó là câu hỏi thứ năm ở đầu chương. Đó cũng là lí do bạn bưng được một chiếc cốc đầy qua căn phòng, nếu bạn bắt đầu và dừng lại đủ từ tốn.

::: example ex:tdp-ion (Một ion trong bẫy)
Một ion canxi, $m = \qty{40}{u}$, ở trạng thái thấp nhất của một cái bẫy $\qty{1.0}{MHz}$. Một điện trường đẩy nó một cú mà một ion tự do sẽ nhờ đó bay đi với $\qty{1.0}{cm/s}$. (a) Cú đẩy đột ngột. Tìm $P_1$. (b) Cú đẩy có $\tau = \qty{1.0}{\micro s}$. (c) Cú đẩy có $\tau = \qty{0.10}{\micro s}$.

*(a)* Năng lượng là $\frac12mv^2 = \qty{3.3e-30}{J}$, và một bước là $\hbar\omega = \qty{6.6e-28}{J}$. Vậy $P_1 = 0{,}0050$. Số này nhỏ, và ta được phép tin nó.

*(b)* $\omega\tau = 6{,}3$, và $e^{-\omega^2\tau^2/2} = 2{,}7 \times 10^{-9}$. Không có gì xảy ra.

*(c)* $\omega\tau = 0{,}63$, và thừa số là 0,82. Vậy $P_1 = 0{,}0041$.
:::

## Lại một cú đẩy có nhịp

Bây giờ hãy lấy cú đẩy của @sec:tdp-rabi. Nó quay với $\omega$, có độ mạnh $\Omega$ và kéo dài trong thời gian $t$. Số hạng trong bảng số là $H'_{21} = \frac12\hbar\Omega\,e^{-i\omega t}$. Vậy tích phân là $\int_0^t e^{-i\delta t'}\,\mathrm{d}t'$, và bình phương của nó cho
$$ P_2 = \Omega^2\,\frac{\sin^2(\delta t/2)}{\delta^2} . $$ {#eq:tdp-sinc}

::: figure fig:tdp-sinc {fig=q2-13-sinc width=1}
Hàm $\sin^2(\delta t/2)/\delta^2$ với một cú đẩy có độ dài nào đó và với một cú dài gấp đôi. Đỉnh cao gấp bốn và độ rộng còn một nửa. Vậy diện tích dưới đường cong lớn gấp đôi.
:::

Hãy nhìn cái đỉnh khi thời gian trôi, @fig:tdp-sinc. Với $\delta = 0$, hàm bằng $t^2/4$. Các điểm không đầu tiên nằm ở $\delta = \pm2\pi/t$. Vậy chiều cao tăng như $t^2$, và độ rộng giảm như $1/t$. Diện tích là $\frac{\pi}{2}t$: nó tăng *tỉ lệ với thời gian*. Hãy nhớ điều này. Cả mục sau đều từ nó mà ra.

## Khi nào bạn được tin nó?

Ở đây bạn so sánh được, vì đã biết đáp số chính xác. Tại cộng hưởng, @eq:tdp-sinc cho $(\Omega t/2)^2$, còn công thức Rabi cho $\sin^2(\Omega t/2)$.

| $\Omega t$ | Bậc một | Chính xác | Bậc một lớn hơn |
| --- | --- | --- | --- |
| 0.2 | 0.0100 | 0.0100 | 0.3 % |
| 0.5 | 0.0625 | 0.0612 | 2 % |
| 1.0 | 0.250 | 0.230 | 9 % |
| 2.0 | 1.00 | 0.708 | 41 % |
| $\pi$ | 2.47 | 1.00 | 147 % |

: Xác suất tại cộng hưởng, theo bậc một và theo công thức Rabi. {#tbl:tdp-trust}

::: figure fig:tdp-small {fig=q2-13-small width=1}
Xác suất tại cộng hưởng theo độ mạnh của cú đẩy nhân với độ dài của nó. Đỏ: bậc một. Đen: chính xác. Trong phần xám, bậc một đúng tới 3 phần trăm.
:::

Quy tắc thật dễ: *nếu đáp số nhỏ hơn 1 nhiều, hãy tin nó*. Sai số tương đối bằng khoảng một phần ba của đáp số. Nếu đáp số lớn hơn 1, nó vô nghĩa, @fig:tdp-small. Lí thuyết này quên rằng trạng thái 1 cạn dần.

Ở xa cộng hưởng, bậc một có thể tốt vào mọi lúc. Nếu $\delta = 20\,\Omega$, đáp số không bao giờ lớn hơn $\frac{1}{400}$, và độ lớn của nó đúng trong bao lâu tuỳ bạn. Điều đáng kể không phải là cú đẩy yếu, mà là nó đã làm được ít việc.

::: check chk:tdp-first-order
1. Tại cộng hưởng, bậc một cho $P_2 = 0{,}06$. Nó sai bao nhiêu?
2. Một cái gõ kích thích một ion với xác suất 0,004. Bạn gõ mạnh gấp đôi. Bây giờ bạn chờ đợi điều gì?
3. Cái bẫy mềm đi, nên $\omega$ còn một nửa. Cú đẩy chậm vào ion vẫn như cũ. Bây giờ ion dễ bị kích thích hơn hay khó hơn?
:::
