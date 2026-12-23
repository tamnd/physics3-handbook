---
title: Thời gian và tần số
source: content/M2-oscillations-and-waves/09-fourier-analysis/03-fou-uncertainty.md
source_hash: "cd86f3c0"
translator: agent:e1ch03
reviewed_by: ""
---

Hãy cho một nốt đều vang lên trong thời gian ngày một ngắn. Cuối cùng bạn chỉ nghe thấy một tiếng tách, không còn nốt nào trong đó. @sec:fou-transform đã gặp quy luật này ba lần. Một xung chữ nhật có độ rộng $t_w$ có các điểm không đầu tiên tại $\pm 1/t_w$. Một hàm Gauss với $t_0$ theo thời gian có $1/t_0$ theo tần số. Một nốt tắt dần trong thời gian $\tau$ có vạch rộng $1/(2\pi\tau)$. Một tín hiệu ngắn theo thời gian thì rộng theo tần số. Mục này biến quy luật đó thành một quy tắc và một định lí.

## Các đoạn âm ngắn {#sec:fou-bursts}

Bật một âm có tần số $f_0$ trong thời gian $t_w$ rồi tắt. [Đoạn âm]{.idx key="đoạn âm"} này là âm đó nhân với một hình chữ nhật có độ rộng $t_w$. Nhân một tín hiệu với $e^{i2\pi f_0t}$ làm dịch biến đổi của nó một đoạn $f_0$, vì các hàm mũ trong @eq:fou-transform gộp lại thành $e^{-i2\pi(f - f_0)t}$. Vậy gần $f_0$, phổ của đoạn âm là @eq:fou-rect dịch tới $f_0$:
$$ \lvert X(f)\rvert \propto \left\lvert\operatorname{sinc}\left((f - f_0)t_w\right)\right\rvert , $$
với các điểm không đầu tiên tại $f_0 \pm 1/t_w$. @fig:fou-bursts vẽ các đoạn âm gồm 3, 10 và 30 chu kì của một âm ở $\qty{100}{Hz}$. Đoạn âm càng dài thì đỉnh của nó càng hẹp. Chương trình của @sim:fou-fourier tìm thấy các điểm không đầu tiên cách âm $\qty{33.3333}{Hz}$, $\qty{10.0000}{Hz}$ và $\qty{3.3333}{Hz}$, và độ dài nhân với khoảng cách này bằng $1{,}0000$ với mỗi đoạn âm.

::: figure fig:fou-bursts {fig=m2-09-bursts width=1 interactive=fou-uncertainty}
Các đoạn âm gồm 3, 10 và 30 chu kì của một âm ở $\qty{100}{Hz}$ (trái) và phổ của chúng, chia cho giá trị tại $\qty{100}{Hz}$ (phải), từ chương trình của @sim:fou-fourier. Các chấm trên trục là các điểm không đầu tiên. Hãy so sánh độ dài của mỗi đoạn âm với độ rộng đỉnh của nó.
:::

Độ rộng của một đỉnh có thể đo theo nhiều cách. Từ điểm không đầu tiên ở một phía đến điểm không đầu tiên ở phía kia, đỉnh của một đoạn âm rộng $2/t_w$. Ở nửa công suất, nơi $\operatorname{sinc}^2 = 1/2$, nó rộng $0{,}886/t_w$. Dù ta chọn độ rộng toàn phần $f_w$ nào, tích của nó với độ dài toàn phần $t_w$ là một số gần 1:
$$ t_w f_w \approx 1 . $$ {#eq:fou-rough-rule}
Đây là một quy tắc thô, không phải một định luật. Con số ở vế phải phụ thuộc vào hình dạng của xung và vào cách đo các độ rộng: với đoạn âm, nó bằng $0{,}886$ ở nửa công suất và $2$ từ điểm không đến điểm không.

## Cận chính xác {#sec:fou-bound}

Một phát biểu chặt chẽ cần một định nghĩa chặt chẽ của độ rộng. Dùng năng lượng $\lvert x(t)\rvert^2$ làm trọng số theo thời gian và $\lvert X(f)\rvert^2$ làm trọng số theo tần số. Theo @eq:fou-plancherel, hai trọng số có cùng tổng, là năng lượng $E = \int\lvert x\rvert^2\,\mathrm{d}t$.

::: definition def:fou-uncertainty (Hệ thức bất định thời gian và tần số)
Độ rộng căn quân phương của một tín hiệu theo thời gian và theo tần số là
$$ \sigma_t^2 = \frac{1}{E}\int_{-\infty}^{\infty} (t - \bar{t})^2\,\lvert x(t)\rvert^2\,\mathrm{d}t , \qquad \sigma_f^2 = \frac{1}{E}\int_{-\infty}^{\infty} (f - \bar{f})^2\,\lvert X(f)\rvert^2\,\mathrm{d}f , $$
trong đó $\bar{t}$ và $\bar{f}$ là thời gian trung bình và tần số trung bình với cùng các trọng số đó. **Hệ thức bất định thời gian và tần số** nói rằng với mọi tín hiệu
$$ \sigma_t\,\sigma_f \ge \frac{1}{4\pi} , $$ {#eq:fou-uncertainty}
và dấu bằng chỉ xảy ra với một hàm Gauss, $e^{-\pi t^2/t_0^2}$ dịch theo thời gian và theo tần số.
:::

[Gabor]{.idx key="Gabor, Dennis"} suy ra @eq:fou-uncertainty cho các tín hiệu năm 1946 [@gabor1946], từ [bất đẳng thức Cauchy và Schwarz]{.idx key="bất đẳng thức Cauchy-Schwarz"} và @eq:fou-plancherel. Với một đoạn âm, hãy áp dụng nó riêng cho đỉnh tại $f_0$: việc dịch đi $f_0$ không làm thay đổi $\sigma_f$. Hãy kiểm tra dấu bằng với hàm Gauss. Trọng số $\lvert x\rvert^2 = e^{-2\pi t^2/t_0^2}$ là một đường phân bố chuẩn với $\sigma_t = t_0/(2\sqrt{\pi})$, và theo @eq:fou-gaussian trọng số $\lvert X\rvert^2 = t_0^2e^{-2\pi t_0^2f^2}$ có $\sigma_f = 1/(2\sqrt{\pi}\,t_0)$. Tích bằng $1/(4\pi) = 0{,}0796$.

Các xung khác có tích lớn hơn. @fig:fou-widths vẽ ba xung có cùng $\sigma_t$. Một hàm mũ hai phía $e^{-\lvert t\rvert/a}$ có $\sigma_t\sigma_f = 1/(2\sqrt{2}\,\pi) = 0{,}113$, và một [xung Hann]{.idx} trơn $\cos^2(\pi t/L)$ trên $\lvert t\rvert < L/2$ có $0{,}0817$, gần với cận. Hình chữ nhật có $\sigma_t$ hữu hạn nhưng $\sigma_f$ vô hạn. $\lvert X\rvert^2$ của nó chỉ giảm theo $1/f^2$, nên tích phân của $f^2\lvert X\rvert^2$ không hội tụ. Các bước nhảy ở hai mép cần những tần số ngày càng cao. Với một hình chữ nhật, @eq:fou-rough-rule với các độ rộng toàn phần là phát biểu có ích.

::: figure fig:fou-widths {fig=m2-09-widths width=1}
(a) Ba xung có cùng độ rộng căn quân phương $\sigma_t = \qty{1}{ms}$. (b) Mặt phẳng của $\sigma_t$ và $\sigma_f$, trên các trục logarit. Không có tín hiệu nào nằm trong vùng tô màu; đường thẳng là cận @eq:fou-uncertainty. Các chấm là một hàm Gauss, một hàm mũ hai phía và một xung Hann, ở ba độ rộng khác nhau. Hãy xem xung nào nằm trên đường thẳng.
:::

::: example ex:fou-click (Phổ của một tiếng tách)
Một tiếng tách từ loa là một xung áp suất hình chữ nhật dài $\qty{1.0}{ms}$. Phổ của nó trải tới tần số nào? Phổ thay đổi thế nào với một tiếng tách dài $\qty{0.25}{ms}$?

Theo @eq:fou-rect, phổ là $t_w\lvert\operatorname{sinc}(ft_w)\rvert$, với búp chính từ $0$ đến điểm không đầu tiên tại $1/t_w = \qty{1}{kHz}$. Tích phân của $\operatorname{sinc}^2$ trên búp chính chứa $90$ phần trăm năng lượng, nên phần lớn âm của tiếng tách nằm dưới $\qty{1}{kHz}$, còn phía trên là các búp phụ yếu hơn. Tiếng tách $\qty{0.25}{ms}$ có điểm không đầu tiên tại $\qty{4}{kHz}$. Ở tần số thấp, phổ của nó chỉ mạnh bằng một phần tư, vì diện tích của nó chỉ bằng một phần tư, nhưng nó trải cao gấp bốn lần. Nó nghe mỏng hơn và sáng hơn. Cả hai tiếng tách đều không có độ cao: năng lượng của mỗi tiếng trải trên một dải rộng khoảng $1/t_w$, không có vạch nào trong đó. @fig:fou-click vẽ cả hai phổ.
:::

::: figure fig:fou-click {fig=m2-09-click width=1}
(a) Hai tiếng tách hình chữ nhật có cùng độ cao, dài $\qty{1}{ms}$ và $\qty{0.25}{ms}$. (b) Phổ của chúng, chia cho giá trị của tiếng tách dài hơn tại $f = 0$. Các chấm đánh dấu các điểm không đầu tiên. Hãy so sánh độ cao ở tần số thấp và mức độ trải về phía tần số cao.
:::

Với mọi hình dạng, cận này cho một mức sàn. Một tiếng tách có $\sigma_t = \qty{0.3}{ms}$ có $\sigma_f \ge 1/(4\pi \times \qty{0.3}{ms}) = \qty{265}{Hz}$, và chỉ một tiếng tách dạng Gauss mới đạt tới mức sàn này.

## Một nốt ngắn không có độ cao sắc nét {#sec:fou-short-note}

Bây giờ bạn có thể trả lời hai câu hỏi ở @fig:fou-predict. Đoạn âm gồm bốn chu kì của $\qty{440}{Hz}$ kéo dài $4/\qty{440}{Hz} = \qty{9.1}{ms}$. Theo @eq:fou-rough-rule, đỉnh của nó rộng khoảng $1/\qty{9.1}{ms} = \qty{110}{Hz}$. Nốt cao kế tiếp, $\mathrm{A}\sharp$, ở $\qty{466}{Hz}$, chỉ cách $\qty{26}{Hz}$, nên đỉnh phủ lên nhiều nốt, và đoạn âm nghe như một tiếng tách với độ cao mơ hồ. Đoạn âm gồm bốn mươi chu kì kéo dài $\qty{91}{ms}$, và đỉnh của nó rộng khoảng $\qty{11}{Hz}$, chưa bằng một nửa khoảng cách nửa cung. Độ cao của nó rõ ràng. Đoạn âm dài hơn có đỉnh hẹp hơn mười lần. Không nhạc cụ nào có thể chơi một nốt vừa ngắn vừa có độ cao sắc nét; một đoạn nhạc nhanh phải đánh đổi cái này lấy cái kia.

## Radar và độ rộng của xung {#sec:fou-radar}

Một [radar]{.idx key="rađa!độ phân giải khoảng cách"} phát một xung sóng vô tuyến ngắn và đo thời gian của tín hiệu dội về. Hai mục tiêu ở các khoảng cách chênh nhau $\Delta d$ gửi về các tín hiệu dội cách nhau $2\Delta d/c$ theo thời gian. Hai tín hiệu dội chỉ được thấy là hai khi chúng không chồng lên nhau, nên một xung dài $t_w$ tách được các mục tiêu cách nhau ít nhất $ct_w/2$. Một xung $\qty{1}{\mu s}$ cho $\const{c} \times \qty{1}{\mu s}/2 = \qty{150}{m}$. Để tách các mục tiêu cách nhau $\qty{15}{m}$, xung phải dài $\qty{0.1}{\mu s}$, và theo @eq:fou-rough-rule khi đó nó chiếm một dải khoảng $\qty{10}{MHz}$. Muốn phân giải tốt về khoảng cách, radar phải chiếm một dải tần số rộng, và giấy phép vô tuyến phải cho phép dải đó.

## Cầu nối tới vật lí lượng tử {#sec:fou-quantum-bridge}

Trong vật lí lượng tử, một hạt là một sóng, và tần số của sóng bằng năng lượng của nó chia cho [hằng số Planck]{.idx}, $E = hf$. Khi đó, nếu một trạng thái tồn tại trong một thời gian có độ rộng $\sigma_t$ thì năng lượng của nó có độ rộng $\sigma_E = h\sigma_f$, và @eq:fou-uncertainty cho
$$ \sigma_E\,\sigma_t \ge \frac{h}{4\pi} = \frac{\hbar}{2} . $$
Một nguyên tử ở trạng thái kích thích chỉ trong một thời gian ngắn phát ra một vạch ánh sáng có độ rộng về năng lượng, vì cùng lí do khiến một nốt tắt dần có độ rộng về tần số (@eq:fou-note-width). Cùng định lí đó trong không gian, với số sóng thay cho tần số, là [hệ thức Heisenberg]{.idx key="hệ thức bất định Heisenberg"} cho vị trí và động lượng. Tập Q1 sẽ bàn về nó. Vật lí của cơ học lượng tử là điều mới, còn toán học thì bạn vừa dùng trong mục này.

::: check chk:fou-uncertainty
1. Một đoạn âm kéo dài $\qty{20}{ms}$. Đỉnh của nó trong một phổ rộng khoảng bao nhiêu?
2. Một xung có $\sigma_f = \qty{50}{Hz}$. $\sigma_t$ nhỏ nhất mà nó có thể có là bao nhiêu, và hình dạng nào có $\sigma_t$ đó?
3. Vì sao hình chữ nhật không có $\sigma_f$ hữu hạn, dù đỉnh của nó theo tần số có độ rộng hữu hạn?
:::
