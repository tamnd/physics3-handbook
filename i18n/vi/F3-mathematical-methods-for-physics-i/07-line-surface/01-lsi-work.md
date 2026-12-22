---
title: Công dọc theo một đường đi
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/01-lsi-work.md
source_hash: "460bf790"
translator: agent
reviewed_by: ""
---

Trong @ex:vec-work-sledge, bạn đã kéo một chiếc xe trượt tuyết trên một quãng đường thẳng. Bây giờ hãy kéo nó theo một lối đi quanh co trong công viên. Góc giữa dây kéo và đường đi thay đổi, và lực kéo của bạn cũng thay đổi. Trên một bước ngắn và thẳng $\Delta\mathbf{r}$, công tính rất dễ: đó là tích vô hướng $\mathbf{F} \cdot \Delta\mathbf{r}$ của @eq:vec-dot. Vì vậy chúng ta chia cả đường đi thành các bước ngắn và cộng công của từng bước.

## Các bước nhỏ dọc theo một đường đi

Chia một đường đi $C$ từ A tới B thành $n$ đoạn ngắn. Gọi $\Delta\boldsymbol{\ell}_i$ là vectơ từ đầu tới cuối của đoạn thứ $i$, và gọi $\mathbf{F}_i$ là lực tại một điểm của đoạn đó. Trên một đoạn ngắn, lực hầu như không đổi và đoạn đường gần như thẳng, nên công gần bằng $\mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i$. Công toàn phần gần bằng tổng
$$ W \approx \sum_{i=1}^{n} \mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i . $$ {#eq:lsi-work-sum}
Khi các đoạn ngắn dần, tổng này tiến tới một giới hạn, giống như các tổng của @eq:itg-definition. Giới hạn đó là tích phân đường của $\mathbf{F}$ dọc theo $C$:
$$ W = \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} . $$ {#eq:lsi-line-integral}
Phần tử đường $\mathrm{d}\boldsymbol{\ell}$ là một bước nhỏ dọc theo đường đi. Nó hướng theo chiều vật chuyển động, và có độ dài bằng độ dài của bước. @fig:lsi-elements cho thấy tám đoạn của một đường đi và công trên mỗi đoạn.

::: figure fig:lsi-elements {fig=f3-07-elements width=1}
Một đường đi chia thành các đoạn. (a) Một đường đi cong từ A tới B trong một trường lực, chia thành tám đoạn $\Delta\boldsymbol{\ell}_i$ (mũi tên màu nhấn), với lực $\mathbf{F}_i$ tại giữa mỗi đoạn (mũi tên màu mực). (b) Công trên mỗi đoạn, $\mathbf{F}_i \cdot \Delta\boldsymbol{\ell}_i$ (các cột), và tổng cộng dần (các chấm). Tổng của tám đoạn là 3,98, còn tích phân đường là 4,00.
:::

Mỗi số hạng của tổng là $F_i\,\Delta\ell_i \cos\theta_i$, với $\theta_i$ là góc giữa lực và bước. Chỉ thành phần của lực dọc theo đường đi mới sinh công. Một lực vuông góc với đường đi không sinh công. Lực căng của sợi dây giữ một quả bóng chuyển động tròn là một ví dụ. Một lực ngược chiều chuyển động sinh công âm. Dấu của $W$ còn phụ thuộc vào chiều đi. Với cùng một trường, khi đi từ B tới A, mọi bước đều đổi chiều, nên công đổi dấu.

## Đường đi là vết của một điểm chuyển động

Để tính một tích phân đường, bạn cần viết đường đi thành công thức. Hãy hình dung một điểm chạy dọc theo đường đi, và viết vị trí của nó tại mỗi thời điểm $t$, gọi là tham số: $\mathbf{r}(t) = x(t)\,\hat{\mathbf{x}} + y(t)\,\hat{\mathbf{y}} + z(t)\,\hat{\mathbf{z}}$, với $t$ từ $t_0$ tới $t_1$. Trong khoảng thời gian nhỏ $\mathrm{d}t$, điểm dời đi $\mathrm{d}\boldsymbol{\ell} = \mathbf{r}'(t)\,\mathrm{d}t$, tính tới bậc nhất. Thay bước này vào @eq:lsi-line-integral:
$$ \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \int_{t_0}^{t_1} \mathbf{F}\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t)\,\mathrm{d}t . $$ {#eq:lsi-parametric}
Vế phải là một tích phân một biến thông thường, và bạn có thể dùng các công cụ của Chương 3. @fig:lsi-parametric cho thấy các bước $\mathbf{r}'(t)\,\mathrm{d}t$ và trường dọc theo một parabol, cùng đồ thị của hàm dưới dấu tích phân.

::: figure fig:lsi-parametric {fig=f3-07-parametric width=1 interactive=path-builder}
Đường đi là vết của một điểm chuyển động. (a) Parabol $\mathbf{r}(t) = t\,\hat{\mathbf{x}} + 2t^2\,\hat{\mathbf{y}}$ từ O tới P, với điểm tại năm giá trị của $t$. Tại mỗi điểm, mũi tên màu nhấn là bước $\mathbf{r}'(t)\,\mathrm{d}t$ với $\mathrm{d}t = 0{,}25$, và mũi tên màu mực là trường $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$, vẽ ngắn lại. (b) Hàm dưới dấu tích phân $\mathbf{F} \cdot \mathbf{r}' = 8t^3$ theo $t$. Diện tích tô bóng là tích phân đường, bằng 2.
:::

Có nhiều cách mô tả cùng một đường đi. Điểm có thể chạy nhanh hay chậm, và khi đó $\mathbf{r}'(t)$ lớn hay nhỏ. Nhưng điểm chạy nhanh cần ít thời gian hơn cho cùng một bước, và một phép đổi biến trong tích phân cho thấy tích phân đường vẫn như cũ. Nó phụ thuộc vào đường đi và vào chiều đi.

::: example ex:lsi-parabola (Công dọc theo một parabol)
Tìm tích phân đường của $\mathbf{F} = 2xy\,\hat{\mathbf{x}} + x^2\,\hat{\mathbf{y}}$ dọc theo parabol $y = 2x^2$ từ O $= (0, 0)$ tới P $= (1, 2)$.

*Ước lượng.* Gần O trường nhỏ. Gần P nó vào khoảng $4\,\hat{\mathbf{x}} + \hat{\mathbf{y}}$, và đường đi hướng lên trên và sang phải. Lực kéo theo chiều chuyển động tại mỗi điểm, nên công dương, cỡ vài đơn vị.

*Tham số.* Lấy $x = t$, $y = 2t^2$ với $t$ từ 0 tới 1. Khi đó $\mathbf{r}'(t) = \hat{\mathbf{x}} + 4t\,\hat{\mathbf{y}}$, và trên đường đi $\mathbf{F} = 4t^3\,\hat{\mathbf{x}} + t^2\,\hat{\mathbf{y}}$.

*Tích phân.* Theo @eq:lsi-parametric,
$$ \int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = \int_0^1 \bigl(4t^3 + 4t^3\bigr)\,\mathrm{d}t = \bigl[2t^4\bigr]_0^1 = 2 . $$

*Kiểm tra.* Cho điểm chạy theo cách khác, $x = s^2$ với $s$ từ 0 tới 1. Khi đó $y = 2s^4$, $\mathbf{r}' = 2s\,\hat{\mathbf{x}} + 8s^3\,\hat{\mathbf{y}}$ và $\mathbf{F} \cdot \mathbf{r}' = 8s^7 + 8s^7$. Tích phân bằng $16/8 = 2$, như trước.
:::

Công của một lò xo trong @eq:itg-spring-work và công chống lại trọng lực trong @eq:itg-escape-work cũng là các tích phân đường. Ở đó đường đi là đường thẳng và lực hướng dọc theo đường đi, nên tích vô hướng là lực nhân với bước.

## Trọng lực trên hai lối

Bây giờ hãy trở lại với người đi bộ trên ngọn đồi. Gần mặt đất, trọng lực $\mathbf{F} = -mg\,\hat{\mathbf{z}}$ như nhau tại mọi điểm. Với $\mathrm{d}\boldsymbol{\ell} = \mathrm{d}x\,\hat{\mathbf{x}} + \mathrm{d}y\,\hat{\mathbf{y}} + \mathrm{d}z\,\hat{\mathbf{z}}$, tích vô hướng là $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = -mg\,\mathrm{d}z$. Phần nằm ngang của mỗi bước không sinh công, và các độ lên cao cộng lại với nhau:
$$ W = -mg \int_C \mathrm{d}z = -mg\,(z_\mathrm{B} - z_\mathrm{A}) . $$ {#eq:lsi-gravity-work}
Công của trọng lực phụ thuộc vào độ cao của hai đầu, không phụ thuộc vào đường đi giữa hai đầu. @fig:lsi-gravity-paths so sánh một con dốc với một lối bậc thang.

::: figure fig:lsi-gravity-paths {fig=f3-07-gravity-paths width=1}
Trọng lực trên hai đường đi từ A tới B, nhìn từ bên cạnh. (a) Một con dốc thẳng: trọng lực hợp cùng một góc với mọi bước, và mỗi bước cho công $-mg\,\mathrm{d}h$. (b) Một lối bậc thang: trên các đoạn nằm ngang, trọng lực vuông góc với đường đi và không sinh công, còn trên mỗi đoạn thẳng đứng, nó sinh công bằng $-mg$ nhân với độ cao của bậc. Trên cả hai đường đi, các độ lên cao cộng lại bằng $\Delta h$.
:::

::: example ex:lsi-walker (Hai lối lên đồi)
Một người đi bộ khối lượng $m = \qty{70}{kg}$ leo ngọn đồi của @fig:lsi-opening, từ chân đồi S lên đỉnh T, cao hơn \qty{120}{m}. Lối dốc dài \qty{0.811}{km} dọc theo mặt đất, và lối thoải dài \qty{3.31}{km}. Tìm công của trọng lực trên mỗi lối, và thành phần trung bình của trọng lực dọc theo mỗi lối.

*Ước lượng.* Trọng lượng vào khoảng \qty{700}{N} và độ lên cao vào khoảng \qty{100}{m}, nên công gần \qty{-70}{kJ} trên cả hai lối.

*Công.* Theo @eq:lsi-gravity-work, với $g = \const{g}$,
$$ W = -mg\,\Delta z = -(\qty{70}{kg})(\const{g})(\qty{120}{m}) = \qty{-82.4}{kJ} $$
trên mỗi lối.

*Thành phần trung bình.* Lấy độ lớn của công chia cho độ dài của lối đi, ta được giá trị trung bình của thành phần trọng lực dọc theo đường đi. Nó bằng $\qty{82.4}{kJ}/\qty{811}{m} = \qty{102}{N}$ trên lối dốc, và $\qty{82.4}{kJ}/\qty{3310}{m} = \qty{24.9}{N}$ trên lối thoải.

*Kiểm tra.* Độ dốc lớn nhất của ngọn đồi này là $13{,}3^\circ$, và $\sin 13{,}3^\circ \times \qty{687}{N} = \qty{158}{N}$. Giá trị này lớn hơn giá trị trung bình trên lối dốc, đúng như mong đợi, vì sườn đồi thoải hơn ở gần chân và gần đỉnh.
:::

Đôi chân của bạn cảm nhận được sự khác nhau giữa hai lối. Trên lối thoải, mỗi bước chỉ cần đẩy nhẹ, còn trên lối dốc phải đẩy mạnh. Tổng công chống lại trọng lực thì như nhau. Cơ thể vẫn tốn nhiều năng lượng của thức ăn hơn trên lối dài, vì đi trên mặt đất bằng cũng tốn năng lượng. Phần năng lượng đó không phải là công chống lại trọng lực.

## Ma sát phụ thuộc vào đường đi

Hãy đẩy một chiếc hộp trên sàn nằm ngang. Lực ma sát trượt có độ lớn $\mu m g$ và ngược chiều chuyển động tại mỗi điểm. Với $\mathrm{d}\boldsymbol{\ell}$ theo chiều chuyển động, $\mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell} = -\mu m g\,\mathrm{d}\ell$, và công là $-\mu m g$ nhân với độ dài của đường đi. Đường đi càng dài thì càng tốn công, như trong @fig:lsi-friction-paths.

::: figure fig:lsi-friction-paths {fig=f3-07-friction-paths width=1}
Ma sát lên một chiếc hộp được đẩy từ A tới B theo hai đường đi, nhìn từ trên xuống: đi thẳng, \qty{5.0}{m}, hoặc dọc theo các bức tường, \qty{4.0}{m} rồi \qty{3.0}{m}. Lực ma sát (mũi tên màu nhấn) ngược chiều chuyển động tại mỗi điểm.
:::

::: example ex:lsi-friction (Đẩy một chiếc hộp theo hai cách)
Một chiếc hộp khối lượng \qty{20}{kg} trượt trên một mặt sàn với hệ số ma sát $\mu = 0{,}30$, từ A tới B, \qty{4.0}{m} về phía đông và \qty{3.0}{m} về phía bắc. Tìm công của ma sát trên đường thẳng và trên đường đi dọc theo các bức tường.

*Ước lượng.* Lực ma sát vào khoảng $0{,}3 \times \qty{200}{N} = \qty{60}{N}$, và các đường đi dài 5 và 7 mét, nên công vào khoảng \qty{-300}{J} và \qty{-420}{J}.

*Lực.* Lực ma sát có độ lớn $\mu m g = 0{,}30 \times \qty{20}{kg} \times \const{g} = \qty{58.9}{N}$.

*Công.* Đường thẳng dài $\sqrt{4{,}0^2 + 3{,}0^2}\ \mathrm{m} = \qty{5.0}{m}$, nên $W = -\qty{58.9}{N} \times \qty{5.0}{m} = \qty{-294}{J}$. Dọc theo các bức tường, $W = -\qty{58.9}{N} \times \qty{7.0}{m} = \qty{-412}{J}$.

*Kiểm tra.* Tỉ số của hai công là $7/5$, bằng tỉ số của hai độ dài. Điều này đúng với một lực có độ lớn không đổi và luôn ngược chiều chuyển động.
:::

Lực ma sát đổi hướng khi chuyển động đổi hướng, nên hướng của nó phụ thuộc vào vận tốc. Tại cùng một điểm, nó có thể hướng theo mọi phương trên mặt sàn. Vì vậy ma sát không phải là một trường, vì một trường có một giá trị duy nhất tại mỗi điểm, và ma sát không có thế năng. Mục tiếp theo cho biết những trường nào sinh cùng một công trên mọi đường đi.

::: check chk:lsi-work
1. Một lực không đổi $\mathbf{F} = (\qty{2.0}{N})\,\hat{\mathbf{x}} + (\qty{5.0}{N})\,\hat{\mathbf{y}}$ tác dụng lên một vật khi vật đi từ $(0, 0)$ tới $(\qty{3.0}{m}, \qty{1.0}{m})$ dọc theo một đường cong. Tìm công. Hình dạng của đường đi có quan trọng ở đây không?
2. Cho đường đi $\mathbf{r}(t) = t\,\hat{\mathbf{x}} + t^3\,\hat{\mathbf{y}}$. Tìm bước $\mathrm{d}\boldsymbol{\ell}$ tại $t = 1$.
3. Một hạt cườm tích điện chuyển động trong một từ trường, và lực từ vuông góc với vận tốc của nó tại mỗi điểm. Tìm công của lực từ dọc theo một đường đi bất kì.
:::
