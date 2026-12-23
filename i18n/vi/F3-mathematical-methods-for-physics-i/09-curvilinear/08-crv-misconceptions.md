---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/08-crv-misconceptions.md
source_hash: "01f6a24b"
translator: agent
reviewed_by: ""
---

Bạn có thể dùng thạo mọi công thức của chương này mà vẫn mắc một trong sáu quan niệm sai dưới đây. Mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:crv-fixed-vectors (Các vectơ đơn vị của tọa độ cầu là không đổi)
Vectơ $\hat{\mathbf{r}}$ chỉ lên dọc theo trục tại Bắc Cực và dọc theo mặt phẳng xích đạo tại xích đạo (@fig:crv-unit-vectors). Trong mặt phẳng, $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ quay với tốc độ $\dot\varphi$ khi điểm di chuyển (@eq:crv-unit-rates). Nếu lấy đạo hàm của vận tốc $\dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}}$ mà coi các vectơ đơn vị là cố định, bạn mất số hạng hướng tâm và một nửa số hạng Coriolis. Khi đó ô tô của @ex:crv-car chỉ còn \qty{1.5}{m/s^2} thay vì \qty{3.25}{m/s^2}. Coi $\hat{\mathbf{r}}$ là cố định cũng khiến trường $E_0\hat{\mathbf{r}}$ không có divergence, trong khi thật ra divergence của trường này là $2E_0/r$ (@sec:crv-divergence-curl).
:::

::: misconception mis:crv-plain-divergence (Divergence trong tọa độ cầu là $\partial_r F_r + \partial_\theta F_\theta + \partial_\varphi F_\varphi$)
Chỉ cần xét đơn vị là thấy sai. Divergence có đơn vị của trường chia cho mét, còn $\partial F_\theta/\partial\theta$ có đơn vị của chính trường. Các mặt của một hộp cong thay đổi kích thước từ bên này sang bên kia, và các thừa số $r^2$ và $\sin\theta$ trong @eq:crv-div-sph của @sec:crv-divergence-curl cho thấy sự thay đổi đó. Với trường $\hat{\mathbf{r}}/r^2$, tổng đơn giản kia cho $-2/r^3$, tức là ở đâu cũng có giếng. Thật ra ở ngoài tâm, trường này không có nguồn cũng không có giếng, và thông lượng ra khỏi mọi mặt cầu quanh tâm đều bằng $4\pi$ (@eq:crv-div-radial).
:::

::: misconception mis:crv-two-phi (Góc $\varphi$ của tọa độ trụ và của tọa độ cầu là hai góc khác nhau)
Cả hai đều là góc quanh trục $z$ tính từ trục $x$, kinh độ trên Trái Đất, và $\hat{\boldsymbol{\varphi}}$ là cùng một vectơ trong cả hai hệ (@fig:crv-unit-vectors). Chỉ có cách viết khoảng cách tới trục là khác: $s$ trong hệ này, $r\sin\theta$ trong hệ kia. Đó là hệ số tỉ lệ của $\varphi$, và nó là cùng một chiều dài trong cả hai hệ (@sec:crv-scale-factors).
:::

::: misconception mis:crv-level-field (Trường của Trái Đất nằm ngang)
Kim la bàn nằm ngang vì nó chỉ quay được quanh một trục thẳng đứng. Vì thế nó cho biết hướng của $H$ mà không nói gì về độ chúc xuống của trường. Kim từ khuynh chúc xuống $31{,}93^\circ$ ở Hà Nội và $66{,}55^\circ$ ở London, nơi phần hướng xuống, \qty{45.08}{\mu T}, lớn hơn hai lần phần nằm ngang (@sec:crv-earth-field). Trường chỉ nằm ngang trên xích đạo từ khuynh (@fig:crv-dip-map), và trong bài thực hành phần hướng xuống tại chỗ 2 là \qty{24.17}{\mu T}, bằng 62 phần trăm của $H$ (@lab:crv-field-here).
:::

::: misconception mis:crv-inverse-r-everywhere (Toán tử Laplace của $1/r$ bằng không ở mọi nơi)
Nó bằng không tại mọi điểm trừ gốc (@ex:crv-inverse-r, @sec:crv-laplacian). Thế nhưng thông lượng của $\nabla(1/r)$ ra khỏi mọi mặt cầu quanh gốc là $-4\pi$. Nếu divergence bằng không ở mọi nơi thì chẳng mặt cầu nào có thông lượng đi ra. Toàn bộ nguồn nằm tại gốc, nơi $1/r$ không có đạo hàm. Đó là lí do $1/r$ là thế của một chất điểm hay một điện tích điểm, chứ không phải một trường hoàn toàn không có nguồn.
:::

::: misconception mis:crv-scale-units (Các hệ số tỉ lệ không có đơn vị)
Hệ số tỉ lệ chuyển một bước của tọa độ thành một chiều dài, nên đơn vị của nó là đơn vị chiều dài chia cho đơn vị của tọa độ. Góc đo bằng radian là một số thuần túy, nên hệ số tỉ lệ của góc là một chiều dài: $h_\theta = r$ và $h_\varphi = r\sin\theta$. Trên Trái Đất một bước một độ về phía đông dài \qty{78.6}{km} ở $45^\circ$ B và \qty{111.2}{km} ở xích đạo (@ex:crv-earth-step, @sec:crv-scale-factors). Chỉ hệ số của $r$, $s$ và $z$, những tọa độ vốn đã là chiều dài, mới là số thuần túy.
:::
