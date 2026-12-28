---
title: Các hàm điều hoà cầu
source: content/Q2-quantum-mechanics/07-three-dimensions-and-angular-momentum/05-agm-harmonics.md
source_hash: "bb6f4a21"
translator: agent
reviewed_by: ""
---

Các tên $\lvert l, m_l\rangle$ đã đầy đủ, nhưng ta không nhìn thấy một cái tên. Ở trạng thái $\lvert 2, 1\rangle$ thì ta gặp hạt ở đâu? Trong phần trước, ba hàm có $l = 1$ hiện ra dưới dạng sin và cosin. Ở đây ta đi tiếp đến $l = 2$ và biến các công thức thành hình vẽ. Hãy ngắm chúng thật chậm, vì công ấy không uổng. Chính vài hàm này cho ta hình dạng của nguyên tử và chuyển động quay của phân tử. Chúng còn mô tả Mặt Trời rung ra sao và Trái Đất khác một quả cầu ở chỗ nào.

## Chín hàm đầu tiên

Bây giờ ta chỉ hỏi về hướng, không hỏi về khoảng cách. Một hàm của hai góc có $L^2$ xác định và $L_z$ xác định được viết là $Y_l^{m_l}(\theta, \phi)$. Các hàm này gọi là *hàm điều hoà cầu*. Bình phương của chúng, cộng theo mọi hướng, cho 1:
$$ \int_0^{2\pi}\!\!\int_0^{\pi} \bigl|Y_l^{m_l}\bigr|^2\,\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = 1 . $$ {#eq:agm-harmonic-norm}
Vậy $|Y|^2$ là xác suất trên một đơn vị góc khối. Nếu mọi hướng đều có khả năng như nhau, nó sẽ bằng $1/4\pi = 0{,}080$ ở khắp nơi.

Muốn tìm các hàm ấy, hãy bắt đầu từ hàm trên cùng của @eq:agm-top-function và đi xuống bằng $\hat{L}_-$. @tbl:agm-harmonics ghi kết quả cho $l = 0$, 1 và 2.

| $l$ | $m_l$ | $Y_l^{m_l}$ | Lớn nhất | Bằng không |
| --- | --- | --- | --- | --- |
| 0 | 0 | $\sqrt{1/4\pi}$ | như nhau ở mọi nơi | không đâu cả |
| 1 | 0 | $\sqrt{3/4\pi}\,\cos\theta$ | hai cực | xích đạo |
| 1 | $\pm 1$ | $\mp\sqrt{3/8\pi}\,\sin\theta\,e^{\pm i\phi}$ | xích đạo | hai cực |
| 2 | 0 | $\sqrt{5/16\pi}\,(3\cos^2\theta - 1)$ | hai cực | $54{,}7°$ và $125{,}3°$ |
| 2 | $\pm 1$ | $\mp\sqrt{15/8\pi}\,\sin\theta\cos\theta\,e^{\pm i\phi}$ | $45°$ và $135°$ | hai cực, xích đạo |
| 2 | $\pm 2$ | $\sqrt{15/32\pi}\,\sin^2\theta\,e^{\pm 2i\phi}$ | xích đạo | hai cực |

: Chín hàm điều hoà cầu đầu tiên. {#tbl:agm-harmonics}

Mỗi hàm là một tích. Một thừa số chỉ phụ thuộc vào $\theta$, thừa số kia là sóng $e^{im_l\phi}$ chạy quanh trục. Bình phương của sóng này bằng 1. Vậy $|Y|^2$ hoàn toàn không phụ thuộc vào $\phi$, và mỗi quả cầu trong @fig:agm-harmonics trông như nhau từ mọi phía quanh trục.

::: figure fig:agm-harmonics {fig=q2-07-harmonics width=1 interactive=agm-harmonics}
Chín hàm của @tbl:agm-harmonics vẽ trên quả cầu. Chỗ nào càng sẫm thì càng dễ gặp hạt theo hướng ấy. Trục $z$ hướng lên và hơi ngả về phía bạn. Trong hình động, hãy chọn $l$ và $m_l$, nghiêng quả cầu và cho thời gian chạy. Màu sắc cho biết dấu của phần thực, và bạn thấy sóng chạy quanh trục.
:::

Hãy nhìn hai hình có $m_l = 1$ và $m_l = -1$. Chúng giống hệt nhau, dù ở trạng thái này hạt quay sang trái còn ở trạng thái kia hạt quay sang phải. Xác suất không cho thấy sự khác nhau. Bạn đã gặp điều này: các sóng $e^{ikx}$ và $e^{-ikx}$ có cùng một mật độ phẳng, còn động lượng của chúng thì ngược nhau (@sec:wfn-momentum). Chuyển động quay nằm trong pha. Khi thời gian trôi, sóng $e^{i(m_l\phi - Et/\hbar)}$ chạy quanh trục, còn mật độ đứng yên tại chỗ.

## Quả cầu và hình khối

Sách vở vẽ các hàm này theo hai cách. Quả cầu có chỗ đậm chỗ nhạt là một cách. Cách kia là một hình khối. Theo mỗi hướng, hãy vẽ từ tâm một đoạn thẳng có độ dài bằng mật độ. Đầu mút của tất cả các đoạn ấy làm thành một mặt. @fig:agm-shapes vẽ một trạng thái bằng ba hình.

::: figure fig:agm-shapes {fig=q2-07-shapes width=1}
Ba hình của trạng thái $\lvert 2, 0\rangle$. (a) Mật độ $|Y|^2$ theo góc $\theta$. Đường đứt nét là $1/4\pi$. (b) Vẫn mật độ ấy, vẽ bằng độ đậm nhạt trên quả cầu. (c) Vẫn mật độ ấy, vẽ thành hình khối, cắt qua trục $z$. Đoạn đỏ dài đúng bằng $|Y|^2$ theo hướng của nó.
:::

Hình khối có hai thùy lớn dọc theo trục và một cái vành nhỏ quanh thắt lưng. Rất dễ đọc sai hình này. Mặt ấy không phải là một bức tường, và hạt không nằm trên đó. Hình khối không nói gì về khoảng cách. Nó là một đồ thị cuốn quanh một điểm. Một thùy dài có nghĩa là "hay gặp theo hướng này", và chỉ có thế.

::: example ex:agm-cones (Gần trục thì hay gặp đến đâu?)
Một người tìm hạt theo mọi hướng lệch khỏi trục $z$ chưa đến $45°$, ở phía trên hay ở phía dưới. Nếu $l = 1$ thì hạt ở đó thường xuyên đến đâu?

*Trạng thái $\lvert 1, 0\rangle$.* Hai hình nón như nhau, nên ta lấy một hình rồi nhân đôi:
$$ P = 2 \cdot 2\pi \cdot \frac{3}{4\pi}\int_0^{45°} \cos^2\theta\,\sin\theta\,\mathrm{d}\theta = 1 - \cos^3 45° = 0.646 . $$

*Các trạng thái $\lvert 1, \pm 1\rangle$.* Bây giờ $\sin^2\theta$ đứng vào chỗ của $2\cos^2\theta$. Với $\sin^2\theta = 1 - \cos^2\theta$, tích phân cho
$$ P = 1 - \tfrac32\cos 45° + \tfrac12\cos^3 45° = 0.116 . $$

*Mọi hướng như nhau.* Hai hình nón chiếm phần $1 - \cos 45° = 0{,}293$ của tất cả các hướng.

*So sánh.* Ở trạng thái $\lvert 1, 0\rangle$, ta gặp hạt ở đó nhiều gấp hơn hai lần so với khi mọi hướng như nhau, còn ở hai trạng thái kia thì ít hơn hẳn. Hãy cộng cả ba trạng thái: $0{,}646 + 2 \times 0{,}116 = 0{,}878$, tức là $3 \times 0{,}293$. Lấy trung bình trên cả ba thì không có hướng nào được ưu tiên. Phần 8 sẽ cho thấy đây không phải là chuyện tình cờ.
:::

## Hình vẽ có khớp với mũi tên không?

Trong @fig:agm-tilt, trạng thái ở bậc trên cùng là một mũi tên chỉ gần dọc theo $z$. Một hạt có mômen động lượng hướng lên thì chạy quanh trên một đường nằm ngang. Vậy bạn chờ đợi gặp nó gần xích đạo, và nó ở đúng đó: $\sin^{2l}\theta$ chỉ lớn khi gần $90°$. $l$ càng lớn thì cái đai càng hẹp.

Với $m_l = 0$, mũi tên nằm ngang. Một hạt có mũi tên nằm ngang thì chạy qua hai cực. Nhưng trong mặt phẳng nào? Thành phần $L_x$ không xác định, nên tất cả các mặt phẳng ấy đều góp phần. Mọi vòng tròn đi qua hai cực gặp nhau ở đâu? Ở hai cực. Vì thế $\lvert 1, 0\rangle$ và $\lvert 2, 0\rangle$ mạnh ở đó. Điều này cũng trả lời một câu hỏi mà nhiều người thắc mắc. Ở trạng thái $\lvert 1, 0\rangle$, hạt không đứng yên. Nó có đủ mômen động lượng $\sqrt2\,\hbar$, và chỉ một thành phần của mômen ấy bằng không.

Đến đây, hình ảnh mũi tên còn giúp ta. Hỏi thêm nữa thì nó chịu. Mũi tên không có những đường mà ở đó ta không bao giờ gặp hạt, còn mật độ thật thì có. Ở trạng thái $\lvert 2, 0\rangle$, không ai gặp hạt ở góc $54{,}7°$ kể từ trục. Những đường như thế sinh ra từ các sóng triệt tiêu nhau, và không mũi tên nào kể cho bạn nghe về chúng được.

## Các đường không, và việc đi sang phía đối diện

Những đường mà trên đó hàm bằng không là các nút của nó. Hãy lấy phần thực của $Y_l^{m_l}$, như khi bạn nhìn sóng trên mặt hồ. Thừa số $\cos m_l\phi$ bằng không trên $|m_l|$ vòng tròn đi qua cả hai cực. Thừa số chứa $\theta$ bằng không trên $l - |m_l|$ vòng tròn quanh trục. Cộng lại bao giờ cũng có $l$ vòng, @fig:agm-nodes.

::: figure fig:agm-nodes {fig=q2-07-nodes width=1}
Phần thực của các hàm có $l = 3$. Ở các phần đỏ nó dương, ở các phần trắng nó âm. Mỗi quả cầu có ba vòng tròn mà ở đó hàm đổi dấu. Từ trái sang phải, cứ mỗi quả lại có thêm một vòng đi qua hai cực.
:::

Đây vẫn là quy tắc của chiếc hộp. Ở đó, mỗi mức mới có thêm một nút, và nhiều nút hơn nghĩa là sóng ngắn hơn, động năng lớn hơn (@fig:sst-box-levels). Ở đây $l$ đếm số nút trên quả cầu, và năng lượng quay tăng theo $l(l + 1)$. Chia $l$ vòng tròn ấy thế nào thì không quan trọng. Vì vậy cả $2l + 1$ trạng thái có cùng một $L^2$.

Bây giờ hãy đi từ một điểm bất kì, thẳng qua tâm, đến điểm ở phía đối diện. Hàm thay đổi ra sao? Góc $\theta$ trở thành $180° - \theta$, còn $\phi$ tăng thêm $180°$. Theo các toạ độ cũ, $x$, $y$ và $z$ đều đổi dấu.

::: derivation der:agm-parity (Dấu ở phía đối diện)
Hàm trên cùng là $(x + iy)^l$ chia cho $r^l$. Nó có $l$ thừa số, và thừa số nào cũng đổi dấu. Vậy cả hàm nhận thêm thừa số $(-1)^l$. Theo @eq:agm-components, toán tử $\hat{L}_-$ lấy đi một toạ độ và đặt một toạ độ khác vào chỗ ấy. Số thừa số vẫn là $l$. Vậy mọi hàm của cột đều như nhau về mặt này:
$$ Y_l^{m_l}(180° - \theta,\; \phi + 180°) = (-1)^l\;Y_l^{m_l}(\theta, \phi) . $$ {#eq:agm-parity}
:::

Bạn đã biết điều này dưới tên tính chẵn lẻ (@sec:sst-shape). Khi $l$ chẵn, hai phía có cùng dấu, khi $l$ lẻ thì trái dấu, @fig:agm-parity. Dù thế nào thì mật độ ở hai phía cũng bằng nhau. Cái dấu trở nên quan trọng ngay khi ánh sáng xen vào (@sec:agm-molecule).

::: figure fig:agm-parity {fig=q2-07-parity width=1}
Các hình cắt qua trục $z$ của ba trạng thái có $m_l = 0$. Độ dài của đoạn thẳng theo mỗi hướng là $|Y|$, còn các dấu là dấu của $Y$. Hãy đi từ một thùy, qua tâm, sang phía bên kia. (a) $l = 1$: dấu thay đổi. (b) $l = 2$: dấu giữ nguyên. (c) $l = 3$: dấu thay đổi.
:::

## Mọi hàm trên quả cầu

Các hàm này còn một công dụng nữa. Mỗi hàm ứng với một cặp giá trị riêng của nó, của hai toán tử Hermite. Vì thế hai hàm bất kì trong số chúng trực giao với nhau (@der:brk-orthogonal), và mọi hàm của hướng đều là một tổng của chúng. Như mọi khi, bình phương của các hệ số là xác suất đo được các giá trị ấy.

::: example ex:agm-cos-square (Hai giá trị trong một trạng thái)
Một trạng thái có hàm sóng $\psi \propto \cos^2\theta$. Phép đo $L^2$ có thể cho những giá trị nào, và thường xuyên đến đâu?

*Tách ra.* Theo @tbl:agm-harmonics, $3\cos^2\theta - 1$ thuộc về $l = 2$. Vậy ta viết $\cos^2\theta = \frac13 + \frac13(3\cos^2\theta - 1)$. Phần thứ nhất có $l = 0$.

*Trọng số.* Hãy viết cả hai phần theo bảng: $\frac13 = \frac13\sqrt{4\pi}\;Y_0^0$ và $\frac13(3\cos^2\theta - 1) = \frac13\sqrt{16\pi/5}\;Y_2^0$. Bình phương của hai thừa số là $4\pi/9$ và $16\pi/45$. Tỉ số của chúng là 5 trên 4.

*Kết quả.* Trong $\frac59$ số lần đo, $L^2$ bằng không, và trong $\frac49$ số lần đo nó bằng $6\hbar^2$. Giá trị trung bình là $\frac{8}{3}\hbar^2$. Thành phần $L_z$ lần nào cũng bằng không. Giá trị $l = 1$ không bao giờ xuất hiện, vì $\cos^2\theta$ có cùng dấu ở hai phía của tâm.
:::

Cách làm này còn dùng được cho những thứ chẳng dính gì đến vật lí lượng tử. Độ cao của mặt đất so với mực nước biển là một hàm trên quả cầu. Ánh sáng vô tuyến yếu ớt của bầu trời cũng vậy. Cả hai được viết thành tổng của các hàm này, đến $l$ cỡ vài nghìn. $l$ lớn nghĩa là chi tiết nhỏ, từ một ngọn đồi đến thung lũng bên cạnh chừng $180°/l$.

::: check chk:agm-harmonics
1. Phần thực của $Y_5^2$ có bao nhiêu vòng tròn không, và bao nhiêu vòng trong số đó đi qua hai cực? Ở phía bên kia của tâm, hàm có dấu gì?
2. Hai trạng thái có $l = 1$ và có cùng mật độ. Một trạng thái có $m_l = 1$, trạng thái kia có $m_l = -1$. Hãy nêu một phép đo phân biệt được chúng.
3. Mật độ của $\lvert 2, 1\rangle$ lớn nhất theo những hướng nào? Hình ảnh mũi tên giải thích ra sao việc nó bằng không ở hai cực?
:::
