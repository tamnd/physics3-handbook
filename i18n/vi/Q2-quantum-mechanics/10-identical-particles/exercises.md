---
title: Bài tập
source: content/Q2-quantum-mechanics/10-identical-particles/exercises.md
source_hash: "3f72ef2c"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, bài tập mức 2 nối hai hay ba ý. Bài tập mức 3 cần một cách làm do bạn tự nghĩ ra. Lời giải ở cuối chương. Các mật độ trong @fig:idp-ex-planes và các năng lượng trong @fig:idp-ex-added là giá trị tính được. Các điểm trong @fig:idp-ex-dips là số liệu mô phỏng.

## Không có nhãn

::: exercise exr:idp-identical-or-not (Đồng nhất hay không?) {level=1 kind=context}
Với mỗi cặp, hãy cho biết hai hạt có đồng nhất hay không, và nêu lí do. (a) Một proton trong nước biển và một proton trong Mặt Trời. (b) Một electron và một positron. (c) Một nguyên tử cacbon 12 và một nguyên tử cacbon 13. (d) Hai nguyên tử heli 4, một ở trạng thái cơ bản và một ở mức cao hơn. (e) Hai anh em sinh đôi mặc quần áo giống nhau.
:::

::: exercise exr:idp-planes (Đọc các mặt phẳng) {level=2 kind=data}
@fig:idp-ex-planes cho thấy mật độ của hai hạt trong hộp trên mặt phẳng của hai vị trí. Mỗi hạt ở một trong ba trạng thái thấp nhất của hộp, và với các hạt đồng nhất thì spin như nhau hoặc bằng không. (a) Một trong bốn hình không thể là của hai hạt đồng nhất. Đó là hình nào, và bạn nhận ra nhờ đâu? (b) Hình nào là của fermion? (c) Hai hình A và B được dựng từ các trạng thái 1 và 3, và từ các trạng thái 2 và 3. Hình nào từ cặp nào? Hãy dùng phép đối xứng qua điểm giữa của hộp. (d) Hình D ứng với những trạng thái nào? Hai hạt của D có thể là electron được không?
:::

::: figure fig:idp-ex-planes {fig=q2-10-ex-planes width=1}
Bốn cặp hạt trong một cái hộp. Chỗ đậm hơn là chỗ có xác suất lớn hơn, và đường đứt nét là $x_1 = x_2$. Dùng cho @exr:idp-planes.
:::

## Hai họ hạt

::: exercise exr:idp-parts (Đếm các phần) {level=1 kind=computation}
Boson hay fermion? (a) Các nguyên tử $^6\mathrm{Li}$, $^7\mathrm{Li}$ và $^{23}\mathrm{Na}$, với $Z = 3$, 3 và 11. (b) Hạt nhân của đơteri, và hạt nhân của heli 4. (c) Một phân tử gồm hai nguyên tử $^6\mathrm{Li}$. (d) Ion $^4\mathrm{He}^+$. (e) Bạn lấy một electron khỏi một nguyên tử trung hoà. Họ của nó thay đổi thế nào?
:::

::: exercise exr:idp-third (Cả hai trong một phần ba bên trái) {level=2 kind=computation}
Một hạt ở trạng thái 1 của hộp và một hạt ở trạng thái 3. (a) Xác suất để tìm thấy cả hai trong nửa bên trái là bao nhiêu? Hãy chứng tỏ câu trả lời là $\frac14$ với hai boson, với hai fermion có cùng spin, và với hai hạt khác loại. (b) Như vậy có phải ở đây cái dấu không làm khác đi điều gì không? Hãy tính xác suất để tìm thấy cả hai trong một phần ba bên trái, cho cả ba trường hợp. Bạn cần
$$ \frac{2}{L}\int_0^{L/3}\sin\frac{\pi x}{L}\,\sin\frac{3\pi x}{L}\,\mathrm{d}x = 0.2067 . $$
(c) Mật độ tại $x_1 = \frac13L$, $x_2 = \frac13L$ là bao nhiêu trong ba trường hợp?
:::

::: exercise exr:idp-many-states (Nhiều trạng thái) {level=2 kind=derivation}
Hai hạt có chung $M$ trạng thái. (a) Hãy tìm số trạng thái của cặp nếu chúng là hai hạt khác loại, hai boson, và hai fermion. (b) Mọi trạng thái của cặp có xác suất bằng nhau. Xác suất để cả hai hạt ở cùng một trạng thái là bao nhiêu? (c) Hãy chứng tỏ rằng khi $M$ lớn, điều này xảy ra với boson thường xuyên gấp đôi so với hai hạt khác loại. (d) Ba hạt có chung ba trạng thái. Hãy đếm lại các trạng thái cho ba trường hợp.
:::

## Không có hai hạt trong một trạng thái

::: exercise exr:idp-cube (Mười electron trong một hình lập phương) {level=1 kind=computation}
Một hình lập phương có các mức ở 3, 6, 9, 11, 12, 14 và 17 đơn vị $\varepsilon_0 = h^2/8m_\mathrm{e}a^2$ (@eq:agm-cube). Các mức này có lần lượt 1, 3, 3, 3, 1, 6 và 3 trạng thái. Các electron không tác dụng lên nhau. (a) Mười electron ở trong hình lập phương. Hãy tìm năng lượng thấp nhất. (b) So sánh với mười boson. (c) Với bao nhiêu electron thì một mức được lấp đầy hoàn toàn? Hãy cho sáu số đầu tiên. (d) Với những số nào trong đó, electron tiếp theo phải bước lên một bậc lớn nhất?
:::

::: exercise exr:idp-added (Hạt tiếp theo tốn bao nhiêu) {level=2 kind=data}
Bạn đặt từng hạt một vào một cái hộp một chiều, luôn ở năng lượng thấp nhất. @fig:idp-ex-added cho thấy năng lượng của hạt mà bạn thêm vào, với ba loại A, B và C có cùng khối lượng. (a) Loại nào là boson? (b) Spin của A có bao nhiêu hướng, và spin của B có bao nhiêu? Đó là những spin nào? (c) Hãy tìm năng lượng tổng cộng của tám hạt cho mỗi loại. (d) Bây giờ hãy đặt bốn hạt loại A vào hộp. Thêm bốn fermion thuộc một loại khác, có cùng khối lượng và cùng spin. Năng lượng thấp nhất là bao nhiêu? Điều này xảy ra ở đâu trong tự nhiên?
:::

::: figure fig:idp-ex-added {fig=q2-10-ex-added width=0.9}
Năng lượng của hạt cuối cùng, theo đơn vị $E_1$, vẽ theo số hạt $N$ trong hộp. Dùng cho @exr:idp-added.
:::

::: exercise exr:idp-all-in-one (Mọi electron ở 1s) {level=2 kind=derivation}
Giả sử $N$ electron của một nguyên tử đều được phép ngồi ở cùng một trạng thái 1s với hàm $e^{-\zeta r/a_0}$. Số $\zeta$ được chọn tự do. Khi đó một electron có năng lượng $(\zeta^2 - 2Z\zeta)\,E_\mathrm{R}$, và lực đẩy của mỗi cặp cộng thêm $\frac54\zeta E_\mathrm{R}$. (a) Hãy viết ra năng lượng của nguyên tử. Tìm $\zeta$ tốt nhất, và chứng tỏ rằng khi ấy $E = -N\zeta^2E_\mathrm{R}$. (b) Tính năng lượng của nguyên tử trung hoà và của ion, với neon và với natri. Từ đó suy ra những năng lượng ion hoá nào? (c) So sánh với @fig:idp-opening. (d) Làm như vậy với heli. Vì sao ở đây kết quả lại tốt?
:::

::: exercise exr:idp-other-states (Những trạng thái nào được lấp?) {level=3 kind=derivation}
Hai fermion có cùng spin ở các trạng thái $a$ và $b$, và $\psi_-$ là hàm của chúng. (a) Bây giờ hãy thay bằng các trạng thái $u = (a + b)/\sqrt2$ và $v = (a - b)/\sqrt2$. Chứng tỏ rằng chúng trực giao, và dựng hàm phản đối xứng của $u$ và $v$. (b) So sánh nó với $\psi_-$. Điều này có ý nghĩa gì với câu "một electron ở $a$ và electron kia ở $b$"? (c) Một fermion thứ ba muốn vào cùng chúng, ở trạng thái $c = (a + b)/\sqrt2$. Đây là một trạng thái mới, khác $a$ và khác $b$. Chứng tỏ rằng định thức vẫn bằng không. (d) Hãy phát biểu nguyên lí Pauli dưới một dạng bao gồm cả (c).
:::

::: exercise exr:idp-piston (Cái hộp chống lại) {level=2 kind=estimation}
Năm electron ở trong một cái hộp dài $L = \qty{1.00}{nm}$, như trong @ex:idp-five. (a) Năng lượng của cái hộp đã lấp đầy thay đổi theo $1/L^2$. Chứng tỏ rằng lực lên thành hộp là $F = 2E/L$, và tính lực ấy. (b) Làm như vậy với năm boson. (c) Hộp của các electron phải dài bao nhiêu để chúng có năng lượng của các boson trong $\qty{1.00}{nm}$? (d) Một người bạn nói: "Lực dôi ra ấy chứng tỏ các electron đẩy nhau." Bạn trả lời thế nào?
:::

## Cùng nhau hay tránh nhau

::: exercise exr:idp-dips (Hai chất khí chưa biết) {level=2 kind=data}
Hai đám mây nguyên tử lạnh rơi xuống một máy đếm nhìn thấy rõ từng nguyên tử. Với cả hai, thời gian rơi là $\qty{0.40}{s}$ và độ lớn rms là $\qty{5.0}{\micro m}$. @fig:idp-ex-dips cho thấy số cặp theo khoảng cách của chúng, chia cho số cặp do ngẫu nhiên. (a) Đám mây nào gồm các boson? (b) Đọc bề rộng $\ell$ của cả hai đường cong. (c) Tìm hai khối lượng. Phòng thí nghiệm có $^6\mathrm{Li}$, $^7\mathrm{Li}$, $^{39}\mathrm{K}$, $^{40}\mathrm{K}$, $^{85}\mathrm{Rb}$ và $^{87}\mathrm{Rb}$. Có thể là những nguyên tử nào? (d) Một máy đếm khác làm nhoè mọi vị trí đi $\qty{0.3}{mm}$. Hình của nó sẽ trông thế nào?
:::

::: figure fig:idp-ex-dips {fig=q2-10-ex-dips width=0.9}
Số cặp có khoảng cách $d$, chia cho số cặp mà sự ngẫu nhiên cho, với hai đám mây. Dùng cho @exr:idp-dips.
:::

::: exercise exr:idp-sirius (Kích thước của một ngôi sao) {level=3 kind=estimation}
Năm 1956, Robert Hanbury Brown và Richard Twiss đo kích thước của sao Sirius bằng hai cái gương lấy từ những đèn pha rọi trời cũ [@hanburybrown1956]. Sau mỗi gương có một máy đếm ánh sáng. Họ dời hai gương ra xa nhau và theo dõi xem hai máy cùng cho tín hiệu thường xuyên đến mức nào. (a) Lấy hai điểm ở hai mép của ngôi sao. Nhìn từ Trái Đất, góc giữa chúng là $\theta$. Hai photon, mỗi điểm một photon, đến hai gương cách nhau $d$. Chứng tỏ rằng pha của hai cách khác nhau $\delta = 2\pi\theta d/\lambda$. (b) Với $d$ nào thì các photon thôi đến cùng nhau? Sirius có $\theta = \qty{2.9e-8}{rad}$, và ánh sáng có màu xanh lam với $\lambda = \qty{450}{nm}$. (c) Một gương đơn cần có đường kính cỡ này mới cho thấy ngôi sao như một cái đĩa. Vì sao cách làm với hai máy đếm lại dễ hơn? (d) Họ sẽ thấy gì nếu photon là fermion?
:::
