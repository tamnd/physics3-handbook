---
title: Lời giải
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/solutions.md
source_hash: "747eff46"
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
