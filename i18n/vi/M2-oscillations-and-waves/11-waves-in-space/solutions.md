---
title: Lời giải
source: content/M2-oscillations-and-waves/11-waves-in-space/solutions.md
source_hash: "162620f8"
translator: agent:m1ch13
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wsp-membrane
1. Đơn vị của $S/\sigma$ là $(\mathrm{N/m})/(\mathrm{kg/m^2}) = \mathrm{N\,m/kg} = (\mathrm{kg\,m/s^2})\,\mathrm{m/kg} = \mathrm{m^2/s^2}$. Căn bậc hai của nó có đơn vị $\mathrm{m/s}$, đơn vị của một tốc độ.
2. Mọi tần số đều tỉ lệ với $v = \sqrt{S/\sigma}$, nên mọi tần số tăng $\sqrt{2} = 1{,}41$ lần. Tỉ số giữa các mode không đổi.
3. Mode (4, 1). Với $L_x = 2L_y$, $(4/L_x)^2 + (1/L_y)^2 = 4/L_y^2 + 1/L_y^2 = (2/L_x)^2 + (2/L_y)^2$.
4. Ba đường. Thừa số $\sin(3\pi x/L_x)$ bằng không trên hai đường song song với cạnh $L_y$, tại $x = L_x/3$ và $x = 2L_x/3$. Thừa số $\sin(2\pi y/L_y)$ bằng không trên một đường song song với cạnh $L_x$, tại $y = L_y/2$.
:::

::: answer chk:wsp-drum
1. Hai đường kính nút và hai đường tròn nút bên trong vành. Tính cả vành, mode có ba đường tròn nút.
2. $f_{21} = (j_{21}/j_{01})\,f_{01} = (5{,}136/2{,}405) \times \qty{120}{Hz} = \qty{256}{Hz}$.
3. Theo @eq:wsp-drum-frequencies, mọi tần số đều tỉ lệ với $1/R$, nên mọi tần số giảm một nửa. Tỉ số giữa các mode không đổi.
4. Cú đánh không kích thích các mode có $m \ge 1$. Với các mode này $J_m(0) = 0$, nên tâm nằm trên các đường kính nút của chúng và không chuyển động. Một lực đặt tại một điểm không chuyển động thì không sinh công lên mode đó. Chỉ các mode $(0, n)$ bắt đầu dao động.
:::

::: answer chk:wsp-plane-spherical
1. Vectơ $\mathbf{k}$ chỉ theo hướng truyền, nên sóng truyền theo $-z$. Bước sóng của nó là $\lambda = 2\pi/|\mathbf{k}| = 2\pi/(\qty{20}{rad/m}) = \qty{0.314}{m}$.
2. Khoảng cách lớn gấp 3 lần, nên cường độ nhỏ đi 9 lần: $\qty{0.040}{W/m^2}/9 = \qty{4.4e-3}{W/m^2}$. Công suất là $P = 4\pi r^2 I = 4\pi(\qty{2.0}{m})^2(\qty{0.040}{W/m^2}) = \qty{2.0}{W}$.
3. Năng lượng quyết định cường độ, không phải biên độ. Cường độ giảm theo $1/r^2$, vì cùng một công suất đi qua mỗi mặt cầu. Cường độ tỉ lệ với bình phương biên độ, nên biên độ giảm theo $1/r$.
4. Mặt đất cứng phản xạ âm, nên toàn bộ công suất đi vào nửa không gian phía trên mặt đất. Nó đi qua một nửa mặt cầu có diện tích $2\pi r^2$, và $I = P/(2\pi r^2)$: gấp đôi giá trị trong không khí thoáng.
:::

::: answer chk:wsp-doppler
1. Nguồn chuyển động: $f' = f/(1 - 1/10) = \qty{555.6}{Hz}$. Người quan sát chuyển động: $f' = f(1 + 1/10) = \qty{550}{Hz}$. Hai giá trị khác nhau vì nguồn chuyển động làm thay đổi bước sóng trong không khí, còn người quan sát chuyển động thì không.
2. Không. Trong hệ quy chiếu của không khí, còi đi ra xa bạn với tốc độ $\qty{15}{m/s}$ và bạn đi về phía nó với tốc độ $\qty{15}{m/s}$, nên $f' = f(v + 15)/(v + 15) = f$. Ngoài ra, khoảng cách giữa hai bên không đổi, nên các đỉnh sóng tới nơi đều đặn như khi chúng rời đi.
3. Không. Khi xe còn ở xa, đường ngắm gần như dọc theo con đường, $\cos\theta \approx 1$, và cao độ giữ gần $fv/(v - v_\mathrm{src})$. Nó chỉ giảm trong lúc xe đi qua. Độ to tăng khi xe tới gần, và tai có thể nhầm điều này với cao độ tăng.
4. $\theta_\mathrm{M} = \arcsin(1/1{,}2) = 56{,}4^\circ$.
:::

## Bài tập

::: answer exr:wsp-soap-film
(a) $v = \qty{7.07}{m/s}$. (b) $f_{11} = \qty{50.0}{Hz}$ và $f_{21} = \qty{79.1}{Hz}$. (c) Không khí có khối lượng gấp 24 lần màng, nên các tần số thật thấp hơn khoảng 5 lần: gần $\qty{10}{Hz}$ với mode (1, 1).
:::

::: solution exr:wsp-soap-film
(a) Theo @eq:wsp-membrane-speed, $v = \sqrt{S/\sigma} = \sqrt{(\qty{0.050}{N/m})/(\qty{1.0e-3}{kg/m^2})} = \qty{7.07}{m/s}$. (b) Theo @eq:wsp-rect-frequencies với $L_x = L_y = L$, $f_{mn} = (v/2L)\sqrt{m^2 + n^2}$. Ở đây $v/2L = \qty{35.36}{Hz}$, nên $f_{11} = (v/2L)\sqrt{2} = \qty{50.0}{Hz}$ và $f_{21} = (v/2L)\sqrt{5} = \qty{79.1}{Hz}$. (c) Khối lượng của không khí, $\qty{0.024}{kg/m^2}$, gấp 24 lần $\sigma$. Lực căng tác dụng lên cả màng lẫn không khí, nên khối lượng trên một đơn vị diện tích trong $v = \sqrt{S/\sigma}$ là khoảng $\qty{0.025}{kg/m^2}$, lớn hơn 25 lần. Các tần số giảm khoảng $\sqrt{25} = 5$ lần, còn khoảng $\qty{10}{Hz}$ với mode (1, 1). Với màng xà phòng, không khí không phải là một hiệu chỉnh nhỏ: nó quyết định các tần số.
:::

::: answer exr:wsp-rect-2to1
(a) $f_{11} = \qty{211}{Hz}$. (c) (1, 1) 1; (2, 1) 1,265; (3, 1) 1,612; (1, 2) 1,844; (4, 1) và (2, 2) 2,000; (3, 2) 2,236. (d) (4, 1) và (2, 2), ở $\qty{423}{Hz}$.
:::

::: solution exr:wsp-rect-2to1
(a) Theo @eq:wsp-rect-frequencies, $f_{11} = (v/2)\sqrt{(1/L_x)^2 + (1/L_y)^2} = \qty{37.8}{m/s} \times \sqrt{6{,}25 + 25}\ \mathrm{m^{-1}} = \qty{211}{Hz}$. (b) Với $L_x = 2L_y$, $(m/L_x)^2 + (n/L_y)^2 = (m^2 + 4n^2)/L_x^2$. Mode (1, 1) có $m^2 + 4n^2 = 5$. Tỉ số của các căn bậc hai là $\sqrt{(m^2 + 4n^2)/5}$. (c) Điều kiện $f_{mn} \le 2{,}3 f_{11}$ nghĩa là $m^2 + 4n^2 \le 26{,}45$. Các giá trị của $m^2 + 4n^2$ thỏa mãn là 5, 8, 13, 17, 20, 20 và 25, ứng với (1, 1), (2, 1), (3, 1), (1, 2), (4, 1), (2, 2) và (3, 2). Các tỉ số là 1; 1,265; 1,612; 1,844; 2,000; 2,000 và 2,236. Mode tiếp theo, (5, 1), có 2,408. (d) Các mode (4, 1) và (2, 2) đều có $m^2 + 4n^2 = 20$, nên $f = 2f_{11} = \qty{423}{Hz}$. Mode (4, 1) có ba đường nút song song với cạnh ngắn, tại $x = \qty{0.10}{m}$, $\qty{0.20}{m}$ và $\qty{0.30}{m}$. Mode (2, 2) có một đường nút tại $x = \qty{0.20}{m}$ và một đường tại $y = \qty{0.10}{m}$. Các đường nút chia khung của (4, 1) thành bốn ô $\qty{0.10}{m}$ nhân $\qty{0.20}{m}$, và khung của (2, 2) thành bốn ô $\qty{0.20}{m}$ nhân $\qty{0.10}{m}$. Mỗi ô là một màng nhỏ có biên cố định, dao động ở mode thấp nhất của nó. Các ô của hai mode là cùng một hình chữ nhật, xoay đi $90^\circ$, nên chúng có cùng tần số.
:::

::: answer exr:wsp-square-13
(a) $f = (v/2L)\sqrt{10} = 1{,}581\,v/L$. (b) Tổng có đường cong kín $\sin^2(\pi x/L) + \sin^2(\pi y/L) = 3/2$: hình A. Hiệu có hai đường chéo: hình B. (c) Xem lời giải.
:::

::: solution exr:wsp-square-13
(a) Theo @eq:wsp-rect-frequencies với $L_x = L_y = L$, $f_{mn} = (v/2L)\sqrt{m^2 + n^2}$. Cả hai mode đều có $m^2 + n^2 = 1 + 9 = 10$, nên $f = (v/2L)\sqrt{10} = 1{,}581\,v/L$. (b) Đặt $X = \sin(\pi x/L)$ và $Y = \sin(\pi y/L)$. Khi đó $\sin(3\pi y/L) = Y(3 - 4Y^2)$ và $\sin(3\pi x/L) = X(3 - 4X^2)$, và
$$ z_\pm = XY(3 - 4Y^2) \pm XY(3 - 4X^2). $$
Với tổng, $z_+ = XY(6 - 4X^2 - 4Y^2)$. Bên trong hình vuông $X > 0$ và $Y > 0$, nên $z_+ = 0$ chỉ khi $X^2 + Y^2 = 3/2$. Đây là một đường cong kín bao quanh tâm: hình A. Với hiệu, $z_- = 4XY(X^2 - Y^2)$. Bên trong hình vuông nó chỉ bằng không khi $X = Y$, tức là $y = x$ hoặc $y = L - x$: hai đường chéo, hình B. (c) Trên đường thẳng $y = L/2$, $Y = 1$, nên đường cong cần $X^2 = 1/2$, $\sin(\pi x/L) = 1/\sqrt{2}$. Bên trong hình vuông điều này cho $\pi x/L = \pi/4$ hoặc $3\pi/4$, nên $x = L/4$ hoặc $x = 3L/4$.
:::

::: answer exr:wsp-drum-pattern
(a) (4, 1), (2, 2) và (0, 3). (b) 3,155; 3,500 và 3,598. (c) $\qty{609}{Hz}$, $\qty{675}{Hz}$ và $\qty{694}{Hz}$. (d) $0{,}610R$.
:::

::: solution exr:wsp-drum-pattern
(a) Hình (a) có bốn đường kính nút và chỉ có vành là đường tròn nút: (4, 1). Hình (b) có hai đường kính nút và một đường tròn nút bên trong vành: (2, 2). Hình (c) không có đường kính nút và có hai đường tròn nút bên trong vành: (0, 3). (b) Theo @eq:wsp-drum-frequencies, $f_{mn}/f_{01} = j_{mn}/j_{01}$: $7{,}588/2{,}405 = 3{,}155$, $8{,}417/2{,}405 = 3{,}500$ và $8{,}654/2{,}405 = 3{,}598$. (c) $3{,}155 \times \qty{193}{Hz} = \qty{609}{Hz}$, $3{,}500 \times \qty{193}{Hz} = \qty{675}{Hz}$ và $3{,}598 \times \qty{193}{Hz} = \qty{694}{Hz}$. Ba mode này nằm cách nhau không quá $\qty{90}{Hz}$. (d) Mode (2, 2) có thừa số theo bán kính $J_2(j_{22}r/R)$. Nó bằng không bên trong vành tại nơi $j_{22}r/R = j_{21}$, nên $r = (j_{21}/j_{22})R = (5{,}136/8{,}417)R = 0{,}610R$.
:::

::: answer exr:wsp-drum-tune
(a) $v = \qty{69.1}{m/s}$ và $S = \qty{1.67e3}{N/m}$. (b) $\qty{234}{Hz}$, $\qty{314}{Hz}$ và $\qty{337}{Hz}$. Mode (2, 1) gần nhất, cao hơn quãng tám 6,8 phần trăm. (c) Không. Tỉ số giữa các mode không phụ thuộc vào $S$.
:::

::: solution exr:wsp-drum-tune
(a) Theo @eq:wsp-drum-frequencies, $v = 2\pi R f_{01}/j_{01} = 2\pi \times \qty{0.18}{m} \times \qty{147}{Hz}/2{,}405 = \qty{69.1}{m/s}$. Khi đó $S = \sigma v^2 = \qty{0.35}{kg/m^2} \times (\qty{69.1}{m/s})^2 = \qty{1.67e3}{N/m}$. (b) $f_{11} = 1{,}593 \times \qty{147}{Hz} = \qty{234}{Hz}$, $f_{21} = 2{,}136 \times \qty{147}{Hz} = \qty{314}{Hz}$ và $f_{02} = 2{,}295 \times \qty{147}{Hz} = \qty{337}{Hz}$. Mode (2, 1) gần $\qty{294}{Hz}$ nhất. Nó bằng $\qty{314}{Hz}/\qty{294}{Hz} = 1{,}068$ lần quãng tám, tức là cao hơn 6,8 phần trăm. Tai dễ dàng nghe ra một độ lệch cỡ này. (c) Không. Thay đổi $S$ làm thay đổi $v$, và do đó làm mọi tần số thay đổi cùng một hệ số. Tỉ số $f_{21}/f_{01} = j_{21}/j_{01} = 2{,}136$ được tính từ các nghiệm của hàm Bessel và giữ nguyên. Để thay đổi các tỉ số, người làm trống phải thay đổi chính mặt trống, chẳng hạn đắp thêm khối lượng vào giữa mặt trống, như trên trống tabla.
:::

::: answer exr:wsp-timpani-data
(a) Các tỉ số lí tưởng là 1; 1,340; 1,665 và 1,980. Các tỉ số đo được lớn hơn chúng 1,119; 1,189 và 1,232 lần. (b) $c = 0{,}493$. Các độ lệch là $+1{,}4$, $+1{,}4$, $+0{,}4$ và $-1{,}0$ phần trăm. (c) Xem gợi ý.
:::

::: hint exr:wsp-timpani-data
(a) Theo @eq:wsp-drum-frequencies, các tỉ số lí tưởng là $j_{m1}/j_{11}$. Chia mỗi tỉ số đo được cho tỉ số lí tưởng. (b) Gọi $r_k$ là các tỉ số đo được và $k = 2, 3, 4, 5$. Tổng $\sum (r_k - kc)^2$ nhỏ nhất tại nơi đạo hàm của nó theo $c$ bằng không, điều này cho $c = \sum k r_k/\sum k^2$. Ở đây $\sum k r_k = 26{,}62$ và $\sum k^2 = 54$. (c) Trong mode (1, 1) mỗi nửa mặt trống là một vùng lớn chuyển động theo một chiều, nên nó phải đẩy một thể tích không khí lớn ra chỗ khác. Trong mode (4, 1) mặt trống có tám vùng hẹp, và không khí chỉ chảy ngang từ mỗi vùng sang vùng bên cạnh. Mode (1, 1) mang theo nhiều không khí nhất, nên không khí làm tần số của nó giảm nhiều nhất. Khi chia cho $f_{11}$, mọi tỉ số khác đều tăng, và $m$ càng cao thì mode mang theo càng ít không khí và tỉ số của nó tăng càng nhiều.
:::

::: answer exr:wsp-plane-wave-vector
(a) $k = \qty{20.0}{rad/m}$, $\lambda = \qty{0.314}{m}$. (b) $f = \qty{1.09}{kHz}$. (c) $53{,}1^\circ$. (d) $\psi = A\cos(\omega t - k_x x - k_y y)$ với $k_x = \qty{12}{rad/m}$, $k_y = \qty{16}{rad/m}$ và $\omega = \qty{6860}{rad/s}$.
:::

::: solution exr:wsp-plane-wave-vector
(a) $k = |\mathbf{k}| = \sqrt{12^2 + 16^2}\ \mathrm{rad/m} = \qty{20.0}{rad/m}$, nên $\lambda = 2\pi/k = \qty{0.314}{m}$. (b) $\omega = vk = \qty{6860}{rad/s}$, và $f = \omega/2\pi = \qty{1.09}{kHz}$. (c) Hướng truyền là $\hat{\mathbf{n}} = \mathbf{k}/k = (0{,}6; 0{,}8; 0)$, hợp với trục $x$ một góc $\arctan(16/12) = 53{,}1^\circ$, trong mặt phẳng $xy$. (d) Theo @eq:wsp-plane-wave, $\psi = A\cos(\omega t - \mathbf{k}\cdot\mathbf{r}) = A\cos(\omega t - k_x x - k_y y)$, với các giá trị ở trên.
:::

::: answer exr:wsp-two-meters
(a) $r_\mathrm{A} = \qty{4.0}{m}$. (b) $P = \qty{0.40}{W}$.
:::

::: solution exr:wsp-two-meters
(a) Theo @eq:wsp-inverse-square, $I_\mathrm{A} r_\mathrm{A}^2 = I_\mathrm{B} r_\mathrm{B}^2$, nên $r_\mathrm{B}/r_\mathrm{A} = \sqrt{I_\mathrm{A}/I_\mathrm{B}} = \sqrt{4{,}0} = 2{,}0$. Với $r_\mathrm{B} = r_\mathrm{A} + \qty{4.0}{m}$, ta được $r_\mathrm{A} = \qty{4.0}{m}$ và $r_\mathrm{B} = \qty{8.0}{m}$. (b) $P = 4\pi r_\mathrm{A}^2 I_\mathrm{A} = 4\pi(\qty{4.0}{m})^2(\qty{2.0e-3}{W/m^2}) = \qty{0.40}{W}$. Máy đo B cho cùng kết quả: $4\pi(\qty{8.0}{m})^2(\qty{5.0e-4}{W/m^2}) = \qty{0.40}{W}$.
:::

::: answer exr:wsp-voice-estimate
(a) Khoảng $\qty{1e-5}{W}$ khi nói chuyện và $\qty{1e-2}{W}$ khi hét. (b) Khoảng $\qty{600}{W}$, bằng mười bóng đèn $\qty{60}{W}$.
:::

::: solution exr:wsp-voice-estimate
(a) Công suất đi qua một mặt cầu bán kính $\qty{1}{m}$, nên $P = 4\pi r^2 I$. Khi nói chuyện, $P = 4\pi(\qty{1}{m})^2(\qty{1e-6}{W/m^2}) = \qty{1.3e-5}{W}$. Khi hét, $P = \qty{1.3e-2}{W}$. (b) Cường độ của nhiều giọng nói cộng lại, nên các công suất cộng lại: $50\,000 \times \qty{1.3e-2}{W} = \qty{630}{W}$. Đám đông ồn ào nhất có thể có cũng chỉ bằng khoảng mười bóng đèn $\qty{60}{W}$. Âm thanh mang rất ít công suất: tai là một máy dò rất nhạy.
:::

::: answer exr:wsp-air-absorption
(a) $2{,}5 \times 10^{-5}$. (b) $0{,}118$ ở $\qty{1}{kHz}$, và $9{,}6 \times 10^{-22}$ ở $\qty{8}{kHz}$. (c) Qua $\qty{2}{km}$ các tần số cao bị mất; chỉ các tần số thấp tới được nơi.
:::

::: solution exr:wsp-air-absorption
(a) Theo @eq:wsp-inverse-square, hệ số là $(\qty{10}{m}/\qty{2000}{m})^2 = 2{,}5 \times 10^{-5}$, như nhau ở mọi tần số. (b) Sự hấp thụ nhân cường độ với $e^{-\alpha r}$. Ở $\qty{1}{kHz}$, $\alpha r = 2{,}14$ và $e^{-2{,}14} = 0{,}118$. Ở $\qty{8}{kHz}$, $\alpha r = 48{,}4$ và $e^{-48{,}4} = 9{,}6 \times 10^{-22}$: không còn gì tới nơi. (c) Tiếng nổ đanh của sấm ở gần có nhiều tần số cao. Qua $\qty{2}{km}$, sự lan rộng làm giảm mọi tần số cùng một hệ số, nhưng sự hấp thụ loại bỏ các tần số cao. Phần tới được nơi là phần trầm của âm. Kênh sét cũng dài, nên các phần của nó ở những khoảng cách khác nhau. Âm của chúng tới vào những thời điểm khác nhau và kéo âm dài ra thành một tiếng ầm ì.
:::

::: answer exr:wsp-ambulance
(a) $\qty{755.0}{Hz}$. (b) $\qty{652.4}{Hz}$. (c) $\qty{751.0}{Hz}$.
:::

::: solution exr:wsp-ambulance
(a) Theo @eq:wsp-doppler với $v_\mathrm{obs} = 0$ và $v_\mathrm{src} = \qty{25}{m/s}$: $f' = fv/(v - v_\mathrm{src}) = (\qty{700}{Hz})(343)/(318) = \qty{755.0}{Hz}$. (b) Bây giờ $v_\mathrm{src} = \qty{-25}{m/s}$: $f' = (\qty{700}{Hz})(343)/(368) = \qty{652.4}{Hz}$. (c) Bây giờ $v_\mathrm{src} = 0$ và $v_\mathrm{obs} = \qty{25}{m/s}$: $f' = f(v + v_\mathrm{obs})/v = (\qty{700}{Hz})(368)/(343) = \qty{751.0}{Hz}$. Xe cứu thương chuyển động làm bước sóng trong không khí ngắn lại. Người nghe chuyển động không làm thay đổi bước sóng; người đó chỉ gặp các đỉnh sóng thường xuyên hơn. Không khí là hệ quy chiếu của âm, nên hai trường hợp khác nhau (@sec:wsp-medium-frame).
:::

::: answer exr:wsp-bat-echo
(a) $\qty{40.59}{kHz}$. (b) $\qty{41.18}{kHz}$, độ dịch $\qty{1.18}{kHz}$. (c) $2uf/v = \qty{1.17}{kHz}$, nhỏ hơn độ dịch chính xác khoảng $1{,}5\,\%$.
:::

::: solution exr:wsp-bat-echo
(a) Con dơi là một nguồn chuyển động về phía bức tường với tốc độ $u = \qty{5.0}{m/s}$, và bức tường là một người quan sát đứng yên: $f_\mathrm{w} = fv/(v - u) = (\qty{40.0}{kHz})(343)/(338) = \qty{40.59}{kHz}$. (b) Bây giờ bức tường là một nguồn đứng yên có tần số $f_\mathrm{w}$, và con dơi là một người quan sát chuyển động về phía nó với tốc độ $u$: $f_\mathrm{b} = f_\mathrm{w}(v + u)/v = \qty{41.18}{kHz}$. Độ dịch là $f_\mathrm{b} - f = \qty{1.18}{kHz}$. (c) Gộp lại, $f_\mathrm{b} = f(v + u)/(v - u) = f(1 + u/v)/(1 - u/v)$. Với $u \ll v$, $1/(1 - u/v) \approx 1 + u/v$, nên $f_\mathrm{b} \approx f(1 + u/v)^2 \approx f(1 + 2u/v)$, và độ dịch là $2uf/v = 2(\qty{5.0}{m/s})(\qty{40.0}{kHz})/(\qty{343}{m/s}) = \qty{1.17}{kHz}$. Con dơi có thể dùng độ dịch của tiếng vọng để biết nó tiến lại gần bức tường nhanh đến đâu.
:::

::: answer exr:wsp-car-closest
(a) Âm nghe thấy lúc $t = d/v$ rời xe lúc $t = 0$, với $\theta = 90^\circ$. (b) Xem gợi ý. (c) $\qty{400}{Hz}$ lúc $t = \qty{14.6}{ms}$, và $\qty{403.1}{Hz}$ lúc $t = 0$.
:::

::: hint exr:wsp-car-closest
(a) Âm nào rời xe với $\cos\theta = 0$, và nó mất bao lâu để tới người nghe? (b) Đặt xe ở $x = v_\mathrm{src}t_\mathrm{e}$ trên trục $x$ ở thời điểm $t_\mathrm{e}$, và người nghe ở khoảng cách $d$ từ gốc tọa độ. Âm nghe thấy lúc $t = 0$ rời xe lúc $t_\mathrm{e} < 0$, với $-t_\mathrm{e} = R/v$, trong đó $R$ là khoảng cách từ xe tới người nghe ở thời điểm $t_\mathrm{e}$. Góc thỏa mãn $\cos\theta = -v_\mathrm{src}t_\mathrm{e}/R$. Dùng hệ thức thứ nhất để viết $\cos\theta$ mà không có $t_\mathrm{e}$ và $R$. (c) Chiếc xe của ví dụ có $f = \qty{400}{Hz}$ và $v_\mathrm{src} = \qty{30}{m/s}$.
:::

::: answer exr:wsp-sonic-boom
(a) $\theta_\mathrm{M} = 41{,}8^\circ$. (b) $\qty{2.24}{km}$. (c) $\qty{4.35}{s}$.
:::

::: solution exr:wsp-sonic-boom
(a) Theo @eq:wsp-mach-angle, $\sin\theta_\mathrm{M} = v/v_\mathrm{src} = 1/1{,}5$, nên $\theta_\mathrm{M} = 41{,}8^\circ$. (b) Mép của nón chạy từ máy bay tới bạn, dưới đường bay một góc $\theta_\mathrm{M}$, nên $\tan\theta_\mathrm{M} = h/x$ và $x = h/\tan\theta_\mathrm{M} = \qty{2.0}{km}/0{,}894 = \qty{2.24}{km}$. (c) Máy bay bay với tốc độ $v_\mathrm{src} = 1{,}5 \times \qty{343}{m/s} = \qty{514.5}{m/s}$, nên nó đi hết $x$ trong thời gian $t = x/v_\mathrm{src} = \qty{4.35}{s}$. Bạn không nghe thấy gì cho tới lúc đó, dù máy bay đã bay qua trên đầu bạn từ $\qty{4.35}{s}$ trước.
:::

::: answer exr:wsp-lab-semitone
(a) $1{,}0370$, tức 0,63 nửa cung. (b) $\qty{9.82}{m/s}$. (c) Khoảng $\qty{0.96}{s}$: nhanh hơn một vòng mỗi giây, như vậy không an toàn. (d) Quãng mà tai nghe vẫn như cũ, nhưng độ dịch tính bằng hertz tăng gấp đôi và tốc độ suy ra từ các số đọc chính xác gấp đôi.
:::

::: solution exr:wsp-lab-semitone
(a) Tỉ số là $4074{,}8/3929{,}4 = 1{,}0370$. Tính theo nửa cung, nó là $12\log_2 1{,}0370 = 0{,}63$. (b) Tỉ số là $(v + u)/(v - u)$, nên $u = v(\rho - 1)/(\rho + 1)$ với $\rho = 2^{1/12} = 1{,}05946$. Vậy $u = \qty{340}{m/s} \times 0{,}05946/2{,}05946 = \qty{9.82}{m/s}$. (c) Với $\cos\theta_\mathrm{c} \approx 1$, $T = 2\pi\ell/u = 2\pi \times \qty{1.50}{m}/\qty{9.82}{m/s} = \qty{0.96}{s}$. Tính cả góc của sợi dây, một vòng mất $\qty{0.95}{s}$. Nhanh hơn một vòng mỗi giây, bạn sẽ sớm chóng mặt và sợi dây kéo với lực khoảng $\qty{16}{N}$ lên một điện thoại $\qty{0.25}{kg}$: hãy giữ các lần đo chậm hơn của bài thực hành. (d) Tỉ số $(v + u)/(v - u)$ không phụ thuộc vào $f$, nên tai nghe cùng một quãng. Cô ấy sai ở điểm đó. Nhưng hiệu $f'_\mathrm{max} - f'_\mathrm{min}$ là $\qty{291}{Hz}$ thay vì $\qty{145}{Hz}$, trong khi một số đọc vẫn có sai số khoảng $\qty{1.5}{Hz}$. Theo @eq:wsp-lab-speed, sai số của $u_\mathrm{D}$ do các số đọc khi đó chỉ còn một nửa. Cô ấy đúng ở điểm đó.
:::

::: answer exr:wsp-lab-one-phone
(b) Người quan sát chuyển động: $\qty{4073.3}{Hz}$ và $\qty{3927.9}{Hz}$. Nguồn chuyển động: $\qty{4074.7}{Hz}$ và $\qty{3929.2}{Hz}$. (c) Cả hai giá trị cao hơn $\qty{1.3}{Hz}$ khi nguồn chuyển động. Chỉ một phép đo riêng của $f$ chính xác hơn khoảng $\qty{1}{Hz}$ mới phân biệt được hai trường hợp; lần đo 2 khớp với nguồn chuyển động.
:::

::: solution exr:wsp-lab-one-phone
(a) Tại hai điểm của @fig:wsp-lab-setup (a), người quan sát chuyển động về phía loa hoặc ra xa loa với tốc độ $u$, và nguồn đứng yên. @eq:wsp-doppler với $v_\mathrm{src} = 0$ và $v_\mathrm{obs} = \pm u$ cho $f'_\mathrm{max} = f(v + u)/v$ và $f'_\mathrm{min} = f(v - u)/v$. Khi đó $f'_\mathrm{max} - f'_\mathrm{min} = 2fu/v$ và $f'_\mathrm{max} + f'_\mathrm{min} = 2f$. Tỉ số của hai đẳng thức là $u/v$, chính là công thức thứ nhất của @eq:wsp-lab-speed, và đẳng thức thứ hai cho $f = (f'_\mathrm{max} + f'_\mathrm{min})/2$. (b) Với người quan sát, $f(v + u)/v = 4000{,}6 \times 346{,}18/340 = \qty{4073.3}{Hz}$ và $f(v - u)/v = \qty{3927.9}{Hz}$. Với nguồn, $fv/(v - u) = \qty{4074.7}{Hz}$ và $fv/(v + u) = \qty{3929.2}{Hz}$. (c) Với nguồn, $fv/(v \mp u) = f(v \pm u)v/(v^2 - u^2)$. Vậy nguồn cho các giá trị của một người quan sát nghe âm $f/(1 - u^2/v^2) \approx f(1 + u^2/v^2)$, cao hơn $fu^2/v^2 = \qty{1.3}{Hz}$. Cả hai giá trị cùng tăng $\qty{1.3}{Hz}$, nên dạng số đọc giống như một người quan sát chuyển động với một âm cao hơn một chút. Chỉ $f$, đo khi hai điện thoại đứng yên, mới phân biệt được hai trường hợp. Ở lần đo 2, trung bình của $f'_\mathrm{max}$ và $f'_\mathrm{min}$ là $\qty{4002.1}{Hz}$, cao hơn số đọc khi đứng yên $\qty{1.5}{Hz}$, còn công thức thứ hai của @eq:wsp-lab-speed cho $\qty{4000.8}{Hz}$, gần với số đọc đó. Trung bình có độ bất định khoảng $\qty{0.5}{Hz}$, nên nó cách giá trị của người quan sát chuyển động ba lần độ bất định và nằm trong độ bất định quanh giá trị của nguồn chuyển động. Các số đọc nghiêng về nguồn chuyển động, nhưng không nhiều.
:::

::: answer exr:wsp-lab-inside
(a) Luôn là âm $f$, không có độ dịch. (b) Xem gợi ý. (c) $\qty{4037.3}{Hz}$.
:::

::: hint exr:wsp-lab-inside
(a) Vận tốc hướng thế nào so với đường từ điện thoại tới $O$? (b) Đặt $O$ ở gốc tọa độ, điện thoại B tại $(D, 0)$ và điện thoại tại $r(\cos\alpha, \sin\alpha)$ với vận tốc $u(-\sin\alpha, \cos\alpha)$. Chứng minh rằng phần của vận tốc hướng về điện thoại B là $-uD\sin\alpha/s$, với $s^2 = r^2 + D^2 - 2rD\cos\alpha$ là bình phương khoảng cách giữa chúng. Tìm giá trị lớn nhất của $\sin^2\alpha/s^2$ như một hàm của $c = \cos\alpha$: đạo hàm bằng không khi $rDc^2 - (r^2 + D^2)c + rD = 0$, nên $c = r/D$ hoặc $c = D/r$. Lấy nghiệm có $|c| \le 1$. (c) Dùng @eq:wsp-doppler với tốc độ $uD/r$.
:::
