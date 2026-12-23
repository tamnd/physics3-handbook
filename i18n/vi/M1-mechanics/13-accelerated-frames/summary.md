---
title: Tóm tắt
source: content/M1-mechanics/13-accelerated-frames/summary.md
source_hash: "f2e3aa5b"
translator: agent:m1ch13
reviewed_by: ""
---

@fig:summary-frames vẽ ba loại hệ quy chiếu có gia tốc của chương này.

::: figure fig:summary-frames {fig=m1-13-summary-frames width=1}
Ba loại hệ quy chiếu có gia tốc. (a) Một hệ quy chiếu chuyển động thẳng với gia tốc $\mathbf{A}$: mỗi vật chịu lực quán tính $-m\mathbf{A}$, và một con lắc treo dọc theo $\mathbf{g} - \mathbf{A}$. (b) Một hệ quy chiếu rơi tự do: lực quán tính triệt tiêu trọng lực tại tâm, và chỉ còn lại gia tốc thủy triều, hướng ra ngoài dọc theo đường nối tới vật hút và hướng vào trong theo phương vuông góc với đường đó. (c) Một hệ quy chiếu quay với $\boldsymbol{\Omega}$: lực quán tính li tâm hướng ra xa trục, và lực Coriolis vuông góc với vận tốc $\mathbf{v}'$, về bên phải của nó khi hệ quay ngược chiều kim đồng hồ.
:::

- Lực quán tính. Trong một hệ quy chiếu chuyển động với gia tốc $\mathbf{A}$ và không quay, định luật 2 Newton đúng nếu ta thêm lực quán tính $-m\mathbf{A}$ vào các lực thật: $m\mathbf{a}' = \mathbf{F} - m\mathbf{A}$ (@eq:linear-inertial-force). Không vật nào tác dụng lực quán tính, và nó không có phản lực. Một quai treo trong xe buýt phanh với gia tốc $A$ treo nghiêng góc $\tan\theta = A/g$ (@eq:bus-tilt), tức 17,0 độ khi $A = 3{,}0\ \mathrm{m/s^2}$.
- Gia tốc kế. Gia tốc kế đo $\mathbf{a} - \mathbf{g}$, gia tốc riêng (@eq:accelerometer). Khi nằm yên trên bàn, nó chỉ $g$ hướng lên. Khi rơi tự do, nó chỉ số không, và một điện thoại trên ISS cũng vậy, dù ở đó trọng lực bằng 88 phần trăm giá trị ở mặt đất.
- Nguyên lí tương đương. Lực quán tính và trọng lực đều tỉ lệ với khối lượng. Vì thế, gần một điểm, không thí nghiệm nào phân biệt được một trường hấp dẫn đều với gia tốc của hệ quy chiếu, và một hệ quy chiếu rơi tự do là quán tính ở đó (@def:equivalence-principle). Nguyên lí tương đương yếu nói rằng mọi vật rơi với cùng một gia tốc. MICROSCOPE tìm được $\eta = (-1{,}5 \pm 2{,}7) \times 10^{-15}$ cho titan và bạch kim (@law:weak-equivalence, @xp:microscope).
- Thủy triều. Một hệ quy chiếu rơi tự do chỉ khử được trọng lực tại một điểm. Phần còn lại là gia tốc thủy triều $\mathbf{a}_\text{tid} = (GM/d^3)\left[3(\mathbf{r}\cdot\hat{\mathbf{d}})\hat{\mathbf{d}} - \mathbf{r}\right]$ (@eq:tidal-acceleration). Nó kéo giãn dọc theo đường nối tới vật và ép lại theo phương vuông góc. Tại Trái Đất, Mặt Trăng gây ra $1{,}10 \times 10^{-6}\ \mathrm{m/s^2}$, gấp 2,18 lần giá trị của Mặt Trời.
- Các chỗ phồng và các pha. Thủy triều cân bằng có hai chỗ phồng, với độ lớn triều 0,538 m cho Mặt Trăng (@eq:equilibrium-tide). Nước lớn đến sau mỗi 12,42 h. Triều cường lúc trăng non và trăng tròn, triều kém lúc trăng thượng huyền và hạ huyền, suy ra từ tổng và hiệu của các chỗ phồng do Mặt Trăng và Mặt Trời. Một trạm đo thủy triều thật cho thấy các chu kì này, nhưng độ cao và phần của Mặt Trời phụ thuộc vào động lực học của đại dương.
- Đạo hàm trong hệ quy chiếu quay. Với mọi vectơ, $(\mathrm{d}\mathbf{Q}/\mathrm{d}t)_S = (\mathrm{d}\mathbf{Q}/\mathrm{d}t)_{S'} + \boldsymbol{\Omega} \times \mathbf{Q}$ (@eq:rotating-derivative). Dùng nó hai lần, ta được $\mathbf{a} = \mathbf{a}' + 2\boldsymbol{\Omega} \times \mathbf{v}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) + \dot{\boldsymbol{\Omega}} \times \mathbf{r}$ (@eq:rotating-acceleration).
- Ba lực quán tính. Trong một hệ quy chiếu quay, $m\mathbf{a}' = \mathbf{F} - 2m\boldsymbol{\Omega} \times \mathbf{v}' - m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) - m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$ (@eq:rotating-newton). Lực Coriolis chỉ tác dụng lên vật chuyển động trong hệ quy chiếu. Nó vuông góc với vận tốc và không sinh công. Lực quán tính li tâm hướng ra xa trục, có độ lớn $m\Omega^2\rho$. Lực Euler chỉ tác dụng khi tốc độ quay thay đổi. Một đường đi thẳng trong hệ quy chiếu mặt đất là một đường cong trong hệ quy chiếu quay.
- Trọng lực trên Trái Đất đang quay. Gia tốc rơi tự do trên mặt đất là $\mathbf{g} = \mathbf{g}_0 - \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r})$ (@eq:effective-gravity). Ở xích đạo, phần li tâm là $\Omega^2 R = \qty{0.0339}{m/s^2}$, bằng 1/289 của $g$. Dây dọi lệch khỏi đường nối tới tâm một góc $(\Omega^2R/2g_0)\sin 2\lambda$, lớn nhất $0{,}099^\circ$ ở $45^\circ$ (@eq:plumb-deviation). Cũng lực đó đã làm Trái Đất dẹt: bán kính xích đạo của nó dài hơn bán kính cực 21,4 km. Nước trong một cái xô đang quay có hình dạng $z = \Omega^2\rho^2/2g$ (@eq:paraboloid).
- Lực Coriolis trên mặt đất. Với $x$ hướng đông, $y$ hướng bắc và $z$ hướng lên, $-2\boldsymbol{\Omega} \times \mathbf{v}'$ có các thành phần của @eq:coriolis-local. Nó đẩy một vật chuyển động trên mặt đất sang phải ở nửa bắc của Trái Đất và sang trái ở nửa nam, với $2\Omega v'\sin\lambda$. Một hòn đá thả từ độ cao 100 m chạm đất lệch 2,2 cm về phía đông ở xích đạo (@eq:eastward-deflection). Gió đi vòng quanh một vùng áp thấp, vì với chúng tỉ số của @eq:rossby-number vào khoảng 0,1. Trong một bồn rửa, tỉ số đó khoảng 3000, nên lực Coriolis không quyết định chiều xoáy của nước.
- Con lắc Foucault. Mặt phẳng dao động của nó quay với tốc độ $\Omega\sin\lambda$ (@eq:foucault-rate), theo chiều kim đồng hồ ở bắc bán cầu: $15{,}04^\circ$ mỗi giờ ở hai cực, $11{,}33^\circ$ ở Paris, $5{,}40^\circ$ ở Hà Nội và không quay ở xích đạo.
- Giới hạn của cơ học Newton. Gần $c$, động lượng là $\gamma m\mathbf{v}$ (@eq:lorentz-factor), và các electron ở 0,5 MeV chuyển động với $0{,}86c$, không phải $1{,}40c$ như theo Newton. Các đồng hồ GPS nhanh thêm 38,5 µs mỗi ngày do thuyết tương đối. Điểm cận nhật của Sao Thủy quay nhiều hơn 43 giây cung mỗi thế kỉ so với lực hấp dẫn Newton. Trong nguyên tử hiđrô, bước sóng $h/(mv)$ của electron gấp ba lần kích thước của nguyên tử. Trong miền của nó, sai số của cơ học Newton nhỏ như các con số của @sec:newton-domain: 5 phần $10^{15}$ cho động lượng của một ô tô.
- Các bài thực hành. Một viên bi lăn thẳng qua trục của một bàn xoay chuyển động, trong hệ quy chiếu của bàn xoay, trên một đường cong với $\kappa = 2\Omega/v$ (@eq:marble-curvature). Bộ số liệu mẫu cho tỉ số $1{,}02 \pm 0{,}03$, và $0{,}99 \pm 0{,}03$ khi khử độ lệch hệ thống của phép khớp. Các giới hạn của $\eta$ đã giảm $0{,}51 \pm 0{,}07$ bậc độ lớn mỗi thập kỉ từ năm 1922, và chưa phép thử nào tìm thấy sự khác biệt.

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
| $\mathbf{g}_0$ | lực hút hấp dẫn của Trái Đất trên một đơn vị khối lượng, hướng về tâm của nó | m/s² | @sec:effective-gravity |
| $\mathbf{g}$ | gia tốc rơi tự do trong hệ quy chiếu mặt đất, kể cả phần li tâm | m/s² | @sec:effective-gravity |
| $\lambda$ | vĩ độ | rad, ° | @sec:effective-gravity |
| $\delta$ | góc giữa dây dọi và đường nối tới tâm Trái Đất | rad | @sec:effective-gravity |
| $U_\text{cf}$ | thế năng của lực quán tính li tâm, $-\tfrac12 m\Omega^2\rho^2$ | J | @sec:flattening |
| $\Omega\sin\lambda$ | tốc độ quay của mặt phẳng dao động của một con lắc Foucault | rad/s | @sec:foucault |
| $\omega_0$ | tần số góc $\sqrt{g/L}$ của một con lắc | rad/s | @sec:foucault |
| $\gamma$ | hệ số Lorentz $1/\sqrt{1 - v^2/c^2}$ | | @sec:fast-electrons |
| $\kappa$ | độ cong của một đường đi | 1/m | @lab:rotating-marble |
