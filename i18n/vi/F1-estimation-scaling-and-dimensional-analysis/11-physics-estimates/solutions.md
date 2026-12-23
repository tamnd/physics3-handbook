---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/solutions.md
source_hash: "d264baa2"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:phe-ready
1. $\rho g h = 1000 \times 9.8 \times 10\ \unit{Pa} = \qty{9.8e4}{Pa}$, gần bằng áp suất khí quyển.
2. Màng kéo dọc theo $2 \times \qty{0.05}{m}$, nên $\gamma = \qty{3e-3}{N}/\qty{0.1}{m} = \qty{0.03}{N/m}$.
3. $p \approx \qty{1.05e-34}{J.s}/\qty{1e-10}{m} = \qty{1e-24}{kg.m/s}$.
:::

::: answer chk:phe-capillary
1. Với hạt mưa, $\mathrm{Bo} = 998 \times 9.8 \times (10^{-3})^{2}/0.0728 = 0.13$. Với vũng nước, khi $L = \qty{0.1}{m}$, $\mathrm{Bo} = 1300$; với nửa bề rộng, 340. Dù theo cách nào, vũng nước cũng vượt xa 1.
2. $\ell_\mathrm{c}$ tỉ lệ với $g^{-1/2}$, nên nó tăng theo $\sqrt{6} = 2.45$, lên 6,7 mm.
3. Khối lượng tỉ lệ với $r$, nên nó giảm một nửa.
:::

::: answer chk:phe-mountains
1. $h_\mathrm{max} = \qty{3e8}{Pa}/(2700 \times 5\ \unit{kg/(m^2.s^2)}) = \qty{22}{km}$.
2. $R_\mathrm{round}$ tỉ lệ với $\sqrt{\sigma_\mathrm{y}}/\rho$. Hệ số là $\sqrt{1/100}/(1/3) = 0.3$, nên $R_\mathrm{round}$ vào khoảng 115 km.
3. Cận cho biết một ngọn núi có thể cao đến đâu, chứ không cho biết nó cao bao nhiêu. Phải có cái gì đó xây nên ngọn núi. Mặt Trăng không có các mảng chuyển động và không có núi lửa trẻ, và những nơi cao của nó là vành của các bồn va chạm cũ.
:::

::: answer chk:phe-atoms
1. $\rho \approx 63.5 \times \qty{106}{kg/m^3} = \qty{6700}{kg/m^3}$. Giá trị đo là $\qty{8960}{kg/m^3}$.
2. $c = \sqrt{B/\rho} \approx \sqrt{(E_\mathrm{b}/d^{3})/(A m_\mathrm{u}/d^{3})} = \sqrt{E_\mathrm{b}/(A m_\mathrm{u})}$. Khoảng cách giữa các nguyên tử bị triệt tiêu. Từ $A = 9$ đến $A = 225$, $c$ giảm theo $\sqrt{25} = 5$.
3. $B \approx \qty{1.6e-19}{J}/(\qty{3e-10}{m})^{3} = \qty{5.9e9}{Pa}$.
:::

## Bài tập

::: answer exr:phe-bond-numbers
(a) 1,69 mm, khoảng 0,6 của nước. (b) $1.3 \times 10^{-3}$, 0,54 và 1,41. (c) Giọt sương và hạt mưa có dạng tròn; giọt ethanol bị dẹt.
:::

::: solution exr:phe-bond-numbers
(a) Theo @eq:phe-capillary-length, $\ell_\mathrm{c} = \sqrt{0.022/(789 \times 9.81)}\ \unit{m} = \qty{1.69}{mm}$. Nước có 2,73 mm, nên ethanol có 0,62 của nó. Sức căng mặt ngoài của ethanol chưa bằng một phần ba của nước, còn khối lượng riêng của nó bằng 0,79 của nước.

(b) Theo @eq:phe-bond, giọt sương có $\mathrm{Bo} = 998 \times 9.81 \times (10^{-4})^{2}/0.0728 = 1.3 \times 10^{-3}$. Hạt mưa có $\mathrm{Bo} = 0.54$. Giọt ethanol có $\mathrm{Bo} = 789 \times 9.81 \times (2 \times 10^{-3})^{2}/0.022 = 1.41$.

(c) Dưới 1 thì mặt ngoài thắng, nên hai giọt đầu có dạng tròn. Hạt mưa hơi dẹt một chút, vì 0,54 không nhỏ hơn 1 nhiều. Giọt ethanol ở trên 1, và trọng lượng làm nó dẹt.
:::

::: answer exr:phe-moon-drops
(a) Khoảng 11 mm. (b) $\ell_\mathrm{c}$ lớn vô hạn; khối nước là một quả cầu.
:::

::: solution exr:phe-moon-drops
(a) Trên Mặt Trăng, $\ell_\mathrm{c} = \sqrt{0.0728/(998 \times 1.62)}\ \unit{m} = \qty{6.7}{mm}$. Vũng nước dày $2\ell_\mathrm{c}\sin(\theta/2) = 2 \times 6.7 \times \sin 52.5^{\circ}\ \unit{mm} = \qty{10.6}{mm}$. Đó là $\sqrt{9.81/1.62} = 2.46$ lần bề dày trên Trái Đất.

(b) Với $g = 0$, @eq:phe-capillary-length cho một độ dài vô hạn. Mỗi khối nước có số Bond bằng 0, dù nó lớn đến đâu, nên chỉ riêng mặt ngoài quyết định hình dạng của nó. Mặt nhỏ nhất bao quanh một thể tích cho trước là mặt cầu, nên khối nước là một quả cầu. Nó rung rinh nếu bạn đẩy nó.
:::

::: answer exr:phe-puddle
(a) Khoảng 3,35 mm. (b) Khoảng 2,37 mm. (c) Khoảng $\qty{0.069}{N/m}$. (d) Quá lớn: các giọt rộng cao hơn vũng một chút.
:::

::: solution exr:phe-puddle
(a) Ba giọt rộng nhất có 3,35 mm, 3,4 mm và 3,3 mm. Hãy lấy 3,35 mm.

(b) Một vũng rộng có bề dày $2\ell_\mathrm{c}\sin(\theta/2)$. Với $\theta = 90^{\circ}$, bề dày này là $\sqrt{2}\,\ell_\mathrm{c}$. Vậy $\ell_\mathrm{c} = 3.35/\sqrt{2}\ \unit{mm} = \qty{2.37}{mm}$.

(c) Theo @eq:phe-capillary-length, $\gamma = \rho g \ell_\mathrm{c}^{2} = 1260 \times 9.81 \times (2.37 \times 10^{-3})^{2}\ \unit{N/m} = \qty{0.069}{N/m}$.

(d) Giá trị trong các bảng là $\qty{0.063}{N/m}$, nên ước lượng lớn hơn khoảng 10 %. @fig:phe-height cho thấy một giọt rộng 1 cm đến 3 cm cao hơn vũng dẹt một chút. Mép giọt cũng cong quanh trục thẳng đứng, và điều này kéo chất lỏng vào trong. Giọt rộng nhất, 3,3 mm, cho $\qty{0.067}{N/m}$, gần với giá trị của bảng hơn.
:::

::: answer exr:phe-tate-fit
(a) Khoảng $\qty{0.029}{kg/m}$ cho một giọt. (b) Khoảng $\qty{0.045}{N/m}$. (c) Khoảng 0,62 của giá trị thật; chỉ khoảng 0,6 của giọt treo rơi xuống.
:::

::: solution exr:phe-tate-fit
(a) Chia mỗi khối lượng cho 20: 0,0145 g, 0,0285 g, 0,044 g, 0,0575 g và 0,0725 g. Hệ số góc bình phương tối thiểu qua gốc là $k = \sum m r/\sum r^{2} = \qty{0.0289}{kg/m}$. Một đường kẻ bằng mắt qua $(\qty{2.5}{mm}, \qty{0.0725}{g})$ cho gần như cùng kết quả.

(b) @eq:phe-tate cho $m = (2\pi\gamma/g)\, r$, nên $\gamma = k g/(2\pi) = 0.0289 \times 9.81/(2\pi)\ \unit{N/m} = \qty{0.045}{N/m}$.

(c) Tỉ số là $0.045/0.0728 = 0.62$. Định luật Tate cho trọng lượng mà mặt ngoài có thể giữ. Khi giọt tách ra, một cổ hình thành, và một phần chất lỏng ở lại trên đầu ống. Vì vậy chỉ hơn một nửa của giọt theo định luật Tate rơi xuống. Một phép đo cẩn thận hiệu chỉnh điều này bằng một hệ số phụ thuộc vào $r/\ell_\mathrm{c}$.
:::

::: answer exr:phe-skater-size
(a) $\ell = \sqrt{200}\,\ell_\mathrm{c} = \qty{3.9}{cm}$. (b) $14\,\ell_\mathrm{c}$. (c) Có, đúng bậc độ lớn.
:::

::: solution exr:phe-skater-size
(a) Mặt ngoài có thể đỡ $2\gamma \times 2\ell = 4\gamma\ell$. Trọng lượng là $\rho g \ell^{3}/50$. Chúng bằng nhau khi $\ell^{2} = 200\gamma/(\rho g)$, nên $\ell = \sqrt{200 \times 0.0728/(1000 \times 9.81)}\ \unit{m} = \qty{3.9}{cm}$.

(b) $\gamma/(\rho g) = \ell_\mathrm{c}^{2}$, nên $\ell = \sqrt{200}\,\ell_\mathrm{c} = 14\,\ell_\mathrm{c}$. Con vật lớn nhất đi được trên mặt nước do độ dài mao dẫn quyết định, nhân với một số phụ thuộc vào hình dạng của nó.

(c) Một thân dài vài xentimét là phù hợp. Một con nhện nước dang những chân dài của nó trên mặt nước. Vì vậy độ dài tiếp xúc của nó lớn hơn $2\ell$, và nó có thể lớn hơn một chút.
:::

::: answer exr:phe-drip-time
(a) 0,14 g. (b) 12 kg trong một ngày, 4,4 t trong một năm. (c) 7,3 kg và 2,6 t.
:::

::: solution exr:phe-drip-time
(a) $m = 2\pi r\gamma/g = 2\pi \times 0.003 \times 0.0728/9.81\ \unit{kg} = \qty{1.4e-4}{kg}$.

(b) Một ngày có 86 400 s, nên vòi mất $86400 \times \qty{1.4e-4}{kg} = \qty{12}{kg}$, khoảng 12 lít. Một năm có 365 ngày như vậy, cho 4400 kg, tức là $\qty{4.4}{m^3}$.

(c) Với hệ số 0,6, vòi mất 7,3 kg trong một ngày và 2600 kg trong một năm.
:::

::: answer exr:phe-planet-x
(a) 2. (b) 5,7 km. (c) 113 km, khoảng một phần sáu bán kính của nó.
:::

::: solution exr:phe-planet-x
(a) $g = GM/R^{2} = \frac{4}{3}\pi G\rho R$, nên với cùng khối lượng riêng, $g$ tỉ lệ với $R$. Bán kính gấp đôi cho gia tốc trọng trường gấp đôi.

(b) Theo @eq:phe-hmax, $h_\mathrm{max}$ tỉ lệ với $1/g$, nên nó bằng một nửa của 11,3 km, khoảng 5,7 km.

(c) Vệ tinh có $g/10$, nên $h_\mathrm{max} = \qty{113}{km}$. Bán kính của nó là 637 km, nên ngọn núi sẽ bằng 0,18 của bán kính. Một thiên thể cỡ này nằm gần giới hạn của @sec:phe-mountains, nơi các ngọn núi bắt đầu làm thay đổi hình dạng của nó.
:::

::: answer exr:phe-peaks-fit
(a) $n = 0.79$. (b) $n = -0.21$. (c) Trái Đất và Sao Hỏa phù hợp với $n = 1$; các ngọn núi của Mặt Trăng nằm dưới cận.
:::

::: solution exr:phe-peaks-fit
(a) $n = \ln(21.9/10.2)/\ln(9.80/3.72) = 0.764/0.969 = 0.79$.

(b) $n = \ln(7/10.2)/\ln(9.80/1.61) = -0.376/1.806 = -0.21$. Trọng trường yếu hơn lại cho ngọn núi thấp hơn.

(c) @eq:phe-hmax cho $n = 1$. Cặp Trái Đất và Sao Hỏa đến gần giá trị này, vì cả hai đều có núi gần cận. Mặt Trăng không có núi lửa lớn và không có các mảng chuyển động, nên không có gì xây các ngọn núi của nó lên tới cận. Một cận chỉ kiểm tra được bằng các thiên thể đạt tới nó.
:::

::: answer exr:phe-cone
(a) Xem lời giải. (b) 34 km. (c) Áp suất dưới đỉnh.
:::

::: solution exr:phe-cone
(a) Hình nón có thể tích $\pi a^{2} h/3$ và trọng lượng $\rho g \pi a^{2} h/3$. Đáy của nó có diện tích $\pi a^{2}$, nên áp suất trung bình là $\rho g h/3$.

(b) $\rho g h/3 = \sigma_\mathrm{y}$ cho $h_\mathrm{max} = 3\sigma_\mathrm{y}/(\rho g) = 3 \times \qty{11.3}{km} = \qty{34}{km}$.

(c) Ngọn núi cao nhất của Trái Đất cao 10,2 km, gần 11,3 km và xa 34 km. Đá dưới đỉnh mang gần như toàn bộ cột, như @fig:phe-exr-cone cho thấy, và nó chịu thua trước. Đá truyền một phần tải sang hai bên, nên cận thật nằm cao hơn $\sigma_\mathrm{y}/(\rho g)$ một chút.
:::

::: answer exr:phe-ice-round
(a) Khoảng 190 km. (b) Có: Mimas nằm trên giới hạn và có dạng tròn, còn Hyperion nằm dưới giới hạn và không tròn.
:::

::: solution exr:phe-ice-round
(a) $R_\mathrm{round} = \sqrt{3\sigma_\mathrm{y}/(4\pi G\rho^{2})} = \sqrt{3 \times 10^{7}/(4\pi \times 6.67 \times 10^{-11} \times 10^{6})}\ \unit{m} = \qty{189}{km}$.

(b) Mimas, khoảng 200 km, nằm ngay trên giới hạn, còn Hyperion, khoảng 135 km, nằm dưới nó. Điều này phù hợp với (a). Giới hạn không sắc nét, vì giới hạn chảy của băng phụ thuộc vào nhiệt độ, và một thiên thể ấm trở nên tròn ở bán kính nhỏ hơn.
:::

::: answer exr:phe-round-program
(a) Xem lời giải. (b) $h = HR/(R - H)$. (c) Khi $H \ll R$, $h = H(1 + H/R)$, gần bằng $H$. Khi $H \geq R$, $h$ không bị chặn. (d) $R_\mathrm{round}$ là bán kính tại đó $H = R$. Vesta có $H = \qty{440}{km}$ và $R = \qty{261}{km}$, nên trọng trường của nó không thể làm nó tròn.
:::

::: hint exr:phe-round-program
Áp suất ở đáy là tích phân của $\rho g(r)$ từ $R$ đến $R + h$. Với (c), hãy xét dấu của $R - H$.
:::

::: solution exr:phe-round-program
(a) Áp suất ở đáy là
$$ p = \int_{R}^{R + h} \rho \frac{GM}{r^{2}}\, \mathrm{d}r = \rho G M \left(\frac{1}{R} - \frac{1}{R + h}\right) = \rho \frac{GM}{R^{2}} \frac{R h}{R + h} . $$
Với $g = GM/R^{2}$, đó là $\rho g h R/(R + h)$.

(b) $\rho g h R/(R + h) = \sigma_\mathrm{y}$ cho $h R = H (R + h)$, nên $h (R - H) = H R$ và $h = HR/(R - H)$.

(c) Khi $H \ll R$, $h = H/(1 - H/R) = H(1 + H/R)$, cộng các số hạng bậc cao hơn. Trên Trái Đất, $H/R = 11.3/6371 = 0.002$, nên hiệu chỉnh nhỏ. Khi $H$ tiến gần $R$, $h$ tăng không giới hạn. Khi $H \geq R$, áp suất nằm dưới $\sigma_\mathrm{y}$ với mọi $h$, vì áp suất của một cột dài vô hạn là $\rho g R$.

(d) Tại $R_\mathrm{round}$, $H = R$. Một thiên thể nhỏ hơn bán kính này có thể mang một cột đá cao bao nhiêu cũng được, nên trọng trường của nó không thể kéo nó thành một quả cầu. Đó là ý nghĩa của @eq:phe-round. Vesta có $g = \qty{0.25}{m/s^2}$, nên $H = 3 \times 10^{8}/(2700 \times 0.25)\ \unit{m} = \qty{440}{km}$, lớn hơn bán kính 261 km của nó. Nó giữ hình dạng mà các vụ va chạm đã tạo cho nó.
:::

::: answer exr:phe-densities
(a) 744, 2870, 6750 và 22 000 kg/m³, tức là 1,39, 1,06, 0,75 và 1,94 của các giá trị đo. (b) Các nguyên tử có kích thước gần như nhau, vài phần mười nanômét.
:::

::: solution exr:phe-densities
(a) $m_\mathrm{u}/d^{3} = \qty{1.66e-27}{kg}/(\qty{2.5e-10}{m})^{3} = \qty{106}{kg/m^3}$. Nhân với $A$: 744, 2870, 6750 và 22 000 kg/m³. Chia cho các giá trị đo: 1,39, 1,06, 0,75 và 1,94.

(b) Nếu kích thước của nguyên tử tăng theo $A$, sai số cũng sẽ tăng theo $A$. Nó không tăng, nên kích thước của nguyên tử ít thay đổi từ liti đến chì. Các electron được thêm vào đi vào các lớp mà điện tích lớn hơn của hạt nhân kéo vào trong. Vì vậy kích thước ngoài vẫn gần vài lần $a_0$.
:::

::: answer exr:phe-pair-curve
(a) $E_\mathrm{b} = \qty{2}{eV}$, $d = \qty{0.25}{nm}$. (b) $\qty{2.1e10}{Pa}$. (c) $k \approx \qty{260}{eV/nm^2}$, $B \approx \qty{1.6e11}{Pa}$. (d) (c) lớn gấp khoảng 8 lần (b); độ cong cho độ cứng.
:::

::: solution exr:phe-pair-curve
(a) Đáy của đường cong ở $-2$ eV và 0,25 nm.

(b) $B \approx E_\mathrm{b}/d^{3} = 2 \times \qty{1.6e-19}{J}/(\qty{2.5e-10}{m})^{3} = \qty{2.1e10}{Pa}$.

(c) Parabol ở $-1.68$ eV tại $r = \qty{0.3}{nm}$, nên $\frac{1}{2}k\,(\qty{0.05}{nm})^{2} = \qty{0.32}{eV}$ và $k = \qty{256}{eV/nm^2}$. Khi đó $k/d = \qty{1020}{eV/nm^3}$, tức là $\qty{1.6e11}{Pa}$.

(d) Tỉ số là 8. Độ cứng là lực ứng với một thay đổi nhỏ của khoảng cách, và độ cong ở đáy cho nó. Độ sâu chỉ cho nó nếu bề rộng của giếng vào khoảng $d$. Giếng này hẹp: bề rộng của nó bằng một nửa $d$, nên độ cong lớn hơn $E_\mathrm{b}/d^{2}$.
:::
