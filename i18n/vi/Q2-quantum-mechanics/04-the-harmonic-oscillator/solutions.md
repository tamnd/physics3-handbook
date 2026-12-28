---
title: Lời giải
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/solutions.md
source_hash: "88f2809f"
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

::: answer chk:qho-ladder
1. $\hat{a}^\dagger\hat{a}\,\psi_5 = 5\,\psi_5$ và $\hat{a}\,\hat{a}^\dagger\,\psi_5 = 6\,\psi_5$. Trạng thái vẫn thế, chỉ con số đứng trước là tuỳ vào thứ tự.
2. Hãy đi xuống từ $2\hbar\omega$. Các bậc tiếp theo ở $\hbar\omega$ và ở 0, mà 0 thì nhỏ hơn $\frac12\hbar\omega$. Vậy chiếc thang phải hết trước đó. Nhưng nó chỉ có thể hết ở một trạng thái có $\hat{a}\,\psi = 0$, và trạng thái này có năng lượng $\frac12\hbar\omega$. Từ đó, không một số nguyên bậc nào dẫn đến $2\hbar\omega$.
3. Đạo hàm của $\sqrt2\,\xi\psi_0$ là $\sqrt2\,(1 - \xi^2)\,\psi_0$. Cộng thêm $\xi$ nhân với $\psi_1$, tức là $\sqrt2\,\xi^2\psi_0$. Tổng là $\sqrt2\,\psi_0$, và với thừa số $1/\sqrt2$ ta được $\hat{a}\,\psi_1 = \psi_0$. Công thức nói $\sqrt1\;\psi_0$.
:::

::: answer chk:qho-means
1. $1{,}58^2 = 2{,}5$, nên $n + \frac12 = \frac52$ và $n = 2$. Tích của hai độ tản mạn là $\frac52\hbar$, nên $\Delta p = 1{,}58\,\hbar/x_0$.
2. Tích phân thứ nhất là $\frac{x_0}{\sqrt2}\sqrt4 = \sqrt2\,x_0$. Tích phân thứ hai bằng không, vì $x$ chỉ dẫn đến các trạng thái kề bên.
3. Năng lượng của trạng thái thấp nhất là $\qty{0.135}{eV}$. Một nửa của nó, $\qty{0.067}{eV}$, là năng lượng của chuyển động, nửa kia là năng lượng của lò xo.
:::

::: answer chk:qho-coherent
1. $\bar{n} = d^2/(2x_0^2) = 2$. Xác suất của $n = 0$ là $e^{-2} = 0{,}135$.
2. Lúc đi qua điểm giữa, tại $x = 0$. Ở đó động lượng lớn nhất, và động lượng lớn nghĩa là bước sóng ngắn.
3. $\hbar\omega\,\bar{n} = \hbar\omega\,d^2/(2x_0^2)$. Với $x_0^2 = \hbar/(m\omega)$, đó là $\frac12m\omega^2d^2$, năng lượng của một quả bóng được thả ra ở $d$. Phần còn lại là $\frac12\hbar\omega$.
:::

::: answer chk:qho-molecules
1. Mỗi bậc thấp hơn bậc trước $\qty{20}{cm^{-1}}$, nên $2\chi\,\hbar\omega = 20$. Bậc thứ nhất là $\hbar\omega$ bớt đi 20, nên $\hbar\omega = \qty{1020}{cm^{-1}}$ và $\chi = 20/2040 = 0{,}0098$. Các bậc xuống đến không ở gần $n + 1 = 1/(2\chi) = 51$, vậy có khoảng 50 bậc.
2. Độ sâu do điện tích của các electron và của hai hạt nhân quyết định, mà neutron thì không có điện tích. Nhưng phân tử xuất phát từ mức thấp nhất của nó. Ở phân tử nặng, mức này nằm thấp hơn, nên cần nhiều năng lượng hơn để phá vỡ nó.
3. Một cái giếng như thế có $b$ âm. Vậy $\langle x\rangle$ âm, và $n$ càng lớn thì nó càng âm. Vị trí trung bình lại dời về phía thoải.
:::

::: answer chk:qho-lab
1. Theo @eq:qho-shrink, bậc là $\hbar\omega\,[1 - 2\chi\,(n + 1)]$. Vậy đường thẳng đạt giá trị $\hbar\omega$ tại $n + 1 = 0$. Nếu bạn vẽ theo $n$ thì độ dốc vẫn thế, nhưng tại $n = 0$ bạn đọc được bậc thứ nhất, $\qty{2143}{cm^{-1}}$, chứ không phải $\hbar\omega$.
2. Hai lò xo kéo cùng một chai, nên lực của chúng cộng lại, và các độ cứng cũng vậy. $\omega^2$ là độ cứng chia cho khối lượng. Bản thân các tần số thì không cộng được.
3. Hai khối lượng phải có đúng tỉ số. Với cacbon monoxit, tỉ số là 12 với 16, chẳng hạn 0,75 lít và 1 lít. Với hiđrô clorua, nó là 1 với 35. Ngay cả nửa lít và một xô đầy 10 lít cũng chỉ có tỉ số 1 với 20. Ở đó, vật nặng gần như đứng yên.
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

## Chiếc thang

::: answer exr:qho-rungs
(a) $3\,\psi_8$ và $4\,\psi_{16}$. (b) $\sqrt6\,\psi_1$ và không. (c) $4\,\psi_4$ và $5\,\psi_4$. Hiệu là $\psi_4$, đúng như phải có. (d) 13 bậc, và thừa số là $\sqrt{13} = 3{,}6$.
:::

::: solution exr:qho-rungs
(b) Bước thứ nhất cho $\sqrt3\,\psi_2$, bước thứ hai cho $\sqrt3\sqrt2\,\psi_1$. Ở trường hợp kia, hai bước dẫn từ $\psi_2$ đến $\sqrt2\,\psi_0$. Bước thứ ba cho số không, vì $\hat{a}\,\psi_0 = 0$. (d) $\frac{27}{2} = 13 + \frac12$.
:::

::: answer exr:qho-order
(a) Xem lời giải. Với $\psi_0$, nó cho $\hbar\omega\,(1 - \frac12)\,\psi_0$. (b) $\hat{a}\hat{a} + \hat{a}\hat{a}^\dagger + \hat{a}^\dagger\hat{a} + \hat{a}^\dagger\hat{a}^\dagger$. (c) Chỉ hai số hạng ở giữa, và $\langle x^2\rangle = \frac12x_0^2\,(2n + 1)$. (d) Xem lời giải.
:::

::: solution exr:qho-order
(a) Thay $\hat{a}^\dagger\hat{a} = \hat{a}\,\hat{a}^\dagger - 1$ vào @eq:qho-hamiltonian. Tích theo thứ tự mới lớn hơn 1, nên phải bớt đi $\frac12$. (c) $\hat{a}\hat{a}$ đưa xuống hai bậc và $\hat{a}^\dagger\hat{a}^\dagger$ đưa lên hai bậc. Kết quả không chồng phủ lên $\psi_n$. Hai số hạng ở giữa cho $n + 1$ và $n$. (d) Hãy đưa $\hat{a}$ sang phải, mỗi lần một chỗ. $\hat{a}\,\hat{a}^\dagger\hat{a}^\dagger = (\hat{a}^\dagger\hat{a} + 1)\,\hat{a}^\dagger = \hat{a}^\dagger\,(\hat{a}\,\hat{a}^\dagger) + \hat{a}^\dagger = \hat{a}^\dagger\,(\hat{a}^\dagger\hat{a} + 1) + \hat{a}^\dagger$. Đó là $(\hat{a}^\dagger)^2\,\hat{a} + 2\hat{a}^\dagger$. Mỗi lần $\hat{a}$ vượt qua một $\hat{a}^\dagger$, nó để lại một số hạng, giống như đạo hàm của $\xi^2$ là $2\xi$.
:::

## Giá trị kì vọng và ánh sáng

::: answer exr:qho-shake
(a) $\qty{12.3}{pm}$. (b) $\qty{8.7}{pm}$, tức là 12 % của liên kết, và $\qty{15.1}{pm}$, tức là 20 %. (c) $\qty{7.2}{km/s}$. (d) Xem lời giải.
:::

::: solution exr:qho-shake
(a) $\omega = 2\pi c/\lambda = \qty{8.29e14}{s^{-1}}$ và $\mu = \qty{8.37e-28}{kg}$, rồi $x_0 = \sqrt{\hbar/(\mu\omega)}$. (b) Các độ tản mạn là $x_0\sqrt{1/2}$ và $x_0\sqrt{3/2}$. (c) $\Delta p = \hbar/(\sqrt2\,x_0) = \qty{6.05e-24}{kg.m/s}$. Chia cho $\mu$. (d) Với $\omega = \sqrt{k/\mu}$, độ dài là $x_0 = \hbar^{1/2}/(k\mu)^{1/4}$. Lò xo của hiđrô mềm hơn 3,3 lần, và khối lượng rút gọn của nó nhỏ hơn 13,6 lần. Gộp lại là 45 lần, và căn bậc bốn của 45 là 2,6. Vậy cả hai cùng góp phần, nhưng khối lượng nhỏ góp nhiều hơn.
:::

::: answer exr:qho-crooked
(a) $x^2\,\psi_0 = \frac12x_0^2\,(\psi_0 + \sqrt2\,\psi_2)$. (b) Từ 0 lên 2. (c) Xem lời giải. (d) $cx_0 = 0{,}088$. Cái giếng cũng không phải là một parabol.
:::

::: solution exr:qho-crooked
(a) Đó là công thức của @ex:qho-x4 với $n = 0$. (c) Thừa số của $\psi_1$ trong $x\,\psi_0$ là $x_0/\sqrt2$. Thừa số của $\psi_2$ trong $cx^2\,\psi_0$ là $cx_0^2/\sqrt2$. Thương của chúng là $cx_0$, và bình phương của nó là $c^2x_0^2$. (d) $1/\sqrt{130} = 0{,}088$. Trong một cái giếng thật, các trạng thái không đúng hẳn là các $\psi_n$ của lò xo. Trạng thái "2" thật có chứa một chút $\psi_1$, nên ngay cả một lực đẩy thẳng cũng dẫn đến nó. Hai hiệu ứng này cỡ bằng nhau, và chúng có thể giúp nhau hoặc cản nhau.
:::

## Trạng thái biết dao động

::: answer exr:qho-weights
(a) 0,205 chia cho 0,082 là 2,5, nên $\bar{n} = 2{,}5$. (b) Quy luật cho 0,257 và 0,214, đúng như hình vẽ. (c) $d = \sqrt5\,x_0 = \qty{36}{nm}$. (d) $\bar{n} = 10$. Ngọn đồi dời đến 10 và rộng gấp đôi, còn cột ở 0 hầu như biến mất.
:::

::: solution exr:qho-weights
(a) Theo @eq:qho-poisson, mỗi cột bằng cột đứng trước nhân với $\bar{n}/n$. Vậy cột 1 bằng $\bar{n}$ lần cột 0. (b) $0{,}205 \times 2{,}5/2 = 0{,}2563$ và $0{,}2563 \times 2{,}5/3 = 0{,}214$. (c) Dời cái bẫy hay dời sóng thì cũng là một chuyện, nếu nhìn từ cái bẫy. Từ @eq:qho-mean-n, $d = \sqrt{2\bar{n}}\,x_0$. (d) $\bar{n}$ tỉ lệ với $d^2$. Độ tản mạn là $\sqrt{\bar{n}}$, nên nó tăng từ 1,6 lên 3,2. Xác suất của trạng thái thấp nhất giảm từ 0,08 xuống $e^{-10} = 5 \times 10^{-5}$.
:::

::: hint exr:qho-breathing
$x^2\,\psi_n$ chỉ chứa $\psi_{n-2}$, $\psi_n$ và $\psi_{n+2}$. Ở câu (c), hãy nhìn phần có $\psi_n$. Thừa số của nó là $(n + \frac12)\,x_0^2$, tức là $E_n/(m\omega^2)$.
:::

::: answer exr:qho-breathing
(a), (b), (c) Xem lời giải. (d) $(\Delta x)^2 = s^2 + \bigl(\frac{\hbar t}{2ms}\bigr)^2$. (e) $\qty{22}{nm}$, sau một phần tư chu kì.
:::

::: solution exr:qho-breathing
(a) Trong tích phân của $\Psi^*x^2\Psi$, chỉ những cặp có cùng $n$ hoặc có hai số hơn kém nhau 2 là khác không. Một cặp gồm $n$ và $n + 2$ mang thừa số $e^{\pm2i\omega t}$. (b) Hàm sóng lúc đầu là thực thì các $c_n$ là thực. Vậy mỗi cặp cùng với cặp đối xứng của nó cho một số thực nhân với $\cos2\omega t$, và không có sin. (c) Phần không đổi đến từ các cặp có cùng $n$. Nó là $A = \sum c_n^2\,(n + \frac12)\,x_0^2$. Với $x_0^2 = \hbar\omega/(m\omega^2)$, đó là năng lượng trung bình chia cho $m\omega^2$. Năng lượng trung bình thì ta biết từ lúc đầu: $E = \frac12m\omega^2s^2 + \hbar^2/(8ms^2)$, vì một hàm Gauss có $\Delta p = \hbar/(2s)$. Vậy
$$ A = \frac{E}{m\omega^2} = \tfrac12\Bigl(s^2 + \frac{\hbar^2}{4m^2\omega^2s^2}\Bigr) . $$
Lúc đầu, $A + B = s^2$. Với $\cos2\omega t = \cos^2\omega t - \sin^2\omega t$, kết quả là $(A + B)\cos^2\omega t + (A - B)\sin^2\omega t$, và $A - B = 2A - s^2$ là số hạng thứ hai của @eq:qho-breathing. Tâm vẫn ở 0, nên $\langle x^2\rangle = (\Delta x)^2$. (d) Khi $\omega t$ nhỏ, cosin bằng 1 và sin bằng $\omega t$, và $\omega$ biến mất. Bó sóng tự do loe ra mãi không dừng. (e) Sau một phần tư chu kì, độ tản mạn là $\hbar/(2m\omega s) = x_0^2/(2s)$. Với $s = \frac12x_0/\sqrt2$, đó là $\sqrt2\,x_0$, gấp đôi độ tản mạn của trạng thái thấp nhất.
:::

## Phân tử thật

::: answer exr:qho-oxygen
(a) $\qty{7.200}{u}$ và 0,97584. (b) $\qty{2092.1}{cm^{-1}}$. (c) Oxi, nhưng chỉ hơn một chút: 51 so với $\qty{47}{cm^{-1}}$.
:::

::: solution exr:qho-oxygen
(a) $12 \times 17{,}999/29{,}999 = 7{,}200$, và $\sqrt{6{,}856/7{,}200} = 0{,}9758$. (b) $2169{,}81 \times 0{,}97584 = 2117{,}39$, và $13{,}288 \times 0{,}97584^2 = 12{,}654$. Bậc là $2117{,}39 - 2 \times 12{,}654$. (c) Nguyên tử nhẹ chuyển động nhiều hơn, nên ở đó một neutron có ảnh hưởng lớn hơn. $1/\mu$ là tổng của $1/m$ của hai nguyên tử. Một neutron lấy đi 0,0064 từ $1/12$, còn hai neutron lấy đi 0,0070 từ $1/16$.
:::

::: answer exr:qho-chloride
(a) $\qty{52}{cm^{-1}}$. (b) $\qty{2990}{cm^{-1}}$ và 0,0174. (c) $\qty{5.33}{eV}$. (d) Xem lời giải.
:::

::: solution exr:qho-chloride
(a) Hai lần dải thứ nhất là $\qty{5772}{cm^{-1}}$. Dải thứ hai thấp hơn 104, và đó là $2\chi\,\hbar\omega$. (b) Bậc thứ nhất là $\hbar\omega - 2\chi\,\hbar\omega$, nên $\hbar\omega = 2886 + 104$. (c) $2990/(4 \times 0{,}0174) = \qty{4.30e4}{cm^{-1}}$. (d) Giá trị này lớn hơn 15 %. Đường thẳng của các bậc xuống đến không ở gần $n + 1 = 29$, mà bạn chỉ có hai điểm của nó, tại 1 và 2. Trong @lab:qho-molecule, số liệu lên đến 10 trong số 82. Ở cả hai trường hợp, phần lớn đường thẳng là phỏng đoán. Ở gần đỉnh, giếng thật lệch khỏi mô hình theo hướng nào thì mỗi phân tử một khác. Kết quả khớp tốt với cacbon monoxit một phần là nhờ may.
:::

::: hint exr:qho-area
Mỗi bậc là một dải có bề rộng 1. Hãy đặt nó vào giữa $n + \frac12$ và $n + \frac32$ trên trục, với điểm giữa tại $n + 1$.
:::

::: answer exr:qho-area
(a) Mỗi bậc bắt đầu ở chỗ bậc trước kết thúc. (b), (c) Xem lời giải. Dải ở bên trái là năng lượng điểm không. (d) Chúng nhỏ hơn đường thẳng nói.
:::

::: solution exr:qho-area
(b) Đường thẳng bắt đầu ở độ cao $\hbar\omega$ và xuống đến không tại $n + 1 = 1/(2\chi)$. Diện tích là $\frac12 \times \hbar\omega \times 1/(2\chi) = \hbar\omega/(4\chi) = D$. (c) Các dải có điểm giữa tại 1, 2, 3 và cứ thế. Dải đầu tiên bắt đầu ở $\frac12$. Với một đường thẳng, mỗi dải có diện tích đúng bằng diện tích ở dưới đường. Vậy thiếu mất phần từ 0 đến $\frac12$. Diện tích của nó là $\frac12\hbar\omega - \frac14\chi\hbar\omega$. Theo @eq:qho-anharmonic, đó là $E_0$. Vậy tam giác được tính từ đáy giếng, còn tổng của các bậc được tính từ trạng thái thấp nhất. (d) Diện tích dưới các bậc thật nhỏ hơn. Những bậc đầu nằm trên đường thẳng, nên những bậc sau phải nằm dưới nó, ít ra là tính trung bình.
:::
