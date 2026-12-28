---
title: Bài tập
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/exercises.md
source_hash: "273c6e99"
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
