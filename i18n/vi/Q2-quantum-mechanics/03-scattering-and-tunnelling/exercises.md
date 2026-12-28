---
title: Bài tập
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/exercises.md
source_hash: "ba165b47"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Với electron, $\hbar^2/2m_\mathrm{e} = \qty{0.0381}{eV.nm^2}$ và $\sqrt{2m_\mathrm{e} \times \qty{1}{eV}}/\hbar = \qty{5.123}{nm^{-1}}$.

## Một bậc thế năng

::: exercise exr:tnl-both-ways (Lên và xuống) {level=1 kind=computation}
(a) Các electron $\qty{4.0}{eV}$ gặp một bậc $\qty{3.0}{eV}$. Tìm $R$, $T$ và $|C|^2/|A|^2$. (b) Bây giờ các electron đến từ phía bên kia, có $\qty{1.0}{eV}$ trước một bậc xuống $\qty{3.0}{eV}$. Tìm ba con số ấy. (c) Hai trong ba con số ở (a) và (b) bằng nhau. Vì sao con số thứ ba thì không?
:::

::: exercise exr:tnl-stripes (Đọc một chùm hạt) {level=2 kind=data}
@fig:tnl-ex-stripes vẽ mật độ của một chùm electron ở trước một mép dựng đứng tại $x = 0$. (a) Đọc mật độ lớn nhất và nhỏ nhất. Từ đó tìm $|A|$ và $|B|$. (b) Bao nhiêu phần của chùm hạt quay về? (c) Tìm bước sóng ở trước mép và năng lượng của các electron. (d) Mép này là bậc lên hay bậc xuống? Nó cao bao nhiêu?
:::

::: figure fig:tnl-ex-stripes {fig=q2-03-ex-stripes width=0.8}
Mật độ ở trước một mép tại $x = 0$, dùng cho @exr:tnl-stripes.
:::

::: exercise exr:tnl-half (Bậc chia đôi chùm hạt) {level=2 kind=derivation}
Bạn muốn có một bậc trả về một nửa số electron. (a) Tìm tỉ số $k_2/k_1$ mà bạn cần. (b) Tìm $E/U_0$. (c) Bây giờ cho năng lượng lớn hơn bậc nhiều lần. Chứng minh rằng $R \approx (U_0/4E)^2$. (d) Ở $E = 10\,U_0$, công thức này sai bao nhiêu?
:::

::: exercise exr:tnl-neon (Neon gặp tường) {level=2 kind=computation}
Một nguyên tử neon có khối lượng $\qty{3.35e-26}{kg}$. Nó đi đến một bề mặt với tốc độ $\qty{1.0}{mm/s}$. (a) Tìm bước sóng của nó, và động năng tính bằng electronvôn. (b) Giả sử bề mặt là một bậc xuống dựng đứng, và 30 % số nguyên tử quay về. Bậc ấy lớn bao nhiêu? (c) Lực hút ở gần một bề mặt hạ năng lượng của nguyên tử xuống nhiều hơn thế rất nhiều. Tìm $R$ với một bậc xuống dựng đứng $\qty{0.10}{eV}$. (d) Trong thí nghiệm, hơn 30 % quay về, chứ không phải gần như tất cả. Điều này cho bạn biết gì về hình dạng của bậc?
:::

## Một bậc quá cao

::: exercise exr:tnl-metal-tail (Cái đuôi ở ngoài kim loại) {level=1 kind=computation}
Một electron trong kim loại cần thêm $\qty{4.5}{eV}$ mới ra được ngoài. Hãy coi bề mặt là một bậc. (a) Ở khoảng trống bên ngoài, cái đuôi của nó sâu bao nhiêu, $1/(2\kappa)$? (b) Cách bề mặt bao xa thì mật độ của cái đuôi giảm một triệu lần? (c) So khoảng cách này với khoảng cách giữa hai nguyên tử trong kim loại, chừng $\qty{0.25}{nm}$.
:::

::: exercise exr:tnl-well-again (Mọi mức của giếng từ một pha) {level=2 kind=derivation}
Một hạt chạy qua chạy lại trong một giếng rộng $a$ và sâu $U_0$. Ở mỗi vách, nó phản xạ với thừa số $e^{-2i\theta}$, trong đó $\tan\theta = \kappa/k$. (a) Sau một vòng đi và về, pha của sóng đã thay đổi bao nhiêu? (b) Trong trạng thái dừng, sóng phải khớp với chính nó. Viết điều này thành một phương trình cho $ka$ và $\theta$. (c) Chứng minh rằng $\cos\theta = z/z_0$ với $z = ka/2$, rồi tìm lại @eq:sst-iterate.
:::

::: exercise exr:tnl-delay (Muộn chưa đến một femtô giây) {level=3 kind=derivation}
Một bó sóng dài đến một bậc quá cao. Nó là tổng của những sóng có năng lượng gần một giá trị $E$. (a) Đỉnh của bó sóng ở nơi pha của các sóng ấy trùng nhau. Tại đó, pha không thay đổi theo $E$. Hãy dùng điều này cho sóng phản xạ $e^{-2i\theta - ik_1x - iEt/\hbar}$. Chứng minh rằng bó sóng chuyển động như thể nó đã rời $x = 0$ với độ trễ $\tau = -2\hbar\,\mathrm{d}\theta/\mathrm{d}E$. (b) Chứng minh rằng $\cos\theta = \sqrt{E/U_0}$, rồi dẫn ra @eq:tnl-delay. (c) Chứng minh rằng $\tau$ cũng là thời gian để đi đến độ sâu $1/\kappa$ rồi trở ra với tốc độ $v = \hbar k_1/m$. (d) Độ trễ lớn lên không giới hạn khi $E$ tiến đến không, và cả khi $E$ tiến đến $U_0$. Nêu lí do cho mỗi trường hợp.
:::

## Rào vuông

::: exercise exr:tnl-width (Tìm rào từ sáu điểm) {level=2 kind=data}
@fig:tnl-ex-width vẽ xác suất truyền qua của các electron có cùng năng lượng, ở những rào có cùng độ cao và sáu bề dày khác nhau. (a) Rào phải dày thêm bao nhiêu để $T$ giảm mười lần? (b) Tìm $\kappa$, và cho biết năng lượng ở dưới đỉnh rào bao nhiêu. (c) Kéo dài đường thẳng đến $a = 0$ và đọc thừa số đứng trước hàm mũ. Những giá trị nào của $E$ và $U_0$ phù hợp? (d) Một chấm ở $a = \qty{0.05}{nm}$ có nằm trên đường thẳng ấy không?
:::

::: figure fig:tnl-ex-width {fig=q2-03-ex-width width=0.8}
Xác suất truyền qua theo bề dày của rào, dùng cho @exr:tnl-width.
:::

::: exercise exr:tnl-hydrogen (Proton hay đơteron) {level=2 kind=computation}
Trong một liên kết hiđrô, proton có thể chuyển chỗ giữa hai nguyên tử. Làm mô hình đơn giản, hãy lấy một rào dày $\qty{0.050}{nm}$, có đỉnh cao hơn năng lượng của proton $\qty{0.40}{eV}$. (a) Tìm $e^{-2\kappa a}$ cho proton. (b) Mỗi giây proton gõ vào rào khoảng $10^{14}$ lần. Nếu bỏ qua thừa số đứng trước, mỗi giây nó qua được bao nhiêu lần? (c) Thay proton bằng đơteron, nặng gấp đôi. $e^{-2\kappa a}$ giảm bao nhiêu lần? (d) Một thí nghiệm dùng điều này thế nào để chứng tỏ một phản ứng xảy ra nhờ hiệu ứng đường hầm?
:::

::: exercise exr:tnl-top (Ngang với đỉnh rào) {level=2 kind=derivation}
Năng lượng bằng đúng độ cao của rào, $E = U_0$. (a) Lấy giới hạn $\kappa \to 0$ trong @eq:tnl-barrier và chứng minh rằng $T = 1/(1 + z_0^2)$, với $z_0$ của @eq:sst-circle. (b) Tìm $T$ cho rào $\qty{2.0}{eV}$ và $\qty{0.50}{nm}$. (c) Với bề rộng nào thì một nửa chùm hạt đi qua? (d) Ở năng lượng này, $\psi$ trong rào trông như thế nào?
:::

::: exercise exr:tnl-sheet (Rào mỏng như tờ giấy) {level=3 kind=derivation}
Hãy làm cho rào cao lên và mỏng đi, sao cho tích $S = U_0a$ không đổi. (a) Chứng minh rằng $T$ tiến đến
$$ T = \left[1 + \frac{mS^2}{2\hbar^2E}\right]^{-1} . $$
(b) Tính nó cho các electron $\qty{1.0}{eV}$ và $S = \qty{1.0}{eV.nm}$. (c) Tìm lại kết quả ấy mà không dùng rào. Trong giới hạn này, $\psi$ liên tục tại tờ giấy, còn độ dốc của nó nhảy một lượng $2mS\psi(0)/\hbar^2$. Chứng tỏ vì sao nó nhảy, rồi khớp hai phía. (d) Với một giếng mỏng, có $-S$ thay cho $S$, điều gì thay đổi?
:::

## Khi rào trong suốt như thuỷ tinh

::: exercise exr:tnl-windows (Các năng lượng trong suốt) {level=1 kind=computation}
(a) Tìm ba năng lượng thấp nhất mà ở đó electron đi hết qua một rào $\qty{2.0}{eV}$ và $\qty{1.0}{nm}$. (b) Một trong số đó cũng là năng lượng trong suốt của rào $\qty{0.50}{nm}$. Vì sao? (c) Bạn có các electron $\qty{2.5}{eV}$. Một rào $\qty{2.0}{eV}$ phải dày bao nhiêu để cho tất cả đi qua?
:::

::: exercise exr:tnl-coat (Lớp phủ cho một bậc) {level=2 kind=derivation}
Người ta phủ một lớp lên thấu kính để nó phản xạ ít ánh sáng hơn. Hãy làm như thế với cái bậc của @ex:tnl-step. Ở giữa $U = 0$ và $U_0 = \qty{1.0}{eV}$, bạn đặt một lớp có thế năng $U_\mathrm{m}$ và số sóng $k_\mathrm{m}$. (a) Hai mép phải phản xạ những phần bằng nhau. Chứng minh rằng $k_\mathrm{m} = \sqrt{k_1k_2}$, nếu ở mỗi mép bạn chỉ kể lần phản xạ thứ nhất. (b) Lớp phải dày bao nhiêu để hai phần ấy triệt tiêu nhau? (c) Tìm $U_\mathrm{m}$ và bề dày cho các electron $\qty{1.5}{eV}$. (d) Các electron $\qty{1.2}{eV}$ có đi qua hết không?
:::

::: exercise exr:tnl-argon (Argon trên một đường thẳng) {level=2 kind=computation}
Hãy mô tả một nguyên tử argon bằng một giếng vuông rộng $\qty{0.40}{nm}$ trên đường thẳng. Các electron $\qty{0.25}{eV}$ đi hết qua nó. (a) Giếng sâu bao nhiêu nếu nó chứa vừa một nửa sóng? Còn nếu nó chứa vừa hai nửa sóng? (b) Với giếng thứ nhất, tìm $T$ ở $\qty{1.0}{eV}$. (c) Ở năng lượng cao hơn nào thì mỗi giếng lại trong suốt lần nữa? (d) Nêu hai lí do vì sao bạn không nên coi các con số này là sự thật về argon.
:::

::: exercise exr:tnl-peaks (Hai đỉnh) {level=2 kind=data}
@fig:tnl-ex-peaks vẽ xác suất truyền qua hai rào giống nhau $\qty{0.30}{eV}$, mỗi rào rộng $\qty{2.0}{nm}$, của các electron có khối lượng $0{,}067\,m_\mathrm{e}$. Bề rộng của khe chưa biết. (a) Đọc năng lượng của hai đỉnh. (b) So tỉ số của chúng với các mức của một chiếc hộp. (c) Một chiếc hộp có vách cứng phải rộng bao nhiêu để mức thấp nhất của nó là đỉnh thứ nhất? (d) Sóng lấn vào trong các bức tường. Hãy sửa kết quả của bạn bằng $1/\kappa$ ở mỗi bên và tìm bề rộng của khe. (e) Vì sao đỉnh thứ hai rộng hơn đỉnh thứ nhất nhiều đến thế?
:::

::: figure fig:tnl-ex-peaks {fig=q2-03-ex-peaks width=0.8}
Xác suất truyền qua hai rào theo năng lượng, dùng cho @exr:tnl-peaks.
:::

## Rào có hình dạng bất kì

::: exercise exr:tnl-tent (Chiếc lều) {level=2 kind=derivation}
Một ngọn đồi có hình chiếc lều: $U = U_0(1 - |x|/b)$ ở giữa $-b$ và $b$. (a) Ở độ cao $E$, lều có nửa bề rộng $c$. Chứng minh rằng $G = \frac83\kappa_\mathrm{m}c$, trong đó $\kappa_\mathrm{m}$ ứng với đỉnh lều. (b) Xếp thứ tự chiếc hộp, ngọn đồi tròn và chiếc lều, khi chúng có cùng $\kappa_\mathrm{m}$ và cùng $c$. (c) Tìm $e^{-G}$ cho các electron $\qty{1.0}{eV}$ với $U_0 = \qty{2.0}{eV}$ và $b = \qty{1.0}{nm}$. (d) Máy tính tìm được $T = 9{,}5 \times 10^{-4}$. Quy tắc sai bao nhiêu?
:::

::: exercise exr:tnl-skew (Ngọn đồi trên giấy kẻ ô) {level=2 kind=data}
@fig:tnl-ex-hill vẽ thế năng của một electron trên đường đi từ chỗ này sang chỗ kia. Electron có $\qty{1.0}{eV}$. (a) Đọc hai điểm quay lui. (b) Cắt đồi thành các lát $\qty{0.2}{nm}$, bắt đầu từ $x = 0$. Đọc $U$ ở giữa mỗi lát, rồi tìm $\kappa$ ở đó. (c) Cộng các lát để được $G$, và ước lượng $T$. (d) Làm lại với $\qty{1.5}{eV}$. $T$ tăng bao nhiêu lần?
:::

::: figure fig:tnl-ex-hill {fig=q2-03-ex-hill width=0.8}
Một ngọn đồi không đối xứng, dùng cho @exr:tnl-skew.
:::

## Phân rã alpha

::: exercise exr:tnl-radon (Radon dưới tầng hầm) {level=1 kind=computation}
Radon 222 rỉ ra từ lòng đất và tụ lại dưới các tầng hầm. Nó phân rã thành poloni 218, với $Q = \qty{5.590}{MeV}$. Lấy $r_1 = \qty{8.79}{fm}$ và $\mu c^2 = \qty{3661}{MeV}$. (a) Tìm điểm quay lui phía ngoài. (b) Tìm $G$. (c) Mỗi giây hạt alpha gõ cửa bao nhiêu lần? (d) Tìm chu kì bán rã, và so với giá trị đo được là 3,82 ngày.
:::

::: exercise exr:tnl-uranium (Một urani số lẻ) {level=2 kind=data}
@fig:tnl-ex-uranium vẽ chu kì bán rã của năm đồng vị urani có số neutron chẵn. (a) Kẻ một đường thẳng qua các chấm, và tìm độ dốc của nó. (b) Số hạng thứ nhất của @eq:tnl-gamow-short cho độ dốc bao nhiêu, tính theo bậc độ lớn? (c) Urani 235 có $Q = \qty{4.678}{MeV}$. Theo đường thẳng của bạn, chu kì bán rã của nó là bao nhiêu? (d) Giá trị đo được là $7{,}04 \times 10^8$ năm. Sự khác biệt này có lợi cho chúng ta thế nào?
:::

::: figure fig:tnl-ex-uranium {fig=q2-03-ex-uranium width=0.8}
Chu kì bán rã của các đồng vị urani 230, 232, 234, 236 và 238, dùng cho @exr:tnl-uranium. $Q$ tính bằng MeV.
:::

::: exercise exr:tnl-sun (Hai proton trong Mặt Trời) {level=2 kind=derivation}
Hai proton gặp nhau với tổng động năng $E$. (a) Proton nhỏ hơn điểm quay lui phía ngoài rất nhiều. Cho $r_1$ tiến đến không trong @eq:tnl-gamow-hill, và chứng minh rằng
$$ G = \frac{2\pi}{\hbar v}\,\frac{e^2}{4\pi\varepsilon_0} , $$
trong đó $v$ là tốc độ của hạt này so với hạt kia. (b) Tìm $G$ và $e^{-G}$ khi $E = \qty{6.0}{keV}$. Khối lượng rút gọn bằng một nửa khối lượng proton, $\mu c^2 = \qty{469}{MeV}$. (c) Ở tâm Mặt Trời, $k_\mathrm{B}T$ bằng $\qty{1.35}{keV}$. Tìm $e^{-G}$ với năng lượng này. (d) Vì sao số ít proton nhanh lại làm phần lớn công việc?
:::

## Những electron rời kim loại

::: exercise exr:tnl-scan (Đọc một đường quét) {level=2 kind=data}
Một đầu dò đi trên một kim loại ở độ cao không đổi, và người ta ghi lại dòng điện, @fig:tnl-ex-scan. Công thoát là $\qty{4.5}{eV}$. (a) Các nguyên tử cách nhau bao xa? (b) Ở ngay trên một nguyên tử, bề mặt cao hơn ở giữa hai nguyên tử bao nhiêu? (c) Ở giữa đường quét, đầu dò đi qua mép của một lớp nguyên tử. Bên nào cao hơn, và cao hơn bao nhiêu? (d) Vì sao người ta vẽ dòng điện theo thang logarit?
:::

::: figure fig:tnl-ex-scan {fig=q2-03-ex-scan width=1}
Dòng điện dọc theo một đường dài $\qty{4}{nm}$, dùng cho @exr:tnl-scan.
:::

::: exercise exr:tnl-cold-tip (Mũi kim nguội) {level=2 kind=computation}
Ở đầu một mũi kim có bán kính $r$, cường độ điện trường vào khoảng $\mathcal{E} = V/(5r)$. Một mũi kim vonfam có $r = \qty{100}{nm}$ và $\phi = \qty{4.5}{eV}$. (a) Điện áp nào cho $\qty{4.0}{V/nm}$? (b) Khi đó rào rộng bao nhiêu? (c) Giảm điện áp đi 10 %. $e^{-G}$ giảm bao nhiêu lần? (d) Dòng điện của mũi kim như thế không ổn định: nó thay đổi khi từng nguyên tử khí bám lên mũi kim. Hãy giải thích điều này bằng $G$.
:::

## Bó sóng gặp rào

::: exercise exr:tnl-two-energies (Trộn hai năng lượng) {level=1 kind=computation}
Một bó sóng chứa hai năng lượng với phần bằng nhau, 0,90 và $\qty{1.10}{eV}$. Nó gặp rào $\qty{2.0}{eV}$ và $\qty{1.0}{nm}$. Với hai năng lượng ấy, $T$ bằng $8{,}5 \times 10^{-5}$ và $2{,}4 \times 10^{-4}$. (a) Tìm $T$ của bó sóng. (b) Tìm năng lượng trung bình ở sau rào. (c) Có electron nào nhận thêm năng lượng không? (d) Bạn phải gửi đi bao nhiêu electron để có khoảng mười hạt ở sau rào?
:::

::: exercise exr:tnl-peak-time (Đỉnh sóng ở sau rào) {level=3 kind=derivation}
Một bó sóng dài gặp rào, với các năng lượng gần một giá trị $E$ ở dưới đỉnh rào. (a) Ở sau rào, các sóng là $\psi_ae^{ik_1(x - a) - iEt/\hbar}$. Như trong @exr:tnl-delay, đỉnh ở nơi các pha trùng nhau. Chứng minh rằng nó rời mép sau vào thời điểm $t = \hbar\,\mathrm{d}\alpha/\mathrm{d}E$, trong đó $\alpha$ là pha của $\psi_a/A$. Đỉnh của bó sóng tự do thì đến mép trước vào lúc $t = 0$. (b) Lấy một rào dày và công thức của $A$ trong @der:tnl-barrier. Chứng minh rằng $\alpha = \pi/2 - 2\theta$ với $\tan\theta = \kappa/k_1$, như ở @sec:tnl-under-the-step. Vậy thời gian này là $\tau$ của @eq:tnl-delay, và trong đó không có bề rộng của rào. (c) Tìm $\tau$ khi $E = \qty{1.0}{eV}$ và $U_0 = \qty{2.0}{eV}$. Rào phải rộng hơn bao nhiêu thì đỉnh sóng nhanh hơn ánh sáng? (d) Ước lượng $T$ với bề rộng ấy. Vì sao không ai gửi được tin nhắn bằng cách này?
:::

## Ánh sáng chui hầm qua một khe hở

::: exercise exr:tnl-wax (Chui hầm từng xentimét) {level=1 kind=computation}
Sóng vô tuyến có $\lambda = \qty{3.0}{cm}$ đi qua hai lăng kính lớn bằng sáp, có $n = 1{,}50$. Sóng tới khe giữa hai lăng kính với góc $45^\circ$. (a) Tìm $\delta$ từ @eq:tnl-lab-depth. (b) Với sóng có điện trường song song với các mặt, @eq:tnl-barrier trở thành $T = 1/(1 + 2{,}78\sinh^2\kappa d)$. Tìm $T$ cho các khe 1,0; 2,0 và $\qty{3.0}{cm}$. (c) Vì sao làm thí nghiệm này bằng tay dễ hơn làm với ánh sáng? (d) Nêu hai cách thay đổi, sao cho với mỗi cách, hầu như không còn gì qua được.
:::
