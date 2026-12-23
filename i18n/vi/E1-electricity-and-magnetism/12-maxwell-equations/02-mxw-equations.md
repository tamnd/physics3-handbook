---
title: Bốn phương trình
source: content/E1-electricity-and-magnetism/12-maxwell-equations/02-mxw-equations.md
source_hash: "23daaf23"
translator: agent:m1ch12
reviewed_by: ""
---

Cọ xát một quả bóng bay, nó hút các mẩu giấy vụn. Bẻ đôi một nam châm, bạn có hai nam châm. Thả một nam châm vào ống đồng, nó rơi rất chậm. Đưa la bàn lại gần dây có dòng điện, kim la bàn quay. Đằng sau bốn thí nghiệm này là bốn định luật, và chúng mô tả mọi điện trường và từ trường của tập này. Chúng ta đã gặp ba định luật: định luật Gauss ở Chương 3, [định luật Gauss cho từ trường]{.idx key="định luật Gauss!cho từ trường"} ở Chương 8, và định luật Faraday ở Chương 10. Định luật thứ tư là định luật Ampère-Maxwell của @sec:mxw-displacement. Bốn định luật hợp lại thành **các phương trình Maxwell**. Trong mục này, chúng ta viết chúng cho các vòng và các mặt, rồi cho từng điểm, và sau đó điểm lại các thí nghiệm kiểm chứng chúng.

## Bốn định luật ở dạng tích phân

Hai định luật nói về một mặt kín $S$, và hai định luật nói về một vòng kín $C$. Gọi $Q_\text{enc}$ là điện tích bên trong $S$, $I_\text{enc}$ là dòng điện tích đi qua một mặt có bờ $C$, còn $\Phi_E$ và $\Phi_B$ là thông lượng điện trường và từ thông qua mặt đó. Pháp tuyến của một mặt kín hướng ra ngoài, và pháp tuyến của một mặt hở đi theo chiều đi quanh bờ của nó theo quy tắc bàn tay phải.

::: law law:mxw-maxwell (Các phương trình Maxwell ở dạng tích phân) {evidence=xp:mxw-weber-kohlrausch lean="none: các định luật thực nghiệm; bằng chứng cho từng phương trình được liệt kê ở cuối mục này"}
$$ \oint_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} = \frac{Q_\text{enc}}{\varepsilon_0} , $$ {#eq:mxw-int-gauss}
$$ \oint_S \mathbf{B}\cdot\mathrm{d}\mathbf{A} = 0 , $$ {#eq:mxw-int-no-monopole}
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} , $$ {#eq:mxw-int-faraday}
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} . $$ {#eq:mxw-int-ampere}
:::

@fig:mxw-four vẽ mỗi định luật thành một hình. Phát biểu bằng lời:

1. Thông lượng của $\mathbf{E}$ ra khỏi một mặt kín bằng điện tích bên trong, chia cho $\varepsilon_0$. Các đường sức của $\mathbf{E}$ bắt đầu trên điện tích dương và kết thúc trên điện tích âm.
2. Thông lượng của $\mathbf{B}$ ra khỏi một mặt kín luôn bằng không. Không có từ tích, và các đường sức của $\mathbf{B}$ không có đầu mút.
3. Lưu số của $\mathbf{E}$ quanh một vòng, tức suất điện động, bằng trừ tốc độ biến thiên của từ thông qua vòng. Một từ trường biến thiên tạo ra một điện trường đi vòng quanh nó.
4. Lưu số của $\mathbf{B}$ quanh một vòng bằng $\mu_0$ nhân dòng điện qua vòng, cộng $\mu_0\varepsilon_0$ nhân tốc độ biến thiên của thông lượng điện trường. Một dòng điện hoặc một điện trường biến thiên tạo ra một từ trường đi vòng quanh nó.

::: figure fig:mxw-four {fig=e1-12-four width=1 interactive=four-equations}
Bốn phương trình dưới dạng hình vẽ. (a) Định luật Gauss: các đường sức của $\mathbf{E}$ đi ra khỏi một mặt kín bao quanh một điện tích dương. (b) Không có từ tích: các đường sức của $\mathbf{B}$ của một thanh nam châm khép kín, và số đường đi vào một mặt kín bằng số đường đi ra. (c) Định luật Faraday: một từ trường tăng dần tạo ra một điện trường đi vòng quanh nó, theo chiều của dấu trừ. (d) Định luật Ampère-Maxwell: một dòng điện, hoặc một điện trường tăng dần, tạo ra một từ trường đi vòng quanh nó. Trên trang web, mỗi hình là một thẻ có phương trình của nó và thí nghiệm kiểm chứng nó.
:::

Trong hai định luật về mặt kín, chỉ những gì ở bên trong mới được tính. Trong @fig:mxw-gauss-surface (a), mỗi đường sức của $\mathbf{E}$ từ điện tích cắt mặt một lần, theo hướng ra ngoài. Trong (b), điện tích ở bên ngoài: mỗi đường đi vào mặt cũng đi ra khỏi nó, và thông lượng bằng không. Các đường sức của $\mathbf{B}$ không có đầu mút, nên mọi đường sức của $\mathbf{B}$ đều thuộc loại thứ hai, dù mặt ở đâu (@fig:mxw-no-monopole).

::: figure fig:mxw-gauss-surface {fig=e1-12-gauss-surface width=1}
Định luật Gauss trên một mặt kín $S$ có hình dạng bất kì, với các pháp tuyến hướng ra ngoài $\mathrm{d}\mathbf{A}$. (a) Điện tích ở bên trong: mọi đường sức của $\mathbf{E}$ đi ra qua $S$, và thông lượng bằng $Q/\varepsilon_0$. (b) Điện tích ở bên ngoài: mỗi đường cắt $S$ đi vào một lần và đi ra một lần, và thông lượng bằng không.
:::

::: figure fig:mxw-no-monopole {fig=e1-12-no-monopole width=1}
Không có từ tích. (a) Các đường sức của $\mathbf{B}$ quanh một dây dẫn là những đường tròn khép kín. Mỗi đường tròn đi vào mặt kín $S$ cũng đi ra khỏi nó, nên thông lượng ra khỏi $S$ bằng không. (b) Nếu có một từ tích, các đường sức của $\mathbf{B}$ sẽ từ nó đi ra ngoài qua mọi mặt kín bao quanh nó. Chưa ai tìm thấy từ tích nào.
:::

Hãy để ý dấu trong (c) và (d) của @fig:mxw-four: một dấu trừ và một dấu cộng. Một $\mathbf{B}$ tăng dần tạo ra một $\mathbf{E}$ đi vòng quanh nó theo chiều bàn tay trái, như định luật Lenz của Chương 10 nói. Một $\mathbf{E}$ tăng dần tạo ra một $\mathbf{B}$ đi vòng quanh nó theo chiều bàn tay phải, giống từ trường của một dòng điện cùng hướng. Chương 13 cho thấy chính sự khác dấu này làm cho các trường lan truyền thành sóng.

@fig:mxw-faraday-loop và @fig:mxw-ampere-loop vẽ trong không gian hai định luật về vòng kín. Pháp tuyến $\hat{\mathbf{n}}$ của mặt gắn với chiều đi quanh $C$ theo quy tắc bàn tay phải. Mọi mặt có bờ $C$ đều cho cùng một thông lượng của $\mathbf{B}$: một mặt phẳng và một cái túi trên $C$ bao kín một miền, và theo định luật thứ hai, thông lượng của $\mathbf{B}$ ra khỏi miền đó bằng không. Với định luật Ampère-Maxwell, ta cũng được tự do chọn mặt như vậy, vì @eq:mxw-same-sum đúng cho tổng của dòng điện và dòng điện dịch.

::: figure fig:mxw-faraday-loop {fig=e1-12-faraday-loop width=1}
Định luật Faraday trên một vòng $C$, nhìn từ hơi cao một chút. Một $\mathbf{B}$ đều hướng lên và tăng dần, và $\mathbf{E}$ đi quanh $C$ ngược chiều của quy tắc bàn tay phải: đó là dấu trừ. (a) Một mặt phẳng trên $C$, với pháp tuyến $\hat{\mathbf{n}}$ của nó. (b) Một cái túi trên cùng vòng $C$: cùng các đường sức của $\mathbf{B}$ cắt qua nó, nên thông lượng như nhau.
:::

::: figure fig:mxw-ampere-loop {fig=e1-12-ampere-loop width=1}
Định luật Ampère-Maxwell trên một vòng $C$ với một mặt phẳng. (a) Một dòng điện $I$ đi lên qua mặt, và $\mathbf{B}$ đi quanh $C$ theo quy tắc bàn tay phải. (b) Không có dòng điện, nhưng một $\mathbf{E}$ tăng dần hướng lên qua mặt, và $\mathbf{B}$ đi quanh $C$ theo cùng chiều: đó là dấu cộng của định luật.
:::

Bốn định luật không cho biết các trường làm gì với một điện tích. Để biết điều đó, ta cần lực Lorentz (@law:mag-lorentz). Một điện tích $q$ có vận tốc $\mathbf{v}$ chịu lực
$$ \mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B}) . $$ {#eq:mxw-lorentz}
Vậy điện tích và dòng điện sinh ra các trường theo bốn phương trình, còn các trường tác dụng lực lên điện tích theo lực Lorentz. Cùng với định luật 2 Newton của M1 cho chuyển động của các điện tích, năm phương trình này chứa toàn bộ lí thuyết cổ điển về điện và từ.

::: check chk:mxw-integral
1. Một mặt kín chứa một thanh nam châm và không có gì khác. Thông lượng của $\mathbf{B}$ ra khỏi nó bằng bao nhiêu?
2. Từ thông qua một vòng dây tăng với tốc độ \qty{0.20}{Wb/s}. Lưu số của $\mathbf{E}$ quanh vòng bằng bao nhiêu?
3. Định luật nào trong bốn định luật thay đổi nếu các điện tích trong miền chuyển động, và định luật nào không?
:::

## Từ vòng đến điểm {#sec:mxw-differential}

Mỗi định luật ở [dạng tích phân]{.idx key="các phương trình Maxwell!dạng tích phân"} nói về cả một mặt hoặc cả một vòng. Nhưng muốn mô tả sóng, ta cần một định luật cho biết điều gì xảy ra tại một điểm và ở thời điểm ngay sau đó. Để có định luật ấy, chúng ta thu nhỏ mặt hoặc vòng về một điểm. Với một mặt kín, Chương 3 đã làm việc này bằng divergence (@def:gau-divergence) và định lí divergence (@thm:gau-div-theorem). Với một vòng, chúng ta cần một loại đạo hàm thứ hai của một trường, là rôta, mà Chương 8 đã định nghĩa (@def:bsv-curl). Ở đây chúng ta nhắc lại nó.

::: remark rem:mxw-curl (Rôta)
Lấy một điểm $P$, một vectơ đơn vị $\hat{\mathbf{n}}$, và một vòng phẳng nhỏ quanh $P$ vuông góc với $\hat{\mathbf{n}}$, có diện tích $\Delta A$ và chiều theo quy tắc bàn tay phải. Rôta của một trường $\mathbf{F}$ là vectơ $\nabla\times\mathbf{F}$ có thành phần dọc theo $\hat{\mathbf{n}}$ bằng lưu số trên một đơn vị diện tích,
$$ (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}} = \lim_{\Delta A \to 0}\frac{1}{\Delta A}\oint \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} . $$ {#eq:mxw-curl}
Trong tọa độ Descartes,
$$ \nabla\times\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right) . $$ {#eq:mxw-curl-cartesian}
:::

Rôta đo mức độ một trường xoáy quanh một điểm: chính nó làm quay bánh xe cánh gạt ở Chương 8. @fig:mxw-curl (a) vẽ trường $\mathbf{F} = (-y, x, 0)$, đi vòng quanh gốc tọa độ. Một hình vuông nhỏ cạnh $h$ ở gốc có lưu số $4 \cdot h \cdot h/2 = 2h^2$, nên rôta có thành phần $z$ bằng 2, đúng như @eq:mxw-curl-cartesian cho: $\partial F_y/\partial x - \partial F_x/\partial y = 1 - (-1) = 2$. Một trường vẫn có thể có rôta khác không dù các mũi tên của nó không đi thành vòng tròn. Trong @fig:mxw-curl (b), trường là $(y, 0, 0)$: các mũi tên hướng theo $x$ phía trên trục và ngược $x$ phía dưới trục. Càng xa trục, chúng càng dài. Hãy đi quanh một hình vuông ở gốc theo chiều bàn tay phải. Cạnh trên và cạnh dưới đều đi ngược các mũi tên, nên lưu số là $-h^2$ và rôta là $-1$, hướng vào trong trang. Ở Chương 4, điện trường tĩnh có rôta bằng không (@eq:pot-curl). Ở nơi từ trường biến thiên, điều này không còn đúng nữa.

::: figure fig:mxw-curl {fig=e1-12-curl width=1}
Rôta là lưu số quanh một vòng nhỏ. (a) Trường $(-y, x)$ đi vòng quanh gốc, và một hình vuông nhỏ ở gốc có lưu số $2h^2$: rôta bằng 2. (b) Trường $(y, 0)$ hướng theo $x$ phía trên trục và ngược lại phía dưới, và các đường sức của nó thẳng. Quanh hình vuông, cả cạnh trên và cạnh dưới đều đi ngược các mũi tên, và rôta là $-1$, hướng vào trong trang. (c) Định lí Stokes: một mặt được cắt thành các hình vuông nhỏ. Các lưu số dọc theo mỗi cạnh trong triệt tiêu nhau, và chỉ còn lại bờ ngoài.
:::

@fig:mxw-curl (c) cho thấy cách đi từ các vòng nhỏ đến một vòng lớn. Cắt một mặt $S$ có bờ $C$ thành các hình vuông nhỏ, và đi quanh mỗi hình vuông theo cùng một chiều. Mỗi cạnh trong thuộc về hai hình vuông, và hai hình vuông này đi dọc theo nó theo hai chiều ngược nhau, nên các cạnh trong triệt tiêu nhau. Tổng các lưu số nhỏ là lưu số quanh $C$. Mỗi lưu số nhỏ bằng rôta nhân với diện tích nhỏ. Trong giới hạn các hình vuông nhỏ, tổng trở thành một tích phân, và chúng ta có định lí Stokes (@eq:bsv-stokes): với một mặt $S$ có bờ $C$, và một trường $\mathbf{F}$ có các đạo hàm liên tục trên $S$,
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} = \int_S (\nabla\times\mathbf{F})\cdot\mathrm{d}\mathbf{A} . $$ {#eq:mxw-stokes}
Math 3.0 cho chứng minh (math3:N2, Chương 15). Với hai định lí này, mỗi định luật tích phân trở thành một định luật tại mỗi điểm.

::: derivation der:mxw-differential (Các phương trình tại một điểm)
*Định luật Gauss.* Điện tích bên trong $S$ là $Q_\text{enc} = \int_V \rho\,\mathrm{d}V$, trong đó $\rho$ là điện tích trên một đơn vị thể tích và $V$ là miền bên trong $S$. Định lí divergence biến thông lượng thành $\int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V$. Hai tích phân bằng nhau với mọi miền, nên các hàm dưới dấu tích phân bằng nhau tại mọi điểm: $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$. Đây là @eq:gau-differential của Chương 3.

*Không có từ tích.* Theo cùng cách đó, $\int_V \nabla\cdot\mathbf{B}\,\mathrm{d}V = 0$ với mọi miền, nên $\nabla\cdot\mathbf{B} = 0$.

*Định luật Faraday.* [Định lí Stokes]{.idx key="định lí Stokes"} biến lưu số của $\mathbf{E}$ thành $\int_S (\nabla\times\mathbf{E})\cdot\mathrm{d}\mathbf{A}$. Với một mặt đứng yên, $\mathrm{d}\Phi_B/\mathrm{d}t = \int_S (\partial\mathbf{B}/\partial t)\cdot\mathrm{d}\mathbf{A}$. Hai tích phân mặt bằng nhau với mọi mặt, nên $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$.

*Định luật Ampère-Maxwell.* Dòng điện qua $S$ là $\int_S \mathbf{J}\cdot\mathrm{d}\mathbf{A}$, với mật độ dòng điện $\mathbf{J}$ của Chương 6. Định lí Stokes ở vế trái và cùng bước đó cho $\Phi_E$ cho
$$ \int_S (\nabla\times\mathbf{B})\cdot\mathrm{d}\mathbf{A} = \int_S \left(\mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}\right)\cdot\mathrm{d}\mathbf{A} $$
với mọi mặt, nên $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$.
:::

Gộp lại, đây chính là bốn phương trình mà người ta hay in trên áo phông:
$$ \nabla\cdot\mathbf{E} = \frac{\rho}{\varepsilon_0} , $$ {#eq:mxw-diff-gauss}
$$ \nabla\cdot\mathbf{B} = 0 , $$ {#eq:mxw-diff-no-monopole}
$$ \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} , $$ {#eq:mxw-diff-faraday}
$$ \nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$ {#eq:mxw-diff-ampere}
Nên dùng dạng nào? Hãy dùng dạng tích phân khi nhờ tính đối xứng, trường như nhau trên cả một mặt hoặc dọc theo cả một vòng, như ở Chương 3 và Chương 8. Hãy dùng [dạng vi phân]{.idx key="các phương trình Maxwell!dạng vi phân"} cho một trường thay đổi từ điểm này sang điểm khác. Chương 13 bắt đầu từ dạng này. Bảng dưới đây đặt hai dạng cạnh nhau.

| Định luật | Dạng tích phân | Dạng vi phân | Bằng lời |
| --- | --- | --- | --- |
| Gauss | $\oint_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} = Q_\text{enc}/\varepsilon_0$ | $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ | điện tích là nguồn của $\mathbf{E}$ |
| Không có từ tích | $\oint_S \mathbf{B}\cdot\mathrm{d}\mathbf{A} = 0$ | $\nabla\cdot\mathbf{B} = 0$ | các đường sức của $\mathbf{B}$ không có đầu mút |
| Faraday | $\oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\mathrm{d}\Phi_B/\mathrm{d}t$ | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ | một $\mathbf{B}$ biến thiên tạo ra một $\mathbf{E}$ đi vòng |
| Ampère-Maxwell | $\oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ | $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ | một dòng điện hoặc một $\mathbf{E}$ biến thiên tạo ra một $\mathbf{B}$ đi vòng |

::: example ex:mxw-check-field (Kiểm tra một trường bằng các phương trình)
Trong một miền không có điện tích và không có dòng điện, trường là $\mathbf{E} = E_0\cos(kz - \omega t)\,\hat{\mathbf{x}}$ và $\mathbf{B} = B_0\cos(kz - \omega t)\,\hat{\mathbf{y}}$, với các hằng số $E_0$, $B_0$, $k$ và $\omega$. Các hằng số phải thỏa mãn những điều kiện nào?

*Divergence.* $E_x$ chỉ phụ thuộc vào $z$ và $t$, nên $\partial E_x/\partial x = 0$ và $\nabla\cdot\mathbf{E} = 0$. Tương tự, $\nabla\cdot\mathbf{B} = 0$. Cả hai định luật Gauss đều đúng với $\rho = 0$, với mọi hằng số.

*Faraday.* Theo @eq:mxw-curl-cartesian, thành phần duy nhất của $\nabla\times\mathbf{E}$ là $\partial E_x/\partial z = -kE_0\sin(kz - \omega t)$, dọc theo $y$. Vế phải là $-\partial B_y/\partial t = -\omega B_0\sin(kz - \omega t)$, dọc theo $y$. Hai vế bằng nhau nếu $kE_0 = \omega B_0$.

*Ampère-Maxwell.* Thành phần duy nhất của $\nabla\times\mathbf{B}$ là $-\partial B_y/\partial z = kB_0\sin(kz - \omega t)$, dọc theo $x$. Với $\mathbf{J} = 0$, vế phải là $\mu_0\varepsilon_0\,\partial E_x/\partial t = \mu_0\varepsilon_0\omega E_0\sin(kz - \omega t)$. Hai vế bằng nhau nếu $kB_0 = \mu_0\varepsilon_0\omega E_0$.

*Kết quả.* Điều kiện thứ nhất cho $E_0/B_0 = \omega/k$, và điều kiện thứ hai cho $E_0/B_0 = k/(\mu_0\varepsilon_0\omega)$. Cho hai biểu thức bằng nhau: $(\omega/k)^2 = 1/(\mu_0\varepsilon_0)$. Hình dạng của trường di chuyển dọc theo $z$ với tốc độ $\omega/k = 1/\sqrt{\mu_0\varepsilon_0} = \const[3]{c}$, và $E_0 = cB_0$. Đây chỉ là một phép kiểm tra rằng các phương trình cho phép một hình dạng như vậy. Chương 13 xây dựng sóng đầy đủ từ đó, với năng lượng, động lượng và các nguồn của nó.
:::

::: check chk:mxw-differential
1. Tính rôta của $\mathbf{F} = (0, x^2, 0)$.
2. Trong một miền, từ trường là $\mathbf{B} = (\qty{0.30}{T/s})\,t\,\hat{\mathbf{z}}$. Ở đó $\nabla\times\mathbf{E}$ bằng bao nhiêu?
3. Một trường có thể có $\nabla\times\mathbf{B} = \mathbf{0}$ tại một điểm mà ở đó $\mathbf{J}$ khác không được không?
:::

## Bằng chứng cho mỗi phương trình

Vì sao bạn nên tin bốn dòng này? Mỗi phương trình tóm tắt nhiều thí nghiệm, và đã được kiểm chứng kĩ hơn nhiều so với những thí nghiệm đầu tiên gợi ra nó. @fig:mxw-evidence phác họa một phép kiểm tra cho mỗi phương trình, và danh sách dưới đây trình bày bằng chứng chi tiết hơn.

::: figure fig:mxw-evidence {fig=e1-12-evidence width=1}
Một phép kiểm tra cho mỗi phương trình. (a) Định luật Gauss: hai vỏ kim loại, vỏ này nằm trong vỏ kia. Vỏ ngoài được nối với một điện áp cao, và một máy dò trên vỏ trong không thấy trường nào. (b) Không có từ tích: bẻ đôi một thanh nam châm, ta được hai nam châm, mỗi nam châm có một cực bắc và một cực nam. (c) Định luật Faraday: một nam châm rơi chậm qua một ống đồng, vì nó tạo ra các dòng điện chạy vòng quanh ống. (d) Định luật Ampère-Maxwell: một cuộn dây nhỏ trong khe của một tụ điện đang nạp thu được từ trường ở đó.
:::

- Định luật Gauss suy ra từ định luật tỉ lệ nghịch với bình phương khoảng cách của Coulomb (@sec:gau-law). [Williams]{.idx key="Williams, E. R."}, [Faller]{.idx key="Faller, J. E."} và [Hill]{.idx key="Hill, H. A."} không thấy trường nào bên trong một vỏ mang điện, nên định luật đúng với độ chính xác tốt hơn một phần $10^{15}$ (@xp:gau-williams). [Thùng đá]{.idx key="thí nghiệm thùng đá"} của Faraday ở Chương 3 (@lab:gau-ice-pail) kiểm chứng định luật trên bàn.
- Không có từ tích. Cắt đôi nam châm nào cũng được hai nam châm, mỗi nam châm có hai cực. Các [cuộc tìm kiếm]{.idx key="đơn cực từ!tìm kiếm"} trong tia vũ trụ, trong đá cổ và ở các máy va chạm hạt chưa tìm thấy hạt nào có từ tích. Một máy dò đã thấy một sự kiện vào năm 1982 trông giống một hạt như thế [@cabrera1982], và chưa có máy dò nào thấy sự kiện thứ hai.
- Định luật Faraday. Mỗi máy phát điện và máy biến áp đều kiểm chứng nó. Trong bài thí nghiệm tại nhà của Chương 10, một nam châm rơi chậm qua một ống đồng. Từ thông biến thiên của nó sinh ra dòng điện trong ống, và các dòng điện này cản lại chuyển động của nó.
- Định luật Ampère-Maxwell. Số hạng dòng điện được kiểm chứng bằng từ trường của một cuộn dây và bằng lực giữa các cuộn dây của [cân dòng điện]{.idx} (@xp:bsv-current-balance). Số hạng dòng điện dịch được kiểm chứng bằng từ trường bên trong một tụ điện đang nạp (@xp:mxw-bartlett-corle) và bằng sự tồn tại của sóng điện từ, mà [Hertz]{.idx key="Hertz, Heinrich"} tạo ra năm 1888 (Chương 13). Theo các phương trình, các sóng này có tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, và các phép đo chỉ dùng điện tích và dòng điện cho thấy giá trị đó bằng tốc độ ánh sáng (@xp:mxw-weber-kohlrausch, @lab:mxw-speed-of-light).

::: remark rem:mxw-limits (Nơi các phương trình dừng lại)
Các phương trình đúng với mọi trường của tập này, từ một quả bóng bay đến một đường dây tải điện. Chúng đúng ở cùng dạng cho sóng vô tuyến và cho ánh sáng, và cùng với lực Lorentz, chúng đúng chính xác trong thuyết tương đối hẹp, tức R1 trong bản đồ của Physics 3.0. Chúng không còn đủ khi các lượng tử của trường trở nên đáng kể. Đó là khi ta xét từng photon riêng lẻ, ánh sáng của một nguyên tử, hay những trường mạnh đến mức tạo ra các cặp hạt. [Điện động lực học lượng tử]{.idx key="điện động lực học lượng tử"} có giới hạn là các phương trình Maxwell khi số photon lớn, và Q1 là bước đầu tiên theo hướng đó.
:::
