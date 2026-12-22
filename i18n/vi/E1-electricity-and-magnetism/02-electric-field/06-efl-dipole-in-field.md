---
title: Lưỡng cực trong điện trường
source: content/E1-electricity-and-magnetism/02-electric-field/06-efl-dipole-in-field.md
source_hash: "23ceca90"
translator: agent:e1ch02
reviewed_by: ""
---

Kim la bàn quay về hướng bắc, nhưng nó không chạy về hướng bắc. Một lưỡng cực điện trong điện trường đều cũng vậy. Tổng điện tích của nó bằng không, nên hợp lực của điện trường lên nó bằng không: lực $q\mathbf{E}$ lên $+q$ và lực $-q\mathbf{E}$ lên $-q$ triệt tiêu nhau. Nhưng hai lực đặt tại hai điểm khác nhau, và chúng làm lưỡng cực quay.

## Mômen lực

::: derivation der:efl-dipole-torque (Mômen lực lên lưỡng cực)
Cho $\mathbf{p}$ hợp góc $\theta$ với điện trường đều $\mathbf{E}$ (@fig:efl-dipole-torque, a). Lấy [mômen lực]{.idx sub="tác dụng lên lưỡng cực"} đối với tâm của lưỡng cực. Mỗi điện tích ở cách tâm $d/2$, và mỗi lực có độ lớn $qE$ và cánh tay đòn $(d/2)\sin\theta$. Hai mômen lực làm lưỡng cực quay cùng một chiều, nên mômen lực tổng có độ lớn
$$ \tau = 2\,qE\,\frac{d}{2}\sin\theta = pE\sin\theta . $$
Dưới dạng vectơ, với tích có hướng của M1, Chương 8,
$$ \boldsymbol{\tau} = \mathbf{p} \times \mathbf{E} . $$ {#eq:efl-dipole-torque}
:::

::: lean der:efl-dipole-torque
Lean kiểm tra phép suy ra này với mọi $q$, $d$, $E$ và $\theta$ thực. Nó chỉ ra rằng $2qE(d/2)\sin\theta = pE\sin\theta$, với $p = qd$. Nó cũng dùng tích có hướng của Mathlib cho các vectơ ba thành phần. Điện tích $q$ tại $(d/2)\mathbf{u}$ chịu lực $q\mathbf{E}$, và điện tích $-q$ tại $-(d/2)\mathbf{u}$ chịu lực $-q\mathbf{E}$. Lean chỉ ra rằng mômen lực tổng của hai điện tích là $qd\,\mathbf{u} \times \mathbf{E}$, với mọi vectơ $\mathbf{u}$ và $\mathbf{E}$. Với $\mathbf{p} = qd\,\mathbf{u}$, đây là @eq:efl-dipole-torque. Với $\mathbf{p}$ hợp góc $\theta$ với $\mathbf{E}$ trong mặt phẳng $xy$, nó cũng chỉ ra rằng $\mathbf{p} \times \mathbf{E}$ chỉ có thành phần $z$, bằng $-pE\sin\theta$.
:::

Mômen lực quay $\mathbf{p}$ về phía $\mathbf{E}$. Nó bằng không khi $\mathbf{p}$ cùng chiều $\mathbf{E}$ ($\theta = 0$) và khi $\mathbf{p}$ ngược chiều $\mathbf{E}$ ($\theta = 180^\circ$), và lớn nhất, bằng $pE$, khi chúng vuông góc.

## Năng lượng

Để quay lưỡng cực ngược với mômen lực từ $\theta_1$ đến $\theta_2$, bạn thực hiện công $\int_{\theta_1}^{\theta_2} pE\sin\theta\,\mathrm{d}\theta = pE(\cos\theta_1 - \cos\theta_2)$. Công này được tích trữ dưới dạng [thế năng]{.idx sub="của lưỡng cực"}. Chọn $U = 0$ tại $\theta = 90^\circ$. Khi đó
$$ U = -pE\cos\theta = -\mathbf{p}\cdot\mathbf{E} . $$ {#eq:efl-dipole-energy}
Năng lượng thấp nhất, bằng $-pE$, khi $\mathbf{p}$ cùng chiều $\mathbf{E}$: vị trí này bền. Nó cao nhất, bằng $+pE$, khi $\mathbf{p}$ ngược chiều $\mathbf{E}$: vị trí này không bền, như một cây bút chì dựng trên đầu nhọn (@fig:efl-dipole-torque, b). Để quay lưỡng cực từ vị trí bền sang vị trí không bền cần công $2pE$.

::: figure fig:efl-dipole-torque {fig=e1-02-dipole-torque width=0.8}
(a) Một lưỡng cực hợp góc $\theta$ với điện trường đều. Các lực $q\mathbf{E}$ và $-q\mathbf{E}$ triệt tiêu nhau, nhưng chúng tạo ra một mômen lực quay $\mathbf{p}$ về phía $\mathbf{E}$. (b) Năng lượng $U = -pE\cos\theta$, theo đơn vị $pE$. Nó thấp nhất khi $\mathbf{p}$ cùng chiều $\mathbf{E}$ và cao nhất khi $\mathbf{p}$ ngược chiều $\mathbf{E}$, cao hơn $2pE$.
:::

::: example ex:efl-water-torque (Phân tử nước trong điện trường 100 000 N/C)
Một phân tử nước, $p = \qty{6.19e-30}{C m}$, ở trong điện trường $\qty{1.0e5}{N/C}$. Tìm mômen lực lớn nhất lên nó và công để quay nó từ cùng chiều điện trường sang ngược chiều. So sánh công này với năng lượng $k_B T = \qty{4.1e-21}{J}$ của chuyển động hỗn loạn của một phân tử ở nhiệt độ phòng.

Mômen lực lớn nhất là $pE = 6{,}19 \times 10^{-30} \times \qty{1.0e5}{N m} = \qty{6.2e-25}{N m}$. Công là $2pE = \qty{1.2e-24}{J}$, bằng $3{,}0 \times 10^{-4}\,k_B T$. Va chạm làm các phân tử quay hỗn loạn, mạnh hơn tác dụng của điện trường hàng nghìn lần. Vì vậy điện trường chỉ sắp xếp các phân tử trong một cốc nước một chút: tính trung bình, một phần nhỏ của mỗi lưỡng cực hướng theo điện trường. Ngay cả ở điện trường đánh thủng của không khí, $\qty{3e6}{N/C}$, công $2pE$ nhỏ hơn 1 % của $k_B T$. Chương 5 cho thấy sự sắp xếp nhỏ này làm thay đổi điện trường bên trong vật chất như thế nào.
:::

## Lực trong điện trường không đều

Trong [điện trường không đều]{.idx key="điện trường không đều!lưỡng cực trong"}, hai lực lên lưỡng cực không triệt tiêu nhau. Xét một lưỡng cực nằm dọc theo một điện trường mạnh dần theo một hướng, như gần điện tích $Q$ của @fig:efl-dipole-nonuniform. Đầu của lưỡng cực gần $Q$ hơn ở trong điện trường mạnh hơn, nên lực lên nó lớn hơn. Nếu $\mathbf{p}$ cùng chiều $\mathbf{E}$, lực tổng hợp hướng về phía điện trường mạnh hơn. Với một lưỡng cực dọc theo trục $z$, hai điện tích tại $z$ và $z + d$ chịu các lực $-qE(z)$ và $qE(z + d)$, và với $d$ nhỏ
$$ F_z = q\left[E(z + d) - E(z)\right] \approx p\,\frac{\mathrm{d}E}{\mathrm{d}z} . $$ {#eq:efl-dipole-force}

::: figure fig:efl-dipole-nonuniform {fig=e1-02-dipole-nonuniform width=0.8}
Một lưỡng cực trong điện trường của một điện tích dương $Q$, với $\mathbf{p}$ cùng chiều $\mathbf{E}$. Lực hút $F_-$ lên điện tích gần hơn lớn hơn lực đẩy $F_+$ lên điện tích xa hơn, nên lực tổng hợp hướng về phía điện trường mạnh hơn.
:::

Điện trường quay lưỡng cực theo phương của nó rồi kéo lưỡng cực về phía điện trường mạnh hơn. Đây là lí do một chiếc lược tích điện hút được các mẩu giấy và làm cong một dòng nước nhỏ: điện trường trước hết sắp xếp hoặc tạo ra các lưỡng cực, rồi kéo chúng. Gần một ion, điện trường mạnh và thay đổi nhanh. Một ion natri $\mathrm{Na}^+$ cách một phân tử nước \qty{0.50}{nm} tạo ra ở đó điện trường $ke/r^2 = \qty{5.8e9}{N/C}$, và năng lượng $pE = \qty{3.6e-20}{J}$ bằng khoảng 9 lần $k_B T$. Ở đây điện trường thắng các va chạm: trong nước, mỗi ion giữ quanh nó một lớp vỏ gồm các phân tử quay về phía nó. Lớp vỏ này là một lí do khiến muối tan trong nước.

[Lò vi sóng]{.idx key="lò vi sóng"} dùng mômen lực này. Điện trường của nó dao động qua lại $2{,}45 \times 10^9$ lần mỗi giây, và các lưỡng cực nước trong thức ăn cố quay theo. Chúng va vào các phân tử bên cạnh khi quay, và năng lượng của điện trường biến thành nhiệt. Chương 13 mô tả sóng trong lò.

::: check chk:efl-dipole-in-field
1. Lực tổng hợp lên một lưỡng cực trong điện trường đều bằng bao nhiêu? Mômen lực bằng bao nhiêu khi $\mathbf{p}$ cùng chiều $\mathbf{E}$?
2. Một lưỡng cực có $p = \qty{2.0e-12}{C m}$ hợp góc $30^\circ$ với điện trường $\qty{5.0e4}{N/C}$. Tìm mômen lực và năng lượng.
3. Một mẩu giấy trung hòa bị hút về phía một quả bóng bay tích điện, nhưng không bị hút về phía giữa một bản phẳng rộng tích điện. Tại sao?
:::
