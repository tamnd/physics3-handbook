---
title: Lời giải
source: content/M1-mechanics/08-rotation/solutions.md
source_hash: "9f912212"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rotation-ready
1. $a = v^2/r = 3{,}0^2/2{,}0\,\mathrm{m/s^2} = 4{,}5\,\mathrm{m/s^2}$, hướng vào tâm đường tròn.
2. $x_\mathrm{cm} = (1{,}0 \times 0 + 3{,}0 \times 2{,}0)/4{,}0\,\mathrm{m} = 1{,}5\,\mathrm{m}$.
3. $K = \tfrac12 \times 2{,}0 \times 3{,}0^2\,\mathrm{J} = 9{,}0\,\mathrm{J}$.
4. $\mathbf{a}\times\mathbf{b} = (0, 0, 1)$. Độ lớn là $2 \times 3 \times \sin 30^\circ = 3$.
5. $\int_0^R 2\pi r^3\,\mathrm{d}r = \pi R^4/2$. Vành mỏng có diện tích $2\pi r\,\mathrm{d}r$.
:::

::: answer chk:angular-quantities
1. $\theta = 3{,}0 \times 2\pi\,\mathrm{rad} = 18{,}8\,\mathrm{rad}$. Điểm đó đi được $s = r\theta = 0{,}30 \times 18{,}8\,\mathrm{m} = 5{,}7\,\mathrm{m}$.
2. $\omega = 3000 \times 2\pi/60\,\mathrm{rad/s} = 314\,\mathrm{rad/s}$.
3. Các vận tốc góc bằng nhau. Điểm ở 10 cm có tốc độ gấp đôi và gia tốc hướng vào trục gấp đôi, vì $v = \omega r$ và $a_\perp = \omega^2 r$.
4. Có. Nó có gia tốc $\omega^2 r$ hướng vào trục, dù tốc độ của nó không đổi.
5. Hướng xuống, theo quy tắc bàn tay phải.
:::

::: answer chk:moment-of-inertia
1. $I = 2 \times 0{,}50 \times 0{,}30^2\,\mathrm{kg\,m^2} = 0{,}090\,\mathrm{kg\,m^2}$.
2. $I = \tfrac12 \times 2{,}0 \times 0{,}10^2\,\mathrm{kg\,m^2} = 0{,}010\,\mathrm{kg\,m^2}$, nên $K = \tfrac12 \times 0{,}010 \times 100^2\,\mathrm{J} = 50\,\mathrm{J}$.
3. Vành, lớn hơn 2 lần: $MR^2$ so với $\tfrac12 MR^2$.
4. $I = \tfrac25 \times 5{,}0 \times 0{,}10^2\,\mathrm{kg\,m^2} = 0{,}020\,\mathrm{kg\,m^2}$, và $k = \sqrt{0{,}4} \times 0{,}10\,\mathrm{m} = 0{,}063\,\mathrm{m}$.
5. Quả cầu rỗng, $\tfrac23 MR^2$ so với $\tfrac25 MR^2$. Toàn bộ khối lượng của nó ở khoảng cách $R$ tính từ tâm, trong khi nhiều phần khối lượng của quả cầu đặc ở gần trục hơn.
:::

::: answer chk:axis-theorems
1. $I = \tfrac12 MR^2 + MR^2 = \tfrac32 \times 2{,}0 \times 0{,}20^2\,\mathrm{kg\,m^2} = 0{,}12\,\mathrm{kg\,m^2}$.
2. $I_\mathrm{cm} = I - Md^2 = (0{,}50 - 2{,}0 \times 0{,}30^2)\,\mathrm{kg\,m^2} = 0{,}32\,\mathrm{kg\,m^2}$.
3. Không. $I = I_\mathrm{cm} + Md^2$, và $Md^2$ không bao giờ âm.
4. Không. Định lí cần một vật phẳng. Trong một hình lập phương, khoảng cách đến các trục nằm trong một mặt cũng chứa $z^2$.
5. $I = \tfrac1{12}M(a^2 + a^2) = \tfrac16 Ma^2$.
:::

::: answer chk:torque
1. $\tau = 0{,}50 \times 20\,\mathrm{N\,m} = 10\,\mathrm{N\,m}$. Một lực hướng vào trục không có mômen.
2. $\boldsymbol{\tau} = (0, 0, 6)\,\mathrm{N\,m}$.
3. $\alpha = 2{,}0/0{,}40\,\mathrm{rad/s^2} = 5{,}0\,\mathrm{rad/s^2}$. Nó đạt 50 rad/s sau $50/5{,}0\,\mathrm{s} = 10\,\mathrm{s}$.
4. Tại khối tâm, điểm giữa của thanh, với cánh tay đòn $L/2$.
5. Ròng rọc có mômen quán tính. Nó chỉ quay nhanh dần nếu mômen của hai lực căng khác không, nên $F_{T2} - F_{T1} = \tfrac12 Ma$. Với ròng rọc nhẹ, $M = 0$ và các lực căng bằng nhau.
:::

## Bài tập

::: answer exr:wheel-spin-up
(a) $50\,\mathrm{rad/s^2}$. (b) 6,3 s. (c) 160 vòng. (d) 490 J.
:::

::: solution exr:wheel-spin-up
(a) $I = \tfrac12 MR^2 = \tfrac12 \times 2{,}0 \times 0{,}10^2\,\mathrm{kg\,m^2} = 0{,}010\,\mathrm{kg\,m^2}$. Theo @eq:tau-i-alpha, $\alpha = \tau/I = 0{,}50/0{,}010\,\mathrm{rad/s^2} = 50\,\mathrm{rad/s^2}$.

(b) 3000 vòng/phút là $\omega = 3000 \times 2\pi/60\,\mathrm{rad/s} = 314\,\mathrm{rad/s}$. Với @eq:constant-alpha, $t = \omega/\alpha = 314/50\,\mathrm{s} = 6{,}3\,\mathrm{s}$.

(c) $\theta = \tfrac12\alpha t^2 = \tfrac12 \times 50 \times 6{,}28^2\,\mathrm{rad} = 987\,\mathrm{rad}$, tức là $987/(2\pi) = 157$ vòng, khoảng 160.

(d) $K = \tfrac12 I\omega^2 = \tfrac12 \times 0{,}010 \times 314^2\,\mathrm{J} = 493\,\mathrm{J}$, khoảng 490 J.
:::

::: answer exr:three-masses-rod
(a) $3{,}5\,\mathrm{kg\,m^2}$. (b) $1{,}0\,\mathrm{kg\,m^2}$. (c) Khối tâm cách đầu trái 0,67 m, và $I_\mathrm{cm} = 0{,}83\,\mathrm{kg\,m^2}$.
:::

::: solution exr:three-masses-rod
(a) Quả cầu tại A không đóng góp gì. $I_A = 2{,}0 \times 0{,}50^2 + 3{,}0 \times 1{,}0^2 = 3{,}5\,\mathrm{kg\,m^2}$.

(b) Quả cầu tại B không đóng góp gì. $I_B = 1{,}0 \times 0{,}50^2 + 3{,}0 \times 0{,}50^2 = 1{,}0\,\mathrm{kg\,m^2}$.

(c) Tổng khối lượng là 6,0 kg, và $x_\mathrm{cm} = (2{,}0 \times 0{,}50 + 3{,}0 \times 1{,}0)/6{,}0\,\mathrm{m} = 0{,}667\,\mathrm{m}$ tính từ A. Theo @eq:parallel-axis từ A, $I_\mathrm{cm} = 3{,}5 - 6{,}0 \times 0{,}667^2 = 0{,}833\,\mathrm{kg\,m^2}$. B cách khối tâm $0{,}167\,\mathrm{m}$, nên $I_B = 0{,}833 + 6{,}0 \times 0{,}167^2 = 1{,}0\,\mathrm{kg\,m^2}$, như trong (b). Chú ý rằng bạn không thể đi từ A đến B trong một bước: không trục nào đi qua khối tâm.
:::

::: answer exr:earth-rotation-energy
$K_\text{rot} \approx 2 \times 10^{29}\,\mathrm{J}$. Động năng quỹ đạo, $2{,}7 \times 10^{33}\,\mathrm{J}$, lớn hơn khoảng 12000 lần. Chuyển động quay chứa năng lượng mà loài người dùng trong khoảng $4 \times 10^8$ năm.
:::

::: solution exr:earth-rotation-energy
$I = 0{,}331 \times 5{,}97 \times 10^{24} \times (6{,}37 \times 10^6)^2\,\mathrm{kg\,m^2} = 8{,}0 \times 10^{37}\,\mathrm{kg\,m^2}$. Một vòng quay trong 23,93 h cho $\omega = 2\pi/86150\,\mathrm{s} = 7{,}29 \times 10^{-5}\,\mathrm{rad/s}$. Vậy $K_\text{rot} = \tfrac12 I\omega^2 = 2{,}1 \times 10^{29}\,\mathrm{J}$.

Động năng quỹ đạo là $\tfrac12 Mv^2 = \tfrac12 \times 5{,}97 \times 10^{24} \times (2{,}98 \times 10^4)^2\,\mathrm{J} = 2{,}7 \times 10^{33}\,\mathrm{J}$, lớn hơn khoảng 12000 lần. Năng lượng của chuyển động quay bằng năng lượng mà toàn bộ loài người dùng trong $2{,}1 \times 10^{29}/(6 \times 10^{20}) \approx 4 \times 10^8$ năm. Ta không thể dùng nó: không có máy nào lấy được năng lượng từ chuyển động quay của Trái Đất ở quy mô lớn. Thủy triều lấy đi một phần của nó một cách chậm rãi, một chủ đề của Chương 9.
:::

::: answer exr:hollow-cylinder
$I = \tfrac12 M(R_1^2 + R_2^2)$. Với $R_1 = 0$ ta được đĩa, $\tfrac12 MR_2^2$; với $R_1 \to R_2$ ta được ống mỏng, $MR^2$.
:::

::: solution exr:hollow-cylinder
Chia ống thành các ống mỏng bán kính $r$ và bề dày $\mathrm{d}r$, như trong @ex:disc-inertia. Ống có chiều dài $\ell$ và khối lượng riêng $\rho_m = M/(\pi(R_2^2 - R_1^2)\ell)$. Một ống mỏng có khối lượng $\mathrm{d}m = \rho_m\,2\pi r\ell\,\mathrm{d}r$, toàn bộ ở khoảng cách $r$ đến trục. Vậy
$$ I = \int_{R_1}^{R_2} r^2\,\rho_m\,2\pi r\ell\,\mathrm{d}r = \frac{\pi\rho_m\ell}{2}(R_2^4 - R_1^4) = \frac{M}{2}\,\frac{(R_2^2 - R_1^2)(R_2^2 + R_1^2)}{R_2^2 - R_1^2} = \frac12M(R_1^2 + R_2^2) . $$
Với $R_1 = 0$, $I = \tfrac12 MR_2^2$, hình trụ đặc. Với $R_1 \to R_2 = R$, $I \to MR^2$, ống mỏng. Chiều dài không có mặt trong kết quả, như với một đĩa.

Bạn cũng có thể lấy một hình trụ đặc bán kính $R_2$ trừ đi một hình trụ đặc bán kính $R_1$ có cùng khối lượng riêng: $\tfrac12 M_2R_2^2 - \tfrac12 M_1R_1^2$ với $M_2 - M_1 = M$ cho cùng kết quả.
:::

::: answer exr:centrifuge
(a) Khoảng 3000 vòng/phút ($313\,\mathrm{rad/s}$). (b) $3{,}1\,\mathrm{m/s^2}$ dọc theo đường tròn, nhỏ hơn $1000g$ khoảng 3000 lần. (c) Khoảng $550g$.
:::

::: solution exr:centrifuge
(a) $a_\perp = \omega^2 r$, nên $\omega = \sqrt{1000 \times \const[3]{g_n}/0{,}10\,\mathrm{m}} = 313\,\mathrm{rad/s}$, tức là $313 \times 60/(2\pi) = 2990$ vòng/phút, khoảng 3000 vòng/phút.

(b) $\alpha = 313/10\,\mathrm{rad/s^2} = 31{,}3\,\mathrm{rad/s^2}$, nên $a_\parallel = \alpha r = 3{,}1\,\mathrm{m/s^2}$. Ở cuối, phần hướng vào trục là $9810\,\mathrm{m/s^2}$, lớn hơn khoảng 3000 lần. Mẫu gần như chỉ chịu lực đẩy của thành ống hướng vào trục.

(c) $\omega = 1400 \times 2\pi/60\,\mathrm{rad/s} = 147\,\mathrm{rad/s}$, và $a_\perp = 147^2 \times 0{,}25\,\mathrm{m/s^2} = 5{,}4 \times 10^3\,\mathrm{m/s^2}$, khoảng $550g$. Nước rời quần áo qua các lỗ của lồng, vì thành lồng đẩy quần áo nhưng không đẩy nước ở chỗ có lỗ.
:::

::: answer exr:cone-inertia
$I = \tfrac3{10}MR^2$. Nó không phụ thuộc vào $H$.
:::

::: hint exr:cone-inertia
Đặt đỉnh nón tại $z = 0$. Chia hình nón thành các đĩa mỏng bề dày $\mathrm{d}z$. Đĩa ở độ cao $z$ có bán kính $\rho = Rz/H$ và khối lượng $\rho_m\pi\rho^2\,\mathrm{d}z$, và theo @eq:i-disc nó đóng góp $\tfrac12\rho^2\,\mathrm{d}m$. Tìm $M$ với cùng cách chia, rồi chia cho nhau.
:::

::: answer exr:parallel-axis-3d
$I = I_\mathrm{cm} + M(a^2 + b^2)$, vì $\int x\,\mathrm{d}m = \int y\,\mathrm{d}m = 0$.
:::

::: solution exr:parallel-axis-3d
Khoảng cách của mẩu đến trục $z$ là $\sqrt{x^2 + y^2}$, và khoảng cách của nó đến trục song song là $\sqrt{(x - a)^2 + (y - b)^2}$. Tọa độ $z$ không có mặt trong khoảng cách nào. Vậy
$$ I = \int\big((x - a)^2 + (y - b)^2\big)\,\mathrm{d}m = \int(x^2 + y^2)\,\mathrm{d}m - 2a\int x\,\mathrm{d}m - 2b\int y\,\mathrm{d}m + (a^2 + b^2)\int\mathrm{d}m . $$
Tích phân thứ nhất là $I_\mathrm{cm}$, và tích phân cuối là $M$. Khối tâm ở gốc tọa độ, nên theo @def:centre-of-mass, $\int x\,\mathrm{d}m = MX_\mathrm{cm} = 0$ và $\int y\,\mathrm{d}m = 0$. Ta dùng tính chất này trong hai số hạng ở giữa. Vậy $I = I_\mathrm{cm} + Md^2$ với $d^2 = a^2 + b^2$.
:::

::: answer exr:bolt-torque
(a) 200 N. (b) 230 N.
:::

::: solution exr:bolt-torque
(a) Khi vuông góc, $\tau = rF$, nên $F = 40/0{,}20\,\mathrm{N} = 200\,\mathrm{N}$, khoảng trọng lượng của 20 kg.

(b) Ở góc $60^\circ$, $\tau = rF\sin 60^\circ$, nên $F = 200/\sin 60^\circ\,\mathrm{N} = 231\,\mathrm{N}$, khoảng 230 N. Để đẩy nhẹ hơn, hãy đẩy vuông góc hoặc dùng tay cầm dài hơn.
:::

::: answer exr:measure-wheel-inertia
(a) $a = 0{,}125\,\mathrm{m/s^2}$, $F_T = 4{,}84\,\mathrm{N}$. (b) $I = 0{,}015\,\mathrm{kg\,m^2}$. (c) Cả hai đều là 4,9 J.
:::

::: solution exr:measure-wheel-inertia
(a) Từ trạng thái nghỉ, $h = \tfrac12 at^2$, nên $a = 2h/t^2 = 2 \times 1{,}00/4{,}0^2\,\mathrm{m/s^2} = 0{,}125\,\mathrm{m/s^2}$. Định luật II cho vật, chiều dương hướng xuống, là $mg - F_T = ma$, nên $F_T = m(g - a) = 0{,}50 \times 9{,}685\,\mathrm{N} = 4{,}84\,\mathrm{N}$.

(b) Dây không trượt trên moay ơ, nên $\alpha = a/r = 0{,}125/0{,}020\,\mathrm{rad/s^2} = 6{,}25\,\mathrm{rad/s^2}$. Mômen lực của dây là $F_Tr = 4{,}84 \times 0{,}020\,\mathrm{N\,m} = 0{,}0969\,\mathrm{N\,m}$. Theo @eq:tau-i-alpha, $I = 0{,}0969/6{,}25\,\mathrm{kg\,m^2} = 0{,}0155\,\mathrm{kg\,m^2}$. Trong một công thức, $I = mr^2(g/a - 1)$.

(c) Sau 1,00 m, $v = at = 0{,}50\,\mathrm{m/s}$ và $\omega = v/r = 25\,\mathrm{rad/s}$. Vật mất $mgh = 4{,}905\,\mathrm{J}$. Nó nhận $\tfrac12 mv^2 = 0{,}0625\,\mathrm{J}$, và bánh xe nhận $\tfrac12 I\omega^2 = 4{,}84\,\mathrm{J}$. Tổng là 4,905 J, nên năng lượng khớp. Phần lớn năng lượng đi vào bánh xe. Ma sát của một trục thật làm $I$ đo được lớn quá, nên một phép đo cẩn thận còn đo thời gian bánh xe chậm dần sau khi vật chạm đất.
:::
