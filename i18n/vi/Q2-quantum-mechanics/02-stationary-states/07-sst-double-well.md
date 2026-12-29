---
title: Hai giếng cạnh nhau
source: content/Q2-quantum-mechanics/02-stationary-states/07-sst-double-well.md
source_hash: "16535ea8"
translator: agent
reviewed_by: ""
---

Đặt hai giếng giống nhau cạnh nhau, ở giữa có một cái rào. Một quả bóng trong giếng trái sẽ ở đó mãi mãi nếu năng lượng của nó thấp hơn đỉnh rào. Electron thì không. Phần này tìm các mức năng lượng của nó, và cho thấy electron sang bên kia rồi trở về như thế nào.

## Một mức trở thành hai

Bắt đầu với hai giếng ở xa nhau. Electron có thể ở giếng trái hoặc ở giếng phải, và năng lượng $E_1$ như nhau ở cả hai nơi. Vậy mức $E_1$ thuộc về hai trạng thái.

Bây giờ đưa hai giếng lại gần. Thế năng có gương ở giữa, và theo @sec:sst-shape, mọi trạng thái liên kết phải chẵn hoặc lẻ. Vậy "ở bên trái" hay "ở bên phải" đều không phải là trạng thái có một năng lượng. Hai trạng thái thấp nhất là tổng và hiệu của hai trạng thái ấy, @fig:sst-pair. Trong trạng thái chẵn $\psi_\mathrm{e}$, bướu ở hai giếng cùng dấu, còn trong trạng thái lẻ $\psi_\mathrm{o}$, chúng trái dấu.

::: figure fig:sst-pair {fig=q2-02-pair width=1}
Hai trạng thái thấp nhất của hai giếng $\qty{0.5}{nm}$, $\qty{10}{eV}$, với ba cái rào. Đường liền nét: trạng thái chẵn. Đường đứt nét: trạng thái lẻ. (a) Rào $\qty{0.3}{nm}$. Bên trong các giếng, hai đường cong chỉ khác nhau về dấu. (b) $\qty{0.2}{nm}$. (c) $\qty{0.1}{nm}$. Lúc này đường chẵn đi khá cao qua rào.
:::

Ngoài rào, hai trạng thái trông gần như nhau. Chỗ khác nhau nằm ở chính cái rào. Trạng thái lẻ có một nút ở giữa, nên ở đó nó phải hạ xuống đến không. Trạng thái chẵn thì được ở trên số không. Nó không cần uốn nhiều như thế trong các giếng, bước sóng của nó dài hơn một chút, và động năng của nó thấp hơn. Vậy trạng thái chẵn nằm dưới trạng thái lẻ. Điều này cũng khớp với quy tắc về số nút.

Hiệu $\Delta = E_\mathrm{o} - E_\mathrm{e}$ gọi là **độ tách đường hầm**. "Đường hầm" là từ người ta dùng khi một sóng vươn qua một vùng có $E < U$. @tbl:sst-splitting cho các con số của những giếng trong @fig:sst-pair, giải bằng cách vẽ đường tròn và kiểm tra lại bằng chương trình của @sec:sst-matrix.

| Rào (nm) | $E_\mathrm{e}$ (eV) | $E_\mathrm{o}$ (eV) | $\Delta$ (eV) |
| --- | --- | --- | --- |
| 0,1 | 0,8750 | 1,0299 | 0,1549 |
| 0,2 | 0,9442 | 0,9771 | 0,0329 |
| 0,3 | 0,9575 | 0,9646 | 0,0071 |
| 0,4 | 0,9603 | 0,9618 | 0,0015 |
| không có (một giếng) | 0,9610 | | |

: Cặp mức thấp nhất của hai giếng $\qty{0.5}{nm}$, $\qty{10}{eV}$. {#tbl:sst-splitting}

## Cái rào ảnh hưởng thế nào

Mỗi khi rào dày thêm $\qty{0.1}{nm}$, độ tách nhỏ đi 4,7 lần. Con số này từ đâu ra?

Hai giếng chỉ biết đến nhau qua các đuôi. Trong rào, mỗi cái đuôi giảm theo $e^{-\kappa x}$, với $\kappa = \sqrt{2m(U_0 - E)}/\hbar$. Khi rào rộng $b$, đuôi của giếng trái đến được giếng phải với thừa số $e^{-\kappa b}$. Độ tách giảm theo thừa số ấy:
$$ \Delta \propto e^{-\kappa b} . $$ {#eq:sst-splitting}
Ở đây $U_0 - E$ bằng $\qty{9.04}{eV}$, nên $1/\kappa = \qty{0.065}{nm}$. Với $\qty{0.1}{nm}$, ta được $e^{-1{,}54} = 1/4{,}7$, đúng như trong bảng. Trên thang lôgarit, độ tách là một đường thẳng, @fig:sst-splitting.

::: figure fig:sst-splitting {fig=q2-02-splitting width=0.8}
Độ tách theo bề rộng của rào, trên thang lôgarit. Các chấm: cặp mức thấp nhất của @tbl:sst-splitting. Các ô vuông: cặp thứ hai, nằm cao hơn trong giếng. Đuôi của nó dài hơn, nên nó tách ra nhiều hơn, và đường thẳng của nó ít dốc hơn.
:::

Hàm mũ biến những thay đổi nhỏ thành thay đổi lớn. Thêm một lớp nguyên tử vào rào có thể làm độ tách thay đổi mười lần hoặc hơn nữa. Chương 3 dùng điều này cho một kính hiển vi thấy được từng nguyên tử.

## Một electron bắt đầu ở bên trái

Đặt electron vào giếng trái tại $t = 0$. Trạng thái ban đầu này không có một năng lượng xác định. Nó là tổng
$$ \Psi(x,0) = \frac{1}{\sqrt2}\,(\psi_\mathrm{e} + \psi_\mathrm{o}) . $$ {#eq:sst-left}
Ở bên trái, hai bướu cộng vào nhau, còn ở bên phải chúng triệt tiêu. Bạn đã biết tổng của hai trạng thái diễn biến ra sao (@sec:sst-motion). Hai đồng hồ quay với tốc độ khác nhau. Sau nửa chu kì, tổng đã trở thành hiệu, và electron ở bên phải. Thời gian để sang bên kia là
$$ t_\mathrm{over} = \frac{h}{2\Delta} . $$ {#eq:sst-over}
Sau đó nó quay về. @fig:sst-over vẽ quãng đường ấy.

::: figure fig:sst-over {fig=q2-02-over width=1 interactive=sst-double}
Mật độ của một electron bắt đầu ở giếng trái, với rào $\qty{0.1}{nm}$. Nó sang đến bên kia trong $\qty{13}{fs}$. Vào giữa khoảng thời gian ấy, mật độ ở hai bên bằng nhau.
:::

M2 đã cho bạn thấy điều tương tự với hai con lắc và một lò xo yếu (@sec:cpl-beats). Đẩy một con lắc, và sau một lúc nó đứng yên, còn con lắc kia đung đưa. Hai mode của cặp này là "cùng chiều" và "ngược chiều", và tần số của chúng gần bằng nhau. Lò xo càng yếu, thời gian để sang bên kia càng dài.

::: example ex:sst-over (Rào dày hơn)
Electron cần bao lâu để sang bên kia nếu rào rộng $\qty{0.3}{nm}$? Trong thời gian ấy, một electron có năng lượng này đập vào vách giếng của nó bao nhiêu lần?

Với $\Delta = \qty{0.00705}{eV}$,
$$ t_\mathrm{over} = \frac{h}{2\Delta} = \qty{2.93e-13}{s} , $$
tức là $\qty{293}{fs}$. Một quả bóng có động năng $E_1 = \qty{0.961}{eV}$ có tốc độ $\qty{5.8e5}{m/s}$. Nó đi hết bề rộng $\qty{0.5}{nm}$ của giếng trong $\qty{0.86}{fs}$. Vậy cứ $\qty{1.7}{fs}$ nó đập vào rào một lần, tức khoảng 170 lần trước khi electron sang đến bên kia.
:::

Đừng hình dung ra 170 lần thử mù quáng và một cú nhảy may mắn. Ở đây không có gì nhảy cả. Xác suất ở bên trái giảm đều đặn từ 1 xuống 0 theo $\cos^2(\pi t/2t_\mathrm{over})$, và xác suất ở bên phải tăng lên đúng bằng phần ấy. Trong khoảng giữa, một phép đo tìm thấy electron ở bên trái hoặc ở bên phải, với các xác suất này. Khi không có phép đo, nó ở trong chồng chất @eq:sst-left, với một đồng hồ chạy trước đồng hồ kia.

Năm 1991, Karl Leo và các cộng sự ở phòng thí nghiệm Bell làm ra một cặp giếng như thế từ hai lớp gali arsenua với một cái rào mỏng [@leo1991]. Một xung ánh sáng ngắn đưa electron vào một trong hai lớp. Sau đó họ theo dõi electron qua lại giữa hai lớp, với chu kì khoảng một picô giây.

## Phân tử tự lộn ngược

Tự nhiên đã làm sẵn một giếng đôi chính xác hơn mọi phòng thí nghiệm. Phân tử amoniac, $\mathrm{NH_3}$, là một hình chóp thấp. Ba nguyên tử hiđrô tạo thành đáy, và nguyên tử nitơ nằm cách đáy $\qty{0.038}{nm}$ về phía trên. Nó cũng có thể nằm cách đáy $\qty{0.038}{nm}$ về phía dưới. Hai dạng là ảnh gương của nhau và có cùng năng lượng, còn ở vị trí phẳng nằm giữa chúng, năng lượng cao hơn $\qty{0.25}{eV}$. Đó là một cái rào (@fig:sst-ammonia).

::: figure fig:sst-ammonia {fig=q2-02-ammonia width=1}
(a) Phân tử amoniac với nguyên tử nitơ ở trên và ở dưới mặt phẳng của các nguyên tử hiđrô. (b) Thế năng theo độ cao của nguyên tử nitơ, với hai cặp mức thấp nhất. Độ tách của cặp dưới quá nhỏ để nhìn thấy ở đây. Nó nhỏ hơn độ cao của rào 2500 lần.
:::

Vậy trạng thái thấp nhất của chuyển động này là một cặp mức. Ánh sáng có tần số $\Delta/h$ đưa phân tử từ mức dưới lên mức trên. Năm 1934, Claud Cleeton và Neal Williams ở Đại học Michigan làm ra những đèn vô tuyến tí hon, phát ra sóng dài khoảng một xentimét. Họ cho sóng ấy đi qua amoniac, và chất khí hấp thụ mạnh nhất ở gần $\qty{1.25}{cm}$ [@cleeton1934]. Đó là phổ đầu tiên thu được bằng vi sóng. Ngày nay, người ta biết tần số của vạch mạnh nhất đến nhiều chữ số. Nó bằng $\qty{23.87}{GHz}$.

::: example ex:sst-ammonia (Từ một sóng vô tuyến đến một phân tử)
Hãy tìm độ tách ứng với $\qty{23.87}{GHz}$, và thời gian để nguyên tử nitơ sang phía bên kia.

Với $f = \qty{23.87}{GHz}$, độ tách là
$$ \Delta = hf = \qty{1.582e-23}{J} , $$
tức là $\qty{98.7}{\micro eV}$. Thời gian để sang bên kia là $h/(2\Delta) = 1/(2f)$:
$$ t_\mathrm{over} = \frac{1}{2f} = \qty{2.09e-11}{s} . $$
Vậy một phân tử bắt đầu với nguyên tử nitơ ở trên thì sau $\qty{21}{ps}$ nguyên tử ấy ở dưới. Trong thời gian đó, một phân tử không khí ở nhiệt độ phòng bay được khoảng $\qty{10}{nm}$.
:::

So với cái rào $\qty{0.25}{eV}$, độ tách $\qty{98.7}{\micro eV}$ thật tí hon. Đó là tác dụng của hàm mũ trong @eq:sst-splitting, với khối lượng nằm trong $\kappa$. Dao động tiếp theo của phân tử nằm gần đỉnh rào hơn. Độ tách của nó là $\qty{4.4}{meV}$, lớn hơn 45 lần. Phân tử càng nặng, việc sang bên kia càng lâu. Những phân tử lớn có dạng trái và dạng phải, chẳng hạn đường, thì giữ nguyên dạng mà chúng được tạo ra.

::: check chk:sst-double-well
1. Hai giếng ở xa nhau đến mức độ tách chỉ còn $\qty{1.0}{neV}$. Electron cần bao lâu để sang bên kia?
2. Vì sao trạng thái chẵn có năng lượng thấp hơn? Hãy trả lời bằng từ "bước sóng".
3. Trong amoniac làm từ đơteri, dạng nặng hơn của hiđrô, vạch ấy nằm ở tần số cao hơn hay thấp hơn $\qty{23.87}{GHz}$?
:::
