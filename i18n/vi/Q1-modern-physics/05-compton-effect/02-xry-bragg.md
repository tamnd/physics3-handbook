---
title: Định luật Bragg
source: content/Q1-modern-physics/05-compton-effect/02-xry-bragg.md
source_hash: "e88e4401"
translator: agent
reviewed_by: ""
---

Một cách tử cho ánh sáng nhìn thấy có các vạch cách nhau khoảng một micrômét, gần bằng bước sóng của ánh sáng. Tia X có bước sóng ngắn hơn hàng nghìn lần, và không ai có thể kẻ các vạch gần nhau như vậy. Một tinh thể không cần được kẻ vạch: các nguyên tử của nó nằm thành hàng và thành mặt phẳng cách nhau vài phần mười nanômét. Mục này cho thấy các mặt phẳng của một tinh thể chỉ phản xạ tia X tại một số góc như thế nào, và cha con Bragg đã biến sự phản xạ thành một máy quang phổ cho tia X như thế nào.

## Các vết của Laue

Năm 1912 Max Laue ở Munich đặt câu hỏi liệu các nguyên tử của một tinh thể có thể đóng vai trò một cách tử cho tia X không, nếu tia X là sóng có bước sóng gần bằng khoảng cách giữa các nguyên tử. Walter Friedrich và Paul Knipping chiếu một chùm tia X hẹp qua một tinh thể đồng sunfat và sau đó qua một tinh thể sphalerit, với một kính ảnh phía sau [@friedrich1913]. Ngoài vết của chùm tia trực tiếp, kính ảnh cho thấy một hình gồm các vết nhỏ hơn, @fig:xry-laue. Một tinh thể sphalerit với trục của hình lập phương dọc theo chùm tia cho một hình có đối xứng bậc bốn của hình lập phương. Laue giải thích các vết là giao thoa của các sóng mà các nguyên tử tán xạ. Các vết cho thấy hai điều cùng lúc: tia X là sóng, và các nguyên tử của một tinh thể nằm trên một mạng tinh thể đều đặn.

::: figure fig:xry-laue {fig=q1-05-laue width=1}
Bố trí của Friedrich, Knipping và Laue (1912), một sơ đồ không theo tỉ lệ. Một chùm tia hẹp đi qua tinh thể. Ngoài chùm tia trực tiếp, kính ảnh ghi lại các vết theo các hướng mà ở đó các sóng do các nguyên tử tán xạ cộng lại. Hình nhìn từ phía trước ở bên phải cho thấy loại hình mà một tinh thể lập phương cho khi trục của hình lập phương dọc theo chùm tia.
:::

Hình của Laue khó đọc, vì một tinh thể có nhiều hướng mạng và ống phát ra một phổ liên tục của các bước sóng. William Lawrence Bragg, một sinh viên ở Cambridge, tìm ra một bức tranh đơn giản hơn trong cùng năm đó: mỗi vết là một phản xạ của chùm tia từ một họ mặt phẳng nguyên tử trong tinh thể.

## Phản xạ từ các mặt phẳng

Hãy xem tinh thể như một chồng các mặt phẳng nguyên tử song song, cách nhau một khoảng $d$, @fig:xry-bragg-planes. Một chùm tia X song song có bước sóng $\lambda$ chiếu vào các mặt phẳng tại góc trượt $\theta$, góc giữa tia và mặt phẳng. Mỗi nguyên tử tán xạ một phần nhỏ của sóng theo mọi hướng. Theo hướng của phản xạ gương, các sóng từ mọi nguyên tử của một mặt phẳng tới nơi cùng pha, vì đường đi của tia tới và tia phản xạ có cùng tổng độ dài với mọi nguyên tử của mặt phẳng. Một mặt phẳng đóng vai trò một gương yếu.

Các phản xạ gương từ các mặt phẳng khác nhau không có cùng đường đi. Một tia phản xạ từ mặt phẳng thứ hai đi xa hơn một tia phản xạ từ mặt phẳng thứ nhất. Trong @fig:xry-bragg-planes, đường đi thêm là hai đoạn ngắn ở hai bên nguyên tử phía dưới, mỗi đoạn có độ dài $d\sin\theta$, nên hiệu đường đi là $2d\sin\theta$. Các sóng từ mọi mặt phẳng cộng lại khi hiệu này là một số nguyên lần bước sóng.

::: figure fig:xry-bragg-planes {fig=q1-05-bragg-planes width=1 interactive=bragg-planes}
Hai tia phản xạ từ hai mặt phẳng kề nhau của một tinh thể. Tia phía dưới đi thêm đường đi $2d\sin\theta$, hai đoạn được đánh dấu. Các sóng từ mọi mặt phẳng cộng lại cùng pha khi đường đi này là một số nguyên lần bước sóng.
:::

::: theorem thm:xry-bragg (Điều kiện Bragg) {lean="none: the geometry of the path difference is a target of the Lean list of Q1 that is not written yet"}
Cho một chùm tia X song song có một bước sóng $\lambda$ chiếu vào một họ mặt phẳng nguyên tử song song, cách đều nhau một khoảng $d$, tại góc trượt $\theta$ đo từ các mặt phẳng. Khi đó các phản xạ gương từ mọi mặt phẳng cùng pha khi và chỉ khi
$$
2d\sin\theta = n\lambda, \qquad n = 1, 2, 3, \ldots
$$ {#eq:xry-bragg}
Chùm tia phản xạ rời đi tại cùng góc trượt ở phía bên kia, nên nó bị quay một góc $2\theta$ so với hướng của chùm tia tới. Một phản xạ bậc $n$ chỉ tồn tại nếu $n\lambda \leq 2d$.
:::

Chứng minh là hình học của @fig:xry-bragg-planes: các đường đứt nét là các mặt sóng, và đường đi thêm của tia phía dưới là hai cạnh của các tam giác vuông có cạnh huyền $d$ và góc $\theta$, nên bằng $2d\sin\theta$. Các sóng cộng lại cùng pha khi đường đi của chúng khác nhau một số nguyên lần bước sóng. Bậc $n$ là một số nguyên vì một hiệu đường đi $n\lambda$ cho cùng một pha với mọi $n$ nguyên, và $\sin\theta \leq 1$ cho giới hạn $n\lambda \leq 2d$. Đây là **định luật Bragg**.

Định luật có các điều kiện của nó. Các mặt phẳng phải phẳng, song song và cách đều nhau qua nhiều mặt phẳng, điều mà một tinh thể tốt cho. Chùm tia phải song song và, với một góc duy nhất, có một bước sóng; một phổ liên tục được phản xạ tại mỗi góc với các bước sóng tuân theo định luật tại góc đó. Góc $\theta$ được đo từ các mặt phẳng, không phải từ pháp tuyến như trong quang học, @fig:xry-bragg-angle. Định luật cho các góc của các phản xạ nhưng không cho độ mạnh của chúng, độ mạnh này phụ thuộc vào loại nguyên tử trong các mặt phẳng.

::: figure fig:xry-bragg-angle {fig=q1-05-bragg-angle width=0.8}
Các góc của một phản xạ Bragg. Góc trượt $\theta$ được đo từ mặt phẳng, và chùm tia phản xạ bị quay một góc $2\theta$ so với hướng của chùm tia tới. Góc đo từ pháp tuyến, dùng cho các gương trong quang học, là $90° - \theta$.
:::

Vì sao phản xạ sắc nét? Với hai mặt phẳng, cường độ phản xạ sẽ thay đổi chậm theo góc, như với hai khe. Một tinh thể có hàng nghìn mặt phẳng trên đường đi của chùm tia. Như với một cách tử có nhiều vạch (@eq:cri-grating), các sóng của nhiều mặt phẳng chỉ cộng lại khi điều kiện đúng gần như chính xác. Một thay đổi nhỏ của góc làm cho các sóng của các mặt phẳng ở xa nhau trong chồng khác nhau nửa bước sóng, và chúng triệt tiêu nhau từng cặp. Vì vậy tinh thể phản xạ tại các góc của @eq:xry-bragg và gần như không ở đâu khác. Một gương phản xạ ánh sáng nhìn thấy tại mọi góc; một tinh thể chỉ phản xạ một bước sóng tia X tại một vài góc.

Giới hạn $n\lambda \leq 2d$ giải thích vì sao ánh sáng nhìn thấy không có phản xạ Bragg. Với $d = \qty{0.28}{nm}$ và $\lambda = \qty{500}{nm}$, bậc thứ nhất sẽ cần $\sin\theta = 900$. Một tinh thể là một cách tử cho tia X và không cho bức xạ nào dài hơn $2d$.

## Khoảng cách giữa các mặt phẳng của muối mỏ

Để đo một bước sóng bằng @eq:xry-bragg, bạn cần $d$. Muối mỏ, NaCl, cho giá trị này từ khối lượng riêng của nó. Các ion natri và clo xen kẽ nhau trên một mạng lập phương, @fig:xry-nacl. Hình lập phương có cạnh $a$ trong hình chứa bốn ion của mỗi loại, bốn đơn vị công thức NaCl, và các mặt phẳng song song với một mặt của hình lập phương cách nhau một khoảng $d = a/2$. Năm 1913 W. L. Bragg tìm ra cấu trúc này từ các phản xạ của muối mỏ và của kali clorua [@bragg1913a].

::: figure fig:xry-nacl {fig=q1-05-nacl width=0.6}
Ô lập phương của muối mỏ. Các ion natri (nhỏ) và clo (lớn) xen kẽ nhau dọc theo mọi cạnh. Ô có cạnh $a$ chứa bốn đơn vị công thức NaCl. Các mặt phẳng song song với một mặt cách nhau $d = a/2$.
:::

::: example ex:xry-nacl (Khoảng cách giữa các mặt phẳng của muối mỏ từ khối lượng riêng của nó)
Muối mỏ có khối lượng riêng $\rho = \qty{2.165}{g/cm^3}$ và khối lượng mol $M = \qty{58.44}{g/mol}$. Tìm $a$ và khoảng cách $d$ giữa các mặt phẳng song song với một mặt.

Ô chứa bốn đơn vị công thức, nên khối lượng của nó là $4M/N_\mathrm{A} = 4 \times \qty{58.44}{g/mol} / \qty{6.02214e23}{mol^{-1}} = \qty{3.8817e-22}{g}$. Thể tích của nó là khối lượng chia cho khối lượng riêng, $a^3 = \qty{3.8817e-22}{g} / \qty{2.165}{g/cm^3} = \qty{1.7929e-22}{cm^3}$. Căn bậc ba là $a = \qty{5.6388e-8}{cm} = \qty{0.56388}{nm}$, và $d = a/2 = \qty{0.28194}{nm}$.

Kết quả cần hằng số Avogadro, hoặc khối lượng của một nguyên tử. Cha con Bragg lấy khối lượng của một nguyên tử hiđro là $\qty{1.64e-24}{g}$ [@bragg1913], thấp hơn giá trị ngày nay 2,0 phần trăm. Vì $a$ tỉ lệ với căn bậc ba của khối lượng, sai số này làm cho các khoảng cách của họ nhỏ quá 0,67 phần trăm. Các bước sóng tia X thời đó chỉ chính xác bằng khối lượng của nguyên tử.
:::

::: example ex:xry-mo-angle (Vạch K-alpha của molypđen trên muối mỏ)
Vạch K-alpha của molypđen, $\lambda = \qty{71.07}{pm}$, chiếu vào mặt lập phương của muối mỏ, $d = \qty{281.94}{pm}$. Tìm góc trượt của bậc thứ nhất và bậc thứ hai, và bậc cao nhất.

Ở bậc thứ nhất, $\sin\theta = \lambda/(2d) = 71{,}07/563{,}88 = 0{,}12604$, nên $\theta = \qty{7.241}{°}$, và chùm tia bị quay một góc $2\theta = \qty{14.48}{°}$. Ở bậc thứ hai, $\sin\theta = 0{,}25208$ và $\theta = \qty{14.60}{°}$. Bậc cao nhất có $n \leq 2d/\lambda = 7{,}93$, nên $n = 7$.

Hai vạch K-alpha 1 tại $\qty{70.93}{pm}$ và K-alpha 2 tại $\qty{71.36}{pm}$ có các góc bậc một $\qty{7.227}{°}$ và $\qty{7.271}{°}$, chỉ cách nhau $\qty{0.044}{°}$. Ở bậc thứ ba chúng ở $\qty{22.17}{°}$ và $\qty{22.31}{°}$, cách nhau xa gấp ba lần. Một bậc cao hơn tách các vạch gần nhau tốt hơn, như với một cách tử.
:::

## Máy quang phổ của cha con Bragg

Năm 1913 William Henry Bragg ở Leeds và con trai ông chế tạo một máy quang phổ tia X, @fig:xry-spectrometer [@bragg1913]. Một khe trong một khối chì cho một chùm tia X hẹp từ ống đi ra. Một tinh thể trên một bàn quay phản xạ chùm tia này, và một buồng ion hoá trên một cánh tay quay quanh cùng trục đó thu các tia phản xạ. Tia X ion hoá chất khí trong buồng, và dòng điện qua chất khí đo cường độ của chúng. Khi tinh thể quay một góc $\theta$ so với chùm tia, buồng phải quay một góc $2\theta$ để thu được phản xạ.

::: figure fig:xry-spectrometer {fig=q1-05-spectrometer width=1}
Máy quang phổ tia X của cha con Bragg (1913), nhìn từ trên xuống, một sơ đồ không theo tỉ lệ. Tinh thể quay một góc $\theta$, và buồng ion hoá trên cánh tay của nó quay một góc $2\theta$. Dòng điện trong buồng đo cường độ của các tia phản xạ.
:::

Buồng ion hoá cho một con số của cường độ tại mỗi vị trí đặt, trong khi kính ảnh của Laue chỉ cho các vết. Cha con Bragg quay tinh thể từng bước và đọc dòng điện, và như vậy họ ghi lại phổ của ống, cường độ theo góc.

::: experiment xp:xry-bragg1913 (Các tia của một bia bạch kim ở ba bậc, 1913)
Cha con Bragg phản xạ các tia của một ống có bia bạch kim từ mặt lập phương của một tinh thể muối mỏ [@bragg1913]. Dòng điện có ba đỉnh sắc nét, mà họ gọi là A, B và C, tại các vị trí đặt của buồng $2\theta = \qty{27.3}{°}$, $\qty{23.1}{°}$ và $\qty{19.9}{°}$. Một tấm chắn bằng nhôm hấp thụ các tia của một đỉnh theo cùng một cách trước và sau tinh thể, và các đỉnh không phụ thuộc vào loại tinh thể, nên các tia đến từ ống, không phải từ tinh thể. Họ tìm ở các góc lớn hơn và thấy lại các đỉnh. Đỉnh B xuất hiện tại

| Bậc $n$ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Vị trí đặt của buồng $2\theta$ | $\qty{23.1}{°}$ | $\qty{47.3}{°}$ | $\qty{73.3}{°}$ |
| $\sin\theta$ | 0,200 | 0,401 | 0,597 |

Các sin có tỉ số 1 : 2 : 3, như @eq:xry-bragg nói với một bước sóng ở ba bậc.
:::

Ba sin cho một phép kiểm tra @eq:xry-bragg và một giá trị của bước sóng. Một đường thẳng đi qua gốc được làm khớp với $\sin\theta$ theo $n$ có hệ số góc $\lambda/(2d) = 0{,}1995$, @fig:xry-bragg-orders, và ba điểm nằm cách nó trong khoảng 0,002. Với khoảng cách giữa các mặt phẳng của @ex:xry-nacl, bước sóng của B là $\lambda = 2d \times 0{,}1995 = \qty{112.5}{pm}$.

::: figure fig:xry-bragg-orders {fig=q1-05-bragg-orders width=0.8}
Đỉnh B của cha con Bragg (1913) ở ba bậc: sin của góc trượt theo bậc. Đường thẳng đi qua gốc là phép khớp bình phương tối thiểu, với hệ số góc $\lambda/(2d)$.
:::

Cha con Bragg chưa biết cấu trúc của muối mỏ khi họ viết bài báo này. Họ đưa ra hai phỏng đoán về cách sắp xếp các nguyên tử và được $\lambda = \qty{0.178}{nm}$ hoặc $\qty{0.089}{nm}$ cho đỉnh B, khác nhau một thừa số hai. So với $\qty{112.5}{pm}$ ngày nay, giá trị thứ nhất dài quá 58 phần trăm và giá trị thứ hai ngắn quá 21 phần trăm. Cấu trúc của @fig:xry-nacl, được tìm ra muộn hơn trong năm 1913, cho khoảng cách đúng [@bragg1913a]. Một bước sóng đo bằng một tinh thể chỉ chính xác bằng khoảng cách giữa các mặt phẳng của nó.

Các đỉnh là các vạch L của bạch kim. Với $d$ hiện đại, đỉnh A cho $\lambda = 2d\sin(\qty{13.65}{°}) = \qty{133.1}{pm}$. Vạch L-alpha 1 của bạch kim trong cơ sở dữ liệu NIST ở $\qty{9442.39}{eV}$, tức là $\qty{131.31}{pm}$, và nó sẽ đặt buồng tại $2\theta = \qty{26.93}{°}$ [@deslattes2003]. Đỉnh của cha con Bragg xa hơn $\qty{0.37}{°}$, cỡ độ rộng của chùm tia hẹp của họ, mà khe của họ làm rộng một phần ba độ. Các đỉnh B và C là các vạch L-beta và L-gamma của bạch kim.

::: check chk:xry-bragg
1. Một tinh thể có các mặt phẳng cách nhau $\qty{0.200}{nm}$. Tại góc trượt nào nó phản xạ tia X $\qty{0.154}{nm}$ ở bậc thứ nhất? Chùm tia phản xạ quay một góc bao nhiêu?
2. Một sinh viên đo góc của một phản xạ Bragg từ pháp tuyến của các mặt phẳng và đặt nó vào @eq:xry-bragg. Bước sóng của cô ấy dài quá hay ngắn quá?
3. Vì sao một tinh thể muối mỏ không cho phản xạ Bragg của ánh sáng đỏ?
:::
