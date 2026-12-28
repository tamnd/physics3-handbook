---
title: Lời giải
source: content/E3-optics/11-fourier-optics/solutions.md
source_hash: "4f5322a3"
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
