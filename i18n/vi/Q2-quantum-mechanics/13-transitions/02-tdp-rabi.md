---
title: Một cú đẩy có nhịp
source: content/Q2-quantum-mechanics/13-transitions/02-tdp-rabi.md
source_hash: "c9060117"
translator: agent
reviewed_by: ""
---

Một proton trong từ trường $\qty{1}{T}$ có hai mức cách nhau $\qty{42.6}{MHz}$. Hãy thêm một từ trường $\qty{10}{\micro T}$ nằm ngang. Đây là một liên kết yếu, không đổi, giữa hai mức khác nhau. Theo @eq:tdp-exchange, chỉ một phần trong $10^{10}$ sang bên kia, nên không có gì xảy ra. Bây giờ hãy cho chính từ trường yếu ấy quay, 42,6 triệu vòng mỗi giây. Sau một miligiây, proton chổng ngược đầu. Làm sao một từ trường yếu như thế thắng nổi một từ trường mạnh gấp 100 000 lần nó?

## Một từ trường quay

Hãy hình dung spin là một mũi tên. Từ trường mạnh $B_0$ dọc theo $z$ làm nó chạy quanh $z$ với tần số góc $\omega_0 = |\gamma|B_0$. Một từ trường yếu $B_1$ dọc theo $x$ cố đẩy nó nghiêng đi. Nhưng mũi tên đang chạy. Lúc này $B_1$ đẩy nó xuống, và nửa vòng sau chính từ trường ấy lại đẩy nó lên. Các cú đẩy triệt tiêu nhau.

Bạn biết cách chữa từ chiếc xích đu. Một đứa trẻ đẩy lung tung thì chẳng được bao nhiêu. Nếu bạn đẩy mỗi chu kì một lần, xích đu lên cao dần. Vậy hãy cho từ trường yếu chạy quanh $z$ cùng với mũi tên. Khi ấy nó luôn đẩy theo cùng một chiều, @fig:tdp-turning.

::: figure fig:tdp-turning {fig=q2-13-turning width=1}
Spin và từ trường yếu, nhìn từ trên xuống, tại bốn thời điểm của một vòng. Đen: phần của spin vuông góc với từ trường mạnh. Đỏ: từ trường yếu. (a) Từ trường yếu đứng yên. Góc giữa hai mũi tên thay đổi, và các cú đẩy triệt tiêu nhau. (b) Từ trường yếu quay cùng với spin. Góc giữ nguyên, và các cú đẩy cộng dồn lại.
:::

Một từ trường quay với tần số góc $\omega$ có các thành phần $B_1\cos\omega t$ và $\mp B_1\sin\omega t$. Trong bảng số, nó đứng bên cạnh đường chéo, là một số có độ lớn cố định và một chiếc kim quay:
$$ i\hbar\,\frac{\mathrm{d}c_1}{\mathrm{d}t} = E_1c_1 + \tfrac12\hbar\Omega\,e^{i\omega t}c_2 , \qquad i\hbar\,\frac{\mathrm{d}c_2}{\mathrm{d}t} = \tfrac12\hbar\Omega\,e^{-i\omega t}c_1 + E_2c_2 . $$ {#eq:tdp-push}
Với spin một nửa, độ mạnh là $\Omega = |\gamma|B_1$.

## Quay cùng từ trường

Các phương trình này có một chiếc đồng hồ ở bên trong. Ta bỏ được nó bằng một mẹo: ngồi lên từ trường và quay cùng với nó.

::: derivation der:tdp-rabi (Vào hệ quy chiếu quay)
*Các biên độ mới.* Lấy ra khỏi mỗi biên độ một nửa của sự quay, cùng với pha chung của hai mức. Với $\bar{E} = \frac12(E_1 + E_2)$, hãy viết
$$ c_1 = b_1\,e^{+i\omega t/2}\,e^{-i\bar{E}t/\hbar} , \qquad c_2 = b_2\,e^{-i\omega t/2}\,e^{-i\bar{E}t/\hbar} . $$
Các xác suất không thay đổi, vì $|b_1| = |c_1|$ và $|b_2| = |c_2|$.

*Thế vào.* Chiếc kim $e^{i\omega t}$ trong @eq:tdp-push triệt tiêu ở cả hai dòng. Đạo hàm của các kim mới cộng $\frac12\hbar\omega$ vào số thứ nhất trên đường chéo và trừ nó khỏi số thứ hai. Với $E_1 - \bar{E} = -\frac12\hbar\omega_0$, bạn có
$$ i\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} b_1 \\ b_2 \end{pmatrix} = \frac{\hbar}{2}\begin{pmatrix} \delta & \Omega \\ \Omega & -\delta \end{pmatrix}\begin{pmatrix} b_1 \\ b_2 \end{pmatrix} , \qquad \delta = \omega - \omega_0 . $$

*Đọc kết quả.* Không còn chiếc đồng hồ nào nữa. Đây chính là liên kết không đổi của @sec:tdp-two-states, với $\delta$ thế chỗ khoảng cách giữa hai mức. Vậy lời giải đã có sẵn.
:::

Con số $\delta = \omega - \omega_0$ là [độ lệch tần số]{.idx}. Nó cho biết nhịp của cú đẩy cách nhịp đúng bao xa. Kết quả là *công thức Rabi*.

::: theorem thm:tdp-rabi (Công thức Rabi) {lean="none: a target of the Lean list of Q2, not written yet"}
Một hệ xuất phát từ trạng thái 1. Một cú đẩy quay với tần số góc $\omega$ và có độ mạnh $\Omega$. Sau thời gian $t$, xác suất của trạng thái 2 là
$$ P_2(t) = \frac{\Omega^2}{\Omega^2 + \delta^2}\,\sin^2\!\Bigl(\tfrac12\sqrt{\Omega^2 + \delta^2}\;t\Bigr) , \qquad \delta = \omega - \omega_0 . $$ {#eq:tdp-rabi}
:::

Trong hệ quy chiếu quay, nhịp đẩy đã *dời các mức*. Với $\delta = 0$ hai mức bằng nhau, và hai mức bằng nhau thì chuyển đi tất cả. Vì thế mà một từ trường yếu thắng. Từ trường mạnh không hề yếu đi. Nhưng với người quay cùng mũi tên, nó không có ở đó.

Trạng thái qua lại giữa hai mức với tần số góc $\Omega$, chừng nào cú đẩy còn kéo dài. Đó là **dao động Rabi**, và $\Omega$ là *tần số Rabi*.

::: figure fig:tdp-spiral {fig=q2-13-spiral width=1 interactive=tdp-rabi}
Đường đi của spin từ cực trên xuống cực dưới, với $\delta = 0$. (a) Trong phòng thí nghiệm, mũi tên chạy nhiều vòng trên đường đi xuống. Ở đây $\Omega = \omega_0/16$. Với proton của @ex:tdp-proton, nó chạy 50 000 vòng. (b) Trong hệ quy chiếu quay, từ trường yếu đứng yên, và mũi tên quay quanh nó, đi thẳng xuống dưới.
:::

::: example ex:tdp-proton (Lật một proton)
Một proton ở trong từ trường $\qty{1.00}{T}$. Một từ trường $\qty{10}{\micro T}$ quay với tần số đúng. (a) Lật proton mất bao lâu? (b) Điều gì xảy ra nếu tần số sai $\qty{426}{Hz}$? (c) Nếu nó sai $\qty{4}{kHz}$ thì sao?

*(a)* Proton có $\gamma/2\pi = \qty{42.58}{MHz/T}$ (@tbl:spn-gamma). Vậy $\Omega/2\pi = \qty{42.58}{MHz/T} \times \qty{1.0e-5}{T} = \qty{426}{Hz}$. Nửa chu kì của nó là $1/(2 \times \qty{426}{Hz}) = \qty{1.17}{ms}$. Trong thời gian ấy, mũi tên chạy 50 000 vòng quanh từ trường mạnh.

*(b)* Bây giờ $\delta = \Omega$. Phân số đứng trước là $\frac12$. Proton không bao giờ đi quá nửa đường.

*(c)* $\delta/\Omega = 9{,}4$, và phân số là $1/(1 + 9{,}4^2) = 0{,}011$. Cú đẩy gần như chẳng làm được gì. Thế mà $\qty{4}{kHz}$ chỉ là một phần vạn của $\qty{42.58}{MHz}$. Proton là một vị giám khảo khắt khe về tần số.
:::

## Một cú đẩy theo đường thẳng

Tạo ra một từ trường quay không phải chuyện dễ. Một vòng dây có dòng điện xoay chiều tạo ra từ trường qua lại trên một đường thẳng, $2B_1\cos\omega t$. Điều này không gây khó khăn. Hai chiếc kim quay ngược chiều nhau cộng lại thành một chuyển động trên đường thẳng. Vậy vòng dây tạo ra hai từ trường quay cùng một lúc, mỗi từ trường có độ mạnh $B_1$.

Một từ trường chạy cùng chiều với mũi tên và làm mọi việc. Từ trường kia chạy ngược chiều. Nhìn từ mũi tên, nó quay với khoảng $2\omega_0$. Độ lệch tần số của nó là $2\omega_0$, nên phần nó chuyển đi nhiều nhất là
$$ \frac{\Omega^2}{\Omega^2 + (2\omega_0)^2} \approx \Bigl(\frac{\Omega}{2\omega_0}\Bigr)^2 . $$ {#eq:tdp-wrong}
Với proton của ví dụ, số này là $2{,}5 \times 10^{-11}$. Ta bỏ từ trường sai chiều đi. Bước này gọi là *phép gần đúng sóng quay*. Với ánh sáng và sóng vô tuyến, $\Omega$ gần như luôn nhỏ hơn $\omega_0$ nhiều, và bước này an toàn.

::: figure fig:tdp-wrong-way {fig=q2-13-wrong-way width=1}
Một cú đẩy theo đường thẳng với $\delta = 0$. Đen: máy tính, với cả hai phần quay. Đỏ: công thức Rabi, chỉ với phần đúng chiều. (a) $\Omega = 0{,}04\,\omega_0$. (b) $\Omega = 0{,}3\,\omega_0$, một cú đẩy quá mạnh so với phép gần đúng. Phần sai chiều lắc trạng thái hai lần trong mỗi chu kì.
:::

Cách này dùng được cho mọi cặp mức, không riêng gì spin. Nếu liên kết là $W\cos\omega t$, một nửa của $W$ quay đúng chiều. Hãy so sánh với @eq:tdp-push:
$$ \Omega = \frac{|W|}{\hbar} . $$ {#eq:tdp-strength}
Ở đây $W$ là số hạng của cú đẩy nằm giữa hai trạng thái trong bảng số, vào lúc cú đẩy mạnh nhất. Bạn sẽ dùng công thức này cho ánh sáng.

::: check chk:tdp-rabi
1. Cú đẩy có tần số đúng. Bạn tăng gấp đôi độ mạnh của nó. Xác suất lớn nhất và thời gian để đạt tới nó thay đổi ra sao?
2. Bây giờ cú đẩy ở xa cộng hưởng, $\delta = 20\,\Omega$. Bạn tăng gấp đôi độ mạnh của nó. Xác suất lớn nhất thay đổi ra sao, còn thời gian thì sao?
3. Tại cộng hưởng, sau thời gian $2\pi/\Omega$, hệ trở về trạng thái 1. Trạng thái có đúng y như cũ không? (Hãy nhớ lại một vòng quay trọn trong Chương 9.)
:::
