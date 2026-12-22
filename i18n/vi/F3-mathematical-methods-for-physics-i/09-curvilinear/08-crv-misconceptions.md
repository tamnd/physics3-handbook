---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/08-crv-misconceptions.md
source_hash: "0f1d4026"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về các tọa độ tròn là phổ biến, cả ở những sinh viên biết dùng các công thức. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:crv-fixed-vectors (Các vectơ đơn vị của tọa độ cầu là không đổi)
Vectơ $\hat{\mathbf{r}}$ chỉ lên dọc theo trục tại Bắc Cực và dọc theo mặt phẳng xích đạo tại xích đạo (@fig:crv-unit-vectors). Khi một điểm di chuyển, $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ quay với tốc độ $\dot\varphi$ (@eq:crv-unit-rates). Một vận tốc $\dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}}$ được lấy đạo hàm với các vectơ đơn vị cố định sẽ mất các số hạng hướng tâm và Coriolis: ô tô của @ex:crv-car sẽ có \qty{1.5}{m/s^2} thay cho \qty{3.25}{m/s^2}. Nếu coi là cố định, $\hat{\mathbf{r}}$ cũng làm trường $E_0\hat{\mathbf{r}}$ không có divergence, trong khi nó có $2E_0/r$ (@sec:crv-divergence-curl).
:::

::: misconception mis:crv-plain-divergence (Divergence trong tọa độ cầu là $\partial_r F_r + \partial_\theta F_\theta + \partial_\varphi F_\varphi$)
Các đơn vị đã loại bỏ nó: $\partial F_\theta/\partial\theta$ có đơn vị của trường, không phải của trường trên mét. Các mặt của một hộp cong thay đổi kích thước từ bên này sang bên kia, và @eq:crv-div-sph của @sec:crv-divergence-curl mang các thừa số $r^2$ và $\sin\theta$ của sự thay đổi đó. Với trường $\hat{\mathbf{r}}/r^2$ tổng thông thường cho $-2/r^3$, một giếng ở khắp nơi, trong khi trường không có nguồn ở ngoài tâm và có cùng thông lượng $4\pi$ ra khỏi mọi mặt cầu bao quanh tâm (@eq:crv-div-radial).
:::

::: misconception mis:crv-two-phi (Góc $\varphi$ của tọa độ trụ và của tọa độ cầu là hai góc khác nhau)
Cả hai đều là góc quanh trục $z$ tính từ trục $x$, kinh độ trên Trái Đất, và $\hat{\boldsymbol{\varphi}}$ là cùng một vectơ trong cả hai hệ (@fig:crv-unit-vectors). Điều khác nhau là khoảng cách tới trục: $s$ trong tọa độ trụ bằng $r\sin\theta$ trong tọa độ cầu, nên hệ số tỉ lệ của $\varphi$ là $s$ trong hệ này và $r\sin\theta$ trong hệ kia, cùng một độ dài (@sec:crv-scale-factors).
:::

::: misconception mis:crv-level-field (Trường của Trái Đất nằm ngang)
Một kim la bàn nằm ngang vì nó chỉ có thể quay quanh một trục thẳng đứng, nên nó chỉ cho thấy hướng của $H$. Một kim từ khuynh cho thấy trường chúc xuống $31{,}93^\circ$ ở Hà Nội và $66{,}55^\circ$ ở London, nơi phần hướng xuống, \qty{45.08}{\mu T}, lớn hơn hai lần phần nằm ngang (@sec:crv-earth-field). Trường chỉ nằm ngang trên xích đạo từ khuynh (@fig:crv-dip-map), và trong bài thực hành phần hướng xuống tại chỗ 2 là \qty{24.17}{\mu T}, bằng 62 phần trăm của $H$ (@lab:crv-field-here).
:::

::: misconception mis:crv-inverse-r-everywhere (Toán tử Laplace của $1/r$ bằng không ở mọi nơi)
Nó bằng không tại mọi điểm trừ gốc (@ex:crv-inverse-r, @sec:crv-laplacian). Thế nhưng thông lượng của $\nabla(1/r)$ ra khỏi mọi mặt cầu bao quanh gốc là $-4\pi$, và một trường có divergence bằng không ở mọi nơi sẽ không có thông lượng ra khỏi mặt cầu nào. Toàn bộ nguồn nằm tại gốc, nơi $1/r$ không có đạo hàm. Đó là lí do $1/r$ là thế của một chất điểm hay một điện tích điểm, chứ không phải một trường hoàn toàn không có nguồn.
:::

::: misconception mis:crv-scale-units (Các hệ số tỉ lệ không có đơn vị)
Một hệ số tỉ lệ biến một bước của một tọa độ thành một độ dài, nên nó có đơn vị của độ dài chia cho đơn vị của tọa độ. Với một góc, đo bằng radian, nó là một độ dài: $h_\theta = r$ và $h_\varphi = r\sin\theta$. Trên Trái Đất một bước một độ về phía đông dài \qty{78.6}{km} ở $45^\circ$ B và \qty{111.2}{km} ở xích đạo (@ex:crv-earth-step, @sec:crv-scale-factors). Chỉ các hệ số của $r$, $s$ và $z$, vốn đã là độ dài, mới là những con số thuần túy.
:::
