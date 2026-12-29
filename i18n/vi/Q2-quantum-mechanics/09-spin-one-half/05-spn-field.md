---
title: Spin trong từ trường
source: content/Q2-quantum-mechanics/09-spin-one-half/05-spn-field.md
source_hash: "7dd4ba6b"
translator: agent
reviewed_by: ""
---

Một từ trường đều không tách chùm. Muốn có lực lên một nam châm, từ trường phải thay đổi từ chỗ này sang chỗ khác (@eq:stg-force-z). Nhưng từ trường đều không ngồi yên. Nó làm quay trạng thái, và neutron ở đầu chương đã được quay theo cách này. Trong mục này, bạn theo dõi một spin theo thời gian.

## Hai mức

Một nam châm nhỏ có mômen $\boldsymbol{\mu}$ mang năng lượng $-\boldsymbol{\mu}\cdot\mathbf{B}$ trong từ trường (@eq:mag-dipole-energy). Mômen của một hạt do spin của nó mà có, và hai đại lượng tỉ lệ với nhau: $\boldsymbol{\mu} = \gamma\,\mathbf{S}$. Số $\gamma$ là tỉ số từ hồi chuyển của hạt. Q1 chỉ dùng độ lớn của nó. Ở đây nó còn có dấu, @tbl:spn-gamma. Với electron và neutron, nó âm, nên mômen của chúng ngược chiều với spin.

| Hạt | $\gamma/2\pi$ | Mômen và spin |
| --- | --- | --- |
| electron | $\qty{-28.0}{GHz/T}$ | ngược chiều |
| neutron | $\qty{-29.2}{MHz/T}$ | ngược chiều |
| proton | $\qty{+42.6}{MHz/T}$ | cùng chiều |

: Tỉ số từ hồi chuyển của ba hạt [@mohr2025]. {#tbl:spn-gamma}

Cho trục $z$ hướng dọc theo từ trường. Khi đó
$$ \hat{H} = -\gamma\,\hat{\mathbf{S}}\cdot\mathbf{B} = -\gamma B\,\hat{S}_z . $$ {#eq:spn-h}
Toán tử năng lượng là $\hat{S}_z$ nhân với một số. Vậy các trạng thái có năng lượng xác định là $\lvert{+z}\rangle$ và $\lvert{-z}\rangle$, tức là hai chùm của một nam châm dọc theo từ trường. Năng lượng của chúng là $-\frac12\gamma\hbar B$ và $+\frac12\gamma\hbar B$. Khoảng cách giữa hai mức là
$$ \Delta E = \hbar\,\omega_\mathrm{L} , \qquad \omega_\mathrm{L} = |\gamma|\,B . $$ {#eq:spn-larmor}
Nó tăng tỉ lệ với từ trường, @fig:spn-levels. Với electron, $\lvert{-z}\rangle$ là mức dưới. Ở đó spin ngược chiều từ trường, còn mômen thì cùng chiều.

::: figure fig:spn-levels {fig=q2-09-levels width=1}
(a) Hai mức của một electron trong từ trường. Ở một tesla, chúng cách nhau $\qty{116}{\micro eV}$. (b) Spin (đen) và mômen (đỏ) ở hai trạng thái. Ở mức dưới, mômen nằm cùng chiều từ trường.
:::

Một photon có năng lượng $\hbar\omega_\mathrm{L}$ có thể đưa spin từ mức dưới lên mức trên. Ở một tesla, với electron, đó là vi sóng $\qty{28.0}{GHz}$, còn với proton, đó là sóng vô tuyến $\qty{42.6}{MHz}$. Máy chụp cộng hưởng từ $\qty{1.5}{T}$ ở bệnh viện gọi các proton trong cơ thể bạn ở tần số $\qty{63.9}{MHz}$.

## Hai kim quay

Nếu spin không nằm dọc theo từ trường, cùng chiều hay ngược chiều, thì nó làm gì? Trạng thái của nó là một tổng của hai mức, và mỗi kim quay theo năng lượng của riêng mình (@eq:brk-evolution).

::: derivation der:spn-precession (Quanh từ trường)
Lấy một electron hoặc một neutron. Mức $\lvert{+z}\rangle$ có năng lượng $+\frac12\hbar\omega_\mathrm{L}$, và $\lvert{-z}\rangle$ có $-\frac12\hbar\omega_\mathrm{L}$. Lúc đầu, spin chỉ theo hướng có hai góc $\theta$ và $\phi_0$ (@eq:spn-n-state). Sau thời gian $t$, hai biên độ là
$$ a = \cos\tfrac{\theta}{2}\;e^{-i\omega_\mathrm{L}t/2} , \qquad b = e^{i\phi_0}\sin\tfrac{\theta}{2}\;e^{+i\omega_\mathrm{L}t/2} . $$ {#eq:spn-hands}
Tách pha của biên độ thứ nhất ra. Khi đó $a$ lại là số thực, và $b$ có pha $\phi_0 + \omega_\mathrm{L}t$. Đây lại là trạng thái của một hướng. Các góc của nó là
$$ \theta(t) = \theta , \qquad \phi(t) = \phi_0 + \omega_\mathrm{L}t . $$ {#eq:spn-precession}
:::

Vậy hướng của spin giữ nguyên góc với từ trường và quay quanh từ trường, @fig:spn-precession (a). Mỗi vòng mất thời gian $2\pi/\omega_\mathrm{L}$. Đó là **chuyển động tuế sai Larmor**. Với proton, $\gamma$ mang dấu ngược lại, và hướng của spin quay theo chiều ngược lại.

Ba giá trị trung bình đi theo hướng ấy (@eq:spn-mean-arrow):
$$ \langle S_x\rangle = \tfrac12\hbar\sin\theta\cos(\phi_0 + \omega_\mathrm{L}t) , \qquad \langle S_z\rangle = \tfrac12\hbar\cos\theta . $$ {#eq:spn-means-field}
Trung bình của $S_y$ giống như của $S_x$, chỉ thay cosin bằng sin. Thành phần dọc theo từ trường đứng yên, còn hai thành phần kia dao động, @fig:spn-precession (b).

::: figure fig:spn-precession {fig=q2-09-precession width=1 interactive=spn-ball}
Một spin có $\theta = 50°$ và $\phi_0 = 0$ trong từ trường dọc theo $z$. (a) Đầu mũi tên quay quanh từ trường. Các chấm cách đều nhau về thời gian. (b) Trung bình của $S_x$ (đỏ) và $S_z$ (đen) theo đơn vị $\frac12\hbar$, trong hai vòng. Trong hình động, bạn chọn hướng ban đầu và trục của từ trường, và bạn thấy cả hai biên độ.
:::

Q1 đã tìm ra chính chuyển động này bằng một mômen lực, như với con quay (@eq:stg-larmor). Ở đó, mũi tên là của một quỹ đạo, và nó quay với một nửa tốc độ này. Electron có $g = 2{,}00$, nên spin của nó quay nhanh gấp đôi. Còn ở đây, chỉ có pha của hai mức quay. Các giá trị trung bình tuân theo định luật của con quay, vì năng lượng tỉ lệ với một thành phần của spin.

Còn nếu spin chỉ đúng dọc theo từ trường? Khi đó chỉ có một mức và một kim. Pha của nó là một pha chung, và không có gì xảy ra cả. Từ trường chỉ làm quay những spin là tổng của hai mức.

::: example ex:spn-earth-field (Một electron trong từ trường Trái Đất)
Từ trường Trái Đất vào khoảng $\qty{50}{\micro T}$. Lúc đầu, một electron có spin dọc theo $+x$, còn từ trường hướng theo $z$. (a) Một vòng quay mất bao lâu? (b) Khi nào thì một nam châm dọc theo $x$ chắc chắn cho $-\frac12\hbar$? (c) Hãy so sánh khoảng cách hai mức với năng lượng chuyển động trong không khí ấm, $\qty{0.025}{eV}$.

*(a)* Tần số là $\qty{28.0}{GHz/T} \times \qty{5.0e-5}{T} = \qty{1.40}{MHz}$. Một vòng mất $1/\qty{1.40}{MHz} = \qty{0.71}{\micro s}$.

*(b)* Sau nửa vòng, spin chỉ theo $-x$. Đó là sau $\qty{0.36}{\micro s}$, rồi cứ mỗi vòng lại đến một lần.

*(c)* Khoảng cách là $h \times \qty{1.40}{MHz} = \qty{5.8e-9}{eV}$. Nó chỉ bằng một phần bốn triệu của $\qty{0.025}{eV}$. Vì thế, trong vật chất ấm, số spin ở mức trên gần bằng số spin ở mức dưới. Chuyển động quay vẫn diễn ra như thường, vì nó chỉ cần đến các pha.
:::

## Quay spin về nơi bạn muốn

Bạn chọn được trục của từ trường. Nhờ đó, bạn đưa được spin đến bất kì điểm nào trên quả cầu. Lấy các nguyên tử có spin dọc theo $+z$ và bật một từ trường dọc theo $x$. Bây giờ mũi tên quay quanh $x$, từ cực trên qua xích đạo đến cực dưới. Tắt từ trường sau một phần tư vòng, và spin nằm trên xích đạo. Sau nửa vòng, nó chỉ theo $-z$. Không nguyên tử nào mất đi dọc đường, và không câu hỏi nào được đặt ra. Hãy so sánh với 179 bộ lọc của @eq:spn-many.

Với một chùm hạt, bạn không cần bật tắt. Hạt bay qua một đoạn từ trường có chiều dài $\ell$. Nó ở trong đó một thời gian $\ell/v$, nên spin của nó quay một góc
$$ \alpha = \omega_\mathrm{L}\,\frac{\ell}{v} = \frac{|\gamma|\,B\ell}{v} . $$ {#eq:spn-angle}
Chỉ tích của từ trường và chiều dài là quan trọng.

::: example ex:spn-neutron-turn (Cần bao nhiêu từ trường để neutron quay một vòng?)
Một neutron có bước sóng $\qty{0.18}{nm}$. (a) Nó bay nhanh bao nhiêu? (b) Tích của từ trường và chiều dài phải bằng bao nhiêu để spin của nó quay đúng một vòng? (c) Một nam châm dài $\qty{2.0}{cm}$. Từ trường nào làm spin lộn ngược?

*(a)* Theo @eq:dbw-de-broglie, $v = h/(m\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.675e-27}{kg} \times \qty{1.8e-10}{m}) = \qty{2198}{m/s}$.

*(b)* Một vòng mất $1/(\qty{29.16}{MHz/T} \times B)$. Trong thời gian đó, neutron bay được đoạn $\ell$. Vậy $B\ell = \qty{2198}{m/s}/\qty{29.16}{MHz/T} = \qty{7.54e-5}{T.m}$.

*(c)* Nửa vòng cần một nửa số đó, $\qty{3.77e-5}{T.m}$. Trên $\qty{2.0}{cm}$, từ trường là $\qty{1.9}{mT}$, bằng một phần ba từ trường của một nam châm yếu gắn tủ lạnh.
:::

::: check chk:spn-field
1. Một electron ở trong từ trường $\qty{0.34}{T}$. Tần số nào ứng với khoảng cách hai mức của nó?
2. Spin của một electron chỉ đúng ngược chiều từ trường. Nó chuyển động thế nào?
3. Một electron và một proton cùng bắt đầu với spin dọc theo $+x$, trong cùng một từ trường dọc theo $z$. Electron quay nhanh gấp bao nhiêu lần proton? Chúng có quay cùng chiều không?
:::
