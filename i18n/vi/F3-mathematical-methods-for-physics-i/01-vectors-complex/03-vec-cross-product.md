---
title: Tích có hướng
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/03-vec-cross-product.md
source_hash: "4b37a862"
translator: agent
reviewed_by: ""
---

Một cái cờ lê vặn đai ốc tốt nhất khi bạn đẩy vuông góc với cán, ở đầu cán. Đẩy dọc theo cán, về phía đai ốc, thì không có gì quay. Tác dụng làm quay của một lực đối với một điểm là mômen lực của nó. Với một lực $\mathbf{F}$ tác dụng tại vị trí $\mathbf{r}$ tính từ đai ốc, hợp với cán góc $\theta$, độ lớn của mômen lực là
$$ \tau = rF\sin\theta . $$ {#eq:vec-torque-size}
Chỉ phần $F\sin\theta$ vuông góc với cán làm quay đai ốc (@fig:vec-spanner). Một mômen lực cũng có hướng: nó làm đai ốc quay theo chiều này hay chiều kia, quanh trục của đai ốc. Quy tắc tạo ra một vectơ loại này từ hai vectơ là tích có hướng.

::: figure fig:vec-spanner {fig=f3-01-spanner width=1}
Một lực kéo \qty{40}{N} lên một cái cờ lê dài \qty{0.25}{m}, hợp với cán các góc $90^\circ$, $60^\circ$ và $30^\circ$. Mũi tên mảnh là phần $F\sin\theta$ vuông góc với cán. Mômen lực, hướng ra khỏi trang giấy, là 10,0; 8,66 và \qty{5.00}{N m}.
:::

## Định nghĩa

Tích có hướng của $\mathbf{a}$ và $\mathbf{b}$ là vectơ $\mathbf{a} \times \mathbf{b}$ có hai tính chất sau:

- độ dài của nó là $\lvert \mathbf{a} \times \mathbf{b} \rvert = ab\sin\theta$, trong đó $\theta$ là góc giữa hai mũi tên, từ $0^\circ$ đến $180^\circ$;
- nó vuông góc với cả $\mathbf{a}$ và $\mathbf{b}$, về phía mà quy tắc bàn tay phải cho.

**Quy tắc bàn tay phải** xác định hướng của một tích có hướng: hãy chỉ các ngón tay của bàn tay phải theo $\mathbf{a}$ và khum chúng về phía $\mathbf{b}$ qua góc nhỏ hơn; khi đó ngón cái chỉ theo $\mathbf{a} \times \mathbf{b}$ (@fig:vec-right-hand). Cùng quy tắc đó, với bàn tay đặt theo cách khác, nói rằng: khum các ngón tay theo chiều của một phép quay, và ngón cái chỉ dọc theo trục của phép quay. Bàn tay trái cho hướng ngược lại, nên quy tắc phải nêu tên bàn tay. Các trục $x$, $y$ và $z$ của cuốn sách này tuân theo cùng quy tắc đó: khum các ngón tay từ $x$ sang $y$, và ngón cái chỉ theo $z$. Các trục loại này là một hệ trục thuận.

::: figure fig:vec-right-hand {fig=f3-01-right-hand width=0.9}
Quy tắc bàn tay phải. (a) Các ngón tay chỉ theo $\mathbf{a}$ và khum về phía $\mathbf{b}$; ngón cái cho $\mathbf{a} \times \mathbf{b}$. (b) Các trục của một hệ trục thuận: $\hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}}$.
:::

Mômen của một lực đối với một điểm là tích có hướng
$$ \boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} , $$ {#eq:vec-torque}
với $\mathbf{r}$ đi từ điểm đó đến chỗ lực tác dụng. Độ dài của nó là @eq:vec-torque-size. Hướng của nó là trục mà lực làm vật quay quanh, với phép quay ngược chiều kim đồng hồ khi trục chỉ về phía bạn. Một cái cờ lê trong mặt phẳng trang giấy quay ngược chiều kim đồng hồ có mômen lực hướng ra khỏi trang giấy.

Độ dài $ab\sin\theta$ có một hình ảnh. Hãy vẽ $\mathbf{a}$ và $\mathbf{b}$ từ một điểm, và vẽ cho đủ hình bình hành. Đáy của nó là $a$ và chiều cao của nó là $b\sin\theta$, nên diện tích của nó là $ab\sin\theta$ (@fig:vec-cross-parallelogram). Tích có hướng là một vectơ vuông góc với hình bình hành, có độ dài bằng diện tích. Các nhà vật lí dùng điều này để gán cho một mặt phẳng một hướng: vectơ diện tích, mà E1 dùng cho thông lượng của một trường.

::: figure fig:vec-cross-parallelogram {fig=f3-01-cross-parallelogram width=0.85 interactive=cross-drag}
Các vectơ $\mathbf{a}$ và $\mathbf{b}$ trong mặt phẳng $xy$ và hình bình hành của chúng. Tích có hướng $\mathbf{a} \times \mathbf{b}$ chỉ theo $z$, vuông góc với cả hai, và độ dài của nó là diện tích của hình bình hành. $\mathbf{b} \times \mathbf{a}$ có cùng độ dài và chỉ theo hướng ngược lại.
:::

## Các quy tắc của tích có hướng

Ba quy tắc suy ra từ định nghĩa. Chúng không phải là các quy tắc của tích các con số, và mỗi quy tắc có một ý nghĩa vật lí.

1. *Thứ tự là quan trọng.* $\mathbf{b} \times \mathbf{a} = -\,\mathbf{a} \times \mathbf{b}$: khum từ $\mathbf{b}$ sang $\mathbf{a}$, và ngón cái lật ngược lại.
2. *Các vectơ song song cho không.* $\mathbf{a} \times \mathbf{a} = \mathbf{0}$, vì $\sin 0^\circ = 0$. Một lực dọc theo cán cờ lê, về phía đai ốc hay ra xa nó, không cho mômen lực.
3. *Tích phân phối với một tổng.* $\mathbf{a} \times (\mathbf{b} + \mathbf{c}) = \mathbf{a} \times \mathbf{b} + \mathbf{a} \times \mathbf{c}$. Vì vậy mômen của tổng hai lực tại một điểm là tổng các mômen của chúng.

Chứng minh của quy tắc 3 có trong math3:A1, Chương 1. Tích có hướng không có tính kết hợp: $(\mathbf{a} \times \mathbf{b}) \times \mathbf{c}$ nói chung không bằng $\mathbf{a} \times (\mathbf{b} \times \mathbf{c})$. Hãy thử với $\hat{\mathbf{x}}$, $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$.

## Tích có hướng từ các thành phần

Các quy tắc cho tích của các vectơ đơn vị. Mỗi vectơ với chính nó cho không. Các tích khác suy ra từ $\hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}}$ theo vòng $x \to y \to z \to x$:
$$ \hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}} , \qquad \hat{\mathbf{y}} \times \hat{\mathbf{z}} = \hat{\mathbf{x}} , \qquad \hat{\mathbf{z}} \times \hat{\mathbf{x}} = \hat{\mathbf{y}} , $$ {#eq:vec-unit-cross}
và mỗi tích theo thứ tự ngược lại có dấu trừ. Hãy khai triển $\mathbf{a} \times \mathbf{b}$ thành chín cặp số hạng. Ba cặp của các vectơ đơn vị giống nhau cho không, và sáu cặp còn lại cho
$$ \mathbf{a} \times \mathbf{b} = (a_y b_z - a_z b_y)\,\hat{\mathbf{x}} + (a_z b_x - a_x b_z)\,\hat{\mathbf{y}} + (a_x b_y - a_y b_x)\,\hat{\mathbf{z}} . $$ {#eq:vec-cross-components}
Quy luật này giúp bạn nhớ công thức. Thành phần $x$ chỉ dùng $y$ và $z$, theo thứ tự $y z$ trừ $z y$; các thành phần tiếp theo suy ra theo vòng. Hãy kiểm tra kết quả bằng hai tích vô hướng: $\mathbf{a} \cdot (\mathbf{a} \times \mathbf{b})$ và $\mathbf{b} \cdot (\mathbf{a} \times \mathbf{b})$ phải cùng bằng không.

Với hai vectơ trong mặt phẳng $xy$, $a_z = b_z = 0$, và chỉ còn lại thành phần $z$: $\mathbf{a} \times \mathbf{b} = (a_x b_y - a_y b_x)\,\hat{\mathbf{z}}$. Dấu cho biết chiều quay từ $\mathbf{a}$ sang $\mathbf{b}$: dương khi ngược chiều kim đồng hồ, âm khi cùng chiều kim đồng hồ.

::: example ex:vec-spanner (Mômen lực lên một cái cờ lê)
Một cái cờ lê dài \qty{0.25}{m} chỉ theo $+x$ tính từ đai ốc. Bạn kéo đầu của nó với \qty{40}{N} trong mặt phẳng $xy$, hợp với cán các góc $90^\circ$, $60^\circ$ và $30^\circ$, tính ngược chiều kim đồng hồ từ cán. Tìm mômen lực trong mỗi lần.

*Ước lượng.* Ở góc vuông mômen lực là $rF = (\qty{0.25}{m})(\qty{40}{N}) = \qty{10}{N m}$. Một góc nhỏ hơn cho ít hơn.

*Các thành phần.* $\mathbf{r} = (0{,}25,\ 0,\ 0)\ \mathrm{m}$ và $\mathbf{F} = (40\cos\theta,\ 40\sin\theta,\ 0)\ \mathrm{N}$. Theo @eq:vec-cross-components, chỉ còn lại thành phần $z$:
$$ \tau_z = r_x F_y - r_y F_x = (\qty{0.25}{m})(\qty{40}{N})\sin\theta = (\qty{10}{N m})\sin\theta . $$
Điều này cho $\tau_z = \qty{10.0}{N m}$ ở $90^\circ$, \qty{8.66}{N m} ở $60^\circ$ và \qty{5.00}{N m} ở $30^\circ$.

*Kiểm tra.* Kết quả là @eq:vec-torque-size. Mômen lực hướng theo $+z$, ra khỏi trang giấy, và lực kéo làm cờ lê quay ngược chiều kim đồng hồ, như quy tắc bàn tay phải nói. Một lực kéo ở $30^\circ$ cho một nửa mômen lực của một lực kéo ở $90^\circ$, vì $\sin 30^\circ = \tfrac12$. Đơn vị là $\mathrm{N\,m}$, giống đơn vị của công, nhưng mômen lực không phải là năng lượng: nó là một vectơ, còn công là một con số.
:::

## Các tích có hướng khác của vật lí

Tích có hướng xuất hiện ở bất cứ đâu một đại lượng phụ thuộc vào một phép quay hoặc vào một hướng vuông góc. Mômen động lượng của một vật đối với một điểm là $\mathbf{L} = \mathbf{r} \times \mathbf{p}$, với động lượng $\mathbf{p} = m\mathbf{v}$; @sec:vec-three-dimensions tính nó cho Trái Đất. Vận tốc của một điểm của một vật quay là $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$. Lực từ lên một điện tích $q$ chuyển động với vận tốc $\mathbf{v}$ trong một từ trường $\mathbf{B}$ là
$$ \mathbf{F} = q\,\mathbf{v} \times \mathbf{B} . $$ {#eq:vec-magnetic-force}
Lực này vuông góc với vận tốc ở mọi thời điểm. Vì vậy nó không sinh công, theo @sec:vec-dot-product, và nó chỉ làm đổi hướng của chuyển động. Một điện tích chuyển động vuông góc với một từ trường đều chạy trên một đường tròn (@fig:vec-magnetic-force). Chương 7 của E1 dùng lực này cho động cơ điện, khối phổ kế và cực quang; ở đây nó là một ví dụ của quy tắc.

::: figure fig:vec-magnetic-force {fig=f3-01-magnetic-force width=0.75}
Một điện tích dương trong một từ trường đều $\mathbf{B}$ hướng vào trang giấy. Tại mỗi điểm lực $q\,\mathbf{v} \times \mathbf{B}$ vuông góc với vận tốc và chỉ về tâm của đường tròn. Điện tích chạy vòng ngược chiều kim đồng hồ.
:::

::: check chk:vec-cross-product
1. Tìm $\mathbf{a} \times \mathbf{b}$ với $\mathbf{a} = (1,\ 2,\ 0)$ và $\mathbf{b} = (3,\ 1,\ 0)$. Phép quay từ $\mathbf{a}$ sang $\mathbf{b}$ cùng chiều hay ngược chiều kim đồng hồ?
2. Tìm diện tích của tam giác có các đỉnh $(0,\ 0,\ 0)$, $(2,\ 0,\ 0)$ và $(0,\ 3,\ 1)$, tính bằng mét.
3. Một lực \qty{20}{N} theo $-z$ tác dụng tại $\mathbf{r} = (0{,}50,\ 0,\ 0)\ \mathrm{m}$. Tìm mômen lực đối với gốc tọa độ, và cho biết nó làm vật quay quanh trục nào.
:::
