---
title: Lưu số
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/03-lsi-circulation.md
source_hash: "74e5eb90"
translator: agent
reviewed_by: ""
---

Hãy khuấy một cốc trà và nhìn các bọt trên mặt. Chúng quay hết vòng này đến vòng khác, và ở mỗi bước, dòng chảy đều đưa chúng đi tới. Nếu cộng dòng chảy dọc theo một vòng như vậy, bạn được một tổng khác không, trong khi với một gradient, tổng này bằng không. Giá trị của tổng cho bạn biết dòng chảy xoay mạnh đến đâu. Tổng này cũng dùng được cho từ trường quanh một dây dẫn, nơi không có bọt nào để nhìn.

## Tích phân quanh một vòng kín

Cho $C$ là một vòng kín, đi một vòng theo một chiều đã chọn, và cho $\mathbf{v}$ là một trường. Tích phân đường
$$ \Gamma = \oint_C \mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell} $$ {#eq:lsi-circulation}
là **lưu số của trường** quanh vòng kín. Với một dòng nước, $\Gamma$ là tốc độ trung bình dọc theo vòng nhân với độ dài của vòng, tính bằng $\mathrm{m^2/s}$. Dòng chảy đi quanh vòng cho lưu số lớn. Dòng chảy cắt ngang qua vòng, vào ở phía này và ra ở phía kia, cho lưu số nhỏ hoặc bằng không. Chiều đi cũng quan trọng: nếu đi theo chiều ngược lại, $\Gamma$ đổi dấu. Trong mặt phẳng, chúng ta quy ước đi ngược chiều kim đồng hồ, trừ khi nói khác.

Hãy so sánh điều này với các câu trả lời của bạn cho @fig:lsi-predict. Trường xoáy $-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ hướng dọc theo đường tròn đơn vị tại mỗi điểm, với độ dài 1. Vì vậy $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \mathrm{d}\ell$, và lưu số bằng độ dài của đường tròn, $2\pi$. Theo chiều kim đồng hồ, nó là $-2\pi$. Trường nguồn $x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$ vuông góc với đường tròn tại mọi điểm, nên lưu số của nó bằng 0. Học sinh kia đã sai. Đúng là hạt cườm trở về chỗ xuất phát, nhưng chỉ với một trường có thế thì công trên mọi vòng kín mới bằng không. Trường nguồn có thế, đó là $\tfrac12(x^2 + y^2)$, còn trường xoáy thì không.

## Một xoáy và một nguồn

Nước trong một cái xô quay như một vật rắn với vận tốc góc $\omega$ có vận tốc $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Trên một đường tròn bán kính $R$ quanh tâm, vận tốc hướng dọc theo đường tròn với tốc độ $\omega R$, và
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 . $$ {#eq:lsi-vortex}
Lưu số bằng $2\omega$ nhân với diện tích hình tròn bên trong. @fig:lsi-vortex-source so sánh dòng chảy này với nước chảy ra từ một nguồn tại tâm, $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. Với dòng chảy từ nguồn, lưu số quanh mọi đường tròn đều bằng không.

::: figure fig:lsi-vortex-source {fig=f3-07-vortex-source width=1}
Lưu số quanh một đường tròn bán kính $R$. (a) Nước quay như một vật rắn: vận tốc hướng dọc theo đường tròn tại mỗi điểm, với tốc độ $\omega R$, và lưu số là $2\pi\omega R^2$. (b) Nước chảy ra từ một nguồn: vận tốc vuông góc với đường tròn, và lưu số bằng 0.
:::

::: example ex:lsi-vortex (Trà vừa khuấy)
Trà trong một cái cốc bán kính \qty{4.0}{cm} quay như một vật rắn với $\omega = \qty{3.0}{rad/s}$ sau khi bạn khuấy nó. Tìm tốc độ tại thành cốc và lưu số quanh thành cốc.

*Ước lượng.* Trà quay khoảng nửa vòng mỗi giây, nên thành cốc, chu vi khoảng \qty{0.25}{m}, chuyển động với tốc độ khoảng \qty{0.1}{m/s}. Lưu số gần $\qty{0.1}{m/s} \times \qty{0.25}{m} = \qty{0.03}{m^2/s}$.

*Tốc độ.* Tại thành cốc, $v = \omega R = (\qty{3.0}{rad/s})(\qty{0.040}{m}) = \qty{0.12}{m/s}$.

*Lưu số.* Theo @eq:lsi-vortex,
$$ \Gamma = 2\pi\omega R^2 = 2\pi\,(\qty{3.0}{rad/s})(\qty{0.040}{m})^2 = \qty{0.0302}{m^2/s} . $$

*Kiểm tra.* Tốc độ nhân với độ dài của thành cốc là $(\qty{0.12}{m/s})(2\pi \times \qty{0.040}{m}) = \qty{0.0302}{m^2/s}$, bằng giá trị trên.
:::

Chia lưu số của chuyển động quay như vật rắn cho diện tích $\pi R^2$ bên trong vòng, bạn được $2\omega$, như nhau với mọi đường tròn. Bây giờ hãy thu nhỏ vòng quanh một điểm của một dòng chảy bất kì. Khi đó tỉ số này cho biết dòng chảy quay nhanh đến đâu tại điểm đó. Một bánh xe cánh gạt nhỏ đặt ở đó quay với tốc độ bằng nửa tỉ số này, tức là $\omega$ trong trường hợp cái xô. Rôta của Chương 6 chính là tỉ số này.

## Trường quanh một dây dẫn

Một dây dẫn thẳng dài có dòng điện $I$ tạo ra một từ trường đi quanh dây dẫn theo các đường tròn. Tại khoảng cách $s$ từ dây dẫn, độ lớn của nó là
$$ B = \frac{\mu_0 I}{2\pi s} , $$ {#eq:lsi-wire-b}
với $\mu_0 = \const{mu_0}$. Trường bằng $\mu_0 I/(2\pi)$ nhân với trường của @eq:lsi-wire-field. Quanh một đường tròn bán kính $s$, $\mathbf{B}$ hướng dọc theo đường tròn tại mỗi điểm, và lưu số là $B \times 2\pi s = \mu_0 I$. Bán kính triệt tiêu, vì trường giảm theo $1/s$ còn độ dài của đường tròn tăng theo $s$. Hình dạng của vòng kín cũng không quan trọng, như bạn đã thấy trong @ex:lsi-wire-test. Mọi vòng kín đi một lần quanh dây dẫn, theo chiều của trường, đều cho
$$ \oint_C \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \mu_0 I . $$ {#eq:lsi-ampere}
Với một vòng kín không bao quanh dây dẫn, tích phân bằng không. Đây là định luật Ampère cho một dây dẫn thẳng, minh họa trong @fig:lsi-wire-circulation. E1 cho thấy định luật này đúng với mọi dòng điện không đổi, với $I$ là dòng điện đi qua vòng kín.

::: figure fig:lsi-wire-circulation {fig=f3-07-wire-circulation width=1}
Từ trường quanh một dây dẫn thẳng dài có dòng điện \qty{10}{A}, hướng ra khỏi trang giấy. (a) Trường trên các đường tròn bán kính 2, 4 và \qty{6}{cm}, với các mũi tên có độ dài tăng theo $B$, và một vòng kín có hình dạng khác quanh dây dẫn (nét đứt). (b) $B$ theo khoảng cách $s$, giảm theo $1/s$, và lưu số $2\pi s B$ quanh một đường tròn, như nhau tại mỗi $s$: $\mu_0 I = \qty{1.257e-5}{T m}$.
:::

::: example ex:lsi-wire-field (Một dây dẫn và một la bàn)
Một dây dẫn dài có dòng điện \qty{10}{A}. Tìm từ trường ở cách dây dẫn \qty{5.0}{cm} và lưu số quanh đường tròn có bán kính đó. So sánh từ trường này với từ trường của Trái Đất, khoảng \qty{5e-5}{T}.

*Ước lượng.* $\mu_0 I$ vào khoảng $\qty{1.3e-5}{T m}$, và đường tròn dài khoảng \qty{0.3}{m}, nên $B$ vào khoảng $\qty{4e-5}{T}$.

*Trường.* Theo @eq:lsi-wire-b,
$$ B = \frac{\mu_0 I}{2\pi s} = \frac{\mu_0\,(\qty{10}{A})}{2\pi\,(\qty{0.050}{m})} = \qty{4.00e-5}{T} . $$

*Lưu số.* $\Gamma = B \times 2\pi s = (\qty{4.00e-5}{T})(2\pi)(\qty{0.050}{m}) = \qty{1.257e-5}{T m}$, đúng bằng $\mu_0 I$ như trong @eq:lsi-ampere.

*Kiểm tra.* Từ trường này gần bằng từ trường của Trái Đất, nên kim la bàn đặt cách dây dẫn \qty{5}{cm} quay một góc lớn khi có dòng điện. Ørsted đã thấy điều này vào năm 1820.
:::

::: check chk:lsi-circulation
1. Nước quay như một vật rắn với $\omega = \qty{0.50}{rad/s}$. Tìm lưu số quanh một đường tròn bán kính \qty{2.0}{m} quanh tâm.
2. Một dây dẫn dài có dòng điện \qty{4.0}{A}. Tìm $\oint \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell}$ quanh một hình vuông cạnh \qty{10}{cm} có dây dẫn đi qua tâm của nó, và quanh một hình vuông bên cạnh dây dẫn.
3. Một dòng chảy đều, $\mathbf{v} = v_0\,\hat{\mathbf{x}}$. Tìm lưu số của nó quanh một vòng kín bất kì.
:::
