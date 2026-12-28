---
title: Lời giải
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/solutions.md
source_hash: "8940d11d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tnl-step
1. Các động năng là 2,0 và $\qty{0.5}{eV}$, nên $k_2/k_1 = 1/2$. Khi đó $R = (1/3)^2 = 1/9$ và $T = 8/9$.
2. Trên mỗi mét phía sau bậc có nhiều electron hơn, nhưng chúng bay chậm bằng một nửa. Mỗi giây có $\frac{16}{9} \times \frac12 = \frac89$ số hạt đi tới qua được. Phải so dòng, chứ không phải so mật độ.
3. Các động năng là 0,50 và $\qty{4.5}{eV}$, nên $k_2/k_1 = 3$ và $R = (2/4)^2 = 0{,}25$. Bước sóng ở phía trước là $\qty{1.7}{nm}$. Với sóng như thế, một chỗ tụt xuống trải trên $\qty{5}{nm}$ là thoải, và hầu như không có gì quay về.
:::

::: answer chk:tnl-under-the-step
1. Chúng ở dưới đỉnh $\qty{1.0}{eV}$, nên độ sâu lại là $\qty{0.098}{nm}$. Tại mép, mật độ bằng $4E/U_0 = 3{,}0$ lần $|A|^2$ (@eq:tnl-edge).
2. Khi nó nhỏ. Ở gần đỉnh, $4E/U_0$ gần bằng 4. Còn độ sâu $1/(2\kappa)$ thì lớn lên không giới hạn khi $E$ tiến gần đến $U_0$.
3. Electron nào đi vào rồi cũng ra, như quả bóng ném lên rồi cũng rơi xuống. Ở mỗi thời điểm đều có một số hạt ở bên trong. $R$ đếm xem cuối cùng có bao nhiêu hạt trở về, còn mật độ cho biết chúng ở đâu trên đường đi. Hai con số trả lời hai câu hỏi khác nhau.
:::

::: answer chk:tnl-barrier
1. $e^{-2\kappa\,\Delta a} = 1/10$, nên $\Delta a = \ln 10/(2\kappa) = 2{,}303/\qty{10.25}{nm^{-1}} = \qty{0.225}{nm}$.
2. $T = 0{,}15^2 = 0{,}0225$, vì tốc độ ở hai bên như nhau. Các electron vẫn có $\qty{0.80}{eV}$.
3. Số electron đi ra không thể nhiều hơn số đi vào, nên $T$ không bao giờ lớn hơn 1. Công thức gọn cần một rào dày, mà ở đây $\kappa a$ chỉ bằng 0,5. Với $4E(U_0 - E) = U_0^2$, giá trị chính xác là $1/(1 + \sinh^2 0{,}5) = 1/1{,}272 = 0{,}79$.
:::

::: answer chk:tnl-resonances
1. $h^2/(8ma^2) = 0{,}376/0{,}25^2 = \qty{6.02}{eV}$, nên năng lượng là $2{,}0 + 6{,}0 = \qty{8.0}{eV}$.
2. Với bóng, $0{,}10/(2 - 0{,}10) = 0{,}053$. Với sóng, tất cả có thể đi qua, $T = 1$, ở một năng lượng khớp với một mức nằm giữa hai rào.
3. Giảm. Giếng phải chứa vừa một số nguyên nửa sóng. Nếu giếng rộng hơn thì sóng ở bên trong được phép dài hơn, và sóng dài hơn có ít năng lượng hơn.
:::

::: answer chk:tnl-any-barrier
1. Ngọn đồi tròn. Số mũ của nó bằng $\pi/4$ của 20, tức là 15,7. Nó cho số hạt đi qua nhiều hơn $e^{4{,}3}$, khoảng 70 lần.
2. $\kappa$ tỉ lệ với căn bậc hai của khối lượng, nên nó lớn gấp đôi ở mọi chỗ, và $G$ cũng vậy. $T$ được bình phương lên, thành $10^{-8}$.
3. Phần đồi nằm trên mức năng lượng mới thấp hơn, nên ở mỗi chỗ $\kappa$ đều nhỏ hơn. Hai điểm quay lui cũng xích lại gần nhau, nên đường đi ngắn hơn.
:::

::: answer chk:tnl-alpha
1. Số hạng thứ nhất là $3{,}93 \times 88/\sqrt{4{,}08} = 171$. Nó giảm nửa phần trăm, tức là 0,85. Chu kì bán rã giảm $e^{0{,}85} = 2{,}3$ lần.
2. $4{,}5 \times 10^9$ năm là $\qty{1.42e17}{s}$. Mỗi giây có $7{,}9 \times 10^{20}$ lần gõ cửa, nên tất cả là $1{,}1 \times 10^{38}$ lần, và chưa lần nào thành công.
3. Không. Ngọn đồi và năng lượng $Q$ là của hạt nhân. Cái lạnh chỉ làm cả nguyên tử chuyển động chậm lại, và năng lượng của chuyển động ấy nhỏ hơn $Q$ khoảng một trăm triệu lần.
:::

::: answer chk:tnl-microscope
1. $\kappa = \qty{10.25}{nm^{-1}}$, và $e^{-2\kappa\,\Delta s} = 1/2$ cho $\Delta s = 0{,}693/20{,}5 = \qty{0.034}{nm}$.
2. Điện áp gấp đôi thì dòng điện gấp đôi. Khe rộng thêm $\qty{0.5}{nm}$ thì dòng điện nhân với $e^{-10{,}87} = 2 \times 10^{-5}$.
3. Trong sợi dây nóng, một số electron có đủ năng lượng để vượt qua đỉnh rào. Trong phát xạ trường, kim loại nguội, và electron đi xuyên qua rào, vì điện trường đã làm rào mỏng đi.
:::

::: answer chk:tnl-packets
1. Bằng không. Chỉ có một electron, và người ta đã tìm thấy nó ở phía trước. Bó sóng ở sau rào không còn mô tả gì nữa.
2. Trung bình của cả hai bó sóng vẫn như cũ: $1{,}004 = 0{,}171 \times 1{,}028 + 0{,}829\,E'$. Vậy $E' = \qty{0.999}{eV}$.
3. Bó sóng này dài hơn nhiều, nên các năng lượng của nó nằm sát nhau. $T$ bằng giá trị của chùm hạt, 0,169, và năng lượng trung bình vẫn là $\qty{1.00}{eV}$.
:::

::: answer chk:tnl-lab
1. Khe phải mở ra từ từ, để nó vẫn hẹp hơn một micrômét trên một bề rộng mà mắt bạn thấy được. Thấu kính $f = \qty{5}{cm}$ cong hơn 20 lần. Vết tối sẽ nhỏ đi $\sqrt{20} = 4{,}5$ lần, chỉ còn $\qty{0.2}{mm}$.
2. Bằng không. Nếu mép vết không đổi theo màu thì ở đó không có cái đuôi nào vượt qua không khí. Hoặc hai mặt kính bị ép sát vào nhau, hoặc khe chứa đầy một chất lỏng.
3. Góc tới lớn hơn góc giới hạn, cũng như $E$ thấp hơn $U_0$: trong khe có một cái đuôi và không có sóng nào chạy. Khe $d$ đóng vai trò của bề rộng $a$.
:::

## Một bậc thế năng

::: answer exr:tnl-both-ways
(a) Các động năng là 4,0 và $\qty{1.0}{eV}$, nên $k_2/k_1 = 1/2$. $R = 1/9$, $T = 8/9$, $|C|^2/|A|^2 = (4/3)^2 = 16/9$. (b) Bây giờ $k_2/k_1 = 2$. $R = 1/9$, $T = 8/9$, $|C|^2/|A|^2 = (2/3)^2 = 4/9$. (c) $R$ và $T$ so sánh các dòng, và chúng không đổi khi bạn đổi chỗ $k_1$ và $k_2$. $|C|^2/|A|^2$ so sánh các mật độ. Sau bậc lên, electron đi chậm và ở sát nhau, còn sau bậc xuống, chúng đi nhanh và cách xa nhau.
:::

::: solution exr:tnl-both-ways
Để thử lại, hãy nhân mật độ với tỉ số của hai tốc độ. Lên: $\frac{16}{9} \times \frac12 = \frac89$. Xuống: $\frac49 \times 2 = \frac89$. Tính từ sàn thấp hơn, cả hai phần của bài đều có cùng năng lượng $E$. Với cùng một cặp miền và cùng một năng lượng, đi chiều nào cũng dễ như nhau. Điều này đúng cho mọi thế năng trên đường thẳng, chứ không riêng gì một bậc.
:::

::: answer exr:tnl-stripes
(a) Mật độ đi từ 0,36 đến 1,96, tính theo đơn vị $\qty{1e6}{m^{-1}}$. Các căn bậc hai là $|A| - |B| = 0{,}6$ và $|A| + |B| = 1{,}4$, tính theo đơn vị $\qty{1e3}{m^{-1/2}}$. Vậy $|A| = 1{,}0$ và $|B| = 0{,}4$. (b) $R = 0{,}4^2/1{,}0^2 = 0{,}16$. (c) Các vân cách nhau $\qty{0.50}{nm}$, bằng nửa bước sóng. Vậy $\lambda = \qty{1.0}{nm}$ và $E = 0{,}0381 \times (2\pi/1{,}0)^2 = \qty{1.50}{eV}$. (d) Một bậc lên, cao $\qty{1.23}{eV}$.
:::

::: solution exr:tnl-stripes
Ở câu (d), hãy nhìn ngay tại mép. Ở đó mật độ lớn nhất, nên $B/A$ dương: $B/A = +0{,}4$. Theo @eq:tnl-step-amplitudes, $k_1 > k_2$, và đây là một bậc lên. Với $k_2/k_1 = (1 - 0{,}4)/(1 + 0{,}4) = 0{,}429$, động năng ở sau mép là $0{,}429^2 \times 1{,}50 = \qty{0.28}{eV}$. Phần còn lại, $\qty{1.23}{eV}$, là độ cao của bậc. Một bậc cao hơn $E$ sẽ trả về tất cả, và khi đó các chỗ thấp nhất của mật độ phải xuống đến không.
:::

::: answer exr:tnl-half
(a) $k_2/k_1 = (\sqrt2 - 1)/(\sqrt2 + 1) = 0{,}172$. (b) $E/U_0 = 1{,}030$. (c) Khi $U_0/E$ nhỏ, $k_2/k_1 = \sqrt{1 - U_0/E} \approx 1 - U_0/(2E)$. Khi đó $k_1 - k_2 \approx k_1U_0/(2E)$ và $k_1 + k_2 \approx 2k_1$. Tỉ số của chúng là $U_0/(4E)$. (d) Công thức gần đúng cho 0,00063 và công thức chính xác cho 0,00069, vậy nó nhỏ hơn 10 %.
:::

::: solution exr:tnl-half
Ở câu (a), $R = 1/2$ nghĩa là $(k_1 - k_2)/(k_1 + k_2) = 1/\sqrt2$. Ở câu (b), $k_2^2/k_1^2 = 1 - U_0/E = 0{,}0294$, nên $E/U_0 = 1/0{,}9706 = 1{,}030$. Các electron chỉ được ở trên đỉnh bậc 3 %. Cao hơn một chút là phần lớn chúng đi tiếp. Muốn chia đôi chùm hạt theo cách này, bạn cần những electron có năng lượng thật xác định.
:::

::: answer exr:tnl-neon
(a) $\lambda = h/(mv) = \qty{2.0e-5}{m} = \qty{20}{\micro m}$, và $K = \frac12mv^2 = \qty{1.68e-32}{J} = \qty{1.05e-13}{eV}$. (b) $\sqrt{0{,}30} = 0{,}548$, nên $k_2/k_1 = 1{,}548/0{,}452 = 3{,}42$. Động năng ở sau bậc bằng $3{,}42^2 = 11{,}7$ lần $K$, và bậc lớn $10{,}7K = \qty{1.1e-12}{eV}$. (c) $k_1/k_2 = \sqrt{1{,}05 \times 10^{-13}/0{,}10} = 1{,}0 \times 10^{-6}$. Khi đó $R \approx 1 - 4k_1/k_2$, chỉ kém 1 có $4 \times 10^{-6}$. (d) Bậc này không dựng đứng, ngay cả với một sóng $\qty{20}{\micro m}$. Thế năng tụt xuống trên một đoạn dài, và chỉ một phần của sóng quay về.
:::

::: solution exr:tnl-neon
Ở câu (c), hãy viết $R = \left(\frac{1 - s}{1 + s}\right)^2$ với số nhỏ $s = k_1/k_2$. Khi $s$ nhỏ, nó bằng $1 - 4s$. Lực hút giữa nguyên tử và bề mặt với ra xa, và yếu dần theo khoảng cách. Nguyên tử đến càng chậm thì sóng của nó càng dài, và với nó, cùng một chỗ tụt ấy lại dốc hơn. Vậy $R$ phải tăng khi tốc độ tiến đến không. Thí nghiệm đã tìm thấy đúng điều đó [@shimizu2001].
:::

## Một bậc quá cao

::: answer exr:tnl-metal-tail
(a) $\kappa = 5{,}123\sqrt{4{,}5} = \qty{10.9}{nm^{-1}}$, nên $1/(2\kappa) = \qty{0.0460}{nm}$. (b) $e^{-2\kappa x} = 10^{-6}$ cho $x = 13{,}82 \times 0{,}0460 = \qty{0.64}{nm}$. (c) Đó chỉ là hai hay ba khoảng cách nguyên tử. Một miếng kim loại thứ hai phải đến gần hơn một nanômét mới bắt được vài electron trong số này.
:::

::: solution exr:tnl-metal-tail
$\ln 10^6 = 13{,}82$. Nhờ những electron ở bên ngoài này mà kính hiển vi đường hầm hoạt động được, và cũng vì chúng mà đầu dò của nó phải được dịch chuyển thật cẩn thận. Mỗi lần giảm mười lần ứng với khoảng cách $2{,}303 \times 0{,}0460 = \qty{0.106}{nm}$. Mục 7 sẽ trở lại với con số này.
:::

::: hint exr:tnl-well-again
Trong một vòng, sóng đi ngang giếng hai lần và phản xạ hai lần.
:::

::: answer exr:tnl-well-again
(a) $2ka - 4\theta$. (b) Pha ấy phải là một bội của $2\pi$, nên $ka - 2\theta = (n - 1)\pi$ với $n = 1, 2, 3, \dots$ (c) $\cos\theta = k/\sqrt{k^2 + \kappa^2} = z/z_0$. Khi đó $z = (n - 1)\frac\pi2 + \arccos\frac{z}{z_0} = \frac{n\pi}{2} - \arcsin\frac{z}{z_0}$.
:::

::: solution exr:tnl-well-again
Tổng các bình phương là $k^2 + \kappa^2 = 2mU_0/\hbar^2$, và nửa bề rộng nhân với căn bậc hai của nó là $z_0$ (@eq:sst-circle). Ở câu (c), ta đã dùng $\arccos u = \frac\pi2 - \arcsin u$. Mức đầu tiên có $n = 1$, vì $\theta$ nằm giữa 0 và $\pi/2$ và pha của sóng phải tăng một góc dương. Trong hộp có vách cứng, $\theta = \pi/2$ ở mọi năng lượng, và $ka = n\pi$. Chương 2 khớp bốn biên độ, còn ở đây ta theo sóng đi một vòng. Hai cách ấy nói cùng một điều: sóng phải khớp với chính nó.
:::

::: hint exr:tnl-delay
Ở câu (a), $k_1$ cũng phụ thuộc $E$. Từ $E = \hbar^2k_1^2/(2m)$, bạn được $\mathrm{d}k_1/\mathrm{d}E = 1/(\hbar v)$.
:::

::: answer exr:tnl-delay
(a) Đạo hàm của pha theo $E$ là $-2\,\frac{\mathrm{d}\theta}{\mathrm{d}E} - \frac{x}{\hbar v} - \frac t\hbar$. Nó bằng không khi $x = -v(t - \tau)$ với $\tau = -2\hbar\,\mathrm{d}\theta/\mathrm{d}E$. (b) $\cos\theta = k_1/\sqrt{k_1^2 + \kappa^2} = \sqrt{E/U_0}$. Lấy đạo hàm, ta được $\mathrm{d}\theta/\mathrm{d}E = -1/\big(2\sqrt{E(U_0 - E)}\big)$, và từ đó có @eq:tnl-delay. (c) $\frac{2}{\kappa v} = \frac{2m}{\hbar\kappa k_1} = \frac{\hbar}{\sqrt{E(U_0 - E)}}$. (d) Khi $E \to 0$, electron đi chậm, và quãng đường ngắn cũng mất nhiều thời gian. Khi $E \to U_0$, nó vào càng lúc càng sâu.
:::

::: solution exr:tnl-delay
Ở câu (b), hãy lấy đạo hàm hai vế của $\cos\theta = \sqrt{E/U_0}$. Vế trái cho $-\sin\theta\,\frac{\mathrm{d}\theta}{\mathrm{d}E}$ và vế phải cho $\frac{1}{2\sqrt{EU_0}}$. Với $\sin\theta = \sqrt{(U_0 - E)/U_0}$, ta có kết quả. Ở câu (c), hãy dùng $\hbar k_1 = \sqrt{2mE}$ và $\hbar\kappa = \sqrt{2m(U_0 - E)}$, để có $k_1\kappa = 2m\sqrt{E(U_0 - E)}/\hbar^2$. Thời gian $\tau$ so sánh bó sóng này với một bó sóng quay lại ngay tại mép. Đặt một chiếc đồng hồ trong vùng cấm lại là chuyện khác, và Mục 8 nói thêm về điều đó. Độ trễ này chỉ có nghĩa với những bó sóng dài. Một bó sóng ngắn chứa nhiều năng lượng, và mỗi phần của nó có một độ trễ riêng.
:::

## Rào vuông

::: answer exr:tnl-width
(a) Từ 0,025 ở $\qty{0.3}{nm}$ xuống $8 \times 10^{-6}$ ở $\qty{0.8}{nm}$ là 3,5 luỹ thừa của mười. Vậy mỗi luỹ thừa của mười cần $\qty{0.14}{nm}$. (b) $2\kappa = 2{,}303/0{,}142 = \qty{16.2}{nm^{-1}}$, nên $\kappa = \qty{8.1}{nm^{-1}}$ và $U_0 - E = 0{,}0381 \times 8{,}1^2 = \qty{2.5}{eV}$. (c) Khoảng 3,3. Các giá trị $E = \qty{1.0}{eV}$ và $U_0 = \qty{3.5}{eV}$ phù hợp, và $E = \qty{6.3}{eV}$ và $U_0 = \qty{8.8}{eV}$ cũng phù hợp. (d) Không. Ở bề dày này, công thức gọn cho 1,45, còn $T$ thật thì nhỏ hơn 1.
:::

::: solution exr:tnl-width
Ở câu (c), $0{,}025 \times e^{16{,}2 \times 0{,}3} = 3{,}2$, và con số chính xác là 3,27. Bây giờ giải $16u(1 - u) = 3{,}27$ với $u = E/U_0$. Hai nghiệm là $u = 0{,}286$ và 0,714. Với $U_0 - E = \qty{2.5}{eV}$, chúng cho hai cặp giá trị ấy. Các điểm đo ở một năng lượng không chọn được cặp nào đúng, còn một phép đo thứ hai với electron khác thì chọn được. Thừa số đứng trước đọc ra không chắc: một sai số nhỏ của độ dốc trở thành sai số lớn tại $a = 0$. Đồ thị như thế này đo tốt nhất là độ dốc.
:::

::: answer exr:tnl-hydrogen
(a) $\kappa = 5{,}123 \times \sqrt{1836 \times 0{,}40} = \qty{139}{nm^{-1}}$ và $2\kappa a = 13{,}9$. Vậy $e^{-2\kappa a} = 9{,}3 \times 10^{-7}$. (b) Khoảng $10^8$ lần mỗi giây. (c) $2\kappa a$ tăng $\sqrt2$ lần, lên 19,6, và $e^{-19{,}6} = 3{,}0 \times 10^{-9}$. Nó nhỏ hơn 310 lần. (d) So sánh tốc độ phản ứng với hiđrô thường và với đơteri. Nếu hạt vượt qua đỉnh rào nhờ nhiệt thì hai tốc độ khác nhau ít hơn nhiều.
:::

::: solution exr:tnl-hydrogen
Về mặt hoá học, hai hạt như nhau, vì các electron thấy cùng một điện tích. Chỉ có khối lượng khác. Vậy nếu tỉ số của hai tốc độ lớn, đó là dấu hiệu của hiệu ứng đường hầm. Phép thử thứ hai là nhiệt độ. Một phản ứng cần nhiệt để nâng hạt qua rào thì chậm hẳn khi trời lạnh, còn hiệu ứng đường hầm vẫn tiếp tục. Rào vuông của ta là một mô hình thô, và các con số chỉ cho bậc độ lớn. Chỉ cần bề dày là $\qty{0.045}{nm}$ thay cho 0,050, kết quả ở (b) đã lớn gấp bốn.
:::

::: answer exr:tnl-top
(a) Khi $\kappa a$ nhỏ, $\sinh^2\kappa a \approx \kappa^2a^2 = 2m(U_0 - E)a^2/\hbar^2$. Hiệu $U_0 - E$ mất đi, và với $E = U_0$, số hạng thứ hai là $mU_0a^2/(2\hbar^2) = z_0^2$. (b) $z_0 = \frac12 \times 0{,}50 \times 5{,}123 \times \sqrt2 = 1{,}81$, nên $T = 1/(1 + 3{,}28) = 0{,}23$. (c) Muốn $z_0 = 1$ thì $a = 2/(5{,}123\sqrt2) = \qty{0.276}{nm}$. (d) Nó là một đường thẳng, vì $\psi'' = 0$.
:::

::: solution exr:tnl-top
Nói chính xác hơn, phần thực và phần ảo của $\psi$ đều là đường thẳng. Với sóng $\psi_ae^{ik_1(x - a)}$ ở sau rào, nghiệm trong rào là $\psi_a[1 + ik_1(x - a)]$. Tại mép trước, độ lớn của nó là $|\psi_a|\sqrt{1 + k_1^2a^2}$. Bạn có thể khớp ở đó, và đó là cách thứ hai để có (a). Một quả bóng đến với đúng năng lượng của đỉnh thì bò lên chậm dần và không bao giờ tới nơi. Sóng không để ý gì đến trường hợp đặc biệt ấy. $T$ đi qua $E = U_0$ một cách trơn tru, như @fig:tnl-clear cho thấy.
:::

::: hint exr:tnl-sheet
Ở câu (a), trước hết hãy chứng tỏ rằng $\kappa a$ tiến đến không dù $U_0$ tiến đến vô hạn. Ở câu (c), hãy dùng @eq:sst-tise trên bề dày của rào mỏng.
:::

::: answer exr:tnl-sheet
(a) $\kappa^2a^2 \approx 2mU_0a^2/\hbar^2 = 2mSa/\hbar^2$ tiến đến không cùng với $a$. Vậy $\sinh^2\kappa a \approx 2mU_0a^2/\hbar^2$, và số hạng thứ hai của @eq:tnl-barrier là $\frac{U_0^2}{4EU_0} \cdot \frac{2mU_0a^2}{\hbar^2} = \frac{mS^2}{2\hbar^2E}$. (b) $T = 1/(1 + 6{,}56) = 0{,}13$. (c) Xem lời giải. (d) Trong $T$ thì không có gì: nó chỉ chứa $S^2$.
:::

::: solution exr:tnl-sheet
(b) $mS^2/(2\hbar^2E) = S^2/(4 \times 0{,}0381 \times E) = 1/0{,}1524 = 6{,}56$. (c) Trong rào mỏng, $\psi'' = 2m(U_0 - E)\psi/\hbar^2$. Qua bề dày nhỏ $a$, độ dốc thay đổi $2mU_0a\,\psi(0)/\hbar^2$, còn phần chứa $E$ mất đi cùng với $a$. Bây giờ khớp hai phía: $A + B = F$ và $ik_1F - ik_1(A - B) = (2mS/\hbar^2)F$. Đặt $B = F - A$ vào phương trình thứ hai. Nó cho $A/F = 1 + imS/(\hbar^2k_1)$, và $|A/F|^2 = 1 + m^2S^2/(\hbar^4k_1^2)$. Với $\hbar^2k_1^2 = 2mE$, đó chính là (a). (d) $R$ và $T$ như nhau, dù tờ giấy đẩy hay hút. Khác nhau ở chỗ giếng mỏng còn có thêm một trạng thái liên kết (@eq:sst-shallow).
:::

## Khi rào trong suốt như thuỷ tinh

::: answer exr:tnl-windows
(a) $h^2/(8ma^2) = \qty{0.376}{eV}$, nên $E_n = 2{,}0 + 0{,}376n^2$: 2,38; 3,50 và $\qty{5.38}{eV}$. (b) $\qty{3.50}{eV}$. Ở đó, $\qty{0.50}{nm}$ chứa vừa một nửa sóng, nên $\qty{1.0}{nm}$ chứa vừa hai. (c) Ở trong rào, các electron có động năng $\qty{0.50}{eV}$ và bước sóng $\qty{1.73}{nm}$. Rào phải dày $\qty{0.87}{nm}$, hoặc một bội của bề dày ấy.
:::

::: solution exr:tnl-windows
Mọi năng lượng trong suốt của rào hẹp cũng là của rào rộng, ứng với $n$ chẵn. Ở câu (c), bạn có thể dùng $E - U_0 = 0{,}376/a^2$ với $a$ tính bằng nanômét, và được $a = \sqrt{0{,}376/0{,}50} = \qty{0.867}{nm}$. Không có rào thì mọi electron cũng đi qua. Nhưng rào không phải là không có tác dụng gì: sóng ở sau rào có một pha khác.
:::

::: hint exr:tnl-coat
Cả hai mép đều là bậc lên. Hai sóng phản xạ có dấu thế nào?
:::

::: answer exr:tnl-coat
(a) $\frac{k_1 - k_\mathrm{m}}{k_1 + k_\mathrm{m}} = \frac{k_\mathrm{m} - k_2}{k_\mathrm{m} + k_2}$ cho $k_\mathrm{m}^2 = k_1k_2$. (b) Hai sóng cùng dấu, nên sóng thứ hai phải đi thêm nửa bước sóng. Lớp dày một phần tư bước sóng, $a = \pi/(2k_\mathrm{m})$. (c) $k_\mathrm{m}^2$ tỉ lệ với động năng, nên $1{,}5 - U_\mathrm{m} = \sqrt{1{,}5 \times 0{,}5} = 0{,}866$. Vậy $U_\mathrm{m} = \qty{0.634}{eV}$, $k_\mathrm{m} = \qty{4.77}{nm^{-1}}$ và $a = \qty{0.329}{nm}$. (d) Không. Ở một năng lượng khác, cả độ lớn lẫn pha đều không khớp.
:::

::: solution exr:tnl-coat
Hãy viết (a) với $s = k_1/k_\mathrm{m}$ và $u = k_\mathrm{m}/k_2$. Khi đó hai vế có dạng $(s - 1)/(s + 1)$ và $(u - 1)/(u + 1)$, và chúng chỉ bằng nhau khi $s = u$. Ta đã bỏ qua những sóng đi qua đi lại trong lớp nhiều hơn một lần. Nếu bạn cộng tất cả chúng vào, kết quả vẫn thế: $R$ bằng không một cách chính xác. Đó là quy tắc của lớp phủ thấu kính, có chiết suất phải bằng căn bậc hai của chiết suất thuỷ tinh (@eq:ifr-coating-r). Ở đó cũng vậy, lớp phủ chỉ đúng cho một màu.
:::

::: answer exr:tnl-argon
(a) Giếng chứa vừa các nửa sóng nếu $E + U_0 = 0{,}376n^2/0{,}40^2 = 2{,}35n^2$, tính bằng electronvôn. Vậy $U_0 = \qty{2.10}{eV}$ với $n = 1$ và $\qty{9.15}{eV}$ với $n = 2$. (b) Với $k_2 = 5{,}123\sqrt{3{,}10} = \qty{9.02}{nm^{-1}}$, $\sin k_2a = -0{,}449$. Số hạng thứ hai là $\frac{2{,}10^2}{4 \times 1{,}0 \times 3{,}10} \times 0{,}202 = 0{,}072$, và $T = 0{,}93$. (c) Với số $n$ tiếp theo: $4 \times 2{,}35 - 2{,}10 = \qty{7.3}{eV}$ và $9 \times 2{,}35 - 9{,}15 = \qty{12.0}{eV}$. (d) Nguyên tử thì tròn và không có mép dựng đứng, và electron có thể đi qua ở bên cạnh nó.
:::

::: solution exr:tnl-argon
Một năng lượng trong suốt không xác định được độ sâu, vì mỗi số nguyên nửa sóng lại cho một giếng khác. Đó là cái bẫy thường gặp khi ta khớp một mô hình với một con số duy nhất. Ngay cả khi độ sâu đúng, mô hình cũng không trả lời được câu hỏi tiếp theo: đối với chùm hạt, nguyên tử có vẻ lớn bao nhiêu? Trên đường thẳng, electron nào cũng gặp nguyên tử. Trong không gian, phần lớn chúng đi qua ở bên cạnh, và sóng tán xạ toả ra mọi hướng.
:::

::: answer exr:tnl-peaks
(a) 0,068 và $\qty{0.275}{eV}$. (b) Tỉ số là 4,0. Trong hộp, $E_2/E_1 = 4$. (c) Với $0{,}376/0{,}067 = \qty{5.61}{eV.nm^2}$, $a = \sqrt{5{,}61/0{,}068} = \qty{9.1}{nm}$. (d) Ở năng lượng này, $\kappa = 5{,}123\sqrt{0{,}067 \times 0{,}232} = \qty{0.64}{nm^{-1}}$, nên $1/\kappa = \qty{1.57}{nm}$. Khe rộng $9{,}1 - 3{,}1 = \qty{6.0}{nm}$. (e) Ở gần đỉnh rào, $\kappa$ nhỏ. Sóng rò ra ngoài nhanh, và nó không tích lại được thành một đỉnh nhọn.
:::

::: solution exr:tnl-peaks
Hình được tính với khe $\qty{6.0}{nm}$, nên ước lượng này là tốt. Với đỉnh thứ hai, cách sửa ấy không dùng được: ở đó $1/\kappa = \qty{4.8}{nm}$, lớn hơn cả bề dày của rào. Tỉ số gần bằng 4 đến thế chỉ là tình cờ. Các mức của giếng hữu hạn nằm gần nhau hơn các mức của hộp, nhưng đỉnh thứ hai không còn được một bức tường dày giữ lại nữa. Ở câu (e), bạn cũng có thể nghĩ theo thời gian. Đỉnh hẹp thuộc về một electron ở lâu trong khe, còn đỉnh rộng thuộc về một electron chẳng mấy chốc đã đi.
:::

## Rào có hình dạng bất kì

::: hint exr:tnl-tent
Phần lều nằm trên mức năng lượng $E$ lại là một chiếc lều, có nửa bề rộng $c$. Vì nó đối xứng, bạn chỉ cần tính một bên.
:::

::: answer exr:tnl-tent
(a) Xem lời giải. (b) Tính theo $\kappa_\mathrm{m}c$, số mũ là 4 với chiếc hộp, $\pi = 3{,}14$ với ngọn đồi tròn và $8/3 = 2{,}67$ với chiếc lều. Vậy chiếc lều cho nhiều hạt đi qua nhất. (c) $c = \qty{0.50}{nm}$ và $\kappa_\mathrm{m} = \qty{5.123}{nm^{-1}}$, nên $G = 6{,}83$ và $e^{-G} = 1{,}08 \times 10^{-3}$. (d) Quy tắc cho kết quả lớn hơn 14 %.
:::

::: solution exr:tnl-tent
(a) Tại $|x| = c$, lều cao đúng bằng $E$, nên $U - E = (U_0 - E)(1 - |x|/c)$. Khi đó $\kappa(x) = \kappa_\mathrm{m}\sqrt{1 - |x|/c}$. Tích phân của căn thức từ 0 đến $c$ là $\frac23c$. Có hai bên, và $G$ có thừa số 2 đứng trước. Vậy ta được $2 \times 2 \times \frac23\kappa_\mathrm{m}c = \frac83\kappa_\mathrm{m}c$. (b) Ngọn đồi nhọn có ít diện tích nhất ở gần đỉnh, và cái đuôi được lợi nhờ điều đó. (c) Ở mức $\qty{1.0}{eV}$, nửa bề rộng là $c = b(1 - E/U_0)$, bằng một nửa của $b$.
:::

::: answer exr:tnl-skew
(a) Khoảng 0,05 và $\qty{1.18}{nm}$. (b) Ở giữa các lát, tại 0,1; 0,3; 0,5; 0,7; 0,9 và $\qty{1.1}{nm}$, đồi cao 1,87; 3,16; 2,98; 2,35; 1,71 và $\qty{1.18}{eV}$. Từ đó $\kappa = 4{,}8$; 7,5; 7,2; 6,0; 4,3 và $\qty{2.2}{nm^{-1}}$. (c) Tổng là 32,0, và $G = 2 \times 0{,}2 \times 32{,}0 = 12{,}8$. Vậy $T \approx 3 \times 10^{-6}$. (d) Ở $\qty{1.5}{eV}$, các giá trị là 3,1; 6,6; 6,2; 4,7; 2,3 và 0. Khi đó $G = 9{,}2$ và $T \approx 1 \times 10^{-4}$. Nó tăng khoảng 40 lần.
:::

::: solution exr:tnl-skew
Trong lát cuối của câu (d), đồi thấp hơn $\qty{1.5}{eV}$, nên lát này không góp gì. Số đọc của bạn có thể lệch vài phần trăm electronvôn, và khi đó $G$ thay đổi vài phần mười. Với những lát mỏng hơn nhiều, số mũ là 12,3 và 8,9. Máy tính giải phương trình Schrödinger và tìm được $T = 8 \times 10^{-6}$ và $2{,}1 \times 10^{-4}$, tức là tăng 27 lần. Sáu lát và một cây bút chì là đủ để tìm đúng bậc độ lớn.
:::

## Phân rã alpha

::: answer exr:tnl-radon
(a) $r_2 = 2 \times 84 \times 1{,}440/5{,}590 = \qty{43.28}{fm}$. (b) $\cos\beta_1 = \sqrt{8{,}79/43{,}28} = 0{,}4507$, $\beta_1 = 1{,}1033$ và $\sin\beta_1\cos\beta_1 = 0{,}4023$. Thừa số đứng trước là 88,7, nên $G = 88{,}7 \times 0{,}7010 = 62{,}2$. (c) $v = 0{,}0553\,c = \qty{1.66e7}{m/s}$, và $v/(2r_1) = 9{,}4 \times 10^{20}$ lần mỗi giây. (d) $t_{1/2} = 0{,}693 \times e^{62{,}2}/(9{,}4 \times 10^{20})$ giây, khoảng $\qty{7.6e5}{s}$ hay 9 ngày. Chu kì bán rã đo được ngắn hơn 2,3 lần.
:::

::: solution exr:tnl-radon
Thừa số đứng trước là $2r_2\sqrt{2\mu c^2Q}/(\hbar c) = 2 \times 43{,}28 \times 202{,}3/197{,}33 = 88{,}7$. Lệch 2,3 lần là chuyện thường gặp với mô hình này. Nó ứng với một sai lệch 0,8 trong $G$. Chu kì bán rã vài ngày làm cho radon nguy hiểm. Nó đủ dài để khí kịp lên khỏi mặt đất. Nó cũng đủ ngắn để nhiều nguyên tử phân rã ngay trong phổi bạn.
:::

::: answer exr:tnl-uranium
(a) Độ dốc vào khoảng 145 bậc độ lớn cho mỗi đơn vị của $1/\sqrt Q$. (b) $3{,}93 \times 90/2{,}303 = 154$. (c) $1/\sqrt{4{,}678} = 0{,}4623$, và đường thẳng cho khoảng $4 \times 10^6$ năm. (d) Urani 235 sống lâu gấp gần 200 lần so với điều mà các đồng vị bên cạnh gợi ý. Với 4 triệu năm thì số urani 235 có từ khi Trái Đất ra đời nay không còn chút nào.
:::

::: solution exr:tnl-uranium
(a) Chấm đầu và chấm cuối cách nhau $9{,}65 + 1{,}26 = 10{,}9$ bậc độ lớn, trên đoạn $0{,}4839 - 0{,}4085 = 0{,}0754$. Từ đó được 145. (b) Hạt nhân còn lại là thori, nên $Z_\mathrm{d} = 90$, và $\ln 10 = 2{,}303$ đổi số mũ thành số bậc độ lớn. Công thức này bỏ bớt một phần của tích phân, và nó dốc hơn 6 %. (d) Trái Đất đã $4{,}5 \times 10^9$ năm tuổi. Như thế là hơn 1000 chu kì bán rã nếu mỗi chu kì là 4 triệu năm, nhưng chỉ là 6,4 chu kì thật. Các lò phản ứng hạt nhân chạy được nhờ neutron lẻ của urani 235.
:::

::: hint exr:tnl-sun
Khi $r_1 = 0$, góc $\beta_1$ bằng $\pi/2$. Sau đó hãy viết $E$ thành $\frac12\mu v^2$.
:::

::: answer exr:tnl-sun
(a) Xem lời giải. (b) $v = c\sqrt{2 \times 6{,}0/(469 \times 10^3)} = 5{,}06 \times 10^{-3}\,c$. Vậy $G = 2\pi/(137 \times 5{,}06 \times 10^{-3}) = 9{,}06$ và $e^{-G} = 1{,}2 \times 10^{-4}$. (c) $v = 2{,}40 \times 10^{-3}\,c$, $G = 19{,}1$ và $e^{-G} = 5 \times 10^{-9}$. (d) Từ $\qty{1.35}{keV}$ đến $\qty{6}{keV}$, hệ số Gamow tăng $23\,000$ lần. Các cặp nhanh thì hiếm, nhưng không hiếm đến mức ấy.
:::

::: solution exr:tnl-sun
(a) Với $\beta_1 = \pi/2$, @eq:tnl-gamow-hill trở thành $G = \pi r_2\sqrt{2\mu E}/\hbar = \pi r_2\mu v/\hbar$. Với hai proton, $r_2 = \frac{e^2}{4\pi\varepsilon_0E}$, và $E = \frac12\mu v^2$. Từ đó có công thức. Ở câu (b), hãy dùng $\frac{e^2}{4\pi\varepsilon_0\hbar c} = \frac{1}{137}$. Một proton cổ điển ở câu (c) sẽ quay lại ở $r_2 = \qty{1070}{fm}$, xa gấp nghìn lần tầm tác dụng của lực mạnh. (d) Trong chất khí, số cặp có năng lượng gần $E$ tỉ lệ với $\sqrt E\,e^{-E/(k_\mathrm{B}T)}$. Từ 1,35 đến $\qty{6}{keV}$, nó giảm 15 lần. Nhân với hệ số Gamow thì tích vẫn tăng khoảng 1500 lần. Phản ứng tổng hợp còn cần thêm một bước: một trong hai proton phải biến thành neutron, và chuyện này hiếm hơn hiệu ứng đường hầm rất nhiều.
:::

## Những electron rời kim loại

::: answer exr:tnl-scan
(a) Cứ $\qty{2}{nm}$ có bảy gợn, nên các nguyên tử cách nhau $\qty{0.29}{nm}$. (b) Giữa một đỉnh và một chỗ trũng, dòng điện thay đổi khoảng 1,9 lần. $\ln 1{,}9 = 0{,}64$, và $2\kappa = \qty{21.7}{nm^{-1}}$, nên độ cao chênh nhau $\qty{0.03}{nm}$. (c) Bên phải cao hơn. Ở đó dòng điện lớn hơn khoảng 165 lần, và $\ln 165/21{,}7 = \qty{0.235}{nm}$. (d) Logarit của dòng điện thay đổi theo độ cao, nên đường cong là hình vẽ của bề mặt.
:::

::: solution exr:tnl-scan
Ở bên phải, bề mặt cao hơn, nên khe hẹp hơn và dòng điện lớn hơn. Ở câu (c), hãy so đỉnh với đỉnh, hoặc chỗ trũng với chỗ trũng. Trên thang đều, nửa trái của đường cong sẽ nằm sát trục hoành. Trong thực tế, người ta không quét một bề mặt gồ ghề ở độ cao không đổi, vì một bậc cao ba lớp nguyên tử là đủ làm hỏng mũi kim. Mạch điều khiển cho đầu dò men theo bề mặt.
:::

::: answer exr:tnl-cold-tip
(a) $V = 5r\mathcal{E} = 5 \times 100 \times 4{,}0 = \qty{2000}{V}$. (b) $\phi/(e\mathcal{E}) = \qty{1.1}{nm}$. (c) $G$ tăng từ 16,3 lên $16{,}3/0{,}9 = 18{,}1$. $e^{-G}$ giảm $e^{1{,}81} = 6{,}1$ lần. (d) Một nguyên tử lạ làm công thoát ở chỗ của nó thay đổi, và do đó làm $G$ thay đổi.
:::

::: solution exr:tnl-cold-tip
(d) Theo @eq:tnl-field, $G$ tỉ lệ với $\phi^{3/2}$. Nếu $\phi$ tăng 1 % thì $G$ tăng 1,5 %, tức là 0,24. Dòng điện từ chỗ ấy giảm 22 %. Vì vậy mũi kim thật phải đặt trong chân không tốt nhất mà người ta làm được, và mạch điện tử của nó phải làm cho dòng điện đều lại.
:::

## Bó sóng gặp rào

::: answer exr:tnl-two-energies
(a) $T = \frac12(8{,}5 + 24) \times 10^{-5} = 1{,}6 \times 10^{-4}$. (b) $(0{,}90 \times 8{,}5 + 1{,}10 \times 24)/(8{,}5 + 24) = \qty{1.05}{eV}$. (c) Không. Chỉ là số electron nhanh đi qua được nhiều hơn. (d) Khoảng $60\,000$.
:::

::: solution exr:tnl-two-energies
Ở sau rào, hai phần không còn bằng nhau: $8{,}5/32{,}5 = 26$ % thuộc về $\qty{0.90}{eV}$ và 74 % thuộc về $\qty{1.10}{eV}$. Ở phía trước hầu như không có gì thay đổi. Năng lượng trung bình ở đó chỉ giảm $1{,}6 \times 10^{-4} \times \qty{0.05}{eV} = \qty{8}{\micro eV}$. Ở câu (d), $10/(1{,}6 \times 10^{-4}) \approx 62\,000$. Không phải lần nào bạn cũng tìm thấy đúng mười hạt, mà khoảng 7 đến 13 hạt.
:::

::: hint exr:tnl-peak-time
Ở câu (b), hãy dùng $\tan\theta - \cot\theta = -2\cot2\theta$.
:::

::: answer exr:tnl-peak-time
(a), (b) Xem lời giải. (c) $\tau = 0{,}658/\sqrt{1{,}0 \times 1{,}0} = \qty{0.66}{fs}$. Trong thời gian đó, ánh sáng đi được $\qty{197}{nm}$, nên đỉnh sóng sẽ thắng nếu rào rộng hơn $\qty{197}{nm}$. (d) $2\kappa a = 10{,}25 \times 197 = 2020$, và $e^{-2020}$ vào khoảng $10^{-877}$. Sẽ không bao giờ có ai thấy một electron ở đó.
:::

::: solution exr:tnl-peak-time
(a) Pha ở sau rào là $\alpha + k_1(x - a) - Et/\hbar$. Tại $x = a$, đạo hàm của nó theo $E$ là $\mathrm{d}\alpha/\mathrm{d}E - t/\hbar$, và đạo hàm này bằng không đúng vào thời điểm đã cho. (b) Với rào dày, $\cosh\kappa a \approx \sinh\kappa a \approx \frac12e^{\kappa a}$. Vậy $A/\psi_a \approx \frac12e^{\kappa a}\left[1 + \frac i2(\tan\theta - \cot\theta)\right] = \frac12e^{\kappa a}(1 - i\cot2\theta)$. Biểu thức trong ngoặc bằng $-ie^{2i\theta}/\sin2\theta$, có pha $2\theta - \pi/2$. Pha của $\psi_a/A$ trái dấu với nó, và chỉ $-2\theta$ phụ thuộc vào $E$. Bề rộng nằm trong độ lớn $e^{\kappa a}$ chứ không nằm trong pha. (d) Muốn có tín hiệu thì phải có ít nhất một electron ở sau rào. Nếu bạn làm bó sóng ban đầu mạnh đến mức có một hạt đi qua được, thì phần đầu của chính bó sóng ấy đã đến đó từ lâu. Công thức cũng chỉ đúng cho một bó sóng dài, rộng hơn nhiều so với quãng đường mà nó thắng được. Vì vậy cái đỉnh đến sớm luôn nằm bên trong phần đầu của bó sóng tự do.
:::

## Ánh sáng chui hầm qua một khe hở

::: answer exr:tnl-wax
(a) $n^2\sin^2 45^\circ = 1{,}125$, nên $\delta = 3{,}0/(4\pi\sqrt{0{,}125}) = \qty{0.68}{cm}$. (b) $\kappa = 1/(2\delta) = \qty{0.74}{cm^{-1}}$, và $T = 0{,}35$; 0,076 và 0,017. (c) Bạn có thể đặt và đọc một khe cỡ xentimét bằng thước kẻ. (d) Kéo hai lăng kính ra xa nhau vài bước sóng, hoặc cho sóng tới mặt lăng kính xiên hơn.
:::

::: solution exr:tnl-wax
(b) $\kappa d = 0{,}74$; 1,48 và 2,22, nên $\sinh^2\kappa d = 0{,}66$; 4,35 và 20,8. Trước năm 1900, ở Calcutta, Jagadish Chandra Bose đã làm thí nghiệm này với sóng vô tuyến và hai lăng kính. Ở câu (d): với khe $\qty{10}{cm}$, thừa số $e^{-d/\delta}$ là $4 \times 10^{-7}$. Ở góc $70^\circ$, căn thức trong @eq:tnl-lab-depth bằng 0,99 chứ không còn là 0,35, và cái đuôi ngắn đi gần ba lần.
:::
