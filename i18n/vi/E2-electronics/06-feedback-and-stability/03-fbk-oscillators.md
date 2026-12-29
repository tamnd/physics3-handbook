---
title: Mạch dao động
source: content/E2-electronics/06-feedback-and-stability/03-fbk-oscillators.md
source_hash: "8d755898"
translator: agent
reviewed_by: ""
---

Một bộ khuếch đại bị rung là một bộ khuếch đại hỏng. Mạch dao động là một vòng được dựng để cố ý hỏng, ở một tần số và với biên độ được kiểm soát. Nó không cần đầu vào: một chút nhiễu là đủ để khởi động, phần còn lại do vòng làm. Mục này phát biểu điều kiện để một vòng dao động. Nó dựng hai mạch dao động từ một bộ khuếch đại thuật toán, điện trở và tụ điện, rồi giải thích tiếng rú ở đầu chương.

## Điều kiện dao động

Hãy bỏ đầu vào của @fig:fbk-block và theo một hàm sin tần số $f_0$ đi một vòng. Mỗi khối nhân nó với hệ số khuếch đại của khối, và mỗi chỗ nối nhân nó với dấu của chỗ nối. Nếu tích đúng bằng 1, hàm sin quay về y như lúc đi, và nó tự duy trì mãi mãi.

::: definition def:fbk-barkhausen (Điều kiện Barkhausen)
**Điều kiện Barkhausen**: một vòng không có đầu vào duy trì được một hàm sin tần số $f_0$ nếu hệ số khuếch đại đi hết vòng bằng 1 tại $f_0$. Hệ số khuếch đại này tính cả dấu của mọi chỗ nối. Độ lớn của nó phải bằng 1, và pha của nó phải là một số nguyên vòng.
:::

Trong các vòng của mục trước, nút trừ tín hiệu đi, và điều kiện là $L = -1$. Một mạch dao động thường đưa tín hiệu thẳng về, không có dấu trừ, và điều kiện là $L = 1$. Hai cách nói ấy là một.

Pha chọn tần số. Trong phần lớn các vòng, pha là một số nguyên vòng ở chỉ một tần số, hoặc ở vài tần số. Độ lớn quyết định có chuyện gì xảy ra hay không. Nếu ở đó nó nhỏ hơn 1, hàm sin tắt dần. Nếu nó lớn hơn 1, hàm sin lớn lên sau mỗi lượt. Một mạch dao động thật được chỉnh hơi trên 1, để nó tự khởi động từ nhiễu. Sau đó phải có cái gì đó chặn sự lớn lên. Nếu không, đầu ra tăng cho tới khi bộ khuếch đại thuật toán chạm tới mức nguồn, và sóng bị xén không còn là hình sin nữa.

## Mạch dao động cầu Wien

::: figure fig:fbk-wien {fig=e2-06-wien width=1}
(a) Một mạch dao động cầu Wien. Bộ khuếch đại thuật toán khuếch đại $K = 1 + R_\mathrm{f}/R_\mathrm{g} = 3$ lần. Mạch Wien đưa phần $\beta_\mathrm{f}$ của đầu ra về đầu vào không đảo. Nó gồm một điện trở và một tụ điện mắc nối tiếp, rồi một điện trở và một tụ điện mắc song song. Cả bốn linh kiện đều là $R = \qty{10}{kΩ}$ và $C = \qty{10}{nF}$. (b) Độ lớn và pha của $\beta_\mathrm{f}$ theo tần số tính bằng đơn vị $f_0 = 1/(2\pi RC) = \qty{1.59}{kHz}$. Độ lớn đạt cực đại $1/3$ tại $f_0$, và pha bằng không ở đó và không ở đâu khác.
:::

@fig:fbk-wien (a) là mạch dao động mà William Hewlett dựng cho luận văn của ông năm 1939 [@hewlett1939]. Đó là một bộ khuếch đại không đảo có hệ số khuếch đại $K$, nhận đầu vào từ chính đầu ra của nó qua một mạng gồm hai điện trở và hai tụ điện.

::: derivation der:fbk-wien (Phần tín hiệu do mạch Wien đưa về) {lean="none: physics3-lean does not state the Wien network yet; it is asked for, with its frequency and its fraction of one third"}
Phần nối tiếp có trở kháng $Z_\mathrm{s} = R + 1/(\mathrm{i}\omega C)$, và phần song song có $Z_\mathrm{p} = R/(1 + \mathrm{i}\omega RC)$. Mạng là một cầu chia, nên
$$ \beta_\mathrm{f} = \frac{Z_\mathrm{p}}{Z_\mathrm{s} + Z_\mathrm{p}} = \frac{1}{1 + Z_\mathrm{s}/Z_\mathrm{p}} . $$
Với $x = \omega RC$, tỉ số là $Z_\mathrm{s}/Z_\mathrm{p} = (1 + 1/(\mathrm{i}x))(1 + \mathrm{i}x) = 2 + \mathrm{i}(x - 1/x)$. Vậy
$$ \beta_\mathrm{f} = \frac{1}{3 + \mathrm{i}(x - 1/x)} , \qquad f_0 = \frac{1}{2\pi RC} , \qquad \beta_\mathrm{f}(f_0) = \frac{1}{3} . $$ {#eq:fbk-wien}
Pha chỉ bằng không ở chỗ $x = 1$.
:::

::: definition def:fbk-wien (Mạch dao động cầu Wien)
**Mạch dao động cầu Wien** là một bộ khuếch đại không đảo có hệ số khuếch đại $K = 3$, nhận đầu vào từ đầu ra của nó qua một mạch Wien. Theo điều kiện Barkhausen, nó dao động ở $f_0 = 1/(2\pi RC)$, nơi mạch trả về một phần ba đầu ra mà không có pha.
:::

Với $R = \qty{10}{kΩ}$ và $C = \qty{10}{nF}$, ta có $f_0 = \qty{1.59}{kHz}$. Hệ số khuếch đại 3 cần $R_\mathrm{f} = 2R_\mathrm{g}$, chẳng hạn $\qty{20}{kΩ}$ và $\qty{10}{kΩ}$. Ở các tần số khác pha không bằng không: tại $f_0/2$ nó là $+26{,}6^\circ$, tại $2f_0$ nó là $-26{,}6^\circ$. Một hàm sin ở tần số như thế quay về bị lệch pha, nên không tự duy trì được. Chỉ $f_0$ sống sót.

::: figure fig:fbk-growth {fig=e2-06-growth width=1}
Sự khởi động của mạch dao động trên @fig:fbk-wien với nguồn $\qty{5.0}{V}$ và $K = 3{,}2$, từ đầu ra $\qty{1}{\mu V}$. Kết quả lấy từ một mô hình của mạch, với bộ khuếch đại thuật toán dừng lại ở các mức nguồn. (a) Độ lớn của đầu ra trên thang logarit. Nó tăng $\mathrm{e}$ lần sau mỗi mili giây và đạt $\qty{1}{V}$ sau $\qty{13.6}{ms}$; rồi các mức nguồn chặn nó lại gần $\qty{2.5}{V}$. (b) Đầu ra từ $\qty{12}{ms}$ tới $\qty{16}{ms}$: một hàm sin lớn dần, cuối cùng bị cắt phẳng đỉnh.
:::

Hệ số khuếch đại phải đúng bằng 3, nhưng một hệ số khuếch đại thật không bao giờ đúng tuyệt đối. Khi $K$ hơi lớn hơn 3, hàm sin tăng theo $\mathrm{e}^{\sigma t}$ với $\sigma = (K - 3)/(2RC)$. Đây là sự tắt dần của các mạch bậc hai ở Chương 2, chỉ có dấu bị đảo lại. Với $K = 3{,}2$, $\sigma = \qty{1000}{s^{-1}}$, và @fig:fbk-growth cho thấy lúc khởi động. Từ $\qty{1}{\mu V}$ nhiễu, đầu ra đạt $\qty{1}{V}$ sau $\ln(10^6)/\sigma = \qty{14}{ms}$. Sau đó nó chạm các mức nguồn và đỉnh sóng bị cắt. Với $K = 2{,}9$, hàm sin lại tắt dần.

Lời giải của Hewlett là một bóng đèn nhỏ thay cho $R_\mathrm{g}$. Dòng điện của mạch dao động làm nóng dây tóc, và điện trở của dây tóc tăng theo nhiệt độ. Đầu ra lớn hơn làm đèn nóng hơn, $R_\mathrm{g}$ lớn hơn và hệ số khuếch đại nhỏ hơn. Vòng ổn định ở chỗ hệ số khuếch đại đúng bằng 3, với một hàm sin sạch, cách xa các mức nguồn. Đây là một vòng hồi tiếp âm thứ hai, chậm, giữ biên độ cho vòng thứ nhất. Sản phẩm đầu tiên của công ty Hewlett-Packard, máy HP 200A, chính là mạch dao động này. Ngày nay bóng đèn thường được thay bằng hai điốt mắc song song với một phần của $R_\mathrm{f}$, chúng hạ hệ số khuếch đại khi đầu ra lớn lên.

## Mạch dao động dịch pha

::: figure fig:fbk-phase-shift {fig=e2-06-phase-shift width=0.9}
Một mạch dao động dịch pha. Ba mắt, mỗi mắt gồm một tụ điện $C = \qty{10}{nF}$ nối tiếp và một điện trở $R = \qty{10}{kΩ}$ xuống mức tham chiếu, làm quay pha của đầu ra $180^\circ$ ở $\qty{650}{Hz}$. Điện trở thứ ba đi vào đầu vào đảo, nơi hiệu điện thế giữ ở mức tham chiếu, và bộ khuếch đại thuật toán với $R_\mathrm{f} = 29R = \qty{290}{kΩ}$ đảo dấu và khuếch đại 29 lần.
:::

Một bộ khuếch đại đảo lật ngược hàm sin, tức là một góc pha $180^\circ$. Một mạng quay nó thêm $180^\circ$ nữa sẽ khép vòng với đúng một vòng tròn. Một mắt gồm tụ điện nối tiếp và điện trở mắc ngang cho tối đa $90^\circ$, và chỉ ở chỗ đầu ra của nó gần bằng không. Vậy vòng cần bao nhiêu mắt? Ba mắt đạt $180^\circ$ ở một tần số mà chúng vẫn còn cho qua một phần dùng được.

::: example ex:fbk-phase-shift (Một mạch dao động dịch pha)
*Bài toán.* Thang trên @fig:fbk-phase-shift có ba mắt với $C = \qty{10}{nF}$ và $R = \qty{10}{kΩ}$. Với $x = 1/(\omega RC)$, tỉ số giữa hiệu điện thế trên điện trở thứ ba và hiệu điện thế ở đầu ra của bộ khuếch đại thuật toán là
$$ \beta_\mathrm{f} = \frac{1}{1 - 5x^2 - \mathrm{i}(6x - x^3)} . $$
Tìm tần số của mạch dao động và điện trở $R_\mathrm{f}$ mà nó cần.

*Lời giải.* Pha bằng $180^\circ$ ở chỗ $\beta_\mathrm{f}$ là một số thực âm, nên phần ảo phải triệt tiêu: $6x = x^3$, tức $x^2 = 6$. Khi đó $\beta_\mathrm{f} = 1/(1 - 30) = -1/29$. Tần số là
$$ f_0 = \frac{1}{2\pi\sqrt{6}\,RC} = \frac{1}{2\pi \times 2{,}449 \times \qty{10}{kΩ} \times \qty{10}{nF}} = \qty{650}{Hz} . $$
Điện trở thứ ba cấp vào đầu vào đảo, vốn giữ ở mức tham chiếu, nên bộ khuếch đại cho $-R_\mathrm{f}/R$. Hệ số khuếch đại vòng là $(-R_\mathrm{f}/R)(-1/29) = 1$ khi $R_\mathrm{f} = 29R = \qty{290}{kΩ}$.

*Kiểm tra.* Ba mắt làm mất một thừa số 29, lớn hơn nhiều so với thừa số 3 của mạch Wien. Đó là cái giá của việc quay pha chỉ bằng điện trở và tụ điện. @exr:fbk-ladder dẫn ra công thức của thang.
:::

## Tiếng rú

Tiếng rú ở đầu chương là một mạch dao động mà không ai dựng cả. Vòng của nó đi từ micrô qua bộ khuếch đại tới loa, rồi qua không khí quay về. Hệ số khuếch đại của nó có ba phần. Phần thứ nhất là hệ số khuếch đại của cả chuỗi ở đỉnh dải thông của nó. Gọi nó là $K$ khi micrô cách loa $\qty{1}{m}$. Áp suất âm giảm theo $1/d$ với khoảng cách $d$, nên ở khoảng cách $d$ vòng có $K/d$. Phần thứ hai là dải thông của chuỗi. Micrô, bộ khuếch đại và loa cho qua một dải giống dải của @eq:sig-bandpass, ở đây với đỉnh tại $f_\mathrm{s} = \qty{2.5}{kHz}$ và $Q = 1{,}5$. Phần thứ ba là thời gian trễ của âm thanh, $\tau = d/c$, làm quay pha một góc $2\pi f\tau$:
$$ L(f) = \frac{K}{d}\,\frac{1}{1 + \mathrm{i}Q\,(f/f_\mathrm{s} - f_\mathrm{s}/f)}\,\mathrm{e}^{-2\pi\mathrm{i}f\tau} , \qquad \tau = \frac{d}{c} . $$ {#eq:fbk-howl}
Các con số của mục này lấy $K = 1{,}05$, một mức vặn to, và $c = \qty{343}{m/s}$. Mô hình chỉ có âm đi thẳng; trong một hội trường thật, các bức tường còn gửi âm về theo nhiều đường nữa, với nhiều độ trễ hơn và vì thế nhiều cao độ hơn.

::: figure fig:fbk-howl {fig=e2-06-howl width=1 interactive=fbk-howl}
Độ lớn của hệ số khuếch đại vòng của @eq:fbk-howl trên đường cong của dải thông (nét đứt). Các chấm đánh dấu những cao độ mà tại đó pha là một số nguyên vòng. (a) Micrô ở $\qty{1.0}{m}$: thời gian trễ là $\qty{2.9}{ms}$, và các cao độ cách nhau khoảng $\qty{320}{Hz}$. Hai trong số đó vượt qua đường $\lvert L\rvert = 1$; cao độ $\qty{2407}{Hz}$, với 1,043, thắng. (b) Ở $\qty{0.50}{m}$, dải thông cao gấp đôi và các cao độ cách xa nhau gấp đôi; $\qty{2717}{Hz}$ thắng với 2,04. Trong hình động, bạn dời micrô và vặn hệ số khuếch đại.
:::

Pha chọn ra các cao độ được phép. Nếu không có dải thông, pha của $L$ là một số nguyên vòng ở chỗ $f\tau$ là số nguyên. Với $d = \qty{1.0}{m}$, đó là các bội số của $1/\tau = \qty{343}{Hz}$. Dải thông thêm pha riêng của nó, kéo các cao độ hơi dồn về phía đỉnh. Chúng cách nhau khoảng $\qty{320}{Hz}$: 1760, 2085, 2407, 2730 và $\qty{3057}{Hz}$ ở gần đỉnh. Vì sao tiếng rú chọn một trong số đó mà không phải $\qty{1}{kHz}$? Độ lớn quyết định. Ở $\qty{1}{kHz}$ dải thông cho qua chưa tới một phần ba mức đỉnh, và $\lvert L\rvert$ thấp hơn 1 nhiều. Ở $\qty{2407}{Hz}$, $\lvert L\rvert = 1{,}043$, lớn nhất trong tất cả. Cao độ $\qty{2730}{Hz}$ cũng có trên 1, nhưng nó lớn lên chậm hơn, và cao độ nhanh hơn chiếm hết bộ khuếch đại trước.

Thừa số 1,043 mỗi lượt nghe chẳng nhiều nhặn gì. Nhưng mỗi lượt chỉ mất $\qty{2.9}{ms}$, nên một giây có tới 343 lượt. Một tiếng nhiễu khẽ lớn lên mười nghìn lần sau $\ln(10^4)/\ln 1{,}043 = 217$ lượt, tức $\qty{0.63}{s}$. Đó là tiếng rú bùng lên trong nửa giây sau khi ai đó vặn to âm lượng.

::: example ex:fbk-howl-pitch (Micrô dời lại gần)
*Bài toán.* Micrô trên @fig:fbk-predict dời từ $\qty{1.0}{m}$ tới $\qty{0.50}{m}$, hệ số khuếch đại giữ nguyên. Cao độ mới là bao nhiêu, và nó lớn lên nhanh đến đâu?

*Lời giải.* Thời gian trễ giảm một nửa còn $\qty{1.46}{ms}$, nên các cao độ được phép cách xa nhau khoảng gấp đôi: 1484, 2110, 2717 và $\qty{3351}{Hz}$. Hệ số khuếch đại vòng tăng gấp đôi, thành $2K$ ở đỉnh. Cao độ $\qty{2717}{Hz}$ nằm gần đỉnh dải thông nhất và thắng, với $\lvert L\rvert = 2{,}04$. Nó lớn lên mười nghìn lần sau khoảng $\ln(10^4)/\ln 2{,}04 = 13$ lượt, tức khoảng $\qty{20}{ms}$: tiếng rú nổ ra ngay lập tức. Đó là một ước lượng. Dải thông cần thời gian để theo kịp một âm thanh lớn nhanh như thế, và nó làm sự lớn lên chậm đi khoảng một phần mười.

*Kiểm tra.* Cao độ không tăng gấp đôi. Thời gian trễ chỉ quyết định khoảng cách giữa các cao độ được phép, còn dải thông quyết định cao độ nào thắng. Vì thế tiếng rú bao giờ cũng nằm gần đỉnh dải thông. Ở $\qty{0.40}{m}$ cao độ thắng là $\qty{2562}{Hz}$, và ở $\qty{0.25}{m}$ là $\qty{2696}{Hz}$.
:::

Cũng vòng ấy cho ta cách chữa. Giảm hệ số khuếch đại một nửa, $\lvert L\rvert$ ở $\qty{1}{m}$ còn 0,52: hội trường im lặng. Dời micrô ra $\qty{2}{m}$, thừa số $1/d$ cũng làm điều tương tự. Quay micrô đi hướng khác, tránh loa, sẽ làm giảm $K$. Một bộ lọc chặn hẹp ở cao độ đang thắng sẽ loại nó, dù cao độ kế tiếp có thể thế chỗ. Đảo dấu bộ khuếch đại làm mọi cao độ được phép dời đi nửa khoảng cách, tới $\qty{2568}{Hz}$ ở $\qty{1}{m}$, nhưng không dập được tiếng rú.

::: check chk:fbk-oscillators
1. Một mạch dao động cầu Wien có $R = \qty{4.7}{kΩ}$, $C = \qty{22}{nF}$ và $R_\mathrm{g} = \qty{10}{kΩ}$. Tìm tần số của nó và $R_\mathrm{f}$ mà nó cần.
2. Hệ số khuếch đại của mạch dao động trên @fig:fbk-wien được đặt ở $K = 2{,}9$. Một hàm sin nhỏ sẽ ra sao, và nhanh đến đâu?
3. Một mạch dao động dịch pha có $C = \qty{22}{nF}$ và $R = \qty{10}{kΩ}$. Tìm tần số của nó và $R_\mathrm{f}$.
4. Một micrô đặt cách loa $\qty{1.5}{m}$. Tìm thời gian trễ của vòng và khoảng cách giữa các cao độ được phép, trước khi dải thông kéo chúng lại.
:::
