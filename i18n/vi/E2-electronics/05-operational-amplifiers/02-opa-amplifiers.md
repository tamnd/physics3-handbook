---
title: Các bộ khuếch đại
source: content/E2-electronics/05-operational-amplifiers/02-opa-amplifiers.md
source_hash: "bd3cf233"
translator: agent
reviewed_by: ""
---

Với hai quy tắc vàng, chỉ cần vài dòng là tìm được hệ số khuếch đại của một mạch dùng bộ khuếch đại thuật toán. Hãy giữ hai đầu vào ở cùng một hiệu điện thế, không cho dòng điện nào đi vào chúng, và áp dụng định luật Kirchhoff về dòng điện tại đầu vào đảo. Mục này làm như thế cho năm mạch: bộ khuếch đại đảo và không đảo, bộ lặp điện áp, bộ khuếch đại cộng và bộ khuếch đại hiệu. Sau đó mục cho chúng chạy trên một nguồn $\qty{5}{V}$ lấy từ cổng USB, như các bài thực hành của tập này.

## Bộ khuếch đại đảo

::: figure fig:opa-inverting {fig=e2-05-inverting width=0.8}
Bộ khuếch đại đảo. Đầu vào không đảo nối đất, nên hồi tiếp giữ đầu vào đảo ở $\qty{0}{V}$, một đất ảo. Hiệu điện thế vào đẩy dòng điện $v_\mathrm{in}/R_\mathrm{in}$ vào nút đó. Dòng điện không thể đi vào bộ khuếch đại thuật toán, nên nó đi tiếp qua $R_\mathrm{f}$, và đầu ra giảm xuống $-R_\mathrm{f}v_\mathrm{in}/R_\mathrm{in}$. Các con số là của @ex:opa-minus-ten: đầu vào $\qty{0.20}{V}$ cho $\qty{20}{\mu A}$ và đầu ra $\qty{-2.0}{V}$.
:::

Trong @fig:opa-inverting, đầu vào không đảo nối đất. Theo quy tắc thứ nhất, đầu vào đảo là một đất ảo. Vì vậy toàn bộ hiệu điện thế vào nằm trên $R_\mathrm{in}$, và một dòng điện $v_\mathrm{in}/R_\mathrm{in}$ chạy vào nút. Theo quy tắc thứ hai, không phần nào của nó đi vào bộ khuếch đại thuật toán. Nó chạy tiếp qua $R_\mathrm{f}$ tới đầu ra, nên hiệu điện thế ở đầu ra là $0 - R_\mathrm{f}v_\mathrm{in}/R_\mathrm{in}$. Hệ số khuếch đại là
$$ G = \frac{v_\mathrm{out}}{v_\mathrm{in}} = -\frac{R_\mathrm{f}}{R_\mathrm{in}} . $$ {#eq:opa-inverting}

::: definition def:opa-inverting (Bộ khuếch đại đảo)
**Bộ khuếch đại đảo** là một bộ khuếch đại thuật toán có đầu vào không đảo nối đất. Một điện trở $R_\mathrm{in}$ nối đầu vào của mạch với đầu vào đảo, và một điện trở $R_\mathrm{f}$ nối đầu ra trở về đó. Hệ số khuếch đại của nó là $-R_\mathrm{f}/R_\mathrm{in}$, và điện trở vào của nó là $R_\mathrm{in}$.
:::

Dấu trừ nghĩa là đầu ra bị lộn ngược: đầu vào dương cho đầu ra âm. Hệ số khuếch đại có thể nhỏ hơn 1, điều mà bộ khuếch đại không đảo không làm được. Điện trở vào là $R_\mathrm{in}$, vì nguồn chỉ thấy một điện trở nối tới một nút ở không vôn. Điều đó đặt ra một giới hạn cho thiết kế. Một nguồn có điện trở Thévenin $R_\mathrm{Th}$ sẽ cộng nó vào $R_\mathrm{in}$, và hạ hệ số khuếch đại xuống $-R_\mathrm{f}/(R_\mathrm{in} + R_\mathrm{Th})$. Vậy $R_\mathrm{in}$ nên lớn so với điện trở của nguồn, và khi đó $R_\mathrm{f}$ còn lớn hơn nữa. Điện trở trên vài megaôm lại mang theo rắc rối riêng, như dòng rò trên bo mạch và nhiễu. Phần lớn các bộ khuếch đại đảo dùng điện trở từ $\qty{1}{kΩ}$ đến $\qty{1}{MΩ}$.

## Bộ khuếch đại không đảo và bộ lặp điện áp

::: figure fig:opa-noninverting {fig=e2-05-noninverting width=1}
(a) Bộ khuếch đại không đảo: tín hiệu đi tới đầu vào không đảo, và cầu chia áp gồm $R_\mathrm{f}$ và $R_\mathrm{g}$ đưa đầu ra trở về. Hệ số khuếch đại của nó là $1 + R_\mathrm{f}/R_\mathrm{g}$. (b) Bộ lặp điện áp: đầu ra nối thẳng với đầu vào đảo, và hệ số khuếch đại bằng 1. Trong cả hai mạch, nguồn chỉ thấy đầu vào của bộ khuếch đại thuật toán, $\qty{1e13}{Ω}$ với MCP6002.
:::

Mạch trong @fig:opa-noninverting (a) chính là mạch của @sec:opa-ideal. Hai quy tắc cho hệ số khuếch đại của nó trong một dòng. Đầu vào đảo đi theo đầu vào, $v_- = v_\mathrm{in}$, còn cầu chia áp làm cho $v_- = v_\mathrm{out}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$. Vậy
$$ G = 1 + \frac{R_\mathrm{f}}{R_\mathrm{g}} , $$ {#eq:opa-noninverting}
chính là giới hạn $1/\beta_\mathrm{f}$ của @eq:opa-loop.

::: definition def:opa-noninverting (Bộ khuếch đại không đảo)
**Bộ khuếch đại không đảo** là một bộ khuếch đại thuật toán có tín hiệu đặt vào đầu vào không đảo. Một cầu chia áp gồm $R_\mathrm{f}$ và $R_\mathrm{g}$ chạy từ đầu ra xuống đất, và điểm giữa của nó cấp cho đầu vào đảo. Hệ số khuếch đại của nó là $1 + R_\mathrm{f}/R_\mathrm{g}$, ít nhất bằng 1, và đầu ra cùng dấu với đầu vào.
:::

Bộ khuếch đại không đảo không lấy dòng điện từ nguồn của nó. MCP6002 cho đầu vào của nó là $\qty{1e13}{Ω}$ mắc song song với vài picôfara [@microchip2020mcp6002]. Ngay cả một nguồn $\qty{1}{MΩ}$ cũng chỉ mất một phần mười triệu hiệu điện thế của mình. Vì vậy bộ khuếch đại này hợp với một nguồn không cấp được dòng điện, như một cảm biến có điện trở Thévenin lớn.

Hãy lấy $R_\mathrm{f} = 0$ và bỏ $R_\mathrm{g}$ đi, như trong @fig:opa-noninverting (b). Khi đó đầu ra bằng đầu vào, $G = 1$. Mạch này là bộ lặp điện áp.

::: definition def:opa-follower (Bộ lặp điện áp)
**Bộ lặp điện áp** là một bộ khuếch đại thuật toán có đầu ra nối với đầu vào đảo và tín hiệu đặt vào đầu vào không đảo. Hệ số khuếch đại của nó bằng 1. Đầu vào của nó hầu như không lấy dòng điện, còn đầu ra của nó cấp được dòng điện của bộ khuếch đại thuật toán, cỡ miliampe với MCP6002.
:::

Hệ số khuếch đại bằng 1 thì dùng làm gì? Bộ lặp điện áp thay đổi điện trở mà tầng sau nhìn thấy, chứ không thay đổi hiệu điện thế. Theo @eq:ckt-meter-reading, một vôn kế $\qty{10}{MΩ}$ đo một nguồn $\qty{1}{MΩ}$ sẽ đọc thấp đi 9 %. Một bộ lặp điện áp đặt giữa chúng chỉ lấy khoảng $\qty{1}{pA}$ từ nguồn, nên nguồn giữ hiệu điện thế của mình sai không quá $\qty{1}{\mu V}$. Khi đó đầu ra của nó cấp cho vôn kế mà không bị hao hụt, vì điện trở ra của bộ lặp điện áp chỉ là một phần nhỏ của một ôm. Cái giá phải trả là điện áp lệch của bộ khuếch đại thuật toán, tới $\qty{4.5}{mV}$, giờ cộng vào số đọc.

::: figure fig:opa-buffer {fig=e2-05-buffer width=1}
Một mức chuẩn ở nửa nguồn. (a) Hai điện trở $\qty{100}{kΩ}$ chia $\qty{5.0}{V}$. Khi không có tải, điểm giữa ở $\qty{2.50}{V}$. Cầu chia áp có điện trở Thévenin $\qty{50}{kΩ}$, nên một tải $\qty{10}{kΩ}$ kéo nó xuống $\qty{0.42}{V}$. (b) Một bộ lặp điện áp đặt giữa cầu chia áp và tải. Cầu chia áp không thấy dòng điện nào và giữ nguyên $\qty{2.50}{V}$, còn đầu ra của bộ khuếch đại thuật toán cấp $\qty{0.25}{mA}$ cho tải.
:::

@fig:opa-buffer cho thấy cùng ý tưởng ấy với một cầu chia áp. Hai điện trở $\qty{100}{kΩ}$ tạo ra $\qty{2.50}{V}$ từ $\qty{5.0}{V}$, với điện trở Thévenin $\qty{50}{kΩ}$. Một tải $\qty{10}{kΩ}$ kéo điểm giữa xuống $\qty{2.5}{V} \times \qty{10}{kΩ}/\qty{60}{kΩ} = \qty{0.42}{V}$. Khi có bộ lặp điện áp ở giữa, cầu chia áp giữ nguyên $\qty{2.50}{V}$, và bộ khuếch đại thuật toán lấy dòng điện từ nguồn cấp cho tải. Các điện trở lớn trong cầu chia áp tốn ít dòng điện, ở đây là $\qty{25}{\mu A}$, và bộ lặp điện áp bù lại điện trở lớn của chúng.

## Một nguồn 5 V

Các mạch cho tới giờ có đất nằm giữa hai nguồn, nên đầu ra có thể lên trên hoặc xuống dưới đất. Nhiều mạch dùng bộ khuếch đại thuật toán chạy trên hai nguồn, chẳng hạn $\qty{+5}{V}$ và $\qty{-5}{V}$. Các bài thực hành của tập này chỉ có một nguồn, $\qty{5}{V}$ của cổng USB, và MCP6002 được làm cho việc đó. Đầu ra của nó đi từ $\qty{0.025}{V}$ đến $\qty{4.975}{V}$, và các đầu vào làm việc từ $\qty{-0.3}{V}$ đến $\qty{5.3}{V}$. Thế nhưng hình sin từ card âm thanh lại dao động cả trên lẫn dưới đất.

Cách giải quen thuộc là chọn một mức không mới. Một mức chuẩn $V_\mathrm{ref}$ ở nửa nguồn, $\qty{2.5}{V}$, thay cho đất trong mọi mạch của mục. Mỗi tín hiệu khi đó được tính từ $V_\mathrm{ref}$, và đầu ra có thể dao động $\qty{2.475}{V}$ về mỗi phía. Hai tụ điện cho tín hiệu đi vào và đi ra, để nguồn tín hiệu và tải không thấy $\qty{2.5}{V}$. Đó là các tụ ghép của Chương 4.

::: figure fig:opa-single-supply {fig=e2-05-single-supply width=1}
Bộ khuếch đại đảo của @ex:opa-minus-ten trên nguồn $\qty{5.0}{V}$ của USB. Hai điện trở $\qty{100}{kΩ}$ tạo ra mức chuẩn $V_\mathrm{ref} = \qty{2.5}{V}$, và tụ $\qty{10}{\mu F}$ mắc song song với điện trở dưới ngăn nhiễu của nguồn lọt vào. Đầu vào không đảo nằm ở $V_\mathrm{ref}$, nên hồi tiếp cũng giữ đầu vào đảo ở đó. Một tụ điện $\qty{10}{\mu F}$ ghép nguồn tín hiệu vào qua $R_\mathrm{in} = \qty{10}{kΩ}$. Tụ này thường là tụ điện hoá, cực dương quay về phía bộ khuếch đại thuật toán, nơi giữ bản tụ ấy ở $\qty{2.5}{V}$; nguồn tín hiệu trung bình ở $\qty{0}{V}$. Điện trở $R_\mathrm{f} = \qty{100}{kΩ}$ đặt hệ số khuếch đại bằng $-10$. Một tụ điện $\qty{0.1}{\mu F}$ ở chân nguồn được mắc theo bảng thông số [@microchip2020mcp6002].
:::

@fig:opa-single-supply cho thấy bộ khuếch đại đảo được lắp theo cách này. Đầu vào không đảo không lấy dòng điện, nên cầu chia áp có thể cấp thẳng cho nó, không cần bộ lặp điện áp. Tụ điện mắc song song với điện trở dưới tạo thành một bộ lọc thông thấp với $\qty{50}{kΩ}$ của cầu chia áp. Tần số gãy của nó là $1/(2\pi \times \qty{50}{kΩ} \times \qty{10}{\mu F}) = \qty{0.32}{Hz}$, nên gợn sóng của nguồn hầu như không tới được mức chuẩn. Khi mức chuẩn còn phải cấp cho một tải, nửa kia của vi mạch làm cho nó vững như trong @fig:opa-buffer (b).

::: example ex:opa-minus-ten (Bộ khuếch đại đảo có hệ số khuếch đại $-10$)
*Bài toán.* Đầu ra line của một card âm thanh cho một hình sin biên độ $\qty{0.20}{V}$. Hãy khuếch đại nó mười lần bằng mạch của @fig:opa-single-supply, với điện trở vào $\qty{10}{kΩ}$. Tìm đầu ra, dòng điện trong các điện trở, và đầu vào lớn nhất trước khi đầu ra bị xén đỉnh. Tìm tần số thấp nhất đi qua tụ điện ở đầu vào mà ít bị suy giảm.

*Lời giải.* $R_\mathrm{in} = \qty{10}{kΩ}$ đặt ra điện trở vào, và @eq:opa-inverting với $G = -10$ cần $R_\mathrm{f} = \qty{100}{kΩ}$. Đầu ra bằng $V_\mathrm{ref}$ trừ mười lần đầu vào: $\qty{2.5}{V} \mp \qty{2.0}{V}$, từ $\qty{0.5}{V}$ đến $\qty{4.5}{V}$. Dòng điện cực đại là $\qty{0.20}{V}/\qty{10}{kΩ} = \qty{20}{\mu A}$ trong cả hai điện trở. Đầu ra có thể rời $V_\mathrm{ref}$ tới $\qty{2.475}{V}$, nên biên độ đầu vào có thể lên tới $\qty{0.2475}{V}$. Tụ điện ở đầu vào và $R_\mathrm{in}$ tạo thành một bộ lọc thông cao. Tần số gãy của nó là $1/(2\pi \times \qty{10}{kΩ} \times \qty{10}{\mu F}) = \qty{1.6}{Hz}$, thấp hơn nhiều so với các âm thanh cần quan tâm.

*Kiểm tra.* Một card âm thanh vặn hết cỡ có thể cho khoảng $\qty{1}{V}$, quá bốn lần. Hãy bắt đầu với âm lượng nhỏ. Với các điện trở sai số 1 %, hệ số khuếch đại nằm giữa $-9{,}8$ và $-10{,}2$.
:::

::: figure fig:opa-inverting-wave {fig=e2-05-inverting-wave width=1}
Đầu ra của bộ khuếch đại trong @fig:opa-single-supply qua hai chu kì của tín hiệu $\qty{1}{kHz}$, đo so với đất. (a) Đầu vào biên độ $\qty{0.20}{V}$: đầu ra bị lộn ngược, lớn gấp mười lần, và có tâm ở $V_\mathrm{ref} = \qty{2.5}{V}$. (b) Đầu vào $\qty{0.30}{V}$ đòi tới $\qty{3.0}{V}$. Đầu ra dừng lại cách mỗi nguồn $\qty{25}{mV}$, và các đỉnh của hình sin bị cắt phẳng.
:::

@fig:opa-inverting-wave cho thấy cả hai trường hợp. Trong (b), bộ khuếch đại bị đòi nhiều hơn mức nguồn cho phép. Trong lúc đầu ra bị kẹt ở một nguồn, vòng hồi tiếp bị đứt, và hai quy tắc vàng không còn đúng. Khi đó đầu vào đảo rời khỏi $V_\mathrm{ref}$ và đi theo một phần của đầu vào. Đỉnh phẳng trên một hình sin là dấu hiệu của một tầng bị đòi nhiều hơn nguồn của nó.

## Bộ khuếch đại cộng

::: figure fig:opa-summing {fig=e2-05-summing width=0.8}
Bộ khuếch đại cộng. Mỗi đầu vào đẩy dòng điện riêng của nó vào đất ảo, $v_1/R_1$ và $v_2/R_2$, và tổng của chúng chạy qua $R_\mathrm{f}$. Đầu ra là $-R_\mathrm{f}(v_1/R_1 + v_2/R_2)$. Vì nút luôn ở không vôn, đầu vào này không ảnh hưởng tới đầu vào kia.
:::

Hãy thêm một điện trở vào thứ hai cho bộ khuếch đại đảo, như trong @fig:opa-summing. Mỗi đầu vào đẩy dòng điện riêng của nó vào đất ảo. Nút luôn ở không vôn, nên mỗi dòng điện chỉ phụ thuộc vào đầu vào của chính nó. Tổng chạy qua $R_\mathrm{f}$, và đầu ra là
$$ v_\mathrm{out} = -R_\mathrm{f}\left(\frac{v_1}{R_1} + \frac{v_2}{R_2}\right) . $$ {#eq:opa-summing}
Với các điện trở bằng nhau, đầu ra là tổng các đầu vào, lộn ngược. Với các điện trở khác nhau, mỗi đầu vào có trọng số riêng.

Đây là mạch của một bàn trộn âm. Lấy một tầng micrô cho $\qty{0.10}{V}$ và một điện thoại cho $\qty{1.0}{V}$, rồi trộn chúng với độ to như nhau, mỗi nguồn thành $\qty{1.0}{V}$. $R_\mathrm{f} = \qty{10}{kΩ}$ với $R_1 = \qty{1.0}{kΩ}$ cho micrô hệ số khuếch đại $-10$, còn $R_2 = \qty{10}{kΩ}$ cho điện thoại $-1$. Vặn nhỏ một đầu vào không làm thay đổi đầu vào kia, vì nút giữa chúng không dịch chuyển. Hai nguồn nối qua hai điện trở vào một điểm, không có bộ khuếch đại thuật toán, sẽ làm tải lẫn nhau.

## Bộ khuếch đại hiệu

::: figure fig:opa-difference {fig=e2-05-difference width=0.8}
Bộ khuếch đại hiệu. $v_1$ cấp cho đầu vào đảo qua $R_1$, với $R_2$ làm hồi tiếp; $v_2$ tới đầu vào không đảo qua một cầu chia áp gồm $R_1$ và $R_2$. Khi hai cặp điện trở bằng nhau, đầu ra là $(R_2/R_1)(v_2 - v_1)$, và một hiệu điện thế chung cho cả hai đầu vào không cho gì ở đầu ra.
:::

Đôi khi tín hiệu là hiệu của hai hiệu điện thế, không cái nào ở mức đất. Mạch cầu của @eq:ckt-bridge là một ví dụ. Hai điểm giữa của nó nằm gần nửa nguồn, và tín hiệu là hiệu nhỏ giữa chúng. Mạch của @fig:opa-difference lấy hiệu đó. Cầu chia áp cho đầu vào không đảo $v_+ = v_2R_2/(R_1 + R_2)$, và quy tắc thứ nhất cũng đặt đầu vào đảo ở đó. Dòng điện từ $v_1$ qua $R_1$ đi tiếp qua $R_2$. Giải ra đầu ra, ta được
$$ v_\mathrm{out} = \frac{R_2}{R_1}\,(v_2 - v_1) . $$ {#eq:opa-difference}
Một hiệu điện thế chung cho cả hai đầu vào bị triệt tiêu. Tuy vậy, hai đầu vào làm tải các nguồn của chúng theo hai cách khác nhau. $v_2$ luôn thấy $R_1 + R_2$. Khi $v_2$ nối đất, $v_1$ chỉ thấy $R_1$, vì khi đó đầu vào đảo là một đất ảo.

Sự triệt tiêu phụ thuộc vào độ khớp của hai cặp điện trở. Giả sử cả bốn điện trở đều là $\qty{10}{kΩ}$ với sai số 1 %. Trong trường hợp xấu nhất, một hiệu điện thế chung cho cả hai đầu vào khi đó tới đầu ra sau khi nhân với 0,02. Mạch cầu có $\qty{2.5}{V}$ trên cả hai đầu vào, nên tới $\qty{50}{mV}$ sai số xuất hiện ở đầu ra. Một tín hiệu vài milivôn sẽ chìm trong đó. Với những tín hiệu như thế, người ta bán các điện trở khớp nhau trên cùng một vi mạch, và có thể ghép ba bộ khuếch đại thuật toán thành một bộ khuếch đại đo lường [@horowitz2015, Chương 5].

::: check chk:opa-amplifiers
1. Thiết kế một bộ khuếch đại đảo có hệ số khuếch đại $-4{,}7$ với điện trở vào $\qty{22}{kΩ}$. Hệ số khuếch đại từ một nguồn $\qty{2.2}{kΩ}$ là bao nhiêu?
2. Một bộ khuếch đại không đảo có $R_\mathrm{f} = \qty{39}{kΩ}$ và $R_\mathrm{g} = \qty{10}{kΩ}$. Tìm hệ số khuếch đại của nó và biên độ đầu vào lớn nhất quanh $V_\mathrm{ref}$ trên nguồn $\qty{5.0}{V}$.
3. Ba đầu vào qua ba điện trở $\qty{30}{kΩ}$ cấp cho một bộ khuếch đại cộng có $R_\mathrm{f} = \qty{10}{kΩ}$. Nó tính gì?
4. Trong @fig:opa-difference, $R_1 = \qty{10}{kΩ}$ và $R_2 = \qty{100}{kΩ}$. Tìm đầu ra khi $v_1 = \qty{2.50}{V}$ và $v_2 = \qty{2.51}{V}$, với $V_\mathrm{ref}$ thay cho đất.
:::
