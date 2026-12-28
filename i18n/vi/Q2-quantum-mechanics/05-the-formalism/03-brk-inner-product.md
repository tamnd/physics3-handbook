---
title: Trong một trạng thái có bao nhiêu phần của trạng thái khác
source: content/Q2-quantum-mechanics/05-the-formalism/03-brk-inner-product.md
source_hash: "f22bb0bc"
translator: agent
reviewed_by: ""
---

Mọi thí nghiệm với tấm phim đều đặt một câu hỏi: trong trạng thái đi tới, có bao nhiêu phần của trạng thái mà tấm phim cho qua? Với hai mũi tên, hình chiếu cho câu trả lời. Mục này tìm hình chiếu cho mọi trạng thái, kể cả những trạng thái bạn không vẽ được. Kết quả là một kí hiệu ngắn, và đằng sau nó là mọi xác suất của cơ học lượng tử.

## Hình chiếu của một mũi tên

Hai mũi tên có độ dài 1 có các thành phần $(u_1, u_2)$ và $(v_1, v_2)$. Tích vô hướng $u_1v_1 + u_2v_2$ của chúng là cosin của góc giữa hai mũi tên. Đó là độ dài hình chiếu của mũi tên này lên mũi tên kia, @fig:brk-shadow. Với photon ở góc $\alpha$ và tấm phim ở góc $\theta$, nó cho
$$ \cos\theta\cos\alpha + \sin\theta\sin\alpha = \cos(\theta - \alpha) , $$
và đây là biên độ để đi qua. Bạn nhân từng cặp số tương ứng, rồi cộng lại.

::: figure fig:brk-shadow {fig=q2-05-shadow width=1}
Hình chiếu của một trạng thái lên một trạng thái khác. Photon có hướng $\alpha = 70°$. Tấm phim đứng ở (a) $30°$, (b) $-20°$ và (c) $120°$. Đoạn đậm là hình chiếu lên trục của phim. Ở (b), hai hướng vuông góc, và không còn lại gì của hình chiếu. Ở (c), hình chiếu dài bằng $\cos 50°$.
:::

## Vì sao một danh sách cần dấu sao

Bây giờ hãy thử như vậy với một trạng thái tròn. Trong chính $\lvert\mathrm{C}_+\rangle$ có bao nhiêu phần của $\lvert\mathrm{C}_+\rangle$? Câu trả lời phải là 1. Nhưng nhân từng cặp số, ta được
$$ \frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2} + \frac{i}{\sqrt2}\cdot\frac{i}{\sqrt2} = \frac12 - \frac12 = 0 . $$
Còn thiếu một thứ. Các bình phương trong @eq:brk-one cho thấy đó là gì. $|a|^2$ là $a^*a$, không phải $a^2$. Vậy một trong hai danh sách phải nhận dấu sao. Với trạng thái $\lvert\phi\rangle$ có thành phần $(\phi_1, \phi_2)$ và $\lvert\psi\rangle$ có thành phần $(\psi_1, \psi_2)$, ta định nghĩa *tích trong*
$$ \langle\phi\vert\psi\rangle = \phi_1^*\,\psi_1 + \phi_2^*\,\psi_2 . $$ {#eq:brk-inner}
Khi có nhiều thành phần hơn, tổng có nhiều số hạng hơn. Dirac cắt đôi kí hiệu này ở giữa. Nửa bên trái $\langle\phi\rvert$ gọi là *bra*, và hai nửa ghép lại thành từ tiếng Anh "bracket", nghĩa là dấu ngoặc. Bra là danh sách của $\lvert\phi\rangle$ với dấu sao ở mỗi số. Ta viết bra thành một hàng, và ket thành một cột. Khi đó @eq:brk-inner là một hàng nhân với một cột:
$$ \begin{pmatrix} \phi_1^* & \phi_2^* \end{pmatrix} \begin{pmatrix} \psi_1 \\ \psi_2 \end{pmatrix} = \phi_1^*\,\psi_1 + \phi_2^*\,\psi_2 . $$

::: example ex:brk-bra (Một tích trong với các số phức)
Lấy $\lvert\psi\rangle$ có thành phần $(0{,}6;\ 0{,}8i)$, và $\lvert\mathrm{C}_+\rangle$ có thành phần $(1, i)/\sqrt2$. Bra của $\lvert\mathrm{C}_+\rangle$ là $(1, -i)/\sqrt2$. Vậy
$$ \langle\mathrm{C}_+\vert\psi\rangle = \frac{0.6 + (-i)(0.8i)}{\sqrt2} = \frac{0.6 + 0.8}{\sqrt2} = 0.990 . $$
Nếu quên dấu sao, bạn được $(0{,}6 - 0{,}8)/\sqrt2 = -0{,}141$. Đây là tích trong với trạng thái tròn kia, $\lvert\mathrm{C}_-\rangle$. Quên dấu sao thì được một con số trông vẫn ổn, nhưng nó trả lời một câu hỏi khác.
:::

Từ @eq:brk-inner suy ra ngay ba điều. Nếu bạn đổi chỗ hai trạng thái, dấu sao trong mỗi tích chuyển sang phía bên kia:
$$ \langle\phi\vert\psi\rangle = \langle\psi\vert\phi\rangle^* . $$ {#eq:brk-swap}
Một trạng thái với chính nó cho $\langle\psi\vert\psi\rangle = 1$, vì độ dài bằng 1. Và nếu $\langle\phi\vert\psi\rangle = 0$, hai trạng thái loại trừ nhau. Ta nói chúng vuông góc, hay trực giao, với nhau. $\lvert\mathrm{H}\rangle$ và $\lvert\mathrm{V}\rangle$ trực giao, và ở đây đó là góc vuông thật. $\lvert\mathrm{C}_+\rangle$ và $\lvert\mathrm{C}_-\rangle$ cũng trực giao, dù không ai vẽ được một góc nào giữa chúng.

## Quy tắc cho mọi trạng thái

Tấm phim cho một trạng thái đi qua và chặn trạng thái trực giao với nó. Nhiều dụng cụ khác làm như thế với những trạng thái khác, và một dòng mô tả được tất cả. Giả sử hệ ở trạng thái $\lvert\psi\rangle$, và bạn thử xem nó có ở trạng thái $\lvert\phi\rangle$ không. Xác suất để câu trả lời là "có" bằng
$$ P = \bigl|\langle\phi\vert\psi\rangle\bigr|^2 . $$ {#eq:brk-born}
Đây là [[born-rule|quy tắc Born]] ở dạng tổng quát. Quy tắc cũ, dành cho vị trí, là trường hợp $\lvert\phi\rangle$ là trạng thái của một ô. $\langle\phi\vert\psi\rangle$ là biên độ để tìm thấy $\lvert\phi\rangle$ trong $\lvert\psi\rangle$.

Kết quả có phụ thuộc vào việc bạn dùng tấm phim của ai không? Nó không được phép phụ thuộc. Bước sau đây cho thấy điều đó.

::: derivation der:brk-same (Cơ sở nào cũng cho cùng một tích trong)
Viết $c$ thay cho $\cos\beta$ và $s$ thay cho $\sin\beta$. Theo @eq:brk-turn, bạn của bạn tính
$$ (\phi_1c + \phi_2s)^*\,(\psi_1c + \psi_2s) + (-\phi_1s + \phi_2c)^*\,(-\psi_1s + \psi_2c) . $$
Hãy nhân ra. Các số hạng có $\phi_1^*\psi_1$ mang hệ số $c^2 + s^2 = 1$, và các số hạng có $\phi_2^*\psi_2$ cũng vậy. Các số hạng chéo mang hệ số $cs - sc = 0$. Cái còn lại là @eq:brk-inner.
:::

Xác suất không được lớn hơn 1. Có phải @eq:brk-born luôn tôn trọng điều này, với mọi trạng thái?

::: derivation der:brk-cauchy (Không tích trong nào lớn hơn 1)
Từ $\lvert\psi\rangle$, hãy bớt đi hình chiếu của nó lên $\lvert\phi\rangle$. Với $z = \langle\phi\vert\psi\rangle$, phần còn lại là
$$ \lvert r\rangle = \lvert\psi\rangle - z\,\lvert\phi\rangle . $$
Trong bra của phần còn lại, số $z$ nhận dấu sao. Vậy
$$ \langle r\vert r\rangle = \langle\psi\vert\psi\rangle - z\,\langle\psi\vert\phi\rangle - z^*\langle\phi\vert\psi\rangle + z^*z\,\langle\phi\vert\phi\rangle . $$
Theo @eq:brk-swap, $\langle\psi\vert\phi\rangle = z^*$. Vậy bốn số hạng là $1 - |z|^2 - |z|^2 + |z|^2 = 1 - |z|^2$. Vế trái là một tổng bình phương $|r_1|^2 + |r_2|^2$, và nó không bao giờ âm. Vậy $|z| \le 1$.
:::

Các thành phần cũng là những tích trong. Hãy nhân @eq:brk-ket với bra $\langle\mathrm{H}\rvert$. Số hạng thứ nhất cho $a$, số hạng thứ hai cho 0, nên $a = \langle\mathrm{H}\vert\psi\rangle$. Tương tự, $b = \langle\mathrm{V}\vert\psi\rangle$. Vậy mọi trạng thái có thể viết thành
$$ \lvert\psi\rangle = \lvert\mathrm{H}\rangle\langle\mathrm{H}\vert\psi\rangle + \lvert\mathrm{V}\rangle\langle\mathrm{V}\vert\psi\rangle . $$ {#eq:brk-parts}
Hãy đọc nó như một công thức nấu ăn: hỏi xem mỗi trạng thái cơ sở có mặt bao nhiêu phần, rồi ghép tất cả lại.

## Ánh sáng phân cực tròn gặp tấm phim

Một photon ở trạng thái $\lvert\mathrm{C}_+\rangle$ đến một tấm phim ở góc $\theta$. Bra của tấm phim là $(\cos\theta, \sin\theta)$, và
$$ \langle\theta\vert\mathrm{C}_+\rangle = \frac{\cos\theta + i\sin\theta}{\sqrt2} = \frac{e^{i\theta}}{\sqrt2} . $$
Bình phương độ lớn của nó bằng $\frac12$ với mọi $\theta$. Bạn xoay tấm phim thế nào cũng được, một nửa số photon vẫn đi qua, @fig:brk-circle-film. Góc của tấm phim đã đi vào pha của biên độ, nơi thí nghiệm này không nhìn thấy nó.

::: figure fig:brk-circle-film {fig=q2-05-circle-film width=0.85}
Xác suất đi qua một tấm phim theo góc của nó. Các photon ở trạng thái $\lvert 45°\rangle$ (đứt nét), ở trạng thái $(0{,}6;\ 0{,}8i)$ (chấm chấm) và ở trạng thái tròn $\lvert\mathrm{C}_+\rangle$ (liền).
:::

Ánh sáng đèn cũng thế. Nó không có hướng nào, và một nửa của nó đi qua bất kì tấm phim nào. Nó có phải là ánh sáng phân cực tròn không? Không. Với ánh sáng phân cực tròn, có một phép thử mà photon nào cũng vượt qua: một dụng cụ chỉ cho $\lvert\mathrm{C}_+\rangle$ đi qua. (E3 dựng nó từ một tấm phim và một bản trong suốt mỏng.) Với ánh sáng đèn, phép thử này chỉ cho qua một nửa, như mọi phép thử khác. Một phép thử không đủ để biết một trạng thái. Bạn phải hỏi theo nhiều cách.

## Dãy phim và hàm sóng

Hãy trở lại với ba tấm phim. Photon đi từ $\lvert\mathrm{H}\rangle$ qua trạng thái $\lvert\theta\rangle$ tới $\lvert\mathrm{V}\rangle$. Biên độ của nó là tích của hai tích trong:
$$ \langle\mathrm{V}\vert\theta\rangle\,\langle\theta\vert\mathrm{H}\rangle = \sin\theta\cos\theta . $$ {#eq:brk-chain}
Hãy đọc nó từ phải sang trái, như bạn đã đọc $\hat{a}^\dagger\hat{a}$ ở chương trước. Bình phương của nó là @eq:brk-third. Không có tấm giữa, biên độ là $\langle\mathrm{V}\vert\mathrm{H}\rangle = 0$.

Với hàm sóng, tích trong là một người quen cũ. Theo @eq:brk-grid, các số trong hai danh sách là $\phi_j\sqrt h$ và $\psi_j\sqrt h$. Hai căn bậc hai cho một $h$, và tổng theo các ô hẹp là một tích phân:
$$ \langle\phi\vert\psi\rangle = \sum_j \phi_j^*\,\psi_j\,h \;\to\; \int\phi^*(x)\,\psi(x)\,\mathrm{d}x . $$ {#eq:brk-integral}
Đây là tích phân chồng phủ ở @eq:sst-overlap. Biên độ của một mức là $c_n = \langle\psi_n\vert\Psi\rangle$, hình chiếu của trạng thái lên trục $n$. @tbl:brk-words đặt ba ngôn ngữ cạnh nhau.

| | Mũi tên trong mặt phẳng | Photon | Hàm sóng |
| --- | --- | --- | --- |
| danh sách | $(v_1, v_2)$ | $(a, b)$ | $\psi_j\sqrt h$, hoặc $\psi(x)$ |
| độ dài 1 | $v_1^2 + v_2^2 = 1$ | $\vert a\vert^2 + \vert b\vert^2 = 1$ | $\int\vert\psi\vert^2\,\mathrm{d}x = 1$ |
| hình chiếu | $u_1v_1 + u_2v_2$ | $\phi_1^*\psi_1 + \phi_2^*\psi_2$ | $\int\phi^*\psi\,\mathrm{d}x$ |
| một cơ sở khác | các trục đã xoay | phim đã xoay, các trạng thái tròn | các trạng thái $\psi_n$ của hộp |

: Một ý tưởng trong ba ngôn ngữ. Ở cả ba, $\langle\phi\vert\psi\rangle$ thay cho hình chiếu. {#tbl:brk-words}

::: check chk:brk-inner-product
1. Hãy tìm bra của $\bigl(\lvert\mathrm{H}\rangle + 2i\,\lvert\mathrm{V}\rangle\bigr)/\sqrt5$.
2. Một photon ở trạng thái $\lvert\mathrm{C}_+\rangle$ đi tới một tấm phim ở $20°$, rồi tới một dụng cụ chỉ cho $\lvert\mathrm{C}_-\rangle$ đi qua. Nó vượt qua cả hai với xác suất bao nhiêu?
3. $\langle\phi\vert\psi\rangle = 0{,}6i$. $\langle\psi\vert\phi\rangle$ bằng bao nhiêu, và xác suất tìm thấy $\lvert\phi\rangle$ trong $\lvert\psi\rangle$ là bao nhiêu?
:::
