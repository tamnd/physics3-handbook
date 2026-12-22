---
title: Năng lượng của tụ điện
source: content/E1-electricity-and-magnetism/05-capacitors/05-cap-energy.md
source_hash: "0614ecd0"
translator: agent:e1ch02
reviewed_by: ""
---

Đèn flash của máy ảnh sáng mạnh vì trong một mili giây, tụ điện của nó trả lại phần năng lượng đã nhận trong vài giây. Để tích điện cho một tụ điện, nguồn điện chuyển điện tích từ bản này sang bản kia, ngược chiều điện trường giữa hai bản. Công của nguồn được giữ lại trong tụ dưới dạng thế năng điện cho đến khi tụ phóng điện. Mục này tính năng lượng theo hai cách, từ các điện tích và từ điện trường, rồi dùng nó để tìm lực giữa hai bản.

## Năng lượng tính từ các điện tích

::: derivation der:cap-energy (Năng lượng của một tụ điện đã tích điện)
Tích điện cho tụ điện $C$ theo từng bước nhỏ. Khi tụ mang điện tích $q$, hiệu điện thế của nó là $v = q/C$. Để chuyển thêm điện tích $\mathrm{d}q$ từ bản âm sang bản dương cần công $v\,\mathrm{d}q = (q/C)\,\mathrm{d}q$. Từ $q = 0$ đến $q = Q$, công là
$$ U = \int_0^Q \frac{q}{C}\,\mathrm{d}q = \frac{Q^2}{2C} = \frac12 CV^2 = \frac12 QV , $$ {#eq:cap-energy}
trong đó $V = Q/C$ là hiệu điện thế cuối cùng. Cả ba dạng đều bằng nhau, và mỗi dạng đều có ích: dùng $Q^2/(2C)$ khi điện tích không đổi, dùng $\tfrac12 CV^2$ khi hiệu điện thế không đổi.
:::

::: lean der:cap-energy
Lean kiểm tra phép suy ra này với $C \ne 0$. Với tích phân của Mathlib, nó chỉ ra rằng tích phân của $q/C$ từ $0$ tới $Q$ bằng $Q^2/(2C)$, và với $V = Q/C$ giá trị này bằng $\tfrac12 CV^2$ và $\tfrac12 QV$, như trong @eq:cap-energy. Lean cũng kiểm tra @der:cap-coax-energy với $0 < a < b$: tích phân của năng lượng trên các ống mỏng bằng $\lambda^2 l\ln(b/a)/(4\pi\varepsilon_0)$, và $Q^2/(2C)$ cũng vậy. Nó cũng kiểm tra @der:cap-force: $U = Q^2x/(2\varepsilon_0 A)$ có đạo hàm theo $x$ bằng $Q^2/(2\varepsilon_0 A) = \tfrac12 QE$, tức là @eq:cap-force.
:::

@fig:cap-charging biểu diễn tích phân này bằng một diện tích. Vì hiệu điện thế tăng tỉ lệ với điện tích, công bằng diện tích một tam giác, tức là một nửa của $QV$. Phần điện tích đầu tiên đi qua mà không tốn công, và chỉ phần điện tích cuối cùng mới đi qua toàn bộ hiệu điện thế $V$.

::: figure fig:cap-charging {fig=e1-05-charging width=0.8}
Hiệu điện thế $v = q/C$ của một tụ điện theo điện tích $q$ của nó trong khi tích điện. Để chuyển thêm một điện tích nhỏ $\mathrm{d}q$ (dải hẹp) cần công $v\,\mathrm{d}q$, bằng diện tích của dải. Công từ $0$ đến $Q$ là tam giác được tô màu, $\tfrac12 QV$. Hình chữ nhật nét đứt $QV$ là năng lượng mà nguồn điện cung cấp.
:::

Nguồn điện đưa toàn bộ điện tích $Q$ qua hiệu điện thế đầy đủ $V$ của nó, nên nó thực hiện công $QV$. Chỉ một nửa, $\tfrac12 QV$, đi vào tụ điện. Nửa còn lại làm nóng dây dẫn và nguồn trong khi có dòng điện, dù điện trở của chúng là bao nhiêu; Chương 6 cho thấy điều này với một điện trở trong mạch.

::: example ex:cap-flash (Đèn flash của máy ảnh)
[Tụ điện của đèn flash]{.idx key="tụ điện của đèn flash"} trong @fig:cap-opening có $C = \qty{120}{µF}$ và được tích điện đến \qty{330}{V}. Tìm điện tích và năng lượng của nó, và công suất trung bình của đèn flash nếu tụ phóng hết điện trong \qty{1.0}{ms}.

Điện tích là $Q = CV = \qty{120e-6}{F} \times \qty{330}{V} = \qty{0.040}{C}$. Năng lượng là
$$ U = \tfrac12 CV^2 = \tfrac12 \times \qty{120e-6}{F} \times (\qty{330}{V})^2 = \qty{6.5}{J} . $$
Trong \qty{1.0}{ms}, công suất trung bình là $\qty{6.5}{J}/\qty{1.0e-3}{s} = \qty{6.5}{kW}$. [Pin AA]{.idx key="pin AA"} chỉ cho công suất vài oát, nên nó cần vài giây để nạp đầy tụ. Tụ điện tích trữ năng lượng và trả lại nhanh hơn một nghìn lần.
:::

## Năng lượng trong điện trường

Năng lượng này nằm ở đâu? Với hai bản phẳng, viết @eq:cap-energy với $C = \varepsilon_0 A/d$ và $V = Ed$:
$$ U = \frac12\,\frac{\varepsilon_0 A}{d}\,(Ed)^2 = \frac{\varepsilon_0 E^2}{2}\,(Ad) . $$ {#eq:cap-energy-plates}
$Ad$ là thể tích giữa hai bản, nơi có điện trường. Vậy năng lượng bằng thể tích của vùng có điện trường nhân với $u_E = \varepsilon_0E^2/2$, năng lượng trên một đơn vị thể tích mà @sec:pot-energy đã tìm được cho một vỏ cầu tích điện (@eq:pot-energy-density). Tụ điện cho cùng $u_E$ từ một điện trường khác, điện trường đều giữa hai bản.

Điện trường đều là một trường hợp riêng, nên ta hãy thử $u_E$ với một điện trường không đều. Trong cáp đồng trục, điện trường giảm theo $1/r$.

::: derivation der:cap-coax-energy (Năng lượng trong điện trường của cáp đồng trục)
Giữa dây dẫn và ống của @der:cap-coax, $E = \lambda/(2\pi\varepsilon_0 r)$. Một ống mỏng bán kính $r$, bề dày $\mathrm{d}r$ và chiều dài $l$ có thể tích $2\pi r l\,\mathrm{d}r$. Năng lượng trong điện trường là
$$ U = \int_a^b \frac{\varepsilon_0}{2}\,\frac{\lambda^2}{4\pi^2\varepsilon_0^2 r^2}\,2\pi r l\,\mathrm{d}r = \frac{\lambda^2 l}{4\pi\varepsilon_0}\ln\frac{b}{a} . $$
Với $Q = \lambda l$ và $C = 2\pi\varepsilon_0 l/\ln(b/a)$ từ @eq:cap-coax, ta có $Q^2/(2C) = \lambda^2 l \ln(b/a)/(4\pi\varepsilon_0)$, cùng một giá trị.
:::

@fig:cap-energy-density cho thấy năng lượng của cáp nằm ở đâu. Mỗi ống mỏng bán kính $r$ chứa một năng lượng tỉ lệ với $\mathrm{d}r/r$. Vì thế một nửa năng lượng nằm bên trong bán kính mà tại đó $\ln(r/a) = \tfrac12\ln(b/a)$, tức là $r = \sqrt{ab}$.

::: figure fig:cap-energy-density {fig=e1-05-energy-density width=1}
(a) Giữa hai bản phẳng điện trường là đều, nên năng lượng trên một đơn vị thể tích $u_E$ như nhau tại mọi điểm giữa hai bản (phần tô màu). (b) Cáp đồng trục mảnh của @ex:cap-coax, với $a = \qty{0.45}{mm}$ và $b = \qty{1.47}{mm}$. Đường liền là năng lượng trên một đơn vị thể tích chia cho giá trị của nó tại dây dẫn, và đường nét đứt là phần năng lượng nằm bên trong bán kính $r$. Năng lượng trên một đơn vị thể tích giảm theo $1/r^2$, còn 0,09 tại ống. Một nửa năng lượng nằm bên trong $r = \sqrt{ab} = \qty{0.81}{mm}$.
:::

Với các điện tích đứng yên, cách nhìn theo điện tích và cách nhìn theo điện trường cho cùng một năng lượng, và có thể dùng cách nào cũng được. Cách nhìn theo điện trường cho biết năng lượng nằm ở đâu. Chương 13 cho thấy chỉ cách nhìn này đúng cho sóng vô tuyến, sóng mang năng lượng qua không gian trống.

## Lực giữa hai bản

Một bản mang $+Q$ và bản kia mang $-Q$, nên hai bản hút nhau. Từ năng lượng, ta tìm được lực này mà không cần lấy tổng theo các điện tích.

::: derivation der:cap-force (Lực giữa hai bản)
Ngắt tụ điện khỏi nguồn, để $Q$ không đổi, rồi kéo một bản ra xa thêm $\mathrm{d}x$. Với khoảng cách $x$, @eq:cap-energy và @eq:cap-plates cho $U = Q^2 x/(2\varepsilon_0 A)$. Lực kéo $F$ của bạn thực hiện công $F\,\mathrm{d}x = \mathrm{d}U$, nên hai bản hút nhau với lực
$$ F = \frac{\mathrm{d}U}{\mathrm{d}x} = \frac{Q^2}{2\varepsilon_0 A} = \frac12 QE . $$ {#eq:cap-force}
Khi điện tích không đổi, $E = Q/(\varepsilon_0 A)$ không phụ thuộc vào $x$, nên lực cũng không phụ thuộc vào $x$.
:::

Tại sao là $\tfrac12 QE$ mà không phải $QE$? Điện trường $E$ giữa hai bản là tổng điện trường của hai bản, mỗi bản cho $E/2$ (@fig:cap-force). Một bản không tự đẩy chính nó, nên mỗi bản chỉ chịu điện trường $E/2$ của bản kia. Chia @eq:cap-force cho $A$: lực kéo lên mỗi mét vuông của một bản là
$$ \frac{F}{A} = \frac{\sigma^2}{2\varepsilon_0} = \frac{\varepsilon_0E^2}{2} = u_E . $$ {#eq:cap-pressure}
Điều này cũng đúng tại bề mặt của mọi vật dẫn tích điện. Bên trong kim loại điện trường bằng không và bên ngoài nó bằng $\sigma/\varepsilon_0$, còn điện tích của lớp bề mặt chịu giá trị trung bình của hai giá trị đó, $\sigma/(2\varepsilon_0)$. Vậy mỗi mặt kim loại tích điện chịu một lực kéo ra ngoài bằng $\sigma^2/(2\varepsilon_0)$ trên mỗi mét vuông, dù $\sigma$ mang dấu nào. [Dụng cụ đo làm từ lon nước ngọt]{.idx key="dụng cụ đo lon nước ngọt"} ở Chương 2 dùng lực kéo này.

::: figure fig:cap-force {fig=e1-05-force width=0.8}
Lực giữa hai bản. Mỗi bản tạo điện trường có độ lớn $E/2$ ở cả hai phía của nó (các mũi tên mảnh). Giữa hai bản, hai điện trường cộng lại thành $E$; bên ngoài chúng triệt tiêu nhau. Bản trên, mang $+Q$, chỉ chịu điện trường của bản dưới, $E/2$, nên bị kéo xuống với lực $\tfrac12 QE$; bản dưới bị kéo lên với lực có cùng độ lớn.
:::

::: example ex:cap-force (Lực khi điện tích không đổi)
Hai bản của @ex:cap-plates (\qty{10}{cm} nhân \qty{10}{cm}, $C = \varepsilon_0 A/d = \qty{88.54}{pF}$ với $d = \qty{1.0}{mm}$) được tích điện đến \qty{1.0}{kV} rồi ngắt khỏi nguồn. Tìm lực giữa hai bản. Sau đó bạn kéo hai bản ra xa nhau đến \qty{2.0}{mm}. So sánh công của bạn với độ biến thiên năng lượng.

$Q = CV = \qty{88.54}{nC}$, nên
$$ F = \frac{Q^2}{2\varepsilon_0 A} = \frac{(\qty{88.54e-9}{C})^2}{2 \times \const[4]{epsilon_0} \times \qty{0.010}{m^2}} = \qty{0.0443}{N} , $$
bằng trọng lượng của \qty{4.5}{g}. Lực không đổi khi khoảng cách tăng, nên công của bạn là $\qty{0.0443}{N} \times \qty{1.0e-3}{m} = \qty{44.3}{µJ}$. Lúc đầu năng lượng là $\tfrac12 QV = \qty{44.3}{µJ}$. Ở \qty{2.0}{mm}, điện dung giảm một nửa, nên hiệu điện thế là \qty{2.0}{kV} và năng lượng tăng gấp đôi, thành \qty{88.5}{µJ}. Năng lượng tăng thêm đúng bằng giá trị ban đầu của nó, \qty{44.3}{µJ}, tức là bằng công bạn đã thực hiện.
:::

Vào những năm 1860, [William Thomson]{.idx key="Thomson, William"} dùng lực kéo này để đo hiệu điện thế: [tĩnh điện kế tuyệt đối]{.idx} của ông đo lực tác dụng lên một bản, và $V = d\sqrt{2F/(\varepsilon_0 A)}$ suy ra từ @eq:cap-force.

::: check chk:cap-energy
1. Một tụ điện \qty{10}{µF} được tích điện đến \qty{12}{V}. Nó chứa bao nhiêu năng lượng? Nguồn điện đã cung cấp bao nhiêu năng lượng?
2. Bạn tăng gấp đôi hiệu điện thế của một tụ điện. Năng lượng của nó tăng bao nhiêu lần?
3. Một tụ điện đã ngắt khỏi nguồn được tăng gấp đôi khoảng cách giữa hai bản. $Q$, $V$, $E$ và $U$ thay đổi thế nào?
4. Tìm $u_E$ giữa hai bản cách nhau \qty{1.0}{mm} ở hiệu điện thế \qty{100}{V}.
:::
