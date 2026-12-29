---
title: Bài tập
source: content/Q2-quantum-mechanics/10-identical-particles/exercises.md
source_hash: "3f72ef2c"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, bài tập mức 2 nối hai hay ba ý. Bài tập mức 3 cần một cách làm do bạn tự nghĩ ra. Lời giải ở cuối chương. Các mật độ trong @fig:idp-ex-planes và các năng lượng trong @fig:idp-ex-added là giá trị tính được. Các điểm trong @fig:idp-ex-dips là số liệu mô phỏng. Các năng lượng trong @fig:idp-ex-exchange và @fig:idp-ex-mystery là giá trị đo được.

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

## Hai loại heli

::: exercise exr:idp-spin-magnets (Spin có đủ mạnh không?) {level=1 kind=estimation}
Hai electron cách nhau $r$ tác dụng lên nhau như hai nam châm nhỏ. Với hai spin song song nằm trên một đường thẳng, năng lượng có cỡ $\mu_0\mu_\mathrm{B}^2/2\pi r^3$, với $\mu_\mathrm{B} = \qty{9.27e-24}{J/T}$ và $\mu_0/4\pi = \qty{1.0e-7}{T.m/A}$. (a) Tính nó cho $r = \qty{0.1}{nm}$, theo electronvôn. (b) So sánh với khoảng cách giữa hai mức 1s2s trong heli. (c) Ở khoảng cách nào thì năng lượng từ lớn được như thế? Bạn có chờ đợi khoảng cách ấy trong heli không?
:::

::: exercise exr:idp-exchange-data (Tương tác trao đổi yếu dần thế nào) {level=2 kind=data}
@fig:idp-ex-exchange cho khoảng cách $2K$ giữa singlet và triplet ở các trạng thái 1s$n$s, 1s$n$p và 1s$n$d của heli [@kramida2026]. Cả hai thang chia đều là logarit. (a) Đọc $2K$ của 1s2s và của 1s4s. Nó giảm theo thừa số nào, và đó là luỹ thừa nào của $n$? (b) Dự đoán $2K$ của 1s5s. (c) Vì sao $2K$ của các trạng thái d nhỏ hơn nhiều như vậy? Hãy nhìn tích phân của $K$. (d) Các điểm của d không theo cùng luỹ thừa ấy. Với chúng, $2K$ giảm chậm hơn khi đi từ $n = 3$ đến $n = 4$. Với các trạng thái d của hiđrô, mật độ ở gần hạt nhân thay đổi như $(n^2 - 1)(n^2 - 4)/n^7$. Điều này có giải thích được hai điểm ấy không?
:::

::: figure fig:idp-ex-exchange {fig=q2-10-ex-exchange width=0.85}
Khoảng cách giữa singlet và triplet trong heli theo số $n$ của electron ngoài. Dùng cho @exr:idp-exchange-data.
:::

::: exercise exr:idp-fixed-functions (Heli với những hàm cứng nhắc) {level=2 kind=computation}
Hãy tính các mức 1s2s của heli với các hàm 1s và 2s của ion He⁺ ($Z = 2$), không thay đổi gì. Với những hàm này, $J = \qty{11.42}{eV}$ và $K = \qty{1.19}{eV}$. (a) Năng lượng của hai electron là bao nhiêu nếu không kể lực đẩy giữa chúng? (b) Cộng thêm $J \pm K$. (c) Trạng thái cơ bản đo được của heli nằm ở $\qty{-79.01}{eV}$. Hai mức của bạn nằm cao hơn nó bao nhiêu? So sánh với 19,82 và $\qty{20.62}{eV}$. (d) Giá trị $K$ của bạn lớn gấp ba lần giá trị đúng. Trong hai hàm, hàm nào sai, và sai theo hướng nào?
:::

::: exercise exr:idp-hydrogen-gas (Hai loại khí hiđrô) {level=3 kind=derivation}
Phân tử H₂ có hai proton, và đó là những fermion có spin $\frac12$. Phân tử quay với mômen động lượng $l$. Hoán đổi hai proton cũng như quay đoạn thẳng nối chúng đi nửa vòng. Việc này cho phần không gian thừa số $(-1)^l$. (a) Những trạng thái spin nào của hai proton đi với $l$ chẵn, và những trạng thái nào đi với $l$ lẻ? (b) Trong khí ấm, mọi trạng thái có xác suất như nhau, và các giá trị $l$ chẵn và lẻ có phần bằng nhau. Tỉ số của hai loại phân tử là bao nhiêu? (c) Bạn làm lạnh khí đến $\qty{20}{K}$, nơi nó hoá lỏng. Bậc từ $l = 0$ lên $l = 1$ tốn $\qty{0.015}{eV}$. Cuối cùng phải còn lại loại nào? (d) Nếu không có gì giúp, sự thay đổi mất nhiều ngày. Vì sao? Điều này có ý nghĩa gì với một bình chứa hiđrô lỏng? (e) Với D₂ thì điều gì thay đổi? Hạt nhân của đơteri có spin 1.
:::

## Nhiều electron

::: exercise exr:idp-configurations (Viết cấu hình) {level=1 kind=computation}
(a) Viết cấu hình của oxi ($Z = 8$), clo (17), asen (33) và bari (56) theo quy tắc lấp đầy. (b) Mỗi nguyên tử này có bao nhiêu electron không có bạn cùng đôi? (c) Một sinh viên viết $[\mathrm{Ar}]\,3\mathrm{d}^6$ cho trạng thái cơ bản của một nguyên tử. Theo số electron, đó phải là nguyên tử nào? Điều gì sai? Nó đúng cho ion nào?
:::

::: exercise exr:idp-read-charge (Ba nguyên tử qua trường của chúng) {level=2 kind=data}
@fig:idp-ex-charge cho điện tích $Z(r)$ mà một electron cảm thấy trong ba nguyên tử trung hoà A, B và C, theo tính toán. (a) Đó là những nguyên tố nào? (b) Ở khoảng cách nào thì mỗi nguyên tử đã che một nửa hạt nhân của nó? (c) Một electron ở $r = \frac12a_0$ trong nguyên tử C. Hãy tìm thế năng của nó theo electronvôn. Dùng $e^2/4\pi\varepsilon_0a_0 = \qty{27.2}{eV}$. (d) Cả ba đường cong đều kết thúc ở 1. Vì sao không phải ở 0, khi các nguyên tử là trung hoà?
:::

::: figure fig:idp-ex-charge {fig=q2-10-ex-charge width=0.9}
Điện tích mà một electron cảm thấy ở khoảng cách $r$ trong ba nguyên tử, theo đơn vị $e$. Dùng cho @exr:idp-read-charge.
:::

::: exercise exr:idp-inner-charge (Hai electron che được bao nhiêu) {level=2 kind=derivation}
Hai electron bên trong của liti ngồi ở trạng thái 1s với hàm $e^{-\zeta r/a_0}$ và $\zeta = 2{,}69$. (a) Dùng @eq:hyd-share để chứng tỏ rằng điện tích nằm trong một mặt cầu bán kính $r$ là
$$ Q(r)/e = 3 - 2\left[1 - e^{-x}\left(1 + x + \tfrac12x^2\right)\right] , \qquad x = \frac{2\zeta r}{a_0} . $$
(b) Tính nó cho $r = 0{,}2$, 0,5 và $1{,}0\,a_0$. (c) Electron thứ ba cảm thấy lực nào ở $r = 0{,}5\,a_0$, so với lực của một điện tích trần $+e$? (d) Trong hiđrô, electron ở 2p nằm gần hơn $a_0$ trong 0,4 trên 100 lần đo. Dùng (b) để giải thích vì sao điện tích hiệu dụng của nó trong liti gần như đúng bằng 1.
:::

## Bảng tuần hoàn

::: exercise exr:idp-noble-gases (Đếm các khí hiếm) {level=1 kind=computation}
(a) Cộng các hàng của @tbl:idp-rows để tìm số hiệu nguyên tử của mọi khí hiếm cho đến radon. (b) Nguyên tố 118 được tạo ra trong phòng thí nghiệm, và nó kết thúc hàng 7. Chứng tỏ rằng quy tắc lấp đầy nói đúng như vậy. (c) Hàng 8 sẽ dài bao nhiêu? Nó sẽ kết thúc ở nguyên tố nào? (d) Nêu hai lí do khiến các nhà hoá học không tin vào dự đoán này.
:::

::: exercise exr:idp-mystery (Mười hàng xóm) {level=2 kind=data}
@fig:idp-ex-mystery cho năng lượng ion hoá của mười nguyên tố đứng liền nhau. Số hiệu nguyên tử của chúng không được cho. (a) Nguyên tố nào là khí hiếm, và nguyên tố nào là kim loại kiềm? (b) Có một nguyên tố bắt đầu một mức p. Đó là nguyên tố nào? Làm sao bạn biết rằng một mức d vừa được lấp ngay trước nó? (c) Dùng @tbl:idp-ionization để gọi tên mọi nguyên tố, từ electron p đầu tiên đến kim loại kiềm. (d) Bạn nói gì về các nguyên tố 1 và 2?
:::

::: figure fig:idp-ex-mystery {fig=q2-10-ex-mystery width=0.9}
Năng lượng ion hoá của mười nguyên tố liên tiếp. Dùng cho @exr:idp-mystery.
:::

::: exercise exr:idp-other-world (Hoá học ở một thế giới khác) {level=2 kind=derivation}
Hãy giữ nguyên thứ tự lấp đầy, nhưng thay đổi electron. Trong thế giới A, nó có spin 0 mà vẫn tuân theo nguyên lí Pauli. Trong thế giới B, nó có spin $\frac32$. (a) Trong mỗi thế giới, s, p và d chứa được bao nhiêu electron? (b) Tìm số hiệu nguyên tử của bốn khí hiếm đầu tiên trong cả hai thế giới. (c) Cacbon có $Z = 6$. Nó sẽ hành xử thế nào trong thế giới A, và thế nào trong thế giới B? (d) Theo những gì bạn biết về spin và dấu, vì sao thế giới A không thể tồn tại?
:::

## Biển electron

::: exercise exr:idp-sea-pressure (Áp suất của biển electron) {level=2 kind=derivation}
(a) Trong @der:idp-sea, số electron có năng lượng dưới $E$ thay đổi như $E^{3/2}$. Chứng tỏ rằng năng lượng trung bình của mọi electron là $\frac35E_\mathrm{F}$. (b) Năng lượng toàn phần $U = \frac35NE_\mathrm{F}$ phụ thuộc vào thể tích $V$. Chứng tỏ rằng $p = -\mathrm{d}U/\mathrm{d}V = \frac25n_\mathrm{e}E_\mathrm{F}$. (c) Một kim loại chống lại sự nén với $B = -V\,\mathrm{d}p/\mathrm{d}V$. Chứng tỏ rằng biển electron cho $B = \frac53p$, và tính nó cho đồng. (d) Giá trị đo được của đồng là $\qty{1.37e11}{Pa}$. Bạn kết luận điều gì?
:::

::: exercise exr:idp-dwarf (Ngôi sao được một cái dấu chống đỡ) {level=3 kind=derivation}
Một sao lùn trắng khối lượng $M$ và bán kính $R$ gồm những hạt nhân mà cứ mỗi electron thì có hai đơn vị khối lượng nguyên tử. Vậy nó có $N = M/2m_\mathrm{u}$ electron, với $m_\mathrm{u} = \qty{1.66e-27}{kg}$. Hãy lấy mật độ như nhau ở mọi nơi. Khi đó năng lượng hấp dẫn là $-\frac35GM^2/R$. (a) Dùng @eq:idp-sea để viết năng lượng của các electron dưới dạng $A/R^2$. (b) Tìm bán kính có năng lượng thấp nhất. Chứng tỏ rằng
$$ R = \left(\frac{9\pi}{4}\right)^{2/3}\frac{\hbar^2}{G\,m_\mathrm{e}\,(2m_\mathrm{u})^{5/3}}\,\frac{1}{M^{1/3}} . $$
(c) Tính nó cho một khối lượng Mặt Trời, $M = \qty{1.99e30}{kg}$. (d) Trong một sao neutron, chính các neutron là biển. Mỗi neutron có khối lượng $\qty{1.67e-27}{kg}$. Hãy sửa công thức, và tính bán kính cho một khối lượng Mặt Trời. (e) Trong công thức ở (b), khối lượng nào thuộc về chuyển động, và khối lượng nào thuộc về trọng lượng? Vì sao một ngôi sao gồm neutron lại nhỏ hơn nhiều như vậy?
:::
