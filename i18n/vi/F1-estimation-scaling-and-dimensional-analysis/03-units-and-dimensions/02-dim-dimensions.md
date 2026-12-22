---
title: Thứ nguyên của một đại lượng
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/02-dim-dimensions.md
source_hash: "0c688cf4"
translator: agent:f1
reviewed_by: ""
---

Một độ dài 1,5 m là cùng một độ dài với 150 cm và với 4,92 foot. Con số thay đổi theo đơn vị, còn độ dài thì không. Một đại lượng là một con số nhân với một đơn vị, $x = \{x\}\,[x]$, trong đó $\{x\}$ là con số và $[x]$ là đơn vị. Với $L = 1.5\ \mathrm{m}$, $\{L\} = 1.5$ và $[L] = \mathrm{m}$. Một phép đổi đơn vị chia đơn vị cho một thừa số nào đó và nhân con số với cùng thừa số đó, nên tích giữ nguyên.

## Thứ nguyên là các lũy thừa

Dưới các đơn vị là một ý thô hơn. Mét, foot và dặm là các đơn vị khác nhau, nhưng chúng đều đo một độ dài. **Thứ nguyên** của một đại lượng cho biết đại lượng đó được làm từ những đại lượng cơ bản nào, với những lũy thừa nào, bất kể đơn vị. Thứ nguyên của các đại lượng cơ bản có kí hiệu riêng. Đó là $\mathsf{L}$ cho độ dài, $\mathsf{M}$ cho khối lượng, $\mathsf{T}$ cho thời gian, $\mathsf{I}$ cho cường độ dòng điện, $\Theta$ cho nhiệt độ, $\mathsf{N}$ cho lượng chất và $\mathsf{J}$ cho cường độ sáng. Thứ nguyên của một đại lượng bất kì $Q$ là một tích các lũy thừa của chúng:
$$ \dim Q = \mathsf{L}^{\alpha}\, \mathsf{M}^{\beta}\, \mathsf{T}^{\gamma}\, \mathsf{I}^{\delta}\, \Theta^{\varepsilon}\, \mathsf{N}^{\zeta}\, \mathsf{J}^{\eta} . $$ {#eq:dim-product}
Trong cơ học chỉ có $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Một tốc độ là một độ dài chia cho một thời gian, nên $\dim v = \mathsf{L}\mathsf{T}^{-1}$. Một lực là một khối lượng nhân với một gia tốc, nên $\dim F = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$. Các số mũ $(\alpha, \beta, \gamma)$ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$ tạo thành một cột ba số nguyên, và cột đó chứa tất cả những gì thứ nguyên nói ra. @fig:dim-columns vẽ các cột của mười đại lượng cơ học.

::: figure fig:dim-columns {fig=f1-03-columns width=1 interactive=dim-columns}
Thứ nguyên của mười đại lượng cơ học dưới dạng các cột số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Mỗi đại lượng có ba thanh, cho $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Một thanh hướng lên là một số mũ dương, và một thanh hướng xuống là một số mũ âm.
:::

## Phép nhân cộng các cột

Vì một thứ nguyên là một tích các lũy thừa, các quy tắc của lũy thừa được áp dụng. Thứ nguyên của một tích là tích của các thứ nguyên, và cột của nó là tổng của các cột. Một thương trừ các cột, và một lũy thừa nhân cột với số mũ. Vậy năng lượng $F \times s$ có cột của một lực cộng với cột của một độ dài, $(1, 1, -2) + (1, 0, 0) = (2, 1, -2)$, tức là $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$. Công suất, một năng lượng trên một thời gian, trừ đi $(0, 0, 1)$ và cho $(2, 1, -3)$ (@fig:dim-column-sum).

::: figure fig:dim-column-sum {fig=f1-03-column-sum width=0.8}
Hai bước với các cột. Một lực nhân với một độ dài cho một năng lượng, và một năng lượng chia cho một thời gian cho một công suất. Mỗi cột là tổng hay hiệu của hai cột trước nó, từng hàng một.
:::

Các cột của một đại lượng không phụ thuộc vào đơn vị. Chúng phụ thuộc vào việc chọn các đại lượng cơ bản: một hệ lấy lực làm đại lượng cơ bản sẽ cho khối lượng một cột khác. Sách này dùng các đại lượng cơ bản của SI.

::: example ex:dim-gravitation (Thứ nguyên của hằng số hấp dẫn)
Định luật vạn vật hấp dẫn cho lực giữa hai khối lượng $m_1$ và $m_2$ ở khoảng cách $r$ là $F = G m_1 m_2 / r^{2}$. Hãy tìm thứ nguyên của $G$ và đơn vị SI của nó.

*Thứ nguyên.* Giải ra $G = F r^{2}/(m_1 m_2)$ rồi trừ và cộng các cột:
$$ \dim G = \frac{\mathsf{M}\mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}^{2}}{\mathsf{M}^{2}} = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2} . $$
*Đơn vị.* Cùng các bước đó với đơn vị cho m³ kg⁻¹ s⁻², đơn vị của $G = \const[4]{G}$.
:::

::: example ex:dim-viscosity (Thứ nguyên của độ nhớt)
Một tấm phẳng có diện tích $A$ trượt với tốc độ $v$ trên một lớp dầu mỏng có bề dày $y$. Dầu kéo tấm với lực $F = \eta A v / y$, trong đó $\eta$ là độ nhớt của dầu. Hãy tìm thứ nguyên của $\eta$. Sau đó tìm $\eta$ với $A = \qty{0.10}{m^2}$, $v = \qty{0.20}{m/s}$, $y = \qty{1.0}{mm}$ và $F = \qty{2.0}{N}$.

*Thứ nguyên.* Giải ra $\eta = F y/(A v)$:
$$ \dim \eta = \frac{\mathsf{M}\mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}}{\mathsf{L}^{2} \times \mathsf{L}\mathsf{T}^{-1}} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1} . $$
Theo đơn vị, đó là kg m⁻¹ s⁻¹, cũng chính là Pa s.

*Giá trị.* $\eta = (2.0 \times 0.0010)/(0.10 \times 0.20)$ Pa s $= 0.10$ Pa s.

*Kiểm tra.* Nước ở 20 °C có độ nhớt khoảng $1.0 \times 10^{-3}$ Pa s, nên dầu này nhớt gấp khoảng 100 lần nước.
:::

::: check chk:dim-dimensions
1. Tìm thứ nguyên của một động lượng $mv$.
2. Tìm thứ nguyên của một áp suất, một lực trên một diện tích.
3. Một đại lượng có cột $(2, 1, -3)$ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$. Đó là đại lượng nào của @fig:dim-columns?
:::
