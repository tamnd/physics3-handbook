---
title: Nguồn điểm
source: content/F4-mathematical-methods-for-physics-ii/04-delta/03-dlt-point-sources.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mật độ của điện tích điểm là bao nhiêu? Định luật Coulomb coi electron là một điểm, nhưng các phương trình của trường lại viết bằng mật độ điện tích $\rho$ tính theo \unit{C/m^3}. Điểm không có thể tích, nên mật độ phải vô hạn tại điểm đó và bằng không ở nơi khác, với tích phân bằng $q$. Đó là hàm delta trong ba chiều, và mục này viết các điểm, dây và mặt mang điện tích hay khối lượng bằng hàm delta.

## Điểm như giới hạn của các quả cầu nhỏ

Trải đều điện tích $q$ trong quả cầu bán kính $a$ có tâm tại $\mathbf{r}_0$. Mật độ là $3q/4\pi a^3$ bên trong và bằng không bên ngoài, còn tích phân bằng $q$ với mọi $a$. Khi $a$ co lại, mật độ tăng như $1/a^3$ và quả cầu co về tâm (@fig:dlt-balls). Các quả cầu này là những xung hẹp có diện tích cố định trong ba chiều, và giới hạn của chúng là
$$ \rho(\mathbf{r}) = q\,\delta^3(\mathbf{r} - \mathbf{r}_0) . $$ {#eq:dlt-point-charge}
Chất điểm khối lượng $m$ có mật độ khối lượng $m\,\delta^3(\mathbf{r} - \mathbf{r}_0)$ theo cùng cách. Cách viết nguồn không có kích thước thành mật độ chứa hàm delta là **mật độ của nguồn điểm**. Nhờ nó, cùng một phương trình viết bằng mật độ đúng cho cả điểm, dây, mặt và nguồn trải rộng.

::: figure fig:dlt-balls {fig=f4-04-balls width=1}
Điện tích điểm như giới hạn của các quả cầu nhỏ. (a) Mật độ của điện tích $q$ trải trong quả cầu bán kính $a$, theo đơn vị $q/a_0^3$, theo $r/a_0$, với $a = a_0$, $a_0/1{,}5$ và $a_0/2$. Độ cao $3/4\pi = 0{,}239$ tăng lên $0{,}806$ rồi $1{,}910$. (b) Điện tích bên trong bán kính $r$, theo đơn vị $q$. Mỗi đường đạt $1$ tại $a$ của riêng nó, và giới hạn là hàm bậc thang $\Theta(r)$.
:::

Mật độ của dây hay mặt có ít hàm delta hơn. Sợi dây dọc trục $z$ mang điện tích $\lambda$ trên mỗi mét có
$$ \rho = \lambda\,\delta(x)\,\delta(y) , $$ {#eq:dlt-line-charge}
tính bằng \unit{C/m} nhân \unit{m^{-2}}, tức \unit{C/m^3}. Mặt phẳng $z = 0$ mang điện tích $\sigma$ trên mỗi mét vuông có $\rho = \sigma\,\delta(z)$. Số hàm delta bằng số phương mà theo đó nguồn không có kích thước. Lấy tích phân $\rho$ trên hộp mà sợi dây xuyên qua cho $\lambda$ nhân chiều dài đoạn dây trong hộp, đúng như mong đợi.

::: example ex:dlt-ring (Mật độ của vòng tích điện)
Vòng mảnh bán kính $R = \qty{5.0}{cm}$ nằm trong mặt phẳng $z = 0$, có tâm trên trục $z$, mang điện tích $Q = \qty{1.0}{nC}$ phân bố đều. Viết mật độ của vòng bằng hàm delta, kiểm tra rằng nó chứa điện tích $Q$, và tìm điện thế trên trục tại $z = 0$ và tại $z = \qty{12}{cm}$.

*Ước lượng.* Vòng dài $2\pi R \approx \qty{0.31}{m}$, nên mỗi mét mang khoảng \qty{3}{nC}. Mọi điểm của vòng cách đều một điểm trên trục. Điện thế ở đó là điện thế của điện tích điểm $Q$ ở khoảng cách ấy, tại tâm gần $9 \times 10^9 \times 10^{-9}/0{,}05 = \qty{180}{V}$.

*Lời giải.* Trong tọa độ trụ $(s, \varphi, z)$, vòng không có kích thước theo $s$ và theo $z$. Do đó mật độ của vòng là $C\,\delta(s - R)\,\delta(z)$ với hằng số $C$. Tích phân trên toàn không gian, với $\mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$, bằng $C \times R \times 2\pi$. Cho nó bằng $Q$ ta được
$$ \rho = \frac{Q}{2\pi R}\,\delta(s - R)\,\delta(z) , $$
với điện tích trên đơn vị dài $\lambda = Q/2\pi R = \qty{3.183}{nC/m}$. Điện thế tại $\mathbf{r}$ là $\int\rho(\mathbf{r}')/(4\pi\varepsilon_0|\mathbf{r} - \mathbf{r}'|)\,\mathrm{d}V'$. Các hàm delta đặt $s' = R$ và $z' = 0$. Trên trục, $|\mathbf{r} - \mathbf{r}'| = \sqrt{R^2 + z^2}$ với mọi $\varphi'$, và tích phân theo $\varphi'$ cho $2\pi$:
$$ V(z) = \frac{Q}{4\pi\varepsilon_0\sqrt{R^2 + z^2}} . $$
Tại $z = 0$ điện thế là \qty{179.75}{V}, còn tại $z = \qty{12}{cm}$, nơi $\sqrt{R^2 + z^2} = \qty{13}{cm}$, điện thế là \qty{69.14}{V}.

*Kiểm tra.* Ở xa vòng, $\sqrt{R^2 + z^2} \to |z|$, và điện thế là của điện tích điểm $Q$. Mật độ có đơn vị \unit{C} chia \unit{m} của $R$ và nhân \unit{m^{-2}} của hai hàm delta, tức \unit{C/m^3}, đúng như một mật độ phải có.
:::

## Toán tử Laplace của $1/r$

F3, Chương 9 đã thấy $\nabla^2(1/r) = 0$ ở mọi nơi trừ gốc tọa độ, nơi $1/r$ không xác định. Gốc tọa độ là lỗ hổng của công thức, hay có gì đó nằm ở đó? Định lí divergence trả lời. Gradient của $1/r$ là $-\hat{\mathbf{r}}/r^2$. Thông lượng của nó ra khỏi mặt cầu bán kính $R$ là $-1/R^2$ nhân diện tích $4\pi R^2$, tức $-4\pi$ với mọi $R$ (@fig:dlt-flux). Theo định lí divergence (F3, Chương 8), tích phân thể tích của $\nabla^2(1/r) = \nabla\cdot\nabla(1/r)$ trên quả cầu cũng bằng $-4\pi$. Toán tử Laplace bằng không ở xa gốc và có tích phân $-4\pi$ trên mọi miền bao quanh gốc. Đó là hàm delta với trọng số $-4\pi$:
$$ \nabla^2\frac{1}{r} = -4\pi\,\delta^3(\mathbf{r}) . $$ {#eq:dlt-laplacian}

::: figure fig:dlt-flux {fig=f4-04-flux width=1}
Thông lượng qua mặt cầu bao quanh $1/r$. (a) Trường $-\hat{\mathbf{r}}/r^2$, gradient của $1/r$, trong mặt phẳng qua gốc, với các đường tròn bán kính $1$ và $2$ (nét đứt). Mũi tên trên đường tròn lớn ngắn hơn bốn lần, còn mặt cầu của nó có diện tích lớn gấp bốn. (b) Thông lượng $-4\pi R^2/R^2$ qua mặt cầu bán kính $R$ theo $R$: hằng số $-4\pi = -12{,}566$.
:::

Các xung hẹp cho cùng kết luận mà không cần định lí. Làm tròn điểm ở gốc, $1/r \to 1/\sqrt{r^2 + \varepsilon^2}$, như với điện tích trải trên một đám mây nhỏ. Tính trực tiếp cho
$$ \nabla^2\frac{1}{\sqrt{r^2 + \varepsilon^2}} = -\frac{3\varepsilon^2}{(r^2 + \varepsilon^2)^{5/2}} , $$
tức một bướu trơn bề rộng $\varepsilon$ có tích phân thể tích $-\int_0^\infty 4\pi r^2\,3\varepsilon^2(r^2 + \varepsilon^2)^{-5/2}\,\mathrm{d}r$ bằng $-4\pi$ với mọi $\varepsilon$ (@fig:dlt-cloud). Khi $\varepsilon$ co lại, bướu hẹp dần mà tích phân không đổi, và đó lại là hàm delta.

::: figure fig:dlt-cloud {fig=f4-04-cloud width=0.8}
Các lớp vỏ của bướu với $\varepsilon = 1$, $0{,}5$ và $0{,}25$, theo $r$. Mỗi đường là toán tử Laplace của hàm đã làm tròn $1/\sqrt{r^2 + \varepsilon^2}$ nhân $-4\pi r^2$, để diện tích dưới nó bằng tích phân thể tích chia $4\pi$. Diện tích ấy bằng $1$ với mọi đường, và phần $2^{-3/2} = 0{,}354$ của nó nằm trong $r = \varepsilon$.
:::

Với @eq:dlt-laplacian, điện thế của điện tích điểm thỏa phương trình Poisson cả tại chính điện tích. Điện thế $\phi = q/4\pi\varepsilon_0 r$ có
$$ \nabla^2\phi = \frac{q}{4\pi\varepsilon_0}\nabla^2\frac{1}{r} = -\frac{q\,\delta^3(\mathbf{r})}{\varepsilon_0} = -\frac{\rho}{\varepsilon_0} , $$
với mật độ @eq:dlt-point-charge. Điều tương tự đúng cho hấp dẫn: thế $-Gm/r$ của chất điểm có $\nabla^2\phi = 4\pi G\rho$, với $\rho = m\,\delta^3(\mathbf{r})$. Chương 11 xây tiếp trên điều này: mọi mật độ là tổng các điểm, nên thế của nó là tổng các số hạng $1/r$.

::: check chk:dlt-point-sources
1. Viết mật độ của hai điện tích điểm, $q$ tại $(0, 0, a)$ và $-q$ tại $(0, 0, -a)$.
2. Sợi dây dài dọc trục $z$ mang \qty{2.0}{nC/m}. Khối lập phương cạnh \qty{10}{cm} có dây xuyên qua tâm, song song với bốn cạnh. Trong khối có bao nhiêu điện tích?
3. $\int\nabla^2(1/|\mathbf{r} - \mathbf{r}_0|)\,\mathrm{d}V$ bằng bao nhiêu trên quả cầu chứa $\mathbf{r}_0$, và trên quả cầu không chứa nó?
:::
