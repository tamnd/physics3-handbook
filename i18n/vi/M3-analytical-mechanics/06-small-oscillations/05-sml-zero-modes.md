---
title: Tần số bằng không
source: content/M3-analytical-mechanics/06-small-oscillations/05-sml-zero-modes.md
source_hash: "d1668d91"
translator: agent:m1ch12
reviewed_by: ""
---

@sec:sml-molecule đã đếm sáu mode có $\omega = 0$ của một phân tử tự do rồi bỏ chúng ra ngoài. Máy tính tìm các mode thì không bỏ chúng ra. Nó in chúng ra cùng các mode khác, thường là những số rất nhỏ như $10^{-15}$ trong khi giá trị chính xác bằng không. Chúng mang chuyển động và năng lượng, và trạng thái ban đầu có thể truyền cho chúng cũng như cho các dao động. Mục này hỏi hệ làm gì trong một mode có tần số bằng không, và mode đó bảo toàn đại lượng nào. Mục này cũng hỏi một mode như vậy chia trạng thái ban đầu với các mode dao động ra sao.

## Tần số không đến từ đâu

F3 đã tìm mode không của CO$_2$ trên một đường thẳng từ các hàng của $\mathsf{K}$, vì tổng mỗi hàng bằng không (@sec:eig-molecules). Lí do là một đối xứng, và nó đúng trong mọi hệ tọa độ. Giả sử $U$ giữ nguyên khi mọi tọa độ dời theo một cột cố định $\mathbf{a}$, tức là $U(\mathbf{q} + s\mathbf{a}) = U(\mathbf{q})$ với mọi $\mathbf{q}$ và mọi $s$. Một vật tự do có những cột như vậy: phép dời mọi phần của nó, hoặc phép quay nhỏ mọi phần của nó quanh một trục.

Khi đó mỗi lực $\partial U/\partial q_j$ có cùng giá trị tại $\mathbf{q}$ và tại $\mathbf{q} + s\mathbf{a}$. Tốc độ biến thiên của nó theo $s$ bằng không. Tại vị trí cân bằng, tốc độ đó là tổng của $K_{jk}a_k$ theo $k$, nên

$$ \mathsf{K}\,\mathbf{a} = \mathbf{0} . $$ {#eq:sml-zero}

Đây là @eq:sml-mode với $\omega = 0$. Cột $\mathbf{a}$ là dạng của một [[zero-mode]], và $\omega^2 = 0$ là một nghiệm của @eq:sml-det. Trong một chuỗi khối lượng nối với nhau bằng lò xo, $U$ chỉ phụ thuộc vào hiệu tọa độ của các khối kề nhau. Phép dời $(1, 1, \dots, 1)$ không làm thay đổi hiệu nào, và đó là lí do tổng mỗi hàng của $\mathsf{K}$ bằng không.

Phép khai triển của @sec:sml-linearize vẫn đứng vững trước mode không. Dọc theo $\mathbf{a}$, thế năng phẳng tới mọi bậc, không chỉ tới bậc hai. Mỗi điểm của đường $\mathbf{q}^0 + s\mathbf{a}$ là một vị trí cân bằng. Hệ có thể đi dọc theo đường đó xa bao nhiêu tùy ý mà vẫn ở vị trí cân bằng.

## Một tọa độ trôi

Chuẩn hóa dạng sao cho $\mathbf{a}_0^\mathsf{T}\mathsf{M}\,\mathbf{a}_0 = 1$ và đặt nó vào các cột của $\mathsf{A}$. Số hạng của nó trong @eq:sml-normal-lagrangian là $\tfrac12\dot\zeta_0^2$, không có thế năng. Vậy $\zeta_0$ là một [[cyclic-coordinate|tọa độ cyclic]], như trong @sec:noe-cyclic, và động lượng $\dot\zeta_0$ của nó không đổi. Tọa độ này không dao động mà trôi với tốc độ đều:

$$ \zeta_0(t) = \zeta_0(0) + \dot\zeta_0(0)\,t . $$ {#eq:sml-drift}

Theo @eq:sml-project, động lượng này là $\dot\zeta_0 = \mathbf{a}_0^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta}$. Với phép dời của một chuỗi có các khối lượng $m_i$ trên đường chéo của $\mathsf{M}$, nó là một bội cố định của $\sum_i m_i\dot\eta_i$, tức động lượng toàn phần. Với phép quay, nó là mômen động lượng. Đối xứng làm tần số bằng không chính là đối xứng mà @sec:noe-translations và @sec:noe-rotations đã gắn với một động lượng bảo toàn.

Mọi mode khác đều trực giao với mode không theo trọng số $\mathsf{M}$. Với phép dời của một chuỗi, điều này viết thành $\sum_i m_ib_i = 0$, nên trong mỗi dao động khối tâm đứng yên. Sáu mode không của một phân tử được tách ra theo cách này. Theo dõi riêng khối tâm và hướng của phân tử, khi đó các dao động nằm trong $3N - 6$ tọa độ còn lại.

## Con lắc trên một xe tự do

Một mode không có thể chia trạng thái ban đầu với một dao động. Trường hợp đơn giản nhất là một xe lăn tự do trên một đường ray nằm ngang. Không có gì đẩy xe dọc theo đường ray, và $U$ không phụ thuộc vào vị trí của xe.

::: example ex:sml-cart (Con lắc trên một xe tự do)
*Bài toán.* Một xe khối lượng $M = \qty{0.50}{kg}$ lăn không ma sát trên một đường ray nằm ngang. Từ xe treo một quả nặng $m = \qty{0.20}{kg}$ trên một thanh nhẹ dài $l = \qty{0.50}{m}$. Tìm các mode, với $g = \qty{9.81}{m/s^2}$. Xe và quả nặng đang đứng yên thì một cú búng truyền cho xe vận tốc \qty{0.20}{m/s} và để quả nặng đứng yên. Tìm chuyển động trôi, dao động lắc và tỉ phần năng lượng của mỗi mode.

*Lời giải.* Dùng vị trí $x$ của xe và góc $\theta$ của thanh. Quả nặng ở $(x + l\sin\theta, -l\cos\theta)$, nên
$$ K = \tfrac12(M + m)\dot x^2 + ml\cos\theta\,\dot x\dot\theta + \tfrac12 ml^2\dot\theta^2 , \qquad U = -mgl\cos\theta . $$
Tại vị trí cân bằng $\theta = 0$, ma trận khối lượng có các hàng $(M + m, ml)$ và $(ml, ml^2)$. Phần tử duy nhất của $\mathsf{K}$ là $mgl$, ở hàng thứ hai và cột thứ hai, vì $x$ không có mặt trong $U$. Khi đó
$$ \det(\mathsf{K} - \omega^2\mathsf{M}) = -\omega^2\left[(M + m)\,mgl - \omega^2 Mml^2\right] = 0 , \qquad \omega^2 = \frac{g}{l}\left(1 + \frac{m}{M}\right) , $$ {#eq:sml-cart}
ngoài nghiệm $\omega = 0$. Ở đây $\omega^2 = (\qty{19.62}{s^-2})(1{,}40) = \qty{27.47}{s^-2}$, nên $\omega = \qty{5.24}{rad/s}$, so với \qty{4.43}{rad/s} của con lắc có điểm treo cố định.

Mode không có dạng $(1, 0)$: xe và quả nặng cùng trượt đi, còn thanh treo thẳng đứng. Dao động lắc trực giao với nó theo trọng số $\mathsf{M}$, nên $(M + m)b_1 + ml\,b_2 = 0$. Dạng của nó là $(-ml/(M + m), 1) = (\qty{-0.143}{m}, 1)$. Với mỗi radian lắc, xe dời \qty{0.143}{m} về một phía và quả nặng dời $l - \qty{0.143}{m} = \qty{0.357}{m}$ về phía kia. Tỉ số của chúng là $-m/M = -0{,}40$, và khối tâm đứng yên.

Sau cú búng, $\dot x = \qty{0.20}{m/s}$, và để quả nặng đứng yên cần $\dot x + l\dot\theta = 0$, nên $\dot\theta = \qty{-0.40}{rad/s}$. Động lượng toàn phần là $M\times\qty{0.20}{m/s} = \qty{0.10}{kg.m/s}$, và tốc độ trôi là $V = \qty{0.10}{kg.m/s}/(M + m) = \qty{0.143}{m/s}$. Trong mode không, $\dot\theta = 0$, nên dao động lắc nhận toàn bộ $\dot\theta$, với biên độ $(\qty{0.40}{rad/s})/\omega = \qty{0.0763}{rad}$, tức $4{,}4^\circ$. Khi đó
$$ \theta = -0.0763\sin\omega t , \qquad x = Vt + \qty{1.09}{cm}\,\sin\omega t . $$
Năng lượng của cú búng là $\tfrac12 M(\qty{0.20}{m/s})^2 = \qty{10.0}{mJ}$. Chuyển động trôi giữ $\tfrac12(M + m)V^2 = \qty{7.14}{mJ}$, tức 71,4 phần trăm, và dao động lắc giữ \qty{2.86}{mJ} còn lại.

*Kiểm tra.* Với xe nặng, $M \gg m$, @eq:sml-cart cho lại $\omega^2 = g/l$, và dạng của dao động lắc không có chuyển động của xe. Tốc độ của xe dao động giữa $V - \qty{0.057}{m/s} = \qty{0.086}{m/s}$ và $V + \qty{0.057}{m/s} = \qty{0.200}{m/s}$, tức tốc độ của cú búng.
:::

::: figure fig:sml-cart {fig=m3-06-cart width=1}
Xe và con lắc của @ex:sml-cart. (a) Hai mode. Xe và quả nặng cùng trượt đi với tần số bằng không, còn quả nặng lắc ngược chiều xe với tần số góc \qty{5.24}{rad/s}. Khi đó xe dời một quãng bằng 0,4 lần quãng của quả nặng. (b) Tốc độ của xe trong \qty{3}{s} sau cú búng. Nó dao động giữa 0,086 và \qty{0.200}{m/s} quanh tốc độ đều \qty{0.143}{m/s} của khối tâm (nét đứt), và không bao giờ dừng.
:::

@fig:sml-cart (b) cho thấy kết quả. Xe lúc lao nhanh lúc chậm lại, nhưng không bao giờ dừng hay quay đầu, và khối tâm chuyển động đều. Dao động lắc không làm thay đổi được chuyển động trôi, và chuyển động trôi không làm thay đổi được dao động lắc. Bảy phần mười năng lượng của cú búng đi vào một chuyển động hoàn toàn không dao động. Một phân tử bị một phân tử khác va vào cũng vậy. Phần lớn năng lượng của cú va có thể đi vào chuyển động của cả phân tử, và chỉ phần còn lại làm nó rung.

::: check chk:sml-zero-modes
1. Hai hạt cườm trượt không ma sát trên một vòng nằm ngang cố định, nối với nhau bằng một lò xo nằm dọc theo vòng. Có bao nhiêu mode không, và mỗi mode bảo toàn đại lượng nào?
2. Một phân tử tự do gồm hai nguyên tử trên một đường thẳng có $m_1$ và $m_2$ trên đường chéo của $\mathsf{M}$. Ma trận $\mathsf{K}$ của nó có các hàng $(k, -k)$ và $(-k, k)$. Tìm mode không và tần số còn lại của nó.
3. Vì sao cột thứ nhất của $\mathsf{K}$ bằng không trong @ex:sml-cart?
4. Phép gần đúng của @sec:sml-linearize bỏ mọi số hạng bậc cao hơn hai. Vì sao chuyển động trôi của một mode không chẳng làm hỏng nó, dù độ lệch tăng không giới hạn?
:::
