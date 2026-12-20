---
title: Lời giải
source: content/M2-oscillations-and-waves/12-interference/solutions.md
source_hash: "b5d42152"
translator: agent:m1ch13
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itf-two-sources
1. Âm nhỏ. $\Delta = \qty{3.95}{m} - \qty{3.20}{m} = \qty{0.75}{m} = 1{,}5\lambda$, tức là $(n + \frac{1}{2})\lambda$ với $n = 1$.
2. Bước sóng giảm một nửa, nên theo @eq:itf-far-angles $\sin\theta$ của mỗi hướng âm nhỏ giảm một nửa. Các hướng âm nhỏ dịch về phía đường trung trực, và số hướng âm nhỏ tăng khoảng gấp đôi, vì điều kiện $|\Delta| \le d$ bây giờ chứa khoảng gấp đôi số nửa bước sóng.
3. $I/I_1 = 4\cos^2(\pi/6) = 4 \times 3/4 = 3$.
4. Ở gần các loa, hai khoảng cách khác nhau, nên hai biên độ khác nhau: mỗi biên độ giảm theo $1/r$. Hai sóng không thể triệt tiêu hoàn toàn, và cường độ nhỏ nhất là $(\sqrt{I_1} - \sqrt{I_2})^2$, không phải bằng không. Mặt đất cũng phản xạ một phần âm.
:::

::: answer chk:itf-coherence
1. Âm nhỏ. Trên đường trung trực $\Delta = 0$, và với $\varphi_1 - \varphi_2 = \pi$ độ lệch pha là $\phi = \pi$.
2. $\qty{0.5}{s}$. Hình ảnh giao thoa đi qua điểm đó $|f_2 - f_1| = \qty{2}{Hz}$ lần mỗi giây, nên một chu kì từ to tới to kéo dài $1/(\qty{2}{Hz}) = \qty{0.5}{s}$.
3. Không kết hợp: $I_1 + I_1 = 2I_1$. Kết hợp và cùng pha: $4I_1$.
4. Ánh sáng của mỗi đèn đến từ rất nhiều nguyên tử, và pha của nó thay đổi ngẫu nhiên, nhanh hơn nhiều so với khả năng theo dõi của mắt. Pha của hai đèn thay đổi không liên quan với nhau, nên hai đèn là hai nguồn không kết hợp, và theo @eq:itf-incoherent cường độ của chúng cộng lại. Tấm bìa chia một chùm sáng, nên cả hai phần mang cùng những thay đổi pha, và độ lệch pha của chúng không đổi.
:::

::: answer chk:itf-many-sources
1. Theo @eq:itf-many-width, $\sin\theta = \lambda/(Nd) = \lambda/(10 \times \lambda/2) = 0{,}2$, nên $\theta = \qty{11.5}{°}$. Không có chùm sóng chính thứ hai, vì khoảng cách $\lambda/2$ ngắn hơn một bước sóng.
2. Mỗi mũi tên chỉ ngược với mũi tên trước nó: phải, trái, phải, trái. Bốn mũi tên kết thúc tại chỗ mũi tên đầu bắt đầu, nên tổng bằng không và cường độ bằng không. @eq:itf-many-intensity cũng cho kết quả này: $\sin^2(2\pi) = 0$ còn $\sin^2(\pi/2) = 1$.
3. Đổi dấu bước pha $\phi_0$: làm trễ nhiều nhất các nguồn ở đầu kia của dãy. Theo @eq:itf-steer, khi đó $\sin\theta_0$ đổi dấu.
4. Từ các hướng khác. Giá trị trung bình của @eq:itf-many-intensity trên một chu kì của $\phi$ là $8 I_1$, tổng cường độ của tám nguồn. Giao thoa lấy cường độ từ các hướng nằm giữa các đỉnh chính và đưa nó vào các đỉnh chính hẹp.
:::

::: answer chk:itf-diffraction
1. Theo @eq:itf-gap-zero, $\sin\theta = \lambda/a = 1/4$, nên $\theta = \qty{14.5}{°}$ ở mỗi bên.
2. Bước sóng của tiếng nói từ vài xentimét tới vài mét, cỡ độ rộng của một cánh cửa, nên âm lan ra khắp phòng. Bước sóng của ánh sáng, khoảng $\qty{0.5}{\mu m}$, nhỏ hơn cánh cửa khoảng một triệu lần, nên ánh sáng đi qua theo đường thẳng và tạo ra một bóng sắc nét.
3. Với góc nhỏ, dải giữa rộng $2L\lambda/a$, nên nó rộng gấp đôi.
4. Trên một mặt sóng phẳng rộng vô hạn, các sóng con của mọi điểm chỉ tới cùng pha ở phía thẳng trước. Ở hai bên, chúng tới với mọi pha và triệt tiêu nhau. Đường bao của chúng là một mặt phẳng đi thẳng tới. Đây là trường hợp $a \to \infty$ của @eq:itf-gap-zero, cho độ loe $\lambda/a \to 0$.
:::

## Bài tập

::: answer exr:itf-ripple-speed
(a) $\lambda = \qty{2.34}{cm}$. (b) $v = \qty{0.234}{m/s}$. (c) Hai đường ở mỗi bên, ở $\qty{17}{°}$ và $\qty{61}{°}$.
:::

::: solution exr:itf-ripple-speed
(a) Đường nước đứng yên đầu tiên ở xa có $\Delta = \lambda/2$, nên theo @eq:itf-far-angles $\sin\theta = \lambda/(2d)$, và $\lambda = 2d\sin\theta = 2(\qty{4.0}{cm})\sin 17^\circ = \qty{2.34}{cm}$. (b) $v = f\lambda = (\qty{10.0}{Hz})(\qty{0.0234}{m}) = \qty{0.234}{m/s}$. Giá trị này gần với tốc độ của gợn sóng $\qty{10}{Hz}$ trên nước sạch theo hệ thức tán sắc của Chương 10, khoảng $\qty{0.24}{m/s}$. (c) Các đường nước đứng yên có $\sin\theta = (n + \frac{1}{2})\lambda/d$, với $\lambda/d = 0{,}585$. Với $n = 0$, $\sin\theta = 0{,}292$, $\theta = \qty{17}{°}$. Với $n = 1$, $\sin\theta = 0{,}878$, $\theta = \qty{61}{°}$. Với $n = 2$, $\sin\theta = 1{,}46$, không có góc nào như vậy. Vậy có hai đường nước đứng yên ở mỗi bên.
:::

::: answer exr:itf-hyperbola-equation
(d) Đường cong cắt $S_1 S_2$ tại $(0, \Delta/2)$, nơi $r_1 = (d - \Delta)/2$ và $r_2 = (d + \Delta)/2$.
:::

::: solution exr:itf-hyperbola-equation
(a) $r_2^2 - r_1^2 = x^2 + (y + d/2)^2 - x^2 - (y - d/2)^2 = 2yd$. (b) Với $r_2 = r_1 + \Delta$, $r_2^2 - r_1^2 = 2r_1\Delta + \Delta^2$. Cho biểu thức này bằng $2yd$: $r_1 = (2yd - \Delta^2)/(2\Delta)$. Khoảng cách là số dương, và $\Delta > 0$, nên $2yd > \Delta^2$, và $y > \Delta^2/(2d) > 0$. Đường cong nằm ở phía $S_1$. (c) Bình phương (b) và cho nó bằng $x^2 + y^2 - yd + d^2/4$:
$$ x^2 + y^2 - yd + \frac{d^2}{4} = \frac{y^2d^2}{\Delta^2} - yd + \frac{\Delta^2}{4}. $$
Các số hạng $-yd$ triệt tiêu nhau. Gom các số hạng: $y^2(d^2 - \Delta^2)/\Delta^2 - x^2 = (d^2 - \Delta^2)/4$. Chia cho $(d^2 - \Delta^2)/4$ để được @eq:itf-hyperbola. (d) Tại $x = 0$, @eq:itf-hyperbola cho $y = \Delta/2$. Khi đó $r_1 = d/2 - \Delta/2$ và $r_2 = d/2 + \Delta/2$, và $r_2 - r_1 = \Delta$.
:::

::: answer exr:itf-stage-seat
(a) $\Delta = \qty{1.165}{m}$. (b) $\qty{147}{Hz}$, $\qty{442}{Hz}$ và $\qty{736}{Hz}$. (c) $\qty{1.187}{m}$, lớn hơn $\qty{1.9}{%}$. (d) $0{,}0030$ cường độ của loa L.
:::

::: solution exr:itf-stage-seat
(a) Ghế cách L $\qty{1.0}{m}$ theo chiều ngang và cách R $\qty{7.0}{m}$ theo chiều ngang. Vậy $r_\mathrm{L} = \sqrt{(\qty{20}{m})^2 + (\qty{1.0}{m})^2} = \qty{20.025}{m}$ và $r_\mathrm{R} = \sqrt{(\qty{20}{m})^2 + (\qty{7.0}{m})^2} = \qty{21.190}{m}$, và $\Delta = r_\mathrm{R} - r_\mathrm{L} = \qty{1.165}{m}$. (b) Âm nhỏ cần $\Delta = (n + \frac{1}{2})\lambda$, nên $f = (n + \frac{1}{2})v/\Delta = (n + \frac{1}{2})(\qty{294.4}{Hz})$: $\qty{147}{Hz}$, $\qty{442}{Hz}$ và $\qty{736}{Hz}$. Tần số tiếp theo, $\qty{1030}{Hz}$, cao hơn $\qty{800}{Hz}$. (c) Khoảng cách từ trung điểm là $r = \sqrt{(\qty{20}{m})^2 + (\qty{3.0}{m})^2} = \qty{20.22}{m}$, nên $\sin\theta = 3{,}0/20{,}22 = 0{,}1484$ và $d\sin\theta = \qty{1.187}{m}$. Giá trị này lớn hơn $\qty{1.9}{%}$, đúng như $d^2\cos^2\theta/(8r^2) = 0{,}019$ dự đoán: ghế chỉ cách sân khấu $2{,}5d$. (d) $A_\mathrm{R}/A_\mathrm{L} = r_\mathrm{L}/r_\mathrm{R} = 0{,}945$. Ở một âm nhỏ, hai sóng ngược pha, và $I/I_\mathrm{L} = (1 - 0{,}945)^2 = 0{,}0030$, thấp hơn khoảng 25 dB so với riêng loa L. Hai biên độ khác nhau, nên hai sóng không triệt tiêu hoàn toàn. Trong một hội trường thật, tiếng vọng lấp các chỗ âm nhỏ nhiều hơn nhiều.
:::

::: answer exr:itf-unequal
(a) $\qty{0.436}{Pa}$. (b) $1{,}46$ lần. (c) $\qty{0.50}{Pa}$ và $\qty{0.10}{Pa}$.
:::

::: solution exr:itf-unequal
(a) Theo các bước của @eq:itf-two-general, $A^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\phi = 0{,}09 + 0{,}04 + 2(0{,}30)(0{,}20)(0{,}5) = \qty{0.19}{Pa^2}$, nên $A = \qty{0.436}{Pa}$. (b) Tỉ số các cường độ bằng tỉ số các bình phương: $0{,}19/(0{,}09 + 0{,}04) = 0{,}19/0{,}13 = 1{,}46$. (c) Lớn nhất là $A_1 + A_2 = \qty{0.50}{Pa}$, tại $\phi = 0$. Nhỏ nhất là $A_1 - A_2 = \qty{0.10}{Pa}$, tại $\phi = \pi$.
:::

::: answer exr:itf-energy-sphere
(c) $1 + \sin(kd)/(kd) = 0{,}991$, với $kd = 12{,}46$. (d) Mỗi nguồn đẩy ngược lại áp suất của nguồn kia, nên các nguồn thực hiện nhiều công hơn.
:::

::: hint exr:itf-energy-sphere
(a) Trong không gian, hướng đó hợp với đường thẳng $S_1 S_2$ góc $90^\circ - \theta$. Diện tích của một dải mặt cầu giữa $u$ và $u + \mathrm{d}u$ là $2\pi r^2\,\mathrm{d}u$, như nhau với mọi $u$. (b) Lấy tích phân $I = 2I_1[1 + \cos(kdu)]$ trên mặt cầu, với $4\pi r^2 I_1 = P_1$. (c) $k = 2\pi/\lambda$ với $\lambda = \qty{0.5044}{m}$ và $d = \qty{1.00}{m}$. (d) Khi $d \ll \lambda$, hai nguồn hoạt động như một nguồn có biên độ gấp đôi, cho công suất gấp bốn. Một màng loa chuyển động với một tốc độ cho trước thực hiện công chống lại áp suất tại mặt của nó. Sóng của nguồn kia cộng thêm vào áp suất này, cùng pha với chuyển động, nên mỗi bộ khuếch đại đưa nhiều công suất hơn vào loa [@pierce2019].
:::

::: answer exr:itf-reversed-bass
(a) Đấu ngược: $0$, $0{,}78$ và $2{,}52$. Đấu đúng: $4$, $3{,}22$ và $1{,}48$. (b) $d = 11{,}7\lambda$; giá trị trung bình vẫn là $2I_1$. (c) Với âm trầm, $d < \lambda/2$, nên việc đấu ngược làm âm yếu đi theo phần lớn các hướng.
:::

::: solution exr:itf-reversed-bass
(a) $\lambda = (\qty{343}{m/s})/(\qty{50}{Hz}) = \qty{6.86}{m}$, nên $kd = 2\pi(2{,}0)/6{,}86 = 1{,}832$. Khi dây bị đấu ngược, $\phi = kd\sin\theta + \pi$, và $I/I_1 = 2 - 2\cos(kd\sin\theta)$. Tại $\theta = 0$, $I/I_1 = 0$. Tại $\qty{30}{°}$, $kd\sin\theta = 0{,}916$ và $I/I_1 = 2 - 2(0{,}609) = 0{,}78$. Tại $\qty{90}{°}$, $I/I_1 = 2 - 2\cos 1{,}832 = 2 + 2(0{,}258) = 2{,}52$. Khi đấu đúng, $I/I_1 = 2 + 2\cos(kd\sin\theta)$: $4$, $3{,}22$ và $1{,}48$. (b) $\lambda = \qty{0.1715}{m}$, nên $d/\lambda = 11{,}7$. Hình ảnh giao thoa có nhiều đường âm to và đường âm nhỏ. Việc đấu ngược dịch mỗi đường đi nửa khoảng cách giữa hai đường, nhưng trên một khoảng hướng chứa nhiều đường, giá trị trung bình vẫn là $2I_1$. (c) Với âm trầm, người nghe ở trước hai loa ngồi gần $\theta = 0$, nơi cặp loa đấu ngược triệt tiêu nhau. Giá trị trung bình theo mọi hướng cũng giảm, vì $|\phi - \pi| < \qty{1.9}{rad}$ theo mọi hướng. Với âm cao, chỉ vị trí của các đường thay đổi. Một căn phòng có tường cứng làm thay đổi các con số, nhưng sự mất âm trầm vẫn còn.
:::

::: answer exr:itf-phone-clocks
(a) $\qty{0.10}{Hz}$. (b) 50 phần triệu. (c) $\qty{10}{mPa}$ và $\qty{8}{mPa}$. (e) $\qty{1}{s}$.
:::

::: solution exr:itf-phone-clocks
(a) Các cực tiểu ở $4$, $14$, $24$, $34$, $44$ và $\qty{54}{s}$, cách nhau $\qty{10}{s}$. Độ lệch pha tăng một vòng trong $\qty{10}{s}$, nên theo @eq:itf-two-tones $|f_2 - f_1| = 1/(\qty{10}{s}) = \qty{0.10}{Hz}$. (b) $(\qty{0.10}{Hz})/(\qty{2000}{Hz}) = 5{,}0 \times 10^{-5}$, tức là 50 phần triệu. (c) Biên độ lớn nhất là $A_1 + A_2 = \qty{18}{mPa}$ và nhỏ nhất là $A_1 - A_2 = \qty{2}{mPa}$. Vậy $A_1 = \qty{10}{mPa}$ và $A_2 = \qty{8}{mPa}$. (d) Độ lớn của tổng là $|A_1 + A_2e^{i\phi}|$. Gần $\phi = 0$ nó chỉ thay đổi theo $\phi^2$, nên các cực đại rộng. Gần $\phi = \pi$ hai mũi tên gần như triệt tiêu nhau, và một góc quay nhỏ của mũi tên thứ hai làm tổng nhỏ của chúng thay đổi một phần lớn, nên các cực tiểu nhọn. (e) Một phần mười của chu kì $\qty{10}{s}$ là $\qty{1}{s}$.
:::

::: answer exr:itf-two-fans
(a) $\qty{8.0e-6}{W/m^2}$, cao hơn quạt to hơn 2,0 dB. (b) $\qty{1.57e-5}{W/m^2}$ và $\qty{2.5e-7}{W/m^2}$.
:::

::: solution exr:itf-two-fans
(a) Theo @eq:itf-incoherent các cường độ cộng lại: $\qty{3.0e-6}{W/m^2} + \qty{5.0e-6}{W/m^2} = \qty{8.0e-6}{W/m^2}$. Giá trị này cao hơn quạt to hơn $10\log_{10}(8{,}0/5{,}0) = 2{,}0$ dB. (b) Theo @eq:itf-two-general, lớn nhất là $(\sqrt{3{,}0} + \sqrt{5{,}0})^2 \times \qty{1e-6}{W/m^2} = \qty{1.57e-5}{W/m^2}$, và nhỏ nhất là $(\sqrt{5{,}0} - \sqrt{3{,}0})^2 \times \qty{1e-6}{W/m^2} = \qty{2.5e-7}{W/m^2}$.
:::

::: answer exr:itf-partial-coherence
(c) Độ tương phản $0{,}637$; $I/I_1$ từ $0{,}73$ tới $3{,}27$. (d) $\chi_\mathrm{m} \to 0$: độ tương phản bằng 1, hình ảnh giao thoa kết hợp. $\chi_\mathrm{m} = \pi$: độ tương phản bằng 0, các cường độ cộng lại.
:::

::: hint exr:itf-partial-coherence
(a) Lấy trung bình của $\cos(\phi_P + \chi) = \cos\phi_P\cos\chi - \sin\phi_P\sin\chi$. Trung bình của $\sin\chi$ trên một khoảng đối xứng quanh không bằng không, và trung bình của $\cos\chi$ là $\sin\chi_\mathrm{m}/\chi_\mathrm{m}$. (b) Giá trị lớn nhất và nhỏ nhất của $\langle I\rangle$ đạt tại $\cos\phi_P = \pm 1$. (c) $\sin(\pi/2)/(\pi/2) = 2/\pi = 0{,}637$. (d) $\sin\chi_\mathrm{m}/\chi_\mathrm{m} \to 1$ khi $\chi_\mathrm{m} \to 0$, và $\sin\pi = 0$.
:::

::: answer exr:itf-three-phasors
(a) $I = I_1(1 + 2\cos\phi)^2$. (b) $\phi = 2\pi/3$ và $\phi = 4\pi/3$. (c) $I = I_1$, bằng $1/9$ của đỉnh chính $9 I_1$.
:::

::: solution exr:itf-three-phasors
(a) Lấy biên độ phức của nguồn giữa là $A_1$. Khi đó nguồn thứ nhất sớm pha $\phi$ và nguồn thứ ba trễ pha $\phi$, nên tổng là $A_1(e^{i\phi} + 1 + e^{-i\phi}) = A_1(1 + 2\cos\phi)$. Đây là một số thực: tổng hướng theo mũi tên giữa, như @fig:itf-exr-three-phasors cho thấy. Cường độ tỉ lệ với bình phương của nó, nên $I = I_1(1 + 2\cos\phi)^2$. (b) $I = 0$ khi $\cos\phi = -1/2$, tức là tại $\phi = 2\pi/3$ và $\phi = 4\pi/3$. Tại $\phi = 2\pi/3$ ba mũi tên tạo thành một tam giác đều. (c) Tại $\phi = \pi$, $1 + 2\cos\pi = -1$, nên $I = I_1$. Đỉnh chính tại $\phi = 0$ có $I = 9I_1$, nên đỉnh phụ bằng $1/9$ của nó. (d) Với $N = 3$, @eq:itf-many-intensity cho $I_1\sin^2(3\phi/2)/\sin^2(\phi/2)$. Với $\sin 3x = \sin x\,(3 - 4\sin^2 x)$ và $x = \phi/2$, tỉ số là $(3 - 4\sin^2(\phi/2))^2$. Vì $4\sin^2(\phi/2) = 2 - 2\cos\phi$, tỉ số này bằng $(1 + 2\cos\phi)^2$.
:::

::: answer exr:itf-column-speaker
(a) $\theta = \qty{22.4}{°}$. (b) Trên $\qty{2.29}{kHz}$. (c) Tại $\qty{34.9}{°}$ phía trên và phía dưới phương ngang.
:::

::: solution exr:itf-column-speaker
(a) Bước sóng là $\lambda = v/f = \qty{0.343}{m}$. Theo @eq:itf-many-width, $\sin\theta = \lambda/(Nd) = \qty{0.343}{m}/(6 \times \qty{0.15}{m}) = 0{,}381$, nên $\theta = \qty{22.4}{°}$. (b) Một chùm sóng chính thứ hai cần $\lambda/d \le 1$, tức là $\lambda \le d$. Vậy $f \ge v/d = (\qty{343}{m/s})/(\qty{0.15}{m}) = \qty{2.29}{kHz}$. (c) Ở $\qty{4.0}{kHz}$, $\lambda = \qty{0.08575}{m}$, và đỉnh chính thứ hai ở $\sin\theta = \lambda/d = 0{,}08575/0{,}15 = 0{,}572$, nên $\theta = \qty{34.9}{°}$ phía trên và phía dưới phương ngang. Các chùm sóng này mạnh bằng chùm sóng chính. Chúng đưa các âm cao lên trần và xuống sàn, và tiếng vọng làm lời nói bị nhòe. Loa cột được làm ra để ngăn đúng điều này.
:::

::: answer exr:itf-five-g-panel
(a) $d = \qty{4.59}{cm}$. (b) 16 ăng ten.
:::

::: solution exr:itf-five-g-panel
(a) Bước sóng là $\lambda = c/f = \const{c}/(\qty{3.5e9}{Hz}) = \qty{0.0857}{m}$. Theo @eq:itf-grating với $\theta_0 = \qty{60}{°}$, $d < \lambda/(1 + \sin\qty{60}{°}) = \qty{0.0857}{m}/1{,}866 = \qty{0.0459}{m}$. Vậy khoảng cách lớn nhất là $\qty{4.59}{cm}$. (b) Theo @eq:itf-many-width, điểm không đầu tiên ở $\sin\theta = \lambda/(Nd)$. Nó cách chùm sóng ít hơn $\qty{7}{°}$ khi $\lambda/(Nd) < \sin\qty{7}{°} = 0{,}1219$, tức là khi $N > \lambda/(d\sin\qty{7}{°}) = \qty{0.0857}{m}/(\qty{0.045}{m} \times 0{,}1219) = 15{,}6$. Vậy hàng cần 16 ăng ten. Khi đó hàng dài $16 \times \qty{4.5}{cm} = \qty{72}{cm}$, và điểm không đầu tiên của nó ở $\sin\theta = 0{,}0857/0{,}72 = 0{,}119$, $\theta = \qty{6.8}{°}$.
:::

::: answer exr:itf-phase-vs-delay
(a) $\phi_0 = \qty{1.766}{rad}$. (b) Chùm sóng chuyển tới $\qty{18.7}{°}$, và một búp cách tử xuất hiện ở $\qty{55.3}{°}$ phía bên kia. (c) $\Delta t = \qty{187}{\mu s}$.
:::

::: solution exr:itf-phase-vs-delay
(a) Ở $\qty{1.5}{kHz}$, $\lambda = v/f = \qty{0.2287}{m}$ và $k = 2\pi/\lambda = \qty{27.48}{rad/m}$. Theo @eq:itf-steer, $\phi_0 = kd\sin\theta_0 = \qty{27.48}{rad/m} \times \qty{0.10}{m} \times 0{,}6428 = \qty{1.766}{rad}$. (b) Ở $\qty{3.0}{kHz}$ số sóng lớn gấp đôi, $k = \qty{54.95}{rad/m}$. Với cùng $\phi_0$, $\sin\theta_0 = \phi_0/(kd) = 1{,}766/(54{,}95 \times 0{,}10) = 0{,}3214$, nên chùm sóng đi tới $\qty{18.7}{°}$. Bước sóng bây giờ là $\lambda = \qty{0.1143}{m}$. Một búp cách tử ở $\sin\theta = \sin\theta_0 - \lambda/d = 0{,}3214 - 1{,}143 = -0{,}822$, tức là ở $\qty{55.3}{°}$ phía bên kia đường trung trực. (c) Theo bài học, $\Delta t = d\sin\theta_0/v = \qty{0.10}{m} \times 0{,}6428/(\qty{343}{m/s}) = \qty{187}{\mu s}$. Một độ trễ thời gian $\Delta t$ là bước pha $\phi_0 = \omega\Delta t$ ở tần số góc $\omega$, và $k = \omega/v$. Vậy $\sin\theta_0 = \phi_0/(kd) = v\Delta t/d$, không phụ thuộc vào $\omega$. Chùm sóng ở yên tại $\qty{40}{°}$ với mọi tần số. Ở $\qty{3.0}{kHz}$ dàn loa này vẫn có một búp cách tử, ở $\sin\theta = 0{,}6428 - 1{,}143 = -0{,}500$, tức là $\qty{30.0}{°}$ phía bên kia, vì $d$ lớn hơn $\lambda/(1 + \sin\qty{40}{°}) = \qty{0.0696}{m}$.
:::

::: answer exr:itf-array-energy
Giá trị trung bình là $N I_1$.
:::

::: hint exr:itf-array-energy
Viết $I/I_1 = |\sum_j e^{-ij\phi}|^2$ thành tích của tổng với liên hợp phức của nó, một tổng kép theo $j$ và $l$ của $e^{-i(j - l)\phi}$. Trên một chu kì của $\phi$, giá trị trung bình của $e^{-im\phi}$ bằng không với mọi số nguyên $m \neq 0$, và bằng 1 khi $m = 0$. Đếm các số hạng có $j = l$. Phần giải thích bằng lời: so sánh tổng công suất của $N$ nguồn với công suất mà một nguồn phát ra, và nói đỉnh chính lấy công suất của nó từ đâu.
:::

::: answer exr:itf-ripple-gap
(a) $a = \qty{1.0}{cm}$: không có điểm không. $a = \qty{3.0}{cm}$: $\qty{30.0}{°}$. $a = \qty{6.0}{cm}$: $\qty{14.5}{°}$. (b) Xa hơn khoảng $\qty{0.67}{cm}$, $\qty{6.0}{cm}$ và $\qty{24}{cm}$. (c) Khe $\qty{1.0}{cm}$.
:::

::: solution exr:itf-ripple-gap
(a) Theo @eq:itf-gap-zero, $\sin\theta = \lambda/a$. Với $a = \qty{1.0}{cm}$, $\lambda/a = 1{,}5$, lớn hơn 1, nên không có điểm không. Với $a = \qty{3.0}{cm}$, $\lambda/a = 0{,}50$ và $\theta = \qty{30.0}{°}$. Với $a = \qty{6.0}{cm}$, $\lambda/a = 0{,}25$ và $\theta = \qty{14.5}{°}$. (b) Hình ảnh ở xa hình thành ở xa hơn khoảng $a^2/\lambda$: $(\qty{1.0}{cm})^2/\qty{1.5}{cm} = \qty{0.67}{cm}$, $(\qty{3.0}{cm})^2/\qty{1.5}{cm} = \qty{6.0}{cm}$ và $(\qty{6.0}{cm})^2/\qty{1.5}{cm} = \qty{24}{cm}$. (c) Khe $\qty{1.0}{cm}$ hẹp hơn một bước sóng. Sau khe, các ngọn sóng là các nửa đường tròn có tâm ở khe, như thể có một nguồn nhỏ đặt trong khe.
:::

::: answer exr:itf-foil-slit
(a) $a = \qty{0.15}{mm}$. (b) $a^2/\lambda = \qty{3.5}{cm}$, nhỏ hơn nhiều so với $\qty{3.0}{m}$.
:::

::: solution exr:itf-foil-slit
(a) Các chỗ tối cách điểm giữa $\qty{13}{mm}$ ở mỗi bên. Vậy $\tan\theta = \qty{13}{mm}/\qty{3.0}{m} = 0{,}00433$. Với góc nhỏ này $\sin\theta \approx \tan\theta$. Theo @eq:itf-gap-zero, $a = \lambda/\sin\theta = \qty{650}{nm}/0{,}00433 = \qty{0.150}{mm}$. (b) $a^2/\lambda = (\qty{0.150}{mm})^2/\qty{650}{nm} = \qty{3.5}{cm}$. Bức tường ở xa hơn khoảng 90 lần, nên nó ở vùng xa.
:::

::: answer exr:itf-radio-hill
(a) Khoảng $\qty{80}{m}$. (b) Khoảng $\qty{13}{m}$. Đài FM phục vụ thung lũng tốt hơn.
:::

::: solution exr:itf-radio-hill
(a) Với đài FM, $\lambda = c/f = \const{c}/(\qty{100e6}{Hz}) = \qty{3.00}{m}$, và $\sqrt{\lambda L} = \sqrt{\qty{3.00}{m} \times \qty{2000}{m}} = \qty{77}{m}$. (b) Với 5G, $\lambda = \const{c}/(\qty{3.5e9}{Hz}) = \qty{0.0857}{m}$, và $\sqrt{\lambda L} = \sqrt{\qty{0.0857}{m} \times \qty{2000}{m}} = \qty{13}{m}$. Tín hiệu FM vẫn tới được vài chục mét dưới các tia thẳng, nên nó tới được các ngôi nhà ở thấp trong thung lũng. Tín hiệu 5G tắt dần khoảng $\qty{13}{m}$ dưới các tia, nông hơn khoảng 6 lần. Đây chỉ là các ước lượng về cỡ độ lớn: tín hiệu giảm dần dưới các tia, và mặt đất và các tòa nhà phản xạ sóng. Vì lí do này các mạng di động dùng nhiều máy phát hơn, còn các đài FM phủ sóng vùng đồi núi từ ít trạm hơn.
:::

::: answer exr:itf-gap-halfwidth
(a) $\sin\theta = 0{,}443\,\lambda/a$. (b) $\theta = \qty{5.45}{°}$, gần với $\qty{5.5}{°}$.
:::

::: hint exr:itf-gap-halfwidth
(a) Đặt $x = \Phi/2$. Nửa công suất nghĩa là $\sin x/x = 1/\sqrt{2}$. Nghiệm giữa 0 và $\pi$ là $x = 1{,}392$. Sau đó dùng $\Phi = ka\sin\theta = 2\pi(a/\lambda)\sin\theta$. (b) Dùng kết quả của (a) với $a = Nd$. Để giải thích sự khớp nhau, xét bước pha gần chùm sóng: nó nhỏ, nên tám mũi tên nằm gần một cung trơn, như nhiều mũi tên ngắn của một khe.
:::

::: answer exr:itf-lab-thermometer
(a) $\qty{15}{°C}$, với độ bất định $\qty{7}{°C}$. (b) Có: $\qty{20}{°C}$ nằm trong khoảng từ 8 tới $\qty{22}{°C}$. (c) Tới khoảng $\qty{1}{mm}$. Như thế chưa đủ: riêng các vị trí và $L$ đã cho khoảng $\qty{2}{°C}$.
:::

::: solution exr:itf-lab-thermometer
(a) Tốc độ lớn hơn $\qty{331}{m/s}$ là $\qty{9}{m/s}$, và mỗi độ thêm $\qty{0.60}{m/s}$, nên nhiệt độ cao hơn $\qty{0}{°C}$ là $9/0{,}60 = 15$ độ, tức là $\qty{15}{°C}$. Độ bất định $\qty{4}{m/s}$ cho $4/0{,}60 = 6{,}7$ độ, nên khoảng $\qty{7}{°C}$. (b) Khoảng giá trị là từ 8 tới $\qty{22}{°C}$, và $\qty{20}{°C}$ nằm trong đó. Hai giá trị phù hợp nhau. (c) Một độ là $\qty{0.60}{m/s}$, nên phải biết $v$ chính xác tới $\qty{0.60}{m/s}$, và $\lambda = v/f$ tới $\qty{0.60}{m/s}/\qty{2000}{Hz} = \qty{0.0003}{m}$. Phần do $d$ tỉ lệ với sai số của $d$: $\qty{5}{mm} \times 0{,}0003/0{,}0017 = \qty{0.9}{mm}$. Vậy phải biết $d$ chính xác tới khoảng $\qty{1}{mm}$. Nhưng riêng các vị trí và $L$ đã cho $\qty{0.0006}{m}$ trên $\lambda$, tức là $(\qty{0.0006}{m})(\qty{2000}{Hz}) = \qty{1.2}{m/s}$ trên $v$, hay 2 độ. Vậy bạn cũng phải đo các vị trí và $L$ tốt hơn, hoặc dùng nhiều chỗ âm nhỏ hơn. Bài thực hành là một nhiệt kế kém, nhưng là một phép thử tốt của @eq:itf-loud-quiet.
:::

::: answer exr:itf-lab-reversed
(a) $\Delta = n\lambda$, với $n = 0, \pm 1, \pm 2$. (b) $y = 0$, $\qty{0.735}{m}$ và $\qty{1.893}{m}$. (c) Vẽ $\Delta$ theo $n$ thay cho $n + \frac{1}{2}$, với $n = 1$ và 2. Hệ số góc vẫn là $\lambda$.
:::

::: solution exr:itf-lab-reversed
(a) Ngược pha thêm $\pi$ vào hiệu pha của hai sóng tại mỗi điểm. Khi đó một đỉnh của sóng này gặp một hõm của sóng kia ở nơi hai đường đi bằng nhau, nên các chỗ âm nhỏ có $\Delta = n\lambda$ và các chỗ âm to có $\Delta = (n + \frac{1}{2})\lambda$. Giá trị của $|\Delta|$ nhỏ hơn $d = 2{,}92\lambda$, nên $n = 0, \pm 1, \pm 2$. (b) Chỗ âm nhỏ với $n = 0$ là $O'$, ở $y = 0$. Với $n = 1$, $\Delta/2 = \qty{0.08575}{m}$, nên $d^2/4 - \Delta^2/4 = \qty{0.0625}{m^2} - \qty{0.00735}{m^2} = \qty{0.05515}{m^2}$. Với $x = L$ trong @eq:itf-hyperbola,

$$ y = \frac{\Delta}{2}\sqrt{1 + \frac{L^2}{d^2/4 - \Delta^2/4}} = (\qty{0.08575}{m})\sqrt{1 + 72.53} = \qty{0.735}{m}. $$

Với $n = 2$, $\Delta/2 = \qty{0.1715}{m}$, $d^2/4 - \Delta^2/4 = \qty{0.0625}{m^2} - \qty{0.02941}{m^2} = \qty{0.03309}{m^2}$, và $y = (\qty{0.1715}{m})\sqrt{1 + 120{,}9} = \qty{1.893}{m}$. (c) Dùng $n$ thay cho $n + \frac{1}{2}$. Điểm tại $O'$ có $\Delta = 0$ với mọi $\lambda$, nên nó không giúp gì cho việc khớp đường thẳng. Đường thẳng tốt nhất qua gốc toạ độ có hệ số góc $\lambda = \sum \Delta_n n/\sum n^2$, với $n = 1$ và 2.
:::

::: answer exr:itf-lab-low-tone
(a) $\qty{343}{Hz}$. (b) $\qty{393}{Hz}$. (c) $y = \qty{2.50}{m}$. Quy tắc ở xa cho $\qty{2.49}{m}$, ít hơn $\qty{1}{cm}$.
:::

::: solution exr:itf-lab-low-tone
(a) Một đường âm nhỏ cần $\Delta = \lambda/2$ ở đâu đó, và $\Delta$ luôn nhỏ hơn $d$. Vậy $\lambda/2 < d$, tức là $f > v/(2d) = (\qty{343.0}{m/s})/(\qty{1.00}{m}) = \qty{343}{Hz}$. (b) Trên dây thừng, $\Delta$ lớn nhất ở hai đầu. Theo @eq:itf-lab-delta tại $y = \qty{3.6}{m}$,

$$ \Delta = \sqrt{(\qty{2.00}{m})^2 + (\qty{3.85}{m})^2} - \sqrt{(\qty{2.00}{m})^2 + (\qty{3.35}{m})^2} = \qty{4.3385}{m} - \qty{3.9016}{m} = \qty{0.4369}{m}. $$

Chỗ âm nhỏ tới đầu dây thừng khi $\lambda/2 = \qty{0.4369}{m}$, tức là ở $f = v/(2\Delta) = (\qty{343.0}{m/s})/(\qty{0.8738}{m}) = \qty{393}{Hz}$. (c) Ở $\qty{440}{Hz}$, $\lambda = \qty{0.7795}{m}$ và $\Delta = \lambda/2$, nên $\Delta/2 = \qty{0.1949}{m}$ và $d^2/4 - \Delta^2/4 = \qty{0.0625}{m^2} - \qty{0.0380}{m^2} = \qty{0.0245}{m^2}$. Theo @eq:itf-hyperbola với $x = L$, $y = (\qty{0.1949}{m})\sqrt{1 + (\qty{4.00}{m^2})/(\qty{0.0245}{m^2})} = (\qty{0.1949}{m})(12{,}82) = \qty{2.50}{m}$. Quy tắc ở xa cho $\sin\theta = \lambda/(2d) = 0{,}7795$, nên $\tan\theta = 0{,}7795/\sqrt{1 - 0{,}7795^2} = 1{,}245$ và $y = L\tan\theta = \qty{2.49}{m}$. Hai giá trị khác nhau $\qty{1}{cm}$.
:::
