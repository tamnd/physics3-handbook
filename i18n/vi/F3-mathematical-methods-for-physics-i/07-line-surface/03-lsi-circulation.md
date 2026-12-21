---
title: Lưu số
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/03-lsi-circulation.md
source_hash: "4be7ebf9"
translator: agent
reviewed_by: ""
---

Tích phân đường quanh một vòng kín bằng không với một trường có thế. Với một dòng nước hay với một từ trường, nó thường khác không, và giá trị của nó cho bạn biết trường xoay quanh vòng kín như thế nào. Ở đây chúng ta đặt tên cho tích phân này và tính nó cho ba trường.

## Tích phân quanh một vòng kín

Cho $C$ là một vòng kín, đi một vòng theo một chiều đã chọn, và cho $\mathbf{v}$ là một trường. Tích phân đường
$$ \Gamma = \oint_C \mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell} $$ {#eq:lsi-circulation}
là **lưu số của trường** quanh vòng kín. Với một dòng nước, $\mathbf{v} \cdot \mathrm{d}\boldsymbol{\ell}$ là tốc độ của dòng dọc theo vòng nhân với độ dài của bước, nên $\Gamma$ là tốc độ trung bình dọc theo vòng nhân với độ dài của vòng. Đơn vị của nó với một dòng chảy là $\mathrm{m^2/s}$. Một dòng chảy đi quanh vòng cho một lưu số lớn. Một dòng chảy đi ngang qua vòng, vào ở một phía và ra ở phía kia, cho lưu số nhỏ hoặc bằng không. Chiều có ý nghĩa: đi vòng theo chiều kia thì $\Gamma$ đổi dấu. Trong một mặt phẳng, hãy lấy vòng ngược chiều kim đồng hồ, trừ khi chúng ta nói khác.

Bây giờ là câu trả lời cho phần Dự đoán của @fig:lsi-predict. Quanh đường tròn đơn vị, trường xoáy $-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$ hướng dọc theo đường tròn tại mỗi điểm, với độ dài 1, nên $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \mathrm{d}\ell$ và lưu số là độ dài của đường tròn, $2\pi$. Theo chiều kim đồng hồ, nó là $-2\pi$. Trường nguồn $x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$ vuông góc với đường tròn tại mỗi điểm, nên lưu số của nó bằng 0. Học sinh đó sai: công quanh một vòng kín bằng không chỉ với một trường có thế. Trường nguồn là gradient của $\tfrac12(x^2 + y^2)$, còn trường xoáy không phải là một gradient.

## Một xoáy và một nguồn

Nước trong một cái xô quay như một vật rắn với vận tốc góc $\omega$ có vận tốc $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Trên một đường tròn bán kính $R$ quanh tâm, vận tốc hướng dọc theo đường tròn với tốc độ $\omega R$, và
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 . $$ {#eq:lsi-vortex}
Lưu số bằng $2\omega$ nhân với diện tích của hình tròn bên trong đường tròn. Nước chảy ra từ một nguồn tại tâm, $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, cho không quanh mỗi đường tròn. @fig:lsi-vortex-source cho thấy hai dòng chảy.

::: figure fig:lsi-vortex-source {fig=f3-07-vortex-source width=1}
Lưu số quanh một đường tròn bán kính $R$. (a) Nước quay như một vật rắn: vận tốc hướng dọc theo đường tròn tại mỗi điểm, với tốc độ $\omega R$, và lưu số là $2\pi\omega R^2$. (b) Nước chảy ra từ một nguồn: vận tốc vuông góc với đường tròn, và lưu số bằng 0.
:::

::: example ex:lsi-vortex (Trà vừa khuấy)
Trà trong một cái cốc bán kính \qty{4.0}{cm} quay như một vật rắn với $\omega = \qty{3.0}{rad/s}$ sau khi bạn khuấy nó. Tìm tốc độ tại thành cốc và lưu số quanh thành cốc.

*Ước lượng.* Trà quay khoảng nửa vòng mỗi giây, nên thành cốc, chu vi khoảng \qty{0.25}{m}, chuyển động với tốc độ khoảng \qty{0.1}{m/s}. Lưu số gần $\qty{0.1}{m/s} \times \qty{0.25}{m} = \qty{0.03}{m^2/s}$.

*Tốc độ.* Tại thành cốc, $v = \omega R = (\qty{3.0}{rad/s})(\qty{0.040}{m}) = \qty{0.12}{m/s}$.

*Lưu số.* Theo @eq:lsi-vortex,
$$ \Gamma = 2\pi\omega R^2 = 2\pi\,(\qty{3.0}{rad/s})(\qty{0.040}{m})^2 = \qty{0.0302}{m^2/s} . $$

*Kiểm tra.* Tốc độ nhân với độ dài của thành cốc là $(\qty{0.12}{m/s})(2\pi \times \qty{0.040}{m}) = \qty{0.0302}{m^2/s}$, cùng giá trị.
:::

Chia lưu số của chuyển động quay như vật rắn cho diện tích $\pi R^2$ bên trong vòng, và bạn được $2\omega$, như nhau cho mỗi đường tròn. Với một vòng nhỏ, tỉ số này đo tốc độ quay của dòng chảy tại một điểm. Một bánh guồng nhỏ đặt trong dòng chảy quay với vận tốc góc $\omega$, bằng nửa tỉ số đó. Chương 6 xây dựng rôta của một trường trên tỉ số này.

## Trường quanh một dây dẫn

Một dây dẫn thẳng dài có dòng điện $I$ tạo ra một từ trường đi quanh dây dẫn theo các đường tròn. Tại khoảng cách $s$ từ dây dẫn, độ lớn của nó là
$$ B = \frac{\mu_0 I}{2\pi s} , $$ {#eq:lsi-wire-b}
với $\mu_0 = \const{mu_0}$. Trường bằng $\mu_0 I/(2\pi)$ nhân với trường của @eq:lsi-wire-field. Quanh một đường tròn bán kính $s$, $\mathbf{B}$ hướng dọc theo đường tròn tại mỗi điểm, và lưu số là $B \times 2\pi s = \mu_0 I$. Bán kính bị khử: trường giảm theo $1/s$, và độ dài của đường tròn tăng theo $s$. Theo @ex:lsi-wire-test, điều tương tự đúng với mọi vòng kín đi một lần quanh dây dẫn, dù hình dạng của nó thế nào, và một vòng kín không đi quanh dây dẫn cho không:
$$ \oint_C \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \mu_0 I . $$ {#eq:lsi-ampere}
Đây là định luật Ampère cho một dây dẫn thẳng, và @fig:lsi-wire-circulation cho thấy nó. E1 chỉ ra rằng nó đúng với mọi dòng điện không đổi, với $I$ là dòng điện đi qua vòng kín.

::: figure fig:lsi-wire-circulation {fig=f3-07-wire-circulation width=1}
Từ trường quanh một dây dẫn thẳng dài có dòng điện \qty{10}{A}, hướng ra khỏi trang giấy. (a) Trường trên các đường tròn bán kính 2, 4 và \qty{6}{cm}, với các mũi tên có độ dài tăng theo $B$, và một vòng kín có hình dạng khác quanh dây dẫn (nét đứt). (b) $B$ theo khoảng cách $s$, giảm theo $1/s$, và lưu số $2\pi s B$ quanh một đường tròn, như nhau tại mỗi $s$: $\mu_0 I = \qty{1.257e-5}{T m}$.
:::

::: example ex:lsi-wire-field (Một dây dẫn và một la bàn)
Một dây dẫn dài có dòng điện \qty{10}{A}. Tìm trường cách dây dẫn \qty{5.0}{cm}, lưu số quanh một đường tròn có bán kính đó, và so sánh trường với từ trường của Trái Đất, khoảng \qty{5e-5}{T}.

*Ước lượng.* $\mu_0 I$ vào khoảng $\qty{1.3e-5}{T m}$, và đường tròn dài khoảng \qty{0.3}{m}, nên $B$ vào khoảng $\qty{4e-5}{T}$.

*Trường.* Theo @eq:lsi-wire-b,
$$ B = \frac{\mu_0 I}{2\pi s} = \frac{\mu_0\,(\qty{10}{A})}{2\pi\,(\qty{0.050}{m})} = \qty{4.00e-5}{T} . $$

*Lưu số.* $\Gamma = B \times 2\pi s = (\qty{4.00e-5}{T})(2\pi)(\qty{0.050}{m}) = \qty{1.257e-5}{T m}$, bằng $\mu_0 I$, như @eq:lsi-ampere nói.

*Kiểm tra.* Trường gần bằng từ trường của Trái Đất, nên một la bàn cách dây dẫn \qty{5}{cm} quay một góc lớn khi có dòng điện. Ørsted đã thấy điều này vào năm 1820.
:::

::: check chk:lsi-circulation
1. Nước quay như một vật rắn với $\omega = \qty{0.50}{rad/s}$. Tìm lưu số quanh một đường tròn bán kính \qty{2.0}{m} quanh tâm.
2. Một dây dẫn dài có dòng điện \qty{4.0}{A}. Tìm $\oint \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell}$ quanh một hình vuông cạnh \qty{10}{cm} có dây dẫn đi qua tâm của nó, và quanh một hình vuông bên cạnh dây dẫn.
3. Một dòng chảy đều, $\mathbf{v} = v_0\,\hat{\mathbf{x}}$. Tìm lưu số của nó quanh một vòng kín bất kì.
:::
