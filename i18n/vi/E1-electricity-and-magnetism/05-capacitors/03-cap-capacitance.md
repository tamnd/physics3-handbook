---
title: Điện dung
source: content/E1-electricity-and-magnetism/05-capacitors/03-cap-capacitance.md
source_hash: "13496eec"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy nối hai tấm giấy nhôm trong @fig:cap-opening với một nguồn điện. Nguồn chuyển điện tích từ tấm này sang tấm kia cho đến khi hiệu điện thế $V$ giữa chúng bằng hiệu điện thế của nguồn. Hai vật dẫn như vậy, cách điện với nhau, mang các điện tích bằng nhau và trái dấu $+Q$ và $-Q$, tạo thành một **tụ điện**. Khi điện tích tăng gấp đôi, theo nguyên lí chồng chất điện trường tại mỗi điểm tăng gấp đôi, nên $V$ cũng tăng gấp đôi. Tỉ số $Q/V$ chỉ phụ thuộc vào hình dạng, kích thước và vị trí của các vật dẫn, và vào chất cách điện giữa chúng.

::: definition def:cap-capacitance (Điện dung)
**Điện dung** của một tụ điện là
$$ C = \frac{Q}{V} , $$ {#eq:cap-capacitance}
trong đó $Q$ là điện tích trên vật dẫn mang điện dương và $V$ là hiệu điện thế giữa hai vật dẫn. Đơn vị SI của nó là **fara**: \qty{1}{F} = \qty{1}{C/V}.
:::

Một fara là một điện dung lớn. Tụ điện trong các mạch điện tử có điện dung từ vài [picôfara]{.idx} đến vài nghìn micrôfara. @fig:cap-shapes cho thấy ba hình dạng của mục này.

::: figure fig:cap-shapes {fig=e1-05-shapes width=1}
Ba tụ điện có hình dạng đơn giản. Bên trái: hai bản phẳng song song có diện tích $A$ cách nhau một khoảng $d$. Ở giữa: một quả cầu đứng riêng có bán kính $R$; vật dẫn còn lại của nó ở rất xa. Bên phải: một cáp đồng trục, gồm một dây dẫn bán kính $a$ nằm trong một ống bán kính $b$, nhìn từ đầu cáp.
:::

## Hai bản phẳng song song

::: derivation der:cap-plates (Điện dung của hai bản phẳng song song)
[Hai bản]{.idx key="tụ điện!phẳng"} có diện tích $A$ cách nhau một khoảng $d$, nhỏ so với kích thước của các bản. Các điện tích $\pm Q$ phân bố đều trên các mặt trong, nên $\sigma = Q/A$. Giữa hai bản, điện trường là $E = \sigma/\varepsilon_0$ (Chương 2), là điện trường đều, và hiệu điện thế là $V = Ed = Qd/(\varepsilon_0 A)$ (Chương 4). Vậy
$$ C = \frac{\varepsilon_0 A}{d} . $$ {#eq:cap-plates}
:::

::: lean der:cap-plates
Lean kiểm tra phần đại số của phép suy ra này với $Q$, $A$, $d$ và $\varepsilon_0$ khác không: với $E = (Q/A)/\varepsilon_0$ và $V = Ed$, nó chỉ ra rằng $Q/V = \varepsilon_0 A/d$, tức là @eq:cap-plates. Lean cũng kiểm tra @der:cap-coax với $0 < a < b$. Với tích phân của Mathlib, tích phân của $\lambda/(2\pi\varepsilon_0 r)$ từ $a$ tới $b$ bằng $(\lambda/(2\pi\varepsilon_0))\ln(b/a)$, và điện dung trên một đơn vị chiều dài bằng $2\pi\varepsilon_0/\ln(b/a)$, như trong @eq:cap-coax.
:::

::: example ex:cap-plates (Hai bản 10 cm nhân 10 cm)
Hai bản vuông có cạnh \qty{10}{cm} cách nhau \qty{1.0}{mm}. Tìm điện dung và điện tích ở hiệu điện thế \qty{10}{V}. Diện tích bằng bao nhiêu thì cho \qty{1}{F} ở cùng khoảng cách?

$C = \varepsilon_0 A/d = \const[3]{epsilon_0} \times \qty{0.010}{m^2}/\qty{1.0e-3}{m} = \qty{8.9e-11}{F} = \qty{89}{pF}$. Ở \qty{10}{V}, điện tích là $Q = CV = \qty{0.89}{nC}$. Để có \qty{1}{F}, $A = Cd/\varepsilon_0 = \qty{1.1e8}{m^2}$, một hình vuông cạnh \qty{11}{km}.
:::

Vậy một tụ điện một micrôfara cần một diện tích lớn, một khe hở nhỏ và một chất cách điện tốt giữa hai bản. Một [tụ điện thật]{.idx key="tụ điện!cuộn màng"} cuộn hai dải giấy kim loại dài, với các dải màng nhựa ở giữa, thành một hình trụ nhỏ (@fig:cap-rolled).

::: figure fig:cap-rolled {fig=e1-05-rolled width=0.8}
Một tụ điện cuộn. Hai dải giấy kim loại dài, cùng với hai dải màng nhựa, được cuộn thành một hình trụ. Mỗi lá kim loại đối diện với lá kia ở cả hai mặt của nó, nên một dải có chiều dài $l$ và chiều rộng $w$, vuông góc với trang giấy, cho điện dung gần gấp đôi điện dung của hai bản có diện tích $lw$. Một dây dẫn nối mỗi lá kim loại với mạch điện.
:::

## Quả cầu

Một quả cầu kim loại đứng riêng có bán kính $R$ và điện tích $Q$ có điện thế $V = kQ/R$ (Chương 4). Vật dẫn còn lại của nó là mặt đất ở xa, có $V = 0$. Vậy điện dung của quả cầu là
$$ C = \frac{R}{k} = 4\pi\varepsilon_0 R . $$ {#eq:cap-sphere}

::: example ex:cap-earth (Điện dung của Trái Đất)
Coi [Trái Đất]{.idx key="Trái Đất!điện dung của"} là một quả cầu kim loại đứng riêng có bán kính $R_\oplus = \const{R_E_mean}$. Điện dung của nó là $4\pi\varepsilon_0 R_\oplus = \qty{7.1e-4}{F} = \qty{710}{µF}$. Một tụ điện \qty{1000}{µF}, một hình trụ có đường kính khoảng \qty{1}{cm}, có điện dung lớn hơn.
:::

## Cáp đồng trục

::: derivation der:cap-coax (Điện dung của một cáp đồng trục)
Một dây dẫn bán kính $a$ nằm trên trục của một ống kim loại bán kính $b$. Một đoạn cáp dài $l$ mang $+Q$ trên dây và $-Q$ trên ống, nên $\lambda = Q/l$. Giữa dây và ống, điện trường là điện trường của một đường thẳng dài, $E = 2k\lambda/r = \lambda/(2\pi\varepsilon_0 r)$ (@eq:efl-line). Chương 3 chứng tỏ điện tích trên ống không gây ra điện trường bên trong ống. Hiệu điện thế là
$$ V = \int_a^b \frac{\lambda}{2\pi\varepsilon_0 r}\,\mathrm{d}r = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{b}{a} , \qquad \frac{C}{l} = \frac{Q/l}{V} = \frac{2\pi\varepsilon_0}{\ln(b/a)} . $$ {#eq:cap-coax}
:::

::: example ex:cap-coax (Điện dung của một cáp đồng trục mảnh)
Một [cáp đồng trục]{.idx sub="điện dung của"} mảnh có $a = \qty{0.45}{mm}$ và $b = \qty{1.47}{mm}$. Tìm điện dung trên mỗi mét của nó khi giữa hai vật dẫn là không khí.

$\ln(b/a) = 1{,}18$, nên $C/l = 2\pi \times \const[3]{epsilon_0}/1{,}18 = \qty{47}{pF/m}$. Điện dung chỉ phụ thuộc vào logarit của tỉ số hai bán kính: một cáp dày gấp đôi, với cùng tỉ số đó, có cùng điện dung trên mỗi mét. Các cáp thật có một lớp nhựa giữa hai vật dẫn, làm giá trị này tăng khoảng 2 lần, như @sec:cap-dielectrics cho thấy.
:::

## Hiệu ứng bờ

@eq:cap-plates giả thiết rằng điện trường giữa hai bản là đều, còn ở bên ngoài thì bằng không. Gần mép của các bản thật, điện trường phình ra ngoài. Điện trường ở mép này kết thúc trên điện tích thêm ở gần mép và trên các mặt ngoài của các bản, nên điện dung thật lớn hơn $\varepsilon_0 A/d$. @fig:cap-fringe cho một ví dụ tính được.

::: figure fig:cap-fringe {fig=e1-05-capacitor-fringe}
Hai bản mỏng có bề rộng $w = 3d$ cách nhau một khoảng $d$, ở điện thế $+V/2$ và $-V/2$, trong một hộp nối đất có cạnh $12d$, tính trên một lưới có bước $0{,}025d$. (a) Các đường sức và các mặt đẳng thế nét đứt ở $0$, $\pm V/8$, $\pm V/4$ và $\pm 3V/8$. Trong 26 đường sức, 20 đường rời mặt trong và đi thẳng sang bản kia; 6 đường rời mặt ngoài và vòng qua mép. (b) Mật độ điện tích trên hai mặt của bản dương, theo đơn vị $\varepsilon_0 V/d$. Nó bằng 1,00 ở giữa mặt trong, bằng giá trị của hai bản lí tưởng, và 0,19 ở giữa mặt ngoài. Cả hai đều tăng ở mép.
:::

Trong @fig:cap-fringe, các mặt ngoài mang 24 % điện tích. Với các dải dài này, điện dung trên một đơn vị chiều dài bằng $1{,}45\,\varepsilon_0 w/d$ trong không gian tự do và $1{,}48\,\varepsilon_0 w/d$ trong hộp. Giá trị của mật độ ở mép phụ thuộc vào lưới, vì ở một mép mỏng mật độ không có cận trên. Bản đồ cho thấy vì sao điện dung tăng; một đồ thị của tỉ số với @eq:cap-plates cho thấy điện dung tăng bao nhiêu. @fig:cap-fringe-ratio cho điện dung tính được của hai dải dài có chiều rộng $w$ cách nhau một khoảng $d$, chia cho giá trị của @eq:cap-plates. Tỉ số bằng 1,17 khi $w = 10d$ và 1,02 khi $w = 100d$: phần [hiệu chỉnh]{.idx key="tụ điện!hiệu chỉnh do mép"} do mép giảm chậm hơn $d/w$ một chút. Bài thí nghiệm của chương này dùng các bản có bề rộng gấp khoảng một trăm lần khe hở, nên ở đó phần hiệu chỉnh là vài phần trăm.

::: figure fig:cap-fringe-ratio {fig=e1-05-fringe-ratio width=0.8 interactive=plates-fringing}
Điện dung của hai dải dài song song có chiều rộng $w$ cách nhau một khoảng $d$, chia cho $\varepsilon_0 A/d$, theo $w/d$ trên thang logarit. Các chấm được tính từ điều kiện mỗi dải có cùng một điện thế tại mọi điểm; một lời giải trên lưới của cùng bài toán khớp với chúng trong khoảng 0,4 %. Tỉ số tiến tới 1 khi các dải lớn lên.
:::

::: check chk:cap-capacitance
1. Một tụ điện giữ \qty{6.0}{µC} ở \qty{12}{V}. Điện dung của nó bằng bao nhiêu?
2. Tìm điện dung của hai bản có diện tích \qty{0.20}{m^2} cách nhau \qty{0.50}{mm}.
3. Bạn giảm khe hở của một tụ điện phẳng còn một nửa và tăng gấp đôi diện tích các bản của nó. $C$ thay đổi bao nhiêu lần?
4. Một quả cầu đứng riêng phải có bán kính bằng bao nhiêu để có điện dung \qty{1.0}{pF}?
:::
