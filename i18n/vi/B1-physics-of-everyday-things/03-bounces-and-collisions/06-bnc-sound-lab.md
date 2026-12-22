---
title: "Thực hành: một quả bóng squash, lạnh và ấm"
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/06-bnc-sound-lab.md
source_hash: "f18f6ea5"
translator: agent
reviewed_by: ""
---

Bài thực hành của chương này kiểm tra nhận định của @sec:bnc-where-energy-goes rằng một quả bóng squash mất ít năng lượng hơn khi nó ấm. Một chiếc điện thoại nghe các lần nảy của một quả bóng ở ba nhiệt độ, và các khoảng thời gian giữa các tiếng gõ cho $e$, như trong bài thực hành quả bóng nảy của M1 (@lab:bounce-restitution). Phần mới là nhiệt độ, và một cách tìm $e$ của lần nảy đầu tiên chỉ từ khoảng thời gian đầu tiên.

::: lab lab:bnc-squash-sound (Một quả bóng squash, lạnh và ấm, nghe bằng tai) {kind=home kit=phone}
*Mục tiêu.* Đo hệ số phục hồi $e$ của một quả bóng squash ở ba nhiệt độ, và tìm xem một quả bóng ấm được lợi bao nhiêu.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng [phyphox]{.idx} [@staacks2018]. Một quả bóng squash; quả bóng có hai chấm vàng cho thay đổi lớn nhất. Một túi nhựa có thể đóng kín, một bát nước ấm và một nhiệt kế nhà bếp. Một tủ lạnh. Một thước dây và một sàn cứng, phẳng bằng đá, gạch lát hoặc bê tông. Một căn phòng yên tĩnh.

::: safety
Dùng nước từ vòi nước nóng, không nóng hơn $\qty{50}{°C}$, và kiểm tra nó bằng nhiệt kế trước khi bạn cho tay vào. Giữ quả bóng trong túi đóng kín, để nó luôn khô; một quả bóng ướt bị trượt và nảy khác đi. Dọn trống sàn quanh điểm thả.
:::

*Cách làm.* @fig:bnc-lab-setup cho thấy cách bố trí, cũng là cách bố trí của M1. Đặt điện thoại trên sàn, cách điểm thả khoảng $\qty{50}{cm}$, và mở thí nghiệm "Inelastic collision" (va chạm không đàn hồi) của phyphox. Đánh dấu độ cao $h_0 = \qty{1.00}{m}$ trên tường, đo tới đáy của quả bóng.

1. *Lạnh.* Để quả bóng trong tủ lạnh ít nhất $\qty{30}{min}$, và đọc nhiệt độ của tủ lạnh bằng nhiệt kế.
2. *Nhiệt độ phòng.* Để quả bóng trong phòng $\qty{30}{min}$ và đọc nhiệt độ của không khí.
3. *Ấm.* Cho quả bóng vào túi, và giữ túi dưới nước trong bát $\qty{10}{min}$. Giữ nước ở khoảng $\qty{45}{°C}$ và đọc nhiệt độ của nó.

Ở mỗi nhiệt độ, lấy quả bóng ra, bắt đầu ghi, và thả quả bóng từ vạch dấu trong vòng $\qty{10}{s}$, trước khi bề mặt của nó đổi nhiệt độ. Dừng ghi khi quả bóng nằm yên, và xuất các thời điểm của tiếng gõ. Đưa quả bóng về lại cùng nhiệt độ giữa các lần thả, và thả ba lần ở mỗi nhiệt độ.

::: figure fig:bnc-lab-setup {fig=b1-03-lab-setup width=0.9}
Bài thực hành với quả bóng squash. Quả bóng được để trong tủ lạnh, trong phòng hoặc trong một túi kín ngâm trong nước ấm, rồi được thả từ $h_0 = \qty{1.00}{m}$ xuống một sàn cứng. Một chiếc điện thoại trên sàn ghi lại tiếng gõ của mỗi lần nảy. Khoảng thời gian đầu tiên $\tau_1$ là lần bay sau lần nảy đầu tiên.
:::

*Phân tích.* Tiếng gõ đầu tiên là lần va chạm đầu tiên, với tốc độ $v_0 = \sqrt{2gh_0}$. Quả bóng rời sàn với tốc độ $e_0 v_0$ và bay trong $\tau_1 = 2e_0 v_0/g$. Vậy khoảng thời gian đầu tiên và độ cao thả cho $e$ của lần nảy đầu tiên:
$$ e_0 = \frac{g\tau_1}{2\sqrt{2gh_0}} = \tau_1\sqrt{\frac{g}{8h_0}} . $$ {#eq:bnc-e-first-interval}
Khoảng thời gian $\tau_1$ là hiệu của hai thời điểm tiếng gõ, mỗi thời điểm có sai số $\sigma$, nên sai số của nó là $\sqrt2\,\sigma$. Độ cao thả xuất hiện dưới dạng $h_0^{-1/2}$. Hai sai số là độc lập, và
$$ \frac{\sigma_{e_0}}{e_0} = \sqrt{\left(\frac{\sqrt2\,\sigma}{\tau_1}\right)^2 + \left(\frac{\sigma_{h_0}}{2h_0}\right)^2} . $$
Các lần nảy sau cho $e_n = \tau_{n+1}/\tau_n$ ở tốc độ $v_n = g\tau_n/2$ theo @eq:e-from-intervals, với độ bất định của @eq:e-uncertainty. Một quả bóng squash lạnh chỉ cho ba hoặc bốn tiếng gõ, vì mỗi lần bay chỉ cao khoảng $e^2 \approx 0{,}1$ lần lần bay trước. Đặt ngưỡng của phyphox đủ thấp để bắt được các tiếng gõ nhỏ cuối cùng, nhưng cao hơn tiếng ồn của căn phòng.

*Bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải đo được. Nó đến từ một mô hình của một quả bóng có $e$ ở lần va chạm đầu tiên bằng 0,30, 0,38 và 0,54 ở ba nhiệt độ và tăng lên một chút ở tốc độ thấp hơn. Mỗi thời điểm tiếng gõ có một sai số ngẫu nhiên $\qty{1}{ms}$. Hãy dùng nó để thử cách phân tích của bạn trước khi bạn lấy số liệu của chính mình. Các thời điểm tiếng gõ, tính bằng giây sau tiếng gõ đầu tiên, là:

| Quả bóng | Thời điểm tiếng gõ (s) |
| --- | --- |
| lạnh, $\qty{5}{°C}$ | 0; 0,272; 0,363; 0,392 |
| nhiệt độ phòng, $\qty{22}{°C}$ | 0; 0,344; 0,484; 0,543 |
| ấm, $\qty{45}{°C}$ | 0; 0,487; 0,763; 0,918; 1,009; 1,061; 1,090 |

Với quả bóng lạnh, $\tau_1 = \qty{0.272}{s}$, và với $g = \const{g}$ và $h_0 = \qty{1.00}{m}$, @eq:bnc-e-first-interval cho $e_0 = 0{,}301$. Với $\sigma = \qty{1}{ms}$ và $\sigma_{h_0} = \qty{5}{mm}$, sai số tương đối là $\sqrt{0{,}0052^2 + 0{,}0025^2} = 0{,}0058$, nên $e_0 = 0{,}301 \pm 0{,}002$. Theo cùng cách đó, quả bóng ở nhiệt độ phòng cho $e_0 = 0{,}381 \pm 0{,}002$ và quả bóng ấm cho $0{,}539 \pm 0{,}002$. @fig:bnc-lab-record cho thấy $e_n$ theo tốc độ va chạm của ba quả bóng, và $e_0$ theo nhiệt độ.

::: figure fig:bnc-lab-record {fig=b1-03-lab-record width=1}
Một bản ghi mô phỏng của bài thực hành với quả bóng squash. (a) Hệ số phục hồi $e_n$ theo tốc độ va chạm $v_n$ của quả bóng lạnh, quả bóng ở nhiệt độ phòng và quả bóng ấm, với các thanh sai số từ @eq:e-uncertainty; các điểm ở $\qty{4.43}{m/s}$ là $e_0$ từ @eq:bnc-e-first-interval. (b) $e_0$ theo nhiệt độ của quả bóng. Bản ghi đến từ một mô hình, không phải từ một phép đo.
:::

*Mô hình.* Đổi mỗi $e_0$ thành tỉ số $\gamma/\omega_\mathrm{d} = -2\ln e_0/\pi$ của mô hình lò xo và bộ giảm chấn (@eq:bnc-damper-e). Với bản ghi mẫu, điều này cho 0,764 khi lạnh, 0,614 ở nhiệt độ phòng và 0,393 khi ấm: làm ấm quả bóng từ 5 tới $\qty{45}{°C}$ làm phần của bộ giảm chấn giảm một nửa. So sánh các giá trị ấm và ở nhiệt độ phòng của bạn với các quy định của @sec:bnc-measuring-e. Các quy định thả quả bóng từ $\qty{254}{cm}$, nên tốc độ va chạm là $\qty{7.06}{m/s}$, không phải $\qty{4.43}{m/s}$. Nếu các giá trị $e_n$ của bạn tăng ở tốc độ thấp hơn, phép thử theo quy định sẽ cho $e$ nhỏ hơn lần thả từ $\qty{1}{m}$ của bạn; hãy thả quả bóng từ $\qty{2.54}{m}$ trên một cầu thang để kiểm tra. Lực cản của không khí lên một quả bóng squash làm $e_0$ thay đổi khoảng một phần trăm; hãy tìm xem bao nhiêu bằng @eq:bnc-fall-drag.

*Câu hỏi.* $e$ tăng đều theo nhiệt độ, hay chủ yếu tăng giữa nhiệt độ phòng và $\qty{45}{°C}$? Một quả bóng ấm mất phần lợi của nó trong không khí của căn phòng nhanh tới đâu? Hãy thả nó lại sau một, hai và năm phút để tìm hiểu.
:::

Bài thực hành cho thấy điều mà một người chơi biết từ sân đấu: quả bóng ấm nảy nhanh hơn. Nó còn cho một con số cho sự thay đổi. Trong bản ghi mẫu, năng lượng giữ lại sau một lần nảy, $e_0^2$, tăng từ 0,09 với quả bóng lạnh lên 0,29 với quả bóng ấm, gấp ba lần.
