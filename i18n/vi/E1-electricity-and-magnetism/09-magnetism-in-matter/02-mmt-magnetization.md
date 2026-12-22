---
title: Độ từ hóa và trường H
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/02-mmt-magnetization.md
source_hash: "351247ac"
translator: agent:e1ch03
reviewed_by: ""
---

Một mẩu sắt cỡ một viên đường có khoảng $10^{23}$ nguyên tử. Ta không thể theo dõi mômen của từng nguyên tử, và cũng không cần làm thế. Giống như Chương 5 làm với các lưỡng cực điện của một chất điện môi, ta mô tả vật chất bằng mômen trên một đơn vị thể tích của nó. Rồi ta tìm từ trường của tất cả các mômen này bằng một mẹo: thay chúng bằng các dòng điện.

## Độ từ hóa

::: definition def:mmt-magnetization (Độ từ hóa)
Lấy một thể tích nhỏ $\Delta V$ của vật chất quanh một điểm, nhỏ so với vật nhưng đủ lớn để chứa nhiều nguyên tử. **Độ từ hóa** tại điểm đó là mômen từ tổng trong $\Delta V$ chia cho $\Delta V$:
$$ \mathbf{M} = \frac{1}{\Delta V}\sum_{\Delta V}\mathbf{m}_i . $$ {#eq:mmt-magnetization}
Đơn vị của nó là $\mathrm{A\,m^2}$ trên $\mathrm{m^3}$, tức là $\mathrm{A/m}$.
:::

Nếu các mômen hướng ngẫu nhiên, tổng của chúng bằng không, và $\mathbf{M}$ cũng vậy. Nếu tất cả $n$ nguyên tử trong mỗi mét khối có cùng mômen $\mathbf{m}$ theo cùng một hướng, thì $\mathbf{M} = n\mathbf{m}$. Đây là độ từ hóa lớn nhất mà các nguyên tử có thể cho, [độ từ hóa bão hòa]{.idx}.

::: estimate est:mmt-iron-atom (Mômen của một nguyên tử sắt trong kim loại)
Khối lượng riêng của sắt là $\qty{7874}{kg/m^3}$ và khối lượng mol của nó là $\qty{55.85}{g/mol}$, nên với hằng số Avogadro có $n = \qty{8.49e28}{m^{-3}}$ nguyên tử trong mỗi mét khối. Độ từ hóa bão hòa đo được của sắt ở nhiệt độ phòng là $M = \qty{1.71e6}{A/m}$ [@kittel2005]. Nếu mỗi nguyên tử cho cùng một mômen, mômen đó là
$$ m = \frac{M}{n} = \qty{2.01e-23}{A.m^2} , $$
tức là $2{,}2\,\mu_\mathrm{B}$.
:::

Giá trị này chỉ bằng khoảng một nửa mômen $4\,\mu_\mathrm{B}$ của một nguyên tử sắt tự do (@fig:mmt-shells). Trong kim loại, các electron $3d$ được dùng chung giữa các nguyên tử lân cận, nên số electron không ghép cặp ít hơn. Bậc độ lớn thì đúng: nam châm có độ từ hóa như thể mỗi nguyên tử mang một mômen khoảng một magneton Bohr, và tất cả cùng hướng.

## Dòng điện liên kết

Một vật bị từ hóa tạo ra từ trường nào? Ta có thể cộng từ trường lưỡng cực của tất cả các nguyên tử của nó, nhưng có một cách đơn giản hơn. Mỗi nguyên tử là một vòng dòng điện nhỏ. Bên trong vật, các vòng cạnh nhau triệt tiêu nhau, và chỉ còn lại một dòng điện trên bề mặt.

::: derivation der:mmt-bound-current (Dòng điện liên kết của một vật bị từ hóa đều)
Cắt một tấm phẳng có độ từ hóa đều $\mathbf{M}$, hướng ra khỏi trang, thành các khối lập phương nhỏ cạnh $a$, như trên @fig:mmt-many-loops (a). Mỗi khối có mômen $Ma^3$. Thay nó bằng một vòng dòng điện vuông chạy quanh bốn mặt bên của nó: mômen của vòng bằng cường độ dòng điện nhân diện tích, $Ia^2$, nên cường độ dòng điện phải là
$$ I = Ma . $$
Ở chỗ hai khối tiếp xúc, các vòng của chúng mang cùng dòng điện $I$ theo hai chiều ngược nhau, và hai dòng triệt tiêu nhau. Chỉ ở mép của tấm mới còn lại một dòng điện, không có gì bên cạnh để triệt tiêu nó. Dọc theo mép có một dòng điện $I$ trên mỗi đoạn dài $a$, nên dòng điện trên một đơn vị chiều dài trên bề mặt là
$$ K_\mathrm{b} = \frac{I}{a} = M . $$ {#eq:mmt-bound-current}
Nó chạy quanh vật, vuông góc với $\mathbf{M}$, theo chiều cho bởi quy tắc bàn tay phải quanh $\mathbf{M}$. Kích thước $a$ của các khối không còn trong kết quả, đúng như ta mong đợi.
:::

::: figure fig:mmt-many-loops {fig=e1-09-many-loops width=1}
(a) Một tấm phẳng có độ từ hóa đều hướng ra khỏi trang, được cắt thành các ô vuông nhỏ, mỗi ô được thay bằng một vòng dòng điện. Ở chỗ hai vòng tiếp xúc, các dòng điện của chúng ngược chiều và triệt tiêu nhau. (b) Phần còn lại: một dòng điện trên mép của tấm, với dòng điện trên một đơn vị chiều dài $K_\mathrm{b} = M$.
:::

Dòng điện này là **dòng điện liên kết**. Nó không phải là dòng của các điện tích tự do: không có điện tích nào di chuyển dọc theo bề mặt từ chỗ này sang chỗ khác. Nó là tổng các chuyển động của các electron trong các nguyên tử của lớp bề mặt. Nhưng nó tạo ra từ trường như mọi dòng điện khác, và định luật Biot và Savart áp dụng được cho nó.

Với một thanh dài bị từ hóa dọc theo trục của nó, dòng điện liên kết chạy quanh mặt bên của thanh, như trên @fig:mmt-rod-current. Đó chính là dòng điện của một ống dây dài có $N/\ell$ vòng trên một đơn vị chiều dài và dòng điện $I$, nếu $(N/\ell)I = M$. @sec:bsv-ampere đã tìm được từ trường bên trong một ống dây dài, $\mu_0 (N/\ell) I$. Vậy từ trường bên trong một thanh dài bị từ hóa đều là
$$ B = \mu_0 M . $$ {#eq:mmt-rod-field}

::: figure fig:mmt-rod-current {fig=e1-09-rod-current width=1}
(a) Một thanh có độ từ hóa đều $\mathbf{M}$ dọc theo trục của nó. Dòng điện liên kết chạy quanh mặt bên của nó với dòng điện trên một đơn vị chiều dài $K_\mathrm{b} = M$. (b) Một ống dây cùng hình dạng có dòng điện trên một đơn vị chiều dài $(N/\ell)I$ bằng $M$. Hai vật tạo ra cùng một từ trường ở mọi nơi.
:::

Dòng điện liên kết cũng giải thích @fig:mmt-loop-bar. Một nam châm thẳng là một ống dây ngắn của dòng điện liên kết, nên từ trường của nó là từ trường của một ống dây ngắn. Bên trong nó, $\mathbf{B}$ hướng từ đầu nam đến đầu bắc.

::: example ex:mmt-ndfeb (Độ từ hóa của một nam châm neodymi)
Một nam châm đĩa [NdFeB]{.idx key="nam châm NdFeB"} có đường kính $d = \qty{10}{mm}$ và độ dày $h = \qty{5.0}{mm}$. Lấy mômen của nó là $m = \qty{0.40}{A.m^2}$, một giá trị điển hình với nam châm cỡ này, dọc theo trục của nó. Tìm $M$, dòng điện liên kết, và $\mu_0 M$.

*Ước lượng.* Thể tích khoảng $\qty{0.4}{cm^3}$, nên $M$ khoảng $0{,}4/(4 \times 10^{-7}) = 10^6$ tính bằng A/m.

*Lời giải.* Thể tích của đĩa là
$$ V = \frac{\pi d^2}{4}\,h = \qty{3.93e-7}{m^3} , $$
nên độ từ hóa là
$$ M = \frac{m}{V} = \qty{1.02e6}{A/m} . $$
Dòng điện liên kết trên một đơn vị chiều dài trên mặt bên là $K_\mathrm{b} = M$, và mặt bên cao $h$, nên dòng điện liên kết tổng quanh đĩa là
$$ K_\mathrm{b} h = Mh = \qty{5.1e3}{A} . $$
Cuối cùng,
$$ \mu_0 M = \qty{1.28}{T} . $$

*Kiểm tra.* Cảm ứng từ dư của các nam châm NdFeB tốt, tức giá trị $\mu_0 M$ mà chúng giữ được, khoảng $\qty{1.3}{T}$ [@coey2010]. Vậy mômen $\qty{0.40}{A.m^2}$ là hợp lí.
:::

Một dòng điện năm nghìn ampe, quanh một cái đĩa nhỏ hơn một đồng xu (@fig:mmt-disc-magnet). Một dây đồng mang dòng điện đó sẽ nóng chảy trong chốc lát. Dòng điện liên kết thì không tổn hao, vì nó không phải là một dòng điện tích chạy dọc theo bề mặt. Độ từ hóa của sắt ở trạng thái bão hòa, $\qty{1.71e6}{A/m}$, còn lớn hơn, và cho $\mu_0 M = \qty{2.15}{T}$.

::: figure fig:mmt-disc-magnet {fig=e1-09-disc-magnet width=1}
(a) Một nam châm đĩa đường kính $\qty{10}{mm}$ và dày $\qty{5}{mm}$, với $M = \qty{1.02e6}{A/m}$, và dòng điện liên kết của nó. (b) Một vòng dây với cùng dòng điện tổng, $\qty{5.1}{kA}$, tạo ra cùng một từ trường. Cả hai được vẽ cùng tỉ lệ.
:::

## Trường H

Trong một vật có độ từ hóa không đều, các vòng của các khối lân cận không triệt tiêu nhau hoàn toàn, và một dòng điện liên kết cũng chạy bên trong vật. Ta cần một quy tắc tính toàn bộ dòng điện liên kết cùng một lúc. @fig:mmt-ampere-m cho thấy cách làm.

::: derivation der:mmt-bound-loop (Dòng điện liên kết qua một vòng kín)
Vẽ một vòng kín $C$, và gọi $I_\mathrm{b}$ là dòng điện liên kết qua một mặt có biên là $C$. Trước hết lấy một vòng cắt qua bề mặt của một thanh bị từ hóa đều, như trên @fig:mmt-ampere-m, với một cạnh dài $\ell$ nằm trong thanh dọc theo $\mathbf{M}$ và một cạnh nằm ngoài. Dòng điện liên kết qua nó là $K_\mathrm{b}\ell = M\ell$. Tích phân đường của $\mathbf{M}$ quanh vòng cũng bằng $M\ell$: chỉ cạnh nằm trong thanh đóng góp, vì $\mathbf{M}$ bằng không ở bên ngoài và vuông góc với hai cạnh ngắn. Điều đó đúng với từng đoạn nhỏ của mọi vòng trong mọi vật, nên tổng quát
$$ I_\mathrm{b} = \oint_C \mathbf{M}\cdot\mathrm{d}\boldsymbol{\ell} . $$ {#eq:mmt-bound-loop}
:::

::: figure fig:mmt-ampere-m {fig=e1-09-ampere-m}
Một mặt cắt qua phía bên phải của một thanh bị từ hóa. Dòng điện liên kết chạy vào trong trang dọc theo bề mặt. Một hình chữ nhật có một cạnh dài $\ell$ nằm trong thanh và một cạnh nằm ngoài bao quanh dòng điện liên kết $M\ell$, và tích phân đường của $\mathbf{M}$ quanh nó cũng bằng $M\ell$.
:::

Định luật Ampère, @eq:bsv-ampere, đúng với mọi dòng điện, tự do và liên kết:
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0\left(I_\mathrm{free} + I_\mathrm{b}\right) . $$
Ta điều khiển được dòng điện tự do trong các dây dẫn, nhưng không điều khiển được dòng điện liên kết, vì nó phụ thuộc vào vật chất và vào từ trường. Vậy ta đưa dòng điện liên kết sang vế trái nhờ @eq:mmt-bound-loop:
$$ \oint_C \left(\frac{\mathbf{B}}{\mu_0} - \mathbf{M}\right)\cdot\mathrm{d}\boldsymbol{\ell} = I_\mathrm{free} . $$

::: definition def:mmt-h-field (Trường H)
**Cường độ từ trường** là
$$ \mathbf{H} = \frac{\mathbf{B}}{\mu_0} - \mathbf{M} . $$ {#eq:mmt-h-field}
Đơn vị của nó là $\mathrm{A/m}$, giống đơn vị của $\mathbf{M}$. Định luật Ampère cho $\mathbf{H}$ là
$$ \oint_C \mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = I_\mathrm{free} . $$ {#eq:mmt-ampere-h}
:::

Trong chân không $\mathbf{M}$ bằng không và $\mathbf{H} = \mathbf{B}/\mu_0$. Bên trong vật chất hai trường khác nhau. @fig:mmt-bhm cho thấy ba trường của một nam châm thẳng ngắn, không có chút dòng điện tự do nào. Các đường sức của $\mathbf{B}$ khép kín. Các đường sức của $\mathbf{H}$ bắt đầu trên mặt bắc và kết thúc trên mặt nam, và bên trong nam châm $\mathbf{H}$ hướng xuống, ngược với $\mathbf{M}$. Tại tâm của nam châm này, có chiều dài bằng đường kính, $B = 0{,}71\,\mu_0 M$ và $H = -0{,}29\,M$. Một nam châm không có dòng điện tự do không có $\mathbf{H} = 0$ bên trong. @eq:mmt-ampere-h chỉ xác định tích phân đường của $\mathbf{H}$, không xác định chính $\mathbf{H}$. Chỉ khi tính đối xứng cho biết hướng của $\mathbf{H}$, như trong một ống dây dài hay một vòng xuyến, định luật Ampère mới cho $\mathbf{H}$, giống như định luật Gauss cho $\mathbf{E}$ trong Chương 3.

::: figure fig:mmt-bhm {fig=e1-09-bhm width=1}
Ba trường của một nam châm thẳng ngắn, đầu bắc hướng lên, tính từ dòng điện liên kết trên mặt bên của nó. (a) $\mathbf{B}$: các đường khép kín đi lên bên trong nam châm. (b) $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$: các đường giống thế ở bên ngoài, nhưng bên trong chúng hướng xuống, từ mặt bắc đến mặt nam. (c) $\mathbf{M}$: đều bên trong, bằng không bên ngoài.
:::

## Độ cảm từ và độ từ thẩm

Trong hầu hết vật chất, độ từ hóa do từ trường gây ra và tỉ lệ với nó, chừng nào từ trường không quá mạnh.

::: definition def:mmt-susceptibility (Độ cảm từ và độ từ thẩm tỉ đối)
Trong một [vật liệu tuyến tính]{.idx}, độ từ hóa tỉ lệ với $\mathbf{H}$:
$$ \mathbf{M} = \chi_m\mathbf{H} . $$ {#eq:mmt-susceptibility}
Số $\chi_m$ là **độ cảm từ** của vật liệu. Khi đó $\mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M}) = \mu_0(1 + \chi_m)\mathbf{H}$, và số
$$ \mu_r = 1 + \chi_m $$ {#eq:mmt-permeability}
là **độ từ thẩm tỉ đối**, sao cho $\mathbf{B} = \mu_0\mu_r\mathbf{H}$.
:::

Ta viết $\mathbf{M}$ theo $\mathbf{H}$ mà không theo $\mathbf{B}$ vì $\mathbf{H}$ là trường mà ta đặt bằng dòng điện tự do. Với hầu hết vật liệu $|\chi_m|$ nhỏ hơn $10^{-3}$, và $\mu_r$ chỉ khác 1 từ chữ số thập phân thứ tư trở đi. Với sắt $\mu_r$ cỡ hàng nghìn, nhưng nó không phải là một hằng số: nó phụ thuộc vào $H$ và vào những gì miếng sắt đã trải qua trước đó. Mục về sắt từ xét trường hợp này. Ở đây ta dùng một giá trị điển hình.

::: example ex:mmt-iron-rod (Một thanh sắt trong một ống dây)
Một ống dây có $N = 500$ vòng trên chiều dài $\ell = \qty{0.25}{m}$ và mang dòng điện $I = \qty{0.40}{A}$. Một thanh [sắt non]{.idx} với $\mu_r = 1000$ lấp đầy nó. Tìm $H$, $B$ và $M$ bên trong thanh, xa các đầu của nó, và so sánh $B$ với từ trường khi không có thanh.

*Ước lượng.* Khi không có thanh, từ trường là $\mu_0 (N/\ell) I$, khoảng $10^{-6} \times 2000 \times 0{,}4 \approx 10^{-3}$ tính bằng tesla. Sắt nhân nó lên khoảng một nghìn lần, thành khoảng $\qty{1}{T}$.

*Lời giải.* Lấy một hình chữ nhật có một cạnh dài $s$ nằm trong thanh, dọc theo trục, và cạnh kia nằm ngoài ống dây, như khi tìm từ trường của một ống dây trong @sec:bsv-ampere. Do đối xứng, $\mathbf{H}$ dọc theo trục ở bên trong và gần bằng không ở bên ngoài, nên @eq:mmt-ampere-h cho $Hs = (N/\ell)\,s\,I$:
$$ H = \frac{NI}{\ell} = \qty{800}{A/m} . $$
Thanh không làm thay đổi $H$, vì $H$ chỉ phụ thuộc vào dòng điện tự do. Khi đó
$$ B = \mu_0\mu_r H = \qty{1.01}{T} , \qquad M = (\mu_r - 1)H = \qty{7.99e5}{A/m} . $$
Khi không có thanh, $B = \mu_0 H = \qty{1.01e-3}{T}$.

*Kiểm tra.* Dòng điện liên kết trên một đơn vị chiều dài trên thanh là $K_\mathrm{b} = M = \qty{7.99e5}{A/m}$, gấp 999 lần dòng điện tự do trên một đơn vị chiều dài $(N/\ell)I = \qty{800}{A/m}$. Dòng điện tổng trên một đơn vị chiều dài gấp 1000 lần dòng tự do, và $B$ cũng vậy. $M$ khoảng một nửa độ từ hóa bão hòa của sắt, nên giá trị $\mu_r = 1000$ vẫn hợp lí.
:::

@fig:mmt-rod-solenoid cho thấy kết quả. Gần như toàn bộ từ trường là do sắt tạo ra: một dòng điện tự do nhỏ làm các mômen nguyên tử cùng hướng, và dòng điện liên kết của chúng tạo ra một từ trường lớn hơn một nghìn lần. Đó là lí do lõi của [nam châm điện]{.idx key="nam châm điện!lõi sắt của"}, máy biến áp và động cơ được làm bằng sắt.

::: figure fig:mmt-rod-solenoid {fig=e1-09-rod-solenoid width=1}
Một ống dây dài có một thanh sắt, cắt dọc theo trục. Dòng điện tự do trong dây (các dấu của cuộn dây) và dòng điện liên kết trên bề mặt thanh (các dấu nhỏ hơn) chạy quanh theo cùng một chiều. Bên trong thanh, $\mathbf{H}$, $\mathbf{M}$ và $\mathbf{B}$ hướng dọc theo trục. Các mũi tên không theo tỉ lệ: trong @ex:mmt-iron-rod, $M$ gấp 999 lần $H$.
:::

::: check chk:mmt-magnetization
1. Một khối lập phương sắt cạnh $\qty{1.0}{cm}$ bị từ hóa đến $M = \qty{1.0e6}{A/m}$. Mômen của nó là bao nhiêu? Dòng điện liên kết nào chạy quanh nó?
2. Vì sao các dòng điện liên kết bên trong một vật bị từ hóa đều triệt tiêu nhau, nhưng trên bề mặt thì không?
3. Một thanh dài có $M = \qty{5.0e5}{A/m}$ dọc theo trục và không có dòng điện tự do. $B$ và $H$ bên trong nó, xa các đầu, bằng bao nhiêu?
4. Một vật liệu có $\chi_m = -1{,}0 \times 10^{-5}$. $\mathbf{M}$ cùng hướng với $\mathbf{H}$ hay ngược hướng? $\mu_r$ bằng bao nhiêu?
:::
