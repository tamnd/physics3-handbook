---
title: Hai ngưỡng
source: content/E2-electronics/06-feedback-and-stability/04-fbk-schmitt.md
source_hash: "d7ec58b2"
translator: agent
reviewed_by: ""
---

Các mạch dao động của mục trước tạo ra hàm sin, và chúng cần một hệ số khuếch đại đặt đúng giá trị. Nhiều mạch lại cần sóng vuông: xung nhịp cho một bộ đếm, tiếng kêu cho một cái còi, một ngọn đèn nhấp nháy. Sóng vuông dễ có hơn từ một vòng biết lật trạng thái. Mục này bắt đầu từ một bộ so sánh, cho nó hồi tiếp dương và hai ngưỡng, rồi thêm một tụ điện để nó tự lật.

## Bộ so sánh bị dội

Một bộ khuếch đại thuật toán không có hồi tiếp là một bộ so sánh, như @fig:opa-open-loop đã cho thấy. Đưa một tín hiệu chậm vào đầu vào đảo và một hiệu điện thế cố định vào đầu vào kia. Đầu ra nằm ở một mức nguồn khi tín hiệu thấp hơn hiệu điện thế cố định, và ở mức nguồn kia khi tín hiệu cao hơn. Lấy một cảm biến ánh sáng lúc chạng vạng cần bật đèn, hay một nhiệt kế cần bật quạt. Hiệu điện thế của nó tăng chậm qua ngưỡng, mỗi giây vài vôn.

Tín hiệu thật nào cũng mang nhiễu. Gần ngưỡng, nhiễu đẩy tín hiệu qua lại ngưỡng nhiều lần. Bộ so sánh theo từng lần cắt ấy, vì đầu ra của nó thay đổi với tốc độ $\qty{0.6}{V/\mu s}$ và đi hết một lượt chỉ mất chừng $\qty{8}{\mu s}$. Thế là đầu ra nhảy giữa hai mức nguồn vài chục lần rồi mới yên. Đèn chập chờn, và một bộ đếm nối sau bộ so sánh đếm cả từng lần nhảy. Hiện tượng này gọi là *dội*.

::: figure fig:fbk-chatter {fig=e2-06-chatter width=1 interactive=fbk-schmitt}
Một tín hiệu dốc tăng $\qty{10}{V/s}$ từ $\qty{2.1}{V}$ tới $\qty{2.9}{V}$ trong $\qty{80}{ms}$, với nhiễu $\qty{20}{mV}$ hiệu dụng, đặt vào đầu vào đảo của một MCP6002 chạy ở $\qty{5.0}{V}$. (a) Một bộ so sánh có ngưỡng ở $\qty{2.50}{V}$: đầu ra của nó đổi 27 lần, lần đầu ở $\qty{36.5}{ms}$. (b) Trigơ Schmitt của @fig:fbk-schmitt, có hai ngưỡng ở $\qty{2.725}{V}$ và $\qty{2.275}{V}$: đầu ra chỉ xuống một lần, ở $\qty{60.6}{ms}$, rồi nằm yên ở mức thấp. Trong hình động, bạn đặt mức nhiễu và khoảng hở giữa hai ngưỡng.
:::

@fig:fbk-chatter (a) cho thấy điều đó với tín hiệu dốc $\qty{10}{V/s}$ và nhiễu $\qty{20}{mV}$ hiệu dụng. Nhiễu đưa tín hiệu qua ngưỡng trong suốt lúc tín hiệu dốc còn cách ngưỡng vài chục milivôn. Đầu ra đổi 27 lần, từ $\qty{36.5}{ms}$ tới $\qty{42.5}{ms}$. Tín hiệu sạch hơn thì dội ít hơn, nhưng không tín hiệu nào hết nhiễu. Tín hiệu chậm hơn thì dội lâu hơn.

Cách chữa là dời ngưỡng đi ngay khi đầu ra đã lật. Sau khi đầu ra xuống, ngưỡng nên hạ xuống dưới tín hiệu, ngoài tầm với của nhiễu. Sau khi đầu ra lên lại, ngưỡng nên trở về chỗ cũ. Chính đầu ra có thể dời ngưỡng, nhờ một phần của nó được đưa về đầu vào kia. Khi đó hồi tiếp là hồi tiếp dương.

## Trigơ Schmitt

::: figure fig:fbk-schmitt {fig=e2-06-schmitt width=1}
(a) Trigơ Schmitt. Đầu vào đi tới đầu vào đảo của một nửa MCP6002 chạy ở $\qty{5.0}{V}$. Điện trở $R_1 = \qty{10}{kΩ}$ nối tới mức tham chiếu $V_\mathrm{ref} = \qty{2.5}{V}$ và điện trở $R_2 = \qty{100}{kΩ}$ nối tới đầu ra đưa phần $\beta_\mathrm{f} = R_1/(R_1 + R_2) = 1/11$ về đầu vào không đảo. (b) Đầu ra theo đầu vào. Đầu vào đi lên làm đầu ra xuống thấp ở $V_\mathrm{T+} = \qty{2.725}{V}$, và đầu vào đi xuống làm đầu ra lên cao ở $V_\mathrm{T-} = \qty{2.275}{V}$. Giữa hai ngưỡng, đầu ra tùy thuộc vào việc đầu vào đến từ phía nào.
:::

@fig:fbk-schmitt (a) là sơ đồ mạch. Đầu vào vẫn đi tới đầu vào đảo như trước. Hai điện trở làm thành một cầu chia giữa đầu ra và mức tham chiếu, và điểm giữa của nó cấp cho đầu vào không đảo. Với một bộ khuếch đại, hồi tiếp này đi nhầm đầu vào.

::: derivation der:fbk-schmitt (Hai ngưỡng của trigơ Schmitt) {lean="none: physics3-lean does not state the Schmitt trigger yet; it is asked for, with its two thresholds and their gap"}
Đầu vào không đảo nằm trên cầu chia gồm $R_1$ và $R_2$, nên hiệu điện thế của nó là
$$ v_+ = V_\mathrm{ref} + \beta_\mathrm{f}\,(v_\mathrm{out} - V_\mathrm{ref}) , \qquad \beta_\mathrm{f} = \frac{R_1}{R_1 + R_2} . $$
Đầu ra ở mức cao $V_\mathrm{OH}$ khi đầu vào còn thấp hơn $v_+$. Nó xuống khi đầu vào vượt $v_+$, và ngưỡng cho đầu vào đi lên là $V_\mathrm{T+} = V_\mathrm{ref} + \beta_\mathrm{f}\,(V_\mathrm{OH} - V_\mathrm{ref})$. Khi đầu ra đã ở mức thấp $V_\mathrm{OL}$, ngưỡng đã dời xuống, và đầu ra chỉ lên lại khi đầu vào xuống dưới $V_\mathrm{T-} = V_\mathrm{ref} - \beta_\mathrm{f}\,(V_\mathrm{ref} - V_\mathrm{OL})$. Khoảng hở giữa hai ngưỡng là
$$ V_\mathrm{T+} - V_\mathrm{T-} = \beta_\mathrm{f}\,(V_\mathrm{OH} - V_\mathrm{OL}) . $$ {#eq:fbk-schmitt}
:::

Với $R_1 = \qty{10}{kΩ}$ và $R_2 = \qty{100}{kΩ}$, ta có $\beta_\mathrm{f} = 1/11 = 0{,}0909$. MCP6002 ở $\qty{5.0}{V}$ cho đầu ra từ $\qty{0.025}{V}$ tới $\qty{4.975}{V}$, nên hai ngưỡng nằm ở $\qty{2.725}{V}$ và $\qty{2.275}{V}$. Khoảng hở là $\qty{0.450}{V}$, lớn hơn nhiều so với tầm mà nhiễu $\qty{20}{mV}$ hiệu dụng vươn tới. Trên @fig:fbk-chatter (b), đầu ra xuống một lần khi tín hiệu dốc vượt $\qty{2.725}{V}$, rồi nằm yên ở mức thấp. Mức tham chiếu không được xê dịch khi $R_1$ lấy dòng từ nó. Một cầu chia hai điện trở, nối tiếp bằng nửa thứ hai của MCP6002 mắc thành mạch lặp, cho một mức tham chiếu như thế.

Vì sao đầu ra lật dứt khoát đến vậy? Khi đầu ra đang cao và đầu vào nhích dần tới $v_+$, bộ khuếch đại thuật toán bắt đầu hạ đầu ra. Điều đó hạ $v_+$, làm hiệu giữa hai đầu vào lớn thêm, và đầu ra lại hạ nhanh hơn. Hệ số khuếch đại vòng là $A\beta_\mathrm{f}$, cỡ $36\,000$ với MCP6002, lớn hơn 1 rất nhiều. Một thay đổi được đưa về cùng dấu sẽ lớn mãi cho tới khi đầu ra chạm mức nguồn kia. Hồi tiếp dương với hệ số khuếch đại vòng lớn hơn 1 và không có độ trễ thì không dao động. Nó đưa đầu ra tới một mức nguồn và giữ ở đó.

::: definition def:fbk-schmitt (Trigơ Schmitt)
**Trigơ Schmitt** là một bộ so sánh có hồi tiếp dương với hai ngưỡng. Đầu vào đi lên làm đầu ra lật ở ngưỡng trên $V_\mathrm{T+}$, và đầu vào đi xuống làm nó lật lại ở ngưỡng dưới $V_\mathrm{T-}$. Giữa hai ngưỡng, đầu ra giữ trạng thái cuối cùng của nó.
:::

Vậy đầu ra phụ thuộc vào quá khứ của đầu vào, không chỉ vào giá trị hiện tại. Đó là [[hysteresis|hiện tượng trễ]], như từ trễ của sắt ở E1 (@sec:mmt-ferro), ở đây trong một mạch điện, và @fig:fbk-schmitt (b) là chu trình trễ của nó. Ở sắt, mỗi vòng chu trình tốn năng lượng. Ở mạch điện, chu trình lại là điều ta muốn: nó là trí nhớ giúp mạch bỏ qua nhiễu.

Trigơ này phổ biến đến mức có sẵn trong các vi mạch logic. Vi mạch 74HC14 chứa sáu cổng đảo, mỗi cổng có hai ngưỡng, trong một vỏ mười bốn chân. Bảng dữ liệu của nó cho các ngưỡng ở $\qty{4.5}{V}$ và $\qty{25}{°C}$ [@ti2025sn74hc14]. Ngưỡng trên nằm trong khoảng từ $\qty{1.55}{V}$ tới $\qty{3.13}{V}$, điển hình là $\qty{2.5}{V}$. Ngưỡng dưới nằm trong khoảng từ $\qty{0.9}{V}$ tới $\qty{2.45}{V}$, điển hình là $\qty{1.6}{V}$. Khoảng hở ít nhất là $\qty{0.4}{V}$ và nhiều nhất là $\qty{2.1}{V}$. Như vậy vi mạch hứa có khoảng hở, nhưng để vị trí của từng ngưỡng rất rộng.

## Mạch dao động tích thoát

::: figure fig:fbk-relaxation {fig=e2-06-relaxation width=1}
(a) Một mạch dao động tích thoát: trigơ Schmitt của @fig:fbk-schmitt với $R_1 = R_2 = \qty{100}{kΩ}$, nên $\beta_\mathrm{f} = 1/2$, cùng điện trở $R = \qty{10}{kΩ}$ từ đầu ra tới tụ điện $C = \qty{100}{nF}$ ở đầu vào đảo. (b) Hiệu điện thế trên tụ điện (màu nhấn) chạy giữa hai ngưỡng $\qty{3.74}{V}$ và $\qty{1.26}{V}$ theo các cung nạp và phóng. Đầu ra (nét mực) là một sóng vuông. Mỗi nửa kéo dài $RC\ln 3 = \qty{1.10}{ms}$, và tần số là $\qty{455}{Hz}$.
:::

Giờ hãy bỏ tín hiệu vào, và cấp cho đầu vào đảo từ chính đầu ra qua một điện trở $R$, với một tụ điện $C$ xuống đất, như trên @fig:fbk-relaxation (a). Giả sử đầu ra đang cao. Tụ điện nạp qua $R$ về phía mức cao của đầu ra. Khi hiệu điện thế của nó tới $V_\mathrm{T+}$, đầu ra xuống. Giờ tụ điện phóng về phía mức thấp của đầu ra, còn ngưỡng đã dời xuống $V_\mathrm{T-}$. Khi tụ điện tới ngưỡng này, đầu ra lên, và chu kì bắt đầu lại. Mạch có hai vòng: một vòng dương nhanh để lật, và một vòng âm chậm qua $R$ và $C$ để kéo lần lật tiếp theo về.

::: example ex:fbk-relaxation (Một mạch dao động tích thoát ở 455 Hz)
*Bài toán.* Mạch dao động trên @fig:fbk-relaxation có $\beta_\mathrm{f} = 1/2$, $R = \qty{10}{kΩ}$ và $C = \qty{100}{nF}$. MCP6002 chạy ở $\qty{5.0}{V}$ với $V_\mathrm{ref} = \qty{2.5}{V}$, và đầu ra của nó đi từ $\qty{0.025}{V}$ tới $\qty{4.975}{V}$. Tìm hai ngưỡng, thời gian của mỗi nửa chu kì và tần số.

*Lời giải.* Đầu ra cao hơn hoặc thấp hơn mức tham chiếu $\qty{2.475}{V}$, nên hai ngưỡng là $V_\mathrm{ref} \pm \qty{2.475}{V}/2$, tức $\qty{3.7375}{V}$ và $\qty{1.2625}{V}$. Một tụ điện nạp qua $R$ về phía $V_\mathrm{OH}$ đi từ $V_\mathrm{T-}$ tới $V_\mathrm{T+}$ trong thời gian
$$ t_1 = RC\ln\frac{V_\mathrm{OH} - V_\mathrm{T-}}{V_\mathrm{OH} - V_\mathrm{T+}} = RC\ln\frac{\qty{3.7125}{V}}{\qty{1.2375}{V}} = RC\ln 3 = \qty{1.10}{ms} . $$
Lúc phóng là cùng bức tranh ấy lộn ngược, và mất thời gian bằng như vậy. Chu kì là $2RC\ln 3 = \qty{2.197}{ms}$, và tần số là $\qty{455}{Hz}$.

*Kiểm tra.* Với đầu ra lệch đều hai phía quanh mức tham chiếu, các bước như trên cho
$$ T = 2RC\ln\frac{1 + \beta_\mathrm{f}}{1 - \beta_\mathrm{f}} , $$ {#eq:fbk-relaxation}
và $\beta_\mathrm{f} = 1/2$ lại cho $2RC\ln 3$. Hiệu điện thế nguồn không còn trong công thức. Mỗi sườn của sóng vuông mất $\qty{4.95}{V}/(\qty{0.6}{V/\mu s}) = \qty{8.25}{\mu s}$, tức 0,75 % của nửa chu kì, nên tốc độ biến thiên hầu như không làm tần số xê dịch.
:::

::: definition def:fbk-relaxation (Mạch dao động tích thoát)
**Mạch dao động tích thoát** nạp một tụ điện cho tới khi hiệu điện thế của nó chạm một ngưỡng. Khi đó mạch lật, và tụ điện nạp ngược lại về phía ngưỡng thứ hai. Chu kì do hằng số thời gian $RC$ và hai ngưỡng quyết định.
:::

Mạch dao động tích thoát không tuân theo điều kiện Barkhausen ở một tần số nào. Không có hàm sin, cũng không có cộng hưởng. Tụ điện đi theo các cung hàm mũ, và đầu ra là một sóng vuông đầy hài. Chu kì tùy thuộc vào chỗ đặt hai ngưỡng, không tùy vào một bộ lọc. Hệ số $\beta_\mathrm{f}$ nhỏ hơn đưa hai ngưỡng lại gần nhau và làm chu kì ngắn đi. @eq:fbk-relaxation cho $T = 0{,}365RC$ khi $\beta_\mathrm{f} = 1/11$ và $3{,}22RC$ khi $\beta_\mathrm{f} = 2/3$.

Một cổng của 74HC14 cho mạch dao động tích thoát rẻ nhất. Một điện trở nối từ đầu ra về đầu vào của cổng, và một tụ điện nối từ đầu vào xuống đất. Đầu vào của 74HC14 hầu như không lấy dòng, theo bảng dữ liệu là dưới $\qty{1}{\mu A}$, nên chỉ $R$ và $C$ quyết định các cung. Khi đầu ra cao, tụ điện nạp về phía hiệu điện thế nguồn $V$ cho tới khi chạm ngưỡng trên. Rồi đầu ra xuống, và tụ điện phóng về phía đất cho tới khi chạm ngưỡng dưới. Hai nửa chu kì cộng lại thành
$$ \frac{T}{RC} = \ln\frac{V - V_\mathrm{T-}}{V - V_\mathrm{T+}} + \ln\frac{V_\mathrm{T+}}{V_\mathrm{T-}} . $$
Với các ngưỡng điển hình ở $\qty{4.5}{V}$, $T = 0{,}818RC$, và $\qty{10}{kΩ}$ với $\qty{100}{nF}$ cho $\qty{1.22}{kHz}$. Nhưng các ngưỡng của bảng dữ liệu cho phép xa hơn nhiều. Khoảng hở $\qty{0.4}{V}$ quanh mức giữa, ở $\qty{2.5}{V}$ và $\qty{2.1}{V}$, cho $0{,}357RC$. Khoảng hở $\qty{2.1}{V}$, từ $\qty{3.13}{V}$ xuống $\qty{1.03}{V}$, cho $2{,}04RC$. Với cùng $R$ và $C$, hai vi mạch có thể chênh nhau về tần số gần sáu lần. Muốn tần số do điện trở và tụ điện quyết định, hai ngưỡng phải là những phần cố định của hiệu điện thế nguồn. Mạch định thời 555 ở mục sau làm được như thế.

::: check chk:fbk-schmitt
1. Một trigơ Schmitt như trên @fig:fbk-schmitt có $R_1 = \qty{10}{kΩ}$ và $R_2 = \qty{47}{kΩ}$. Tìm hai ngưỡng và khoảng hở giữa chúng khi nguồn là $\qty{5.0}{V}$.
2. Giá trị $\beta_\mathrm{f}$ nào làm chu kì của @eq:fbk-relaxation bằng $2RC$?
3. Trên @fig:fbk-chatter, nhiễu $\qty{0.10}{V}$ hiệu dụng làm cả trigơ Schmitt lật nhiều hơn một lần nếu khoảng hở là $\qty{0.20}{V}$. Giải thích vì sao, và đề xuất một khoảng hở.
:::
