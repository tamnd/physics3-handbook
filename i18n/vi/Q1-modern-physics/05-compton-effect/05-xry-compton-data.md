---
title: "Số liệu của Compton và từng sự kiện"
source: content/Q1-modern-physics/05-compton-effect/05-xry-compton-data.md
source_hash: "72e1f82f"
translator: agent
reviewed_by: ""
---

Công thức không có hằng số tự do thì dễ kiểm tra, và cũng dễ bị bác bỏ. Trong @eq:xry-compton, hệ số góc của độ dịch theo $1 - \cos\theta$ được cố định ở $h/(m_\mathrm{e}c)$, không còn gì để chỉnh. Ta sẽ đọc độ dịch từ chính hình vẽ của Compton và khớp hệ số góc ấy. Rồi ta chuyển sang các thí nghiệm năm 1925. Chúng cho thấy từng va chạm riêng lẻ đều bảo toàn năng lượng và động lượng, chứ không chỉ trung bình của nhiều va chạm.

## Phổ của Compton

Compton phải đo một tia yếu bằng máy quang phổ có độ phân giải cao. Muốn phân giải tốt hơn thì khe phải hẹp hơn, mà khe hẹp hơn lại cho qua còn ít hơn nữa một tia vốn đã yếu. Ông giải quyết bằng một ống tia X do chính ông thiết kế.

::: experiment xp:xry-compton1923 (Phổ của tia X tán xạ, 1923)
Arthur Compton đặt bia molypđen làm nguội bằng nước của một ống hẹp cách khối than chì khoảng $\qty{2}{cm}$ [@compton1923]. Ở $\qty{1.5}{kW}$, tia chiếu vào than chì mạnh gấp 125 lần so với ống Coolidge thông thường. Tia tán xạ đi qua hai khe cách nhau khoảng $\qty{18}{cm}$ và rộng $\qty{0.01}{cm}$. Tinh thể canxit phản xạ chúng ở bậc một vào buồng ion hoá. Hình 4 của ông cho vạch K-alpha của ống và các tia tán xạ ở $45°$, $90°$ và $135°$. Dù với ống này, tia tán xạ vẫn yếu hơn chùm tới khoảng $25\,000$ lần. Compton kẻ đường P qua đỉnh của tia tới và đường T ở chỗ công thức của ông đặt đỉnh dịch. Sai khác dưới 1 phút cung, tức khoảng $\qty{0.1}{pm}$, các đỉnh không dịch nằm trên P và các đỉnh dịch nằm trên T. Số liệu trích từ hình vẽ là bộ dữ liệu `data/Q1/compton1923`.
:::

Ông không in bảng số, vì điều ông muốn cho thấy là sự khớp với hai đường P và T. Muốn khớp độ dịch thì cần con số, và phần sau đọc chúng từ hình.

## Phép khớp

Máy quang phổ đo góc, không đo bước sóng. Định luật Bragg đổi góc thành bước sóng, và tỉ số giữa hai góc không cần đến khoảng cách mặt phẳng của tinh thể.

::: lab lab:xry-compton-fit (Tìm bước sóng Compton từ phổ của Compton) {kind=data data=compton1923}
*Mục tiêu.* Phổ của Compton phải cho hệ số góc $h/(m_\mathrm{e}c)$ của @eq:xry-compton. Hãy tìm độ dịch ở từng góc từ hình vẽ của ông, khớp đường thẳng qua gốc toạ độ, và so hệ số góc với $\lambda_\mathrm{C}$.

*Dữ liệu.* Tệp `data/Q1/compton1923/extract/compton-fig4.csv` cho vị trí các đỉnh, đọc bằng mắt từ Hình 4 của bài báo [@compton1923]. Mỗi số đọc tính bằng phút cung sau $6°30'$ trên thang của tinh thể canxit. Đỉnh đọc được tới khoảng 0,3 phút cung.

| Góc tán xạ $\theta$ | $45°$ | $90°$ | $135°$ |
| --- | --- | --- | --- |
| Đỉnh không dịch (phút cung) | 12,0 | 12,2 | 11,8 |
| Đỉnh dịch (phút cung) | 15,1 | 25,9 | 35,4 |

*Phân tích.*

1. Gọi góc trượt của đỉnh không dịch là $\theta_\mathrm{B}$ và của đỉnh dịch là $\theta_\mathrm{B}'$. Định luật Bragg với cùng khoảng cách và bậc 1 cho
$$
\lambda' = \lambda\,\frac{\sin\theta_\mathrm{B}'}{\sin\theta_\mathrm{B}}.
$$ {#eq:xry-ratio}
Lấy $\lambda = \qty{71.07}{pm}$, vạch K-alpha trung bình của molypđen ở @sec:xry-xrays. Khoảng cách mặt phẳng của canxit bị khử, và sai số của nó cũng vậy.
2. Tìm $\Delta\lambda = \lambda' - \lambda$ và $x = 1 - \cos\theta$ ở từng góc.
3. Khớp $\Delta\lambda = \lambda_\mathrm{C}x$, đường thẳng qua gốc, bằng phương pháp bình phương tối thiểu (math3:P2, Chương 10). Hệ số góc là $\sum x_i\Delta\lambda_i / \sum x_i^2$, và ở đây $\sum x_i^2 = 4$ đúng. Sai số chuẩn của nó là $s/\sqrt{\sum x_i^2}$, với $s^2$ là tổng bình phương phần dư chia cho $N - 1 = 2$.
4. Tìm khối lượng electron từ $m_\mathrm{e} = h/(\lambda_\mathrm{C}c)$.

*Kết quả.* Độ dịch là $\qty{0.546}{pm}$, $\qty{2.409}{pm}$ và $\qty{4.154}{pm}$; @eq:xry-compton cho $\qty{0.711}{pm}$, $\qty{2.426}{pm}$ và $\qty{4.142}{pm}$. Phép khớp cho $\lambda_\mathrm{C} = \qty{2.415}{pm}$, với $s = \qty{0.117}{pm}$ và sai số chuẩn $\qty{0.058}{pm}$, @fig:xry-compton-fit. Riêng sai số đọc thì nhỏ hơn. Hiệu của hai đỉnh có sai số $0{,}3\sqrt{2} = 0{,}42$ phút cung, tức $\qty{0.075}{pm}$ ở góc này, nên hệ số góc có sai số $\qty{0.037}{pm}$. Ta giữ sai số lớn hơn: $\lambda_\mathrm{C} = (2{,}415 \pm 0{,}058)\ \mathrm{pm}$. Giá trị này thấp hơn giá trị CODATA $\qty{2.42631}{pm}$ là $\qty{0.011}{pm}$ [@mohr2025], tức 0,2 sai số chuẩn. Khi đó $m_\mathrm{e} = (9{,}15 \pm 0{,}22) \times 10^{-31}\ \mathrm{kg}$, so với $\qty{9.109e-31}{kg}$. Chính Compton cho $h/(mc) = \qty{2.42}{pm}$ [@compton1923].

*Những điểm cần nghi ngờ.* Phần dư là $\qty{-0.162}{pm}$, $\qty{-0.006}{pm}$ và $\qty{0.031}{pm}$, nên điểm ở $45°$ nằm thấp hẳn dưới đường thẳng. Ở góc này hai đỉnh chồng lên nhau, mỗi đỉnh bị kéo về phía đỉnh kia, nên độ dịch đọc được bị nhỏ đi. Riêng hai điểm còn lại cho $\lambda_\mathrm{C} = \qty{2.427}{pm}$. Thang của hình vẽ cũng có thể lệch điểm không. Độ lệch ấy dời cả hai đỉnh trong một khung đi cùng một góc, nên bị khử trong hiệu của chúng. Nó chỉ tác động qua thừa số $\cot\theta_\mathrm{B}$ dùng để đổi góc thành bước sóng. Độ lệch 2 phút cung làm mọi độ dịch thay đổi khoảng 0,5 phần trăm. Sai số này như nhau ở cả ba góc, nên phép khớp không làm nó nhỏ đi. Với 2 phút cung, nó dời hệ số góc $\qty{0.012}{pm}$, nhỏ hơn nhiều so với độ tản mạn. Bước sóng $\lambda$ cũng là thừa số chung của cả ba độ dịch. Sai số $\qty{0.1}{pm}$ của nó chỉ làm hệ số góc đổi 0,14 phần trăm.
:::

::: figure fig:xry-compton-fit {fig=q1-05-compton-fit width=0.8}
Ba độ dịch từ phổ của Compton (@lab:xry-compton-fit) theo $1 - \cos\theta$, với thanh sai số $\qty{0.075}{pm}$ do đọc hình vẽ [@compton1923]. Đường liền là đường khớp qua gốc, còn đường đứt có hệ số góc $\lambda_\mathrm{C}$ ngày nay.
:::

## Từng sự kiện một

Phổ của Compton là trung bình của hàng triệu va chạm. Một lí thuyết có thể giải thích trung bình ấy mà vẫn phủ nhận rằng từng va chạm bảo toàn năng lượng và động lượng. Năm 1924, Bohr, Kramers và Slater đề xuất lí thuyết như thế để giữ lại sóng ánh sáng. Theo họ, năng lượng và động lượng chỉ bảo toàn trung bình, nên electron giật lùi và tia tán xạ không nhất thiết xuất hiện cùng nhau [@bohr1924].

Bothe và Geiger kiểm tra điều này năm 1925 bằng hai ống đếm điểm đặt cạnh chất tán xạ, một cho electron giật lùi và một cho tia X tán xạ. Xung của cả hai được ghi cạnh nhau trên một băng chạy. Hai ống đếm cùng phát xung thường hơn nhiều so với mức ngẫu nhiên, nên electron và photon bay ra trong cùng một sự kiện [@bothe1925]. Cũng năm đó, Compton và Simon chụp ảnh electron giật lùi trong buồng mây. Nơi photon tán xạ bị hấp thụ, nó giải phóng electron thứ hai, và vết ngắn ấy cho biết hướng của photon. Các góc của electron và photon khớp với va chạm giữa một photon và một electron [@compton1925].

Vậy lí thuyết của Bohr, Kramers và Slater sai, và va chạm của @der:xry-compton đúng với từng sự kiện. Ánh sáng mà Bragg phản xạ như sóng cũng chính là ánh sáng va chạm như hạt.

::: check chk:xry-data
1. Ở $90°$, đỉnh không dịch ở $6°42{,}2'$ và đỉnh dịch ở $6°55{,}9'$. Dùng @eq:xry-ratio với $\lambda = \qty{71.07}{pm}$ để tìm $\lambda'$.
2. Vì sao sai số của khoảng cách mặt phẳng canxit không làm thay đổi các độ dịch trong @lab:xry-compton-fit?
3. Lí thuyết của Bohr, Kramers và Slater dự đoán gì cho các ống đếm của Bothe và Geiger?
:::
