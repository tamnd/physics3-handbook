---
title: Lời giải
source: content/Q2-quantum-mechanics/01-the-wave-function/solutions.md
source_hash: "f2cd560e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wfn-two-slits
1. Với $\cos 60^\circ = 1/2$, @eq:wfn-cross-term cho $P_{12} = 1 + 1 + 2 \times 1/2 = 3$. Số này lớn hơn tổng 2, vì hai mũi tên vẫn hướng gần như cùng một phía.
2. Khi mỗi giây có một electron thì gần như lúc nào trong dụng cụ cũng không có electron thứ hai. Vậy electron từ khe 1 không có bạn nào để va vào, thế mà hình ảnh vẫn như cũ. Không electron nào mất đi. Các chỗ sáng nhận nhiều hơn $P_1 + P_2$, và phần dư này bù cho các chỗ tối.
3. Pha thêm vào chung cho cả hai sóng không làm thay đổi gì. Nếu chỉ sóng của khe 1 có thêm $90^\circ$, pha tương đối thay đổi $90^\circ$. Khi đó các vân dịch đi một phần tư khoảng vân, bên dưới một bướu đứng yên.
:::

::: answer chk:wfn-density
1. Xác suất bằng mật độ nhân với độ dài: $0{,}4 \times 0{,}5 = 0{,}20$. Đơn vị của $\Psi$ là $\unit{nm^{-1/2}}$. Toàn bộ diện tích là $0{,}4 \times 2{,}5 = 1$, đúng như phải có.
2. Không. Độ lệch chuẩn là khoảng $\sqrt{400} = 20$, và 375 thấp hơn $25/20 = 1{,}25$ độ lệch chuẩn. Chuyện đó thường xảy ra.
3. $|\Psi|^2$ là xác suất trên mỗi đơn vị độ dài. Chỉ tích của nó với một độ dài mới là xác suất, và tích này không bao giờ lớn hơn 1. Một hạt trong hộp rộng $\qty{0.1}{nm}$ có mật độ $\qty{10}{nm^-1}$.
:::

::: answer chk:wfn-normalization
1. Tích phân của 1 trên đoạn $\qty{4}{nm}$ là $\qty{4}{nm}$, nên $N = 1/\sqrt{\qty{4}{nm}} = \qty{0.5}{nm^{-1/2}}$.
2. Cả hai đều đúng. Hai sóng khác nhau một thừa số $-1 = e^{i\pi}$, tức một pha chung cho cả sóng. Không số đếm nào phụ thuộc vào pha ấy.
3. Không dạng nào chuẩn hoá được. Diện tích dưới $f^2 = 1$ tăng mãi khi bạn lấy thêm đoạn đường, và diện tích dưới $e^{2x/b}$ còn tăng nhanh hơn. Dạng thứ nhất là giới hạn của những đoàn sóng dài và vẫn dùng được. Dạng thứ hai tăng vô hạn khi $x$ lớn, và không mô tả hạt nào cả.
:::

::: answer chk:wfn-three-slits
1. Bốn khe có $4 \times 3/2 = 6$ cặp, nên có sáu số hạng cặp. Không số hạng nào nối ba đường: phép bình phương chỉ nhân hai thừa số.
2. Theo @eq:wfn-three-sum, $P_{ABC} = 0 + 2 + 2 - 1 - 1 - 1 = 1$. Biên độ của $A$ và $B$ triệt tiêu nhau, còn khe $C$ cho số đếm của riêng nó.
3. Máy dò vẫn đếm cả trong bóng tối, và số đếm $P_0$ này nằm trong mọi số đếm khác. Trong $\varepsilon$ có bốn số đếm mang dấu cộng và ba số đếm mang dấu trừ, nên còn dư một $P_0$. Bạn phải đo nó rồi trừ nó đi.
:::

::: answer chk:wfn-expectation
1. Trung bình là $15/5 = \qty{3}{nm}$. Bình phương của các khoảng cách là 4, 1, 1, 0 và 16, trung bình của chúng là 4,4, nên độ lệch chuẩn là $\qty{2.1}{nm}$. Chỗ xuất hiện nhiều lần nhất là $\qty{2}{nm}$. Riêng một kết quả ở $\qty{7}{nm}$ đã kéo trung bình sang phải.
2. Do đối xứng, $\langle x \rangle = \qty{2}{nm}$. Với hộp đều, $\Delta x = a/\sqrt{12} = \qty{1.15}{nm}$.
3. Bạn ấy sẽ thấy đi thấy lại chỗ đầu tiên, vì lần đo thứ nhất đã để electron ở một trạng thái hẹp tại đó. Muốn tìm $\langle x \rangle$, hãy chuẩn bị một trăm electron ở trạng thái của hộp, và đo mỗi electron một lần.
:::

::: answer chk:wfn-current
1. Theo @eq:wfn-books, $j(x_2) = 0{,}010 + 0{,}025 = \qty{0.035}{fs^-1}$. Phần chảy ra ở bên phải nhiều hơn phần chảy vào ở bên trái.
2. Trạng thái thấp nhất là một hàm thực nhân với một pha chung cho mọi chỗ, nên $j = 0$ ở khắp nơi. Nó là tổng của một sóng chạy sang phải và một sóng y như thế chạy sang trái. Hai dòng triệt tiêu nhau.
3. Nói chung là không. Mật độ vào lúc này không cho biết pha. Có thể một hạt đang chuyển động sang phải, còn hạt kia sang trái.
:::

::: answer chk:wfn-momentum
1. $\Delta p = \hbar/(2s)$ giảm còn một phần ba. Động năng trung bình tỉ lệ với $(\Delta p)^2$ nên giảm còn một phần chín.
2. Là $\hbar k$. Hàm thực có động lượng trung bình bằng không, và thừa số $e^{ikx}$ cộng thêm $\hbar k$ vào từng sóng phẳng của nó.
3. Trung bình bằng không vì động lượng sang trái và sang phải có xác suất như nhau. Một phép đo vẫn tìm thấy một trong các động lượng ấy, và động năng trung bình khác không. Không trạng thái chuẩn hoá nào có động năng bằng không, vì một sóng không hề thay đổi theo $x$ thì không chuẩn hoá được.
:::

::: answer chk:wfn-newton
1. Với ba thế năng đầu. Lực của $U = Cx^4$ không tăng đều theo $x$, nên lực trung bình khác với lực tại vị trí trung bình.
2. Trung bình ở gần $x = 0$. Mỗi lần đo tìm thấy hạt ở gần $\qty{-10}{nm}$ hoặc gần $\qty{10}{nm}$, mỗi bên khoảng một nửa số lần, và không bao giờ ở gần trung bình.
3. Khối lượng tỉ lệ với luỹ thừa bậc ba của đường kính, nên nó lớn gấp 1000 lần, và thời gian cũng vậy. Thời gian thành 4000 ngày, khoảng mười một năm.
:::

::: answer chk:wfn-lab
1. Các vân gần nhau lại còn một nửa, vì khoảng vân là $\lambda L/d$. Vệt sáng rộng phụ thuộc vào bề rộng của một khe. Nó giữ nguyên nếu các lưỡi dao rạch ra những đường rộng như trước.
2. Dấu ở tâm. Chính giữa vệt sáng rộng vẫn nằm ở dấu ấy, dù khe nào mở.
3. Ở đó hai biên độ có độ dài khác nhau, nên chúng không triệt tiêu hoàn toàn. Phần còn lại là $(\sqrt{P_1} - \sqrt{P_2})^2$, như trong @exr:wfn-unequal.
:::

## Bài tập

::: answer exr:wfn-faster-electrons
(a) $\qty{25.0}{pm}$. (b) $\qty{0.0920}{mrad}$ và $\qty{0.0460}{mrad}$. (c) Không.
:::

::: solution exr:wfn-faster-electrons
(a) Động lượng $p = \sqrt{2m_\mathrm{e}E}$ tỉ lệ với căn bậc hai của năng lượng, nên nó tăng gấp đôi. Bước sóng $\lambda = h/p$ còn một nửa: $\qty{50.07}{pm}/2 = \qty{25.0}{pm}$.

(b) Góc giữa hai vân sáng là $\lambda/d$, nên nó bằng nửa của $\qty{0.1841}{mrad}$, tức $\qty{0.0920}{mrad}$. Chỗ tối đầu tiên ở nửa góc này, $\qty{0.0460}{mrad}$.

(c) Bướu kết thúc ở $\lambda/a$, còn các vân cách nhau $\lambda/d$. Tỉ số của chúng, $d/a = 4{,}4$, không chứa bước sóng. Cả hình ảnh thu nhỏ 2 lần, và số vân dưới bướu giữ nguyên.
:::

::: answer exr:wfn-unequal
(a) 9 và 1. (b) 16 và 4. (c) 10 và 13. (d) Mũi tên ngắn không triệt tiêu được mũi tên dài.
:::

::: solution exr:wfn-unequal
(a) Số đếm là các bình phương: $3^2 = 9$ và $1^2 = 1$.

(b) Tổng dài nhất khi hai mũi tên cùng hướng: $(3 + 1)^2 = 16$. Tổng ngắn nhất khi chúng ngược hướng: $(3 - 1)^2 = 4$.

(c) @eq:wfn-cross-term cho $P_{12} = 9 + 1 + 2 \times 3 \times 1 \times \cos\delta = 10 + 6\cos\delta$. Ở $90^\circ$, côsin bằng 0 và số đếm là 10. Ở $60^\circ$, côsin bằng $1/2$ và số đếm là 13.

(d) Ngọn của tổng nằm trên đường tròn ở phần (a) của hình. Đường tròn này có bán kính 1, tâm cách điểm đầu một khoảng 3, nên nó không bao giờ đi qua điểm đầu. Muốn có chỗ tối thì hai mũi tên phải dài bằng nhau.
:::

::: answer exr:wfn-third
(a) Khi $\delta$ nằm giữa $120^\circ$ và $240^\circ$. (b) Một phần ba. (c) Giữa $\qty{0.061}{mrad}$ và $\qty{0.123}{mrad}$.
:::

::: solution exr:wfn-third
(a) Với hai khe giống nhau, $P_{12} = 2P_1(1 + \cos\delta)$. Số đếm giảm đi nếu giá trị này nhỏ hơn $P_1$, tức là nếu $\cos\delta < -1/2$. Điều đó đúng khi $\delta$ nằm giữa $120^\circ$ và $240^\circ$.

(b) Vùng này chiếm $120^\circ$ trong $360^\circ$ của một khoảng vân, tức là một phần ba.

(c) Theo @eq:wfn-delta, một vòng của $\delta$ ứng với $\lambda/d = \qty{0.1841}{mrad}$. Vùng này đi từ một phần ba đến hai phần ba của góc đó, từ $\qty{0.061}{mrad}$ đến $\qty{0.123}{mrad}$. Chỗ tối đầu tiên, $\qty{0.092}{mrad}$, nằm chính giữa vùng.
:::

::: answer exr:wfn-total
(b) Khoảng 3100. (c) Một nửa.
:::

::: solution exr:wfn-total
(a) Các số hạng $P_1$ và $P_2$ không phụ thuộc $\delta$. Trung bình của số hạng thứ ba chứa
$$ \frac{1}{2\pi}\int_0^{2\pi}\cos\delta\,\mathrm{d}\delta = \frac{1}{2\pi}\left[\sin\delta\right]_0^{2\pi} = 0 . $$
Vậy trung bình của $P_{12}$ là $P_1 + P_2$.

(b) Trên những khoảng vân trọn vẹn, giao thoa chuyển electron từ chỗ này sang chỗ khác nhưng không làm thay đổi số electron. Hai khe giống nhau cho số electron gấp đôi một khe, nên một khe cho khoảng $6200/2 = 3100$.

(c) Số đếm lớn hơn tổng ở nơi $\cos\delta > 0$. Đó là nửa mỗi vòng, nên là nửa mỗi khoảng vân.
:::

::: answer exr:wfn-phase-voltage
(a) Trong ống, động năng là $E + eV_0$. Năng lượng chỉ thay đổi rất ít, nên $eV_0 = \Delta(p^2/2m_\mathrm{e}) = v\,\Delta p$, và $\Delta k = \Delta p/\hbar = eV_0/(\hbar v)$. Trên chiều dài $l$, pha tăng nhiều hơn so với khi không có ống một lượng $\Delta k\,l$. Đó chính là $\varphi$. (b) $\varphi = \pi$ đòi hỏi $V_0 = \pi\hbar v/(el) = \qty{30}{mV}$. (c) Một phần hai mươi khoảng vân ứng với $\varphi = 2\pi/20$, và muốn vậy $V_0 = \qty{3.0}{mV}$. Điện thế phải ổn định trong khoảng cỡ này suốt thời gian hình ảnh hình thành. (d) Những vết bẩn hay điện tích bám trên thành khe dễ dàng tạo ra điện thế cỡ này. Đó là một lí do để phủ một lớp vàng mỏng lên các khe như vậy: kim loại giữ cho cả bề mặt gần như cùng một điện thế.
:::

::: hint exr:wfn-phase-voltage
Số sóng $k$ trong ống khác số sóng ở ngoài thế nào? Trên chiều dài $l$, pha của sóng tăng một lượng $kl$. Hãy dùng việc $eV_0$ rất nhỏ so với $E$.
:::

::: answer exr:wfn-read-density
(b) 0,30 và 0,30. (c) $\qty{0.548}{nm^{-1/2}}$. (d) Pha.
:::

::: solution exr:wfn-read-density
(a) Cộng diện tích của ba bậc: $0{,}10 \times 1 + 0{,}30 \times 2 + 0{,}15 \times 2 = 1{,}00$.

(b) Từ 1 đến $\qty{2}{nm}$, diện tích là $0{,}30 \times 1 = 0{,}30$. Từ 2,5 đến $\qty{4}{nm}$, diện tích có hai phần, $0{,}30 \times 0{,}5 + 0{,}15 \times 1 = 0{,}30$.

(c) $|\Psi| = \sqrt{\qty{0.30}{nm^-1}} = \qty{0.548}{nm^{-1/2}}$.

(d) Mật độ chỉ cho môđun của $\Psi$. Pha có thể thay đổi từ chỗ này sang chỗ khác, và hình không cho thấy điều đó.
:::

::: answer exr:wfn-strip-scatter
(a) $287 \pm 16$. (b) Thấp hơn 2,1 độ lệch chuẩn. (c) $573 \pm 23$.
:::

::: solution exr:wfn-strip-scatter
(a) Số trông đợi là $Np = 5240 \times 0{,}0547 = 286{,}6$. Theo @eq:wfn-scatter, độ lệch chuẩn là $\sqrt{286{,}6 \times 0{,}9453} = 16{,}5$.

(b) Hiệu là $286{,}6 - 252 = 34{,}6$, tức $34{,}6/16{,}5 = 2{,}1$ độ lệch chuẩn. Trong khoảng hai mươi dải thì có một dải lệch từ hai độ lệch chuẩn trở lên. Với 50 dải trên màn, bạn nên chờ gặp vài trường hợp như thế.

(c) Số electron gấp đôi cho số trông đợi gấp đôi, 573. Độ lệch chuẩn chỉ tăng $\sqrt{2}$ lần, thành 23.
:::

::: answer exr:wfn-how-many
(a) Hai cách nghĩ khác nhau $(1 - q)p_0N$ số đếm, và độ tản mạn là khoảng $\sqrt{p_0N}$. Muốn có năm độ lệch chuẩn thì cần $N = 25/[p_0(1 - q)^2]$. (b) Khoảng 1700, 3800 và 94 000 electron. (c) Nửa giờ, một giờ và 26 giờ. (d) Bốn dải gộp lại có số đếm gấp bốn với cùng một $q$, nên bạn chỉ cần một phần tư số electron.
:::

::: hint exr:wfn-how-many
Làm theo các bước dẫn tới @eq:wfn-needed, với $p_1 = qp_0$. Ở phần (d), hãy coi bốn dải là một dải có $4p_0$ thay cho $p_0$.
:::

::: answer exr:wfn-cryo
(a) 4,5, tức 22 phần trăm. (b) Không. (c) Khoảng 500.
:::

::: solution exr:wfn-cryo
(a) Độ tản mạn là $\sqrt{20} = 4{,}5$, và $4{,}5/20 = 0{,}22$.

(b) Không. Thay đổi 5 phần trăm là một electron, trong khi số đếm tản mạn hơn bốn electron. Trong một bức ảnh, protein chìm trong nhiễu.

(c) Tổng của $M$ bức ảnh có $20M$ electron trên mỗi ô, với độ tản mạn tương đối $1/\sqrt{20M}$. Muốn được 0,01 thì cần $20M = 10^4$, nên $M = 500$. Trong thực tế, các phân tử nằm theo nhiều hướng và một số ảnh bị hỏng, nên các chương trình dùng nhiều ảnh hơn thế rất nhiều.
:::

::: answer exr:wfn-tent
(a) $N = \sqrt{3/(2b)} = \qty{0.866}{nm^{-1/2}}$. (b) $7/8 = 0{,}875$.
:::

::: solution exr:wfn-tent
(a) Hai bên giống nhau, nên
$$ \int_{-b}^{b}\left(1 - \frac{|x|}{b}\right)^2\mathrm{d}x = 2\int_0^b\left(1 - \frac{x}{b}\right)^2\mathrm{d}x = 2 \times \frac{b}{3} = \frac{2b}{3} . $$
Vậy $N = \sqrt{3/(2b)}$. Với $b = \qty{2.0}{nm}$, giá trị này là $\sqrt{\qty{0.75}{nm^-1}} = \qty{0.866}{nm^{-1/2}}$.

(b) Phần ngoài, từ $b/2$ đến $b$ ở cả hai bên, có cùng dạng nhưng bề rộng và chiều cao chỉ còn một nửa. Bình phương của nó cao bằng một phần tư và rộng bằng một nửa, nên nó chứa $1/8$. Phần trong chứa $7/8$. Tích phân từ 0 đến $b/2$ cũng cho như vậy: $1 - (1/2)^3 = 7/8$.

(c) Bạn ấy dùng $\Psi$ như thể nó là mật độ. Phép bình phương làm phần giữa cao được tính nhiều hơn, còn phần mép thấp được tính ít hơn. Vì vậy xác suất đúng của phần giữa lớn hơn.
:::

::: answer exr:wfn-behind-slits
(a) $N = 1/\sqrt{2a} = \qty{0.0898}{nm^{-1/2}}$. (b) $1/2$ với mọi $\varphi$.
:::

::: solution exr:wfn-behind-slits
(a) $|\Psi|^2$ bằng $N^2$ trên cả hai cửa, vì $|e^{i\varphi}| = 1$. Tích phân là $2aN^2 = 1$, nên $N = 1/\sqrt{2a} = 1/\sqrt{\qty{124}{nm}} = \qty{0.0898}{nm^{-1/2}}$.

(b) Xác suất là $N^2a = 1/2$. Nó không phụ thuộc $\varphi$.

(c) Ngay phía sau vách, hai sóng không chồng lên nhau. Ở mỗi chỗ, ít nhất một trong hai sóng bằng không, nên số hạng thứ ba của @eq:wfn-cross-term bằng không. Trên đường tới màn, cả hai sóng toả rộng ra. Ở đó chúng chồng lên nhau, và pha tương đối quyết định chỗ nào sáng, chỗ nào tối.
:::

::: answer exr:wfn-tails
(a) $N = \sqrt{b/\pi}$. (b) $1/2$. (c) $n > 1/2$.
:::

::: solution exr:wfn-tails
(a) Tích phân trên toàn đường thẳng là
$$ \int_{-\infty}^{\infty}\frac{\mathrm{d}x}{x^2 + b^2} = \frac{1}{b}\left[\arctan\frac{x}{b}\right]_{-\infty}^{\infty} = \frac{1}{b}\left(\frac{\pi}{2} + \frac{\pi}{2}\right) = \frac{\pi}{b} . $$
Vậy $N = \sqrt{b/\pi}$.

(b) Từ $-b$ đến $b$, dấu ngoặc bằng $\pi/4 + \pi/4 = \pi/2$, nửa của toàn bộ. Xác suất là $1/2$.

(c) Mật độ giảm như $x^{-2n}$. Tích phân của $x^{-2n}$ từ một chỗ nào đó đến $X$ gồm một số hạng tỉ lệ với $X^{1 - 2n}$ và một hằng số. Nó vẫn hữu hạn khi $X$ lớn nếu $1 - 2n < 0$, tức là nếu $n > 1/2$. Với $n = 1/2$, tích phân là một lôgarit, và nó tăng vô hạn.

(d) Một hàm sóng giảm như $|x|^{-1/4}$ thì tiến tới không, nhưng bình phương của nó giảm như $|x|^{-1/2}$. Diện tích tăng như $\sqrt{X}$, không có giới hạn.
:::

::: answer exr:wfn-beam-current
(a) $6{,}2 \times 10^9$. (b) 38 electron trên mỗi mét, cách nhau $\qty{2.6}{cm}$. (c) Không.
:::

::: solution exr:wfn-beam-current
(a) Dòng điện là điện tích đi qua trong mỗi giây, nên $R = I/e = \qty{1.0e-9}{A}/\const{e} = \qty{6.24e9}{s^-1}$.

(b) Theo @eq:wfn-beam, số electron trên mỗi mét là $R/v = 6{,}24 \times 10^9/(1{,}64 \times 10^8) = 38$. Khoảng cách trung bình là $\qty{1}{m}/38 = \qty{2.6}{cm}$.

(c) Mẫu dày $\qty{100}{nm}$, còn các electron cách nhau $\qty{2.6}{cm}$. Xác suất để một electron thứ hai cùng lúc ở trong mẫu là khoảng $10^{-7}/0{,}026 = 4 \times 10^{-6}$. Ảnh của kính hiển vi cũng được dựng lên từ từng electron riêng lẻ.
:::

::: answer exr:wfn-two-counters
(a) 0,0037. (b) 0,0036. (c) $s = 2{,}014 \pm 0{,}014$. (d) Trọng số của nó nhỏ hơn mười lần.
:::

::: solution exr:wfn-two-counters
(a) Các trọng số là $1/0{,}0038^2 = 69\,300$ và $1/0{,}0119^2 = 7060$. Trung bình là $\frac{69\,300 \times 0{,}0034 + 7060 \times 0{,}0064}{69\,300 + 7060} = 0{,}0037$.

(b) Độ lệch chuẩn là $1/\sqrt{69\,300 + 7060} = 0{,}0036$.

(c) $s - 2 = 0{,}0037/0{,}26 = 0{,}014$, và $0{,}0036/0{,}26 = 0{,}014$. Vậy $s = 2{,}014 \pm 0{,}014$. Phép bình phương cách kết quả này một độ lệch chuẩn, phù hợp với quy tắc Born.

(d) Kết quả thứ hai có độ lệch chuẩn lớn gấp ba, nên trọng số của nó nhỏ hơn mười lần. Nó chỉ kéo trung bình đi một phần mười của hiệu giữa hai kết quả.
:::

::: answer exr:wfn-eight-runs
(a) $\varepsilon = 120$. (b) 157. (c) $\kappa = 0{,}019 \pm 0{,}025$, phù hợp với không. (d) Lâu gấp khoảng 640 lần.
:::

::: solution exr:wfn-eight-runs
(a) $\varepsilon = 9330 - (4028 + 4110 + 4133) + (1040 + 1012 + 1061) - 52 = 120$.

(b) Dấu không làm thay đổi phương sai, nên cả tám phương sai đều cộng vào: tổng của mọi số đếm là 24 766. Độ lệch chuẩn là $\sqrt{24\,766} = 157$.

(c) Mỗi số hạng cặp bằng số đếm của cặp trừ hai số đếm khe đơn rồi cộng số đếm tối, vì số đếm tối đã bị trừ thừa một lần. Vậy $I_{AB} = 4028 - 1040 - 1012 + 52 = 2028$, $I_{BC} = 2089$ và $I_{AC} = 2084$. Tổng của chúng là $\delta_2 = 6201$. Khi đó $\kappa = 120/6201 = 0{,}019$, với độ lệch chuẩn $157/6201 = 0{,}025$. Số không nằm trong phạm vi một độ lệch chuẩn, nên các số đếm phù hợp với quy tắc Born.

(d) Độ tản mạn tương đối tỉ lệ nghịch với căn bậc hai của thời gian. Từ 0,0254 xuống 0,001, nó phải giảm 25,4 lần, nên thời gian tăng $25{,}4^2$ lần, khoảng 640 lần. Khi đó lớp học sẽ phải đi tìm những sai số giống nhau ở mọi vòng đo.
:::

::: answer exr:wfn-dead-time
(a) Trong một giây, máy đếm ghi được khoảng $r$ photon và bị mù trong thời gian $r\tau$. Các photon tới trong thời gian đó, một phần $r\tau$ của tất cả, bị bỏ sót. (b) Ở giữa màn, các tốc độ đếm thật là $r_1$, $4r_1$ và $9r_1$. Phần hụt trong $\varepsilon$ là $r_1^2\tau(9^2 - 3 \times 4^2 + 3 \times 1^2) = 36r_1^2\tau$, còn $\delta_2$ là khoảng $6r_1$. Vậy $\kappa = -6r_1\tau$. (c) Với $9r_1 = \qty{1.0e5}{s^-1}$, $\kappa = -6 \times 1{,}11 \times 10^4 \times 5{,}0 \times 10^{-8} = -0{,}0033$. (d) $6r_1\tau < 0{,}001$ cho $9r_1 < \qty{3.0e4}{s^-1}$.
:::

::: hint exr:wfn-dead-time
Ở giữa màn, các tốc độ đếm thật có tỉ lệ $1 : 4 : 9$. Thay $r - r^2\tau$ vào $\varepsilon$ cho từng trường hợp. Các số hạng chứa $r$ triệt tiêu, còn các số hạng chứa $r^2$ thì không.
:::

::: answer exr:wfn-read-mean
(a) $\qty{2.45}{nm}$. (b) $\langle x^2 \rangle = \qty{7.53}{nm^2}$ và $\Delta x = \qty{1.24}{nm}$. (c) Khoảng 153. (d) Không.
:::

::: solution exr:wfn-read-mean
(a) Ba bậc chứa các xác suất 0,10; 0,60 và 0,30, và điểm giữa của chúng ở 0,5; 2 và $\qty{4}{nm}$. Tổng $0{,}10 \times 0{,}5 + 0{,}60 \times 2 + 0{,}30 \times 4$ bằng 2,45, nên $\langle x \rangle = \qty{2.45}{nm}$.

(b) Trên một bậc từ $x_1$ đến $x_2$, tích phân của $x^2$ là $(x_2^3 - x_1^3)/3$. Hiệu $x_2^3 - x_1^3$ của ba bậc là 1, 26 và $\qty{98}{nm^3}$. Với các độ cao 0,10; 0,30 và $\qty{0.15}{nm^-1}$, tổng của các tích là $\qty{22.6}{nm^2}$. Một phần ba của nó là $\langle x^2 \rangle = \qty{7.53}{nm^2}$. Trừ đi $2{,}45^2 = 6{,}00$ rồi lấy căn: $\Delta x = \qty{1.24}{nm}$.

(c) Từ $\Delta x/\sqrt{N} = \qty{0.10}{nm}$ suy ra $N = (1{,}237/0{,}10)^2 = 153$.

(d) Không. Vị trí $\qty{4.4}{nm}$ nằm trong bậc cuối, nơi tìm thấy 30 phần trăm số hạt. Nó cách trung bình 1,6 độ lệch chuẩn, và một kết quả đơn lẻ nói được rất ít về trung bình.
:::

::: answer exr:wfn-exponential-mean
(a) $\langle x \rangle = 0$ và $\Delta x = b/\sqrt{2}$. (b) 0,757.
:::

::: solution exr:wfn-exponential-mean
(a) Mật độ $e^{-2|x|/b}/b$ giống nhau ở hai phía, nên nó thăng bằng ở 0. Khi đó
$$ \langle x^2 \rangle = \frac{2}{b}\int_0^{\infty} x^2e^{-2x/b}\,\mathrm{d}x = \frac{2}{b} \times \frac{b^3}{4} = \frac{b^2}{2} , $$
và $\Delta x = b/\sqrt{2}$.

(b) Xác suất để hạt ở xa tâm hơn $x$ là $e^{-2x/b}$. Với $x = b/\sqrt{2}$, nó bằng $e^{-\sqrt{2}} = 0{,}243$. Vậy 0,757 nằm bên trong.

(c) Một số ít kết quả ở xa, trong hai cái đuôi, góp rất nhiều vào $\langle x^2 \rangle$ và làm $\Delta x$ lớn. Khi đó khoảng $\pm\Delta x$ phủ được nhiều hơn phần cao ở giữa. Vậy "hai phần ba nằm trong một độ lệch chuẩn" là quy tắc của hàm Gauss, không phải của mọi mật độ.
:::

::: answer exr:wfn-marks
(a) Từ $A$ đến $B$, xác suất giảm $\qty{0.020}{fs^-1}$. Từ $B$ đến $C$, nó tăng $\qty{0.040}{fs^-1}$, và từ $C$ đến $D$, nó tăng $\qty{0.020}{fs^-1}$. (b) Nó tăng $\qty{0.040}{fs^-1}$. (c) Khoảng 0,08. (d) Tại $D$, xác suất chảy sang trái.
:::

::: solution exr:wfn-marks
(a) Lấy phần chảy vào ở mốc trái trừ phần chảy ra ở mốc phải: $0{,}030 - 0{,}050 = -0{,}020$ với đoạn từ $A$ đến $B$, $0{,}050 - 0{,}010 = 0{,}040$ với đoạn từ $B$ đến $C$, và $0{,}010 - (-0{,}010) = 0{,}020$ với đoạn từ $C$ đến $D$, đều tính bằng $\unit{fs^-1}$.

(b) Tổng của cả ba là $-0{,}020 + 0{,}040 + 0{,}020 = 0{,}040$. Hai mốc ngoài cùng cho cùng kết quả: $0{,}030 - (-0{,}010) = 0{,}040$. Các dòng tại $B$ và $C$ biến mất, vì cái gì rời đoạn này thì vào đoạn kế tiếp.

(c) Nếu các dòng không thay đổi nhiều trong thời gian này thì được $0{,}040 \times 2{,}0 = 0{,}08$.

(d) Xác suất đi qua $D$ từ phải sang trái. Vậy đoạn từ $C$ đến $D$ nhận xác suất qua cả hai đầu.
:::

::: answer exr:wfn-mirror
(a) 16 phần trăm. (b) 84 phần trăm của dòng tới. (c) $\qty{0.194}{nm}$. (d) Mật độ dao động giữa 0 và 4, còn dòng bằng không.
:::

::: solution exr:wfn-mirror
(a) Cho sóng tới có $|A| = 1$. Mật độ dao động giữa $(1 - |B|)^2$ và $(1 + |B|)^2$. Căn bậc hai của 0,36 và 1,96 là 0,6 và 1,4, nên $|B| = 0{,}4$. Phần quay lại là $|B|^2 = 0{,}16$.

(b) Theo @ex:wfn-two-way, dòng là $v(|A|^2 - |B|^2)$. Nó bằng $1 - 0{,}16 = 0{,}84$ của dòng tới. Các electron này đi qua lá kim loại hoặc ở lại trong đó.

(c) Hai sóng là $e^{ikx}$ và $e^{-ikx}$, nên pha tương đối của chúng thay đổi $2k$ trên mỗi đơn vị độ dài. Vân sáng tiếp theo cách một đoạn $\pi/k$, tức là nửa bước sóng. Với $\qty{10}{eV}$, số sóng là $k = \sqrt{2mE}/\hbar = \qty{16.2}{nm^-1}$, và $\pi/k = \qty{0.194}{nm}$.

(d) Khi đó $|B| = 1$. Mật độ dao động giữa 0 và 4, và giữa các vân có những chỗ không có electron nào. Dòng bằng không: số electron đi sang trái bằng số electron đi sang phải.
:::

::: answer exr:wfn-spreading-current
(b) Ra xa tâm ở cả hai phía, và tại tâm nó bằng không. (c) Chính vị trí $\sigma$ cũng dịch ra ngoài, nhanh bằng xác suất ở đó. (d) $\tau = \qty{17.3}{fs}$, và vận tốc là $s/\tau = \hbar/(2ms) = \Delta p/m = \qty{5.8e4}{m/s}$.
:::

::: hint exr:wfn-spreading-current
Với (a), hãy tính $\partial\rho/\partial t$ và $\partial j/\partial x$ rồi so sánh. Ở (c), một mốc chuyển động với vận tốc $u$ thì trong mỗi giây có $j - \rho u$ đi qua nó. Ở (d), $\sigma$ gần bằng $st/\tau$ khi $t$ lớn hơn $\tau$ rất nhiều.
:::

::: answer exr:wfn-squeeze
(a) $\qty{1.05e-24}{kg m/s}$ và $\qty{3.81}{eV}$. (b) $\qty{5.27e-20}{kg m/s}$ và $\qty{5.19}{MeV}$. (c) Công thức cho $\qty{9.5}{GeV}$, lớn hơn năng lượng nghỉ $\qty{0.511}{MeV}$ rất nhiều, nên nó không còn đúng. Năng lượng đúng là khoảng $\qty{99}{MeV}$.
:::

::: solution exr:wfn-squeeze
(a) Theo @eq:wfn-gaussian-dp, $\Delta p = \hbar/(2 \times \qty{0.050}{nm}) = \qty{1.05e-24}{kg m/s}$. Năng lượng $(\Delta p)^2/(2m)$ là $\qty{3.81}{eV}$, gấp bốn lần giá trị ở @ex:wfn-gaussian-energy, vì trạng thái này chỉ rộng bằng một nửa.

(b) Cũng những bước ấy, với $s = \qty{1.0}{fm}$ và khối lượng của proton, cho $\Delta p = \qty{5.27e-20}{kg m/s}$ và $\qty{5.19}{MeV}$. Năng lượng trong hạt nhân có cỡ này.

(c) Động lượng giống như ở (b), còn khối lượng nhỏ hơn 1836 lần, nên công thức cho $\qty{9.5}{GeV}$. Công thức $p^2/(2m)$ chỉ đúng với những năng lượng nhỏ hơn $mc^2$ rất nhiều. Với động lượng lớn thế này, năng lượng gần bằng $pc$, tức là $\qty{99}{MeV}$.

(d) Một electron trong hạt nhân sẽ cần năng lượng khoảng $\qty{100}{MeV}$. Các electron bay ra trong phân rã beta có nhiều nhất là vài MeV, và không có lực nào đã biết giữ được một electron có năng lượng 100 MeV. Vậy chúng được tạo ra đúng vào lúc phân rã.
:::

::: answer exr:wfn-screen-momentum
(a) $\qty{2.44e-27}{kg m/s}$ và $\qty{1.22e-27}{kg m/s}$. (b) $p_x = nh/d$ với $n$ nguyên. Năng lượng không có mặt. (c) Bằng không. (d) Trong $|\Phi|^2$.
:::

::: solution exr:wfn-screen-momentum
(a) Vân sáng ở góc $\qty{0.1841}{mrad}$, nên $p_x = p\,\theta = \qty{1.323e-23}{kg m/s} \times 1{,}841 \times 10^{-4} = \qty{2.44e-27}{kg m/s}$. Chỗ tối đầu tiên ở góc bằng một nửa và có động lượng bằng một nửa.

(b) Các vân sáng ở $\theta = n\lambda/d$, và $\lambda = h/p$. Vậy $p_x = p\,\theta = nh/d$. Động lượng của chùm biến mất khỏi công thức. Electron nhanh hơn vẫn nhận từ hai khe đúng những động lượng ngang ấy. Các góc nhỏ hơn chỉ vì động lượng hướng về phía trước lớn hơn.

(c) Hình ảnh giống nhau ở hai phía, nên trung bình bằng không.

(d) Trong $|\Psi|^2$ ngay phía sau hai khe, bạn thấy hai cái hộp, dù $\varphi$ là bao nhiêu. Các vân trên màn ở xa thì dịch theo $\varphi$, và chúng là đồ thị của $|\Phi|^2$. Mật độ động lượng cho thấy điều mà mật độ vị trí che đi, và ngược lại.
:::

::: answer exr:wfn-boost
(a) $j = (\hbar k_0/m)f^2$. (b) $\langle p \rangle = \hbar k_0$. (d) $K_0 = \qty{0.0095}{eV}$, khoảng 1 phần trăm.
:::

::: solution exr:wfn-boost
(a) Môđun của $e^{ik_0x}$ là 1, nên $|\Psi|^2 = f^2$. Góc của mũi tên là $k_0x$, và @eq:wfn-current-phase cho $j = (\hbar k_0/m)f^2$.

(b) Định luật thứ nhất của @eq:wfn-ehrenfest đến từ $\langle p \rangle = m\int j\,\mathrm{d}x$. Với $\int f^2\,\mathrm{d}x = 1$, nó bằng $\hbar k_0$.

(c) Đạo hàm là $\partial\Psi/\partial x = (f' + ik_0f)\,e^{ik_0x}$. Vì $f$ là hàm thực, bình phương môđun của nó là $f'^2 + k_0^2f^2$. Thay vào @eq:wfn-kinetic. Số hạng thứ nhất cho $K_0$, và số hạng thứ hai cho $\hbar^2k_0^2/(2m)$.

(d) Với hàm Gauss, $K_0 = \hbar^2/(8ms^2)$, theo @eq:wfn-gaussian-dp. Với một electron có $s = \qty{1.0}{nm}$, nó bằng $\qty{0.0095}{eV}$, một phần trăm của giá trị ở @ex:wfn-gaussian-energy. Năng lượng trung bình là $\qty{1.01}{eV}$, và $K_0$ chiếm khoảng 1 phần trăm của nó.
:::

::: answer exr:wfn-neutron-fall
(a) $\qty{15.9}{cm}$. (b) $\Delta x = \qty{5.7}{mm}$. (c) Không. (d) Đến $\qty{0.057}{mm}$.
:::

::: solution exr:wfn-neutron-fall
(a) Chuyến bay kéo dài $t = 180/1000 = \qty{0.180}{s}$. Lực không đổi, nên tâm rơi như một hòn đá, $\frac12gt^2 = \qty{0.159}{m}$.

(b) Độ tản mạn động lượng là $\Delta p = \hbar/(2s)$, và nó cho những vận tốc tản mạn một lượng $\hbar/(2ms) = \qty{0.0315}{m/s}$. Sau $\qty{0.180}{s}$, quãng ấy thành $\qty{5.7}{mm}$. Bề rộng ban đầu $\qty{1.0}{\micro m}$ không còn đáng kể.

(c) Không. Theo @eq:wfn-ehrenfest, tâm chịu lực trung bình $-mg$, dù bó sóng rộng đến đâu.

(d) Trung bình của $N$ kết quả tản mạn một lượng $\Delta x/\sqrt{N} = \qty{5.7}{mm}/100 = \qty{0.057}{mm}$. Nó nhỏ hơn một phần nghìn của quãng rơi. Trong thí nghiệm thật, kích thước của chùm và hướng bay của các neutron ảnh hưởng nhiều hơn hẳn.
:::

::: answer exr:wfn-quartic
(b) $\Delta x$ nhiều nhất là $0{,}058\,X$. (c) Hai lực bằng nhau với mọi bề rộng. (d) Bằng không.
:::

::: hint exr:wfn-quartic
Viết $x = X + u$, trong đó $u$ là khoảng cách tính từ tâm. Với một bó sóng đối xứng, $\langle u \rangle = \langle u^3 \rangle = 0$, và $\langle u^2 \rangle = (\Delta x)^2$.
:::

::: answer exr:wfn-lab-data
(a) $d = \qty{0.20}{mm}$, và mẩu giấy dày $\qty{0.10}{mm}$. (b) $\qty{0.040}{mm}$. (c) Chín. (d) 44,3 lux ở tâm và 0,5 lux ở chỗ tối.
:::

::: solution exr:wfn-lab-data
(a) Từ vân thứ ba phía trên đến vân thứ ba phía dưới có sáu khoảng vân, nên một khoảng vân là $82/6 = \qty{13.7}{mm}$. Khi đó $d = \lambda L/\qty{13.7}{mm} = \qty{0.20}{mm}$. Một lưỡi dao chiếm $\qty{0.10}{mm}$, và mẩu giấy chiếm $\qty{0.10}{mm}$ còn lại.

(b) Vệt sáng của một khe kết thúc ở góc $\lambda/a$, nên $a = \lambda L/\qty{68}{mm} = \qty{0.040}{mm}$.

(c) Ở mỗi phía, vệt sáng kết thúc sau $68/13{,}7 = 5{,}0$ khoảng vân. Vân sáng thứ năm rơi đúng vào đầu tối của vệt nên không hiện ra. Vậy bạn thấy vân trung tâm và bốn vân ở mỗi phía, tất cả là chín.

(d) Trước hết hãy trừ số đọc tối: còn 9,8 và 12,2 lux. Các biên độ là căn bậc hai, 3,130 và 3,493. Khi cùng pha, chúng cho $(3{,}130 + 3{,}493)^2 = 43{,}9$, và cảm biến chỉ thêm 0,4, tức là 44,3 lux. Khi ngược pha, chúng cho $(3{,}493 - 3{,}130)^2 = 0{,}1$, và cảm biến chỉ 0,5 lux. Lỗ trước cảm biến lấy trung bình một chút, nên số đọc thật sẽ bớt chênh lệch hơn.
:::
