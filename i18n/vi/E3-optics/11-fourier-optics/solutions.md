---
title: Lời giải
source: content/E3-optics/11-fourier-optics/solutions.md
source_hash: "3bd98807"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fop-ready
1. $\cos\phi = (e^{i\phi} + e^{-i\phi})/2$. Phasor $e^{i\phi}$ có độ dài 1 với mọi $\phi$.
2. Tích phân bằng $(e^{iqa/2} - e^{-iqa/2})/(iq) = 2\sin(qa/2)/q$. Khi $q$ tiến tới 0, $\sin(qa/2) \approx qa/2$, nên tích phân tiến tới $a$.
3. $\sin\theta = \lambda/a = 650 \times 10^{-9}/(1{,}0 \times 10^{-4}) = 6{,}5 \times 10^{-3}$, nên $\theta = 6{,}5 \times 10^{-3}$ rad, tức là $0{,}37^\circ$.
4. Trong mặt phẳng tiêu, cách trục $\qty{200}{mm} \times 0{,}010 = \qty{2.0}{mm}$.
5. $(z^N - 1)/(z - 1)$.
:::

::: answer chk:fop-transform
1. $f_x = \qty{250}{mm^{-1}} = \qty{2.5e5}{m^{-1}}$. Khi đó $\sin\theta = 532 \times 10^{-9} \times 2{,}5 \times 10^5 = 0{,}133$, nên $\theta = 7{,}64^\circ$.
2. $f_x = X/(\lambda L) = 0{,}012/(600 \times 10^{-9} \times 1{,}5) = \qty{1.33e4}{m^{-1}}$, tức là 13,3 vạch trên milimét.
3. Theo @eq:fop-shift, việc dịch nhân biến đổi Fourier với một phasor có độ dài 1. Độ rọi năng lượng $|T|^2$ giữ nguyên.
4. Đó là diện tích của lỗ mở, \qty{0.020}{mm^2}. Con số này quyết định trường ở tâm của ảnh nhiễu xạ.
:::

::: answer chk:fop-lens
1. $k\rho^2/(2f) = (2\pi/650 \times 10^{-9}) \times (5{,}0 \times 10^{-3})^2/(2 \times 0{,}200) = 604$ rad. Tức là $\rho^2/(2f\lambda) = 96$ bước sóng.
2. $X = \lambda f f_x = 633 \times 10^{-9} \times 0{,}050 \times 2{,}0 \times 10^4 = \qty{0.63}{mm}$ tính từ trục.
3. Ảnh chụp ghi lại độ rọi năng lượng $|E|^2$. Pha cong là một phasor có độ dài 1, nên nó mất đi trong $|E|^2$.
4. Các điểm không đầu tiên nằm tại $X = \pm\lambda f/a$, nên vân rộng $2\lambda f/a = 2 \times 650 \times 10^{-9} \times 0{,}200/(1{,}0 \times 10^{-4}) = \qty{2.6}{mm}$.
:::

::: answer chk:fop-convolution
1. Ở đây $d/a = 3$, nên các bậc $\pm 3$, $\pm 6$, $\pm 9$ và cứ thế vắng mặt.
2. Có $N - 1 = 49$ điểm không và $N - 2 = 48$ đỉnh yếu.
3. $X_w = 532 \times 10^{-9} \times 0{,}100/(\pi \times 1{,}0 \times 10^{-3}) = \qty{16.9}{\micro m}$.
4. Mỗi chấm trải ra thành biến đổi Fourier của chùm tia. Chùm tia rộng hơn có biến đổi Fourier hẹp hơn, nên các chấm sắc nét hơn. Theo ngôn ngữ của @eq:fop-n-slits, chùm tia rộng hơn chiếu sáng nhiều khe hơn, và các chấm có độ rộng $1/(Nd)$.
:::

::: answer chk:fop-4f
1. Theo @eq:fop-4f-image, ảnh ở $x = -(f_2/f_1)x' = -\qty{2.0}{mm}$, tức cách trục \qty{2.0}{mm} về phía dưới. Với thấu kính \qty{100}{mm}, $f_2/f_1 = 0{,}5$, và điểm ảnh nằm dưới trục \qty{1.0}{mm}.
2. Khe hở thẳng đứng dọc theo cột chấm có $f_x = 0$. Khe chỉ cho qua các tần số theo $y$, nên ảnh giữ các vạch ngang.
3. $f_\mathrm{c} = D/(2\lambda f_1) = 1{,}0 \times 10^{-3}/(2 \times 650 \times 10^{-9} \times 0{,}200) = \qty{3.8e3}{m^{-1}}$, tức \qty{3.8}{mm^{-1}}. Chu kì nhỏ nhất là $1/f_\mathrm{c} = \qty{0.26}{mm}$.
4. Chùm tia trơn, nên ánh sáng của chùm tia rơi vào một vết nhỏ trên trục, bên trong lỗ kim. Gợn là chi tiết mịn có tần số không gian cao, nên ánh sáng của gợn rơi xa trục, lên tấm bìa.
:::

::: answer chk:fop-imaging
1. Theo @eq:fop-abbe-oblique, $d_\mathrm{min} = 550\,\mathrm{nm}/(2 \times 1{,}25) = \qty{220}{nm}$.
2. Các bậc một đi ra ở $n\sin\theta = \lambda/d$, lớn hơn $\mathrm{NA}$. Chúng lọt ra ngoài vật kính. Riêng bậc 0 là sóng phẳng, và nó chiếu sáng ảnh đều.
3. $f_\mathrm{c} = 1/(\lambda N) = 1/(550 \times 10^{-9}\,\mathrm{m} \times 4) = \qty{4.5e5}{m^{-1}}$, tức \qty{455}{mm^{-1}}.
4. Thấu kính nhân độ tương phản với $M = 0{,}6$, nên các vạch đi ra với độ tương phản $0{,}5 \times 0{,}6 = 0{,}3$.
:::

## Trường xa là một biến đổi Fourier

::: answer exr:fop-frequencies
(a) 11,8 vạch trên milimét, $0{,}44^\circ$. (b) 625 vạch trên milimét, $24{,}0^\circ$. (c) 1350 vạch trên milimét, $61{,}4^\circ$. (d) Sin của góc sẽ bằng 2,03.
:::

::: solution exr:fop-frequencies
(a) Các chấm cách nhau $\qty{25.4}{mm}/300 = \qty{0.0847}{mm}$, nên $f_x = \qty{11.8}{mm^{-1}} = \qty{1.18e4}{m^{-1}}$. Theo @eq:fop-angle, $\sin\theta = 650 \times 10^{-9} \times 1{,}18 \times 10^4 = 7{,}7 \times 10^{-3}$, nên $\theta = 0{,}44^\circ$.

(b) $f_x = 1/(1{,}6 \times 10^{-6}\,\mathrm{m}) = \qty{6.25e5}{m^{-1}}$, tức là 625 vạch trên milimét. Khi đó $\sin\theta = 0{,}406$, và $\theta = 24{,}0^\circ$.

(c) $f_x = 1/(0{,}74 \times 10^{-6}\,\mathrm{m}) = \qty{1.35e6}{m^{-1}}$, tức là 1350 vạch trên milimét. Khi đó $\sin\theta = 0{,}878$, và $\theta = 61{,}4^\circ$.

(d) $f_x = 3125$ vạch trên milimét, nên @eq:fop-angle đòi $\sin\theta = 2{,}03$. Không góc nào có sin lớn hơn 1, nên bậc thứ nhất không thể đi ra dưới dạng sóng. Chi tiết quá mảnh đối với ánh sáng đỏ, và chỉ ánh sáng của bậc 0 rời khỏi đĩa.
:::

::: answer exr:fop-cosine-contrast
(c) $\mu = 2/3$.
:::

::: solution exr:fop-cosine-contrast
(a) Với $\cos u = (e^{iu} + e^{-iu})/2$, hệ số truyền qua là $t = \frac{1}{2} + \frac{\mu}{4}e^{i2\pi x'/d} + \frac{\mu}{4}e^{-i2\pi x'/d}$.

(b) Mỗi hàm mũ gửi một sóng phẳng tới một chấm, với hệ số của hàm mũ là biên độ. Chấm giữa có độ rọi năng lượng $(1/2)^2 = 1/4$, và mỗi chấm bên có $(\mu/4)^2 = \mu^2/16$, theo cùng đơn vị. Tỉ số của chúng là $\mu^2/4$.

(c) $\mu^2/4 = 1/9$ cho $\mu = 2/3$. Hệ số truyền qua của cách tử dao động từ $1/6$ tới $5/6$ giá trị truyền qua hoàn toàn.
:::

::: answer exr:fop-phase-grating
(b) 0,010.
:::

::: solution exr:fop-phase-grating
(a) Với $u = \phi_0\cos(2\pi x'/d)$, hệ số truyền qua là $t \approx 1 + i\phi_0\cos(2\pi x'/d) = 1 + \frac{i\phi_0}{2}e^{i2\pi x'/d} + \frac{i\phi_0}{2}e^{-i2\pi x'/d}$.

(b) Sóng giữa có biên độ 1, và mỗi sóng bên có biên độ $\phi_0/2 = 0{,}10$. Nên mỗi chấm bên có độ rọi năng lượng bằng $0{,}10^2 = 0{,}010$ lần chấm giữa.

(c) Biến đổi Fourier phụ thuộc vào toàn bộ $t$, cả pha lẫn độ dài. Pha thay đổi tách sóng thành các sóng phẳng theo ba góc, nên trường xa cho thấy ba chấm. Ngay sau tấm nhựa, $|t|^2 = 1$ ở mọi chỗ. Một màn đặt ở đó, hay một con mắt nhìn tấm nhựa trong một chùm tia đều, thấy độ sáng như nhau ở mọi chỗ. Chỉ trường xa cho thấy tấm nhựa có gờ.
:::

::: answer exr:fop-triangle
(c) Bốn nhánh với hình vuông, và mười nhánh với ngũ giác.
:::

::: solution exr:fop-triangle
(a) Mỗi cạnh của tam giác gửi ánh sáng ra dọc theo một đường thẳng qua tâm, như (b) giải thích. Ánh sáng đi ra ở cả hai phía của tâm, vì mặt nạ là thực và ảnh nhiễu xạ trông như cũ sau nửa vòng quay. Ba cạnh hướng theo ba phương khác nhau. Nên chúng cho ba đường thẳng qua tâm, tức là sáu nhánh.

(b) Khe là một dải dài có hai mép thẳng, và khe trải ánh sáng theo phương vuông góc với hai mép. Ngang qua một mép thẳng, hệ số truyền qua nhảy từ 1 xuống 0. Bước nhảy này cần các tần số không gian cao theo phương ngang qua mép. Nên mỗi cạnh của tam giác gửi ánh sáng ra theo phương vuông góc với chính cạnh đó.

(c) Hình vuông có hai cặp cạnh song song, nên các cạnh hướng theo hai phương. Hai đường thẳng qua tâm cho bốn nhánh. Ngũ giác có năm cạnh, không có hai cạnh nào song song. Năm đường thẳng qua tâm cho mười nhánh.
:::

## Thấu kính tính ra cái gì

::: answer exr:fop-lens-path
(a) \qty{0.78}{mm}. (b) Khoảng 1470. (c) \qty{1.56}{mm}, khoảng 2940.
:::

::: solution exr:fop-lens-path
(a) Ở vành thấu kính $\rho = \qty{12.5}{mm}$. Theo @eq:fop-lens-phase, quang trình qua thủy tinh ở đó ngắn hơn một lượng $\rho^2/(2f) = (12{,}5 \times 10^{-3})^2/(2 \times 0{,}100) = 7{,}8 \times 10^{-4}$ m, tức là \qty{0.78}{mm}.

(b) $7{,}8 \times 10^{-4}/(532 \times 10^{-9}) = 1470$ bước sóng.

(c) Tiêu cự giảm một nửa làm cả hai đáp số tăng gấp đôi, thành \qty{1.56}{mm} và 2940 bước sóng. Thấu kính mạnh hơn phải bẻ sóng nhiều hơn, nên nó bớt đi nhiều thủy tinh hơn ở vành.
:::

::: answer exr:fop-lens-aperture
(a) Khoảng $\qty{0.200}{m} \times \lambda f_x$. (b) \qty{96}{mm^{-1}}. (c) Không. Chỉ chấm giữa tới được mặt phẳng tiêu.
:::

::: solution exr:fop-lens-aperture
(a) Bậc thứ nhất đi ra theo góc có $\sin\theta = \lambda f_x$, theo @eq:fop-angle. Trên quãng \qty{0.200}{m} tới thấu kính, bậc này rời xa trục một đoạn $\qty{0.200}{m} \times \tan\theta$. Với góc nhỏ, đoạn này bằng $\qty{0.200}{m} \times \lambda f_x$.

(b) Bậc này đi qua thấu kính nếu nó nằm trong bán kính của thấu kính, \qty{12.5}{mm}. Nên $0{,}200 \times 650 \times 10^{-9} \times f_x < 12{,}5 \times 10^{-3}$, cho $f_x < \qty{9.6e4}{m^{-1}}$, tức là 96 vạch trên milimét.

(c) Cách tử có 100 vạch trên milimét, lớn hơn giới hạn một chút. Các bậc thứ nhất đi qua bên ngoài thấu kính, và mọi bậc cao hơn cũng vậy. Chỉ bậc 0 đi qua, nên mặt phẳng tiêu cho thấy chấm giữa và không gì khác. Ánh sáng mang các sọc không bao giờ tới được mặt phẳng tiêu.
:::

::: answer exr:fop-curved-phase
(b) Từ tâm của thấu kính.
:::

::: solution exr:fop-curved-phase
(a) Khoảng cách từ tâm thấu kính tới điểm $X$ của màn là $r = \sqrt{f^2 + X^2}$. Với $X \ll f$, $r \approx f + X^2/(2f)$. Nên $e^{-ikr} \approx e^{-ikf}e^{-ikX^2/(2f)}$.

(b) Thừa số $e^{-ikX^2/(2f)}$ giống như trong @eq:fop-lens-transform. Nên ánh sáng trong mặt phẳng tiêu có pha cong của một sóng loe ra từ tâm thấu kính.

(c) Thấu kính tiêu cự $f$ nhân trường với $e^{ikX^2/(2f)}$, theo @eq:fop-lens-phase với $\rho = X$. Tích với $e^{-ikX^2/(2f)}$ bằng 1. Nên pha cong mất đi, và trường là $C\,T(X/\lambda f)$, đúng là biến đổi Fourier.
:::

::: hint exr:fop-curved-phase
Dùng cùng bước gần đúng góc nhỏ cho $\sqrt{f^2 + X^2}$ như với đường đi tới tiêu điểm ở @sec:fop-lens.
:::

## Dãy lỗ và cách tử

::: answer exr:fop-missing-order
(a) \qty{1.00}{mm}. (b) \qty{7.98}{mm}. (c) Bậc thứ tư, với bảy vân sáng trong vân sáng giữa.
:::

::: solution exr:fop-missing-order
(a) Trong mặt phẳng tiêu $f_x = X/(\lambda f)$, nên các vân cách nhau $\lambda f/d = 532 \times 10^{-9} \times 0{,}300/(0{,}16 \times 10^{-3}) = 1{,}00 \times 10^{-3}$ m.

(b) Đường bao có các điểm không đầu tiên tại $X = \pm\lambda f/a$, nên vân sáng giữa của đường bao rộng $2\lambda f/a = 2 \times 532 \times 10^{-9} \times 0{,}300/(0{,}04 \times 10^{-3}) = \qty{7.98}{mm}$.

(c) Ở đây $d/a = 4$, nên bậc thứ tư rơi vào điểm không đầu tiên của đường bao, tại \qty{3.99}{mm}, và vắng mặt. Vân sáng giữa chứa các vân từ $m = -3$ tới $m = 3$, tổng cộng bảy vân.
:::

::: answer exr:fop-dot-width
(c) \qty{0.26}{mm}, nhỏ hơn 50 lần so với khoảng \qty{13}{mm} giữa các chấm.
:::

::: solution exr:fop-dot-width
(a) Tại $f_x = m/d$, mỗi số hạng $e^{i2\pi n d f_x} = e^{i2\pi nm}$ bằng 1, nên tổng của $N$ số hạng bằng $N$.

(b) Tử số $\sin(N\pi d f_x)$ bằng không ở chỗ $N\pi d f_x = N\pi m \pm \pi$, tức là tại $f_x = m/d \pm 1/(Nd)$. Mẫu số $\sin(\pi d f_x)$ ở đó khác không, nên $|H| = 0$.

(c) Hai điểm không cách nhau $2/(Nd) = 2/(100 \times 1{,}0 \times 10^{-5}\,\mathrm{m}) = \qty{2.0e3}{m^{-1}}$ theo $f_x$. Theo @eq:fop-scale, khoảng này bằng $650 \times 10^{-9} \times 0{,}200 \times 2{,}0 \times 10^3 = 2{,}6 \times 10^{-4}$ m trong mặt phẳng tiêu, tức là \qty{0.26}{mm}. Các chấm cách nhau \qty{13.0}{mm}, xa gấp 50 lần. Ở đây $Nd$ là độ rộng của chùm tia. Nên mỗi chấm rộng bằng vân sáng giữa của một khe rộng bằng chùm tia.
:::

::: hint exr:fop-dot-width
Ở (b), hãy tìm chỗ tử số của @eq:fop-n-slits bằng không còn mẫu số thì khác không.
:::

::: answer exr:fop-curtain
(b) $8{,}1'$, khoảng một phần tư Mặt Trăng. (c) Mạng cũng xoay $30^\circ$.
:::

::: solution exr:fop-curtain
(a) Ngọn đèn ở xa, nên ánh sáng của đèn tới tấm rèm dưới dạng sóng phẳng. Mắt điều tiết vào ngọn đèn ở xa là một thấu kính có màng lưới nằm trong mặt phẳng tiêu. Tấm rèm nằm sát thấu kính này, nên màng lưới cho thấy biến đổi Fourier của tấm rèm (@sec:fop-lens). Các sợi chỉ tạo thành một lưới có cùng chu kì theo cả hai hướng. Nên các vết sáng nằm trên một mạng vuông, như với lưới của @fig:fop-mesh.

(b) Các vết sáng thứ nhất nằm tại $\sin\theta = \lambda/d = 589 \times 10^{-9}/(0{,}25 \times 10^{-3}) = 2{,}36 \times 10^{-3}$, nên $\theta = 2{,}36 \times 10^{-3}$ rad, tức là $8{,}1'$. Góc này vào khoảng một phần tư bề rộng của Mặt Trăng.

(c) Các tần số không gian của tấm rèm xoay theo tấm rèm, và biến đổi Fourier của tấm rèm cũng vậy. Mạng vết sáng xoay $30^\circ$ quanh ngọn đèn.
:::

::: answer exr:fop-beam-spot
(a) \qty{34}{\micro m}. (b) Bán kính \qty{3.4}{mm}.
:::

::: solution exr:fop-beam-spot
(a) Theo @eq:fop-beam-spot, $X_w = 1064 \times 10^{-9} \times 0{,}100/(\pi \times 1{,}0 \times 10^{-3}) = 3{,}4 \times 10^{-5}$ m, tức là \qty{34}{\micro m}.

(b) Giải theo $w$: $w = \lambda f/(\pi X_w) = 1064 \times 10^{-9} \times 0{,}100/(\pi \times 1{,}0 \times 10^{-5}) = 3{,}4 \times 10^{-3}$ m. Chùm tia phải rộng gấp 3,4 lần, với bán kính \qty{3.4}{mm}.
:::

::: answer exr:fop-random-holes
(c) $|T|^2 \approx N|T_1|^2$, trong đó $|T_1|^2$ là ảnh nhiễu xạ Airy của một lỗ.
:::

::: solution exr:fop-random-holes
(a) Tấm bìa là tích chập của một lỗ $t_1$ với các xung tại các vị trí $x_n$. Nên $T = T_1H$, với $H = \sum_n e^{i2\pi f_x x_n}$. Khi đó $|H|^2 = HH^* = \sum_n\sum_m e^{i2\pi f_x(x_n - x_m)}$. Mỗi số hạng trong $N$ số hạng có $n = m$ đều bằng 1, nên $|H|^2 = N + \sum_{n \ne m} e^{i2\pi f_x(x_n - x_m)}$.

(b) Xa tâm, $f_x$ lớn hơn nhiều so với nghịch đảo độ trải của các vị trí. Khi đó các pha $2\pi f_x(x_n - x_m)$ của nhiều cặp rơi vào bất kì chỗ nào trên một vòng đầy đủ. Các phasor của chúng chỉ mọi hướng, nên tính trung bình tổng của chúng gần bằng không. Ở tâm, $f_x = 0$, mọi số hạng bằng 1, và $|H|^2 = N^2$.

(c) Xa tâm, $|T|^2 = |T_1|^2|H|^2 \approx N|T_1|^2$. Với lỗ tròn, $|T_1|^2$ là ảnh nhiễu xạ Airy của @eq:fop-circle. Nên tấm bìa cho ảnh nhiễu xạ của một lỗ, sáng hơn $N$ lần, không có vân.

(d) Theo nguyên lí Babinet, các hạt tròn cho cùng ảnh nhiễu xạ như các lỗ tròn cùng cỡ, ở ngoài vùng ánh sáng đi thẳng. Nên tấm kính cho thấy các vòng Airy của một hạt. Cỡ của các vòng tỉ lệ với $\lambda/D$. Nên các vòng đỏ nằm xa hơn các vòng lam, và các vòng trông có màu.
:::

::: hint exr:fop-random-holes
Viết $|H|^2$ thành $H$ nhân với liên hợp phức $H^*$. Rồi chia các số hạng của tổng kép thành các số hạng có $n = m$ và phần còn lại.
:::

## Hệ 4f

::: answer exr:fop-4f-magnification
(a) \qty{0.325}{mm}. (b) \qty{0.30}{mm}, lộn ngược. (c) \qty{0.975}{mm}, và các vạch cách nhau \qty{0.033}{mm}, lộn ngược.
:::

::: solution exr:fop-4f-magnification
(a) Theo @eq:fop-scale, các chấm cách nhau $\lambda f_1/d = 650 \times 10^{-9} \times 0{,}050/(1{,}0 \times 10^{-4}) = 3{,}25 \times 10^{-4}$ m, tức \qty{0.325}{mm}.

(b) Theo @eq:fop-4f-image, ảnh lớn gấp $f_2/f_1 = 3$ lần, nên các vạch của ảnh cách nhau \qty{0.30}{mm}. Dấu trừ trong @eq:fop-4f-image làm ảnh lộn ngược.

(c) Giờ thấu kính thứ nhất có tiêu cự \qty{150}{mm}, và các chấm cách nhau xa gấp ba, \qty{0.975}{mm}. Ảnh chỉ lớn bằng $50/150 = 1/3$ lần, với các vạch cách nhau \qty{0.033}{mm}. Ảnh vẫn lộn ngược.
:::

::: answer exr:fop-slot-rotate
(a) $f_x = f_y = m/d$. (c) $d/\sqrt{2} = \qty{0.071}{mm}$.
:::

::: solution exr:fop-slot-rotate
(a) Chấm $(m, n)$ nằm tại $f_x = m/d$, $f_y = n/d$. Khe hở cho qua các chấm có $n = m$, nên $f_x = f_y = m/d$.

(b) Theo @eq:fop-filter, mỗi chấm được cho qua thêm một số hạng chứa $e^{i2\pi(f_x x + f_y y)f_1/f_2}$. Với $f_x = f_y = m/d$ và hai thấu kính bằng nhau, số hạng này là $e^{i2\pi m(x + y)/d}$. Mọi số hạng chỉ phụ thuộc vào $x$ và $y$ qua $x + y$. Vậy ảnh như nhau dọc theo mỗi đường trên đó $x + y$ không đổi. Các đường này vuông góc với đường chéo của khe hở.

(c) Gọi $u = (x + y)/\sqrt{2}$ là khoảng cách theo phương ngang qua các vạch, dọc theo đường chéo. Số hạng $m = 1$ là $e^{i2\pi\sqrt{2}\,u/d}$, lặp lại khi $u$ tăng thêm $d/\sqrt{2}$. Vậy các vạch cách nhau $\qty{0.10}{mm}/\sqrt{2} = \qty{0.071}{mm}$.
:::

::: hint exr:fop-slot-rotate
Ở (c), viết $x + y$ thành $\sqrt{2}$ nhân với khoảng cách dọc theo đường chéo.
:::

::: answer exr:fop-pinhole-size
(a) \qty{4.2}{\micro m}. (b) Khoảng \qty{13}{\micro m}. (c) Các gợn có chu kì từ khoảng 1 tới \qty{2}{mm}.
:::

::: solution exr:fop-pinhole-size
(a) Theo @eq:fop-beam-spot, $X_w = 532 \times 10^{-9} \times 0{,}025/(\pi \times 1{,}0 \times 10^{-3}) = 4{,}2 \times 10^{-6}$ m.

(b) Như ở @ex:fop-pinhole, lỗ kim bán kính $r$ cho qua phần $1 - e^{-2r^2/X_w^2}$ của chùm tia. Với 0,99, $e^{-2r^2/X_w^2} = 0{,}01$, nên $2r^2/X_w^2 = \ln 100 = 4{,}6$. Khi đó $r = 1{,}52\,X_w = \qty{6.4}{\micro m}$, và đường kính khoảng \qty{13}{\micro m}.

(c) Lỗ kim cho qua các tần số tới $r/(\lambda f) = 6{,}4 \times 10^{-6}/(532 \times 10^{-9} \times 0{,}025) = \qty{480}{m^{-1}}$, ứng với chu kì \qty{2.1}{mm}. Lỗ kim rộng gấp đôi cho qua tới tần số gấp đôi. Nó cho qua các gợn có chu kì từ khoảng 1,0 tới \qty{2.1}{mm}, là những gợn mà lỗ nhỏ hơn chặn lại.
:::

::: answer exr:fop-dark-ground
(b) $I \propto \frac{1}{8}[1 + \cos(4\pi x/d)]$. (c) Sáng ở cả hai chỗ.
:::

::: solution exr:fop-dark-ground
(a) Viết $t = \frac{1}{2} + \frac{1}{4}e^{i2\pi x'/d} + \frac{1}{4}e^{-i2\pi x'/d}$. Chấm giữa mang số hạng $\frac{1}{2}$, còn hai chấm bên mang hai số hạng kia. Với hai thấu kính bằng nhau và không có vật chặn, @eq:fop-4f-image cho trường $t(-x) = \frac{1}{2} + \frac{1}{2}\cos(2\pi x/d)$. Khi có vật chặn, số hạng $\frac{1}{2}$ mất đi, và trường là $\frac{1}{2}\cos(2\pi x/d)$.

(b) Độ rọi năng lượng là bình phương, $\frac{1}{4}\cos^2(2\pi x/d) = \frac{1}{8}[1 + \cos(4\pi x/d)]$. Hàm cosin của $4\pi x/d$ lặp lại khi $x$ tăng thêm $d/2$. Vậy ảnh có số vạch sáng gấp đôi cách tử.

(c) Ở chỗ cách tử trong suốt, $t = 1$ và trường là $\frac{1}{2}$. Ở chỗ cách tử không cho ánh sáng qua, $t = 0$ và trường là $-\frac{1}{2}$. Cả hai cho độ rọi năng lượng $\frac{1}{4}$, nên cả hai đều sáng. Ảnh tối ở chỗ $t = \frac{1}{2}$, nằm giữa hai chỗ ấy.
:::

::: hint exr:fop-dark-ground
Viết hàm cosin thành tổng của hai hàm mũ. Khi đó mỗi số hạng của $t$ ứng với một chấm, và vật chặn bỏ đi số hạng $\frac{1}{2}$.
:::

::: answer exr:fop-phase-contrast
(c) Khoảng 0,2.
:::

::: solution exr:fop-phase-contrast
(a) Với $t \approx 1 + i\phi$, ảnh của hệ 4f có trường $1 + i\phi$, lộn ngược. Độ rọi năng lượng là $|1 + i\phi|^2 = 1 + \phi^2$. Vì $|\phi| \ll 1$, giá trị này gần bằng 1 ở mọi chỗ, và không thể thấy tế bào.

(b) Bản mỏng nhân chấm giữa, tức số hạng 1, với $i$. Trường trở thành $i + i\phi = i(1 + \phi)$. Độ rọi năng lượng là $(1 + \phi)^2 \approx 1 + 2\phi$. Giờ độ rọi năng lượng đi theo pha.

(c) Nước có $\phi = 0$ và độ rọi năng lượng 1. Tế bào có $(1 + 0{,}10)^2 = 1{,}21$. Độ tương phản của tế bào là 0,21, khoảng 0,2, và mắt thấy ngay. Đây là kính hiển vi tương phản pha của Zernike.
:::

::: hint exr:fop-phase-contrast
Ở (b), chỉ nhân số hạng 1 với $i$, và giữ nguyên số hạng $i\phi$.
:::

## Tạo ảnh như một phép lọc

::: answer exr:fop-oil-objective
(a) \qty{321}{nm}. (b) \qty{161}{nm}. (c) Cách tử \qty{200}{nm}.
:::

::: solution exr:fop-oil-objective
(a) Theo @eq:fop-abbe-axial, $d_\mathrm{min} = 450\,\mathrm{nm}/1{,}40 = \qty{321}{nm}$.

(b) Theo @eq:fop-abbe-oblique, $d_\mathrm{min} = 450\,\mathrm{nm}/2{,}80 = \qty{161}{nm}$.

(c) Chu kì \qty{200}{nm} lớn hơn \qty{161}{nm}, nên bậc 1 của cách tử này đi vào nón, và các vạch hiện ra. Chu kì \qty{150}{nm} nhỏ hơn giá trị đó, nên ảnh của cách tử này chỉ là ánh sáng trơn.
:::

::: answer exr:fop-empty-magnification
(a) \qty{1.1}{\micro m}. (b) Khoảng 140. (c) Nhìn dễ hơn, nhưng không có chi tiết mịn hơn.
:::

::: solution exr:fop-empty-magnification
(a) Kính tụ sáng lấp đầy nón cho giới hạn của ánh sáng xiên, $d_\mathrm{min} = \lambda/(2\,\mathrm{NA}) = 550\,\mathrm{nm}/0{,}50 = \qty{1.1}{\micro m}$.

(b) Số bội giác là $\qty{0.15}{mm}/\qty{1.1}{\micro m} = 136$, khoảng 140.

(c) Ở 100 lần, chu kì nhỏ nhất trông rộng \qty{0.11}{mm}, hơi nhỏ để nhìn dễ dàng. Ở 250 lần, nó trông rộng \qty{0.28}{mm}, dễ thấy hơn. Nhưng vật kính cho qua cùng các bậc như trước, nên không có chu kì nào mịn hơn hiện ra (@sec:fop-imaging). Vượt xa vài trăm lần, kích thước lớn thêm không cho thấy gì mới.
:::

::: answer exr:fop-mtf-values
(a) 0,61; 0,27 và 0. (b) f/3,7.
:::

::: solution exr:fop-mtf-values
(a) Theo @eq:fop-mtf-cutoff, các tần số cắt là $1/(\lambda N) = 649$, 325 và \qty{165}{mm^{-1}}. Các vạch \qty{200}{mm^{-1}} nằm ở $f_x/f_\mathrm{c} = 0{,}31$ và 0,62, còn ở f/11 thì ở trên tần số cắt. @eq:fop-mtf cho $M = 0{,}61$ và 0,27, và $M = 0$ ở f/11.

(b) @eq:fop-mtf cho $M = 0{,}5$ tại $f_x/f_\mathrm{c} = 0{,}404$. Vậy tần số cắt phải ít nhất là $\qty{200}{mm^{-1}}/0{,}404 = \qty{495}{mm^{-1}}$. Khi đó $N = 1/(\lambda f_\mathrm{c}) = 1/(550 \times 10^{-9}\,\mathrm{m} \times 4{,}95 \times 10^5\,\mathrm{m^{-1}}) = 3{,}7$. Vậy f/3,7 là số f lớn nhất giữ độ tương phản trên 0,5. Trên một ống kính có các nấc thường gặp, điều đó nghĩa là f/3,5 hoặc mở rộng hơn.
:::

::: answer exr:fop-coherent-cutoff
(c) \qty{505}{mm^{-1}} với laser, và \qty{1010}{mm^{-1}} với đèn.
:::

::: solution exr:fop-coherent-cutoff
(a) Ánh sáng laser dọc trục đặt bậc 0 ở tâm đồng tử. Tần số $f_x$ đi ra ở $\sin\theta = \lambda f_x$. Nó cắt mặt phẳng của vành thấu kính ở cách tâm khoảng $\lambda f f_x$. Nó đi qua được nếu $\lambda f f_x \le D/2$, chính là @eq:fop-lowpass: $f_x \le D/(2\lambda f)$.

(b) Trong ánh sáng laser, mỗi tần số phải đi qua cùng với bậc 0, nằm ở tâm. Trong ánh sáng của đèn, hai sóng của một cặp có thể đi qua đồng tử ở bất cứ đâu, miễn là cả hai nằm bên trong. Chúng có thể nằm ở hai mép đối diện, cách nhau trọn một đường kính. Vậy khoảng cách giữa chúng có thể đạt tới $D$ thay vì $D/2$, và tần số cắt tăng gấp đôi.

(c) Với laser, $f_\mathrm{c} = 1/(2\lambda N) = 1/(2 \times 550 \times 10^{-9}\,\mathrm{m} \times 1{,}8) = \qty{505}{mm^{-1}}$. Với đèn, @eq:fop-mtf-cutoff cho giá trị gấp đôi, \qty{1010}{mm^{-1}}.
:::

## Bài thực hành

::: answer exr:fop-lab-gamma
(a) 0,048. (b) 0,25. (c) Vân thứ nhất, với 0,047.
:::

::: solution exr:fop-lab-gamma
(a) Độ rọi năng lượng của vân bằng $(64/255)^{2{,}2} = 0{,}251^{2{,}2} = 0{,}048$ lần tâm.

(b) Nếu không đổi, $64/255 = 0{,}25$, lớn gấp năm lần giá trị đúng.

(c) Các vân của khe có đỉnh 0,047; 0,016 và 0,008 (@sec:fop-milestone-lab). Giá trị 0,048 khớp với vân thứ nhất.
:::

::: answer exr:fop-lab-mesh
(b) Sau kính \qty{2.50}{m}, tức là cách mặt phẳng tiêu \qty{2.0}{m}. Ảnh lớn gấp 4 lần, các vạch cách nhau \qty{1.0}{mm}. (c) Chỉ các vạch dọc ở lại, cách nhau \qty{1.0}{mm}.
:::

::: solution exr:fop-lab-mesh
(a) Các chấm cách nhau $\lambda f/d = 650 \times 10^{-9} \times 0{,}50/(0{,}25 \times 10^{-3}) = 1{,}3 \times 10^{-3}$ m. Theo @eq:fop-beam-spot, mỗi chấm có bán kính $\lambda f/(\pi w) = \qty{0.21}{mm}$. Khe rộng \qty{0.6}{mm} trải \qty{0.3}{mm} về mỗi bên hàng giữa. Khe chứa phần lớn ánh sáng của hàng ấy. Các hàng kế bên, cách \qty{1.3}{mm}, rơi lên giấy. Khi lưới dây rời xa kính, các chấm vẫn nằm yên. Khoảng cách ấy chỉ làm đổi pha trong mặt phẳng tiêu (@sec:fop-lens).

(b) Theo @eq:lns-thin-lens, $1/s_\mathrm{i} = 1/(\qty{0.50}{m}) - 1/(\qty{0.625}{m}) = \qty{0.40}{m^{-1}}$. Vậy ảnh nằm sau kính \qty{2.50}{m}, tức là cách mặt phẳng tiêu \qty{2.0}{m}. Ảnh lớn gấp $2{,}50/0{,}625 = 4$ lần lưới dây, và bị lộn ngược. Vậy các vạch của ảnh cách nhau $4 \times \qty{0.25}{mm} = \qty{1.0}{mm}$. Chùm tia chiếu sáng khoảng \qty{1}{mm} của lưới dây, nên vệt sáng cho thấy chừng bốn vạch. Nếu lưới dây áp sát kính thì không có ảnh nào hiện trên tường. Khi đó tường cho thấy một vệt sáng riêng cho mỗi chấm.

(c) Khe chỉ cho qua hàng có $f_y = 0$, như ở phần mở đầu (@sec:fop-4f). Vậy vệt sáng chỉ giữ các vạch thay đổi theo $x$, tức các vạch dọc, vẫn cách nhau \qty{1.0}{mm}. Các vạch ngang biến mất. Xoay khe cho thẳng đứng, thì các vạch kia biến mất.
:::
