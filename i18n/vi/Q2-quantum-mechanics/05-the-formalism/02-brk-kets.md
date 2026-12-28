---
title: Trạng thái là một vectơ
source: content/Q2-quantum-mechanics/05-the-formalism/02-brk-kets.md
source_hash: "d88eec30"
translator: agent
reviewed_by: ""
---

Bạn và một người bạn dùng chung một nguồn photon đơn. Bạn đặt các tấm phim theo phương ngang và phương dọc. Bạn của bạn lại thích các đường chéo, và đã xoay tất cả đi $45°$. Hai người nghiên cứu cùng một photon, và mỗi người viết ra hai biên độ. Hai danh sách không khớp nhau. Mục này đi tìm cái mà cả hai người cùng mô tả.

## Một photon, hai danh sách

Ta gọi photon chắc chắn đi qua tấm phim ngang là $\lvert\mathrm{H}\rangle$, và photon chắc chắn đi qua tấm phim dọc là $\lvert\mathrm{V}\rangle$. Kí hiệu như thế gọi là một *ket*. Paul Dirac đã nghĩ ra nó [@dirac1939]. Giữa vạch đứng và dấu ngoặc nhọn, bạn viết bất cứ thứ gì gọi tên được trạng thái: một chữ, một số, một mũi tên. Với một trạng thái không có tên riêng, ta viết $\lvert\psi\rangle$, đọc là "ket psi". Ket chính là **vectơ trạng thái** của photon.

Photon có hướng $\alpha$ đi qua tấm phim ngang của bạn với biên độ $\cos\alpha$, và qua tấm phim dọc với biên độ $\sin\alpha$. Vậy ta dựng nó từ hai ket, như dựng một mũi tên từ hai phần của nó:
$$ \lvert\alpha\rangle = \cos\alpha\,\lvert\mathrm{H}\rangle + \sin\alpha\,\lvert\mathrm{V}\rangle . $$ {#eq:brk-alpha}
Với một trạng thái bất kì của một photon, ta viết
$$ \lvert\psi\rangle = a\,\lvert\mathrm{H}\rangle + b\,\lvert\mathrm{V}\rangle . $$ {#eq:brk-ket}
$a$ và $b$ là các *thành phần* của trạng thái. Mỗi thành phần là một biên độ, còn $|a|^2$ và $|b|^2$ là xác suất của hai câu trả lời. Vì thế
$$ |a|^2 + |b|^2 = 1 . $$ {#eq:brk-one}
$\lvert\mathrm{H}\rangle$ và $\lvert\mathrm{V}\rangle$ hợp lại thành một *cơ sở*. Mọi trạng thái đều là tổng của chúng, và chúng loại trừ nhau: photon ở trạng thái $\lvert\mathrm{H}\rangle$ không bao giờ đi qua tấm phim dọc.

Ket không phải là một mũi tên trong căn phòng, dù với photon hai thứ trông giống nhau. Nó là vectơ theo một nghĩa rộng hơn. Bạn có thể nhân nó với một số, rồi cộng thêm một ket khác, và kết quả vẫn là một vật cùng loại. Người ta không đòi hỏi gì hơn ở một vectơ (math3:A1, Chương 4). Ở Chương 2, bạn đã làm cả hai việc đó với các hàm sóng, và gọi kết quả là [[superposition-of-states|chồng chất trạng thái]].

## Xoay các trục

Bạn của bạn có cơ sở $\lvert\beta\rangle$ và $\lvert\beta + 90°\rangle$ với $\beta = 45°$. Những con số nào nằm trong danh sách thứ hai? Trước hết, hãy vẽ mũi tên của photon. Sau đó vẽ cả hai cặp trục, @fig:brk-two-bases. Khi các trục xoay, mũi tên không nhúc nhích. Chỉ có các hình chiếu của nó thay đổi.

::: figure fig:brk-two-bases {fig=q2-05-two-bases width=1 interactive=brk-basis}
Một trạng thái và hai danh sách. Mũi tên màu ở hai hình là một. (a) Trong cơ sở của bạn, các thành phần của nó là 0,6 và 0,8. (b) Trong cơ sở của người bạn, xoay đi $45°$, chúng là 0,99 và 0,14.
:::

::: derivation der:brk-turn (Thành phần mới từ thành phần cũ)
Theo @eq:brk-alpha, các ket của cơ sở mới là $\lvert\beta\rangle = \cos\beta\,\lvert\mathrm{H}\rangle + \sin\beta\,\lvert\mathrm{V}\rangle$ và $\lvert\beta + 90°\rangle = -\sin\beta\,\lvert\mathrm{H}\rangle + \cos\beta\,\lvert\mathrm{V}\rangle$. Ta cần viết ngược lại. Nhân phương trình thứ nhất với $\cos\beta$, phương trình thứ hai với $\sin\beta$, rồi trừ. Sau đó nhân phương trình thứ nhất với $\sin\beta$, phương trình thứ hai với $\cos\beta$, rồi cộng:
$$ \lvert\mathrm{H}\rangle = \cos\beta\,\lvert\beta\rangle - \sin\beta\,\lvert\beta + 90°\rangle , \qquad \lvert\mathrm{V}\rangle = \sin\beta\,\lvert\beta\rangle + \cos\beta\,\lvert\beta + 90°\rangle . $$
Thay hai kết quả này vào $a\,\lvert\mathrm{H}\rangle + b\,\lvert\mathrm{V}\rangle$, rồi gom những gì đứng trước mỗi ket mới.
:::

Các thành phần trong cơ sở đã xoay là
$$ a' = a\cos\beta + b\sin\beta , \qquad b' = -a\sin\beta + b\cos\beta . $$ {#eq:brk-turn}
Với $a = \cos\alpha$ và $b = \sin\alpha$, ta được $a' = \cos(\alpha - \beta)$. Bình phương của nó là định luật Malus cho góc giữa photon và tấm phim của người bạn. Vậy @eq:brk-turn biết mọi tấm phim cùng một lúc. Hai con số của bạn đủ để đoán trước điều gì xảy ra ở bất kì tấm phim nào, và hai con số kia cũng thế.

::: example ex:brk-friend (Danh sách của người bạn)
Bạn có $a = 0{,}6$ và $b = 0{,}8$. Với $\beta = 45°$, cả sin và cosin đều bằng 0,7071. Vậy bạn của bạn viết
$$ a' = 0.7071 \times (0.6 + 0.8) = 0.990 , \qquad b' = 0.7071 \times (-0.6 + 0.8) = 0.141 . $$
Hai bình phương là 0,98 và 0,02, tổng của chúng bằng 1. Để kiểm tra, hãy nhìn vào các góc. Hai con số của bạn ứng với hướng $53{,}1°$. Hướng này cách trục thứ nhất của người bạn $8{,}1°$, và $\cos 8{,}1° = 0{,}990$.
:::

Với bạn, photon ở $45°$ là một chồng chất. Với bạn của bạn, nó là một trong hai trạng thái cơ sở, không trạng thái nào đơn giản hơn được. Vậy hỏi một trạng thái "có phải" là chồng chất hay không thì vô nghĩa. Bạn phải nói rõ: chồng chất của những gì.

## Thành phần có pha

E1 biết một loại ánh sáng mà không mũi tên nào vẽ được. Cho hai phần của trường lớn bằng nhau, và cho một phần đến muộn một phần tư chu kì (@eq:emw-two-components). Khi đó đầu mút của trường chạy theo một đường tròn. Với biên độ phức, một phần tư chu kì là một thừa số $i$ hoặc $-i$. Vậy có hai trạng thái tròn, và trong hai trạng thái ấy ánh sáng quay theo hai chiều ngược nhau:
$$ \lvert\mathrm{C}_+\rangle = \frac{1}{\sqrt2}\bigl(\lvert\mathrm{H}\rangle + i\,\lvert\mathrm{V}\rangle\bigr) , \qquad \lvert\mathrm{C}_-\rangle = \frac{1}{\sqrt2}\bigl(\lvert\mathrm{H}\rangle - i\,\lvert\mathrm{V}\rangle\bigr) . $$ {#eq:brk-circular}
Nói chung, các thành phần của một ket là những số phức. Bạn có thể vẽ mỗi thành phần như một chiếc kim đồng hồ, @fig:brk-clock. Độ dài của kim là độ lớn của biên độ, còn hướng của kim là pha.

::: figure fig:brk-clock {fig=q2-05-clock width=1}
Bốn trạng thái của một photon. Ở mỗi trạng thái, đồng hồ bên trái cho thành phần dọc theo $\lvert\mathrm{H}\rangle$, đồng hồ bên phải cho thành phần dọc theo $\lvert\mathrm{V}\rangle$. Pha bằng không khi kim chỉ sang phải, và tăng ngược chiều kim đồng hồ thật. (a) $45°$, (b) $135°$, (c) $\lvert\mathrm{C}_+\rangle$. (d) Cả hai kim của (c) cùng xoay một góc $60°$: đây vẫn là trạng thái ở (c).
:::

Mọi chiếc kim trong hình đều dài bằng nhau. Một tấm phim ngang hay dọc không phân biệt được các trạng thái này, vì photon nào cũng đi qua với xác suất $\frac12$. Khác biệt nằm ở góc giữa hai kim. Tấm phim ở $45°$ nhìn thấy nó: tấm phim này cho qua mọi photon của (a), không photon nào của (b), và một nửa số photon của (c).

Bây giờ hãy xoay cả hai kim cùng một góc, tức là nhân $a$ và $b$ với cùng một số $e^{i\gamma}$. Theo @eq:brk-turn, cả hai thành phần mới cũng nhận thừa số này, với $\beta$ bất kì. Mọi xác suất giữ nguyên. Vậy hai danh sách mô tả cùng một trạng thái. Chỉ góc giữa hai kim là đáng kể. Bạn đã biết trường hợp đơn giản nhất. Xoay photon đi $180°$, cả $a$ và $b$ đều đổi dấu. Nhưng một tấm phim không thể nói đầu nào của trục là đầu trên.

## Hàm sóng cũng là một danh sách

Ở @sec:sst-matrix, máy tính cất hàm sóng dưới dạng một danh sách. Nó cắt trục thành những ô có độ dài $h$, và giữ một số $\psi_j$ cho mỗi ô. Xác suất tìm thấy hạt trong ô $j$ là mật độ nhân với độ dài, $|\psi_j|^2h$. Vậy $\psi_j\sqrt h$ là một biên độ, biên độ ứng với "hạt ở trong ô $j$". Ta viết $\lvert j\rangle$ cho một hạt chắc chắn ở trong ô $j$. Khi đó
$$ \lvert\psi\rangle = \sum_j \psi_j\sqrt h\;\lvert j\rangle , \qquad \sum_j |\psi_j|^2h = 1 . $$ {#eq:brk-grid}
Hãy so sánh với @eq:brk-ket và @eq:brk-one. Hai bên là một. Photon có hai thành phần, còn hạt trên lưới có mỗi ô một thành phần. Các trạng thái $\lvert j\rangle$ loại trừ nhau, như $\lvert\mathrm{H}\rangle$ và $\lvert\mathrm{V}\rangle$. Chuẩn của hàm sóng nói rằng vectơ có độ dài 1.

Và danh sách theo ô chỉ là một trong rất nhiều danh sách. @fig:brk-bars cho thấy một hạt trong hộp ở trạng thái $(\psi_1 + \psi_2)/\sqrt2$. Khi được hỏi về vị trí, nó có một biên độ cho mỗi ô. Khi được hỏi về năng lượng, nó có một biên độ cho mỗi mức, và đó chính là các số $c_n$ của @eq:sst-sum. Danh sách thứ nhất có 16 số, danh sách thứ hai chỉ có hai số đáng kể. Thế mà chúng mô tả cùng một trạng thái, như danh sách của bạn và của người bạn. Đi từ danh sách này sang danh sách kia là xoay các trục trong một không gian có nhiều hướng.

::: figure fig:brk-bars {fig=q2-05-bars width=1}
Một trạng thái của hạt trong hộp, viết trong hai cơ sở. (a) Biên độ cho mỗi ô trong 16 ô. Đường cong là hàm sóng nhân với $\sqrt h$. (b) Biên độ cho mỗi mức của hộp. Danh sách này chỉ có hai số khác không.
:::

Không gian chứa mọi trạng thái của một hệ có tên trong toán học là không gian Hilbert (math3:N7, Chương 2). Với sự phân cực của photon, nó có hai chiều, còn với chiếc hộp, nó có vô số chiều. Điều gì xảy ra khi các ô ngày càng hẹp thì cần cẩn thận đôi chút, và ta sẽ trở lại với câu hỏi đó. Các quy tắc của mục này và mục sau vẫn giữ nguyên.

::: check chk:brk-kets
1. Một photon có các thành phần $(1, 0)$ trong cơ sở của bạn. Với một người bạn có các tấm phim xoay đi $30°$, nó có những thành phần nào?
2. Những danh sách nào sau đây thuộc về cùng một trạng thái: $(0{,}6;\ 0{,}8)$, $(-0{,}6;\ -0{,}8)$, $(0{,}6;\ -0{,}8)$, $(0{,}6i;\ 0{,}8i)$?
3. Một hạt trên lưới bốn ô có bốn biên độ bằng nhau. Chúng lớn bao nhiêu, nếu chúng là số thực dương?
:::
