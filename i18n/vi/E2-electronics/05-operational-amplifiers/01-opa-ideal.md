---
title: Một hệ số khuếch đại rất lớn
source: content/E2-electronics/05-operational-amplifiers/01-opa-ideal.md
source_hash: "984af5b0"
translator: agent
reviewed_by: ""
---

Bộ khuếch đại thuật toán có hệ số khuếch đại lớn đến mức người ta không biết rõ nó là bao nhiêu. Mục này bắt đầu từ hệ số khuếch đại ấy và tìm xem ở đâu đầu ra không bị kẹt ở một nguồn. Mục cho thấy hồi tiếp làm cho độ lớn của hệ số khuếch đại gần như không còn quan trọng. Từ đó có hai quy tắc khiến việc thiết kế mạch dùng bộ khuếch đại thuật toán chỉ còn là vài dòng tính toán. Các con số là của MCP6002 [@microchip2020mcp6002].

## Hệ số khuếch đại vòng hở

::: figure fig:opa-model {fig=e2-05-model width=0.9}
(a) Kí hiệu của bộ khuếch đại thuật toán. Đầu vào đảo mang dấu trừ, đầu vào không đảo mang dấu cộng; đầu ra rời khỏi đỉnh tam giác. Các chân nguồn, ở đây là $\qty{5.0}{V}$ và đất, thường được bỏ khỏi hình vẽ. (b) Mô hình của nó: không có dòng điện chạy vào các đầu vào, và đầu ra là một nguồn $A_0(v_+ - v_-)$, bị giữ giữa hai nguồn.
:::

Bộ khuếch đại thuật toán có hai đầu vào, một đầu ra và hai chân nguồn, như trong @fig:opa-model. Đầu vào ghi $+$ là đầu vào *không đảo*, còn đầu vào ghi $-$ là đầu vào *đảo*. Hiệu điện thế của chúng là $v_+$ và $v_-$, đo so với đất, giống như đầu ra $v_\mathrm{out}$. Bộ khuếch đại thuật toán khuếch đại hiệu của hai đầu vào:
$$ v_\mathrm{out} = A_0\,(v_+ - v_-) , $$ {#eq:opa-open}
trong đó $A_0$ là *hệ số khuếch đại vòng hở*, tức hệ số khuếch đại khi không có gì nối quanh vi mạch. Đầu ra không thể ra khỏi khoảng của các nguồn. MCP6002 trên nguồn $\qty{5.0}{V}$ lên tới cách mỗi nguồn $\qty{25}{mV}$ khi có tải $\qty{10}{kΩ}$, tức là từ $\qty{0.025}{V}$ đến $\qty{4.975}{V}$.

::: definition def:opa-op-amp (Bộ khuếch đại thuật toán)
**Bộ khuếch đại thuật toán** là một bộ khuếch đại có hai đầu vào và một đầu ra. Đầu ra của nó bằng hiệu của hai hiệu điện thế vào nhân với một hệ số khuếch đại rất lớn $A_0$, trong khoảng của các nguồn. Các đầu vào của nó hầu như không lấy dòng điện.
:::

$A_0$ lớn đến đâu? Bảng thông số của MCP6002 cho giá trị điển hình là 112 dB, tức $10^{112/20} = 398\,000$. Nó hứa ít nhất là 88 dB, tức $25\,100$. Vậy hai vi mạch cùng một cuộn có thể chênh nhau 16 lần. Hệ số khuếch đại còn thay đổi theo nhiệt độ, và ở phần sau của chương nó giảm theo tần số.

::: figure fig:opa-open-loop {fig=e2-05-open-loop width=0.9}
Đầu ra của MCP6002 trên nguồn $\qty{5.0}{V}$ theo hiệu của hai đầu vào, khi không có hồi tiếp. Đường dốc là vi mạch điển hình, $A_0 = 398\,000$: đầu ra đi từ nguồn này sang nguồn kia trong $\qty{12}{\mu V}$. Đường thoải hơn là vi mạch có hệ số khuếch đại nhỏ nhất theo bảng thông số, $25\,100$, cần tới $\qty{0.20}{mV}$. Cả hai được vẽ qua điểm giữa của nguồn tại hiệu bằng không, như với một vi mạch không có điện áp lệch. Một vi mạch thật có điện áp lệch tới $\qty{4.5}{mV}$, xa ngoài trục, nên đường của nó có thể cắt ở bất cứ đâu trong khoảng ấy [@microchip2020mcp6002].
:::

@fig:opa-open-loop vẽ @eq:opa-open cùng với giới hạn của nguồn. Để đưa đầu ra đi hết khoảng $\qty{4.95}{V}$ của nó, vi mạch điển hình cần một hiệu $\qty{4.95}{V}/398\,000 = \qty{12}{\mu V}$ ở các đầu vào. Ra ngoài cửa sổ hẹp này, đầu ra nằm ở nguồn này hoặc nguồn kia. Cửa sổ hẹp hơn nhiều so với bất kì sai số nào của vi mạch. Bảng thông số cho phép các đầu vào có điện áp lệch tới $\qty{4.5}{mV}$. Đó là một hiệu mà vi mạch tự thêm vào các đầu vào của mình, gấp 360 lần bề rộng của cửa sổ. Vì thế bạn thậm chí không thể nói cửa sổ nằm ở đâu, sai trong vòng vài milivôn.

Vậy một bộ khuếch đại thuật toán không có gì quanh nó không phải là một bộ khuếch đại hữu ích. Đầu ra của nó nhảy từ nguồn này sang nguồn kia khi hiệu của hai đầu vào đổi dấu. Điều đó biến nó thành một bộ so sánh, linh kiện cho biết hiệu điện thế nào lớn hơn, và Chương 6 dùng nó như thế. Để khuếch đại, mạch phải giữ các đầu vào bên trong cửa sổ, và giữ chúng ở đó khi tín hiệu vào thay đổi.

## Hồi tiếp

::: figure fig:opa-loop {fig=e2-05-loop width=1}
(a) Bộ khuếch đại không đảo của @fig:opa-predict. Cầu chia áp gồm $R_\mathrm{f}$ và $R_\mathrm{g}$ đưa phần $\beta_\mathrm{f} = R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$ của đầu ra về đầu vào đảo. (b) Cùng mạch ấy dưới dạng một vòng. Bộ khuếch đại thuật toán khuếch đại hiệu giữa đầu vào và hiệu điện thế hồi tiếp lên $A_0$ lần. Cầu chia áp lấy phần $\beta_\mathrm{f}$ của đầu ra đưa vòng trở lại.
:::

@fig:opa-loop (a) nối đầu ra với đầu vào đảo qua một cầu chia áp. Tín hiệu vào đi tới đầu vào không đảo. Cầu chia áp cho đầu vào đảo một phần cố định của đầu ra,
$$ v_- = \beta_\mathrm{f}\,v_\mathrm{out} , \qquad \beta_\mathrm{f} = \frac{R_\mathrm{g}}{R_\mathrm{f} + R_\mathrm{g}} , $$ {#eq:opa-beta}
vì đầu vào không lấy dòng điện. $\beta_\mathrm{f}$ là hệ số hồi tiếp, một số nằm giữa 0 và 1.

::: derivation der:opa-loop (Hệ số khuếch đại của bộ khuếch đại thuật toán có hồi tiếp) {lean="none: physics3-lean does not state the gain of a loop with feedback yet; it is asked for, with its limit as the open-loop gain grows"}
Thay $v_+ = v_\mathrm{in}$ và $v_- = \beta_\mathrm{f}v_\mathrm{out}$ vào @eq:opa-open: $v_\mathrm{out} = A_0(v_\mathrm{in} - \beta_\mathrm{f}v_\mathrm{out})$. Gom $v_\mathrm{out}$ về vế trái. Hệ số khuếch đại vòng kín là
$$ G = \frac{v_\mathrm{out}}{v_\mathrm{in}} = \frac{A_0}{1 + A_0\beta_\mathrm{f}} = \frac{1}{\beta_\mathrm{f}}\cdot\frac{1}{1 + 1/(A_0\beta_\mathrm{f})} . $$ {#eq:opa-loop}
Khi $A_0\beta_\mathrm{f}$ lớn, thừa số cuối gần bằng 1, và $G \to 1/\beta_\mathrm{f}$ khi $A_0 \to \infty$. Sai số tương đối của hệ số khuếch đại vào khoảng $1/(A_0\beta_\mathrm{f})$.
:::

Kết quả cho biết hệ số khuếch đại do cầu chia áp đặt ra, chứ không phải do vi mạch. Tích $A_0\beta_\mathrm{f}$ là hệ số khuếch đại đi hết một vòng, và Chương 6 gọi nó là hệ số khuếch đại vòng. Khi tích ấy lớn, hệ số khuếch đại vòng kín bằng $1/\beta_\mathrm{f}$, một tỉ số của hai điện trở. Hệ số khuếch đại vòng hở chỉ góp mặt qua số hiệu chỉnh nhỏ $1/(A_0\beta_\mathrm{f})$.

Vì sao đầu ra dừng lại? Giả sử đầu ra quá cao. Khi đó cầu chia áp nâng $v_-$ lên trên $v_+$, hiệu trở thành âm, và đầu ra giảm. Nếu đầu ra quá thấp, cùng lập luận ấy nâng nó lên. Đầu ra chỉ đứng yên ở chỗ $v_-$ gần bằng $v_+$. Bộ điều nhiệt cũng làm việc như vậy: nó bật lò sưởi khi dưới nhiệt độ đặt và tắt khi vượt lên trên. Đây là hồi tiếp âm, vì hiệu điện thế hồi tiếp đi vào đầu vào đảo và chống lại sự thay đổi. Cũng cầu chia áp ấy mà nối vào đầu vào không đảo thì sẽ đẩy đầu ra đi xa hơn theo hướng nó đang đi, tới một nguồn.

::: example ex:opa-sixteen (Hệ số khuếch đại nhỏ hơn mười sáu lần)
*Bài toán.* Bộ khuếch đại của @fig:opa-predict có $R_\mathrm{f} = \qty{100}{kΩ}$ và $R_\mathrm{g} = \qty{10}{kΩ}$, với $\qty{0.20}{V}$ ở đầu vào. Tìm đầu ra với MCP6002 điển hình và với vi mạch có hệ số khuếch đại vòng hở nhỏ nhất. Tìm hiệu của hai đầu vào trong mỗi trường hợp. Điện áp lệch của vi mạch có thể làm đầu ra dịch đi bao nhiêu?

*Lời giải.* Cầu chia áp cho $\beta_\mathrm{f} = \qty{10}{kΩ}/\qty{110}{kΩ} = 1/11$. Với vi mạch điển hình, $A_0\beta_\mathrm{f} = 398\,000/11 = 36\,200$. Theo @eq:opa-loop, $G = 11/(1 + 1/36\,200) = 10{,}9997$, và đầu ra là $\qty{2.19994}{V}$. Với vi mạch có hệ số khuếch đại nhỏ nhất, $A_0\beta_\mathrm{f} = 25\,100/11 = 2280$, và $G = 11/(1 + 1/2280) = 10{,}9952$. Đầu ra của nó là $\qty{2.1990}{V}$. Hệ số $A_0$ thay đổi 16 lần làm đầu ra đổi $\qty{0.9}{mV}$, tức 0,04 %. Hiệu của hai đầu vào là $v_\mathrm{out}/A_0$: $\qty{5.5}{\mu V}$ với vi mạch điển hình và $\qty{88}{\mu V}$ với vi mạch kia. Các con số này chỉ so sánh hệ số khuếch đại. Điện áp lệch tới $\qty{4.5}{mV}$ tác dụng như một nguồn nhỏ mắc nối tiếp với đầu vào. Hệ số khuếch đại 11 biến nó thành tới $11 \times \qty{4.5}{mV} = \qty{50}{mV}$ ở đầu ra. Lượng này như nhau với mọi đầu vào, nên nó dịch đầu ra đi mà không làm thay đổi hệ số khuếch đại.

*Kiểm tra.* Một vôn kế hiện $\qty{2.20}{V}$ với hai chữ số thập phân không thể phân biệt được hai hệ số khuếch đại, vì $\qty{0.9}{mV}$ nhỏ hơn chữ số cuối của nó. Nó lại phân biệt được hai điện áp lệch, vốn có thể dịch đầu ra tới $\qty{50}{mV}$. Hãy đọc đầu ra ở hai đầu vào đã biết, chẳng hạn $\qty{0.10}{V}$ và $\qty{0.30}{V}$. Độ dốc của đường thẳng là hệ số khuếch đại, còn điện áp lệch nằm trong tung độ gốc của nó. Các điện trở quan trọng hơn nhiều so với hệ số khuếch đại của vi mạch. Hai điện trở sai số 1 % có thể làm $1 + R_\mathrm{f}/R_\mathrm{g}$ thay đổi tới 1,8 %, gấp bốn mươi lần.
:::

::: figure fig:opa-gain-vs-a {fig=e2-05-gain-vs-a width=0.9 interactive=opa-golden-rules}
Hệ số khuếch đại vòng kín của bộ khuếch đại trong @fig:opa-loop, với $\beta_\mathrm{f} = 1/11$, theo hệ số khuếch đại vòng hở $A_0$ trên thang logarit. Đường nét đứt là $1/\beta_\mathrm{f} = 11$. Hệ số khuếch đại bằng một nửa giá trị lí tưởng ở chỗ $A_0\beta_\mathrm{f} = 1$, tức $A_0 = 11$, và sai không quá 1 % từ $A_0 = 1100$ trở lên. Dải tô xám là khoảng của MCP6002, từ $25\,100$ đến $398\,000$, nơi đường cong nằm phẳng.
:::

@fig:opa-gain-vs-a kể trọn câu chuyện. Dưới $A_0 = 11$, vòng hồi tiếp làm được rất ít, và hệ số khuếch đại đi theo $A_0$. Từ khoảng $A_0 = 1000$ trở lên, hệ số khuếch đại hầu như không rời khỏi 11. Bộ khuếch đại thuật toán làm việc ở rất xa trên phần phẳng. Một hệ số khuếch đại khổng lồ chỉ biết trong phạm vi 16 lần đã trở thành hệ số khuếch đại 11, biết chính xác ngang với hai điện trở.

## Hai quy tắc vàng

::: figure fig:opa-rules {fig=e2-05-rules width=0.8}
Hai quy tắc vàng trong bộ khuếch đại của @fig:opa-predict, với vi mạch điển hình và không có điện áp lệch. Đầu vào đảo nằm dưới đầu vào không đảo $\qty{5.5}{\mu V}$, nhỏ hơn rất nhiều so với mức vôn kế đọc được. Một vi mạch thật cộng thêm điện áp lệch của nó, tới $\qty{4.5}{mV}$, nên hai đầu vào bằng nhau trong phạm vi điện áp lệch. Các đầu vào lấy khoảng $\qty{1}{pA}$, nên toàn bộ dòng điện của cầu chia áp, $\qty{20}{\mu A}$, chạy qua cả hai điện trở.
:::

@ex:opa-sixteen cho thấy hệ số khuếch đại hữu hạn để lại một hiệu nhỏ giữa hai đầu vào. Đầu ra vẫn nằm trong khoảng vài vôn của nó. Vậy khi có hồi tiếp, hệ số khuếch đại để lại một hiệu nhiều nhất bằng biên độ dao động của đầu ra chia cho $A_0$. Hiệu đó là vài micrôvôn với vi mạch điển hình và tới $\qty{0.2}{mV}$ với vi mạch kém nhất. Điện áp lệch cộng thêm tới $\qty{4.5}{mV}$, nên hai đầu vào bằng nhau trong phạm vi điện áp lệch, cỡ vài milivôn. Phần lớn các tín hiệu lớn hơn thế rất nhiều. Còn các đầu vào của MCP6002 chỉ lấy khoảng $\qty{1}{pA}$, một phần hai mươi triệu của dòng $\qty{20}{\mu A}$ trong cầu chia áp. Hai sự kiện này, vẽ trong @fig:opa-rules, là tất cả những gì phần lớn các thiết kế cần.

::: definition def:opa-rules (Hai quy tắc vàng của bộ khuếch đại thuật toán)
**Hai quy tắc vàng của bộ khuếch đại thuật toán** đúng cho bộ khuếch đại thuật toán có hồi tiếp âm và có đầu ra nằm trong khoảng của nó. (1) Đầu ra làm mọi điều cần thiết để hiệu điện thế của hai đầu vào bằng nhau, trong phạm vi điện áp lệch. (2) Các đầu vào không lấy dòng điện.
:::

Quy tắc thứ nhất nói về việc đầu ra làm, chứ không nói về thứ gì nối hai đầu vào. Không có gì nối chúng cả. Không có dòng điện nào chạy từ đầu vào này sang đầu vào kia, và chúng là hai chân riêng biệt. Nếu bạn cắt hồi tiếp, quy tắc biến mất, và hai đầu vào có thể chênh nhau hàng vôn. Quy tắc chỉ đúng khi vòng hồi tiếp còn làm việc.

Khi nào vòng hồi tiếp làm việc? Phải thoả ba điều kiện. Hồi tiếp phải đi vào đầu vào đảo. Đầu ra phải ở trong khoảng của nó, ở đây từ $\qty{0.025}{V}$ đến $\qty{4.975}{V}$, và các đầu vào phải ở trong khoảng của chúng. MCP6002 cho phép các đầu vào từ dưới đất $\qty{0.3}{V}$ đến trên nguồn $\qty{0.3}{V}$. Và tín hiệu phải đủ chậm để vi mạch theo kịp. Hệ số khuếch đại vòng hở giảm ở tần số cao, và đầu ra có tốc độ tối đa. Ở phần sau của chương, bảng thông số cho cả hai giới hạn. Hãy đòi bộ khuếch đại của @fig:opa-predict cho đầu ra $\qty{5.5}{V}$, từ đầu vào $\qty{0.5}{V}$. Đầu ra dừng ở $\qty{4.975}{V}$, vòng hồi tiếp bỏ cuộc, và hai đầu vào chênh nhau $\qty{0.5}{V} - \qty{4.975}{V}/11 = \qty{48}{mV}$.

## Đất ảo

Hãy nối đầu vào không đảo với đất và đặt một điện trở từ đầu ra về đầu vào đảo. Lúc này quy tắc vàng thứ nhất cũng giữ đầu vào đảo ở mức đất, trong phạm vi điện áp lệch. Thế nhưng không có dây nào nối nó với đất. Khi đó đầu vào đảo là một đất ảo.

::: definition def:opa-virtual-ground (Đất ảo)
**Đất ảo** là một đầu vào của bộ khuếch đại thuật toán được hồi tiếp giữ ở điện thế của đất mà không nối với đất. Hiệu điện thế của nút bằng không, nhưng dòng điện chạy vào nút không thể xuống đất. Nó đi tiếp qua đường hồi tiếp.
:::

Đất ảo cư xử như đất đối với hiệu điện thế và như mạch hở đối với dòng điện. Dòng điện đi tới nút chỉ có một đường để ra: qua điện trở hồi tiếp tới đầu ra. Sự kiện ấy làm nên ba mạch của chương này. Bộ khuếch đại đảo biến hiệu điện thế vào thành dòng điện rồi lại thành hiệu điện thế. Bộ khuếch đại cộng cộng các dòng điện tại nút. Bộ khuếch đại cho điốt quang biến thẳng dòng điện của điốt thành hiệu điện thế. Trên một nguồn $\qty{5}{V}$, "đất" của các mạch này là một mức chuẩn ở nửa nguồn, như mục sau sẽ cho thấy.

::: check chk:opa-ideal
1. Một bộ khuếch đại thuật toán có $A_0 = 200\,000$ và đầu ra dao động trong khoảng $\qty{4.9}{V}$. Cửa sổ của hiệu hai đầu vào rộng bao nhiêu?
2. Một bộ khuếch đại không đảo có $R_\mathrm{f} = \qty{47}{kΩ}$ và $R_\mathrm{g} = \qty{4.7}{kΩ}$. Tìm $\beta_\mathrm{f}$ và hệ số khuếch đại lí tưởng. $A_0 = 25\,100$ làm hệ số khuếch đại giảm đi bao nhiêu phần?
3. Một người nối cầu chia áp của @fig:opa-loop vào đầu vào không đảo và nối tín hiệu vào đầu vào đảo. Đầu ra làm gì?
4. Trong những trường hợp nào dưới đây hai quy tắc vàng đúng? (a) Một bộ khuếch đại thuật toán không có hồi tiếp. (b) Bộ khuếch đại của @fig:opa-predict với $\qty{0.30}{V}$ ở đầu vào. (c) Cũng mạch ấy với $\qty{0.60}{V}$.
:::
