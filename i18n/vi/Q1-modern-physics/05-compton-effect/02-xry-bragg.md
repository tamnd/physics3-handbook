---
title: Định luật Bragg
source: content/Q1-modern-physics/05-compton-effect/02-xry-bragg.md
source_hash: "06b01dbe"
translator: agent
reviewed_by: ""
---

Các vạch của molypđen ở mục trước có bước sóng cỡ $\qty{70}{pm}$, và không cây thước nào đo được độ dài nhỏ đến thế. Với ánh sáng nhìn thấy, ta dùng cách tử có các vạch cách nhau cỡ một micrômét, gần bằng bước sóng. Bước sóng tia X ngắn hơn hàng nghìn lần, và không ai kẻ được các vạch sát nhau như vậy. Nhưng tự nhiên đã làm sẵn những cách tử ấy. Trong tinh thể, các nguyên tử xếp thành hàng và thành mặt phẳng, cách nhau vài phần mười nanômét. Ta sẽ thấy vì sao các mặt phẳng trong tinh thể chỉ phản xạ tia X ở một số góc. Rồi ta xem cha con Bragg đã biến sự phản xạ này thành máy quang phổ tia X ra sao.

## Các vết của Laue

Năm 1912, các nhà vật lí vẫn còn tranh cãi tia X là sóng hay là dòng hạt. Max Laue ở München nghĩ ra một cách thử. Nếu tia X là sóng có bước sóng cỡ khoảng cách giữa các nguyên tử, thì tinh thể sẽ đóng vai cách tử đối với nó. Walter Friedrich và Paul Knipping làm thí nghiệm [@friedrich1913]. Họ chiếu một chùm tia X hẹp qua tinh thể, lúc đầu là đồng sunfat, sau là sphalerit. Phía sau đặt một kính ảnh. Ngoài vết của chùm tia đi thẳng, kính ảnh còn hiện một hình gồm nhiều vết nhỏ hơn, @fig:xry-laue. Khi trục lập phương của sphalerit nằm dọc theo chùm tia, hình các vết có đối xứng bậc bốn của hình lập phương. Laue giải thích các vết là kết quả giao thoa của sóng do các nguyên tử tán xạ. Vậy các vết cho thấy cùng lúc hai điều. Tia X là sóng, và nguyên tử trong tinh thể nằm trên một mạng đều đặn.

::: figure fig:xry-laue {fig=q1-05-laue width=1}
Bố trí thí nghiệm của Friedrich, Knipping và Laue (1912), sơ đồ không theo tỉ lệ. Chùm tia hẹp đi qua tinh thể. Ngoài chùm đi thẳng, kính ảnh ghi lại các vết ở những chỗ sóng do nguyên tử tán xạ cộng lại với nhau. Hình nhìn chính diện bên phải cho thấy kiểu hình vết mà tinh thể lập phương tạo ra khi trục lập phương dọc theo chùm tia.
:::

Nhưng hình của Laue khó đọc. Tinh thể có nhiều hướng mạng, còn ống thì phát ra cả một dải liên tục bước sóng. Cùng năm đó, William Lawrence Bragg, khi ấy là sinh viên ở Cambridge, tìm ra một bức tranh đơn giản hơn. Mỗi vết là sự phản xạ của chùm tia trên một họ mặt phẳng nguyên tử trong tinh thể.

## Phản xạ trên các mặt phẳng

Bragg coi tinh thể là một chồng mặt phẳng nguyên tử song song, cách nhau một khoảng $d$, @fig:xry-bragg-planes. Chùm tia X song song có bước sóng $\lambda$ chiếu tới các mặt phẳng dưới góc trượt $\theta$, tức góc giữa tia và mặt phẳng. Trước hết hãy xét một mặt phẳng. Mỗi nguyên tử trên đó tán xạ một phần nhỏ của sóng ra mọi hướng. Giờ hãy nhìn theo hướng phản xạ gương. Theo hướng này, quãng đường đi vào và đi ra là như nhau với mọi nguyên tử trên mặt phẳng. Nên sóng từ tất cả các nguyên tử ấy tới nơi cùng pha, và mỗi mặt phẳng đóng vai một gương yếu.

Một gương yếu thì chưa đủ, vì chùm tia gặp hàng nghìn mặt phẳng. Các phản xạ của chúng không đi cùng quãng đường. Tia phản xạ trên mặt phẳng thứ hai đi xa hơn tia phản xạ trên mặt phẳng thứ nhất. Trên @fig:xry-bragg-planes, phần đường đi thêm là hai đoạn ngắn ở hai bên nguyên tử phía dưới. Mỗi đoạn dài $d\sin\theta$, nên hiệu đường đi là $2d\sin\theta$. Sóng từ mọi mặt phẳng cộng lại khi hiệu này bằng một số nguyên lần bước sóng.

::: figure fig:xry-bragg-planes {fig=q1-05-bragg-planes width=1 interactive=bragg-planes}
Hai tia phản xạ trên hai mặt phẳng kề nhau của tinh thể. Tia phía dưới đi thêm quãng $2d\sin\theta$, là hai đoạn được đánh dấu. Sóng từ mọi mặt phẳng cộng lại cùng pha khi quãng này bằng một số nguyên lần bước sóng.
:::

::: theorem thm:xry-bragg (Điều kiện Bragg) {lean="none: the geometry of the path difference is a target of the Lean list of Q1 that is not written yet"}
Cho chùm tia X song song, đơn sắc, bước sóng $\lambda$, chiếu dưới góc trượt $\theta$ lên một họ mặt phẳng nguyên tử song song. Góc được đo từ các mặt phẳng, và các mặt phẳng cách đều nhau một khoảng $d$. Khi đó các phản xạ gương trên mọi mặt phẳng cùng pha khi và chỉ khi
$$
2d\sin\theta = n\lambda, \qquad n = 1, 2, 3, \ldots
$$ {#eq:xry-bragg}
Chùm phản xạ đi ra với cùng góc trượt ở phía bên kia. Nên nó bị lệch một góc $2\theta$ so với hướng chùm tới. Phản xạ bậc $n$ chỉ tồn tại nếu $n\lambda \leq 2d$.
:::

Chứng minh chính là phần hình học của @fig:xry-bragg-planes. Các đường đứt là mặt sóng. Quãng đường đi thêm của tia phía dưới gồm hai cạnh của hai tam giác vuông. Mỗi tam giác có cạnh huyền $d$ và góc $\theta$, nên quãng đường đi thêm bằng $2d\sin\theta$. Sóng cộng lại cùng pha khi đường đi chênh nhau một số nguyên lần bước sóng. Số nguyên $n$ nào cũng cho cùng một pha, nên mỗi $n$ cho một phản xạ, gọi là phản xạ bậc $n$. Vì $\sin\theta \leq 1$, các bậc dừng lại ở $n\lambda \leq 2d$. Đây là **định luật Bragg**.

Định luật này có điều kiện. Các mặt phẳng phải phẳng, song song và cách đều nhau qua rất nhiều lớp, và tinh thể tốt thoả mãn điều này. Chùm tia phải song song. Ở một góc cho trước, mỗi bậc chỉ có một bước sóng thoả định luật, nên với phổ liên tục, ở mỗi góc chỉ những bước sóng ấy được phản xạ. Cẩn thận với góc: $\theta$ đo từ mặt phẳng, chứ không đo từ pháp tuyến như trong quang học, @fig:xry-bragg-angle. Định luật cho biết góc phản xạ nhưng không cho biết phản xạ mạnh hay yếu. Độ mạnh phụ thuộc vào loại nguyên tử trên các mặt phẳng.

::: figure fig:xry-bragg-angle {fig=q1-05-bragg-angle width=0.8}
Các góc trong phản xạ Bragg. Góc trượt $\theta$ đo từ mặt phẳng, và chùm phản xạ lệch $2\theta$ so với hướng chùm tới. Góc đo từ pháp tuyến, dùng cho gương trong quang học, là $90° - \theta$.
:::

Phản xạ sắc nét là nhờ số mặt phẳng rất lớn. Nếu chỉ có hai mặt phẳng, cường độ phản xạ sẽ thay đổi chậm theo góc, như với hai khe. Nhưng trên đường đi của chùm tia, tinh thể có hàng nghìn mặt phẳng. Cũng như cách tử có nhiều vạch (@eq:cri-grating), sóng từ chúng chỉ cộng lại khi điều kiện được thoả gần như chính xác. Chỉ cần đổi góc một chút, sóng từ hai mặt phẳng nằm xa nhau trong chồng đã lệch nhau nửa bước sóng. Chúng triệt tiêu nhau từng cặp. Nên tinh thể chỉ phản xạ ở các góc của @eq:xry-bragg và gần như không phản xạ ở góc nào khác. Gương phản xạ ánh sáng nhìn thấy ở mọi góc. Tinh thể phản xạ một bước sóng tia X chỉ ở vài góc.

Vậy sao tinh thể không phản xạ ánh sáng nhìn thấy theo cách này? Giới hạn $n\lambda \leq 2d$ không cho phép. Với $d = \qty{0.28}{nm}$ và $\lambda = \qty{500}{nm}$, bậc thứ nhất sẽ cần $\sin\theta = 900$. Tinh thể là cách tử đối với tia X, nhưng không phải cách tử với bất kì bước sóng nào dài hơn $2d$.

## Khoảng cách mặt phẳng trong muối mỏ

Muốn đo bước sóng bằng @eq:xry-bragg, ta cần biết $d$. Nhưng đo khoảng cách giữa các mặt phẳng nguyên tử bằng cách nào? Với muối mỏ, NaCl, khối lượng riêng cho ta đáp số. Ion natri và ion clo xếp xen kẽ trên một mạng lập phương, @fig:xry-nacl. Hình lập phương cạnh $a$ trong hình chứa bốn ion mỗi loại, tức bốn đơn vị công thức NaCl. Các mặt phẳng song song với một mặt của hình lập phương cách nhau $d = a/2$. W. L. Bragg tìm ra cấu trúc này năm 1913, từ các phản xạ của muối mỏ và kali clorua [@bragg1913a].

::: figure fig:xry-nacl {fig=q1-05-nacl width=0.6}
Ô lập phương của muối mỏ. Ion natri (nhỏ) và ion clo (lớn) xen kẽ nhau dọc theo mỗi cạnh. Ô cạnh $a$ chứa bốn đơn vị công thức NaCl. Các mặt phẳng song song với một mặt cách nhau $d = a/2$.
:::

::: example ex:xry-nacl (Khoảng cách mặt phẳng của muối mỏ tính từ khối lượng riêng)
Muối mỏ có khối lượng riêng $\rho = \qty{2.165}{g/cm^3}$ và khối lượng mol $M = \qty{58.44}{g/mol}$. Tìm $a$ và khoảng cách $d$ giữa các mặt phẳng song song với một mặt.

Ô chứa bốn đơn vị công thức, nên khối lượng ô là $4M/N_\mathrm{A} = 4 \times \qty{58.44}{g/mol} / \qty{6.02214e23}{mol^{-1}} = \qty{3.8817e-22}{g}$. Thể tích bằng khối lượng chia khối lượng riêng, $a^3 = \qty{3.8817e-22}{g} / \qty{2.165}{g/cm^3} = \qty{1.7929e-22}{cm^3}$. Lấy căn bậc ba được $a = \qty{5.6388e-8}{cm} = \qty{0.56388}{nm}$, và $d = a/2 = \qty{0.28194}{nm}$.

Phép tính cần hằng số Avogadro, hay khối lượng của một nguyên tử. Cha con Bragg lấy khối lượng nguyên tử hiđro là $\qty{1.64e-24}{g}$ [@bragg1913]. Con số này thấp hơn giá trị ngày nay 2,0 phần trăm. Vì $a$ tỉ lệ với căn bậc ba của khối lượng, các khoảng cách của họ nhỏ quá 0,67 phần trăm. Nên bước sóng tia X thời ấy chỉ chính xác đến mức khối lượng nguyên tử cho phép.
:::

::: example ex:xry-mo-angle (Vạch K-alpha của molypđen trên muối mỏ)
Vạch K-alpha của molypđen, $\lambda = \qty{71.07}{pm}$, chiếu lên mặt lập phương của muối mỏ, $d = \qty{281.94}{pm}$. Tìm góc trượt ở bậc một và bậc hai, và bậc cao nhất.

Ở bậc một, $\sin\theta = \lambda/(2d) = 71{,}07/563{,}88 = 0{,}12604$, nên $\theta = \qty{7.241}{°}$, và chùm tia lệch $2\theta = \qty{14.48}{°}$. Ở bậc hai, $\sin\theta = 0{,}25208$ và $\theta = \qty{14.60}{°}$. Bậc cao nhất thoả $n \leq 2d/\lambda = 7{,}93$, nên $n = 7$.

Hai vạch K-alpha 1 ở $\qty{70.93}{pm}$ và K-alpha 2 ở $\qty{71.36}{pm}$ phản xạ ở bậc một tại $\qty{7.227}{°}$ và $\qty{7.271}{°}$. Chúng chỉ cách nhau $\qty{0.044}{°}$. Ở bậc ba, chúng nằm ở $\qty{22.17}{°}$ và $\qty{22.31}{°}$, cách nhau xa gấp ba. Bậc càng cao thì càng tách tốt các vạch gần nhau, giống như với cách tử.
:::

## Máy quang phổ của cha con Bragg

Kính ảnh cho biết tia đi đâu, nhưng không cho biết tia mạnh hay yếu. Năm 1913, William Henry Bragg ở Leeds cùng con trai chế tạo một dụng cụ đo được cả hai, @fig:xry-spectrometer [@bragg1913]. Một khe trên khối chì cho một chùm tia X hẹp từ ống đi ra. Tinh thể đặt trên bàn xoay phản xạ chùm tia này. Buồng ion hoá gắn trên một cánh tay quay quanh cùng trục hứng lấy tia phản xạ. Tia X ion hoá chất khí trong buồng, và dòng điện qua chất khí cho biết cường độ của tia. Khi tinh thể quay một góc $\theta$ so với chùm tia, buồng phải quay một góc $2\theta$ mới hứng được tia phản xạ.

::: figure fig:xry-spectrometer {fig=q1-05-spectrometer width=1}
Máy quang phổ tia X của cha con Bragg (1913), nhìn từ trên xuống, sơ đồ không theo tỉ lệ. Tinh thể quay một góc $\theta$, và buồng ion hoá trên cánh tay quay một góc $2\theta$. Dòng điện trong buồng cho biết cường độ của tia phản xạ.
:::

Vậy ở mỗi vị trí, buồng cho một con số về cường độ, trong khi kính ảnh của Laue chỉ cho các vết. Cha con Bragg xoay tinh thể từng nấc và đọc dòng điện ở mỗi nấc. Bằng cách đó họ ghi được phổ của ống, tức cường độ theo góc.

::: experiment xp:xry-bragg1913 (Tia từ bia bạch kim ở ba bậc, 1913)
Cha con Bragg cho tia từ ống có bia bạch kim phản xạ trên mặt lập phương của tinh thể muối mỏ [@bragg1913]. Dòng điện có ba đỉnh nhọn, họ gọi là A, B và C. Các đỉnh nằm ở vị trí buồng $2\theta = \qty{27.3}{°}$, $\qty{23.1}{°}$ và $\qty{19.9}{°}$. Các tia này có thể đến từ ống, cũng có thể đến từ tinh thể. Một tấm chắn bằng nhôm hấp thụ tia của mỗi đỉnh như nhau, dù đặt trước hay sau tinh thể. Và các đỉnh không phụ thuộc loại tinh thể. Vậy các tia đến từ ống. Ở các góc lớn hơn, họ lại gặp các đỉnh ấy. Đỉnh B xuất hiện ở

| Bậc $n$ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Vị trí buồng $2\theta$ | $\qty{23.1}{°}$ | $\qty{47.3}{°}$ | $\qty{73.3}{°}$ |
| $\sin\theta$ | 0,200 | 0,401 | 0,597 |

Các sin theo tỉ số 1 : 2 : 3, đúng như @eq:xry-bragg nói cho một bước sóng ở ba bậc.
:::

Ba giá trị sin vừa kiểm tra @eq:xry-bragg, vừa cho ta bước sóng. Khớp một đường thẳng qua gốc toạ độ cho $\sin\theta$ theo $n$, @fig:xry-bragg-orders. Hệ số góc là $\lambda/(2d) = 0{,}1995$, và ba điểm lệch khỏi đường không quá 0,002. Với khoảng cách mặt phẳng ở @ex:xry-nacl, bước sóng của B là $\lambda = 2d \times 0{,}1995 = \qty{112.5}{pm}$.

::: figure fig:xry-bragg-orders {fig=q1-05-bragg-orders width=0.8}
Đỉnh B của cha con Bragg (1913) ở ba bậc: sin của góc trượt theo bậc. Đường thẳng qua gốc toạ độ là đường khớp bình phương tối thiểu, có hệ số góc $\lambda/(2d)$.
:::

Chính cha con Bragg chưa làm được việc này. Lúc viết bài báo, họ chưa biết cấu trúc của muối mỏ. Họ đưa ra hai phỏng đoán về cách xếp các nguyên tử. Hai phỏng đoán cho đỉnh B bước sóng $\lambda = \qty{0.178}{nm}$ hoặc $\qty{0.089}{nm}$, chênh nhau hai lần. So với $\qty{112.5}{pm}$ ngày nay, giá trị đầu dài quá 58 phần trăm, giá trị sau ngắn quá 21 phần trăm. Cấu trúc trong @fig:xry-nacl, tìm ra sau đó cũng trong năm 1913, mới cho khoảng cách đúng [@bragg1913a]. Bước sóng đo bằng tinh thể chỉ đúng đến mức khoảng cách mặt phẳng của tinh thể đúng.

Ba đỉnh ấy là gì? Đó là các vạch L của bạch kim. Với $d$ ngày nay, đỉnh A cho $\lambda = 2d\sin(\qty{13.65}{°}) = \qty{133.1}{pm}$. Trong cơ sở dữ liệu NIST, vạch L-alpha 1 của bạch kim ở $\qty{9442.39}{eV}$, tức $\qty{131.31}{pm}$ [@deslattes2003]. Vạch này sẽ đặt buồng ở $2\theta = \qty{26.93}{°}$. Đỉnh của cha con Bragg xa hơn $\qty{0.37}{°}$. Con số này cỡ độ rộng chùm tia của họ, vì khe của họ rộng một phần ba độ. Đỉnh B và C là các vạch L-beta và L-gamma của bạch kim.

::: check chk:xry-bragg
1. Một tinh thể có các mặt phẳng cách nhau $\qty{0.200}{nm}$. Nó phản xạ tia X bước sóng $\qty{0.154}{nm}$ ở bậc một dưới góc trượt bao nhiêu? Chùm phản xạ lệch một góc bao nhiêu?
2. Một học sinh đo góc phản xạ Bragg từ pháp tuyến của các mặt phẳng rồi thay vào @eq:xry-bragg. Bước sóng bạn ấy tìm được dài quá hay ngắn quá?
3. Vì sao tinh thể muối mỏ không cho phản xạ Bragg với ánh sáng đỏ?
:::
