---
title: Lời giải
source: content/Q2-quantum-mechanics/12-variational-and-wkb/solutions.md
source_hash: "5b19ace7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vwk-bound
1. Lời đoán thứ nhất, $-\qty{12.9}{eV}$. Mức thật nằm dưới cả hai, nên giá trị thấp hơn thì gần hơn. Hàm sóng của nó thì chưa chắc đã tốt hơn. Một lời đoán chứa nhiều trạng thái cơ bản hơn vẫn có thể có năng lượng cao hơn, nếu phần sai nhỏ của nó nằm ở cao.
2. $(1 + 0{,}04 \times 4)/1{,}04 = 1{,}115$. Phần sai là $0{,}04/1{,}04 = 0{,}0385$. Giới hạn là $0{,}115/3 = 0{,}0385$. Hai số bằng nhau, vì toàn bộ phần sai nằm ở $E_2$.
3. Không. Định lí nói về giá trị trung bình của nhiều lần đo. Một lần đo cho một trong các mức, và thường đó là $E_1$, nằm dưới trung bình.
:::

::: answer chk:vwk-first-guesses
1. Hằng số không bằng không ở hai vách, còn bên ngoài hộp thì hàm sóng bằng không. Vậy nó có một chỗ nhảy ở mỗi vách, một độ dốc không giới hạn, và một động năng vô hạn. Năng lượng trung bình là vô hạn, không hề nằm dưới $E_1$. Sai lầm là chỉ đưa phần bằng phẳng vào @eq:vwk-kinetic rồi tìm được không.
2. Không. Nó cho năng lượng thấp nhất. Độ chồng phủ lớn nhất thuộc về một giá trị hơi khác.
3. Giá trị chính xác là $\pi^2/2 = 4{,}93$ theo đơn vị $\hbar^2/mL^2$. Ở chính giữa, năng lượng cục bộ là 4, nên ở đó nó quá thấp. Nó bằng 4,93 ở nơi $x(L - x) = 0{,}203L^2$, tức là ở $0{,}28L$ và $0{,}72L$. Gần hai vách hơn nữa thì nó quá cao.
:::

::: answer chk:vwk-helium
1. $\zeta = 3 - \frac{5}{16} = 2{,}6875$, và năng lượng là $-2 \times 7{,}223 \times \qty{13.606}{eV} = -\qty{196.5}{eV}$. Giá trị đo được là $-\qty{198.1}{eV}$.
2. Với $Z = 2$. Lực hút tăng theo $Z^2$, còn lực đẩy chỉ tăng theo $Z$. Vậy khi $Z$ lớn, lực đẩy là một phần nhỏ của năng lượng.
3. Lời đoán cho một giới hạn trên. Năng lượng thật nằm thấp hơn, và nó có thể nằm dưới năng lượng của nguyên tử. Chưa có gì được chứng minh. Một lời đoán tốt hơn có thể phân định.
:::

::: answer chk:vwk-bond
1. $\psi_-$ có một nút ở giữa hai proton, nên ở đó nó dốc hơn và có động năng lớn hơn. Mật độ của nó ở chính giữa bằng không, nên hiếm khi electron có mặt ở nơi nó cảm thấy mạnh cả hai proton.
2. Độ chồng phủ $S$ đứng trong các mẫu số, $1 + S$ và $1 - S$. Nó làm phần lợi nhỏ đi và phần thiệt lớn lên. Nếu không có độ chồng phủ, hai trạng thái sẽ cách điểm giữa những khoảng bằng nhau.
3. Có. Hai electron đi vào $\psi_+$ và một vào $\psi_-$. Còn lại một phần thiệt đối với hai phần lợi, nên vẫn có liên kết. Nó yếu hơn một liên kết có hai electron.
:::

::: answer chk:vwk-wkb
1. Động lượng lớn gấp đôi. Vậy bước sóng dài bằng một nửa, và mật độ cao bằng một nửa.
2. Ở xa các điểm quay lui, bước sóng giữ ở gần $10^{-32}\ \unit{m}$ dọc theo một quãng đường vài xentimét. Vậy ở đó vế trái của @eq:vwk-slow bé tí. Viên bi chuyển động đúng như cơ học cũ nói.
3. Phép suy ra đã bỏ $A''$, và cùng với nó là mọi sự phản xạ. Một thay đổi chậm gửi trả lại từ mỗi nơi một sóng nhỏ, nhưng những sóng này có đủ mọi pha và triệt tiêu lẫn nhau.
:::

::: answer chk:vwk-levels
1. Sóng được phép rỉ qua điểm quay lui một chút. Vậy nó có thêm chỗ, bằng một phần tám bước sóng. Sóng có thể dài hơn, và sóng dài hơn nghĩa là động lượng nhỏ hơn và năng lượng thấp hơn.
2. $(5 - \frac14)\pi = 4{,}75\pi$.
3. Khoảng cách nhỏ dần, vì nó là $h$ chia cho chu kì. Các con số của máy tính cũng cho thấy như vậy: 0,444, 0,306 và $\qty{0.283}{eV}$.
:::

::: answer chk:vwk-neutrons
1. Độ cao đi theo $g^{-1/3}$, nên nó tăng lên $6^{1/3} = 1{,}8$ lần.
2. Một trong hai bức tường của nó là tường cứng: tấm gương. Tường cứng không bớt gì của pha, còn tường mềm bớt $\frac14\pi$.
3. Tần số của bước nhảy phải nằm giữa hai nhịp nảy, 226 và $\qty{300}{Hz}$. Đúng như thế. Số ở giữa là $\qty{263}{Hz}$, cao hơn giá trị chính xác 4 phần trăm.
:::

::: answer chk:vwk-tunnel
1. Cả hai mép đều sắc, nên thừa số là $16\,\varepsilon(1 - \varepsilon)$. Nó bằng 4 khi $\varepsilon = \frac12$ và 1,44 khi $\varepsilon = \frac{1}{10}$.
2. Với một sườn dốc, phần quả đồi nằm trên năng lượng ít hơn, nên $G$ nhỏ hơn. Số mũ có sức nặng hơn một thừa số không bao giờ vượt quá 2.
3. Một viên bi sẽ lên tới đỉnh rồi dừng lại ở đó. Electron thì lọt qua trong một nửa số trường hợp, và trong nửa còn lại nó bị phản xạ.
:::

::: answer chk:vwk-lab
1. Nó làm mọi tốc độ đếm lớn thêm một chút. Tính theo phần trăm, những tốc độ nhỏ ở gần chỗ bắt đầu tăng nhiều nhất, nên đường thẳng bắt đầu lệch sang trái. Với các số của bảng, $X$ giảm từ 13,0 xuống $\qty{12.8}{\micro m}$.
2. Chỉ khi mọi độ cao đều bị đọc lớn hơn cùng một lượng $\qty{13}{\micro m}$. Khi đó khe đóng kín ở $h = \qty{13}{\micro m}$. Nhưng ánh sáng vẫn lọt qua khe ở độ cao này, và nhóm nghiên cứu chỉnh độ cao chính xác đến khoảng một micrômét.
3. Các mức vẫn ở nguyên chỗ. Nhưng neutron ở trong khe lâu gấp đôi. Vậy một cái đuôi mỏng hơn ở tấm nhám cũng đủ làm mất chúng, và tốc độ đếm bắt đầu tăng ở một độ cao lớn hơn.
:::

## Bài tập

::: answer exr:vwk-trapezoid
(a) Lời đoán với $w = 0{,}10$. (c) $w = \frac38$; 8,1 phần trăm. (d) $w = \frac14$.
:::

::: solution exr:vwk-trapezoid
(a) Lời đoán với $w = 0{,}10$. Nó có hai bên dốc nhất, và độ dốc được tính theo bình phương. Hai bên tuy hẹp nhưng không bù lại được điều đó.

(b) Cho mái có độ cao 1. Độ dốc là $1/wL$ trên hai đoạn có độ rộng $wL$, nên tích phân của bình phương độ dốc là $2/wL$. Tích phân của $\phi^2$ là $L(1 - 2w)$ cho mái và $\frac13wL$ cho mỗi bên. Cộng lại được $L(1 - \frac43w)$. Tích phân thứ nhất chia cho tích phân thứ hai cho công thức.

(c) Năng lượng thấp nhất ở nơi $w(1 - \frac43w)$ lớn nhất. Đây là một parabol có hai điểm không ở $w = 0$ và $w = \frac34$. Đỉnh của nó nằm chính giữa, ở $w = \frac38$, và có giá trị $\frac{3}{16}$. Vậy $\langle E\rangle = \frac{32}{3}\,\hbar^2/2mL^2$. Với mức thật là $\pi^2$, tỉ số là $10{,}67/9{,}87 = 1{,}081$, tức là cao hơn 8,1 phần trăm.

(d) Parabol có cùng giá trị ở hai chỗ cách đều đỉnh. $\frac12$ nằm trên $\frac38$ một khoảng $\frac18$. Chỗ kia là $\frac14$. Trong hình, đó là lời đoán thứ hai và thứ ba.
:::

::: answer exr:vwk-spring
(b) $\langle E\rangle = \hbar^2\kappa^2/2m + m\omega^2/(4\kappa^2)$. (c) $\kappa^2 = m\omega/(\sqrt2\,\hbar)$; $0{,}707\,\hbar\omega$, cao hơn 41 phần trăm. (e) $\frac12\hbar\omega$.
:::

::: solution exr:vwk-spring
(a) Độ dốc của $\phi$ là $\mp\kappa\phi$. Vậy $(\phi')^2 = \kappa^2\phi^2$ ở mọi nơi, và @eq:vwk-kinetic cho $\hbar^2\kappa^2/2m$. Dạng này tính đúng cả phần của đỉnh nhọn.

(b) Ở bên phải, bạn cần $\int_0^\infty x^2e^{-2\kappa x}\,\mathrm{d}x = 2/(2\kappa)^3$ và $\int_0^\infty e^{-2\kappa x}\,\mathrm{d}x = 1/(2\kappa)$. Tỉ số của chúng là $2/(2\kappa)^2 = 1/(2\kappa^2)$. Bên trái cũng cho như thế. Vậy thế năng là $m\omega^2/(4\kappa^2)$, và
$$ \langle E\rangle = \frac{\hbar^2\kappa^2}{2m} + \frac{m\omega^2}{4\kappa^2} . $$

(c) Số hạng thứ nhất tăng theo $\kappa^2$, còn số hạng thứ hai giảm. Tổng thấp nhất ở nơi hai số hạng bằng nhau: $\kappa^4 = m^2\omega^2/(2\hbar^2)$. Khi đó mỗi số hạng là $\hbar\omega/(2\sqrt2)$, và tổng là $\hbar\omega/\sqrt2 = 0{,}707\,\hbar\omega$. Nó cao hơn $\frac12\hbar\omega$ 41 phần trăm.

(d) Ở chính giữa và ở xa bên ngoài. Trạng thái thật tròn trịa ở $x = 0$, còn cái lều có một đỉnh nhọn. Ở xa, trạng thái thật giảm như $e^{-x^2/2x_0^2}$, nhanh hơn cái lều rất nhiều. Ở đó lò xo đòi nhiều năng lượng.

(e) $\frac12\hbar\omega$. Trạng thái cơ bản thật là một thành viên của họ này. Thành viên tốt nhất không thể hơn được trạng thái thật, và chính trạng thái thật có mặt ở đó.
:::

::: answer exr:vwk-odd
(b) $42\,\hbar^2/2mL^2$, cao hơn $E_2$ 6,4 phần trăm. (c) Mức thứ nhất.
:::

::: solution exr:vwk-odd
(a) Lời đoán đổi dấu ở chính giữa hộp. Trạng thái cơ bản đối xứng qua điểm giữa. Vậy lời đoán không chứa chút nào của $\psi_1$, và năng lượng trung bình của nó là trung bình của $E_2$ và các mức cao hơn.

(b) Lấy $L = 1$. Khi đó $\phi = x - 3x^2 + 2x^3$ và $\phi' = 1 - 6x + 6x^2$. Các tích phân là
$$ \int_0^1\phi^2\,\mathrm{d}x = \frac{1}{210} , \qquad \int_0^1(\phi')^2\,\mathrm{d}x = \frac15 . $$
Vậy $\langle E\rangle = 42\,\hbar^2/2mL^2$. Theo cùng đơn vị, giá trị thật là $E_2 = 4\pi^2 = 39{,}48$. Lời đoán cao hơn 6,4 phần trăm.

(c) Mức thứ nhất. Hàm $x^2(L - x)$ không có đối xứng nào, nên nó chứa một phần $\psi_1$. Năng lượng của nó là $14\,\hbar^2/2mL^2$, tức là $1{,}42\,E_1$, đã nằm dưới $E_2$. Khi có thêm số tự do, nó chìm dần về $E_1$. Một lời đoán cho một mức cao hơn phải có điều gì đó giữ nó tránh xa các mức thấp hơn.
:::

::: answer exr:vwk-share
(a) 0,20. (b) Khoảng $+\qty{34}{eV}$. (c) Nó được tạo từ các trạng thái của một electron tự do.
:::

::: solution exr:vwk-share
(a) $(13{,}61 - 11{,}55)/(13{,}61 - 3{,}40) = 2{,}06/10{,}21 = 0{,}20$.

(b) Phần sai là 0,043. Năng lượng trung bình gồm hai phần:
$$ -11.55 = 0.957 \times (-13.61) + 0.043\,E_\chi . $$
Vậy $E_\chi = (-11{,}55 + 13{,}02)/0{,}043 \approx \qty{34}{eV}$. Phần sai chỉ bằng một phần năm giới hạn ở câu (a), vì $E_\chi$ nằm cao hơn mức thứ hai rất nhiều.

(c) Mọi trạng thái liên kết đều có năng lượng âm. Vậy phần sai gồm chủ yếu các trạng thái mà trong đó electron tự do. Điều này hợp với khuyết điểm của lời đoán. Một hàm Gauss không có đỉnh nhọn ở proton, và để sửa một thứ nhọn như thế, bạn cần các sóng ngắn có nhiều năng lượng.
:::

::: answer exr:vwk-ions
(a) $-\qty{1608.1}{eV}$; 1,9 phần trăm với heli và 0,16 phần trăm với O⁶⁺. (c) Sự tăng của động năng ở tốc độ cao: thuyết tương đối.
:::

::: solution exr:vwk-ions
(a) Với $Z = 8$, điện tích tốt nhất là $8 - \frac{5}{16} = 7{,}6875$. Năng lượng là $-2 \times 7{,}6875^2 \times \qty{13.606}{eV} = -\qty{1608.1}{eV}$. Sai số là $\qty{2.6}{eV}$, tức là 0,16 phần trăm. Với heli, sai số là $\qty{1.5}{eV}$ trên 79,0, tức là 1,9 phần trăm.

(b) Lực đẩy đi theo $1/r$, và các độ dài đi theo $1/Z$. Vậy lực đẩy tăng như $Z$. Khoảng cách giữa các mức tăng như $Z^2$. Công thức tính lực đẩy tốt ở bậc một, và sai số của nó thuộc bậc hai: bình phương của lực đẩy chia cho một khoảng cách. Đó là $Z^2/Z^2$, một hằng số.

(c) Trong oxi, tốc độ bằng 6 phần trăm tốc độ ánh sáng. Các số hạng nhỏ của @sec:ptb-fine kéo mức xuống, và chúng tăng như $Z^4$. Công thức không chứa chúng, nên nó càng ngày càng quá cao. Ở $Z = 8$, chuyện này đã gây ra khoảng $\qty{1}{eV}$.
:::

::: answer exr:vwk-sun
(a) $\qty{1644}{nm}$. (b) $\qty{1.50}{eV}$. (c) Khoảng $\qty{3400}{nm}$; không.
:::

::: solution exr:vwk-sun
(a) $\qty{1239.8}{eV.nm}/\qty{0.754}{eV} = \qty{1644}{nm}$, trong vùng hồng ngoại.

(b) Photon có $1239{,}8/550 = \qty{2.25}{eV}$. Electron giữ lại $2{,}25 - 0{,}75 = \qty{1.50}{eV}$.

(c) $1239{,}8/0{,}36 \approx \qty{3400}{nm}$. Cả hai giới hạn đều nằm xa hơn ánh sáng đỏ, vốn kết thúc ở gần $\qty{750}{nm}$. Vậy câu trả lời cho ánh sáng nhìn thấy là đúng: mọi ánh sáng nhìn thấy đều giải phóng được electron. Đó là điều xảy ra ở gần bề mặt Mặt Trời. Một số ít ion H⁻ ở đó nuốt ánh sáng đến từ bên dưới, và ánh sáng mà ta thấy lên đường từ phía trên chúng.
:::

::: answer exr:vwk-count
(a) $\mathrm{H_2^+}$: 1 và 0. $\mathrm{H_2}$: 2 và 0. $\mathrm{He_2^+}$: 2 và 1. (b) Có: 1, 2 và 1. (d) Một liên kết yếu, giống $\mathrm{He_2^+}$.
:::

::: solution exr:vwk-count
(a) $\mathrm{H_2^+}$ có một electron, ở trong $\psi_+$. $\mathrm{H_2}$ có hai, cả hai ở trong $\psi_+$. $\mathrm{He_2^+}$ có ba. Hai electron lấp đầy $\psi_+$, và electron thứ ba phải vào $\psi_-$.

(b) Các hiệu là 1, 2 và 1. Hiệu lớn nhất thuộc về liên kết bền nhất và ngắn nhất. Hai phân tử có hiệu bằng 1 dài gần như nhau và bền gần như nhau.

(c) Hai electron của $\mathrm{H_2}$ đẩy nhau, và điều này lấy lại một phần của phần lợi. Hai proton cũng gần nhau hơn, nên chúng đẩy nhau mạnh hơn.

(d) Lại là ba electron: hai trong $\psi_+$ và một trong $\psi_-$. Vậy bạn chờ đợi một liên kết giống của $\mathrm{He_2^+}$, yếu hơn của $\mathrm{H_2}$. Cách đếm này không hỏi xem electron thứ ba có ở lại không. Thực ra ion này sớm mất nó, vì $\mathrm{H_2}$ cùng với một electron tự do có năng lượng thấp hơn.
:::

::: hint exr:vwk-stretch
Ở câu (a), hãy dùng các độ dốc của @eq:vwk-kinetic. Rồi hỏi xem điều gì xảy ra với một độ dốc và với $1/r$ khi mọi độ dài được chia cho $s$. Ở câu (b), bạn có một parabol theo $s$.
:::

::: answer exr:vwk-stretch
(b) $s = -U/2T$ và $E = -U^2/4T$. (d) $s = 0{,}844$, nên $\zeta = 1{,}69$ và $E = -\qty{77.5}{eV}$. (e) $s = 1{,}24$, $E = -\qty{15.96}{eV}$, và khoảng cách co lại còn $2{,}01a_0$.
:::

::: solution exr:vwk-stretch
(a) Nếu mọi độ dài được chia cho $s$, mọi độ dốc trở nên dốc gấp $s$ lần. Động năng chứa bình phương của các độ dốc, nên nó thành $s^2T$. Mọi số hạng điện đi theo 1 chia cho một khoảng cách. Vậy chúng thành $sU$.

(b) $E(s) = s^2T + sU$ là một parabol theo $s$, và $U$ âm. Điểm thấp nhất nằm ở $s = -U/2T$. Ở đó
$$ E = \frac{U^2}{4T} - \frac{U^2}{2T} = -\frac{U^2}{4T} . $$

(c) Động năng mới là $s^2T = U^2/4T$, và năng lượng điện mới là $sU = -U^2/2T$. Số thứ hai bằng $-2$ lần số thứ nhất. Ta không dùng gì về dạng của lời đoán. Vậy một lời đoán kém cũng có tính chất này, nếu nó có độ lớn tốt nhất. Quy tắc này không chứng minh rằng một lời đoán là tốt.

(d) $s = 183{,}7/217{,}6 = 0{,}844$. Đám mây phải nở ra. Điện tích $\zeta = 2$ thành $2 \times 0{,}844 = 1{,}69$, và năng lượng là $-183{,}7^2/(4 \times 108{,}8) = -\qty{77.5}{eV}$. Cả hai là các con số của @sec:vwk-helium.

(e) $s = 25{,}78/20{,}82 = 1{,}24$, và năng lượng là $-25{,}78^2/(4 \times 10{,}41) = -\qty{15.96}{eV}$. Mọi độ dài co lại, và khoảng cách giữa hai proton là một trong số đó. Nó thành $2{,}49a_0/1{,}238 = 2{,}01a_0$. Kết quả này gần như là hàng cuối của bảng, mà chỉ cần một dòng tính toán.
:::

::: answer exr:vwk-read-wave
(a) Nhanh ở bên trái. (b) 0,43 và $\qty{0.87}{nm}$; 8 và $\qty{2}{eV}$; thế năng là 2 và $\qty{8}{eV}$. (c) 1,41. (d) Nhiều nhất khoảng 0,05; hầu như không có electron nào.
:::

::: solution exr:vwk-read-wave
(a) Ở bên trái, electron nhanh. Ở đó các sóng ngắn, và chúng thấp. Ở bên phải, chúng dài và cao.

(b) Ở bên trái, năm sóng chiếm khoảng $\qty{2.17}{nm}$, nên $\lambda = \qty{0.43}{nm}$. Ở bên phải, hai sóng chiếm khoảng $\qty{1.73}{nm}$, nên $\lambda = \qty{0.87}{nm}$. Động năng là $0{,}0381 \times (2\pi/\lambda)^2$. Nó bằng $\qty{8}{eV}$ ở bên trái và $\qty{2}{eV}$ ở bên phải. Với $E = \qty{10}{eV}$, thế năng là 2 và $\qty{8}{eV}$.

(c) Độ cao đi theo $1/\sqrt{p}$, tức là theo $\sqrt{\lambda}$. Thừa số là $\sqrt{0{,}87/0{,}43} = 1{,}41$. Trong hình, các ngọn sóng cao lên từ khoảng 1,0 đến 1,4.

(d) Ở khoảng giữa, bước sóng tăng từ khoảng 0,46 lên $\qty{0.71}{nm}$ khi $x$ tăng thêm $\qty{1}{nm}$. Vậy vế trái của @eq:vwk-slow là $0{,}25/2\pi \approx 0{,}04$. Ở chỗ dốc nhất, nó lớn hơn một chút. Nó nhỏ hơn 1 rất nhiều, nên hầu như không electron nào quay lại.
:::

::: answer exr:vwk-ladders
(b) A: $k = 4$. B: $k = 1$. C: $k = 2$. (d) $(n - \frac12)^2$, một cái hộp. (e) Số mũ $-2$ thì đúng, độ dời $\frac12$ thì không.
:::

::: solution exr:vwk-ladders
(a) Điểm quay lui nằm ở $a = (E/c)^{1/k}$. Đo $x$ bằng đơn vị $a$. Khi đó tích phân của $\sqrt{2m(E - c|x|^k)}$ là $\sqrt{2mE}\cdot a$ nhân với một con số cố định. Nó đi theo $E^{1/2 + 1/k}$, và nó phải tăng như $n - \frac12$. Số mũ của năng lượng là $(k + 2)/2k$, nên $E_n$ đi theo luỹ thừa $2k/(k + 2)$.

(b) Các số mũ là $\frac23$, 1 và $\frac43$ với $k = 1$, 2 và 4. Với $k = 2$, các bậc bằng nhau: thang C. Với $k = 4$, chúng lớn dần: thang A. Với $k = 1$, chúng nhỏ dần: thang B.

(c) Từ mức 3 đến mức 5, dấu ngoặc tăng lên $4{,}5/2{,}5 = 1{,}8$ lần.

| Thang | $E_5/E_3$ trong hình | Quy tắc |
| --- | --- | --- |
| A | $8.13/3.73 = 2.18$ | $1.8^{4/3} = 2.19$ |
| B | $9.64/6.50 = 1.48$ | $1.8^{2/3} = 1.48$ |
| C | $9.0/5.0 = 1.80$ | $1.80$ |

(d) Số mũ tiến tới 2. Khi $k$ rất lớn, thung lũng bằng phẳng ở bên trong và dựng lên như một bức tường: một cái hộp. Các mức thật của cái hộp đi theo $n^2$. Quy tắc cho $(n - \frac12)^2$, vì nó coi các bức tường là tường mềm. Một bức tường dựng lên trong một phần nhỏ của bước sóng là tường cứng, và mỗi bức trong hai bức trả lại $\frac14$.

(e) Số mũ là $-2/1 = -2$. Vậy các năng lượng đi theo 1 chia cho một bình phương, như ở hiđrô. Nhưng các mức thật đi theo $1/n^2$ chứ không theo $1/(n - \frac12)^2$. Ở hạt nhân, thế năng không có một điểm quay lui trơn tru, nên quy tắc cho tường mềm không hợp ở đó. Với $n$ lớn, sự khác nhau này không đáng kể.
:::

::: hint exr:vwk-average
Hãy xem $p = \sqrt{2m(E - U - H')}$ thay đổi thế nào khi $E$ và $H'$ đều thay đổi một chút. Rồi dùng $\mathrm{d}t = \mathrm{d}x/v$. Ở câu (c), năng lượng của lò xo quyết định khoảng cách lớn nhất, $A^2 = 2E/m\omega^2$, và $x_0^2 = \hbar/m\omega$.
:::

::: answer exr:vwk-average
(d) Quy tắc cho 0,375, 9,375 và $165{,}375\,b\hbar\omega$. Bậc một cho 0,75, 9,75 và $165{,}75\,b\hbar\omega$.
:::

::: solution exr:vwk-average
(a) Nếu $E$ tăng thêm $\Delta E$ và thế năng tăng thêm $H'$, thì $p^2/2m$ tăng thêm $\Delta E - H'$. Vậy $p$ tăng thêm $(\Delta E - H')\,m/p = (\Delta E - H')/v$. Tích phân trên trọn một chu kì không được thay đổi:
$$ 0 = \oint\frac{\Delta E - H'}{v}\,\mathrm{d}x = \oint(\Delta E - H')\,\mathrm{d}t . $$
Các điểm quay lui cũng dời đi một chút, nhưng ở đó $p$ bằng không, nên điều này không thêm gì. Phần thứ nhất của tích phân là $\Delta E\cdot T$, và ta được công thức.

(b) Bậc một lấy trung bình của $H'$ theo mật độ $|\psi|^2$. Sóng WKB có một mật độ đi theo $1/p$, nếu bạn lấy trung bình qua các bướu của nó. Thời gian một hạt ở trong đoạn $\mathrm{d}x$ cũng đi theo $1/v$. Vậy hai trung bình này là một.

(c) Hạt chuyển động theo $x = A\cos\omega t$. Trung bình của $x^4$ trong một chu kì là $\frac38A^4$. Với $E = \hbar\omega(n + \frac12)$, gợi ý cho $A^2/x_0^2 = 2(n + \frac12)$. Vậy
$$ \Delta E = b\,\hbar\omega \times \tfrac38 \times 4\left(n + \tfrac12\right)^2 = \tfrac32\,b\,\hbar\omega\left(n + \tfrac12\right)^2 . $$

(d) Theo đơn vị $b\hbar\omega$:

| $n$ | WKB | Bậc một |
| --- | --- | --- |
| 0 | 0.375 | 0.75 |
| 2 | 9.375 | 9.75 |
| 10 | 165.375 | 165.75 |

Hiệu số là $\frac38$ với mọi $n$. Với trạng thái cơ bản, nó bằng một nửa toàn bộ độ dịch. Với $n = 10$, nó là 0,2 phần trăm.
:::

::: answer exr:vwk-moon
(a) $\qty{24.8}{\micro m}$. (b) $\qty{0.42}{peV}$. (c) Với cái khe thì trên Mặt Trăng dễ hơn, với năng lượng thì khó hơn.
:::

::: solution exr:vwk-moon
(a) Trong @eq:vwk-heights, độ cao đi theo $g^{-1/3}$. Vậy nó tăng lên $(9{,}81/1{,}62)^{1/3} = 1{,}82$ lần, từ 13,6 lên $\qty{24.8}{\micro m}$.

(b) $E = mgh$. Trên Trái Đất, $mg$ là $\qty{0.1025}{peV}$ cho mỗi micrômét. Trên Mặt Trăng, nó là $0{,}1025 \times 1{,}62/9{,}81 = \qty{0.0169}{peV}$. Nhân với $\qty{24.8}{\micro m}$, ta được $\qty{0.42}{peV}$.

(c) Khe được phép cao gần gấp đôi, nên một hạt bụi hay một sai số một micrômét ít gây hại hơn. Các bậc giữa các mức đi theo $g^{2/3}$, nên trên Trái Đất chúng lớn gấp $1{,}82^2 = 3{,}3$ lần. Trên Mặt Trăng, neutron phải ở trên gương lâu gấp 3,3 lần để có cùng độ nhoè tương đối. Với $\qty{20}{ms}$, độ nhoè là vài phần trăm peV, và như thế vẫn nhỏ. Vậy trên Mặt Trăng sẽ dễ thấy các mức hơn, nếu bạn mang được lò phản ứng lên đó.
:::

::: answer exr:vwk-room
(a) 2. (b) Khoảng 470. (c) Khoảng $1{,}5 \times 10^7$. (d) $\qty{45}{nm}$.
:::

::: solution exr:vwk-room
(a) Giải ra số thứ tự: $n = (h/\qty{16.5}{\micro m})^{3/2} + \frac14$. Với $\qty{30}{\micro m}$, đó là $2{,}45 + 0{,}25 = 2{,}7$. Vậy có hai trạng thái nằm bên dưới.

(b) $(1000/16{,}5)^{3/2} = 472$.

(c) $(10^6/16{,}5)^{3/2} = 1{,}5 \times 10^7$.

(d) Độ cao đi theo $n^{2/3}$, nên khi $n$ tăng thêm 1, nó thay đổi $\frac23h/n$. Đó là $\frac23 \times \qty{1}{m}/(1{,}5 \times 10^7) = \qty{45}{nm}$, ngắn hơn một bước sóng ánh sáng. Không ai thả một neutron chính xác đến thế. Bạn luôn có một hỗn hợp của hàng nghìn mức, và một hỗn hợp như thế chuyển động như một quả bóng.
:::

::: answer exr:vwk-weigh
(b) $9{,}86 \pm 0{,}04$ và $9{,}87 \pm \qty{0.04}{m/s^2}$. (c) 9,80 và $\qty{9.81}{m/s^2}$. (d) Không.
:::

::: solution exr:vwk-weigh
(a) Theo @eq:vwk-heights, các độ cao đi theo $g^{-1/3}$. Các năng lượng $mgh$ đi theo $g \cdot g^{-1/3} = g^{2/3}$, và các tần số cũng vậy. Các độ cao chính xác có cùng dạng, chỉ khác những con số đứng trước.

(b) Vậy $g$ đi theo luỹ thừa $\frac32$ của một âm:
$$ g = 9.805 \times \left(\frac{464.8}{462.9}\right)^{3/2} = \qty{9.865}{m/s^2} , \qquad g = 9.805 \times \left(\frac{649.8}{647.1}\right)^{3/2} = \qty{9.866}{m/s^2} . $$
Sai số phần trăm bằng $\frac32$ lần sai số phần trăm của âm: $\frac32 \times 1{,}3/464{,}8 = 0{,}42$ phần trăm, và âm thứ hai cũng thế. Đó là $\qty{0.04}{m/s^2}$.

(c) $9{,}805 \times (464{,}8/465{,}0)^{3/2} = 9{,}80$ và $9{,}805 \times (649{,}8/649{,}4)^{3/2} = \qty{9.81}{m/s^2}$.

(d) Không. Quy tắc làm các âm cao hơn 0,4 phần trăm. Các âm đo được cũng cao hơn 0,4 phần trăm, do ngẫu nhiên hoặc do điều gì đó trong thí nghiệm. Hai sai số ấy bù nhau nhờ may mắn. Ta biết sai số của quy tắc lớn bao nhiêu, nên ta phải dùng các mức chính xác. Khi đó kết quả nằm trên $g$ thật 1,5 lần sai số của nó, và chuyện này thỉnh thoảng vẫn xảy ra.
:::

::: answer exr:vwk-which-state
(a) $n = 5$. (b) $\qty{46.6}{\micro m}$. (c) $\qty{3.0}{cm/s}$ và $\qty{13}{\micro m}$; một nửa của nó thì khớp. (d) Ở đó neutron chậm hơn.
:::

::: solution exr:vwk-which-state
(a) Mật độ có 5 bướu, nên $n = 5$.

(b) $\qty{16.5}{\micro m} \times 4{,}75^{2/3} = \qty{46.6}{\micro m}$. Chỗ này nằm ở sườn ngoài của bướu cuối cùng.

(c) Một quả bóng rơi từ $h_5$ có $v = \sqrt{2gh_5}$ ở gương. Với $h_5 = \qty{4.66e-5}{m}$, đó là $\qty{0.0302}{m/s}$. Bước sóng là $h/mv = 6{,}63 \times 10^{-34}/(1{,}675 \times 10^{-27} \times 0{,}0302) = \qty{13.1}{\micro m}$. Các điểm không phải cách nhau nửa bước sóng, $\qty{6.5}{\micro m}$. Trong hình, những điểm đầu tiên nằm ở 0, 6,8 và $\qty{14.2}{\micro m}$. Các khoảng cách hơi lớn hơn, vì neutron chậm dần khi đi lên.

(d) Càng lên cao, neutron càng chậm. Vậy bước sóng của nó dài hơn, và các bướu rộng hơn. Nó cũng ở đó lâu hơn, nên các bướu cao hơn.
:::

::: answer exr:vwk-hills
(b) 11,6, 7,7 và 7,7. (c) 3,6, 1,9 và 1; $T = 3{,}3 \times 10^{-5}$, $8{,}3 \times 10^{-4}$ và $4{,}4 \times 10^{-4}$. (d) Với C.
:::

::: solution exr:vwk-hills
(a) A cho ít electron lọt qua nhất, vì nó cao hơn năng lượng của chúng $\qty{2}{eV}$ trên cả độ rộng. B và C có cùng độ rộng và cùng giá trị lớn nhất, và ở cả hai, $\kappa$ giảm về không dọc theo các sườn dốc. Vậy chúng có số mũ bằng nhau. B có một mép sắc, và điều này cho nó một thừa số đứng trước lớn hơn. Thứ tự là B, C, A.

(b) Ở điểm cao nhất, $U - E = \qty{2.0}{eV}$, nên $\kappa_0 = 5{,}123 \times \sqrt2 = \qty{7.245}{nm^{-1}}$. Với A, ta có $G = 2 \times 7{,}245 \times 0{,}80 = 11{,}6$. Với B và C, nó bằng $\frac23$ số này, tức 7,7.

(c) Một mép sắc có $\varepsilon = \frac13$, nên $s = 4\sqrt{\frac13 \times \frac23} = 1{,}89$. Một sườn dốc có $s = 1$.

| Quả đồi | Thừa số đứng trước | $e^{-G}$ | $T$ |
| --- | --- | --- | --- |
| A | $1.89^2 = 3.56$ | $9.2 \times 10^{-6}$ | $3.3 \times 10^{-5}$ |
| B | 1.89 | $4.4 \times 10^{-4}$ | $8.3 \times 10^{-4}$ |
| C | 1 | $4.4 \times 10^{-4}$ | $4.4 \times 10^{-4}$ |

(d) Với C, ở đó quy tắc cho kết quả thấp hơn 21 phần trăm. Với B, nó cao hơn 6 phần trăm, còn với A thì nó đúng. Quy tắc cho mép mềm cần một sườn dốc dài so với độ dài $\ell$ của @eq:vwk-soft-length. Với C, độ dài này là $\ell = (0{,}0381/5)^{1/3} = \qty{0.20}{nm}$, mà mỗi sườn chỉ dài $\qty{0.40}{nm}$ ở phía trên năng lượng. Cái đỉnh nhọn cũng không hợp với quy tắc. Sườn của B chỉ dốc bằng một nửa và dài gấp đôi.
:::

::: answer exr:vwk-tip
(a) Sắc và mềm; $s = 1{,}95$. (b) $1{,}6 \times 10^{-7}$ và $4{,}2 \times 10^{-6}$. (c) 4 phần trăm. (d) Với dòng điện, đó là một thừa số bằng 2. Với điện trường, nó chẳng đáng là bao.
:::

::: solution exr:vwk-tip
(a) Bề mặt là một mép sắc. Độ cao của nó tính từ đáy của kim loại là $7{,}0 + 4{,}5 = \qty{11.5}{eV}$, nên $\varepsilon = 7{,}0/11{,}5 = 0{,}609$ và $s = 4\sqrt{0{,}609 \times 0{,}391} = 1{,}95$. Ở đầu xa, thế năng hạ xuống đều, nên đó là một mép mềm với $s = 1$.

(b) Ở $\qty{4.0}{V/nm}$, rào thế rộng $4{,}5/4{,}0 = \qty{1.125}{nm}$. Số mũ là
$$ G = \tfrac43 \times 5.123 \times \sqrt{4.5} \times 1.125 = 16.3 . $$
Vậy $T = 1{,}95 \times 8{,}3 \times 10^{-8} = 1{,}6 \times 10^{-7}$. Ở $\qty{5.0}{V/nm}$, số mũ là 13,0, và $T = 1{,}95 \times 2{,}2 \times 10^{-6} = 4{,}2 \times 10^{-6}$.

(c) Người ấy giải thích thừa số 1,95 bằng một số mũ nhỏ hơn, bớt đi $\ln 1{,}95 = 0{,}67$. Đó là 4 phần trăm của 16,3. Số mũ đi theo 1 chia cho điện trường, nên điện trường tìm được lớn hơn 4 phần trăm.

(d) Điều đó tuỳ vào câu hỏi. Nếu muốn biết dòng điện từ điện trường, bạn cần thừa số này. Nếu muốn biết điện trường từ dòng điện, số mũ làm hết công việc.
:::

::: answer exr:vwk-nuclei
(a) Tốt lên với thori, urani và radi, xấu đi với hai loại poloni. (b) 24 bậc luỹ thừa của mười; $s$ chênh nhau 1,3 lần.
:::

::: solution exr:vwk-nuclei
(a) Bảng này cho chu kì bán rã tính được chia cho chu kì bán rã đo được.

| Hạt nhân | Không có $s$ | Có $s$ |
| --- | --- | --- |
| thori 232 | 3.9 | 2.8 |
| urani 238 | 3.7 | 2.6 |
| radi 226 | 2.6 | 1.7 |
| poloni 210 | 0.11 | 0.07 |
| poloni 212 | 0.79 | 0.42 |

Giá trị tốt thì gần 1. Kết quả tốt lên với ba hạt nhân đầu. Nó xấu đi với hai hạt nhân kia, nơi quy tắc vốn đã cho phân rã quá nhanh.

(b) $4{,}4 \times 10^{17}/(2{,}9 \times 10^{-7}) = 1{,}5 \times 10^{24}$, tức là 24 bậc luỹ thừa của mười. Thừa số $s$ tăng từ 1,40 lên 1,88, tức là 1,34 lần.

(c) Số mũ $G$ đi từ 34 đến 91 và giải thích được 24 bậc luỹ thừa của mười. Thừa số $s$ gần như bằng nhau với cả năm hạt nhân. Nó không thể đổi thứ tự của chúng, và nó làm mỗi chu kì bán rã thay đổi chưa đến 2 lần.
:::
