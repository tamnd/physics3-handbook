---
title: Lời giải
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/solutions.md
source_hash: "e5ec8557"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qho-everywhere
1. Với $x$ nhỏ, $1 - \cos qx \approx \frac12q^2x^2$. Vậy $k = \qty{3}{eV} \times q^2 = 3 \times 400 = \qty{1200}{eV/nm^2}$.
2. Phân tử thứ nhất. Khối lượng rút gọn của nó là $m/2$. Ở phân tử thứ hai, nguyên tử nặng hầu như không động đậy, và khối lượng rút gọn gần bằng $m$. Phân tử thứ nhất dao động nhanh hơn $\sqrt2$ lần.
3. Ở gần độ dài liên kết thì câu ấy đúng. Ra xa hơn, giếng mở rộng về bên phải, và độ dốc của nó lại giảm. Độ dốc chính là lực, nên liên kết kéo lại mỗi lúc một yếu. Đủ năng lượng thì nó đứt.
:::

::: answer chk:qho-equation
1. Tần số tỉ lệ với $\sqrt k$, nên nó tăng gấp đôi, và năng lượng điểm không cũng thế. $x_0$ tỉ lệ với $1/\sqrt\omega$. Nó nhỏ đi $\sqrt2$ lần, còn 0,71 giá trị cũ.
2. $e^{-x^2/(2x_0^2)} = e^{-1}$ tại $x = \sqrt2\,x_0$, nên $x_0 = \qty{9.9}{nm}$. Khi đó $\hbar\omega = \hbar^2/(m_\mathrm{e}x_0^2) = 0{,}0762/98 = \qty{0.78}{meV}$, và $E_0 = \qty{0.39}{meV}$.
3. Chẳng hạn: ở độ không tuyệt đối, phân tử đã cho đi hết phần năng lượng mà nó có thể cho. Dao động của hai nguyên tử vẫn còn $\qty{0.135}{eV}$, và độ dài liên kết có độ tản mạn $\qty{3.4}{pm}$.
:::

::: answer chk:qho-series
1. $n = 4$. Nó có bốn nút, nó chẵn, và luỹ thừa cao nhất là $\xi^4$.
2. Nó là một nghiệm nhưng không phải là một trạng thái, vì nó không trở về không. Hai mức sát hai bên là 6,5 và 7,5.
3. Dây chẵn kết thúc, nhưng ở năng lượng này dây lẻ thì không. Vậy ở xa, đường cong chạy đi mất như $e^{\xi^2/2}$. Một hệ số nhỏ chỉ làm chuyện ấy đến muộn hơn. Đường cong đi xuống ở bên phải và đi lên ở bên trái, vì $a_3$ và mọi hệ số lẻ về sau đều âm.
:::

::: answer chk:qho-states
1. Giữa sáu bướu có năm nút, nên $n = 5$. Năng lượng là $5{,}5\,\hbar\omega$, và các điểm quay lui ở tại $\pm\sqrt{11}\,x_0 = \pm3{,}3\,x_0$.
2. Ở một trạng thái có một năng lượng xác định, không có gì chạy qua chạy lại. Mật độ đứng yên. Còn khi có cái gì đó thật sự dao động trên lò xo thì nó luôn cần cùng một chu kì, dù năng lượng là bao nhiêu.
3. Sau một phần tư chu kì, vị trí trung bình của nó ở chính giữa, sau một nửa thì nó ở bên trái, sau cả một chu kì thì nó trở lại. Với nửa chu kì và cả chu kì, ta còn biết cả hình dạng của mọi bó sóng: trước là ảnh gương, sau là chính nó lúc đầu. Sau một phần tư chu kì, hình dạng có thể khác.
:::

## Cực tiểu là một lò xo

::: answer exr:qho-gases
(a) 2295, 1177 và $\qty{470}{N/m}$. (b) Thứ tự thì hợp. Tỉ số là 4,9 : 2,5 : 1, chứ không phải 3 : 2 : 1. (c) Không.
:::

::: solution exr:qho-gases
(a) Khối lượng rút gọn bằng một nửa khối lượng của một nguyên tử. Với nitơ, $\mu = \qty{7.0015}{u} = \qty{1.1626e-26}{kg}$ và $\omega = 2\pi c/\lambda = \qty{4.443e14}{s^{-1}}$, còn $k = \mu\omega^2$. (b) Liên kết có nhiều vạch hơn thì cứng hơn, nhưng các vạch chỉ là một cách đếm các cặp electron. Flo có liên kết yếu, vì các nguyên tử của nó mang nhiều electron khác đẩy nhau ra. (c) Hai nguyên tử giống nhau, và không đầu nào mang điện. Trường của ánh sáng không có chỗ nào để kéo.
:::

::: answer exr:qho-read
(a) 0,195 và $\qty{0.134}{eV}$. Giếng dốc hơn ở bên trái. (b) Trung bình là $\qty{0.1645}{eV}$, và $k = \qty{527}{N/m}$. (c) Khoảng $\qty{3020}{cm^{-1}}$, cao hơn 1 %. (d) Về nguyên tắc là có, nhưng việc đọc kém chính xác hơn.
:::

::: solution exr:qho-read
(b) $k = 2U/x^2 = 2 \times 0{,}1645 \times \qty{1.602e-19}{J}/(\qty{1.0e-11}{m})^2$. Số hạng $x^3$ dương ở một phía và âm đúng bằng thế ở phía kia. Khi lấy trung bình, nó triệt tiêu, và chỉ còn số hạng $x^4$ nhỏ hơn. Dùng một điểm thôi thì được 623 hoặc $\qty{429}{N/m}$. (c) $\mu = 1{,}008 \times 34{,}969/35{,}977 = \qty{0.980}{u}$, và $\omega = \sqrt{k/\mu} = \qty{5.69e14}{s^{-1}}$. (d) Tại $\pm\qty{5}{pm}$, trung bình chính xác là $\qty{0.0405}{eV}$, từ đó được $\qty{519}{N/m}$, gần với giá trị thật 516. Nhưng nếu bạn chỉ đọc được đồ thị đến $\qty{0.002}{eV}$ thì sai số ở đó là 5 %. Tại $\pm\qty{10}{pm}$, sai số đọc ấy chỉ là 1 %.
:::

::: answer exr:qho-morse
(a) 0 và $D$. (b), (c) Xem lời giải. (d) $b = \qty{2.30e10}{m^{-1}}$, và $x = 0{,}10/b = \qty{4.3}{pm}$.
:::

::: solution exr:qho-morse
Với $e^{-bx} = 1 - bx + \frac12b^2x^2 - \dots$, dấu ngoặc bằng $bx - \frac12b^2x^2 + \dots = bx\,(1 - \frac12bx + \dots)$. Bình phương của nó là $b^2x^2(1 - bx + \dots)$. Vậy $U = Db^2x^2 - Db^3x^3 + \dots$ Số hạng thứ nhất là $\frac12kx^2$ với $k = 2Db^2$, còn số hạng thứ hai bằng $-bx$ nhân với số hạng thứ nhất. (d) $b = \sqrt{k/(2D)} = \sqrt{1902/(2 \times 11{,}2 \times 1{,}602 \times 10^{-19})}\;\unit{m^{-1}}$.
:::

## Phương trình không còn đơn vị

::: answer exr:qho-ion
(a) $x_0 = \qty{15.9}{nm}$, và $\Delta x = x_0/\sqrt2 = \qty{11.2}{nm}$. (b) $\qty{4.1e-9}{eV}$. (c) $\qty{48}{\micro K}$. (d) Cao gấp bốn lần, $\qty{4.0}{MHz}$.
:::

::: solution exr:qho-ion
$m\omega = \qty{6.64e-26}{kg} \times \qty{6.283e6}{s^{-1}} = \qty{4.17e-19}{kg/s}$. Lấy $\hbar$ chia cho nó rồi khai căn. (c) $T = \hbar\omega/k_\mathrm{B} = 4{,}14 \times 10^{-9}/(8{,}617 \times 10^{-5})\,\unit{K}$. Muốn đưa một ion về trạng thái thấp nhất, bạn phải làm lạnh nó xuống dưới nhiệt độ này. Ánh sáng laser làm được việc đó. (d) $x_0$ tỉ lệ với $1/\sqrt\omega$.
:::

::: answer exr:qho-field
(a) $U = \frac12m\omega^2(x - d)^2 - \frac12m\omega^2d^2$ với $d = F/(m\omega^2)$. (b) $E_n = (n + \frac12)\hbar\omega - F^2/(2m\omega^2)$. Các hàm sóng vẫn là các hàm cũ, dời đi một đoạn $d$. Ánh sáng hấp thụ vẫn như trước. (c) $d = x_0$, và các mức thấp hơn $\frac12\hbar\omega$. Vậy $F = \hbar\omega/x_0$. (d) $\qty{61}{nm}$, gần bốn lần $x_0$.
:::

::: solution exr:qho-field
(a) Khai triển: $\frac12m\omega^2(x - d)^2 = \frac12m\omega^2x^2 - m\omega^2d\,x + \frac12m\omega^2d^2$. Số hạng giữa bằng $-Fx$ nếu $d = F/(m\omega^2)$. (b) Một parabol chỉ bị dời chỗ thì có các bậc như cũ. (c) Theo đơn vị $x_0$ và $\hbar\omega$, đoạn dời là $d = F$, và độ dịch của các mức là $-\frac12F^2$. Cả hai lần đọc đều cho $F = 1$, vậy là chúng khớp nhau. (d) $m\omega^2 = \qty{2.62e-12}{N/m}$, và $F = \qty{1.60e-19}{N}$. Một lò xo như thế mềm đến nỗi điện trường một vôn trên mét đã là một lực kéo mạnh. Những người bẫy ion mất nhiều thời gian để khử các điện trường lạc.
:::

::: hint exr:qho-quartic
Chuyển động của một sóng có độ tản mạn $s$ tốn ít nhất $\hbar^2/(8ms^2)$ (@der:qho-cheapest), và hàm Gauss tốn đúng bằng thế. Cộng thêm trung bình của $U$ rồi tìm điểm thấp nhất của tổng.
:::

::: answer exr:qho-quartic
(a) $\langle E\rangle = \hbar^2/(8ms^2) + 3\beta s^4$. (b) $s^6 = \hbar^2/(48m\beta)$. (c) 1,082, cao hơn 2 %. Nó không bao giờ có thể quá thấp. (d) Trạng thái thấp nhất của lò xo là một hàm Gauss.
:::

::: solution exr:qho-quartic
(b) Cho đạo hàm bằng không: $-\hbar^2/(4ms^3) + 12\beta s^3 = 0$. Theo đơn vị ở (c), $\hbar^2/2m = 1$ và $\beta = 1$. Khi đó $\langle E\rangle = 1/(4s^2) + 3s^4$ và $s^6 = 1/24$, nên $s = 0{,}589$. Chuyển động tốn 0,721 và cái bát tốn 0,361. (c) Hàm Gauss là một tổng của các trạng thái thật. Năng lượng trung bình của nó là trung bình của các mức, mỗi mức có trọng số riêng. Trung bình của các số không bao giờ nhỏ hơn số nhỏ nhất trong đó. (d) Với lò xo, các bước như trên cho $s = x_0/\sqrt2$ và $\frac12\hbar\omega$. Ở đó, trạng thái thật nằm trong số các hàm ta đem thử, nên phép tìm gặp đúng nó. Cách ước lượng một mức như thế này trở thành hẳn một phương pháp ở Chương 12.
:::

## Một chuỗi bắt buộc phải kết thúc

::: answer exr:qho-by-hand
(a) $g = \xi - \frac23\xi^3$. (b) $g = 1 - 4\xi^2 + \frac43\xi^4$. (c) Chúng là $H_3$ chia cho $-12$ và $H_4$ chia cho 12. (d) Với (a) là 0 và $\pm1{,}22$, với (b) là $\pm0{,}52$ và $\pm1{,}65$.
:::

::: solution exr:qho-by-hand
(a) $a_3 = (3 - 7)/6 = -\frac23$, và $a_5 = (7 - 7)/20 \times a_3 = 0$. (b) $a_2 = (1 - 9)/2 = -4$, $a_4 = (5 - 9)/12 \times (-4) = \frac43$, và $a_6 = 0$. (d) Với (b), giải $\frac43z^2 - 4z + 1 = 0$ với $z = \xi^2$. Hai nghiệm là $z = 0{,}275$ và 2,725.
:::

::: answer exr:qho-shots
(a) Đường ở hình (b). (b) Hai nút, $\varepsilon = \frac52$. (c) Đường ở hình (a). (d) Giữa $\frac52$ và $\frac92$.
:::

::: solution exr:qho-shots
(b) Đường cong bắt đầu với độ dốc 0, nên trạng thái là chẵn. Nó có một nút ở bên phải, và do đối xứng gương, một nút ở bên trái. (c) Sau chỗ trũng, cả ba đường đều cong trở lại phía trục. Nếu có quá ít năng lượng, đường cong uốn quá yếu. Nó không về được đến trục, rồi uốn ra xa trục. Đó là đường ở hình (a), nằm mãi phía dưới. Đường ở hình (c) đã uốn quá mạnh. Nó cắt trục thêm một lần nữa rồi chạy lên. (d) Ở bên phải, nó có nhiều hơn trạng thái ở hình (b) một nút. Trạng thái chẵn tiếp theo, có cả thảy bốn nút, thì chưa đạt tới.
:::

::: answer exr:qho-half
(a) Các trạng thái lẻ. (b) $\frac32$, $\frac72$, $\frac{11}{2}$ và cứ thế, nhân với $\hbar\omega$. Các bậc là $2\hbar\omega$. (c) Nhân mỗi hàm sóng với $\sqrt2$. (d) $2\omega$.
:::

::: solution exr:qho-half
(a) Tại một vách cứng, hàm sóng phải bằng không. Các trạng thái lẻ bằng không tại $x = 0$, và với $x > 0$ chúng vốn đã là nghiệm của phương trình. Không cần thêm trạng thái nào khác, vì một trạng thái có vách bao giờ cũng kéo dài được thành một trạng thái lẻ của cả lò xo. (c) Chỉ còn một nửa mật độ, và nó phải cộng lại thành 1. (d) Từ vách đi ra rồi trở về, quả bóng cần nửa chu kì của dao động đầy đủ. Vậy nó trở lại với tần số góc $2\omega$, và $\hbar$ nhân với tần số ấy chính là bậc năng lượng. Ở các mức cao, điều này luôn đúng: bậc năng lượng bằng $\hbar$ nhân với tần số góc của quả bóng.
:::

::: hint exr:qho-power
Động năng ở chính giữa là $E$. Số nửa bước sóng bằng khoảng bề rộng nhân với động lượng, chia cho $h/2$.
:::

::: answer exr:qho-power
(a) $E^{1/p}$ và $E^{1/2}$. (b) Xem lời giải. (c) $p = 2$ cho $E \propto n$, và $p$ lớn vô hạn cho $E \propto n^2$. (d) Với $p < 2$. Giếng của phân tử mở rộng nhanh hơn parabol.
:::

::: solution exr:qho-power
(b) $n \propto E^{1/p + 1/2} = E^{(p + 2)/(2p)}$, rồi rút $E$ ra. Động lượng tại chỗ nhỏ hơn động lượng lớn nhất, nhưng tỉ số của chúng thay đổi theo $x$ như nhau với mọi $E$. Vì thế nó chỉ cho một thừa số cố định. (c) Khi $p \to \infty$, hai vách mỗi lúc một dốc đứng, và $2p/(p + 2) \to 2$. Không giếng nào thuộc loại này có các bậc tăng nhanh hơn trong hộp. (d) Các bậc thấp dần nếu số mũ nhỏ hơn 1. Với $|x|$ nó là $\frac23$. Ở phía bên phải, phân tử tìm thấy mỗi lúc một nhiều chỗ khi năng lượng tăng.
:::

## Các trạng thái và chiếc lò xo

::: answer exr:qho-peaks
(a) Tại $\pm x_0$. Các điểm quay lui ở tại $\pm1{,}73\,x_0$. (b) Tại $\pm1{,}58\,x_0$, với các điểm quay lui ở tại $\pm2{,}24\,x_0$. Các bướu ngoài cao gấp 1,31 lần. (c) Xem lời giải.
:::

::: solution exr:qho-peaks
(a) $\psi_1 \propto \xi e^{-\xi^2/2}$ có đạo hàm $(1 - \xi^2)\,e^{-\xi^2/2}$. (b) $(1 - 2\xi^2)\,e^{-\xi^2/2}$ có đạo hàm $\xi(2\xi^2 - 5)\,e^{-\xi^2/2}$. Nó bằng không tại 0 và tại $\xi^2 = \frac52$. Các mật độ ở đó có tỉ số 1 trên $16e^{-2{,}5} = 1{,}31$. (c) Tại một bướu, đường cong uốn về phía trục. Ở ngoài điểm quay lui, nó luôn uốn ra xa trục. Vậy ở đó không thể có bướu nào.
:::

::: answer exr:qho-density
(a) $n = 3$. (b) Các nút ngoài ở tại $\pm\qty{19.5}{nm}$, nên $x_0 = \qty{15.9}{nm}$. (c) $\qty{1.0}{MHz}$. (d) $3{,}5\,\hbar\omega = \qty{1.4e-8}{eV}$, và $\pm\sqrt7\,x_0 = \pm\qty{42}{nm}$. (e) $\qty{16}{nm}$.
:::

::: solution exr:qho-density
(b) $19{,}5/\sqrt{1{,}5} = 15{,}9$. (c) $\omega = \hbar/(mx_0^2) = \qty{1.055e-34}{J.s}/(\qty{6.64e-26}{kg} \times \qty{2.53e-16}{m^2}) = \qty{6.28e6}{s^{-1}}$. Nếu bạn đọc được 19 hoặc $\qty{20}{nm}$, bạn sẽ có 1,05 hoặc $\qty{0.95}{MHz}$. (e) Một bướu nghĩa là $n = 0$, và $e^{-x^2/x_0^2}$ giảm còn $1/e$ tại $x_0$.
:::

::: answer exr:qho-tail
(a), (b) Xem lời giải. (c) $0{,}0143 + 0{,}0973 = 0{,}112$. (d) Hạt ở trạng thái $n = 1$.
:::

::: solution exr:qho-tail
(a) Theo @ex:qho-norm, $\psi_1^2 = \frac{2}{\sqrt\pi\,x_0}\,\xi^2e^{-\xi^2}$, và $\mathrm{d}x = x_0\,\mathrm{d}\xi$. (b) Các điểm quay lui ở tại $\xi = \pm\sqrt3$. Viết $\xi^2e^{-\xi^2} = \xi \times \xi e^{-\xi^2}$, trong đó $\xi e^{-\xi^2}$ là đạo hàm của $-\frac12e^{-\xi^2}$. Vậy
$$ \int_{\sqrt3}^{\infty}\xi^2e^{-\xi^2}\,\mathrm{d}\xi = \tfrac12\sqrt3\,e^{-3} + \tfrac12\int_{\sqrt3}^{\infty}e^{-\xi^2}\,\mathrm{d}\xi . $$
Nhân với $2 \times 2/\sqrt\pi$, trong đó số 2 đứng đầu là cho hai phía. (d) Các điểm quay lui của nó nằm xa hơn. Xác suất chỉ nhỏ hơn khi bạn tính từ các điểm ấy.
:::

::: answer exr:qho-sum
(a), (b) Xem lời giải. (c) $\hbar\omega$. Quả bóng sẽ dao động ra đến $\sqrt2\,x_0$, xa gấp đôi vị trí trung bình. (d) Không, vị trí trung bình ở mãi chính giữa. Mật độ rộng ra rồi hẹp lại, hai lần trong mỗi chu kì.
:::

::: solution exr:qho-sum
(a) Theo @ex:qho-norm, $\psi_1 = \sqrt{2/(\sqrt\pi\,x_0)}\;\xi e^{-\xi^2/2}$, còn hệ số của $\psi_0$ là $\sqrt{1/(\sqrt\pi\,x_0)}$. (b) Theo @eq:sst-beat, mật độ là $\frac12\psi_0^2 + \frac12\psi_1^2 + \psi_0\psi_1\cos\omega t$. Hai số hạng đầu là hàm chẵn nên không đóng góp vào vị trí trung bình. Số hạng thứ ba cho
$$ \langle x\rangle = x_0\cos\omega t\int\xi\,\psi_0\psi_1\,\mathrm{d}x = \sqrt2\,x_0\cos\omega t\int\xi^2\psi_0^2\,\mathrm{d}x = \frac{x_0}{\sqrt2}\cos\omega t . $$
(c) Năng lượng trung bình là $\frac12(\frac12 + \frac32)\hbar\omega$. Ngay cả ở điểm quay lui, trung bình của $x$ cũng chỉ là một trung bình. Hạt được tìm thấy ở cả hai phía của nó. (d) Cả hai trạng thái đều chẵn, nên mật độ là hàm chẵn ở mọi thời điểm. Hai mức cách nhau $2\hbar\omega$, nên mật độ thay đổi với tần số góc $2\omega$.
:::

::: answer exr:qho-warm
(a) $3{,}4 \times 10^{-5}$. (b) Ở $\qty{670}{K}$. (c) 0,36, và 64 % ở trạng thái thấp nhất. (d) Đó sẽ là iot, nếu ánh sáng làm cho nó dao động được.
:::

::: solution exr:qho-warm
(a) Bậc năng lượng là $\qty{0.2657}{eV}$, bằng 10,28 lần $\qty{0.02585}{eV}$. (b) $\ln 100 = 4{,}605$, nên $k_\mathrm{B}T = 0{,}2657/4{,}605 = \qty{0.0577}{eV}$. (c) Bậc năng lượng là $\qty{0.0265}{eV}$. Với thừa số $q$, số phân tử ở các mức tỉ lệ với $1$, $q$, $q^2$ và cứ thế. Tổng của chúng là $1/(1 - q)$, nên mức thấp nhất chứa phần $1 - q$. (d) Trong iot, nhiều phân tử xuất phát từ $n = 1$, 2 hoặc 3, và các bậc của chúng nhỏ hơn một chút. Nhưng hai nguyên tử của nó giống nhau, như ở nitơ, và ánh sáng hồng ngoại không lay chuyển được chúng. Người ta thấy dao động của iot bằng những cách khác, chẳng hạn trong màu của hơi iot màu tím.
:::
