---
title: Tóm tắt
source: content/M1-mechanics/13-accelerated-frames/summary.md
source_hash: "a93f6e3d"
translator: agent:m1ch13
reviewed_by: ""
---

- Lực quán tính. Trong một hệ quy chiếu chuyển động với gia tốc $\mathbf{A}$ và không quay, định luật II Newton đúng nếu ta thêm lực quán tính $-m\mathbf{A}$ vào các lực thật: $m\mathbf{a}' = \mathbf{F} - m\mathbf{A}$ (@eq:linear-inertial-force). Không vật nào tác dụng lực quán tính, và nó không có phản lực. Một quai treo trong xe buýt phanh với gia tốc $A$ treo nghiêng góc $\tan\theta = A/g$ (@eq:bus-tilt), tức 17,0 độ khi $A = 3{,}0\ \mathrm{m/s^2}$.
- Gia tốc kế. Gia tốc kế đo $\mathbf{a} - \mathbf{g}$, gia tốc riêng (@eq:accelerometer). Khi nằm yên trên bàn, nó chỉ $g$ hướng lên. Khi rơi tự do, nó chỉ số không, và một điện thoại trên ISS cũng vậy, dù ở đó trọng lực bằng 88 phần trăm giá trị ở mặt đất.
- Nguyên lí tương đương. Lực quán tính và trọng lực đều tỉ lệ với khối lượng. Vì thế, gần một điểm, không thí nghiệm nào phân biệt được một trường hấp dẫn đều với gia tốc của hệ quy chiếu, và một hệ quy chiếu rơi tự do là quán tính ở đó (@def:equivalence-principle). Nguyên lí tương đương yếu nói rằng mọi vật rơi với cùng một gia tốc. MICROSCOPE tìm được $\eta = (-1{,}5 \pm 2{,}7) \times 10^{-15}$ cho titan và platin (@law:weak-equivalence, @xp:microscope).
- Thủy triều. Một hệ quy chiếu rơi tự do chỉ khử được trọng lực tại một điểm. Phần còn lại là gia tốc thủy triều $\mathbf{a}_\text{tid} = (GM/d^3)\left[3(\mathbf{r}\cdot\hat{\mathbf{d}})\hat{\mathbf{d}} - \mathbf{r}\right]$ (@eq:tidal-acceleration). Nó kéo giãn dọc theo đường nối tới vật và ép lại theo phương vuông góc. Tại Trái Đất, Mặt Trăng gây ra $1{,}10 \times 10^{-6}\ \mathrm{m/s^2}$, gấp 2,18 lần giá trị của Mặt Trời.
- Các chỗ phồng và các pha. Thủy triều cân bằng có hai chỗ phồng, với độ lớn triều 0,538 m cho Mặt Trăng (@eq:equilibrium-tide). Nước lớn đến sau mỗi 12,42 h. Triều cường lúc trăng non và trăng tròn, triều kém lúc trăng thượng huyền và hạ huyền, suy ra từ tổng và hiệu của các chỗ phồng do Mặt Trăng và Mặt Trời. Một trạm đo thủy triều thật cho thấy các chu kì này, nhưng độ cao và phần của Mặt Trời phụ thuộc vào động lực học của đại dương.
- Đạo hàm trong hệ quy chiếu quay. Với mọi vectơ, $(\mathrm{d}\mathbf{Q}/\mathrm{d}t)_S = (\mathrm{d}\mathbf{Q}/\mathrm{d}t)_{S'} + \boldsymbol{\Omega} \times \mathbf{Q}$ (@eq:rotating-derivative). Dùng nó hai lần, ta được $\mathbf{a} = \mathbf{a}' + 2\boldsymbol{\Omega} \times \mathbf{v}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) + \dot{\boldsymbol{\Omega}} \times \mathbf{r}$ (@eq:rotating-acceleration).
- Ba lực quán tính. Trong một hệ quy chiếu quay, $m\mathbf{a}' = \mathbf{F} - 2m\boldsymbol{\Omega} \times \mathbf{v}' - m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) - m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$ (@eq:rotating-newton). Lực Coriolis chỉ tác dụng lên vật chuyển động trong hệ quy chiếu. Nó vuông góc với vận tốc và không sinh công. Lực quán tính li tâm hướng ra xa trục, có độ lớn $m\Omega^2\rho$. Lực Euler chỉ tác dụng khi tốc độ quay thay đổi. Một đường đi thẳng trong hệ quy chiếu mặt đất là một đường cong trong hệ quy chiếu quay.

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $\mathbf{A}$ | gia tốc của một hệ quy chiếu không quay | m/s² | @sec:inertial-force |
| $\mathbf{r}'$, $\mathbf{v}'$, $\mathbf{a}'$ | vị trí, vận tốc và gia tốc trong hệ quy chiếu chuyển động | m, m/s, m/s² | @sec:inertial-force |
| $-m\mathbf{A}$ | lực quán tính của một hệ quy chiếu có gia tốc trên đường thẳng | N | @sec:inertial-force |
| $\mathbf{a} - \mathbf{g}$ | gia tốc riêng, số chỉ của gia tốc kế | m/s² | @sec:accelerometer |
| $\eta$ | tham số Eötvös, hiệu tương đối của hai gia tốc rơi tự do | | @sec:eotvos-tests |
| $\mathbf{a}_\text{tid}$ | gia tốc thủy triều | m/s² | @sec:tidal-acceleration |
| $H$ | độ cao của thủy triều cân bằng dưới Mặt Trăng hay Mặt Trời | m | @sec:two-bulges |
| $\boldsymbol{\Omega}$ | vận tốc góc của một hệ quy chiếu quay | rad/s | @sec:rotating-derivative |
| $\rho$ | khoảng cách tới trục quay | m | @sec:three-forces |
| $-2m\boldsymbol{\Omega} \times \mathbf{v}'$ | lực Coriolis | N | @sec:three-forces |
| $-m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r})$ | lực quán tính li tâm, có độ lớn $m\Omega^2\rho$ | N | @sec:three-forces |
| $-m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$ | lực Euler | N | @sec:three-forces |
