---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/solutions.md
source_hash: "432418c2"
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
1. $h_\mathrm{max} = \qty{3e8}{Pa}/(2700 \times 5\ \unit{N/m^3}) = \qty{22}{km}$.
2. $R_\mathrm{round}$ tỉ lệ với $\sqrt{\sigma_\mathrm{y}}/\rho$. Hệ số là $\sqrt{1/100}/(1/3) = 0.3$, nên $R_\mathrm{round}$ vào khoảng 115 km.
3. Cận cho biết một ngọn núi có thể cao đến đâu, chứ không cho biết nó cao bao nhiêu. Phải có cái gì đó xây nên ngọn núi. Mặt Trăng không có các mảng chuyển động và không có núi lửa trẻ, và những nơi cao của nó là vành của các bồn va chạm cũ.
:::

::: answer chk:phe-atoms
1. $\rho \approx 63.5 \times \qty{106}{kg/m^3} = \qty{6700}{kg/m^3}$. Giá trị đo là $\qty{8960}{kg/m^3}$.
2. $c = \sqrt{B/\rho} \approx \sqrt{(E_\mathrm{b}/d^{3})/(A m_\mathrm{u}/d^{3})} = \sqrt{E_\mathrm{b}/(A m_\mathrm{u})}$. Khoảng cách giữa các nguyên tử bị triệt tiêu. Từ $A = 9$ đến $A = 225$, $c$ giảm theo $\sqrt{25} = 5$.
3. $B \approx \qty{1.6e-19}{J}/(\qty{3e-10}{m})^{3} = \qty{5.9e9}{Pa}$.
:::

::: answer chk:phe-energy
1. $\qty{1.7e7}{J/kg}/\qty{9.6e6}{J/kg} = 1.8$, nên mỗi nhóm 10 u cho khoảng 1,8 eV.
2. $v = \qty{13.9}{m/s}$, nên $\frac{1}{2}mv^{2} = \qty{96}{kJ}$. Đó là năng lượng của $\qty{96e3}{J}/\qty{3.0e7}{J/kg} = \qty{3.2}{g}$ bơ.
3. $mgh/t = 70 \times 9.8 \times 1000\ \unit{J}/\qty{7200}{s} = \qty{95}{W}$, gần bằng công suất của thức ăn của một ngày.
:::

::: answer chk:phe-drops-lab
1. $\qty{2.45}{g}/100 = \qty{24.5}{mg}$.
2. $\gamma = \qty{0.0728}{N/m} \times 23.0/37.6 = \qty{0.0445}{N/m}$.
3. Phần của giọt còn lại trên đầu ống gần như giống nhau với cả hai chất lỏng, nên nó triệt tiêu trong tỉ số. Từng khối lượng riêng lẻ bị thấp đi theo phần chưa biết này.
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
(a) $E_\mathrm{b} = \qty{2}{eV}$, $d = \qty{0.25}{nm}$. (b) $\qty{2.0e10}{Pa}$. (c) $k \approx \qty{260}{eV/nm^2}$, $B \approx \qty{1.6e11}{Pa}$. (d) (c) lớn gấp khoảng 8 lần (b); độ cong cho độ cứng.
:::

::: solution exr:phe-pair-curve
(a) Đáy của đường cong ở $-2$ eV và 0,25 nm.

(b) $B \approx E_\mathrm{b}/d^{3} = 2 \times \qty{1.6e-19}{J}/(\qty{2.5e-10}{m})^{3} = \qty{2.0e10}{Pa}$.

(c) Parabol ở $-1.68$ eV tại $r = \qty{0.3}{nm}$, nên $\frac{1}{2}k\,(\qty{0.05}{nm})^{2} = \qty{0.32}{eV}$ và $k = \qty{256}{eV/nm^2}$. Khi đó $k/d = \qty{1020}{eV/nm^3}$, tức là $\qty{1.6e11}{Pa}$.

(d) Tỉ số là 8. Độ cứng là lực ứng với một thay đổi nhỏ của khoảng cách, và độ cong ở đáy cho nó. Độ sâu chỉ cho nó nếu bề rộng của giếng vào khoảng $d$. Giếng này hẹp: bề rộng của nó bằng một nửa $d$, nên độ cong lớn hơn $E_\mathrm{b}/d^{2}$.
:::

::: answer exr:phe-chocolate
(a) Khoảng 800 m. (b) Năm thanh, cho 3450 m.
:::

::: solution exr:phe-chocolate
(a) Công bằng một phần tư năng lượng, $0.25 \times \qty{2.2e6}{J} = \qty{5.5e5}{J}$. Độ cao là $\qty{5.5e5}{J}/(70 \times 9.81\ \unit{N}) = \qty{801}{m}$.

(b) Từ 5400 m lên đỉnh ở 8849 m là 3450 m. Đó là 4,3 lần 801 m, nên người leo núi cần năm thanh. Cái lạnh và không khí loãng làm nhu cầu thật lớn hơn nhiều.
:::

::: answer exr:phe-phone
(a) $\qty{5.4e4}{J}$ và $\qty{1.2e6}{J/kg}$. (b) Gấp 2,2 lần pin AA, ít hơn xăng 36 lần. (c) Khoảng 0,12 eV.
:::

::: solution exr:phe-phone
(a) $\qty{15}{W.h} = 15 \times \qty{3600}{J} = \qty{5.4e4}{J}$. Cho mỗi kilôgam, đó là $\qty{5.4e4}{J}/\qty{0.045}{kg} = \qty{1.2e6}{J/kg}$.

(b) Pin AA có $\qty{5.4e5}{J/kg}$, nên pin của điện thoại có nhiều hơn 2,2 lần. Xăng có $\qty{4.3e7}{J/kg}$, nhiều hơn pin 36 lần.

(c) Theo @eq:phe-chem-rule, $\qty{1.2e6}{J/kg}/\qty{9.6e6}{J/kg} = 0.12$ eV cho mỗi nhóm 10 u. Một cục pin còn mang theo vỏ, một chất lỏng và các kim loại giữ điện tích, nên nó thấp hơn nhiều so với năng lượng của các liên kết của nó.
:::

::: answer exr:phe-stairs
(a) Khoảng 330 W. (b) Mô hình cho khoảng 1200 W ở 6 s. (c) Khoảng 1,3 kW.
:::

::: solution exr:phe-stairs
(a) Độ cao là $20 \times \qty{0.17}{m} = \qty{3.4}{m}$. Công là $60 \times 9.81 \times 3.4\ \unit{J} = \qty{2000}{J}$, và công suất là $\qty{2000}{J}/\qty{6}{s} = \qty{333}{W}$.

(b) @fig:phe-power cho $250 + 20000/(6 + 15)\ \unit{W} = \qty{1200}{W}$ ở 6 s. Người đó có thể không chạy hết sức. Hai chân còn nâng lên và vung đi trong mỗi bước, và cơ thể di chuyển về phía trước, nên cơ bắp sinh công nhiều hơn $mgh$. Mô hình cũng dành cho xe đạp, không phải cho cầu thang.

(c) Với một phần tư năng lượng của thức ăn thành công, thức ăn cho $\qty{333}{W}/0.25 = \qty{1.3}{kW}$.
:::

::: answer exr:phe-brakes
(a) Khoảng 54 K. (b) Các đĩa trở nên quá nóng nếu chúng không nguội đi giữa các lần dừng.
:::

::: solution exr:phe-brakes
(a) Động năng là $\qty{5.8e5}{J}$, từ @sec:phe-energy. Bốn đĩa có $4 \times 6 \times 450\ \unit{J/K} = \qty{10800}{J/K}$. Độ tăng là $\qty{5.8e5}{J}/\qty{10800}{J/K} = \qty{54}{K}$.

(b) Mười lần dừng không nguội đi cho khoảng 540 K. Các đĩa sẽ nóng đỏ, và phanh mất độ bám khi chúng quá nóng. Trên một con dốc dài, người lái dùng một số thấp, để động cơ nhận một phần năng lượng.
:::

::: answer exr:phe-sun-mass
(a) $\qty{4.26e9}{kg}$ mỗi giây. (b) $\qty{1.3e27}{kg}$, hay $6.8 \times 10^{-4}$ khối lượng của nó. (c) Có, trong phạm vi các giá trị làm tròn: 0,71 % của một phần mười khối lượng là $\qty{1.4e27}{kg}$.
:::

::: solution exr:phe-sun-mass
(a) Mỗi giây Mặt Trời cho ra $\qty{3.83e26}{J}$. Theo $E = mc^{2}$, đây là khối lượng $\qty{3.83e26}{J}/(\qty{3.00e8}{m/s})^{2} = \qty{4.26e9}{kg}$.

(b) 10 tỉ năm là $\qty{3.16e17}{s}$. Khối lượng là $\qty{4.26e9}{kg/s} \times \qty{3.16e17}{s} = \qty{1.3e27}{kg}$. Theo phần của $\qty{1.99e30}{kg}$, nó là $6.8 \times 10^{-4}$.

(c) Mặt Trời đốt một phần mười khối lượng của nó, $\qty{2.0e29}{kg}$, và 0,71 % của phần đó trở thành năng lượng, $\qty{1.4e27}{kg}$. Đây là khối lượng của (b), vì ánh sáng mang đi khối lượng mà các phản ứng mất. Hai giá trị chỉ khác nhau vì 10,5 tỉ năm không phải là 10.
:::

::: answer exr:phe-kelvin
(a) $\frac{3}{5}GM_\odot^{2}/R_\odot = \qty{2.3e41}{J}$. (b) Khoảng $\qty{5.9e14}{s}$, tức 19 triệu năm. (c) Các nhà địa chất. Mặt Trời đốt hydro bằng các phản ứng hạt nhân, và vào thời Kelvin không ai biết đến chúng.
:::

::: hint exr:phe-kelvin
Lớp vỏ có khối lượng $4\pi\rho r^{2}\,\mathrm{d}r$. Nó rơi xuống quả cầu bên trong nó và giải phóng $G(\frac{4}{3}\pi\rho r^{3})(4\pi\rho r^{2}\,\mathrm{d}r)/r$. Hãy lấy tích phân từ 0 đến $R$, và viết kết quả theo $M$.
:::

::: solution exr:phe-kelvin
(a) Lớp vỏ rơi xuống quả cầu có khối lượng $\frac{4}{3}\pi\rho r^{3}$ và giải phóng
$$ \mathrm{d}E = \frac{G \cdot \frac{4}{3}\pi\rho r^{3} \cdot 4\pi\rho r^{2}\,\mathrm{d}r}{r} = \frac{16}{3}\pi^{2}G\rho^{2} r^{4}\,\mathrm{d}r . $$
Từ 0 đến $R$, tích phân là $\frac{16}{15}\pi^{2}G\rho^{2}R^{5}$. Với $M = \frac{4}{3}\pi\rho R^{3}$, $M^{2} = \frac{16}{9}\pi^{2}\rho^{2}R^{6}$, nên năng lượng là $\frac{9}{15}GM^{2}/R = \frac{3}{5}GM^{2}/R$. Với Mặt Trời, nó là $0.6 \times \const{G} \times (\qty{1.99e30}{kg})^{2}/\qty{6.96e8}{m} = \qty{2.3e41}{J}$.

(b) $\qty{2.3e41}{J}/\qty{3.83e26}{W} = \qty{5.9e14}{s}$, tức 19 triệu năm. Mặt Trời ở tâm đặc hơn một quả cầu đồng chất. Vì vậy năng lượng hấp dẫn thật lớn hơn một chút, nhưng không theo hệ số 100.

(c) Các nhà địa chất đúng: các khối đá trên Trái Đất có tuổi khoảng 4 tỉ năm. Mặt Trời đốt hydro bằng các phản ứng hạt nhân, và vào thời Kelvin không ai biết đến chúng. Ước lượng của ông đúng với nhiên liệu mà ông biết. Nó cho thấy một ước lượng có thể đúng mà vẫn bỏ sót một nguồn năng lượng.
:::

::: answer exr:phe-eye-drops
(a) Khoảng 270 giọt. (b) Khoảng 530 giọt. (c) Các giọt nhỏ cho một liều nhỏ, và mắt giữ được ít chất lỏng.
:::

::: solution exr:phe-eye-drops
(a) 10 mL một chất lỏng giống nước có khối lượng 10 g. Với 37,6 mg cho một giọt, lọ cho $\qty{10}{g}/\qty{37.6}{mg} = 266$ giọt.

(b) Theo định luật Tate, khối lượng tỉ lệ với $r$, nên các giọt có khối lượng bằng một nửa, và lọ cho khoảng 530 giọt.

(c) Mắt chỉ giữ được vài chục miligam chất lỏng. Một giọt lớn hơn chảy ra mặt, còn một giọt nhỏ hơn cho một liều nhỏ hơn cho mỗi giọt.
:::

::: answer exr:phe-alcohol
(a) $\qty{12.0}{mg}$, với sai số chuẩn 0,09 mg. (b) $\qty{0.0233}{N/m}$, trong phạm vi $\qty{0.0003}{N/m}$. (c) Có. (d) Khối lượng của giọt trong định luật Tate không chứa khối lượng riêng.
:::

::: solution exr:phe-alcohol
(a) Ba lần đo cho 11,9 mg, 12,2 mg và 12,0 mg cho một giọt. Giá trị trung bình là 12,03 mg, độ lệch chuẩn 0,15 mg, và sai số chuẩn $0.15/\sqrt{3} = \qty{0.09}{mg}$.

(b) Từ một đầu ống, các khối lượng tỉ lệ với các sức căng mặt ngoài, nên $\gamma = \qty{0.0728}{N/m} \times 12.03/37.6 = \qty{0.0233}{N/m}$. Hai khối lượng có sai số tương đối 0,7 % và 0,9 %. Gộp lại, chúng cho 1,1 %, tức $\qty{0.0003}{N/m}$.

(c) $\qty{0.023}{N/m}$ nằm trong khoảng một sai số chuẩn của $\qty{0.0233}{N/m}$, nên hai giá trị khớp nhau.

(d) Định luật Tate đặt trọng lượng bằng lực kéo của mặt ngoài, $mg = 2\pi r \gamma$. Khối lượng riêng không xuất hiện, vì định luật cho một khối lượng chứ không cho một thể tích. Khối lượng riêng thay đổi thể tích của giọt, và vì thế thay đổi một chút phần còn lại trên đầu ống.
:::
