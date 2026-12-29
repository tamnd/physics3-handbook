---
title: Lời giải
source: content/E3-optics/12-gratings/solutions.md
source_hash: "46b470b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grt-ready
1. Bằng không. Bốn phasor tạo thành một hình vuông khép kín, nên đầu của phasor cuối trùng với đuôi của phasor đầu.
2. $\sin\theta = \lambda/a = 589/2000 = 0{,}2945$, nên $\theta = 17{,}13^\circ$.
3. Khi chỗ cao nhất của đỉnh này rơi vào điểm không đầu tiên cạnh đỉnh kia, hoặc xa hơn.
4. Điểm không đầu tiên cách bậc một khoảng $1/(Nd)$, với bậc nằm tại $f_x = m/d$.
5. Hai vạch cho cùng những đỉnh. Etalon không phân biệt được chúng.
:::

::: answer chk:grt-equation
1. Ở đây $d = \qty{1000}{nm}$, nên $\sin\theta_m = 0{,}45m$. Các bậc ra ở $0^\circ$, $\pm 26{,}74^\circ$ và $\pm 64{,}16^\circ$. Bậc ba cần $\sin\theta = 1{,}35$, nên không tồn tại.
2. Năm điểm không và bốn cực đại phụ, vì $N - 1 = 5$ và $N - 2 = 4$.
3. Bậc 0 có $\sin\theta_0 = \sin\theta_\mathrm{i}$. Cách tử truyền qua cho bậc này đi tiếp ở $20^\circ$, theo hướng của chùm tới. Cách tử phản xạ gửi nó theo hướng phản xạ gương, ở $20^\circ$ phía bên kia pháp tuyến.
4. Theo @eq:grt-order-share, phần ánh sáng bằng không ở chỗ $m/3$ là một số nguyên. Nên các bậc $\pm 3$, $\pm 6$ và cứ thế bị khuyết.
:::

::: answer chk:grt-resolving
1. Ở đây $d = \qty{833.3}{nm}$, $\sin\theta_1 = 0{,}600$ và $\cos\theta_1 = 0{,}800$. Theo @eq:grt-dispersion, $\mathrm{d}\theta/\mathrm{d}\lambda = 1/(833{,}3 \times 0{,}800)$ rad/nm $= \qty{1.50e-3}{rad/nm}$, tức là $0{,}0859^\circ$ trên nanômét.
2. Chùm tia chiếu sáng $N = 5{,}0 \times 300 = 1500$ vạch. Theo @eq:grt-resolving, $\mathcal{R} = 1500$ ở bậc một và 4500 ở bậc ba.
3. Theo @eq:grt-fsr, $\Delta\lambda_\mathrm{FSR} = \qty{600}{nm}/2 = \qty{300}{nm}$.
4. Tích $2d\sin\theta_\mathrm{B} = \qty{1000}{nm}$ do các mặt rãnh quyết định. Theo @eq:grt-blaze, ở bậc hai $\lambda_\mathrm{B} = \qty{1000}{nm}/2 = \qty{500}{nm}$.
:::

::: answer chk:grt-cd-dvd
1. Ở đây $\lambda/d = 532/1600 = 0{,}3325$. Các bậc ra ở $0^\circ$, $\pm 19{,}42^\circ$, $\pm 41{,}68^\circ$ và $\pm 85{,}95^\circ$. Bậc ba đi gần sát mặt đĩa và khó thấy.
2. Tại mặt phẳng của lớp nhựa, định luật Snell giữ nguyên $n\sin\theta$. Nên góc trong không khí đúng bằng góc mà phương trình cách tử cho trong không khí, dù lớp nhựa thế nào.
3. Ở đây $\tan\theta_1 = \tan 61{,}30^\circ = 1{,}827$, nên $X = \qty{80}{mm} \times 1{,}827 = \qty{146}{mm}$. Hai chấm cách nhau \qty{292}{mm}, vẫn nằm trên bìa nhưng sát hai đầu bìa.
4. $\sin\theta = 530/740 = 0{,}716$, nên $\theta = 45{,}74^\circ$.
:::

::: answer chk:grt-spectrometer
1. Theo @eq:grt-slit-width với $\cos\theta_\mathrm{i} = 1$, $m = 1$ và $f_\mathrm{c} = \qty{200}{mm}$, độ rộng là $\qty{740}{nm} \times 0{,}2/200 = \qty{0.74}{nm}$.
2. Một thay đổi của góc tới biến thành một thay đổi của góc ra. Độ tán sắc lại quy độ thay đổi ấy về nanômét. Thừa số $\cos\theta_m$ triệt tiêu giữa hai bước, nên độ rộng tính bằng nanômét không phụ thuộc vào $\theta_m$. Các điểm ảnh đi theo góc ra, và góc ra thì phụ thuộc vào nó.
3. Đồng tử có $D = \qty{4.0}{mm}/2{,}2 = \qty{1.82}{mm}$. Nó thấy một dải $W = D/\cos 52{,}8^\circ = \qty{3.01}{mm}$ của đĩa DVD, chứa $\qty{3.01}{mm}/\qty{740}{nm} = 4060$ vạch.
4. @eq:grt-calibration có hai hệ số chưa biết, $d\sin\theta_\mathrm{c}$ và $d\cos\theta_\mathrm{c}$, nên cần ít nhất hai phương trình. Năm vạch cho số phương trình nhiều hơn số ẩn là ba. Chúng lấy trung bình sai số của các số đọc, và phần dư của chúng cho thấy mô hình đúng tới đâu.
:::

::: answer chk:grt-lines
1. Mỗi vạch trên ảnh là ảnh của khe, bị đồng tử làm nhòe và bị các điểm ảnh cắt thành từng ô. Gộp lại, các độ rộng này vào khoảng \qty{0.24}{nm}, lớn hơn rất nhiều so với độ rộng thật của vạch. Nên ảnh cho thấy máy quang phổ, không phải vạch.
2. Hai vạch cách nhau $588{,}995 - 587{,}562 = \qty{1.43}{nm}$. Các vạch rộng \qty{1}{nm} cho thấy chúng là hai khi cả hai cùng có mặt, với một chỗ lõm xuống khoảng một nửa ở giữa. Một vạch đơn lẻ, đọc chính xác tới khoảng \qty{0.4}{nm} như ở A1, vẫn gần một trong hai giá trị hơn. Các vạch rộng \qty{0.25}{nm} tách chúng ra sáu lần độ rộng.
3. Áp suất làm hai vạch D rộng ra nhiều nanômét, nên chúng nhập thành một dải. Natri lạnh hơn ở gần thành đèn hấp thụ phần giữa của dải đó.
4. Diện tích của chỗ lõm, tức độ rộng tương đương của nó. Máy quang phổ làm trơn chỗ lõm bằng một dạng có diện tích bằng 1. Phép làm trơn trải phần ánh sáng bị thiếu ra nhưng giữ nguyên tổng của nó.
:::

::: answer chk:grt-dvd-lab
1. Với ánh sáng tới vuông góc, bậc một của đĩa DVD ra trong khoảng từ $32{,}7^\circ$ tới $71{,}1^\circ$. Nên điện thoại phải xoay đi để bắt nó. Bậc ra dưới góc lớn cho độ tán sắc lớn, $1/(d\cos\theta)$, và hai vạch D cách nhau 4 điểm ảnh. A1 thì nghiêng ánh sáng tới $45^\circ$, để bậc ra gần pháp tuyến, nơi độ tán sắc nhỏ hơn.
2. Ở đây $\tan\psi = (1564{,}9 - 2016)/3014$, nên $\psi = -8{,}512^\circ$. Khi đó $\lambda = 562{,}60\cos\psi + 474{,}77\sin\psi = \qty{486.13}{nm}$. Đó là H$\beta$, vạch F của Fraunhofer, ở \qty{486.135}{nm} [@kramida2026].
3. Không. Theo @eq:grt-slit-width, các vạch rộng thành $\qty{740}{nm} \times 0{,}3/333 = \qty{0.67}{nm}$, lớn hơn khoảng cách \qty{0.597}{nm} giữa chúng. Hai ảnh chồng lên nhau và nhập thành một vạch.
:::

## Phương trình cách tử

::: answer exr:grt-wall
(a) $d = \qty{2.00}{\micro m}$, 500 vạch trên milimét. (b) Các chấm bậc hai cũng cho $d = \qty{2.00}{\micro m}$. (c) Ở $\pm\qty{1.99}{m}$, nằm ngoài tường nếu tường hẹp hơn. Không có bậc bốn.
:::

::: solution exr:grt-wall
(a) Chấm bậc một cho $\tan\theta_1 = 414/1500 = 0{,}276$, nên $\theta_1 = 15{,}43^\circ$ và $\sin\theta_1 = 0{,}2660$. Theo @eq:grt-equation với $\theta_\mathrm{i} = 0$, $d = \lambda/\sin\theta_1 = \qty{532}{nm}/0{,}2660 = \qty{2000}{nm}$. Tức là 500 vạch trên milimét.

(b) Chấm bậc hai cho $\tan\theta_2 = 943/1500 = 0{,}629$, nên $\theta_2 = 32{,}16^\circ$ và $\sin\theta_2 = 0{,}532$. Khi đó $d = 2\lambda/\sin\theta_2 = \qty{2000}{nm}$, trùng với kết quả trên trong phạm vi sai số đọc vị trí các chấm.

(c) Bậc ba có $\sin\theta_3 = 3 \times 532/2000 = 0{,}798$, nên $\theta_3 = 52{,}94^\circ$. Các chấm của nó rơi cách chùm tia đi thẳng $1{,}50\,\mathrm{m} \times \tan 52{,}94^\circ = \qty{1.99}{m}$. Bậc bốn cần $\sin\theta_4 = 1{,}064$, nên không tồn tại.
:::

::: answer exr:grt-oblique
(a) Bậc 0 ở $40^\circ$, bậc $-1$ ở $0{,}25^\circ$ và bậc $-2$ ở $-39{,}35^\circ$. (b) $39{,}67^\circ$. (c) $18{,}61^\circ$.
:::

::: solution exr:grt-oblique
(a) Ở đây $d = \qty{833.3}{nm}$ và $\lambda/d = 0{,}6384$. Theo @eq:grt-equation, $\sin\theta_m = \sin 40^\circ + 0{,}6384m = 0{,}6428 + 0{,}6384m$. Bậc 0 có $\sin\theta_0 = 0{,}6428$ và ra ở $40^\circ$. Bậc $-1$ có $\sin\theta_{-1} = 0{,}0044$ và ra ở $0{,}25^\circ$. Bậc $-2$ có $\sin\theta_{-2} = -0{,}634$ và ra ở $-39{,}35^\circ$. Bậc 1 cần $\sin\theta = 1{,}281$ và bậc $-3$ cần $-1{,}272$, nên cả hai đều không tồn tại.

(b) Bậc $-1$ ra dọc theo pháp tuyến khi $\sin\theta_{-1} = 0$. Khi đó $\sin\theta_\mathrm{i} = \lambda/d = 0{,}6384$, nên $\theta_\mathrm{i} = 39{,}67^\circ$.

(c) Theo @eq:grt-littrow với $|m| = 1$, $\sin\theta_\mathrm{L} = \lambda/(2d) = 0{,}3192$, nên $\theta_\mathrm{L} = 18{,}61^\circ$. Để kiểm tra, $\sin\theta_{-1} = 0{,}3192 - 0{,}6384 = -0{,}3192$. Vậy bậc $-1$ ra ở $-18{,}61^\circ$, tức là quay thẳng ngược lại.
:::

::: answer exr:grt-missing
(a) Các bậc $\pm 3$, $\pm 6$ và cứ thế. (b) 0,684 và 0,171. (c) Năm điểm không và bốn cực đại phụ. (d) Năm bậc: 0, $\pm 1$ và $\pm 2$.
:::

::: solution exr:grt-missing
(a) Theo @eq:grt-order-share với $a/d = 1/3$, phần ánh sáng là $[\sin(\pi m/3)/(\pi m/3)]^2$. Phần này bằng không ở chỗ $m/3$ là một số nguyên khác 0. Nên các bậc $\pm 3$, $\pm 6$ và cứ thế bị khuyết.

(b) Với $m = 1$, phần ánh sáng là $(0{,}8660/1{,}0472)^2 = 0{,}684$. Với $m = 2$, phần đó là $(0{,}8660/2{,}0944)^2 = 0{,}171$.

(c) Sáu khe cho $N - 1 = 5$ điểm không và $N - 2 = 4$ cực đại phụ giữa hai cực đại chính.

(d) Ở đây $\lambda/d = 532/1500 = 0{,}355$. Bậc 2 có $\sin\theta = 0{,}709$ và tồn tại. Bậc 3 cần $\sin\theta = 1{,}064$, và dù sao nó cũng bị khuyết. Nên năm bậc ra khỏi cách tử: 0, $\pm 1$ và $\pm 2$.
:::

::: answer exr:grt-peak-shape
(b) $\psi = 5{,}57/N$ giữa hai điểm nửa chiều cao, và $0{,}886\lambda/(Nd)$ theo $\sin\theta$. (c) Độ rộng toàn phần ở nửa chiều cao bằng 0,886 lần nửa độ rộng tính tới điểm không đầu tiên.
:::

::: solution exr:grt-peak-shape
(a) Với $\phi = 2\pi m + \psi$, tử số là $\sin(N\pi m + N\psi/2) = \pm\sin(N\psi/2)$. Mẫu số là $N\sin(\pi m + \psi/2) = \pm N\sin(\psi/2)$. Với $\psi$ nhỏ, $\sin(\psi/2) \approx \psi/2$. Nên thừa số trở thành $[\sin(N\psi/2)/(N\psi/2)]^2$. Đây là ảnh nhiễu xạ của một khe, với $N\psi/2$ ở vị trí của $\beta$.

(b) Thừa số giảm còn một nửa tại $N\psi/2 = \pm 1{,}392$, tức là tại $\psi = \pm 2{,}783/N$. Độ rộng toàn phần theo $\psi$ là $5{,}57/N$. Theo @eq:grt-phase-step, $\psi = 2\pi d\,\delta(\sin\theta)/\lambda$. Nên độ rộng toàn phần theo $\sin\theta$ là $5{,}57\lambda/(2\pi Nd) = 0{,}886\lambda/(Nd)$.

(c) Điểm không đầu tiên nằm tại $N\psi/2 = \pi$, tức là cách đỉnh $\lambda/(Nd)$ theo $\sin\theta$. Độ rộng toàn phần ở nửa chiều cao bằng 0,886 lần khoảng này. Vậy hai cách đo độ rộng chênh nhau khoảng một phần mười. Cách nào cũng cho năng suất phân giải của @eq:grt-resolving với độ chính xác đó.
:::

::: hint exr:grt-peak-shape
Ở câu (a), dùng $\sin(x + \pi k) = \pm\sin x$ với số nguyên $k$, cho cả tử số và mẫu số.
:::

## Độ tán sắc và năng suất phân giải

::: answer exr:grt-dispersion-camera
(a) \qty{1.50e-3}{rad/nm}, tức là $0{,}0859^\circ$ trên nanômét. (b) \qty{75}{\micro m} trên mỗi nanômét. (c) \qty{0.067}{nm}.
:::

::: solution exr:grt-dispersion-camera
(a) Ở đây $d = \qty{833.3}{nm}$, $\sin\theta_1 = 500/833{,}3 = 0{,}600$ và $\cos\theta_1 = 0{,}800$. Theo @eq:grt-dispersion, $\mathrm{d}\theta/\mathrm{d}\lambda = 1/(833{,}3 \times 0{,}800)$ rad/nm $= \qty{1.50e-3}{rad/nm}$. Tức là $0{,}0859^\circ$ trên nanômét.

(b) Với các thay đổi nhỏ, thấu kính tiêu cự $f$ đặt hướng $\theta$ ở khoảng cách $f\theta$ tính từ trục. Nên mỗi nanômét chiếm $\qty{50}{mm} \times 1{,}50 \times 10^{-3} = \qty{0.075}{mm}$, tức là \qty{75}{\micro m}.

(c) Một điểm ảnh chiếm $\qty{5.0}{\micro m}/(\qty{75}{\micro m/nm}) = \qty{0.067}{nm}$.
:::

::: answer exr:grt-deuterium
(a) Khoảng 3670. (b) Chỉ có bậc một, và phải chiếu sáng \qty{3.1}{mm}. (c) Có bậc ba, và phải chiếu sáng \qty{4.1}{mm}.
:::

::: solution exr:grt-deuterium
(a) Theo @eq:grt-resolving, $\mathcal{R} = \lambda/\delta\lambda = 656{,}28/0{,}179 = 3666$.

(b) Ở đây $d = \qty{833.3}{nm}$ và $\lambda/d = 0{,}7875$. Bậc một có $\sin\theta_1 = 0{,}7875$ và tồn tại. Bậc hai cần $\sin\theta_2 = 1{,}575$. Ở bậc một phải chiếu sáng $N \ge 3666$ vạch, tức là $3666 \times \qty{833.3}{nm} = \qty{3.05}{mm}$.

(c) Ở đây $d = \qty{3333}{nm}$, và bậc ba có $\sin\theta_3 = 3 \times 656{,}28/3333 = 0{,}591$, nên tồn tại. Ở bậc này cần $N \ge 3666/3 = 1222$ vạch, tức là $1222 \times \qty{3.333}{\micro m} = \qty{4.07}{mm}$. Cách tử thưa vạch cần ít vạch hơn nhưng cần chùm tia rộng hơn. Với ánh sáng tới vuông góc, $W = Nd = \mathcal{R}\lambda/\sin\theta_m$. Nên bậc nào ra ở góc lớn hơn thì cần chùm tia hẹp hơn.
:::

::: answer exr:grt-echelle
(a) Bậc 38, với $\lambda_\mathrm{B} = \qty{595.7}{nm}$. (b) \qty{15.7}{nm}. (c) $\mathcal{R} = 150\,100$, và bước nhỏ nhất khoảng \qty{0.004}{nm}.
:::

::: solution exr:grt-echelle
(a) Ở đây $d = \qty{1}{mm}/79 = \qty{12.66}{\micro m}$. Theo @eq:grt-blaze, $m\lambda_\mathrm{B} = 2d\sin\theta_\mathrm{B} = 2 \times \qty{12658}{nm} \times 0{,}8942 = \qty{22638}{nm}$. Khi đó $m = 22\,638/589 = 38{,}4$, nên bậc gần nhất là 38. Bước sóng blaze của bậc này là $22\,638/38 = \qty{595.7}{nm}$.

(b) Theo @eq:grt-fsr, $\Delta\lambda_\mathrm{FSR} = \qty{595.7}{nm}/38 = \qty{15.7}{nm}$.

(c) Ánh sáng chiếu lên $N = 50 \times 79 = 3950$ vạch. Theo @eq:grt-resolving, $\mathcal{R} = 38 \times 3950 = 150\,100$. Gần \qty{589}{nm}, bước nhỏ nhất là $589/150\,100 = \qty{0.0039}{nm}$.

(d) Khoảng phổ tự do chỉ là \qty{15.7}{nm}. Nên các bậc 37, 38, 39 và các bậc lân cận đều gửi ánh sáng vào cùng những hướng. Cách tử thứ hai hoặc lăng kính trải ánh sáng theo phương vuông góc với cách tử thứ nhất. Nó dời mỗi bậc sang ngang một lượng khác nhau, và các bậc xếp chồng lên nhau theo hàng trên cảm biến.
:::

::: answer exr:grt-etalon-grating
(b) $\mathcal{R} \ge 16\,970$, xấp xỉ bậc của etalon, $16\,978$. (c) \qty{14.1}{mm}.
:::

::: solution exr:grt-etalon-grating
(a) Etalon cho cùng những đỉnh với hai vạch cách nhau một khoảng phổ tự do. Nên một vạch có thể thuộc về bất kì bậc nào của etalon. Cách tử phải tách được các vạch cách nhau \qty{0.0347}{nm} thì mới cho biết bậc nào là bậc cần tìm.

(b) Theo @eq:grt-resolving, $\mathcal{R} \ge 589/0{,}0347 = 16\,970$. Khoảng phổ tự do của etalon là $\lambda/m$, với $m = 16\,978$ là bậc của nó, giống như với cách tử ở @eq:grt-fsr. Vậy cách tử phải có năng suất phân giải ít nhất bằng bậc của etalon.

(c) Ở bậc một cần $N \ge 16\,978$ vạch, tức là $16\,978 \times \qty{833.3}{nm} = \qty{14.1}{mm}$.
:::

::: hint exr:grt-etalon-grating
Ở câu (b), dùng @eq:fpi-fsr để viết khoảng phổ tự do của etalon thành $\lambda$ chia cho bậc của nó.
:::

::: answer exr:grt-blaze-range
(c) $\lambda = 0{,}693\lambda_\mathrm{B}$ và $\lambda = 1{,}795\lambda_\mathrm{B}$.
:::

::: solution exr:grt-blaze-range
(a) Trường lặp lại với chu kì $d$, nên nó là tổng của các bậc $e^{i2\pi mx/d}$. Biên độ của bậc $m$ là trung bình trên một chu kì của trường nhân với $e^{-i2\pi mx/d}$:
$$ c_m = \frac{1}{d}\int_0^d e^{i2\pi(\alpha - m)x/d}\,\mathrm{d}x = e^{i\pi(\alpha - m)}\,\frac{\sin(\pi(\alpha - m))}{\pi(\alpha - m)} . $$
Phần ánh sáng là $\eta_m = |c_m|^2$, đúng là công thức đã cho. Tổng các phần ánh sáng của mọi bậc bằng 1.

(b) Tại $\lambda = \lambda_\mathrm{B}$, $\alpha = 1$. Khi đó $\eta_1 = 1$, vì $\sin u/u$ tiến tới 1 khi $u$ tiến tới 0. Với mọi bậc khác, $\pi(m - 1)$ là một bội khác không của $\pi$, nên $\eta_m = 0$.

(c) Phần ánh sáng $\eta_1 = 1/2$ khi $\sin u/u = 1/\sqrt{2}$, với $u = \pi(1 - \alpha)$. Điều đó xảy ra tại $u = \pm 1{,}392$, nên $1 - \alpha = \pm 0{,}443$ và $\alpha = 0{,}557$ hoặc $1{,}443$. Vì $\lambda = \lambda_\mathrm{B}/\alpha$, hai bước sóng là $1{,}795\lambda_\mathrm{B}$ và $0{,}693\lambda_\mathrm{B}$.
:::

::: hint exr:grt-blaze-range
Ở câu (a), tìm biên độ của mỗi bậc bằng trung bình trên một chu kì của trường nhân với $e^{-i2\pi mx/d}$. Ở câu (c), dùng giá trị $u = 1{,}392$ từ @exr:grt-peak-shape.
:::

## Rãnh ghi là cách tử

::: answer exr:grt-cd-spots
(a) \qty{66.7}{mm} và \qty{209}{mm}. (b) Có. (c) Chỉ còn các chấm bậc một, cách nhau \qty{133}{mm}.
:::

::: solution exr:grt-cd-spots
(a) Ở đây $\lambda/d = 650/1600 = 0{,}406$. Bậc một có $\theta_1 = 23{,}97^\circ$ và $\tan\theta_1 = 0{,}4446$. Nên $X = \qty{75}{mm} \times 0{,}4446 = \qty{33.3}{mm}$, và hai chấm bậc một cách nhau \qty{66.7}{mm}. Bậc hai có $\sin\theta_2 = 0{,}8125$, $\theta_2 = 54{,}34^\circ$ và $\tan\theta_2 = 1{,}394$. Nên $X = \qty{104.5}{mm}$, và hai chấm bậc hai cách nhau \qty{209}{mm}.

(b) Lỗ ở giữa bìa, nên mỗi chấm phải cách lỗ không quá \qty{148.5}{mm}. Cả bốn chấm đều nằm vừa.

(c) Ở \qty{150}{mm}, mọi khoảng cách tăng gấp đôi. Hai chấm bậc một cách nhau \qty{133}{mm} và vẫn nằm vừa. Hai chấm bậc hai sẽ cách nhau \qty{418}{mm}, vượt ra ngoài hai đầu bìa.
:::

::: answer exr:grt-bluray
(b) $\theta_\mathrm{i} \ge 15{,}4^\circ$. (c) \qty{640}{nm}.
:::

::: solution exr:grt-bluray
(a) Với ánh sáng tới vuông góc, $\sin\theta_{\pm 1} = \pm\lambda/d = \pm 405/320 = \pm 1{,}266$. Không góc nào có sin lớn hơn 1, nên không có bậc một nào đi ra.

(b) Theo @eq:grt-equation, $\sin\theta_{-1} = \sin\theta_\mathrm{i} - 1{,}266$. Giá trị này phải ít nhất bằng $-1$, nên $\sin\theta_\mathrm{i} \ge 0{,}266$ và $\theta_\mathrm{i} \ge 15{,}4^\circ$.

(c) Cả hai sin đều nằm giữa $-1$ và 1, nên $|\sin\theta_m - \sin\theta_\mathrm{i}| \le 2$. Bậc một cần $\lambda/d \le 2$, từ đó $\lambda \le 2 \times \qty{320}{nm} = \qty{640}{nm}$.

(d) Bậc một chỉ tồn tại khi $\sin\theta_\mathrm{i}$ và $\sin\theta_{-1}$ trái dấu, với tổng độ lớn vượt quá $\lambda/d$, tức 1,266 đối với \qty{405}{nm}. Nên ánh sáng phải tới xiên và ra xiên ở phía của đèn. Khi đó mắt phải nhìn từ gần hướng của đèn. Chẳng hạn, trong cách bố trí Littrow, ánh sáng \qty{450}{nm} quay thẳng ngược lại ở $44{,}7^\circ$.
:::

::: answer exr:grt-disc-colour
(a) Ở $25^\circ$, \qty{676}{nm}. Ở $40^\circ$, \qty{514}{nm}. Ở $60^\circ$, \qty{693}{nm} và \qty{462}{nm}. (b) Đỏ, lục và tía. (c) Lam, \qty{476}{nm}.
:::

::: solution exr:grt-disc-colour
(a) Với đèn ở phía trên, $\lambda = d\sin\theta/m$ với $d = \qty{1600}{nm}$. Ở $25^\circ$, $d\sin\theta = \qty{676}{nm}$. Bậc một cho \qty{676}{nm}, còn bậc hai cho \qty{338}{nm}, nằm trong vùng tử ngoại. Ở $40^\circ$, $d\sin\theta = \qty{1028}{nm}$. Bậc một nằm trong vùng hồng ngoại, bậc hai cho \qty{514}{nm}, và bậc ba cho \qty{343}{nm}. Ở $60^\circ$, $d\sin\theta = \qty{1386}{nm}$. Bậc hai cho \qty{693}{nm} và bậc ba cho \qty{462}{nm}.

(b) Mắt thấy màu đỏ ở $25^\circ$ và màu lục ở $40^\circ$. Ở $60^\circ$, mắt thấy đỏ và lam cùng lúc, trông thành màu tía.

(c) Đĩa DVD có $d = \qty{740}{nm}$, nên bậc một cho $740 \times \sin 40^\circ = \qty{476}{nm}$. Mắt thấy màu lam.
:::

::: answer exr:grt-green-pitch
(a) Hai chấm cách nhau \qty{155}{mm}, và $d = \qty{741}{nm} \pm \qty{7}{nm}$. (b) \qty{141}{mm}. (c) $\pm\qty{4}{nm}$. Giờ khoảng cách $L$ là nguồn sai số lớn nhất, với $X$ theo sát ngay sau.
:::

::: solution exr:grt-green-pitch
(a) Ở đây $\sin\theta_1 = 532/741 = 0{,}718$, nên $\theta_1 = 45{,}89^\circ$, $\tan\theta_1 = 1{,}031$ và $\cos^2\theta_1 = 0{,}485$. Ở $L = \qty{75}{mm}$, $X = \qty{77.4}{mm}$, và hai chấm cách nhau \qty{155}{mm}. Theo @eq:grt-pitch-error, ba nguồn sai số cho
$$ \frac{1}{532} = 0.19\,\% , \qquad 0.485 \times \frac{1}{75} = 0.65\,\% , \qquad 0.485 \times \frac{1}{77.4} = 0.63\,\% . $$
Cộng theo căn bậc hai của tổng bình phương, chúng cho 0,92 phần trăm, nên $d = \qty{741}{nm} \pm \qty{7}{nm}$.

(b) Mỗi chấm phải cách lỗ không quá $148{,}5 - 3 = \qty{145.5}{mm}$. Nên $L \le \qty{145.5}{mm}/1{,}031 = \qty{141}{mm}$.

(c) Ở $L = \qty{141}{mm}$, $X = \qty{145.4}{mm}$. Các nguồn sai số cho 0,19 phần trăm, $0{,}485/141 = 0{,}34$ phần trăm và $0{,}485/145{,}4 = 0{,}33$ phần trăm. Cộng theo căn bậc hai của tổng bình phương, chúng cho 0,51 phần trăm, nên độ bất định là \qty{3.8}{nm}, khoảng \qty{4}{nm}. Giờ khoảng cách $L$ là nguồn sai số lớn nhất, và $X$ theo sát ngay sau. Bước sóng ảnh hưởng ít nhất, vì bút laser lục được biết chính xác tới \qty{1}{nm}. Một tấm bìa dài hơn, hay một cây thước đọc được tới \qty{0.5}{mm}, sẽ giúp ích nhiều hơn một laser tốt hơn.
:::

::: hint exr:grt-green-pitch
Ở câu (b), lỗ nằm ở giữa tấm bìa, nên mỗi chấm có thể cách lỗ nhiều nhất $297/2 - 3$ milimét.
:::

## Máy quang phổ

::: answer exr:grt-slit-choice
(a) \qty{12}{\micro m}. (b) \qty{0.078}{nm}. (c) 2,6 điểm ảnh, như vậy là đủ.
:::

::: solution exr:grt-slit-choice
(a) Cách tử có $d = \qty{1666.7}{nm}$, và với ánh sáng tới vuông góc thì $\cos\theta_\mathrm{i} = 1$. Khe nằm ở mặt phẳng tiêu của ống chuẩn trực, nên nhìn từ cách tử nó chắn góc $w/\qty{100}{mm}$. Vậy @eq:grt-slit-width đúng với $L = \qty{100}{mm}$, và $w = \Delta\lambda_\mathrm{s} L/d = \qty{0.20}{nm} \times \qty{100}{mm}/\qty{1666.7}{nm} = \qty{0.012}{mm}$, tức \qty{12}{\micro m}.

(b) Bậc ra ở $20{,}71^\circ$, nơi $\cos\theta_1 = 0{,}9354$ (@ex:grt-dispersion-na). Theo @eq:grt-pixel, $\delta\lambda_\mathrm{px} = \qty{1666.7}{nm} \times 0{,}9354 \times \qty{5.0}{\micro m}/\qty{100}{mm} = \qty{0.078}{nm}$.

(c) Ảnh phủ $0{,}20/0{,}078 = 2{,}6$ điểm ảnh. Quy tắc lấy mẫu đòi ít nhất hai điểm ảnh cho chi tiết nhỏ nhất, nên các điểm ảnh không làm hỏng vạch. Khe quyết định độ rộng của vạch.
:::

::: answer exr:grt-pupil-limit
(a) $36{,}11^\circ$ và $\mathcal{R} = 2920$. (b) \qty{0.268}{nm} mỗi điểm ảnh, và hai vạch D cách nhau 2,2 điểm ảnh. (c) Các điểm ảnh. (d) Đĩa DVD.
:::

::: solution exr:grt-pupil-limit
(a) Với $d = \qty{1000}{nm}$, $\sin\theta_1 = 0{,}58929$, nên $\theta_1 = 36{,}11^\circ$ và $\cos\theta_1 = 0{,}8079$. Đồng tử có $D = \qty{4.25}{mm}/1{,}8 = \qty{2.36}{mm}$. Theo @eq:grt-pupil-r, $\mathcal{R} = \qty{2.36}{mm}/(\qty{1000}{nm} \times 0{,}8079) = 2920$, nên $\delta\lambda = \qty{0.202}{nm}$.

(b) Theo @eq:grt-pixel, $\delta\lambda_\mathrm{px} = \qty{1000}{nm} \times 0{,}8079/3014 = \qty{0.268}{nm}$. Hai vạch D cách nhau $0{,}597/0{,}268 = 2{,}2$ điểm ảnh.

(c) Theo @eq:grt-slit-width, khe cho $\qty{1000}{nm} \times 0{,}1/333 = \qty{0.30}{nm}$, tức 1,1 điểm ảnh. Đồng tử cho \qty{0.20}{nm}, chưa tới một điểm ảnh. Giới hạn tệ nhất là các điểm ảnh. Hai vạch cách nhau 2,2 điểm ảnh, mỗi vạch rộng ít nhất hai điểm ảnh, chỉ vừa đủ cho thấy một chỗ lõm.

(d) Đĩa DVD. Các rãnh ghi sít nhau hơn của nó đưa hai vạch D tới $52{,}8^\circ$, nơi chúng cách nhau 4,0 điểm ảnh (@ex:grt-phone-dispersion). Cách tử thưa hơn trải các màu ra ít hơn.
:::

::: answer exr:grt-two-lines
(a) \qty{562.62}{nm} và \qty{474.75}{nm}, nên $d = \qty{736.2}{nm}$ và $\theta_\mathrm{c} = 49{,}84^\circ$. (b) \qty{589.04}{nm} và \qty{589.66}{nm}. (c) \qty{404.70}{nm}, cao hơn \qty{0.05}{nm}, và \qty{579.08}{nm}, cao hơn \qty{0.01}{nm}.
:::

::: solution exr:grt-two-lines
(a) Từ $\tan\psi = (x - 2016)/3014$, vạch lam có $\psi_1 = -13{,}540^\circ$, với $\cos\psi_1 = 0{,}972208$ và $\sin\psi_1 = -0{,}234117$. Vạch lục có $\psi_2 = -1{,}957^\circ$, với $\cos\psi_2 = 0{,}999417$ và $\sin\psi_2 = -0{,}034154$. Đặt $a = d\sin\theta_\mathrm{c}$ và $b = d\cos\theta_\mathrm{c}$. @eq:grt-calibration cho hai phương trình:
$$ 0.972208\,a - 0.234117\,b = \qty{435.8335}{nm} , \qquad 0.999417\,a - 0.034154\,b = \qty{546.0750}{nm} . $$
Giải hệ này được $a = \qty{562.62}{nm}$ và $b = \qty{474.75}{nm}$. Khi đó $d = \sqrt{a^2 + b^2} = \qty{736.2}{nm}$ và $\tan\theta_\mathrm{c} = a/b$, nên $\theta_\mathrm{c} = 49{,}84^\circ$.

(b) Các bước tương tự cho các điểm ảnh 2190,0 và 2194,2 cho \qty{589.04}{nm} và \qty{589.66}{nm}.

(c) Vạch tím đọc được \qty{404.70}{nm}, cao hơn \qty{404.66}{nm} là \qty{0.05}{nm}. Vạch vàng đọc được \qty{579.08}{nm}, cao hơn \qty{579.07}{nm} là \qty{0.01}{nm}. Hai vạch xác định đúng hai hệ số, nên không để lại phần dư nào và không cho cách kiểm tra phép khớp. Năm vạch cho số phương trình nhiều hơn số ẩn là ba. Phần dư của chúng đo mức độ đúng của mô hình và các số đọc, tức là $s$. Chúng cũng lấy trung bình sai số của các số đọc.
:::

::: answer exr:grt-step-pixel
(b) \qty{0.188}{nm}, \qty{0.158}{nm}, \qty{0.146}{nm} và \qty{0.104}{nm} mỗi điểm ảnh. (c) Bước tăng thay đổi 1,8 lần trên khắp quang phổ.
:::

::: solution exr:grt-step-pixel
(a) Với $\theta_\mathrm{c}$ cố định, @eq:grt-calibration là $\lambda = d\sin(\theta_\mathrm{c} + \psi)$, nên $\mathrm{d}\lambda/\mathrm{d}\psi = d\cos(\theta_\mathrm{c} + \psi)$. Từ $\tan\psi = (x - x_0)/f$, ta có $\mathrm{d}\psi/\mathrm{d}x = \cos^2\psi/f$. Tích của hai đại lượng là bước tăng cho mỗi điểm ảnh, $(d/f)\cos(\theta_\mathrm{c} + \psi)\cos^2\psi$.

(b) Ở đây $d/f = \qty{0.2455}{nm}$. Ở $\psi = -16{,}5^\circ$, gần vạch tím, bước tăng là $0{,}2455 \times \cos 33{,}5^\circ \times \cos^2 16{,}5^\circ = \qty{0.188}{nm}$. Ở $\psi = 0$, nó là $0{,}2455 \times \cos 50^\circ = \qty{0.158}{nm}$. Ở $3{,}3^\circ$, gần hai vạch D, nó là \qty{0.146}{nm}. Ở $13{,}3^\circ$, gần H$\alpha$, nó là \qty{0.104}{nm}.

(c) Đường thẳng giả thiết một bước tăng duy nhất cho cả bức ảnh. Ở đây bước tăng giảm $0{,}188/0{,}104 = 1{,}8$ lần từ tím tới đỏ, chủ yếu do $\cos(\theta_\mathrm{c} + \psi)$. Camera của A1 nhìn dọc theo pháp tuyến, và các vạch của nó ra trong khoảng từ $-9{,}2^\circ$ tới $13{,}8^\circ$ (@sec:spc-dvd-lab). Ở đó bước tăng biến thiên theo $\cos^3\theta$ và thay đổi chưa tới 9 phần trăm.
:::

::: hint exr:grt-step-pixel
Ở câu (a), lấy đạo hàm của $\lambda = d\sin(\theta_\mathrm{c} + \psi)$ theo $\psi$ và của $\tan\psi = (x - x_0)/f$ theo $x$. Rồi nhân hai kết quả với nhau.
:::

## Đọc các vạch

::: answer exr:grt-doppler-hg
(a) \qty{113}{m/s}. (b) \qty{2.1e-4}{nm}. (c) Khoảng 1100 lần.
:::

::: solution exr:grt-doppler-hg
(a) Khối lượng là $200{,}59 \times \qty{1.6605e-27}{kg} = \qty{3.331e-25}{kg}$. Vậy $\sqrt{k_\mathrm{B}T/m} = \sqrt{\qty{1.3806e-23}{J/K} \times \qty{310}{K}/\qty{3.331e-25}{kg}} = \qty{113}{m/s}$.

(b) Độ dịch bằng một phần $v/c = 113/(3{,}00 \times 10^8) = 3{,}8 \times 10^{-7}$ của bước sóng, tức $\qty{546.075}{nm} \times 3{,}8 \times 10^{-7} = \qty{2.1e-4}{nm}$.

(c) $\qty{0.24}{nm}/\qty{2.1e-4}{nm} = 1100$, lấy hai chữ số có nghĩa. Vậy vạch trên ảnh chỉ cho thấy máy quang phổ, như @sec:grt-lines đã nói.
:::

::: answer exr:grt-unknown-lamp
(a) \qty{447.11}{nm}, \qty{501.60}{nm}, \qty{587.56}{nm} và \qty{668.00}{nm}. (b) Heli. (c) Vạch đỏ, nằm xa ngoài vạch thủy ngân cuối cùng.
:::

::: solution exr:grt-unknown-lamp
(a) Với điểm ảnh 1351,1, $\tan\psi = (1351{,}1 - 2016)/3014$, nên $\psi = -12{,}440^\circ$. @eq:grt-calibration cho $\lambda = 562{,}60 \cos\psi + 474{,}77 \sin\psi = \qty{447.11}{nm}$. Các bước tương tự cho \qty{501.60}{nm}, \qty{587.56}{nm} và \qty{668.00}{nm} với ba điểm ảnh còn lại.

(b) NIST liệt kê các vạch heli ở \qty{447.148}{nm}, \qty{501.568}{nm}, \qty{587.562}{nm} và \qty{667.815}{nm} [@kramida2026]. Cả bốn đều khớp. Vạch vàng không phải D2 của natri: nó thấp hơn vạch đó \qty{1.43}{nm}, cách khoảng mười điểm ảnh.

(c) Vạch đỏ đọc cao hơn \qty{0.19}{nm}. Nó nằm xa ngoài vạch thủy ngân cuối cùng ở \qty{579.07}{nm}, nên ở đó phép khớp là một phép ngoại suy. Bản ghi mẫu có một độ nghiêng nhỏ của ánh sáng và một độ dời của trục. Phép khớp chỉ hấp thụ chúng ở gần các vạch của chính nó (@sec:grt-spectrometer).
:::

::: answer exr:grt-equivalent-width
(a) \qty{0.076}{nm}. (b) Một hình thang, phẳng trên \qty{0.22}{nm} ở giữa, với thông lượng ở đó bằng 0,747. (c) Diện tích là $0{,}253 \times \qty{0.30}{nm} = \qty{0.076}{nm}$.
:::

::: solution exr:grt-equivalent-width
(a) Vạch lấy đi $1 - 0{,}05 = 0{,}95$ của phổ nền liên tục trên \qty{0.08}{nm}. Độ rộng tương đương là $0{,}95 \times \qty{0.08}{nm} = \qty{0.076}{nm}$.

(b) Thông lượng ghi được ở mỗi bước sóng là trung bình của thông lượng thật trên một cửa sổ rộng \qty{0.30}{nm}. Khi cửa sổ chứa trọn vạch, độ giảm trung bình là $0{,}076/0{,}30 = 0{,}253$, nên thông lượng là 0,747. Điều này đúng khi vạch nằm trong cửa sổ, trên một khoảng $0{,}30 - 0{,}08 = \qty{0.22}{nm}$. Ở mỗi bên, độ giảm hạ theo đường thẳng về không trên \qty{0.08}{nm}, khi vạch trượt ra khỏi cửa sổ. Chỗ lõm là một hình thang có đáy rộng \qty{0.38}{nm}.

(c) Hình thang có độ sâu 0,253, mặt phẳng rộng \qty{0.22}{nm} và hai sườn dốc rộng \qty{0.08}{nm}. Diện tích của nó là $0{,}253 \times (0{,}22 + 0{,}08)\ \mathrm{nm} = \qty{0.076}{nm}$, bằng độ rộng tương đương. Tổng quát hơn, mỗi bước sóng của chỗ lõm thật được trải trên cửa sổ với tổng trọng số bằng 1. Nên không có ánh sáng nào mất đi hay thêm vào.
:::

::: answer exr:grt-d-vacuum
(a) \qty{589.1582}{nm} và \qty{589.7558}{nm}. (b) \qty{17.198}{cm^{-1}} và \qty{2.13e-3}{eV}. (c) Khoảng 0,03 phần trăm.
:::

::: solution exr:grt-d-vacuum
(a) Gần \qty{589}{nm}, @eq:bhr-edlen cho $n_\mathrm{air} - 1 = 2{,}7714 \times 10^{-4}$. Vậy trong chân không, D2 ở $\qty{588.9950}{nm} \times 1{,}00027714 = \qty{589.1582}{nm}$. D1 ở $\qty{589.5924}{nm} \times 1{,}00027713 = \qty{589.7558}{nm}$.

(b) Hiệu của $1/\lambda$ là $1/\qty{589.1582}{nm} - 1/\qty{589.7558}{nm} = \qty{1.7198e-6}{nm^{-1}}$, tức \qty{17.198}{cm^{-1}}. Nhân với $hc = \qty{1239.84}{eV nm}$, ta được \qty{2.13e-3}{eV}.

(c) Với bước sóng trong không khí, hiệu này là \qty{17.203}{cm^{-1}}. Trong không khí, cả hai bước sóng ngắn đi gần như cùng một thừa số $n_\mathrm{air}$. Nên hiệu của $1/\lambda$ tăng lên đúng thừa số đó, tức 0,03 phần trăm.
:::

## Máy quang phổ bằng đĩa DVD

::: answer exr:grt-wedge
(a) Ở trên, \qty{0.18}{nm}, tức 1,2 điểm ảnh. Ở dưới, \qty{0.31}{nm}, tức 2,1 điểm ảnh. (b) \qty{0.27}{mm}. (c) Ở trên.
:::

::: solution exr:grt-wedge
(a) Theo @eq:grt-slit-width với $\cos\theta_\mathrm{i} = 1$, phía trên cho $\qty{740}{nm} \times 0{,}08/333 = \qty{0.178}{nm}$, tức $0{,}178/0{,}146 = 1{,}2$ điểm ảnh. Phía dưới cho \qty{0.311}{nm}, tức 2,1 điểm ảnh.

(b) Ảnh rộng \qty{0.597}{nm} khi $w = \qty{0.597}{nm} \times \qty{333}{mm}/\qty{740}{nm} = \qty{0.27}{mm}$.

(c) Ở phía trên, nơi khe hẹp nhất và các vạch hẹp nhất, nên chỗ lõm giữa hai vạch D sâu nhất. Khe hình nêm còn làm mỗi vạch nghiêng đi một chút, nếu một mép khe vuông góc với các hàng còn mép kia xiên. Khi đó tâm của một vạch dịch từ hàng này sang hàng khác. Phép hiệu chuẩn đọc trên một hàng chỉ đúng trên hàng đó.
:::

::: answer exr:grt-dvd-littrow
(b) $52{,}78^\circ$. (c) \qty{4.47e-3}{rad/nm}, \qty{0.074}{nm} mỗi điểm ảnh, 8,0 điểm ảnh. (d) \qty{0.075}{nm}. (e) \qty{1179}{nm}, ánh sáng mà điện thoại không ghi được.
:::

::: solution exr:grt-dvd-littrow
(a) Với ánh sáng tới vuông góc, bậc hai cần $\sin\theta = 2 \times 589{,}29/740 = 1{,}59$, mà không góc nào có sin như vậy.

(b) Theo @eq:grt-littrow, $\sin\theta_\mathrm{L} = 2 \times \qty{589.29}{nm}/(2 \times \qty{740}{nm}) = 0{,}79634$, nên $\theta_\mathrm{L} = 52{,}78^\circ$.

(c) Theo @eq:grt-dispersion, $\mathrm{d}\theta/\mathrm{d}\lambda = 2/(\qty{740}{nm} \times 0{,}6048) = \qty{4.47e-3}{rad/nm}$, gấp đôi giá trị ở bậc một khi chiếu vuông góc. Một điểm ảnh chắn $1/3014$ rad, nên nó phủ $1/(3014 \times \qty{4.47e-3}{rad/nm}) = \qty{0.074}{nm}$. Hai vạch D cách nhau $0{,}597/0{,}074 = 8{,}0$ điểm ảnh.

(d) Ở đây $\theta_\mathrm{i} = \theta_\mathrm{L}$, và hai vạch D rời đi dưới cùng góc đó. Vậy $\cos\theta_m = \cos\theta_\mathrm{i}$, và theo @eq:grt-virtual-source chúng dường như đến từ chính khe, $L_\mathrm{a} = L$. Camera lấy nét vào khe sẽ vẽ chúng sắc nét mà không cần ống chuẩn trực. Với $m = 2$ và $L$ thay cho $f_\mathrm{c}$, @eq:grt-slit-width cho $\qty{740}{nm} \times 0{,}6048 \times 0{,}1/(2 \times 297) = \qty{0.075}{nm}$. Con số này bằng một phần ba độ rộng ở bậc một khi chiếu vuông góc. Cả góc xiên lẫn bậc đều có lợi.

(e) Các góc chỉ phụ thuộc vào $m\lambda$, nên bậc một của $2 \times \qty{589.29}{nm} = \qty{1179}{nm}$ quay về cùng góc đó. Ánh sáng này là hồng ngoại. Camera điện thoại ghi được rất ít ánh sáng dài hơn khoảng \qty{700}{nm}, nên nó không làm hỏng bức ảnh (@sec:grt-resolving).
:::

::: hint exr:grt-dvd-littrow
Ở câu (d), ánh sáng tới và ánh sáng đi ra hợp với pháp tuyến cùng một góc. Vậy hãy đặt $\theta_m = \theta_\mathrm{i}$ vào @eq:grt-virtual-source.
:::
