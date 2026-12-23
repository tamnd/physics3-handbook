---
title: Mạch điện xoay chiều và tổng trở
source: content/E1-electricity-and-magnetism/11-inductance-ac/05-lac-ac.md
source_hash: "5614bd1d"
translator: agent
reviewed_by: ""
---

Ổ cắm trên tường cho một điện áp đổi chiều qua lại năm mươi lần mỗi giây, và một đài phát thanh phát đi một điện áp đổi chiều một triệu lần mỗi giây. Một điện áp có dạng $V(t) = V_0\cos(\omega t)$ là một [điện áp xoay chiều]{.idx}, và một mạch được nó kích thích là một mạch điện xoay chiều. $V_0$ là biên độ, giá trị lớn nhất của điện áp. Trong mục này, ta tìm dòng điện mà một điện áp như thế đẩy qua một điện trở, một cuộn dây và một tụ điện, lần lượt từng phần một rồi mắc nối tiếp. Sau đó ta tìm hiện tượng cộng hưởng của mạch RLC nối tiếp, nhờ nó mà máy thu thanh dò được đài.

Một mạch có cuộn dây hoặc tụ điện không đáp ứng theo nguồn ngay lập tức. Khi bật nguồn, dòng điện có một phần dao động với tần số của nguồn, và một phần là dao động tự do của @sec:lac-lc, tắt dần theo $e^{-\gamma t}$. Sau vài lần $1/\gamma$, chỉ còn lại phần thứ nhất. Đó là [trạng thái ổn định]{.idx sub="của mạch xoay chiều"}, và trong mục này mọi dòng điện đều là dòng điện ở trạng thái ổn định.

## Từng phần một

@fig:lac-ac-elements cho thấy điện áp và dòng điện của riêng từng phần.

::: figure fig:lac-ac-elements {fig=e1-11-ac-elements width=1}
Điện áp $V$ (nét liền) và dòng điện $I$ (nét màu) của một phần tử được kích thích bởi một nguồn xoay chiều, theo $t/T$, mỗi đại lượng chia cho biên độ của nó. (a) Một điện trở: hai đại lượng cùng pha. (b) Một cuộn dây: điện áp sớm hơn dòng điện một phần tư chu kì. (c) Một tụ điện: dòng điện sớm hơn điện áp một phần tư chu kì.
:::

Một điện trở. Định luật Ohm đúng tại mỗi thời điểm, nên dòng điện $V_0\cos(\omega t)/R$ tăng và giảm cùng nhịp với điện áp. Biên độ của nó là $I_0 = V_0/R$.

Một cuộn dây. Cho dòng điện là $I = I_0\cos(\omega t)$. Theo @eq:lac-inductor-voltage, điện áp của cuộn dây là
$$ V = L\frac{\mathrm{d}I}{\mathrm{d}t} = -\omega LI_0\sin(\omega t) = \omega LI_0\cos\left(\omega t + \frac{\pi}{2}\right) . $$
Điện áp lớn nhất ở nơi dòng điện biến thiên nhanh nhất, nên nó đạt cực đại sớm hơn dòng điện một phần tư chu kì. Biên độ của nó là $V_0 = \omega LI_0$.

Một tụ điện. Cho điện áp là $V = V_0\cos(\omega t)$. Điện tích là $CV$, nên dòng điện là
$$ I = C\frac{\mathrm{d}V}{\mathrm{d}t} = -\omega CV_0\sin(\omega t) = \omega CV_0\cos\left(\omega t + \frac{\pi}{2}\right) . $$
Lần này dòng điện đạt cực đại sớm hơn điện áp một phần tư chu kì: tụ điện phải nhận điện tích trước thì điện áp của nó mới tăng được.

Với cuộn dây và tụ điện, tỉ số các biên độ $V_0/I_0$ đóng vai trò của một điện trở. Nó được gọi là **điện kháng**:
$$ X_L = \omega L , \qquad X_C = \frac{1}{\omega C} . $$ {#eq:lac-reactance}
Điện kháng của cuộn dây gọi là cảm kháng, của tụ điện gọi là dung kháng. Đơn vị của chúng là ôm: $\omega L$ có đơn vị $\mathrm{s^{-1}\,V\,s/A} = \Omega$. Cảm kháng tăng theo tần số, vì một biến thiên nhanh cần một điện áp lớn. Dung kháng giảm theo tần số, vì một dao động nhanh đưa điện tích lên và xuống các bản trước khi điện tích kịp dồn lại nhiều. Một cuộn dây $\qty{10}{mH}$ có $X_L = \qty{3.1}{\Omega}$ ở $\qty{50}{Hz}$ và $\qty{100}{\Omega}$ ở $\qty{1.59}{kHz}$. Một tụ điện $\qty{1.0}{\mu F}$ có $X_C = \qty{3.2}{k\Omega}$ ở $\qty{50}{Hz}$ và $\qty{100}{\Omega}$ ở $\qty{1.59}{kHz}$, @fig:lac-reactance. Với dòng điện không đổi, $\omega = 0$, cuộn dây lí tưởng chỉ là một đoạn dây nối, còn tụ điện là một chỗ hở.

::: figure fig:lac-reactance {fig=e1-11-reactance width=0.8}
Cảm kháng $X_L = \omega L$ của một cuộn dây $\qty{10}{mH}$ và dung kháng $X_C = 1/(\omega C)$ của một tụ điện $\qty{1.0}{\mu F}$ theo tần số $f = \omega/2\pi$. Đường nét chấm là một điện trở $\qty{10}{\Omega}$ để so sánh. Hai điện kháng bằng nhau, $\qty{100}{\Omega}$, tại $f_0 = \qty{1.59}{kHz}$. Đường nét đứt là $|Z|$ của ba phần tử mắc nối tiếp, theo @eq:lac-z-series.
:::

## Phasor

Trong một mạch nối tiếp, bạn phải cộng ba điện áp đạt cực đại vào những thời điểm khác nhau, và cộng các hàm cosin lệch pha thì rất lâu. Có một cách ngắn hơn. Mọi tín hiệu trong mạch đều có chung tần số của nguồn, nên một tín hiệu $A\cos(\omega t + \varphi)$ chỉ cần hai con số, biên độ $A$ và pha $\varphi$. Một số phức cũng chứa hai con số. Với $e^{i\theta} = \cos\theta + i\sin\theta$ (math3:N1, Chương 16),
$$ A\cos(\omega t + \varphi) = \mathrm{Re}\left[A e^{i\varphi}\,e^{i\omega t}\right] . $$ {#eq:lac-phasor}
Số phức $Ae^{i\varphi}$ là **phasor** của tín hiệu. Vẽ nó thành một mũi tên dài $A$ hợp góc $\varphi$, và cho mũi tên quay với tốc độ góc $\omega$: hình chiếu của nó lên trục thực là tín hiệu, @fig:lac-phasors (a). Ta viết phasor của một dòng điện là $\hat{I}$ và của một điện áp là $\hat{V}$.

::: figure fig:lac-phasors {fig=e1-11-phasors width=1 interactive=phasors}
(a) Một phasor dài $A$ quay với tốc độ góc $\omega$. Hình chiếu của nó lên trục thực, $A\cos(\omega t + \varphi)$, là tín hiệu, được vẽ theo $\omega t$ ở bên phải. (b) Các phasor của một mạch RLC nối tiếp ở $\qty{2.00}{kHz}$, lấy từ @ex:lac-driven. Phasor dòng điện $\hat{I}$ nằm trên trục thực. $\hat{V}_R$ hướng theo nó, $\hat{V}_L$ sớm hơn một phần tư vòng và $\hat{V}_C$ trễ hơn một phần tư vòng. Tổng của chúng, nối đuôi nhau, là phasor $\hat{V}$ của nguồn, hợp góc $\varphi$.
:::

Hai quy tắc làm cho phasor trở nên hữu ích. Thứ nhất, các tín hiệu cùng tần số cộng với nhau như các phasor của chúng cộng với nhau, như các mũi tên nối đuôi nhau. Thứ hai, đạo hàm trở thành phép nhân: đạo hàm của $e^{i\omega t}$ là $i\omega e^{i\omega t}$, nên $\mathrm{d}/\mathrm{d}t$ nhân phasor với $i\omega$. Nhân với $i = e^{i\pi/2}$ làm một mũi tên quay sớm lên một phần tư vòng.

Áp dụng quy tắc thứ hai cho ba phần tử. Với một điện trở, $\hat{V} = R\hat{I}$. Với một cuộn dây, $\hat{V} = L\,i\omega\hat{I}$. Với một tụ điện, $\hat{I} = C\,i\omega\hat{V}$. Trong mỗi trường hợp, phasor điện áp bằng một số phức nhân với phasor dòng điện. Số đó là **tổng trở** $Z = \hat{V}/\hat{I}$:
$$ Z_R = R , \qquad Z_L = i\omega L , \qquad Z_C = \frac{1}{i\omega C} = -\frac{i}{\omega C} . $$ {#eq:lac-impedances}
Độ lớn của $Z$ là tỉ số các biên độ, $V_0/I_0$, và góc của nó là góc mà điện áp sớm pha hơn dòng điện. Thừa số $i$ của cuộn dây nói rằng điện áp của nó sớm hơn một phần tư chu kì. Thừa số $-i$ của tụ điện nói rằng điện áp của nó trễ hơn một phần tư chu kì.

Các [quy tắc Kirchhoff]{.idx key="quy tắc Kirchhoff!cho phasor"} đúng cho các phasor, vì chúng đúng tại mỗi thời điểm và các phasor cộng với nhau như các tín hiệu. Vậy các quy tắc của Chương 6 cho điện trở cũng đúng cho tổng trở. Các tổng trở mắc nối tiếp thì cộng lại. Với các tổng trở mắc song song, các nghịch đảo cộng lại.

## Mạch RLC nối tiếp được kích thích

Mắc một điện trở, một cuộn dây và một tụ điện nối tiếp với một nguồn xoay chiều, @fig:lac-driven (a).

::: figure fig:lac-driven {fig=e1-11-driven width=1}
(a) Một mạch RLC nối tiếp được kích thích bởi nguồn xoay chiều $V_0\cos(\omega t)$, vẽ thành một hình tròn có một sóng bên trong. Dòng điện $I$ như nhau trong cả ba phần tử. (b) Biên độ các điện áp của mạch trong @ex:lac-driven khi cộng hưởng, $\qty{1.59}{kHz}$. Nguồn cho $\qty{1.0}{V}$, và điện trở cũng vậy. Cuộn dây và tụ điện mỗi cái có $\qty{10}{V}$, gấp mười lần, nhưng điện áp của chúng ngược nhau tại mỗi thời điểm và triệt tiêu nhau.
:::

::: derivation der:lac-driven (Dòng điện của một mạch RLC được kích thích)
Quy tắc vòng của @eq:lac-rlc-ode có thêm điện áp của nguồn ở vế phải:
$$ L\frac{\mathrm{d}^2q}{\mathrm{d}t^2} + R\frac{\mathrm{d}q}{\mathrm{d}t} + \frac{q}{C} = V_0\cos(\omega t) . $$ {#eq:lac-driven-ode}
Tìm một nghiệm ổn định với tần số của nguồn, $q = \mathrm{Re}[\hat{q}\,e^{i\omega t}]$. Mỗi đạo hàm nhân phasor với $i\omega$, và nguồn có phasor $V_0$, nên $(-\omega^2L + i\omega R + 1/C)\hat{q} = V_0$. Dòng điện là $\hat{I} = i\omega\hat{q}$. Chia cho $i\omega$:
$$ \hat{I} = \frac{V_0}{Z} , \qquad Z = R + i\omega L + \frac{1}{i\omega C} = R + i\left(\omega L - \frac{1}{\omega C}\right) . $$ {#eq:lac-z-series}
Đây là tổng của ba tổng trở trong @eq:lac-impedances, đúng như quy tắc cho các phần tử nối tiếp. Viết $X = \omega L - 1/(\omega C)$. Độ lớn và góc của $Z$ là
$$ |Z| = \sqrt{R^2 + X^2} , \qquad \tan\varphi = \frac{X}{R} . $$ {#eq:lac-z-size}
Vậy dòng điện là $I = I_0\cos(\omega t - \varphi)$, với
$$ I_0 = \frac{V_0}{\sqrt{R^2 + \left(\omega L - 1/(\omega C)\right)^2}} . $$ {#eq:lac-i0}
:::

::: lean der:lac-driven
Lean kiểm tra phép suy ra này với $R > 0$ và $\omega \ne 0$. Nó giả thiết rằng số phức $\hat{q}$ thỏa mãn $(-\omega^2L + i\omega R + 1/C)\hat{q} = V_0$. Từ đó nó chỉ ra rằng $q = \mathrm{Re}[\hat{q}\,e^{i\omega t}]$ là nghiệm của @eq:lac-driven-ode tại mọi thời điểm, rằng $i\omega\hat{q} = V_0/Z$ với $Z$ của @eq:lac-z-series, rằng $|Z| = \sqrt{R^2 + X^2}$, và $|\hat{I}| = |V_0|/\sqrt{R^2 + X^2}$, như trong @eq:lac-i0. Lean không kiểm tra góc $\varphi$. Lean cũng kiểm tra @der:lac-z-minimum với $R > 0$, $L > 0$ và $C > 0$. Tại mọi $\omega$, nó chỉ ra $|Z| \ge R$, với dấu bằng khi và chỉ khi $X = 0$, và $|V_0|/|Z| \le |V_0|/R$. Với $\omega > 0$, nó chỉ ra rằng $X = 0$ khi và chỉ khi $\omega = 1/\sqrt{LC}$.
:::

Dòng điện trễ pha so với nguồn một góc $\varphi$. Ở trên tần số mà tại đó $X = 0$, cuộn dây chiếm ưu thế, $\varphi$ dương, và dòng điện trễ pha. Ở dưới tần số đó, tụ điện chiếm ưu thế, $\varphi$ âm, và dòng điện sớm pha. @fig:lac-z-plane biểu diễn $Z$ thành một mũi tên trong mặt phẳng phức. Khi $\omega$ tăng, đầu mũi tên đi lên dọc theo đường $\mathrm{Re}\,Z = R$.

::: figure fig:lac-z-plane {fig=e1-11-z-plane width=0.6}
Tổng trở $Z$ của mạch trong @ex:lac-driven trên mặt phẳng phức, ở $\qty{1.00}{kHz}$, ở $f_0 = \qty{1.59}{kHz}$ và ở $\qty{2.00}{kHz}$, vẽ đúng tỉ lệ. Mọi đầu mũi tên nằm trên đường thẳng đứng $\mathrm{Re}\,Z = R$. Góc $\varphi$ của mỗi mũi tên là độ trễ pha của dòng điện. Tại $f_0$, mũi tên chính là $R$.
:::

## Cộng hưởng

Biên độ của dòng điện, @eq:lac-i0, lớn nhất khi $X = 0$, tức là khi $\omega L = 1/(\omega C)$. Điều này xảy ra tại
$$ \omega_0 = \frac{1}{\sqrt{LC}} , $$
tần số của mạch LC tự do trong @eq:lac-lc-omega.

::: derivation der:lac-z-minimum (Tổng trở nhỏ nhất)
Giữ $R > 0$, $L > 0$ và $C > 0$ cố định, và cho $\omega > 0$ thay đổi. Chỉ có $X = \omega L - 1/(\omega C)$ phụ thuộc vào $\omega$, và $X^2 \ge 0$, nên
$$ |Z| = \sqrt{R^2 + X^2} \ge \sqrt{R^2} = R , $$
với dấu bằng đúng khi $X = 0$. Vậy @eq:lac-i0 cho $I_0 = V_0/|Z| \le V_0/R$, cũng với dấu bằng đúng khi $X = 0$. Nhân $\omega L = 1/(\omega C)$ với $\omega/L$. Khi đó $\omega^2 = 1/(LC)$, và nghiệm dương duy nhất của nó là $\omega_0 = 1/\sqrt{LC}$.
:::

Hãy đẩy một em bé ngồi xích đu đúng nhịp của xích đu: những cú đẩy nhẹ dần dần tạo ra dao động lớn. Đáp ứng lớn của một hệ được kích thích ở chính tần số của nó gọi là cộng hưởng, và trong một mạch điện, đó là **cộng hưởng điện**. Khi cộng hưởng, điện áp của cuộn dây và của tụ điện triệt tiêu nhau, $Z = R$, dòng điện bằng $V_0/R$, và nó cùng pha với nguồn. Khi đó điện áp của tụ điện có biên độ
$$ V_{C} = \frac{I_0}{\omega_0C} = \frac{V_0}{R}\,\omega_0L = QV_0 , $$ {#eq:lac-vc-res}
với $Q = \omega_0L/R$ từ @eq:lac-q. Một mạch có $Q = 100$ có điện áp trên tụ điện gấp một trăm lần điện áp của nguồn.

::: derivation der:lac-width (Độ rộng của cộng hưởng)
Viết $x = \omega/\omega_0$. Với $L = 1/(\omega_0^2C)$, ta có $\omega L - 1/(\omega C) = \omega_0L(x - 1/x)$, và $\omega_0L = QR$. Vậy @eq:lac-i0 trở thành
$$ \frac{I_0}{V_0/R} = \frac{1}{\sqrt{1 + Q^2\left(x - 1/x\right)^2}} . $$ {#eq:lac-resonance}
Công suất mà điện trở nhận tỉ lệ với $I_0^2$ (@sec:lac-power). Nó giảm còn một nửa giá trị cực đại ở nơi $Q(x - 1/x) = \pm1$, tức là ở nơi $X = \pm R$. Khi đó $\omega^2 \mp (R/L)\omega - \omega_0^2 = 0$, và với $\gamma = R/(2L)$, hai nghiệm dương là
$$ \omega_\pm = \sqrt{\omega_0^2 + \gamma^2} \pm \gamma . $$ {#eq:lac-half-power}
Đó là các [điểm nửa công suất]{.idx}. Khoảng cách giữa chúng là [độ rộng dải]{.idx},
$$ \Delta\omega = \omega_+ - \omega_- = \frac{R}{L} = \frac{\omega_0}{Q} . $$ {#eq:lac-bandwidth}
Tại mỗi điểm nửa công suất, $X = \pm R$, nên $\tan\varphi = \pm1$ và dòng điện lệch pha $45^\circ$ so với nguồn.
:::

@fig:lac-resonance cho thấy [đường cộng hưởng]{.idx} và pha với ba giá trị của $Q$. Một $Q$ lớn cho một đỉnh hẹp và cao, và một pha nhảy từ $-90^\circ$ lên $+90^\circ$ trong một khoảng tần số nhỏ. Một $Q$ nhỏ cho một bướu rộng. Hệ số phẩm chất của @sec:lac-lc có hai mặt: số dao động tự do trước khi dao động tắt hẳn, và độ nhọn của đỉnh khi mạch được kích thích.

::: figure fig:lac-resonance {fig=e1-11-resonance width=1 interactive=resonance}
Một mạch RLC nối tiếp với $L = \qty{10}{mH}$ và $C = \qty{1.0}{\mu F}$, được kích thích ở tần số góc $\omega$. Ba đường ứng với $R = \qty{50}{\Omega}$ ($Q = 2$, nét đứt), $\qty{10}{\Omega}$ ($Q = 10$, nét màu) và $\qty{2.0}{\Omega}$ ($Q = 50$, nét liền), trên thang logarit của $\omega/\omega_0$. (a) Biên độ của dòng điện chia cho giá trị cực đại $V_0/R$, @eq:lac-resonance. Vạch ngang đánh dấu độ rộng dải $R/L$ của mạch có $Q = 10$, ở nơi đường cong cắt $1/\sqrt{2}$. (b) Độ trễ pha $\varphi$ của dòng điện. Các chấm lấy từ @sim:lac-rlc. Mô phỏng này giải @eq:lac-driven-ode từ trạng thái nghỉ và đọc dòng điện sau khi dao động đã ổn định.
:::

::: example ex:lac-driven (Một mạch được kích thích tại và ngoài cộng hưởng)
Một nguồn có biên độ $V_0 = \qty{1.0}{V}$ kích thích một điện trở $R = \qty{10}{\Omega}$, một cuộn dây $L = \qty{10}{mH}$ và một tụ điện $C = \qty{1.0}{\mu F}$ mắc nối tiếp. Tìm tần số cộng hưởng, dòng điện và điện áp của mỗi phần tử khi cộng hưởng, và độ rộng dải. Sau đó tìm dòng điện và các điện áp ở $\qty{2.00}{kHz}$.

Ước lượng trước: đây là các phần tử của @ex:lac-ringing với điện trở gấp năm lần, nên $\omega_0 = \qty{1.00e4}{rad/s}$ và $Q = 50/5 = 10$.

Khi cộng hưởng, @eq:lac-lc-omega, @eq:lac-vc-res và @eq:lac-bandwidth cho
$$ f_0 = \frac{1}{2\pi\sqrt{LC}} = \qty{1.59}{kHz} , $$
$$ I_0 = \frac{V_0}{R} = \qty{0.10}{A} , $$
$$ V_L = V_C = \omega_0LI_0 = \qty{10}{V} , $$
$$ \Delta\omega = \frac{R}{L} = \qty{1000}{rad/s} . $$
Độ rộng dải là $\Delta f = \Delta\omega/2\pi = \qty{159}{Hz}$, và theo @eq:lac-half-power, các điểm nửa công suất ở $\qty{1514}{Hz}$ và $\qty{1673}{Hz}$. Điện trở nhận toàn bộ điện áp của nguồn, $\qty{1.0}{V}$, @fig:lac-driven (b).

Ở $f = \qty{2.00}{kHz}$, $\omega = \qty{1.257e4}{rad/s}$, và @eq:lac-reactance cho
$$ X_L = \omega L = \qty{125.7}{\Omega} , $$
$$ X_C = \frac{1}{\omega C} = \qty{79.6}{\Omega} . $$
Vậy $X = \qty{46.1}{\Omega}$, và @eq:lac-z-size cho
$$ |Z| = \sqrt{R^2 + X^2} = \qty{47.2}{\Omega} , $$
$$ \varphi = \arctan\frac{X}{R} = 77.8^\circ , $$
$$ I_0 = \frac{V_0}{|Z|} = \frac{\qty{1.0}{V}}{\qty{47.2}{\Omega}} = \qty{21.2}{mA} . $$
Biên độ các điện áp là $V_R = I_0R = \qty{0.212}{V}$, $V_L = I_0X_L = \qty{2.66}{V}$ và $V_C = I_0X_C = \qty{1.69}{V}$. Cộng lại được $\qty{4.56}{V}$, lớn hơn nhiều so với $\qty{1.0}{V}$ của nguồn. Các điện áp không cùng pha, nên chỉ các phasor của chúng mới cộng được, @fig:lac-phasors (b). Ta có $\sqrt{0{,}212^2 + (2{,}66 - 1{,}69)^2} = 0{,}99$, tức là $\qty{1.0}{V}$ trong phạm vi độ chính xác của số liệu. Lệch $\qty{0.41}{kHz}$ lên trên $f_0$ đã làm dòng điện giảm còn một phần năm.
:::

Một máy thu thanh dùng chính đường cong này. [Mạch chọn sóng]{.idx key="mạch chọn sóng"} trong @fig:lac-opening (b) có $Q = 100$ ở $\qty{999}{kHz}$, nên độ rộng dải của nó là $\Delta f = f_0/Q = \qty{9.99}{kHz}$. Theo @eq:lac-resonance, các đài cách $\qty{9}{kHz}$, ở $\qty{990}{kHz}$ và $\qty{1008}{kHz}$, nhận được 0,484 và 0,487 lần dòng điện của đài đang được dò. Một $Q$ lớn hơn sẽ làm chúng yếu đi nữa, nhưng cũng làm yếu hai mép của dải mang âm thanh của đài cần nghe.

::: simulation sim:lac-rlc (Mạch RLC được kích thích, từng bước một) {sim=rlc}
Chương trình `sims/E1/rlc` giải @eq:lac-driven-ode bằng phương pháp Runge-Kutta bậc bốn, với ít nhất 200 bước trong mỗi chu kì. Với mỗi tần số, mạch bắt đầu từ trạng thái nghỉ và chạy trong 25 lần thời gian tắt dần $2L/R$, nên phần chuyển tiếp giảm đi $e^{25}$ lần. Sau đó chương trình đọc biên độ và độ trễ pha của dòng điện trong hai chu kì nữa. Chúng cho các chấm của @fig:lac-resonance, khớp với $V_0/|Z|$ tới $3\times10^{-7}$ và với công thức của độ trễ pha tới $8\times10^{-7}$ rad. Chương trình tìm các điểm nửa công suất của mạch trong @ex:lac-driven bằng phương pháp chia đôi, tại $\qty{9512.49}{rad/s}$ và $\qty{10512.49}{rad/s}$. Chúng cách nhau $\qty{1000.00}{rad/s}$, đúng bằng $R/L$. Với $R = 0$, mạch phải giữ nguyên năng lượng, và trong 1000 chu kì các bước tính làm mất $2{,}7\times10^{-6}$ năng lượng đó. Thay đổi $R$, $L$ và $C$ bằng các cờ `-r`, `-l` và `-c`, và số bước trong mỗi chu kì bằng `-steps`.
:::

::: check chk:lac-ac
1. Một cuộn dây có cảm kháng $\qty{40}{\Omega}$ ở $\qty{500}{Hz}$. Cảm kháng của nó ở $\qty{2.0}{kHz}$ là bao nhiêu? Dung kháng của một tụ điện ở $\qty{2.0}{kHz}$ là bao nhiêu nếu nó bằng $\qty{40}{\Omega}$ ở $\qty{500}{Hz}$?
2. Trong một mạch RLC nối tiếp được kích thích dưới tần số cộng hưởng của nó, dòng điện sớm pha hay trễ pha so với nguồn?
3. Tăng gấp đôi điện trở của một mạch RLC nối tiếp làm thay đổi tần số cộng hưởng, độ rộng dải và dòng điện cực đại của nó. Đại lượng nào trong ba đại lượng đó giữ nguyên, và hai đại lượng kia thay đổi ra sao?
:::
