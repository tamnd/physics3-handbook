---
title: Dòng điện dịch
source: content/E1-electricity-and-magnetism/12-maxwell-equations/01-mxw-displacement.md
source_hash: "91cdc1c8"
translator: agent:m1ch12
reviewed_by: ""
---

Ở Chương 8, khi đi một vòng quanh dây có dòng điện không đổi, chúng ta đã tìm ra [định luật Ampère]{.idx key="định luật Ampère!cho tụ điện đang nạp"} (@law:bsv-ampere). Với một vòng kín $C$ và một mặt $S$ bất kì có bờ là $C$,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} , $$ {#eq:mxw-ampere}
trong đó $I_\text{enc}$ là dòng điện qua $S$. Chiều đi quanh $C$ và pháp tuyến của $S$ gắn với nhau theo quy tắc bàn tay phải. Bây giờ chúng ta mắc một tụ điện vào dây rồi lại đi quanh dây một vòng. Trong mục này, chúng ta tìm xem định luật sai ở chỗ nào, và [Maxwell]{.idx key="Maxwell, James Clerk"} đã sửa nó ra sao.

## Vì sao mặt không quan trọng

Lấy hai mặt $S_1$ và $S_2$ có cùng bờ $C$. Ghép lại, chúng bao kín một miền không gian, như trong @fig:mxw-closed (a). Chọn pháp tuyến của cả hai mặt theo quy tắc bàn tay phải. Khi đó trên mặt kín, pháp tuyến của một mặt hướng ra ngoài và pháp tuyến của mặt kia hướng vào trong. Vậy dòng điện ra khỏi mặt kín bằng dòng điện qua $S_2$ trừ dòng điện qua $S_1$.

Theo sự bảo toàn điện tích (@law:chg-conservation), dòng điện ra khỏi một mặt kín bằng tốc độ giảm của điện tích bên trong nó. Với một dòng điện không đổi, điện tích không dồn lại ở đâu cả. Dòng điện đi vào mặt kín bao nhiêu thì đi ra bấy nhiêu. Vậy dòng điện qua $S_1$ và qua $S_2$ bằng nhau, và @eq:mxw-ampere cho cùng một lưu số, dù ta chọn mặt nào. Đây là điều kiện ẩn của định luật Ampère: điện tích không được dồn lại ở đâu cả.

::: figure fig:mxw-closed {fig=e1-12-closed width=1}
Hai mặt có chung một bờ $C$ khép kín một miền (màu xám). (a) Một dòng điện không đổi trong một dây dẫn. Dòng điện đi vào miền qua $S_1$ và đi ra qua $S_2$, nên cả hai mặt đều mang $I$. (b) Một dây dẫn kết thúc trên bản của một tụ điện. Dòng điện đi vào qua $S_1$, và không có gì đi ra qua $S_2$. Điện tích $Q$ trên bản nằm trong miền tăng với tốc độ $\mathrm{d}Q/\mathrm{d}t = I$.
:::

## Tụ điện đang nạp

Bây giờ cho dòng điện $I$ nạp một tụ điện, @fig:mxw-closed (b). Dây dẫn đi xuyên qua mặt $S_1$, còn $S_2$ nằm giữa hai bản và không có dây nào đi qua nó. Mặt kín chứa bản bên trái, và điện tích $Q$ của bản này tăng:
$$ \frac{\mathrm{d}Q}{\mathrm{d}t} = I . $$ {#eq:mxw-plate-charge}
Có dòng điện $I$ đi vào miền mà không có dòng điện nào đi ra. Vì vậy điện tích dồn lại trên bản, và dòng điện qua hai mặt khác nhau. Định luật Ampère, ở dạng @eq:mxw-ampere, cho hai giá trị khác nhau của cùng một lưu số. Vậy định luật không thể đúng trong khi tụ điện đang nạp.

Thế nhưng vẫn có một thứ xuyên qua $S_2$: điện trường giữa hai bản. Gọi $\Phi_E$ là thông lượng của $\mathbf{E}$ qua một mặt hở, với pháp tuyến theo quy tắc bàn tay phải. Trên mặt kín, thông lượng ra ngoài là $\Phi_E(S_2) - \Phi_E(S_1)$, và định luật Gauss (@law:gau-gauss) cho nó bằng $Q/\varepsilon_0$. Vậy thông lượng điện tăng khi điện tích tăng, và tốc độ tăng đúng bằng phần mà dòng điện còn thiếu.

::: derivation der:mxw-same-sum (Cùng một tổng qua mọi mặt)
Định luật Gauss trên mặt kín tạo bởi $S_1$ và $S_2$ cho
$$ \Phi_E(S_2) - \Phi_E(S_1) = \frac{Q}{\varepsilon_0} . $$
Nhân với $\varepsilon_0$ và lấy tốc độ biến thiên theo thời gian. Với @eq:mxw-plate-charge,
$$ \varepsilon_0\frac{\mathrm{d}\Phi_E(S_2)}{\mathrm{d}t} - \varepsilon_0\frac{\mathrm{d}\Phi_E(S_1)}{\mathrm{d}t} = \frac{\mathrm{d}Q}{\mathrm{d}t} = I(S_1) - I(S_2) , $$
vì $I(S_1) = I$ và $I(S_2) = 0$. Đưa các số hạng của mỗi mặt về một vế:
$$ I(S_1) + \varepsilon_0\frac{\mathrm{d}\Phi_E(S_1)}{\mathrm{d}t} = I(S_2) + \varepsilon_0\frac{\mathrm{d}\Phi_E(S_2)}{\mathrm{d}t} . $$ {#eq:mxw-same-sum}
Chúng ta chỉ dùng hai định luật, định luật Gauss và sự bảo toàn điện tích, và cả hai đúng cho mọi miền và mọi điện tích. Vậy tổng của dòng điện và $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ là như nhau với mọi mặt có bờ $C$, dù dòng điện có không đổi hay không.
:::

## Định luật Ampère-Maxwell

Lưu số quanh $C$ chỉ có một giá trị, nên vế phải của định luật Ampère không được phụ thuộc vào mặt. Dòng điện tích thì phụ thuộc vào mặt, còn tổng của @eq:mxw-same-sum thì không. Vậy chính tổng này phải đứng ở vế phải.

::: definition def:mxw-displacement (Dòng điện dịch)
**Dòng điện dịch** qua một mặt $S$ là
$$ I_d = \varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} , \qquad \Phi_E = \int_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} . $$ {#eq:mxw-displacement}
Mật độ của nó là $\mathbf{J}_d = \varepsilon_0\,\partial\mathbf{E}/\partial t$, sao cho $I_d$ là thông lượng của $\mathbf{J}_d$ qua $S$. Đơn vị của nó là ampe: $\varepsilon_0$ tính bằng $\mathrm{C^2/(N\,m^2)}$ nhân với một thông lượng tính bằng $\mathrm{N\,m^2/C}$ trên giây cho C/s.
:::

::: law law:mxw-ampere-maxwell (Định luật Ampère-Maxwell) {evidence=xp:mxw-bartlett-corle lean="none: một định luật thực nghiệm; bằng chứng là từ trường giữa hai bản và các sóng của Chương 13"}
Với một vòng kín $C$ và một mặt $S$ bất kì có bờ $C$,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} , $$ {#eq:mxw-ampere-maxwell}
trong đó $I_\text{enc}$ là dòng điện tích và $\Phi_E$ là thông lượng điện qua $S$.
:::

Đây là **định luật Ampère-Maxwell**. Với các trường không đổi, số hạng mới bằng không, và định luật trở thành định luật Ampère, @eq:bsv-ampere. Maxwell thêm số hạng này vào năm 1861 và 1862, dựa trên một [mô hình cơ học]{.idx key="chân không!mô hình cơ học của"} coi chân không là một môi trường mà các phần của nó bị điện trường làm dịch chuyển. Tên gọi bắt nguồn từ đó. Ông giữ số hạng này trong bài báo năm 1865 của mình, sau khi đã bỏ mô hình đó [@maxwell1865]. Tên gọi cũng ở lại, nhưng bạn đừng để nó đánh lừa: dòng điện dịch không phải là một dòng điện tích. Nó là điện trường biến thiên, và định luật nói rằng điện trường như thế sinh ra từ trường, giống như dòng điện.

Giữa hai bản trong @fig:mxw-closed (b), với diện tích $A$ và điện trường $E = Q/(\varepsilon_0 A)$ của @eq:cap-plates, thông lượng là $\Phi_E = EA = Q/\varepsilon_0$. Vậy dòng điện dịch trong khe là $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = \mathrm{d}Q/\mathrm{d}t = I$, bằng dòng điện trong dây. Với $Q = CV$ cho một tụ điện có điện dung $C$ ở hiệu điện thế $V$, nó bằng
$$ I_d = C\frac{\mathrm{d}V}{\mathrm{d}t} . $$ {#eq:mxw-displacement-cv}
Dòng điện tích dừng lại ở bản, và dòng điện dịch nối tiếp nó qua khe. Tổng của hai dòng không đứt ở đâu cả.

## Từ dây vào khe

Dòng điện tích kết thúc ở đâu, và dòng điện dịch bắt đầu từ đâu? Ta có thể theo dõi sự chuyển tiếp từng bước bằng một họ các mặt. @fig:mxw-cup vẽ các mặt đó, tất cả trên cùng một vòng $C$ quanh dây. Mỗi mặt là một cái cốc bán kính $s$ thò vào khe. Nó có ba phần: một vành phẳng từ $C$ vào trong đến bán kính $s$, một ống bán kính $s$ cắt qua bản bên trái, và một đĩa bán kính $s$ giữa hai bản.

::: figure fig:mxw-cup {fig=e1-12-cup width=1 interactive=two-surfaces}
(a) Một cái cốc bán kính $s$ trên vòng $C$: một vành phẳng, một ống cắt qua bản bên trái, và một đĩa trong khe. Dòng điện tỏa ra trong bản từ dây (các mũi tên) và nạp đều cho bản. (b) Dòng điện tích qua cốc, $I(1 - s^2/R^2)$, và dòng điện dịch qua nó, $I s^2/R^2$, theo $s/R$. Tổng của chúng bằng $I$ với mọi cái cốc. Trên trang web, người đọc kéo để thay đổi bán kính $s$ của cốc.
:::

Dòng điện đi vào theo dây đến tâm của bản và tỏa ra để nạp đều cho bản. Bên trong bán kính $s$, bản có phần $s^2/R^2$ điện tích của nó, nên dòng điện chạy ra ngoài qua ống bán kính $s$ là $I(1 - s^2/R^2)$. Đĩa bán kính $s$ trong khe chứa phần $s^2/R^2$ của thông lượng, nên dòng điện dịch qua nó là $I s^2/R^2$. Với $s = 0$, cái cốc chính là dây, và nó chỉ mang dòng điện tích. Với $s = R$, nó chứa toàn bộ khe, và nó chỉ mang dòng điện dịch. Ở khoảng giữa, phần này giảm bao nhiêu thì phần kia tăng bấy nhiêu, và tổng vẫn bằng $I$.

::: check chk:mxw-displacement-sum
1. Một tụ điện \qty{10}{\mu F} được nạp với tốc độ $\mathrm{d}V/\mathrm{d}t = \qty{200}{V/s}$. Dòng điện dịch giữa hai bản của nó bằng bao nhiêu?
2. Trong @fig:mxw-cup, hai dòng điện qua cái cốc bán kính $s = R/2$ bằng bao nhiêu khi $I = \qty{4.0}{mA}$?
3. Vì sao dòng điện dịch qua vành phẳng của cốc bằng không?
:::

## Từ trường giữa hai bản

Nếu định luật mới đúng thì trong khe trống, nơi không có điện tích nào chuyển động, vẫn có từ trường. Từ trường đó lớn bao nhiêu? Lấy một [tụ điện có bản tròn]{.idx key="tụ điện!từ trường bên trong"} bán kính $R$, một khe hẹp, và một dòng điện $I$ nạp cho nó. Ở xa các mép, điện trường giữa hai bản là đều, $E = Q/(\varepsilon_0\pi R^2)$, và nó tăng theo thời gian. @fig:mxw-charging cho thấy điện trường và từ trường mà định luật mới tiên đoán.

::: figure fig:mxw-charging {fig=e1-12-charging width=1 interactive=charging-capacitor}
Một tụ điện có bản tròn bán kính $R$ trong khi một dòng điện $I$ nạp cho nó. (a) Nhìn từ bên cạnh: các đường sức của $\mathbf{E}$ giữa hai bản, và một đường tròn bán kính $r$ trong mặt phẳng giữa. (b) Nhìn dọc theo trục, trong mặt phẳng giữa: $\mathbf{E}$ hướng vào trong trang và tăng dần, và các đường sức của $\mathbf{B}$ là những đường tròn quanh trục, sát nhau hơn ở gần mép. Trên trang web, một thanh trượt đặt tốc độ nạp, và các đường tròn của $\mathbf{B}$ tăng theo nó.
:::

::: derivation der:mxw-field-between (Từ trường giữa hai bản)
Hai bản và dây đối xứng tròn quanh trục. Vậy từ trường $\mathbf{B}$ trong mặt phẳng giữa đi quanh trục, như ở gần một dây thẳng trong Chương 8, và độ lớn $B$ của nó chỉ phụ thuộc vào khoảng cách $r$ đến trục. Lấy $C$ là đường tròn bán kính $r$ trong mặt phẳng giữa, và $S$ là đĩa phẳng bên trong nó. Không có điện tích nào đi qua $S$, nên $I_\text{enc} = 0$. Lưu số bằng $B \cdot 2\pi r$.

Với $r < R$, đĩa chứa thông lượng $\Phi_E = E\pi r^2$, và @eq:mxw-ampere-maxwell cho
$$ B \cdot 2\pi r = \mu_0\varepsilon_0\pi r^2\frac{\mathrm{d}E}{\mathrm{d}t} , \qquad B = \frac{\mu_0\varepsilon_0 r}{2}\frac{\mathrm{d}E}{\mathrm{d}t} . $$
Với $\varepsilon_0\pi R^2\,\mathrm{d}E/\mathrm{d}t = \mathrm{d}Q/\mathrm{d}t = I$, kết quả là
$$ B = \frac{\mu_0 I r}{2\pi R^2} \quad (r < R) . $$ {#eq:mxw-b-inside}
Với $r > R$, đĩa chứa toàn bộ thông lượng, $\Phi_E = E\pi R^2 = Q/\varepsilon_0$, và các bước tương tự cho
$$ B = \frac{\mu_0 I}{2\pi r} \quad (r > R) . $$ {#eq:mxw-b-outside}
:::

@fig:mxw-b-profile vẽ kết quả. Bên trong khe, từ trường tăng tỉ lệ với $r$, từ không trên trục đến $\mu_0 I/(2\pi R)$ ở mép. Bên ngoài, nó giảm theo $1/r$. Bạn đã gặp dạng này ở Chương 8. Một dây dày bán kính $R$ cũng có từ trường như vậy, nếu dòng điện $I$ trong dây phân bố đều trên mặt cắt ngang. Bên ngoài các bản, @eq:mxw-b-outside là từ trường của chính dây dẫn. Hãy so sánh với dự đoán của bạn ở @fig:mxw-predict. Có từ trường ở $P_1$, và từ trường ở $P_2$ và ở $P_3$ bằng nhau. Ở $P_1$, nằm giữa trục và mép, từ trường bằng một nửa từ trường ở mép.

::: figure fig:mxw-b-profile {fig=e1-12-b-profile width=0.8}
Độ lớn của từ trường trong mặt phẳng giữa của khe, tính theo đơn vị $\mu_0 I/(2\pi R)$, theo khoảng cách $r$ đến trục tính theo đơn vị bán kính $R$ của các bản. Nó tăng tỉ lệ với $r$ bên trong khe, và giảm theo $R/r$ bên ngoài. Đường cong nét đứt là từ trường $\mu_0 I/(2\pi r)$ của dây ở cùng khoảng cách. Các chấm đánh dấu các điểm $P_1$ và $P_2$ của @fig:mxw-predict.
:::

Các bước trên giả thiết rằng điện trường giữa hai bản là đều và khe là hẹp. Ở gần các mép, điện trường phình ra ngoài (@fig:cap-fringe), và một phần thông lượng đi ra qua mặt bên. Với $r$ nằm sâu bên trong các bản và khe hẹp hơn nhiều so với $R$, sai số này nhỏ.

::: example ex:mxw-one-nanofarad (Một tụ điện 1 nF)
Hai bản tròn bán kính $R = \qty{10}{cm}$ cách nhau $d = \qty{0.28}{mm}$ trong không khí. Hiệu điện thế giữa chúng tăng với tốc độ $\mathrm{d}V/\mathrm{d}t = \qty{1.0e6}{V/s}$, tức là \qty{1}{V} mỗi micrô giây. Tìm dòng điện dịch và từ trường ở mép các bản.

*Ước lượng.* Điện dung vào khoảng \qty{1}{nF}, nên dòng điện vào khoảng $\qty{1e-9}{F} \times \qty{1e6}{V/s} = \qty{1e-3}{A}$. Từ trường cách một dòng điện một miliampe \qty{0.1}{m} là $2 \times 10^{-7} \times 10^{-3}/0{,}1$ tesla, vài nanôtesla.

*Lời giải.* Theo @eq:cap-plates, điện dung là $C = \varepsilon_0\pi R^2/d = \const[3]{epsilon_0} \times \qty{0.0314}{m^2}/\qty{2.8e-4}{m} = \qty{0.99}{nF}$. Theo @eq:mxw-displacement-cv, $I_d = C\,\mathrm{d}V/\mathrm{d}t = \qty{0.99e-9}{F} \times \qty{1.0e6}{V/s} = \qty{0.99}{mA}$. Theo @eq:mxw-b-outside tại $r = R$,
$$ B = \frac{\mu_0 I_d}{2\pi R} = \frac{\const[3]{mu_0} \times \qty{0.99e-3}{A}}{2\pi \times \qty{0.10}{m}} = \qty{2.0e-9}{T} . $$
*Kiểm tra đơn vị.* $\mathrm{N/A^2} \times \mathrm{A}/\mathrm{m} = \mathrm{N/(A\,m)} = \mathrm{T}$.

Từ trường của Trái Đất, khoảng \qty{50}{\mu T}, lớn hơn 25 000 lần. Từ trường ở mép không phụ thuộc vào khe: nó là từ trường của dòng điện trong dây ở cùng khoảng cách.
:::

Trong mạch điện thực, hiệu điện thế không tăng với tốc độ cố định. Hãy nạp tụ điện của @ex:mxw-one-nanofarad từ một pin \qty{10}{V} qua một điện trở \qty{10}{k\ohm}. Hằng số thời gian là $\tau = \qty{10}{k\ohm} \times \qty{0.99}{nF} = \qty{9.9}{\mu s}$, và hiệu điện thế bắt đầu tăng với tốc độ $\qty{10}{V}/\qty{9.9}{\mu s} = \qty{1.0e6}{V/s}$, đúng tốc độ của ví dụ. @fig:mxw-rc cho thấy dòng điện dịch trong khe bằng dòng điện trong dây ở mọi thời điểm. Cả hai giảm về không khi tụ điện đầy, và từ trường giữa hai bản giảm theo chúng.

::: figure fig:mxw-rc {fig=e1-12-rc width=1}
Tụ điện của @ex:mxw-one-nanofarad, được nạp từ một pin qua một điện trở. (a) Tiếp tuyến nét đứt ở lúc bắt đầu đạt tới hiệu điện thế của pin sau một hằng số thời gian $\tau$. (b) Hãy nhìn các chấm tròn: dòng điện dịch $C\,\mathrm{d}V/\mathrm{d}t$ trong khe nằm trên đường cong của dòng điện trong dây ở mọi thời điểm, và cả hai cùng giảm.
:::

Khó đo được một từ trường cỡ vài nanôtesla bên cạnh từ trường của Trái Đất, nên phép kiểm tra trực tiếp phải làm thật cẩn thận.

::: experiment xp:mxw-bartlett-corle (Từ trường bên trong một tụ điện đang nạp)
Năm 1985, [Bartlett]{.idx key="Bartlett, D. F."} và [Corle]{.idx key="Corle, T. R."} đo từ trường bên trong một tụ điện tròn, mỏng trong khi nó đang nạp. Họ thấy rằng từ trường tăng tỉ lệ với khoảng cách đến trục, như @eq:mxw-b-inside nói, và hệ số góc đo được phù hợp với tiên đoán trong phạm vi 5 phần trăm [@bartlett1985].
:::

Bằng chứng mạnh nhất cho dòng điện dịch đã có từ trước đó, tuy ít trực tiếp hơn: đó là các sóng của Chương 13, vốn chỉ tồn tại nhờ nó.

::: check chk:mxw-field-between
1. Một dòng điện \qty{0.50}{A} nạp một tụ điện có bản tròn bán kính \qty{5.0}{cm}. Tìm $B$ trong mặt phẳng giữa tại \qty{2.5}{cm} và tại \qty{10}{cm} tính từ trục.
2. Bạn tăng gấp đôi bán kính của các bản và giữ nguyên dòng điện. $B$ ở mép các bản thay đổi thế nào?
3. @eq:mxw-b-inside có phụ thuộc vào khe $d$ không? Vì sao?
:::

## Dòng điện dịch lớn đến đâu?

Vì sao trước Maxwell không ai nhận ra số hạng mới? Trong kim loại, dòng điện dịch có mặt bên cạnh dòng điện tích, nhưng nó rất nhỏ. Một kim loại có độ dẫn điện $\sigma$ mang mật độ dòng điện $J = \sigma E$ (định luật Ohm của Chương 6). Nếu điện trường biến thiên theo $E_0\cos\omega t$, mật độ dòng điện dịch là $\varepsilon_0\,\partial E/\partial t$, với biên độ $\varepsilon_0\omega E_0$. Tỉ số của hai biên độ là
$$ \frac{J_d}{J} = \frac{\varepsilon_0\omega}{\sigma} . $$ {#eq:mxw-ratio}

::: estimate est:mxw-copper (Dòng điện dịch trong một dây đồng)
Đồng có điện trở suất \qty{1.68e-8}{Ω m} [@griffiths2017, Table 7.1], nên $\sigma = \qty{5.95e7}{S/m}$. Ở tần số điện lưới $f = \qty{50}{Hz}$, $\omega = 2\pi f = \qty{314}{s^-1}$ và
$$ \frac{J_d}{J} = \frac{\const[3]{epsilon_0} \times \qty{314}{s^-1}}{\qty{5.95e7}{S/m}} = \qty{4.7e-17}{} . $$
Ở \qty{1}{GHz}, tần số của một điện thoại, tỉ số là $\qty{9.4e-10}{}$. Trong dây đồng, dòng điện dịch không bao giờ đáng kể.
:::

@fig:mxw-ratio cho thấy tỉ số này cho đồng, nước biển và thủy tinh theo tần số. Một vật liệu có hằng số điện môi $\kappa$ của Chương 5 có $\kappa\varepsilon_0$ thay cho $\varepsilon_0$ trong @eq:mxw-ratio, như @sec:mxw-matter cho thấy. Hai dòng điện bằng nhau tại $f = \sigma/(2\pi\kappa\varepsilon_0)$: gần \qty{1}{GHz} với nước biển, nhỏ hơn nhiều so với \qty{1}{Hz} với thủy tinh. Trong chân không và trong các chất cách điện tốt, chỉ có dòng điện dịch. Ampère làm việc với các dòng điện không đổi trong dây kim loại, nơi số hạng này bằng không hoặc quá nhỏ để thấy được. Số hạng này trở nên lớn ở nơi các trường biến thiên nhanh trên những khoảng cách lớn trong không gian trống, như trong ánh sáng và sóng vô tuyến.

::: figure fig:mxw-ratio {fig=e1-12-ratio width=0.8}
Tỉ số giữa dòng điện dịch và dòng điện tích, $\kappa\varepsilon_0\omega/\sigma$, theo tần số, trên thang logarit, cho đồng, nước biển ($\sigma$ gần \qty{5}{S/m}, $\kappa = 80$) và thủy tinh cửa sổ ($\sigma$ gần $\qty{1e-12}{S/m}$, $\kappa = 7$). Phía trên đường tỉ số 1, dòng điện dịch là dòng lớn hơn. Hằng số $\kappa$ của nước giảm ở trên vài gigahéc, nên đường của nước biển chỉ đúng ở dưới mức đó.
:::
