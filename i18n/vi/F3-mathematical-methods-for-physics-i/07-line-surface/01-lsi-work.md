---
title: Công dọc theo một đường đi
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/01-lsi-work.md
source_hash: "60e2c793"
translator: agent
reviewed_by: ""
---

Một lực làm một vật dời chỗ thì thực hiện công lên vật. Nếu lực không đổi và đường đi là một bước thẳng $\Delta\mathbf{r}$, công là tích vô hướng $\mathbf{F} \cdot \Delta\mathbf{r}$ của @eq:vec-dot. Một đường đi thật thì cong, và lực thay đổi từ điểm này sang điểm khác dọc theo nó. Ở đây chúng ta cắt đường đi thành các bước ngắn và cộng công của mỗi bước.

## Các bước nhỏ dọc theo một đường đi

Cắt một đường đi $C$ từ A tới B thành $n$ mảnh ngắn. Gọi $\Delta\boldsymbol{\ell}_i$ là vectơ từ đầu tới cuối của mảnh $i$, và gọi $\mathbf{F}_i$ là lực tại một điểm của mảnh đó. Trên một mảnh ngắn, lực thay đổi ít và mảnh gần như thẳng, nên công của nó gần bằng $\mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i$. Tổng công gần bằng tổng
$$ W \approx \sum_{i=1}^{n} \mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i . $$ {#eq:lsi-work-sum}
Khi các mảnh ngắn dần, tổng tiến tới một giới hạn, như các tổng của @eq:itg-definition. Giới hạn đó là tích phân đường của $\mathbf{F}$ dọc theo $C$:
$$ W = \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} . $$ {#eq:lsi-line-integral}
Yếu tố đường $\mathrm{d}\boldsymbol{\ell}$ là một bước nhỏ dọc theo đường đi. Nó hướng dọc theo đường đi, theo chiều vật chuyển động, và độ dài của nó là độ dài của bước. @fig:lsi-elements cho thấy tám mảnh của một đường đi và công của mỗi mảnh.

::: figure fig:lsi-elements {fig=f3-07-elements width=1}
Một đường đi cắt thành các mảnh. (a) Một đường đi cong từ A tới B trong một trường lực, cắt thành tám mảnh $\Delta\boldsymbol{\ell}_i$ (mũi tên màu nhấn), với lực $\mathbf{F}_i$ tại giữa mỗi mảnh (mũi tên màu mực). (b) Công của mỗi mảnh, $\mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i$ (các cột), và tổng cộng dần (các chấm). Tổng của tám mảnh là 3,98, và tích phân đường là 4,00.
:::

Mỗi số hạng của tổng là $F_i\,\Delta\ell_i \cos\theta_i$, với $\theta_i$ là góc giữa lực và bước. Chỉ phần của lực dọc theo đường đi mới thực hiện công. Một lực vuông góc với đường đi không thực hiện công nào, như lực kéo của một sợi dây lên một quả bóng chuyển động trên một đường tròn. Một lực ngược chiều chuyển động thực hiện công âm. Dấu của $W$ phụ thuộc vào chiều mà bạn đi dọc theo đường đi: từ B tới A, mỗi bước đổi chiều, và công đổi dấu.

## Một đường đi như một điểm chuyển động

Để tính một tích phân đường, hãy mô tả đường đi bằng một tham số. Một điểm chuyển động dọc theo đường đi theo $\mathbf{r}(t) = x(t)\,\hat{\mathbf{x}} + y(t)\,\hat{\mathbf{y}} + z(t)\,\hat{\mathbf{z}}$, với $t$ từ $t_0$ tới $t_1$. Qua một thay đổi nhỏ $\mathrm{d}t$, điểm dời đi $\mathrm{d}\boldsymbol{\ell} = \mathbf{r}'(t)\,\mathrm{d}t$, tới bậc nhất. Thay điều này vào @eq:lsi-line-integral:
$$ \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \int_{t_0}^{t_1} \mathbf{F}\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t)\,\mathrm{d}t . $$ {#eq:lsi-parametric}
Vế phải là một tích phân thông thường của một biến, và các công cụ của Chương 3 áp dụng được. @fig:lsi-parametric cho thấy các bước $\mathbf{r}'(t)\,\mathrm{d}t$ và trường dọc theo một parabol, và hàm dưới dấu tích phân dưới dạng một đường cong.

::: figure fig:lsi-parametric {fig=f3-07-parametric width=1 interactive=path-builder}
Một đường đi như một điểm chuyển động. (a) Parabol $\mathbf{r}(t) = t\,\hat{\mathbf{x}} + 2t^2\,\hat{\mathbf{y}}$ từ O tới P, với điểm tại năm giá trị của $t$. Tại mỗi điểm, mũi tên màu nhấn là bước $\mathbf{r}'(t)\,\mathrm{d}t$ với $\mathrm{d}t = 0{,}25$, và mũi tên màu mực là trường $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, vẽ ngắn lại. (b) Hàm dưới dấu tích phân $\mathbf{F} \cdot \mathbf{r}' = 8t^3$ theo $t$. Diện tích tô bóng là tích phân đường, bằng 2.
:::

Cùng một đường đi có nhiều tham số. Một điểm có thể chạy dọc theo nó nhanh hay chậm, và $\mathbf{r}'(t)$ thay đổi theo tốc độ, nhưng $\mathbf{r}'(t)\,\mathrm{d}t$ vẫn là cùng một bước. Một phép đổi biến trong tích phân cho thấy tích phân đường không phụ thuộc vào tham số. Nó phụ thuộc vào đường đi và vào chiều mà bạn đi dọc theo nó.

::: example ex:lsi-parabola (Công dọc theo một parabol)
Tìm tích phân đường của $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ dọc theo parabol $y = 2x^2$ từ O $= (0, 0)$ tới P $= (1, 2)$.

*Ước lượng.* Gần O trường nhỏ. Gần P nó vào khoảng $4\,\hat{\mathbf{x}} + \hat{\mathbf{y}}$, và đường đi hướng lên trên và sang phải. Lực giúp chuyển động tại mỗi điểm, nên công dương, cỡ vài đơn vị.

*Tham số.* Lấy $x = t$, $y = 2t^2$ với $t$ từ 0 tới 1. Khi đó $\mathbf{r}'(t) = \hat{\mathbf{x}} + 4t\,\hat{\mathbf{y}}$, và trên đường đi $\mathbf{F} = 4t^3\,\hat{\mathbf{x}} + t^2\,\hat{\mathbf{y}}$.

*Tích phân.* Theo @eq:lsi-parametric,
$$ \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \int_0^1 \bigl(4t^3 + 4t^3\bigr)\,\mathrm{d}t = \bigl[2t^4\bigr]_0^1 = 2 . $$

*Kiểm tra.* Lấy một tham số thứ hai, $x = s^2$ với $s$ từ 0 tới 1. Khi đó $y = 2s^4$, $\mathbf{r}' = 2s\,\hat{\mathbf{x}} + 8s^3\,\hat{\mathbf{y}}$ và $\mathbf{F} \cdot \mathbf{r}' = 8s^7 + 8s^7$, với tích phân $16/8 = 2$, như trước.
:::

Công của một lò xo trong @eq:itg-spring-work và công chống lại trọng lực trong @eq:itg-escape-work là các tích phân đường dọc theo các đường thẳng, nơi lực hướng dọc theo đường đi. Ở đó tích vô hướng là lực nhân với bước, và tích phân đường là một tích phân của Chương 3.

## Trọng lực trên hai lối

Gần mặt đất, trọng lượng $\mathbf{F} = -mg\,\hat{\mathbf{z}}$ là như nhau tại mỗi điểm. Với $\mathrm{d}\boldsymbol{\ell} = \mathrm{d}x\,\hat{\mathbf{x}} + \mathrm{d}y\,\hat{\mathbf{y}} + \mathrm{d}z\,\hat{\mathbf{z}}$, tích vô hướng là $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = -mg\,\mathrm{d}z$. Các bước ngang không tính, và các độ nâng cộng lại:
$$ W = -mg \int_C \mathrm{d}z = -mg\,(z_\mathrm{B} - z_\mathrm{A}) . $$ {#eq:lsi-gravity-work}
Công của trọng lực phụ thuộc vào độ cao của hai đầu và không phụ thuộc vào đường đi giữa chúng. @fig:lsi-gravity-paths cho thấy điều này trên một con dốc và trên một lối bậc thang.

::: figure fig:lsi-gravity-paths {fig=f3-07-gravity-paths width=1}
Trọng lực trên hai đường đi từ A tới B, nhìn từ bên cạnh. (a) Một con dốc thẳng: trọng lượng tạo cùng một góc với mỗi bước, và mỗi bước cho $-mg\,\mathrm{d}h$. (b) Một lối bậc thang: trên các đoạn nằm ngang, trọng lượng vuông góc với đường đi và không thực hiện công, và trên mỗi bậc nâng nó thực hiện công $-mg$ nhân với độ nâng. Các độ nâng cộng lại thành $\Delta h$ trên cả hai đường đi.
:::

::: example ex:lsi-walker (Hai lối lên đồi)
Một người đi bộ khối lượng $m = \qty{70}{kg}$ leo ngọn đồi của @fig:lsi-opening, từ chân đồi S lên đỉnh T, cao hơn \qty{120}{m}. Lối dốc dài \qty{0.811}{km} dọc theo mặt đất, và lối thoải dài \qty{3.31}{km}. Tìm công của trọng lực trên mỗi lối, và lực kéo trung bình của trọng lực dọc theo mỗi lối.

*Ước lượng.* Trọng lượng vào khoảng \qty{700}{N} và độ nâng vào khoảng \qty{100}{m}, nên công gần \qty{-70}{kJ} trên cả hai lối.

*Công.* Theo @eq:lsi-gravity-work, với $g = \const{g}$,
$$ W = -mg\,\Delta z = -(\qty{70}{kg})(\const{g})(\qty{120}{m}) = \qty{-82.4}{kJ} $$
trên mỗi lối.

*Lực kéo trung bình.* Công chia cho độ dài của lối là giá trị trung bình của phần trọng lượng dọc theo đường đi. Nó là $\qty{82.4}{kJ}/\qty{811}{m} = \qty{102}{N}$ trên lối dốc, và $\qty{82.4}{kJ}/\qty{3310}{m} = \qty{24.9}{N}$ trên lối thoải.

*Kiểm tra.* Độ dốc lớn nhất của ngọn đồi này là $13{,}3^\circ$, và $\sin 13{,}3^\circ \times \qty{687}{N} = \qty{158}{N}$, lớn hơn giá trị trung bình của lối dốc, như phải thế: sườn đồi thoải hơn ở gần chân và gần đỉnh.
:::

Đôi chân của bạn cảm thấy sự khác nhau giữa hai lối. Trên lối thoải, mỗi bước cần một cú đẩy nhỏ, và trên lối dốc thì cần một cú đẩy lớn. Tổng công chống lại trọng lực là như nhau. Cơ thể tiêu tốn nhiều thức ăn hơn trên lối dài, vì đi bộ tốn năng lượng cả trên mặt đất bằng, nhưng đó không phải là công chống lại trọng lực.

## Ma sát phụ thuộc vào đường đi

Ma sát trượt lên một chiếc hộp trượt trên sàn có độ lớn $\mu m g$ và hướng ngược chiều chuyển động tại mỗi điểm. Với $\mathrm{d}\boldsymbol{\ell}$ dọc theo chuyển động, $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = -\mu m g\,\mathrm{d}\ell$, và công là $-\mu m g$ nhân với độ dài của đường đi. Một đường đi dài hơn cho công âm hơn, như trong @fig:lsi-friction-paths.

::: figure fig:lsi-friction-paths {fig=f3-07-friction-paths width=1}
Ma sát lên một chiếc hộp được đẩy từ A tới B, nhìn từ trên xuống, theo hai đường đi: thẳng, \qty{5.0}{m}, hoặc dọc theo các bức tường, \qty{4.0}{m} rồi \qty{3.0}{m}. Ma sát (mũi tên màu nhấn) hướng ngược chiều chuyển động tại mỗi điểm.
:::

::: example ex:lsi-friction (Đẩy một chiếc hộp theo hai cách)
Một chiếc hộp khối lượng \qty{20}{kg} trượt trên một mặt sàn với hệ số ma sát $\mu = 0{,}30$, từ A tới B, \qty{4.0}{m} về phía đông và \qty{3.0}{m} về phía bắc. Tìm công của ma sát trên đường thẳng và trên đường đi dọc theo các bức tường.

*Ước lượng.* Ma sát vào khoảng $0{,}3 \times \qty{200}{N} = \qty{60}{N}$, và các đường đi dài 5 và 7 mét, nên công vào khoảng \qty{-300}{J} và \qty{-420}{J}.

*Lực.* Ma sát có độ lớn $\mu m g = 0{,}30 \times \qty{20}{kg} \times \const{g} = \qty{58.9}{N}$.

*Công.* Đường thẳng dài $\sqrt{4{,}0^2 + 3{,}0^2}\ \mathrm{m} = \qty{5.0}{m}$, nên $W = -\qty{58.9}{N} \times \qty{5.0}{m} = \qty{-294}{J}$. Dọc theo các bức tường, $W = -\qty{58.9}{N} \times \qty{7.0}{m} = \qty{-412}{J}$.

*Kiểm tra.* Tỉ số của hai công là $7/5$, tỉ số của hai độ dài, như phải thế với một lực có độ lớn không đổi ngược chiều chuyển động.
:::

Ma sát phụ thuộc vào vận tốc: nó đổi hướng khi chuyển động đổi hướng. Vì vậy nó không phải là một trường của vị trí, và không có thế năng nào cho ra nó. Mục tiếp theo chỉ ra những trường nào cho cùng một công trên mọi đường đi.

::: check chk:lsi-work
1. Một lực không đổi $\mathbf{F} = (\qty{2.0}{N})\,\hat{\mathbf{x}} + (\qty{5.0}{N})\,\hat{\mathbf{y}}$ dời một vật từ $(0, 0)$ tới $(\qty{3.0}{m}, \qty{1.0}{m})$ dọc theo một đường đi cong. Tìm công. Hình dạng của đường đi có quan trọng ở đây không?
2. Một đường đi là $\mathbf{r}(t) = t\,\hat{\mathbf{x}} + t^3\,\hat{\mathbf{y}}$. Tìm bước $\mathrm{d}\boldsymbol{\ell}$ tại $t = 1$.
3. Một hạt cườm tích điện chuyển động trong một từ trường, và lực từ vuông góc với vận tốc của nó tại mỗi điểm. Tìm công của lực từ dọc theo một đường đi bất kì.
:::
