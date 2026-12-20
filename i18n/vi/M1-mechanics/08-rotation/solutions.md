---
title: Lời giải
source: content/M1-mechanics/08-rotation/solutions.md
source_hash: "4f92f9a7"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rotation-ready
1. $a = v^2/r = (\qty{3.0}{m/s})^2/\qty{2.0}{m} = \qty{4.5}{m/s^2}$, hướng vào tâm đường tròn.
2. $x_\mathrm{cm} = (1{,}0 \times 0 + 3{,}0 \times \qty{2.0}{m})/4{,}0 = \qty{1.5}{m}$.
3. $K = \tfrac12 \times \qty{2.0}{kg} \times (\qty{3.0}{m/s})^2 = \qty{9.0}{J}$.
4. $\mathbf{a}\times\mathbf{b} = (0, 0, 1)$. Độ lớn là $2 \times 3 \times \sin\qty{30}{°} = 3$.
5. $\int_0^R 2\pi r^3\,\mathrm{d}r = \pi R^4/2$. Vành mỏng có diện tích $2\pi r\,\mathrm{d}r$.
:::

::: answer chk:angular-quantities
1. $\theta = 3{,}0 \times 2\pi = \qty{18.8}{rad}$. Điểm đó đi được $s = r\theta = \qty{0.30}{m} \times 18{,}8 = \qty{5.7}{m}$.
2. $\omega = 3000 \times 2\pi/\qty{60}{s} = \qty{314}{rad/s}$.
3. Các vận tốc góc bằng nhau. Điểm ở $\qty{10}{cm}$ có tốc độ gấp đôi và gia tốc hướng vào trục gấp đôi, vì $v = \omega r$ và $a_\perp = \omega^2 r$.
4. Có. Nó có gia tốc $\omega^2 r$ hướng vào trục, dù tốc độ của nó không đổi.
5. Hướng xuống, theo quy tắc bàn tay phải.
:::

::: answer chk:moment-of-inertia
1. $I = 2 \times \qty{0.50}{kg} \times (\qty{0.30}{m})^2 = \qty{0.090}{kg m^2}$.
2. $I = \tfrac12 \times \qty{2.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.010}{kg m^2}$, nên $K = \tfrac12 \times \qty{0.010}{kg m^2} \times (\qty{100}{rad/s})^2 = \qty{50}{J}$.
3. Vành, lớn hơn 2 lần: $MR^2$ so với $\tfrac12 MR^2$.
4. $I = \tfrac25 \times \qty{5.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.020}{kg m^2}$, và $k = \sqrt{0{,}4} \times \qty{0.10}{m} = \qty{0.063}{m}$.
5. Quả cầu rỗng, $\tfrac23 MR^2$ so với $\tfrac25 MR^2$. Toàn bộ khối lượng của nó ở khoảng cách $R$ tính từ tâm, trong khi nhiều phần khối lượng của quả cầu đặc ở gần trục hơn.
:::

::: answer chk:axis-theorems
1. $I = \tfrac12 MR^2 + MR^2 = \tfrac32 \times \qty{2.0}{kg} \times (\qty{0.20}{m})^2 = \qty{0.12}{kg m^2}$.
2. $I_\mathrm{cm} = I - Md^2 = \qty{0.50}{kg m^2} - \qty{2.0}{kg} \times (\qty{0.30}{m})^2 = \qty{0.32}{kg m^2}$.
3. Không. $I = I_\mathrm{cm} + Md^2$, và $Md^2$ không bao giờ âm.
4. Không. Định lí cần một vật phẳng. Trong một hình lập phương, khoảng cách đến các trục nằm trong một mặt cũng chứa $z^2$.
5. $I = \tfrac1{12}M(a^2 + a^2) = \tfrac16 Ma^2$.
:::

::: answer chk:torque
1. $\tau = \qty{0.50}{m} \times \qty{20}{N} = \qty{10}{N m}$. Một lực hướng vào trục không có mômen.
2. $\boldsymbol{\tau} = (0, 0, 6)\,\mathrm{N\,m}$.
3. $\alpha = \qty{2.0}{N m}/\qty{0.40}{kg m^2} = \qty{5.0}{rad/s^2}$. Nó đạt $\qty{50}{rad/s}$ sau $\qty{50}{rad/s}/\qty{5.0}{rad/s^2} = \qty{10}{s}$.
4. Tại khối tâm, điểm giữa của thanh, với cánh tay đòn $L/2$.
5. Ròng rọc có mômen quán tính. Nó chỉ quay nhanh dần nếu mômen của hai lực căng khác không, nên $F_{T2} - F_{T1} = \tfrac12 Ma$. Với ròng rọc nhẹ, $M = 0$ và các lực căng bằng nhau.
:::

::: answer chk:work-in-rotation
1. $W = \tau\theta = \qty{4.0}{N m} \times 20\pi = \qty{251}{J}$.
2. 1500 vòng/phút là $\omega = \qty{157}{rad/s}$, nên $\tau = P/\omega = \qty{1500}{W}/\qty{157.1}{rad/s} = \qty{9.55}{N m}$.
3. Bánh răng lớn quay chậm hơn ba lần, ở 200 vòng/phút, với mômen lực gấp ba, $\qty{6.0}{N m}$, nếu không có năng lượng bị mất.
4. Mômen lực của ổ trục sinh công $-\tau\theta$ lên bánh xe, nên $\theta = K/\tau = \qty{50}{J}/\qty{0.10}{N m} = \qty{500}{rad}$, khoảng 80 vòng.
5. Với đĩa trước nhỏ hơn, bánh sau quay chậm hơn sau mỗi vòng đạp và nhận mômen lực lớn hơn. Khi đó người đi xe có thể cho công suất mà con dốc đòi hỏi với một nhịp đạp mà chân cô duy trì được.
:::

::: answer chk:rolling
1. Điểm cao nhất chuyển động với tốc độ $\qty{40}{m/s}$, gấp đôi tốc độ của ô tô. Điểm thấp nhất đứng yên ở thời điểm đó.
2. $\omega = v/R = \qty{6.0}{m/s}/\qty{0.30}{m} = \qty{20}{rad/s}$.
3. Một phần ba: $\tfrac12 \cdot \tfrac12MR^2\omega^2$ trong tổng $\tfrac12 \cdot \tfrac32Mv^2$.
4. Hình trụ đặc. Theo @eq:rolling-acceleration, tỉ số các gia tốc là $(1/1{,}5)/(1/2) = \tfrac43$.
5. Không. Điểm tiếp xúc đứng yên, nên lực ma sát nghỉ không sinh công lên quả cầu. Nó hướng lên dốc.
:::

::: answer chk:translation-and-rotation
1. Khối tâm của chiếc cờ lê.
2. $K = \tfrac12Mv^2(1 + \tfrac25) = \tfrac12 \times \qty{0.50}{kg} \times (\qty{2.0}{m/s})^2 \times 1{,}4 = \qty{1.4}{J}$. Chuyển động quay chiếm $\tfrac27$ năng lượng đó, $\qty{0.40}{J}$.
3. Lúc này $I_\mathrm{cm}/Mr^2 = \tfrac12(3{,}0/1{,}0)^2 = 4{,}5$, nên $a = g/5{,}5 = \qty{1.78}{m/s^2}$.
4. Ra sau, ngược với chuyển động của tâm. Mômen của nó đối với tâm làm chuyển động quay nhanh lên.
5. Mômen của các số hạng quán tính chỉ triệt tiêu nhau đối với khối tâm, vì ở đó $\sum_i m_i\mathbf{r}'_i = 0$ (@der:tau-cm). Đối với một điểm khác của một vật có gia tốc, chúng không triệt tiêu nhau.
:::

## Bài tập

::: answer exr:wheel-spin-up
(a) $\qty{50}{rad/s^2}$. (b) $\qty{6.3}{s}$. (c) 160 vòng. (d) $\qty{490}{J}$.
:::

::: solution exr:wheel-spin-up
(a) $I = \tfrac12 MR^2 = \tfrac12 \times \qty{2.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.010}{kg m^2}$. Theo @eq:tau-i-alpha, $\alpha = \tau/I = \qty{0.50}{N m}/\qty{0.010}{kg m^2} = \qty{50}{rad/s^2}$.

(b) 3000 vòng/phút là $\omega = 3000 \times 2\pi/\qty{60}{s} = \qty{314}{rad/s}$. Với @eq:constant-alpha, $t = \omega/\alpha = \qty{314}{rad/s}/\qty{50}{rad/s^2} = \qty{6.3}{s}$.

(c) $\theta = \tfrac12\alpha t^2 = \tfrac12 \times \qty{50}{rad/s^2} \times (\qty{6.28}{s})^2 = \qty{987}{rad}$, tức là $987/(2\pi) = 157$ vòng, khoảng 160.

(d) $K = \tfrac12 I\omega^2 = \tfrac12 \times \qty{0.010}{kg m^2} \times (\qty{314}{rad/s})^2 = \qty{493}{J}$, khoảng $\qty{490}{J}$.
:::

::: answer exr:three-masses-rod
(a) $\qty{3.5}{kg m^2}$. (b) $\qty{1.0}{kg m^2}$. (c) Khối tâm cách đầu trái $\qty{0.67}{m}$, và $I_\mathrm{cm} = \qty{0.83}{kg m^2}$.
:::

::: solution exr:three-masses-rod
(a) Quả cầu tại A không đóng góp gì. $I_A = (2{,}0 \times 0{,}50^2 + 3{,}0 \times 1{,}0^2)\,\mathrm{kg\,m^2} = \qty{3.5}{kg m^2}$.

(b) Quả cầu tại B không đóng góp gì. $I_B = (1{,}0 \times 0{,}50^2 + 3{,}0 \times 0{,}50^2)\,\mathrm{kg\,m^2} = \qty{1.0}{kg m^2}$.

(c) Tổng khối lượng là $\qty{6.0}{kg}$, và $x_\mathrm{cm} = (2{,}0 \times 0{,}50 + 3{,}0 \times 1{,}0)/6{,}0\,\mathrm{m} = \qty{0.667}{m}$ tính từ A. Theo @eq:parallel-axis từ A, $I_\mathrm{cm} = (3{,}5 - 6{,}0 \times 0{,}667^2)\,\mathrm{kg\,m^2} = \qty{0.833}{kg m^2}$. B cách khối tâm $\qty{0.167}{m}$, nên $I_B = (0{,}833 + 6{,}0 \times 0{,}167^2)\,\mathrm{kg\,m^2} = \qty{1.0}{kg m^2}$, như trong (b). Chú ý rằng bạn không thể đi từ A đến B trong một bước: không trục nào đi qua khối tâm.
:::

::: answer exr:earth-rotation-energy
$K_\text{rot} \approx \qty{2e29}{J}$. Động năng quỹ đạo, $\qty{2.7e33}{J}$, lớn hơn khoảng 12000 lần. Chuyển động quay chứa năng lượng mà loài người dùng trong khoảng $4 \times 10^8$ năm.
:::

::: solution exr:earth-rotation-energy
$I = 0{,}331 \times \qty{5.97e24}{kg} \times (\const[3]{R_E_mean})^2 = \qty{8.0e37}{kg m^2}$. Một vòng quay trong $\qty{23.93}{h}$ cho $\omega = 2\pi/\qty{86150}{s} = \qty{7.29e-5}{rad/s}$. Vậy $K_\text{rot} = \tfrac12 I\omega^2 = \qty{2.1e29}{J}$.

Động năng quỹ đạo là $\tfrac12 Mv^2 = \tfrac12 \times \qty{5.97e24}{kg} \times (\qty{2.98e4}{m/s})^2 = \qty{2.7e33}{J}$, lớn hơn khoảng 12000 lần. Năng lượng của chuyển động quay bằng năng lượng mà toàn bộ loài người dùng trong $2{,}1 \times 10^{29}/(6 \times 10^{20}) \approx 4 \times 10^8$ năm. Ta không thể dùng nó: không có máy nào lấy được năng lượng từ chuyển động quay của Trái Đất ở quy mô lớn. Thủy triều lấy đi một phần của nó một cách chậm rãi, một chủ đề của Chương 9.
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
(a) Khoảng 3000 vòng/phút ($\qty{313}{rad/s}$). (b) $\qty{3.1}{m/s^2}$ dọc theo đường tròn, nhỏ hơn $1000g$ khoảng 3000 lần. (c) Khoảng $550g$.
:::

::: solution exr:centrifuge
(a) $a_\perp = \omega^2 r$, nên $\omega = \sqrt{1000 \times \const{g}/\qty{0.10}{m}} = \qty{313}{rad/s}$, tức là $313 \times 60/(2\pi) = 2990$ vòng/phút, khoảng 3000 vòng/phút.

(b) $\alpha = \qty{313}{rad/s}/\qty{10}{s} = \qty{31.3}{rad/s^2}$, nên $a_\parallel = \alpha r = \qty{3.1}{m/s^2}$. Ở cuối, phần hướng vào trục là $\qty{9810}{m/s^2}$, lớn hơn khoảng 3000 lần. Mẫu gần như chỉ chịu lực đẩy của thành ống hướng vào trục.

(c) $\omega = 1400 \times 2\pi/\qty{60}{s} = \qty{147}{rad/s}$, và $a_\perp = (\qty{147}{rad/s})^2 \times \qty{0.25}{m} = \qty{5.4e3}{m/s^2}$, khoảng $550g$. Nước rời quần áo qua các lỗ của lồng, vì thành lồng đẩy quần áo nhưng không đẩy nước ở chỗ có lỗ.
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
(a) $\qty{200}{N}$. (b) $\qty{230}{N}$.
:::

::: solution exr:bolt-torque
(a) Khi vuông góc, $\tau = rF$, nên $F = \qty{40}{N m}/\qty{0.20}{m} = \qty{200}{N}$, khoảng trọng lượng của $\qty{20}{kg}$.

(b) Ở góc $\qty{60}{°}$, $\tau = rF\sin\qty{60}{°}$, nên $F = \qty{200}{N}/\sin\qty{60}{°} = \qty{231}{N}$, khoảng $\qty{230}{N}$. Để đẩy nhẹ hơn, hãy đẩy vuông góc hoặc dùng tay cầm dài hơn.
:::

::: answer exr:measure-wheel-inertia
(a) $a = \qty{0.125}{m/s^2}$, $F_T = \qty{4.84}{N}$. (b) $I = \qty{0.015}{kg m^2}$. (c) Cả hai đều là $\qty{4.9}{J}$.
:::

::: solution exr:measure-wheel-inertia
(a) Từ trạng thái nghỉ, $h = \tfrac12 at^2$, nên $a = 2h/t^2 = 2 \times \qty{1.00}{m}/(\qty{4.0}{s})^2 = \qty{0.125}{m/s^2}$. Định luật II cho vật, chiều dương hướng xuống, là $mg - F_T = ma$, nên $F_T = m(g - a) = \qty{0.50}{kg} \times \qty{9.685}{m/s^2} = \qty{4.84}{N}$.

(b) Dây không trượt trên moay ơ, nên $\alpha = a/r = \qty{0.125}{m/s^2}/\qty{0.020}{m} = \qty{6.25}{rad/s^2}$. Mômen lực của dây là $F_Tr = \qty{4.84}{N} \times \qty{0.020}{m} = \qty{0.0969}{N m}$. Theo @eq:tau-i-alpha, $I = \qty{0.0969}{N m}/\qty{6.25}{rad/s^2} = \qty{0.0155}{kg m^2}$. Trong một công thức, $I = mr^2(g/a - 1)$.

(c) Sau $\qty{1.00}{m}$, $v = at = \qty{0.50}{m/s}$ và $\omega = v/r = \qty{25}{rad/s}$. Vật mất $mgh = \qty{4.903}{J}$. Nó nhận $\tfrac12 mv^2 = \qty{0.0625}{J}$, và bánh xe nhận $\tfrac12 I\omega^2 = \qty{4.84}{J}$. Tổng là $\qty{4.903}{J}$, nên năng lượng khớp. Phần lớn năng lượng đi vào bánh xe. Ma sát của một trục thật làm $I$ đo được lớn quá, nên một phép đo cẩn thận còn đo thời gian bánh xe chậm dần sau khi vật chạm đất.
:::

::: answer exr:motor-power
(a) $\qty{3.95}{N m}$. (b) 967 vòng/phút, $\qty{11.9}{N m}$. (c) $\qty{72}{kJ}$.
:::

::: solution exr:motor-power
(a) 2900 vòng/phút là $\omega = 2900 \times 2\pi/\qty{60}{s} = \qty{303.7}{rad/s}$. Theo @eq:power-torque, $\tau = P/\omega = \qty{1200}{W}/\qty{303.7}{rad/s} = \qty{3.95}{N m}$.

(b) Dây curoa không trượt, nên vành của hai puli chuyển động với cùng tốc độ, như vành của hai bánh răng trong @eq:gear-ratio. Quạt quay với tốc độ $2900 \times 5{,}0/15 = 967$ vòng/phút. Khi không có hao phí, quạt nhận cùng công suất với tốc độ quay bằng một phần ba, nên nó nhận mômen lực gấp ba: $\qty{11.9}{N m}$.

(c) $W = Pt = \qty{1200}{W} \times \qty{60}{s} = \qty{72}{kJ}$.
:::

::: answer exr:bicycle-rim-mass
(b) $\qty{40}{J}$ với vành, $\qty{20}{J}$ với khung. (c) $\qty{1.96}{kJ}$ trong cả hai trường hợp. (d) Bớt ở vành, nhưng chỉ khi cô tăng tốc.
:::

::: solution exr:bicycle-rim-mass
(a) Một vành có khối lượng $m$ và bán kính $R$ là một vành mỏng, nên $I_\mathrm{cm} = mR^2$. Nó lăn không trượt, nên $\omega = v/R$. Theo @eq:rolling-energy, động năng của nó là $\tfrac12mv^2 + \tfrac12mR^2(v/R)^2 = mv^2$. Cùng khối lượng đó trên khung xe chỉ có $\tfrac12mv^2$.

(b) Với vành: $mv^2 = \qty{0.40}{kg} \times (\qty{10}{m/s})^2 = \qty{40}{J}$. Với khung: $\tfrac12mv^2 = \qty{20}{J}$.

(c) Ở tốc độ không đổi, động năng không thay đổi. Công chống lại trọng lực là $mgh = \qty{0.40}{kg} \times \const{g} \times \qty{500}{m} = \qty{1.96}{kJ}$ trong cả hai trường hợp: trọng lượng không phụ thuộc vào chỗ đặt khối lượng.

(d) Trong một lần nước rút, khối lượng trên vành tốn năng lượng gấp đôi khối lượng trên khung. Trên một con dốc dài với tốc độ đều, hai cách như nhau. Cả hai khoản tiết kiệm đều nhỏ: một người cùng chiếc xe đạp nặng 80 kg sinh khoảng 390 kJ công chống lại trọng lực trong cùng con dốc đó.
:::

::: answer exr:ball-rolls-down
(a) $\qty{1.9}{m/s}$. (b) $\tfrac27$, 29 phần trăm. (c) $\qty{2.2}{m/s}$.
:::

::: solution exr:ball-rolls-down
(a) Quả cầu hạ độ cao $h = \qty{0.50}{m} \times \sin\qty{30}{°} = \qty{0.25}{m}$. Lực ma sát nghỉ không sinh công lên nó, nên theo @eq:rolling-energy, $Mgh = \tfrac12Mv^2(1 + \tfrac25)$. Vậy $v = \sqrt{10gh/7} = \sqrt{10 \times \const{g} \times \qty{0.25}{m}/7} = \qty{1.9}{m/s}$ (1,87).

(b) Chuyển động quay có $\tfrac12 \cdot \tfrac25Mv^2$ trong tổng $\tfrac12 \cdot \tfrac75Mv^2$, tức là $\tfrac27$.

(c) $v = \sqrt{2gh} = \qty{2.2}{m/s}$. Hai vật mất cùng một thế năng, nhưng quả cầu dồn $\tfrac27$ thế năng đó vào chuyển động quay, nên phần còn lại cho chuyển động của tâm ít hơn.
:::

::: answer exr:rolling-limit-slope
(a) Lon đầy $\qty{73}{°}$, quả cầu $\qty{46}{°}$, lon rỗng $\qty{33}{°}$, vành $\qty{31}{°}$. (b) Vành. (c) Khối trượt khi dốc hơn $\qty{17}{°}$.
:::

::: solution exr:rolling-limit-slope
(a) Theo @eq:rolling-limit, $\tan\theta \le \mu_s(1 + \beta)/\beta$ với $\beta = I_\mathrm{cm}/MR^2$. Lon đầy: $\tan\theta \le 0{,}30 \times 11 = 3{,}3$, $\theta \le \qty{73}{°}$. Quả cầu: $0{,}30 \times 3{,}5 = 1{,}05$, $\qty{46}{°}$. Lon rỗng: $0{,}30 \times 1{,}87/0{,}87 = 0{,}64$, $\qty{33}{°}$. Vành: $0{,}30 \times 2 = 0{,}60$, $\qty{31}{°}$.

(b) Vành trượt trước. Toàn bộ khối lượng của nó nằm ở vành, nên với mỗi đơn vị gia tốc, lực ma sát phải cho nó mômen lực lớn nhất. Theo @eq:rolling-friction, lực ma sát bằng một nửa thành phần trọng lực dọc theo dốc, phần lớn nhất trong bốn vật.

(c) Một khối trên cùng tấm ván bắt đầu trượt khi $\tan\theta = 0{,}30$, tức là $\qty{17}{°}$. Cả bốn vật đua đều lăn được trên những dốc nghiêng hơn thế, vì lực ma sát giữ một vật đang lăn chỉ là một phần của $Mg\sin\theta$, còn một khối đứng yên cần toàn bộ thành phần đó.
:::

::: answer exr:spool-pull
(a) $\qty{0.50}{m/s^2}$ sang phải, về phía lực kéo. Lực ma sát là $\qty{2.0}{N}$ sang trái. (b) $\qty{1.5}{m/s^2}$ sang phải, và lực ma sát bằng không. (c) $\mu_s \ge 0{,}10$.
:::

::: solution exr:spool-pull
(a) Chọn trục $x$ hướng sang phải và lực ma sát $F_f$ dọc theo $x$, có thể mang dấu bất kì. Với khối tâm, theo @eq:cm-motion, $F + F_f = Ma$. Cuộn chỉ lăn sang phải nếu $a > 0$, và khi đó nó quay theo chiều kim đồng hồ với $\alpha = a/R$. Chọn chiều dương của mômen đối với tâm là chiều kim đồng hồ. Dây kéo sang phải ở khoảng cách $r$ bên dưới tâm, nên mômen của nó là $-rF$ (ngược chiều kim đồng hồ). Lực ma sát tác dụng ở khoảng cách $R$ bên dưới tâm, nên mômen của nó là $-RF_f$. Theo @eq:tau-cm,
$$ -rF - RF_f = I_\mathrm{cm}\frac{a}{R} = \tfrac12MRa . $$
Vậy $F_f = -rF/R - \tfrac12Ma$. Thay vào phương trình thứ nhất: $F(1 - r/R) = \tfrac32Ma$, nên
$$ a = \frac{2F(1 - r/R)}{3M} = \frac{2 \times \qty{3.0}{N} \times 0.50}{3 \times \qty{2.0}{kg}} = \qty{0.50}{m/s^2} . $$
Khi đó $F_f = Ma - F = \qty{1.0}{N} - \qty{3.0}{N} = \qty{-2.0}{N}$: $\qty{2.0}{N}$ hướng sang trái. Cuộn chỉ lăn về phía lực kéo, và dây quấn thêm vào cuộn.

(b) Lúc này mômen của dây là $+rF$. Các bước như trên cho $a = 2F(1 + r/R)/(3M) = \qty{1.5}{m/s^2}$ và $F_f = Ma - F = 0$. Với $r/R = \tfrac12$, riêng sợi dây đã cho cuộn chỉ đúng chuyển động quay ứng với gia tốc của nó, và sàn không cần đẩy.

(c) Phản lực pháp tuyến là $Mg = \qty{19.6}{N}$, nên $\mu_s \ge 2{,}0/19{,}6 = 0{,}10$.
:::

::: answer exr:ball-loop
$h = 2{,}7R$, lớn hơn $2{,}5R$ của khối trượt.
:::

::: hint exr:ball-loop
Ở đỉnh vòng, quả cầu vẫn bám đường ray nếu phản lực pháp tuyến không âm, nên $v^2 \ge gR$ (lấy bán kính quỹ đạo của tâm là $R$, vì $r \ll R$). Theo @eq:rolling-energy, động năng của một quả cầu đặc đang lăn là $\tfrac7{10}Mv^2$, và lực ma sát nghỉ không sinh công. Viết năng lượng ở điểm xuất phát và ở đỉnh vòng, cao hơn điểm thấp nhất $2R$.
:::

::: answer exr:stick-on-ice
(a) $v_\mathrm{cm} = J/M$. (b) $\omega = 6J/(ML)$. (c) Điểm cách đầu bị đánh $\tfrac23L$.
:::

::: solution exr:stick-on-ice
(a) Trong lúc đánh, lực của bàn tay là lực nằm ngang duy nhất, nên theo @eq:cm-motion động lượng của thanh tăng thêm $J$: $Mv_\mathrm{cm} = J$.

(b) Lực tác dụng ở cách tâm $L/2$, vuông góc với thanh, nên mômen của nó đối với khối tâm là $F L/2$. Theo @eq:tau-cm, $I_\mathrm{cm}\,\mathrm{d}\omega/\mathrm{d}t = FL/2$. Cộng lại trong suốt cú đánh ngắn: $I_\mathrm{cm}\omega = JL/2$. Với $I_\mathrm{cm} = \tfrac1{12}ML^2$, $\omega = 6J/(ML)$.

(c) Một điểm cách tâm một khoảng $x$, ở phía xa cú đánh, có vận tốc $v_\mathrm{cm} - \omega x$. Vận tốc này bằng không khi $x = v_\mathrm{cm}/\omega = L/6$. Điểm đó cách đầu bị đánh $L/2 + L/6 = \tfrac23L$. Đầu bị đánh chuyển động với tốc độ $v_\mathrm{cm} + \omega L/2 = 4J/M$, gấp bốn lần tâm.
:::

::: answer exr:yo-yo-pull-up
(a) $\qty{0.49}{N}$, bằng trọng lượng. (b) $\qty{109}{rad/s^2}$. (c) $\qty{0.55}{m/s^2}$ hướng lên.
:::

::: solution exr:yo-yo-pull-up
(a) Tâm không chuyển động, nên theo @eq:cm-motion các lực tác dụng lên yo-yo có tổng bằng không: $F_T = Mg = \qty{0.050}{kg} \times \const{g} = \qty{0.49}{N}$.

(b) Lực căng tác dụng ở cách tâm $r$. Theo @eq:tau-cm, $\alpha = F_Tr/I_\mathrm{cm} = Mgr/(\tfrac12MR^2) = 2gr/R^2 = 2 \times \const{g} \times \qty{0.0050}{m}/(\qty{0.030}{m})^2 = \qty{109}{rad/s^2}$.

(c) Dây rời khỏi trục, vốn không chuyển động, với tốc độ $\omega r$. Vậy bàn tay đi lên với tốc độ $\omega r$ và gia tốc $\alpha r = \qty{109}{rad/s^2} \times \qty{0.0050}{m} = \qty{0.545}{m/s^2}$. Gia tốc này khoảng $g/18$. Người chơi yo-yo làm việc này bằng những cú giật tay ngắn, không phải bằng một lực kéo đều.
:::

::: answer exr:race-lab-full-can
(a) $0{,}16 \pm 0{,}01$. (b) $0{,}43 \pm 0{,}01$, lớn hơn 0,4 ba lần độ bất định. (c) $0{,}13 \pm 0{,}01$.
:::

::: solution exr:race-lab-full-can
(a) Từ $L = \tfrac12at^2$ và @eq:rolling-acceleration, $1 + \beta = g\sin\theta\,t^2/(2L)$, với $\sin\theta = h/L = 0{,}174$. Với $t = \qty{1.164}{s}$, $\beta = \const{g} \times 0{,}174 \times (\qty{1.164}{s})^2/(2 \times \qty{1.000}{m}) - 1 = \qty{0.156}{}$. Độ bất định của $1 + \beta$ là $2 \times 0{,}007/1{,}164 = 1{,}2$ phần trăm của 1,156, tức là 0,014. Vậy $\beta = 0{,}16 \pm 0{,}01$.

(b) Với $t = \qty{1.296}{s}$, $\beta = 0{,}43 \pm 0{,}01$. Giá trị này lớn hơn 0,4, giá trị của một quả cầu đặc, ba lần độ bất định của nó. Quả cầu chậm hơn lí thuyết 1,2 phần trăm thời gian của nó.

(c) Dự đoán cho quả cầu là $\qty{1.281}{s}$, nên thời gian của nó dài hơn theo thừa số $1{,}296/1{,}281 = 1{,}012$. Thời gian đã hiệu chỉnh của lon là $\qty{1.164}{s}/1{,}012 = \qty{1.150}{s}$, và khi đó $\beta = 0{,}13 \pm 0{,}01$. Giá trị này lớn hơn giá trị khi chỉ có vỏ thép quay, 0,10, và nhỏ hơn nhiều so với giá trị của một lon mà súp quay như một vật rắn, 0,5. Vậy phần lớn súp không quay. Một ít súp quay theo thành lon, hoặc súp sóng sánh trong hộp mất một phần năng lượng thành nhiệt.
:::

::: answer exr:crab-age
(b) 1250 năm vào năm 1982 và 1279 năm vào năm 2026, so với tuổi thật là 928 và 972 năm. (c) $n \approx 2{,}3$.
:::

::: solution exr:crab-age
(a) Từ $\mathrm{d}f/\mathrm{d}t = -kf^3$, $\mathrm{d}(f^{-2})/\mathrm{d}t = -2f^{-3}\,\mathrm{d}f/\mathrm{d}t = 2k$. Vậy $f^{-2}$ tăng theo một đường thẳng: $f^{-2} - f_0^{-2} = 2kt$, trong đó $f_0$ là tần số lúc sinh ra và $t$ là tuổi. Nếu $f_0 \gg f$, $t = 1/(2kf^2) = f/(2kf^3) = f/(2|\dot f|)$.

(b) Mục đầu tiên có $f = \qty{30.0592}{Hz}$ và $\dot f = \qty{-3.8101e-10}{Hz/s}$, nên $\tau_c = \qty{30.0592}{Hz}/(2 \times \qty{3.8101e-10}{Hz/s}) = \qty{3.945e10}{s}$, tức là 1250 năm. Mục cuối cùng cho $\tau_c = \qty{4.037e10}{s}$, 1279 năm. Tuổi thật là $1982 - 1054 = 928$ và $2026 - 1054 = 972$ năm. Sao xung trẻ hơn $\tau_c$, vì lúc sinh ra nó không quay nhanh hơn bây giờ nhiều, hoặc vì sự hãm của nó không theo $f^3$.

(c) Viết $\tau_c = -f/(2\dot f)$. Khi đó
$$ \frac{\mathrm{d}\tau_c}{\mathrm{d}t} = -\frac{\dot f^2 - f\ddot f}{2\dot f^2} = \frac{n - 1}{2} , $$
vì $\dot f = -kf^n$ cho $\ddot f = -nkf^{n-1}\dot f = nf^{-1}\dot f^2$, nên $f\ddot f/\dot f^2 = n$. Từ câu (b), $\tau_c$ tăng 29 năm trong 44,7 năm, nên $\mathrm{d}\tau_c/\mathrm{d}t = 0{,}66$ và $n = 2{,}3$. Các đột biến làm $\dot f$ thay đổi theo từng bậc và làm giá trị này nhỏ đi: giữa các lần đột biến, Lyne và các đồng nghiệp tìm được $n = 2{,}51$ [@lyne1993].
:::
