---
title: Định luật Ampère
source: content/E1-electricity-and-magnetism/08-sources-of-field/03-bsv-ampere.md
source_hash: "b4401709"
translator: agent:e1ch08
reviewed_by: ""
---

Hãy đi một vòng quanh một dây dài có dòng điện. Gần dây, từ trường mạnh và đường đi ngắn. Ra xa gấp mười lần, từ trường yếu đi mười lần và đường đi dài gấp mười lần. Vậy từ trường nhân với độ dài đường đi là như nhau cho cả hai vòng. Điều này không chỉ đúng với đường tròn. Nó dẫn đến một định luật cho mọi đường cong kín, nói về [tích phân đường]{.idx} của $\mathbf{B}$ quanh đường cong đó. Định luật Biot-Savart cho từ trường của mọi mạch điện, nhưng tích phân thường khó. Với định luật mới, bạn tìm được một số từ trường trong vài dòng, như với định luật Gauss ở Chương 3. Định luật Gauss nói về thông lượng qua một mặt kín, mà với $\mathbf{B}$ thông lượng này luôn bằng không, như @sec:bsv-differential chỉ ra. Vì vậy định luật mới nói về một đường cong.

## Lưu số

::: definition def:bsv-circulation (Lưu số)
**Lưu số** của một trường $\mathbf{B}$ quanh một đường cong kín $C$ là tích phân đường
$$ \Gamma = \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} , $$ {#eq:bsv-circulation}
lấy một vòng quanh đường cong theo một chiều đã chọn. Chiều là một phần của định nghĩa: chiều kia cho $-\Gamma$.
:::

Hãy cắt đường cong thành những bước nhỏ $\mathrm{d}\boldsymbol{\ell}$. Mỗi bước cộng thêm thành phần của $\mathbf{B}$ dọc theo bước đó, nhân với độ dài của bước. Một trường chạy dọc theo đường cong cho một lưu số lớn, còn một trường vuông góc với đường cong không cho lưu số nào. Math 3.0 tính các tích phân đường loại này trong math3:N2, Chương 12. Trong chất lưu, [lưu số]{.idx sub="trong chất lưu"} của vận tốc đo mức độ chất lưu quay quanh đường cong, và tên gọi này bắt nguồn từ đó.

::: derivation der:bsv-ampere-wire (Lưu số quanh một dây dài)
Một dây thẳng dài mang dòng điện $I$ đi ra khỏi trang giấy. Trước hết, hãy lấy một đường tròn bán kính $r$ quanh dây, ngược chiều kim đồng hồ. Từ trường @eq:bsv-wire nằm dọc theo đường tròn tại mọi điểm, với độ lớn không đổi $\mu_0 I/(2\pi r)$, nên
$$ \oint \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \frac{\mu_0 I}{2\pi r}\,2\pi r = \mu_0 I . $$
Bán kính không còn trong kết quả. Bây giờ hãy lấy một đường cong kín bất kì trong mặt phẳng bao quanh dây, như trong @fig:bsv-amperian-wire (a). Dùng tọa độ cực $(r, \phi)$ với dây ở gốc tọa độ. Một bước $\mathrm{d}\boldsymbol{\ell}$ có một thành phần $\mathrm{d}r$ theo $\hat{\mathbf{r}}$ và một thành phần $r\,\mathrm{d}\phi$ theo $\hat{\boldsymbol{\phi}}$. Từ trường chỉ có thành phần theo $\hat{\boldsymbol{\phi}}$, nên
$$ \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \frac{\mu_0 I}{2\pi r}\,r\,\mathrm{d}\phi = \frac{\mu_0 I}{2\pi}\,\mathrm{d}\phi . $$
Mỗi bước cho $\mu_0 I/(2\pi)$ nhân với góc mà ta quay được quanh dây. Đi hết một vòng quanh dây, các góc cộng lại thành $2\pi$, và lưu số lại bằng $\mu_0 I$. Với một đường cong không bao quanh dây, (b), góc quay tới rồi quay lui cùng một lượng và cộng lại bằng không. Vậy lưu số bằng không.
:::

::: figure fig:bsv-amperian-wire {fig=e1-08-amperian-wire width=1}
(a) Một dây dài có dòng điện đi ra khỏi trang giấy, một đường tròn quanh dây, và một đường cong kín có hình dạng bất kì quanh dây. Một bước $\mathrm{d}\boldsymbol{\ell}$ của đường cong được nhìn từ dây dưới góc $\mathrm{d}\phi$, và chỉ thành phần $r\,\mathrm{d}\phi$ của nó dọc theo từ trường được tính. (b) Một đường cong không bao quanh dây: các bước ở phía gần và phía xa của nó được nhìn dưới cùng các góc, với dấu ngược nhau.
:::

Cách làm này giống như với góc khối trong Chương 3. Ở đó, thông lượng của một điện tích điểm qua một mảnh chỉ phụ thuộc vào góc khối của mảnh đó. Ở đây, lưu số của từ trường của một dây dọc theo một bước chỉ phụ thuộc vào góc phẳng của bước đó. Một đường cong không nằm trong một mặt phẳng cho cùng kết quả, vì thành phần của một bước dọc theo dây không được tính. Khi có nhiều dây, từ trường là tổng các từ trường của từng dây, nên các lưu số cũng cộng lại. Đây là định luật của mục này.

## Định luật

::: law law:bsv-ampere (Định luật Ampère) {evidence=xp:bsv-current-balance}
Với các dòng điện không đổi, lưu số của từ trường quanh một đường cong kín $C$ bất kì bằng $\mu_0$ nhân với dòng điện đi qua một mặt bất kì có biên là $C$:
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} . $$ {#eq:bsv-ampere}
Dòng điện $I_\text{enc}$ được tính là dương khi nó chạy theo chiều của ngón cái của bàn tay phải có các ngón khum theo $C$, và là âm khi chạy theo chiều kia.
:::

Đây là **định luật Ampère**. [Ampère]{.idx key="Ampère, André-Marie"} không viết định luật dưới dạng này. Định luật mang tên ông vì được suy ra từ công trình của ông về lực giữa các dòng điện [@ampere1826]. Hãy đọc nó như bạn đọc định luật Gauss. Vế trái là từ trường tổng, từ mọi dòng điện, bên trong đường cong và bên ngoài nó. Vế phải chỉ là dòng điện đi qua đường cong. Một dòng điện bên ngoài đường cong làm thay đổi từ trường trên đường cong, nhưng không làm thay đổi lưu số. @fig:bsv-enclosed cho thấy bốn dây và một đường cong: chỉ những dây mà đường cong bao quanh được tính, mỗi dây với dấu của nó.

::: figure fig:bsv-enclosed {fig=e1-08-enclosed width=0.9 interactive=ampere-loop}
Bốn dây dài nhìn từ đầu dây, với các dòng điện $I_1 = \qty{2}{A}$ và $I_2 = \qty{3}{A}$ đi ra khỏi trang giấy, $I_3 = \qty{1}{A}$ đi vào trang giấy và $I_4 = \qty{5}{A}$ đi ra khỏi trang giấy, và một đường cong kín $C$, lấy ngược chiều kim đồng hồ. Đường cong bao quanh ba dây đầu tiên, nên $I_\text{enc} = 2 + 3 - 1 = \qty{4}{A}$. Dây có $I_4$ làm thay đổi từ trường trên đường cong nhưng không làm thay đổi lưu số. Trên trang web, bạn kéo đường cong, và lưu số, được cộng từng bước, chỉ thay đổi khi một dây cắt qua đường cong.
:::

Có hai điều cần chú ý. Thứ nhất, chữ "không đổi" là quan trọng. Định luật ở dạng này đúng khi điện tích không dồn lại ở đâu cả, nghĩa là mọi dòng điện đều chạy trong một mạch kín. Với một tụ điện đang tích điện, điều đó không còn đúng, và Chương 12 thêm vào số hạng còn thiếu. Thứ hai, mặt có thể là một mặt bất kì có đường cong $C$ làm biên, một mặt phẳng hay một mặt cong như một chiếc túi. Với các dòng điện không đổi, tất cả các mặt đó có cùng một dòng điện đi qua, vì dòng điện đi vào khoảng không gian giữa hai mặt như vậy phải đi ra khỏi nó.

## Dùng định luật

Định luật Ampère đúng với mọi đường cong, nhưng nó chỉ cho từ trường khi bạn có thể chọn một đường cong mà trên đó $B$ có độ lớn không đổi và chạy dọc theo đường cong, hoặc vuông góc với nó. Một đường cong như vậy là một **vòng Ampère**. Khi đó $\oint \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell}$ bằng $B$ nhân với độ dài của các phần dọc theo từ trường, và bạn tìm được $B$. Bạn cần tính đối xứng để tìm vòng đó, như đã cần nó để tìm một mặt Gauss. Dây dài là trường hợp đầu tiên: tính đối xứng cho biết $B$ đi vòng quanh dây với độ lớn chỉ phụ thuộc vào $r$, đường tròn là vòng Ampère, và $B\,2\pi r = \mu_0 I$ cho @eq:bsv-wire trong một dòng.

::: derivation der:bsv-thick-wire (Từ trường bên trong và bên ngoài một dây dày)
Một dây thẳng dài bán kính $a$ mang dòng điện $I$, phân bố đều trên mặt cắt, nên mật độ dòng điện là $J = I/(\pi a^2)$. Theo tính đối xứng, các đường sức từ là những đường tròn quanh trục, và $B$ chỉ phụ thuộc vào $r$. Hãy lấy một đường tròn bán kính $r$ làm vòng Ampère. Bên ngoài dây, $r \ge a$, vòng bao quanh toàn bộ dòng điện, và $B = \mu_0 I/(2\pi r)$, như với một dây mảnh. Bên trong, $r < a$, vòng chỉ bao quanh dòng điện trong đĩa bán kính $r$, $I_\text{enc} = I r^2/a^2$. Vậy
$$ B\,2\pi r = \mu_0 I\,\frac{r^2}{a^2}, \qquad B = \frac{\mu_0 I r}{2\pi a^2} \quad (r < a) . $$ {#eq:bsv-thick-wire}
:::

Từ trường tăng tuyến tính từ không trên trục đến giá trị lớn nhất $\mu_0 I/(2\pi a)$ tại bề mặt, rồi giảm theo $1/r$, @fig:bsv-thick-wire. Hãy so sánh với điện trường của một quả cầu tích điện trong Chương 3. Nó cũng tăng tuyến tính bên trong và giảm bên ngoài, nhưng theo $1/r^2$.

::: figure fig:bsv-thick-wire {fig=e1-08-thick-wire width=1}
(a) Mặt cắt của một dây dày bán kính $a$, với dòng điện đi ra khỏi trang giấy phân bố trên đó, và hai vòng Ampère: một vòng bên trong, chỉ bao quanh phần dòng điện được tô, và một vòng bên ngoài. (b) Từ trường theo $r/a$, theo đơn vị $\mu_0 I/(2\pi a)$: tuyến tính bên trong, $1/r$ bên ngoài, lớn nhất tại bề mặt.
:::

::: example ex:bsv-thick-wire (Một dây đồng)
Một dây đồng bán kính \qty{1.0}{mm} mang dòng điện \qty{10}{A}. Hãy tìm từ trường tại bề mặt của nó, và tại một nửa bán kính.

*Lời giải.* Tại bề mặt, theo @eq:bsv-wire với $r = a$,
$$ B = \frac{\mu_0 I}{2\pi a} = \frac{\const{mu_0} \times \qty{10}{A}}{2\pi \times \qty{1.0e-3}{m}} = \qty{2.0e-3}{T} . $$
Tại $r = a/2$, @eq:bsv-thick-wire cho một nửa giá trị này, $\qty{1.0}{mT}$.

*Kiểm tra.* $\qty{2}{mT}$ gấp 40 lần từ trường Trái Đất, ngay tại bề mặt của một dây điện thông thường trong nhà. Từ trường giảm nhanh theo khoảng cách: ở \qty{5}{cm} nó bằng $\qty{40}{\mu T}$, như trong @ex:bsv-wire-compass.
:::

## Ống dây

Một **ống dây** là một cuộn dây dài, một dây dẫn quấn theo hình xoắn ốc trên một hình trụ. Giả sử nó có $n$ vòng trên mỗi mét và mang dòng điện $I$. Khi các vòng sát nhau, dòng điện giống như một lớp dòng điện mỏng chạy vòng quanh hình trụ. @fig:bsv-solenoid cho thấy các đường sức từ của một ống dây có độ dài hữu hạn, được tính từ định luật Biot-Savart với @eq:bsv-loop-axis và dạng ngoài trục của nó. Bên trong, xa hai đầu, các đường sức thẳng, song song và cách đều nhau: từ trường đều. Bên ngoài, từ trường yếu.

::: figure fig:bsv-solenoid {fig=e1-08-solenoid width=1}
(a) Một ống dây dài $8R$ với 40 vòng, cắt dọc theo trục, với các đường sức từ được tính từ định luật Biot-Savart. Bên trong, các đường sức gần như đều. Bên ngoài, chúng tỏa ra trên một vùng không gian lớn, và từ trường yếu. (b) Phần giữa của một ống dây dài và một vòng Ampère hình chữ nhật $abcd$, với cạnh $ab$ dài $h$ ở bên trong và cạnh $cd$ ở bên ngoài.
:::

::: derivation der:bsv-solenoid (Từ trường bên trong một ống dây dài)
Hãy lấy một ống dây dài đến mức có thể coi là dài vô hạn. Theo tính đối xứng, từ trường hướng dọc theo trục, và độ lớn của nó chỉ phụ thuộc vào khoảng cách đến trục. Trước hết, hãy lấy một vòng hình chữ nhật ở bên ngoài ống dây, với hai cạnh song song với trục ở hai khoảng cách khác nhau. Không có dòng điện nào đi qua nó, và hai cạnh ngắn vuông góc với từ trường, nên từ trường trên hai cạnh dài bằng nhau. Từ trường bên ngoài như nhau ở mọi khoảng cách. Ở rất xa nó phải tiến đến không, nên nó bằng không ở mọi nơi bên ngoài. Bây giờ hãy lấy vòng $abcd$ của @fig:bsv-solenoid (b), với cạnh $ab$ dài $h$ ở bên trong. Chỉ $ab$ đóng góp vào lưu số: $cd$ ở bên ngoài, nơi $B = 0$, còn $bc$ và $da$ vuông góc với $\mathbf{B}$ ở bên trong và không có từ trường ở bên ngoài. Vòng bao quanh $nh$ vòng dây, mỗi vòng có dòng điện $I$:
$$ B h = \mu_0 n h I, \qquad B = \mu_0 n I . $$ {#eq:bsv-solenoid}
Cạnh $ab$ có thể ở khoảng cách bất kì đến trục, nên từ trường như nhau tại mọi điểm bên trong.
:::

Từ trường bên trong một [ống dây]{.idx sub="từ trường bên trong"} dài phụ thuộc vào số vòng trên mỗi mét và vào dòng điện, chứ không phụ thuộc vào bán kính. Một ống dây hẹp và một ống dây rộng có cùng $n$ và $I$ có cùng từ trường. Điều đó trả lời câu hỏi thứ hai của @fig:bsv-predict. Một ống dây rộng có các vòng dài hơn và cần nhiều dây hơn, nhưng mỗi vòng ở xa tâm hơn, và hai tác dụng đó bù trừ nhau. Từ trường của một cuộn dây có các vòng nằm ở cùng một chỗ, @eq:bsv-loop-centre, thì giảm theo bán kính. Còn trong ống dây, các vòng trải dọc theo chiều dài chứ không nằm ở cùng một chỗ.

::: example ex:bsv-solenoid (Một ống dây trong phòng thí nghiệm)
Một ống dây có 1000 vòng trên mỗi mét và mang dòng điện \qty{2.0}{A}. Hãy tìm từ trường bên trong.

*Lời giải.* Theo @eq:bsv-solenoid,
$$ B = \mu_0 n I = \const{mu_0} \times \qty{1000}{1/m} \times \qty{2.0}{A} = \qty{2.5e-3}{T} . $$

*Kiểm tra.* 1000 vòng trên một mét nghĩa là các vòng dây dày khoảng \qty{1}{mm}, xếp sát nhau. Một từ trường \qty{2.5}{mT} gấp khoảng 50 lần từ trường Trái Đất. Để có từ trường \qty{1}{T}, cùng ống dây đó sẽ cần \qty{800}{A}, và dây sẽ nóng chảy. Các nam châm mạnh dùng nhiều lớp vòng dây, lõi sắt (Chương 9), hoặc dây [siêu dẫn]{.idx key="nam châm siêu dẫn"}.
:::

Một ống dây thật có hai đầu. @fig:bsv-solenoid-axis cho thấy từ trường trên trục của một ống dây dài $L$ và bán kính $R$, là tổng của @eq:bsv-loop-axis trên các vòng của nó. Tại tâm, nó gần bằng $\mu_0 n I$ khi $L$ gấp vài lần $R$. Tại mỗi đầu, nó bằng một nửa giá trị đó, vì ống dây chỉ trông như dài vô hạn về một phía: từ trường tại một đầu bằng một nửa từ trường của một ống dây kéo dài về cả hai phía.

::: figure fig:bsv-solenoid-axis {fig=e1-08-solenoid-axis width=0.9 interactive=loop-solenoid}
Từ trường trên trục của một ống dây bán kính $R$ và độ dài $L$, theo đơn vị $\mu_0 n I$, theo $z/L$, với $L = R$, $L = 4R$ và $L = 20R$. Ống dây càng dài, từ trường bên trong càng phẳng, và càng gần $\mu_0 n I$. Tại hai đầu, $z = \pm L/2$, từ trường gần bằng một nửa. Trên trang web, một thanh trượt thêm vòng dây và kéo dài cuộn dây từ một vòng thành một ống dây dài.
:::

## Cuộn dây hình xuyến

Một **cuộn dây hình xuyến** là một ống dây được uốn thành một vành khuyên, nên nó không có đầu: một dây dẫn quấn $N$ vòng quanh một vành khuyên có mặt cắt bất kì, @fig:bsv-toroid. Theo tính đối xứng, các đường sức từ là những đường tròn quanh trục của vành khuyên. Hãy lấy một đường tròn bán kính $r$ quanh trục đó làm vòng Ampère. Bên trong vành khuyên, vòng bao quanh tất cả $N$ vòng dây, mỗi vòng có dòng điện $I$ đi qua theo cùng một chiều:
$$ B\,2\pi r = \mu_0 N I, \qquad B = \frac{\mu_0 N I}{2\pi r} . $$ {#eq:bsv-toroid}
Một vòng ở bên ngoài vành khuyên, trong lỗ hoặc ở ngoài mép ngoài, có dòng điện tổng đi qua bằng không. Trong lỗ không có dòng điện nào đi qua, còn ở ngoài mép ngoài mỗi vòng dây đi qua một lần lên và một lần xuống. Vậy từ trường bên ngoài một [cuộn dây hình xuyến]{.idx sub="từ trường bên ngoài"} bằng không.

::: figure fig:bsv-toroid {fig=e1-08-toroid width=1}
(a) Một cuộn dây hình xuyến $N$ vòng nhìn từ trên xuống, với một đường tròn Ampère bán kính $r$ bên trong vành khuyên và hai đường tròn bên ngoài nó. (b) Từ trường theo $r$: bằng không trong lỗ, bằng $\mu_0 N I/(2\pi r)$ bên trong vành khuyên từ bán kính trong $a$ đến bán kính ngoài $b$, và bằng không bên ngoài.
:::

Từ trường của một cuộn dây hình xuyến không đều: nó giảm theo $1/r$ từ mép trong đến mép ngoài. Khi vành khuyên mảnh, $b - a \ll a$, từ trường gần như đều, và với $n = N/(2\pi r)$ vòng trên mỗi mét, nó bằng $\mu_0 n I$, từ trường của ống dây. Một cuộn dây hình xuyến giữ toàn bộ từ trường bên trong vành khuyên, nên nó có ích trong máy biến áp và trong các thiết bị không được gây nhiễu cho thiết bị bên cạnh.

## Khi tính đối xứng không còn

Định luật Ampère đúng với mọi dòng điện không đổi, nhưng nó chỉ cho từ trường khi có một tính đối xứng. @fig:bsv-symmetry-fails cho thấy hai trường hợp nó không dùng được. Với một vòng dây tròn đơn lẻ, lưu số quanh một đường tròn đi qua vòng dây bằng $\mu_0 I$, nhưng $B$ thay đổi về độ lớn và hướng dọc theo mọi đường cong bạn có thể vẽ, nên bạn không thể đưa nó ra ngoài tích phân. Với một đoạn dây thẳng ngắn, định luật ở dạng @eq:bsv-ampere thậm chí không áp dụng được, vì dòng điện của một đoạn dây không khép kín, và các mặt khác nhau có cùng biên có các dòng điện khác nhau đi qua. Trong cả hai trường hợp, bạn quay lại định luật Biot-Savart, @eq:bsv-finite-wire và @eq:bsv-loop-axis.

::: figure fig:bsv-symmetry-fails {fig=e1-08-symmetry-fails width=1}
(a) Một vòng dòng điện, cắt qua trục của nó, với các đường sức từ và một đường cong tròn $C$ bao quanh một bên của dây. Lưu số bằng $\mu_0 I$, nhưng từ trường thay đổi độ lớn dọc theo $C$: các mũi tên cho thấy $\mathbf{B}$ tại các điểm của $C$. (b) Một đoạn dây ngắn, với một mặt phẳng và một mặt dạng túi có cùng biên. Dòng điện chỉ đi qua mặt phẳng, nên @eq:bsv-ampere cho hai câu trả lời. Định luật cần một mạch kín.
:::

::: check chk:bsv-ampere
1. Một đường cong kín bao quanh một dây có dòng điện \qty{5.0}{A} hướng lên và một dây có dòng điện \qty{2.0}{A} hướng xuống. Lưu số của $\mathbf{B}$ quanh đường cong bằng bao nhiêu?
2. Lưu số của $\mathbf{B}$ quanh một đường cong bằng không. $\mathbf{B}$ có bằng không trên đường cong không? Hãy cho một ví dụ.
3. Bạn tăng gấp đôi bán kính của một ống dây dài và giữ nguyên $n$ và $I$. Từ trường bên trong thay đổi thế nào?
4. Bên trong một dây dày có dòng điện phân bố đều, từ trường lớn nhất ở đâu?
:::
