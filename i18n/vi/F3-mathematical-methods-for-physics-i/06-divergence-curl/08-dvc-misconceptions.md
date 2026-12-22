---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/08-dvc-misconceptions.md
source_hash: "56fb1bbf"
translator: agent
reviewed_by: ""
---

Bạn có thể tính divergence và rôta không sai chỗ nào mà vẫn mắc một trong sáu quan niệm sai dưới đây. Mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:dvc-curved-curl (Đường sức cong thì trường có rôta)
Các đường dòng của dòng xoáy @eq:dvc-vortex là những đường tròn, nhưng rôta của nó bằng không tại mọi điểm ngoài trục. Một bánh xe cánh gạt trôi theo dòng xoáy giữ nguyên hướng suốt đường đi (@fig:dvc-paddles b). Độ cong của các đường dòng làm bánh xe quay theo một chiều. Càng ra ngoài tốc độ càng giảm, và điều này làm bánh xe quay theo chiều ngược lại. Trong dòng xoáy hai phần này triệt tiêu nhau (@fig:dvc-misc-two-parts a, @sec:dvc-examples). Từ trường bên ngoài một dây dẫn có đúng dạng của dòng xoáy đó, và nó không có rôta ở nơi không có dòng điện chạy qua (@ex:dvc-wire).
:::

::: misconception mis:dvc-straight-curl (Đường sức thẳng thì trường không có rôta)
Mật ong trong @ex:dvc-shear chảy theo những đường thẳng, nhưng rôta của nó bằng \qty{-2.5}{s^{-1}} ở mọi nơi: một hạt cườm trong mật ong quay một vòng mất \qty{5.03}{s}. Con sông trong @ex:dvc-river cũng chảy thẳng, và một bánh xe ở gần bờ quay một vòng mất \qty{41.9}{s}. Bánh xe quay vì tốc độ ở hai bên nó khác nhau, không phải vì hình dạng của các đường dòng (@sec:dvc-turning, @fig:dvc-misc-two-parts c).
:::

::: misconception mis:dvc-weaker-div (Trường yếu dần thì divergence âm)
Divergence là tổng các độ thay đổi của mỗi thành phần dọc theo trục của chính nó. Một trường có thể yếu dần dọc theo các mũi tên và đồng thời tỏa ra hai bên, và hai sự thay đổi này có thể triệt tiêu nhau. Lớp nước mỏng của @eq:dvc-sheet-source chậm dần theo $1/r$ khi ra xa tia nước, nhưng divergence của nó bằng không (@fig:dvc-point-source b). Trên trục của một nam châm, trường giảm từ \qty{0.80}{mT} ở \qty{5.0}{cm} xuống \qty{0.10}{mT} ở \qty{10}{cm}, và số hạng \qty{-0.048}{T/m} dọc theo trục bị triệt tiêu bởi hai số hạng \qty{0.024}{T/m} theo phương ngang (@ex:dvc-dipole). Trong @lab:dvc-magnet-map, dọc theo $x$ trường yếu dần \qty{15.6}{\mu T/cm}. Divergence là \qty{-2.0(14)}{\mu T/cm}, và sai số của lưới cùng sai số của các số đọc giải thích được giá trị này.
:::

::: misconception mis:dvc-zero-field (Ở nơi trường bằng không thì divergence bằng không)
Divergence phụ thuộc vào cách trường thay đổi quanh một điểm, không phụ thuộc vào giá trị của nó tại điểm đó (@sec:dvc-sources). Tại tâm của đám khí trong @ex:dvc-cloud, vận tốc $c\,\mathbf{r}$ bằng không, và divergence là $3c = \qty{1.5}{s^{-1}}$, giống như ở mọi nơi khác trong đám khí. Điều ngược lại cũng sai: một dòng chảy đều có thể nhanh ở mọi nơi mà không có divergence ở đâu cả. Rôta cũng vậy. Trên trục của một chuyển động quay như vật rắn, không có gì chuyển động, nhưng rôta ở đó vẫn như ở mọi nơi khác (@ex:dvc-rigid).
:::

::: misconception mis:dvc-turning-lines (Rôta là độ cong của các đường sức)
Rôta có hai phần, và độ cong của các đường chỉ là một trong hai. Xét một dòng chảy trong mặt phẳng, tại một điểm có tốc độ $v$ khác không. Lấy $x$ dọc theo dòng chảy và $y$ vuông góc với nó, về bên trái. Giả sử đường dòng cong về bên trái với bán kính $R$. Trên độ dài $\mathrm{d}x$, hướng của dòng chảy quay một góc $\mathrm{d}x/R$, nên $v_y$ tăng từ không theo $v\,x/R$ và $\partial v_y/\partial x = v/R$. Theo phương vuông góc với đường dòng, $\partial v_x/\partial y$ là độ thay đổi của tốc độ theo khoảng cách $n$ về bên trái. Theo @eq:dvc-curl-z,
$$ (\nabla \times \mathbf{v})_z = \frac{v}{R} - \frac{\partial v}{\partial n} , $$ {#eq:dvc-two-parts}
với $R$ âm nếu đường dòng cong về bên phải. Trong dòng xoáy hai phần triệt tiêu nhau, trong một chuyển động quay như vật rắn chúng cộng lại thành $2\Omega$, và trong một dòng trượt chỉ còn phần thứ hai (@sec:dvc-examples, @fig:dvc-misc-two-parts). Vậy một dòng chảy có đường dòng cong chỉ không có rôta khi tốc độ tăng dần về phía trong của chỗ cong, với độ biến thiên $v/R$.
:::

::: figure fig:dvc-misc-two-parts {fig=f3-06-misc-two-parts width=1}
Ba dòng chảy, mỗi dòng vẽ ba đường dòng, các mũi tên có độ dài tỉ lệ với tốc độ, và một bánh xe cánh gạt trên đường ở giữa. (a) Dòng xoáy của @eq:dvc-vortex: $v/R$ và $-\partial v/\partial n$ triệt tiêu nhau, và bánh xe đứng yên. (b) Một chuyển động quay như vật rắn: hai phần bằng nhau và cộng lại, và bánh xe quay ngược chiều kim đồng hồ. (c) Một dòng trượt dọc theo những đường thẳng: chỉ còn $-\partial v/\partial n$, và bánh xe quay theo chiều kim đồng hồ.
:::

::: misconception mis:dvc-north-source (Nam châm có một nguồn ở cực bắc)
Các đường sức của $\mathbf{B}$ đi ra từ đầu bắc của nam châm, nhưng chúng không bắt đầu ở đó. Chúng đi xuyên qua nam châm từ đầu nam tới (@fig:dvc-dipole a). Hãy đặt một cái hộp nhỏ bao quanh đầu bắc. Số đường đi vào qua các mặt nằm trong nam châm bằng số đường đi ra qua các mặt nằm bên ngoài (@fig:dvc-dipole b), và $\nabla \cdot \mathbf{B} = 0$ ở mọi nơi, kể cả bên trong nam châm (@eq:dvc-div-b). Bên ngoài nam châm, @lab:dvc-magnet-map không tìm thấy trên lưới divergence nào vượt quá các sai số. Cực bắc là nơi các đường rời khỏi nam châm, không phải nơi chúng bắt đầu.
:::
