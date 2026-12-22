---
title: Lời giải
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/solutions.md
source_hash: "b66e4a03"
translator: agent:m1ch10
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sho-ready
1. $F = kx = (\qty{40}{N/m})(\qty{0.050}{m}) = \qty{2.0}{N}$, và $U = \tfrac12 kx^2 = \qty{0.050}{J}$.
2. $\dot{x} = -A\omega\sin\omega t$ và $\ddot{x} = -A\omega^2\cos\omega t = -\omega^2 x$, với mọi $A$.
3. $e^{i\pi/3} = \tfrac12 + i\tfrac{\sqrt{3}}{2}$, và $|3 + 4i| = \sqrt{9 + 16} = 5$.
4. $\tfrac12$.
5. $I = \tfrac{1}{12}ML^2 + M(L/2)^2 = \tfrac13 ML^2$.
:::

::: answer chk:sho-restoring-force
1. Theo @eq:sho-sag, $T = 2\pi\sqrt{(\qty{0.040}{m})/\const{g}} = \qty{0.401}{s}$.
2. $-5x$ quanh $x = 0$, và $-5x + 2$ quanh $x = \qty{0.4}{m}$, nơi lực bằng không. Lực $-5x^3$ kéo vật về, nhưng nó không tuyến tính, nên chuyển động tuần hoàn nhưng không điều hòa. Lực $5x$ đẩy vật ra xa, và không có dao động.
3. Mỗi nửa giãn ra một nửa dưới cùng một lực, nên độ cứng của nó là $2k$. Chu kì giảm đi $\sqrt{2}$ lần.
:::

::: answer chk:sho-solution
1. $A = \qty{5.0}{cm}$, $\omega_0 = \qty{4.0}{rad/s}$, $T = 2\pi/\omega_0 = \qty{1.57}{s}$, $\varphi = \pi/3$, $x(0) = (\qty{5.0}{cm})\cos(-\pi/3) = \qty{2.5}{cm}$, và $x = A$ lần đầu tại $t = \varphi/\omega_0 = \qty{0.262}{s}$.
2. $C = x_0 = 0$ và $S = v_0/\omega_0 < 0$, nên $\cos\varphi = 0$ và $\sin\varphi = -1$: $\varphi = -\pi/2$, hay $3\pi/2$.
3. Tốc độ lớn nhất ở giữa, tại $x = 0$. Gia tốc cũng bằng không ở đó, vì nó bằng $-\omega_0^2 x$.
:::

::: answer chk:sho-energy
1. $k = 2E/A^2 = 2(\qty{0.40}{J})/(\qty{0.050}{m})^2 = \qty{320}{N/m}$. Biên độ gấp đôi cho năng lượng gấp bốn, \qty{1.6}{J}.
2. Ở nơi $U = \tfrac12 E$, nên $\tfrac12 kx^2 = \tfrac14 kA^2$ và $x = \pm A/\sqrt{2}$.
3. Với tần số $2f$: $K$ lớn nhất mỗi lần vật đi qua vị trí giữa, hai lần trong mỗi chu kì.
:::

::: answer chk:sho-complex
1. $2\cos(\omega t + \pi/4) = \operatorname{Re}(2e^{i\pi/4}e^{i\omega t})$, nên $\tilde{x} = 2e^{i\pi/4}$ và $\varphi = -\pi/4$.
2. Vận tốc có biên độ phức $i\omega_0\tilde{x} = 0{,}30i$ tính bằng mét trên giây, sớm một phần tư vòng. Gia tốc có biên độ phức $-\omega_0^2\tilde{x} = -3{,}0$ tính bằng mét trên giây bình phương, ngược chiều với vị trí.
3. $2 + 2e^{-2\pi i/3} = 2 - 1 - i\sqrt{3} = 1 - i\sqrt{3}$, một mũi tên độ dài 2 ở góc $-60^\circ$. Tổng là $2\cos(\omega t - \pi/3)$. Hai mũi tên và tổng của chúng tạo thành một tam giác đều.
:::

::: answer chk:sho-examples
1. $L = gT_0^2/(4\pi^2) = \qty{0.248}{m}$.
2. $T_0 \propto 1/\sqrt{g}$, nên chu kì tăng lên $\sqrt{\const{g}/(\qty{1.62}{m/s^2})} = 2{,}46$ lần.
3. Thể tích còn một nửa làm $\omega_0$ tăng $\sqrt{2}$ lần, theo @eq:sho-bottle: nốt nhạc gần \qty{153}{Hz}.
:::

::: answer chk:sho-phone-spring
1. Tung độ gốc là một số nhỏ, \qty{0.0275}{s^2}, tìm được bằng cách kéo dài đường thẳng từ tải nhẹ nhất, \qty{0.205}{kg}, về đến trục. Một thay đổi nhỏ của hệ số góc làm dời đầu mút của một phép ngoại suy dài như vậy đi nhiều. Hệ số góc dùng toàn bộ khoảng của các tải.
2. Nếu độ cứng như cũ, hệ số góc không đổi. Đường thẳng dời lên: nó gặp trục tại $-m_\mathrm{eff} = \qty{-40}{g}$, nên tung độ gốc tăng lên khoảng \qty{0.065}{s^2}.
3. Trọng lượng của lò xo làm nó giãn cùng một đoạn khi không có tải và với mỗi tải. Độ giãn được đo từ vị trí khi không có tải, nên nó chỉ tính tải. Khối lượng của lò xo chỉ có vai trò khi lò xo chuyển động.
:::

## Bài tập

::: answer exr:sho-read-graph
$A = \qty{4.0}{cm}$, $T = \qty{0.80}{s}$, $\omega_0 = \qty{7.85}{rad/s}$, $\varphi = \pi/2$, tốc độ lớn nhất \qty{0.314}{m/s} và gia tốc lớn nhất \qty{2.47}{m/s^2}; $x = (\qty{4.0}{cm})\cos(7{,}85t - \pi/2)$ với $t$ tính bằng giây.
:::

::: solution exr:sho-read-graph
Các đỉnh ở $x = \qty{4.0}{cm}$, nên $A = \qty{4.0}{cm}$. Chúng cách nhau \qty{0.80}{s}, nên $T = \qty{0.80}{s}$ và $\omega_0 = 2\pi/T = \qty{7.85}{rad/s}$. Đỉnh đầu tiên ở $t = \qty{0.20}{s}$, một phần tư chu kì, nên $\varphi = \omega_0 \times \qty{0.20}{s} = \pi/2$. Tốc độ lớn nhất là $A\omega_0 = (\qty{0.040}{m})(\qty{7.854}{rad/s}) = \qty{0.314}{m/s}$, và gia tốc lớn nhất là $A\omega_0^2 = \qty{2.47}{m/s^2}$. Đường cong là một hàm sin: $\cos(u - \pi/2) = \sin u$.
:::

::: answer exr:sho-trampoline
$T = \qty{0.70}{s}$; khi đã biết độ võng thì chu kì không phụ thuộc vào khối lượng của em.
:::

::: solution exr:sho-trampoline
Theo @eq:sho-sag, $T = 2\pi\sqrt{(\qty{0.12}{m})/\const{g}} = \qty{0.695}{s}$. Khối lượng ẩn trong độ võng: một em bé nặng hơn làm cùng tấm bạt võng nhiều hơn và có chu kì dài hơn. Với một độ võng cho trước, chu kì là như nhau.
:::

::: answer exr:sho-start
$A = \qty{5.15}{cm}$ và $\varphi = \qty{1.97}{rad}$ ($112{,}9^\circ$). Khối ở $x = -A$ \qty{0.185}{s} trước $t = 0$, và đi qua $x = 0$ tại $t = \qty{0.063}{s}$. Tốc độ lớn nhất của nó là \qty{0.326}{m/s}.
:::

::: solution exr:sho-start
$\omega_0 = \sqrt{(\qty{8.0}{N/m})/(\qty{0.20}{kg})} = \qty{6.32}{rad/s}$. Khi đó $C = x_0 = \qty{-2.0}{cm}$ và $S = v_0/\omega_0 = \qty{4.74}{cm}$. Theo @eq:sho-initial, $A = \sqrt{(\qty{2.0}{cm})^2 + (\qty{4.74}{cm})^2} = \qty{5.15}{cm}$. Ở đây $C < 0$ và $S > 0$, nên $\varphi$ nằm giữa $\pi/2$ và $\pi$: $\cos\varphi = -2{,}0/5{,}15$ cho $\varphi = \qty{1.97}{rad}$. Pha của chuyển động là $\omega_0 t - \varphi$, và nó tăng theo thời gian. Khối ở $x = -A$ khi pha bằng $-\pi$, tại $t = (\varphi - \pi)/\omega_0 = (1{,}97 - 3{,}14)/(\qty{6.32}{rad/s}) = \qty{-0.185}{s}$, tức là \qty{0.185}{s} trước $t = 0$. Khối đi qua $x = 0$ theo chiều $+x$ khi pha bằng $-\pi/2$, tại $t = (1{,}97 - 1{,}57)/(\qty{6.32}{rad/s}) = \qty{0.063}{s}$. Tốc độ lớn nhất là $A\omega_0 = \qty{0.326}{m/s}$ tại $x = 0$, tính từ $A$ và $\omega_0$ với thêm một chữ số. Năng lượng lúc đầu là $\tfrac12 kx_0^2 + \tfrac12 mv_0^2 = \qty{0.0016}{J} + \qty{0.0090}{J} = \qty{0.0106}{J}$. Ở vị trí giữa, toàn bộ năng lượng là động năng: $\tfrac12 m v_\mathrm{max}^2 = \tfrac12(\qty{0.20}{kg})(\qty{0.326}{m/s})^2 = \qty{0.0106}{J}$.
:::

::: answer exr:sho-energy-share
Ở $x = \pm A/2$, một phần mười hai chu kì sau khi vật đi qua vị trí giữa.
:::

::: solution exr:sho-energy-share
Nếu $K = 3U$ thì $E = 4U$, nên $\tfrac12 kx^2 = \tfrac14 \cdot \tfrac12 kA^2$ và $x = \pm A/2$. Tính thời gian từ một lần đi qua vị trí giữa, khi đó $x = A\sin\omega_0 t$. Khi ấy $\sin\omega_0 t = \tfrac12$ cho $\omega_0 t = \pi/6$, và $t = T/12$. Vật đi nửa đầu quãng đường ra ngoài, từ vị trí giữa tới $A/2$, trong một phần ba thời gian nó cần để tới $A$, vì gần vị trí giữa nó chuyển động nhanh.
:::

::: answer exr:sho-arrows
$4{,}36\cos(\omega t - 0{,}639)$, với pha ban đầu $36{,}6^\circ$.
:::

::: solution exr:sho-arrows
Các biên độ phức là $2$ và $3e^{-i\pi/3} = 1{,}5 - 2{,}598i$. Tổng của chúng là $\tilde{x} = 3{,}5 - 2{,}598i$, có độ lớn $A = \sqrt{3{,}5^2 + 2{,}598^2} = 4{,}36$ và góc $-0{,}639$, nên $\varphi = 0{,}639$. Với @eq:sho-cs: $C = 2 + 3\cos(\pi/3) = 3{,}5$ và $S = 3\sin(\pi/3) = 2{,}598$, cùng những con số đó. Khi vẽ nối đuôi nhau, các mũi tên độ dài 2 và 3 tạo góc $120^\circ$ tại chỗ nối, nên định lí côsin cho $A^2 = 4 + 9 + 2 \cdot 2 \cdot 3\cos 60^\circ = 19$.
:::

::: answer exr:sho-lab-predict
(a) $T = \qty{0.924}{s}$. (b) $k = \qty{22.3}{N/m}$, nhỏ hơn 8 phần trăm. (c) \qty{0.0245}{s^2}, trong phạm vi một sai số chuẩn của tung độ gốc của phép khớp.
:::

::: solution exr:sho-lab-predict
(a) $T = 2\pi\sqrt{(\qty{0.505}{kg} + \qty{0.0168}{kg})/(\qty{24.13}{N/m})} = 2\pi\sqrt{\qty{0.02163}{s^2}} = \qty{0.924}{s}$. Tải này nằm ngoài khoảng của bảng, nên dự đoán cũng kiểm tra đường thẳng ở ngoài số liệu của nó. (b) $k = 4\pi^2(\qty{0.205}{kg})/(\qty{0.603}{s})^2 = \qty{22.3}{N/m}$. Khối lượng thật sự chuyển động là $m + m_\mathrm{eff}$, lớn hơn theo tỉ lệ $m_\mathrm{eff}/m = 0{,}082$, nên kết quả nhỏ hơn khoảng 8 phần trăm. (c) Theo @eq:sho-lab-line tung độ gốc là $(4\pi^2/k)(m_\mathrm{s}/3) = (\qty{1.636}{s^2/kg})(\qty{0.015}{kg}) = \qty{0.0245}{s^2}$. Phép khớp cho \qty{0.0275}{s^2} với sai số chuẩn \qty{0.0063}{s^2}, nên hai giá trị khác nhau nửa sai số chuẩn.
:::

::: answer exr:sho-two-springs
(c) Giữa hai bức tường $T = \qty{0.444}{s}$; khi nối tiếp $k = \qty{18.8}{N/m}$ và $T = \qty{0.918}{s}$.
:::

::: solution exr:sho-two-springs
(a) Lúc đứng yên, hai lực lò xo tác dụng lên khối triệt tiêu nhau, dù chúng có giá trị bao nhiêu. Dịch khối một đoạn $x$ sang phải. Khi đó lò xo bên trái kéo thêm $k_1 x$ sang trái, và lò xo bên phải đẩy thêm $k_2 x$ sang trái. Lực tổng hợp là $-(k_1 + k_2)x$, nên $\omega_0^2 = (k_1 + k_2)/m$. (b) Hai lò xo chịu cùng một lực $F$, vì chỗ nối nhẹ giữa chúng không có khối lượng. Chúng giãn $F/k_1$ và $F/k_2$, và khối dịch chuyển một đoạn bằng tổng: $F(1/k_1 + 1/k_2)$. Vậy cặp lò xo tác dụng như một lò xo với $1/k = 1/k_1 + 1/k_2$. Trọng lực chỉ dời vị trí cân bằng, như trong @der:sho-hanging. (c) Giữa hai bức tường, $T = 2\pi\sqrt{(\qty{0.40}{kg})/(\qty{80}{N/m})} = \qty{0.444}{s}$. Khi nối tiếp, $k = (30 \times 50/80)\ \mathrm{N/m} = \qty{18.75}{N/m}$, và $T = 2\pi\sqrt{(\qty{0.40}{kg})/(\qty{18.75}{N/m})} = \qty{0.918}{s}$.
:::

::: answer exr:sho-u-tube
(b) $T = \qty{0.90}{s}$. (c) Nó không phụ thuộc vào cả hai.
:::

::: solution exr:sho-u-tube
(a) Gọi khối lượng của cả cột chất lỏng là $m$. Mọi phần của cột dịch chuyển một đoạn $x$ dọc theo ống, nên toàn bộ khối lượng chuyển động với tốc độ $\dot{x}$. Hai mặt chất lỏng chênh nhau một độ cao $2x$. Phần chất lỏng dư ở bên cao là một cột dài $2x$, có trọng lượng $(2x/\ell)mg$. Không có gì ở bên kia cân bằng nó, và nó đẩy cả cột trở lại. Vậy $m\ddot{x} = -(2mg/\ell)x$, và $\omega_0^2 = 2g/\ell$. (b) $T = 2\pi\sqrt{(\qty{0.40}{m})/(2\,\const{g})} = \qty{0.897}{s}$. (c) Khối lượng riêng và diện tích mặt cắt chỉ làm thay đổi khối lượng $m$, đại lượng này có mặt trong độ cứng và trong quán tính, và bị triệt tiêu. Chuyển động giống một con lắc có chiều dài $\ell/2$.
:::

::: answer exr:sho-tunnel
(b) \qty{42}{min}. (c) \qty{7.9}{km/s}. Vệ tinh có cùng chu kì, \qty{84}{min}.
:::

::: solution exr:sho-tunnel
(a) Gọi $s$ là khoảng cách dọc theo đường hầm tính từ điểm giữa của nó, và $b$ là khoảng cách từ đường hầm tới tâm, nên $r^2 = s^2 + b^2$. Thành phần của trọng lực dọc theo đường hầm là $mg(r/R)(s/r) = mgs/R$, hướng về điểm giữa. Thành phần vuông góc với đường hầm được thành hầm cân bằng. Vậy $m\ddot{s} = -(mg/R)s$, và $T = 2\pi\sqrt{R/g}$, như nhau với mọi $b$. (b) Với $R = \const{R_E_mean}$, $T = 2\pi\sqrt{(\const{R_E_mean})/\const{g}} = \qty{5063}{s}$, tức \qty{84.4}{min}. Chuyến đi bằng nửa chu kì, \qty{42.2}{min}, với một đường hầm ngắn hay dài. (c) Tốc độ lớn nhất là $A\omega_0 = R\sqrt{g/R} = \sqrt{gR} = \qty{7.90}{km/s}$. Một vệ tinh bay sát mặt đất cũng có tốc độ $\sqrt{gR}$, và chu kì $2\pi R/\sqrt{gR} = 2\pi\sqrt{R/g}$. Vật trong đường hầm chuyển động như cái bóng của vệ tinh, như trong đường tròn tham chiếu của @sec:sho-solution. Trái Đất thật đặc hơn ở gần tâm, nên trọng lực bên trong không tỉ lệ với $r$, và chuyến đi qua tâm ngắn hơn.
:::

::: answer exr:sho-hoop
Cái vòng: $T = \qty{1.10}{s}$, bằng chu kì của một con lắc đơn có chiều dài $2R = \qty{30}{cm}$. Cái đĩa: $T = \qty{0.95}{s}$.
:::

::: solution exr:sho-hoop
Với cái vòng, toàn bộ khối lượng ở khoảng cách $R$ tới tâm, nên mômen quán tính đối với tâm là $mR^2$. Đối với cái đinh, @eq:parallel-axis cho $I = mR^2 + mR^2 = 2mR^2$, và $d = R$. Theo @eq:sho-physical-pendulum, $T = 2\pi\sqrt{2mR^2/(mgR)} = 2\pi\sqrt{2R/g} = 2\pi\sqrt{(\qty{0.30}{m})/\const{g}} = \qty{1.10}{s}$. Đây là chu kì của một con lắc đơn có chiều dài $2R$. Với cái đĩa, $I = \tfrac12 mR^2 + mR^2 = \tfrac32 mR^2$, nên $T = 2\pi\sqrt{3R/(2g)} = 2\pi\sqrt{(\qty{0.225}{m})/\const{g}} = \qty{0.952}{s}$. Cái đĩa có nhiều khối lượng ở gần tâm hơn, nên với cùng một mômen lực nó có quán tính nhỏ hơn và dao động nhanh hơn.
:::

::: answer exr:sho-phase-read
$A = \qty{3.0}{cm}$, tốc độ lớn nhất \qty{12}{cm/s}, $\omega_0 = \qty{4.0}{rad/s}$, $T = \qty{1.57}{s}$, $v_0 = \qty{-10.4}{cm/s}$ và $\varphi = 4\pi/3$, hay $-2\pi/3$. Vật chuyển động ra xa vị trí giữa.
:::

::: solution exr:sho-phase-read
Hình elip cắt trục vị trí tại $\pm\qty{3.0}{cm}$ và trục vận tốc tại $\pm\qty{12}{cm/s}$. Vậy $A = \qty{3.0}{cm}$ và $A\omega_0 = \qty{12}{cm/s}$, cho $\omega_0 = \qty{4.0}{rad/s}$ và $T = 2\pi/\omega_0 = \qty{1.57}{s}$. Dấu chấm nằm trên elip, nên $(x_0/A)^2 + (v_0/(A\omega_0))^2 = 1$, và $v_0 = -\tfrac{\sqrt{3}}{2}(\qty{12}{cm/s}) = \qty{-10.4}{cm/s}$, mang dấu trừ vì dấu chấm nằm dưới trục. Khi đó $C = \qty{-1.5}{cm}$ và $S = v_0/\omega_0 = \qty{-2.6}{cm}$. Cả hai đều âm, nên $\varphi$ nằm giữa $\pi$ và $3\pi/2$: $\cos\varphi = -\tfrac12$ cho $\varphi = 4\pi/3$. Vật ở phía âm và chuyển động về phía $-x$, ra xa vị trí giữa, về điểm quay lui của nó tại $x = -A$.
:::

::: answer exr:sho-floating-block
$T = \qty{0.491}{s}$ trong nước ngọt và \qty{0.485}{s} trong nước biển.
:::

::: solution exr:sho-floating-block
Khối nổi với phần $600/1000$ chiều cao của nó ở dưới nước, nên $h = \qty{6.0}{cm}$. Theo @eq:sho-floating, $T = 2\pi\sqrt{(\qty{0.060}{m})/\const{g}} = \qty{0.491}{s}$. Trong nước biển $h = (600/1025) \times \qty{10}{cm} = \qty{5.85}{cm}$ và $T = \qty{0.485}{s}$. Nước đặc hơn giữ khối ở cao hơn, và độ sâu ngắn hơn cho chu kì ngắn hơn.
:::

::: answer exr:sho-space-scale
Cái ghế có khối lượng \qty{12.4}{kg} và nhà du hành \qty{65.3}{kg}.
:::

::: solution exr:sho-space-scale
Từ $T = 2\pi\sqrt{m/k}$ ta có $m = kT^2/(4\pi^2)$. Cái ghế trống có $m = (\qty{606}{N/m})(\qty{0.90}{s})^2/(4\pi^2) = \qty{12.4}{kg}$. Khi có nhà du hành, $(\qty{606}{N/m})(\qty{2.25}{s})^2/(4\pi^2) = \qty{77.7}{kg}$, nên cô có khối lượng \qty{65.3}{kg}. Phương pháp này đo quán tính, không đo trọng lượng, nên nó dùng được khi không có trọng lực. Nếu cô dịch chuyển so với ghế, cơ thể cô là một khối lượng thứ hai gắn vào một lò xo thứ hai, các phần mềm của cơ thể. Khi đó chuyển động không còn là một dao động với một chu kì, và khối lượng mà công thức cho là sai.
:::

::: answer exr:sho-isotope
$f = \qty{6.43e13}{Hz}$ và $\lambda = \qty{4.66}{\mu m}$.
:::

::: solution exr:sho-isotope
Khối lượng rút gọn là $\mu = (\qty{2.0141}{u})(\qty{34.969}{u})/(\qty{36.983}{u}) = \qty{1.9044}{u}$. Với cùng $k$, tần số tỉ lệ với $1/\sqrt{\mu}$: $f = (\qty{8.96e13}{Hz})\sqrt{0{,}97956/1{,}9044} = \qty{6.43e13}{Hz}$. Bước sóng là $\lambda = \const{c}/f = \qty{4.66}{\mu m}$. Nguyên tử nặng hơn làm dao động chậm đi gần $\sqrt{2}$ lần, vì gần như toàn bộ chuyển động là chuyển động của nguyên tử nhẹ.
:::

::: answer exr:sho-clock
Khoảng \qty{15}{s} mỗi ngày. Một con lắc \qty{1}{m} dài quá \qty{0.34}{mm} cho cùng một sai số.
:::

::: solution exr:sho-clock
Theo @eq:sho-pendulum-correction, độ thay đổi tương đối của chu kì là $(\theta_1^2 - \theta_0^2)/16$. Với $\theta_0 = \qty{0.0698}{rad}$ và $\theta_1 = \qty{0.0873}{rad}$, nó bằng $1{,}71 \times 10^{-4}$. Đồng hồ đếm số dao động, nên nó chạy chậm đúng phần này của mỗi ngày: $1{,}71 \times 10^{-4} \times \qty{86400}{s} = \qty{14.8}{s}$. Vì $T \propto \sqrt{L}$, cùng sai số đó xuất hiện khi chiều dài thay đổi tương đối $2 \times 1{,}71 \times 10^{-4}$, tức \qty{0.34}{mm} với một con lắc \qty{0.994}{m}.
:::

::: answer exr:sho-bottle-note
Khoảng \qty{240}{mL}, còn lại khoảng \qty{510}{mL} không khí.
:::

::: solution exr:sho-bottle-note
Theo @eq:sho-bottle, $f \propto 1/\sqrt{V}$ khi cổ chai không đổi. Để đi từ \qty{108}{Hz} lên \qty{131}{Hz}, thể tích không khí phải là $(\qty{750}{mL})(108/131)^2 = \qty{510}{mL}$, nên hãy rót vào \qty{240}{mL}. Câu trả lời chỉ gần đúng vì ba lí do. Chiều dài $\ell$ của nút không khí là một ước lượng. Mô hình cần không khí trong thân chai bị nén đều, điều này không đúng khi thân chai dài. Và tần số \qty{108}{Hz} tự nó là một kết quả của mô hình. Lúc đầu hãy rót ít hơn, thổi, rồi thêm nước cho tới khi nốt nhạc đúng.
:::

::: answer exr:sho-cubic
(b) Từ $2A$, chu kì ngắn bằng một nửa, và tốc độ lớn nhất lớn gấp bốn lần.
:::

::: solution exr:sho-cubic
(a) Đơn vị của $k_3$ là $\mathrm{N/m^3} = \mathrm{kg/(m^2\,s^2)}$. Đặt $T = m^a k_3^b A^c$. Kilôgam cho $a + b = 0$, giây cho $-2b = 1$, và mét cho $-2b + c = 0$. Vậy $b = -\tfrac12$, $a = \tfrac12$ và $c = -1$: $T = C\sqrt{m/k_3}/A$. (b) Biên độ gấp đôi làm chu kì giảm một nửa. Năng lượng là $\tfrac14 k_3 A^4$, toàn bộ là động năng ở vị trí giữa, nên tốc độ lớn nhất là $A^2\sqrt{k_3/(2m)}$, lớn gấp bốn lần khi xuất phát từ $2A$. (c) Giếng $U = \tfrac14 k_3 x^4$ phẳng ở gần đáy và dốc ở hai bên. Một dao động lớn hơn chạm tới các thành dốc, nơi lực mạnh, và bị đẩy lại nhanh. Giếng của một con lắc, $mgL(1 - \cos\theta)$, phẳng hơn parabol của nó ở các góc lớn, nên một dao động lớn bị đẩy lại chậm và mất nhiều thời gian hơn.
:::

::: answer exr:sho-lab-band
(a) Hàng thứ nhất: \qty{28.0}{N/m} và \qty{19.5}{N/m}. Hàng cuối: \qty{49.1}{N/m} và \qty{26.3}{N/m}. (b) $\mathrm{d}F/\mathrm{d}x = \qty{27.7}{N/m}$ và \qty{49.7}{N/m}, gần với $4\pi^2 m/T^2$. (c) Tải tăng 2,22 lần và độ cứng tăng 1,79 lần, nên $T$ tăng $\sqrt{2{,}22/1{,}79} = 1{,}11$ lần.
:::

::: solution exr:sho-lab-band
(a) Hàng thứ nhất: $4\pi^2(\qty{0.205}{kg})/(\qty{0.538}{s})^2 = \qty{28.0}{N/m}$, và $(\qty{0.205}{kg})\const{g}/(\qty{0.103}{m}) = \qty{19.5}{N/m}$. Hàng cuối: $4\pi^2(\qty{0.455}{kg})/(\qty{0.605}{s})^2 = \qty{49.1}{N/m}$, và $(\qty{0.455}{kg})\const{g}/(\qty{0.170}{m}) = \qty{26.3}{N/m}$. (b) $\mathrm{d}F/\mathrm{d}x = \qty{15}{N/m} + 3(\qty{400}{N/m^3})x^2$. Tại $x = \qty{0.103}{m}$ nó bằng \qty{27.7}{N/m}, và tại $x = \qty{0.170}{m}$ nó bằng \qty{49.7}{N/m}. Các giá trị này khớp với $4\pi^2 m/T^2$ trong khoảng 1 phần trăm, cỡ sai số của lần chạy, và không khớp với $mg/x$. Một dao động nhỏ quanh vị trí cân bằng cảm nhận độ dốc của đường cong lực tại đó. (c) Với một dao động nhỏ, $T = 2\pi\sqrt{m/(\mathrm{d}F/\mathrm{d}x)}$. Từ hàng thứ nhất đến hàng cuối, $m$ tăng $0{,}455/0{,}205 = 2{,}22$ lần và $\mathrm{d}F/\mathrm{d}x$ tăng $49{,}7/27{,}7 = 1{,}79$ lần. Vậy $T$ tăng $\sqrt{2{,}22/1{,}79} = 1{,}11$ lần, gần với tỉ số $0{,}605/0{,}538 = 1{,}12$ của bảng. Trên một lò xo tuyến tính, $T$ sẽ tăng $\sqrt{2{,}22} = 1{,}49$ lần, trừ đi ảnh hưởng nhỏ của $m_\mathrm{eff}$.
:::

::: answer exr:sho-virial
(c) Với $n = 2$, $\langle K \rangle = \langle U \rangle$. Với $n = 4$, $\langle K \rangle = \tfrac23 E$.
:::

::: hint exr:sho-virial
Lấy giá trị trung bình của hai vế của (a) trong một chu kì. Với $U = c\lvert x\rvert^n$, hãy viết $xF_x$ theo $U$.
:::

::: solution exr:sho-virial
(a) Theo quy tắc đạo hàm của tích, $\frac{\mathrm{d}}{\mathrm{d}t}(mx\dot{x}) = m\dot{x}^2 + mx\ddot{x} = m\dot{x}^2 + xF_x$, vì $m\ddot{x} = F_x$. (b) Giá trị trung bình trong một chu kì của đạo hàm của một hàm lặp lại bằng không, vì hàm có cùng giá trị ở hai đầu. Vậy $0 = \langle m\dot{x}^2 \rangle + \langle xF_x \rangle = 2\langle K \rangle + \langle xF_x \rangle$. Với $U = c\lvert x\rvert^n$, lực là $F_x = -\mathrm{d}U/\mathrm{d}x$, nên $xF_x = -nc\lvert x\rvert^n = -nU$. Khi đó $2\langle K \rangle = n\langle U \rangle$. (c) Với $n = 2$ ta có $\langle K \rangle = \langle U \rangle$, như trong @eq:sho-mean-energy. Với $n = 4$, $\langle K \rangle = 2\langle U \rangle$, và $E = \langle K \rangle + \langle U \rangle$ cho $\langle K \rangle = \tfrac23 E$. Kết quả này là định lí virial, và nó cũng đúng cho các quỹ đạo, với $n = -1$.
:::

::: answer exr:sho-damped-unique
Năng lượng của hiệu bây giờ không thể tăng, thay vì giữ không đổi; nó bắt đầu từ không và không thể âm, nên nó luôn bằng không.
:::

::: hint exr:sho-damped-unique
Viết phương trình cho hiệu của hai nghiệm, rồi lấy đạo hàm năng lượng $\tfrac12 m\dot{d}^2 + \tfrac12 kd^2$ của nó như trong @der:sho-uniqueness.
:::

::: solution exr:sho-damped-unique
Phương trình vẫn tuyến tính, nên hiệu $d = x_1 - x_2$ của hai nghiệm có cùng trạng thái đầu thỏa mãn $m\ddot{d} = -kd - b\dot{d}$, với $d = \dot{d} = 0$ tại $t = 0$. Với $E_d = \tfrac12 m\dot{d}^2 + \tfrac12 kd^2$ như trước, $\dot{E}_d = \dot{d}(m\ddot{d} + kd) = -b\dot{d}^2 \le 0$. Bước này thay đổi: đạo hàm không bằng không, nhưng nó không bao giờ dương. Vậy $E_d$ không bao giờ tăng, theo định lí giá trị trung bình. Nó bắt đầu từ không và không bao giờ âm, nên nó luôn bằng không, và $d = 0$ với mọi $t \ge 0$. Chứng minh chỉ cần lực thêm vào lấy năng lượng đi, không bao giờ cung cấp năng lượng.
:::
