---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/08-dvc-misconceptions.md
source_hash: "23b34595"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về divergence và rôta là phổ biến, cả ở những sinh viên biết tính cả hai. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:dvc-curved-curl (Một trường có đường cong thì có rôta)
Các đường của dòng xoáy @eq:dvc-vortex là những đường tròn, và rôta của nó bằng không tại mọi điểm ngoài trục. Một bánh xe cánh gạt được mang đi quanh dòng xoáy giữ nguyên hướng của nó suốt đường đi (@fig:dvc-paddles b). Độ cong của các đường làm bánh xe quay theo một chiều, nhưng tốc độ giảm ra phía ngoài làm nó quay ngược lại, và trong dòng xoáy hai phần này triệt tiêu nhau (@fig:dvc-misc-two-parts a, @sec:dvc-examples). Từ trường bên ngoài một dây dẫn là một dòng xoáy như thế, và nó không có rôta ở nơi không có dòng điện chạy qua (@ex:dvc-wire).
:::

::: misconception mis:dvc-straight-curl (Một trường có đường thẳng thì không có rôta)
Mật ong trong @ex:dvc-shear chảy dọc theo những đường thẳng, và rôta của nó bằng \qty{-2.5}{s^{-1}} ở mọi nơi: một hạt cườm trong đó quay một vòng mất \qty{5.03}{s}. Dòng chảy của con sông trong @ex:dvc-river cũng thẳng, và một bánh xe gần bờ của nó quay một vòng mất \qty{41.9}{s}. Một bánh xe cảm nhận hiệu tốc độ ngang qua nó, không phải hình dạng của các đường (@sec:dvc-turning, @fig:dvc-misc-two-parts c).
:::

::: misconception mis:dvc-weaker-div (Một trường yếu dần thì có divergence âm)
Divergence cộng sự thay đổi của mỗi thành phần dọc theo trục của chính nó, và một trường yếu đi dọc theo các mũi tên của nó có thể loe ra hai bên đúng bấy nhiêu. Lớp nước mỏng của @eq:dvc-sheet-source chậm lại theo $1/r$ khi ra xa tia nước, và divergence của nó bằng không (@fig:dvc-point-source b). Trên trục của một nam châm, trường giảm từ \qty{0.80}{mT} ở \qty{5.0}{cm} xuống \qty{0.10}{mT} ở \qty{10}{cm}, và số hạng \qty{-0.048}{T/m} dọc theo trục bị triệt tiêu bởi hai số hạng \qty{0.024}{T/m} theo phương ngang (@ex:dvc-dipole). Trong @lab:dvc-magnet-map, trường yếu đi dọc theo $x$ với tốc độ \qty{15.6}{\mu T/cm}, và divergence là \qty{-2.0(14)}{\mu T/cm}, không hơn sai số của lưới.
:::

::: misconception mis:dvc-zero-field (Divergence bằng không ở nơi trường bằng không)
Divergence phụ thuộc vào cách trường thay đổi quanh một điểm, không phụ thuộc vào giá trị của nó tại điểm đó (@sec:dvc-sources). Tại tâm của đám khí trong @ex:dvc-cloud, vận tốc $c\,\mathbf{r}$ bằng không, và divergence là $3c = \qty{1.5}{s^{-1}}$, giống như ở mọi nơi khác trong đám khí. Điều ngược lại cũng sai: một dòng chảy đều thì nhanh ở mọi nơi mà không có divergence ở đâu cả. Rôta cũng vậy: một chuyển động quay như vật rắn có rôta trên trục của nó, nơi nó không chuyển động (@ex:dvc-rigid).
:::

::: misconception mis:dvc-turning-lines (Rôta là sự quay của các đường sức)
Rôta có hai phần, và độ cong của các đường chỉ là một trong hai. Tại một điểm của một dòng chảy trong mặt phẳng nơi tốc độ $v$ khác không, lấy $x$ dọc theo dòng chảy và $y$ ngang qua nó, về bên trái. Dọc theo một đường cong về bên trái với bán kính $R$, hướng của dòng chảy quay một góc $\mathrm{d}x/R$ trên độ dài $\mathrm{d}x$, nên $v_y$ tăng từ không như $v\,x/R$ và $\partial v_y/\partial x = v/R$. Ngang qua đường, $\partial v_x/\partial y$ là sự thay đổi của tốc độ theo khoảng cách $n$ về bên trái. Theo @eq:dvc-curl-z,
$$ (\nabla \times \mathbf{v})_z = \frac{v}{R} - \frac{\partial v}{\partial n} , $$ {#eq:dvc-two-parts}
với $R$ âm cho một đường cong về bên phải. Trong dòng xoáy hai phần triệt tiêu nhau, trong một chuyển động quay như vật rắn chúng cộng lại thành $2\Omega$, và trong một dòng trượt chỉ còn phần thứ hai (@sec:dvc-examples, @fig:dvc-misc-two-parts). Các đường cong về bên trái chỉ không có rôta ở nơi tốc độ tăng về phía trong của chỗ cong với tốc độ $v/R$.
:::

::: figure fig:dvc-misc-two-parts {fig=f3-06-misc-two-parts width=1}
Ba dòng chảy, mỗi dòng với ba đường của nó, các mũi tên dài bằng tốc độ và một bánh xe cánh gạt trên đường ở giữa. (a) Dòng xoáy của @eq:dvc-vortex: $v/R$ và $-\partial v/\partial n$ triệt tiêu nhau, và bánh xe đứng yên. (b) Một chuyển động quay như vật rắn: hai phần bằng nhau và cộng lại, và bánh xe quay ngược chiều kim đồng hồ. (c) Một dòng trượt dọc theo những đường thẳng: chỉ còn $-\partial v/\partial n$, và bánh xe quay theo chiều kim đồng hồ.
:::

::: misconception mis:dvc-north-source (Một nam châm có một nguồn ở cực bắc của nó)
Các đường của $\mathbf{B}$ rời khỏi đầu bắc của một nam châm, nhưng chúng không bắt đầu ở đó: chúng chạy ngược về qua nam châm từ đầu nam của nó (@fig:dvc-dipole a). Một cái hộp nhỏ ở đầu bắc có số đường đi vào qua các mặt nằm trong nam châm bằng số đường đi ra qua các mặt nằm bên ngoài (@fig:dvc-dipole b), và $\nabla \cdot \mathbf{B} = 0$ ở mọi nơi, kể cả bên trong nam châm (@eq:dvc-div-b). Bên ngoài nam châm, @lab:dvc-magnet-map không thấy divergence nào trên lưới của nó vượt quá các sai số. Cực bắc là nơi các đường rời khỏi nam châm, không phải nơi chúng bắt đầu.
:::
