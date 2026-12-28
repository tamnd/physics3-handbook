---
title: Trường xa là một biến đổi Fourier
source: content/E3-optics/11-fourier-optics/01-fop-transform.md
source_hash: "45d922b3"
translator: agent
reviewed_by: ""
---

Chương 10 đã tìm ảnh nhiễu xạ ở xa của một khe và của một lỗ tròn, mỗi cái bằng một tích phân riêng. Một phim dương bản, một sợi tóc hay một cái lưới sẽ lại cần tính mới mỗi lần. Có một quy tắc chung cho mọi mặt nạ không? Có. Trường xa của mọi mặt nạ là biến đổi Fourier của phần ánh sáng mà mặt nạ cho đi qua. Mục này thiết lập biến đổi Fourier, gán ý nghĩa cho các biến, và đọc các ảnh nhiễu xạ từ đó.

## Hệ số truyền qua của mặt nạ

Cho một sóng phẳng bước sóng $\lambda$ chiếu vuông góc vào một mặt nạ mỏng nằm trong mặt phẳng $z = 0$. Ngay sau mặt nạ, trường tại điểm $(x', y')$ bằng trường của sóng nhân với một số $t(x', y')$. Số này là hệ số truyền qua của mặt nạ. Một khe có $t = 1$ trong lỗ mở và $t = 0$ ở chỗ khác. Một phim dương bản có các giá trị nằm giữa 0 và 1. Một tấm kính mỏng có chỗ gồ lên thì cho mọi ánh sáng đi qua. Nhưng tấm kính làm trễ ánh sáng ở chỗ này nhiều hơn chỗ khác. Khi đó $t$ có độ lớn bằng 1, và có pha thay đổi ngang qua tấm kính.

## Trường xa

Chương 10 đã cộng các sóng con của một lỗ chữ nhật về phía một điểm ở xa (@eq:dif-rectangle). Cùng tổng đó dùng được cho mọi mặt nạ. Một điểm ở xa nằm theo hướng có góc $\theta_x$ sang ngang và góc $\theta_y$ lên trên. Sóng con từ điểm $(x', y')$ có đường đi ngắn hơn sóng con từ gốc tọa độ một lượng $x'\sin\theta_x + y'\sin\theta_y$. Vì vậy pha của sóng con này sớm hơn một lượng $k(x'\sin\theta_x + y'\sin\theta_y)$, với $k = 2\pi/\lambda$. Mỗi sóng con cũng mang thừa số $t$ của chính điểm đó. Nên trường xa bằng một hằng số $C$ nhân với một tích phân:
$$ E = C\iint t(x', y')\,e^{ik(x'\sin\theta_x + y'\sin\theta_y)}\,\mathrm{d}x'\,\mathrm{d}y' . $$
Giờ hãy viết hai góc thành hai biến mới,
$$ f_x = \frac{\sin\theta_x}{\lambda} , \qquad f_y = \frac{\sin\theta_y}{\lambda} . $$ {#eq:fop-frequencies}
Khi đó $kx'\sin\theta_x = 2\pi f_x x'$, và điều tương tự đúng với $y'$. Trường xa là $E = C\,T(f_x, f_y)$, với
$$ T(f_x, f_y) = \iint t(x', y')\,e^{i2\pi(f_x x' + f_y y')}\,\mathrm{d}x'\,\mathrm{d}y' . $$ {#eq:fop-transform}
Đây là biến đổi Fourier hai chiều của hệ số truyền qua (math3:N8). Độ rọi năng lượng ở xa tỉ lệ với $|T|^2$. Trên một bức tường ở khoảng cách $L$, điểm $(X, Y)$ nằm ở các góc nhỏ, với $\sin\theta_x \approx X/L$ và $\sin\theta_y \approx Y/L$. Nên bức tường cho thấy $|T|^2$ tại
$$ f_x = \frac{X}{\lambda L} , \qquad f_y = \frac{Y}{\lambda L} . $$ {#eq:fop-wall}

F4 viết biến đổi Fourier với dấu trừ ở số mũ (F4, Chương 3, @eq:ftr-transform). F4 viết sóng dưới dạng $e^{ikr}$, còn Chương 10 viết $e^{-ikr}$. Với mặt nạ có $t$ thực, hai dấu cho cùng một độ rọi năng lượng, như quy tắc cuối của mục này cho thấy. Biến đổi Fourier này cũng có giới hạn. Nó chỉ đúng trong trường xa, nơi số Fresnel của @eq:dif-fresnel-number nhỏ.

## Tần số không gian

$f_x$ và $f_y$ có nghĩa là gì? Xét một mặt nạ có hệ số truyền qua thay đổi theo hàm cosin ngang qua nó, với chu kì $d$:
$$ t(x') = \frac{1}{2} + \frac{1}{2}\cos\frac{2\pi x'}{d} . $$
Mặt nạ cho mọi ánh sáng đi qua tại $x' = 0$, không cho chút nào tại $x' = d/2$, và lại cho tất cả tại $x' = d$. Viết hàm cosin thành hai hàm mũ:
$$ t(x') = \frac{1}{2} + \frac{1}{4}e^{i2\pi x'/d} + \frac{1}{4}e^{-i2\pi x'/d} . $$
Mỗi số hạng là trường mà một sóng phẳng tạo ra trên mặt phẳng của mặt nạ (@fig:fop-tilted-wave). Một sóng phẳng đi ra theo góc $\theta$ có các đỉnh sóng cách nhau một bước sóng dọc theo đường đi. Dọc theo mặt nạ, cùng các đỉnh sóng đó cách nhau xa hơn, bằng $\lambda/\sin\theta$. Nên hai hàm mũ là hai sóng phẳng đi ra theo các góc có $\sin\theta = \lambda/d$ và $\sin\theta = -\lambda/d$. Số hạng hằng số là sóng đi thẳng phía trước.

::: figure fig:fop-tilted-wave {fig=e3-11-tilted-wave width=0.8}
Một sóng phẳng rời mặt nạ theo góc $\theta$, với các đỉnh sóng vẽ cách nhau một bước sóng $\lambda$. Dọc theo mặt nạ, các đỉnh sóng cách nhau $\lambda/\sin\theta$. Vì vậy sóng có tần số không gian $f_x = \sin\theta/\lambda$ ngang qua mặt nạ.
:::

Mặt nạ biến một sóng thành ba sóng. Ở xa, hoặc trong mặt phẳng tiêu của một thấu kính, ba sóng tạo ra ba chấm sáng. Hai sóng bên có biên độ bằng nửa biên độ của sóng giữa. Nên mỗi chấm bên có độ rọi năng lượng bằng một phần tư độ rọi năng lượng của chấm giữa. Số chu kì trên một đơn vị độ dài ngang qua mặt nạ là **tần số không gian** của mặt nạ. Tần số này đo bằng $\mathrm{m^{-1}}$, hoặc bằng vạch trên milimét. Mặt nạ cosin có tần số không gian $f_x = 1/d$, và @eq:fop-frequencies gửi ánh sáng của mặt nạ tới
$$ \sin\theta = \lambda f_x . $$ {#eq:fop-angle}
Vậy biến đổi Fourier tách mặt nạ thành các sóng phẳng nghiêng, mỗi sóng ứng với một tần số không gian. Trường xa xếp chúng theo góc. Chi tiết thô có tần số không gian thấp và gửi ánh sáng tới gần trục. Chi tiết mảnh có tần số không gian cao và gửi ánh sáng ra xa.

Một cách tử vạch, với phần hở và phần tối rộng bằng nhau, không phải là hàm cosin. Giống như sóng vuông theo thời gian, hệ số truyền qua của cách tử vạch là tổng của các hàm cosin (F3, Chương 14, @eq:fsr-square-series). Tần số không gian của chúng là $1/d$, $3/d$, $5/d$ và cứ thế. Nên cách tử tạo ra nhiều chấm hơn, ở các bậc 0, $\pm 1$, $\pm 3$ và cứ thế (@fig:fop-gratings). Các chấm thứ nhất có độ rọi năng lượng bằng 0,405 lần chấm giữa, và các chấm thứ ba bằng 0,045 lần. Các bậc chẵn vắng mặt, và @sec:fop-convolution cho thấy vì sao.

::: figure fig:fop-gratings {fig=e3-11-gratings width=1}
Hai cách tử có chu kì $d$, và các chấm sáng của chúng trong trường xa, tính toán. (a) Một cách tử có hệ số truyền qua thay đổi theo hàm cosin, và ba chấm sáng mà cách tử tạo ra. Mỗi chấm bên có độ rọi năng lượng bằng một phần tư chấm giữa. (b) Một cách tử vạch, với phần hở và phần tối rộng bằng nhau, và các chấm ở các bậc 0, $\pm 1$, $\pm 3$ và $\pm 5$. Độ rọi năng lượng của chúng bằng 1; 0,405; 0,045 và 0,016 lần chấm giữa. Các bậc chẵn vắng mặt.
:::

::: example ex:fop-grating-angle (Các chấm sáng của một cách tử)
Một phim dương bản mang cách tử 100 vạch trên milimét. Ánh sáng đỏ \qty{650}{nm} chiếu vuông góc vào nó. Tìm tần số không gian của cách tử, góc của các chấm thứ nhất, và khoảng cách từ chúng tới chấm giữa trên bức tường cách \qty{2.0}{m}.

*Ước lượng.* Các vạch cách nhau \qty{10}{\micro m}, khoảng 15 bước sóng. Chương 1 cho độ loe khoảng $\lambda/d$, ở đây là 0,065 rad. Ở \qty{2.0}{m}, độ loe này vào khoảng \qty{130}{mm}.

*Lời giải.* Tần số không gian là $f_x = \qty{100}{mm^{-1}} = \qty{1.0e5}{m^{-1}}$. Theo @eq:fop-angle,
$$ \sin\theta = 650 \times 10^{-9}\,\mathrm{m} \times 1.0 \times 10^5\,\mathrm{m^{-1}} = 0.065 , $$
nên $\theta = 3{,}73^\circ$. Trên tường, chấm thứ nhất nằm ở $X = L\tan\theta = 2{,}0\,\mathrm{m} \times \tan 3{,}73^\circ = \qty{130}{mm}$ tính từ chấm giữa.

*Kiểm tra.* @eq:fop-wall cũng cho $X = \lambda L f_x = \qty{130}{mm}$. Phép gần đúng góc nhỏ trong phương trình này lệch khỏi đáp số chính xác một lượng $1/\cos\theta - 1$, ở đây là 0,2 phần trăm.
:::

## Khe, hình chữ nhật và hình tròn

Biến đổi Fourier cho các ảnh nhiễu xạ của Chương 10 chỉ trong vài dòng. Một khe rộng $a$ có $t = 1$ khi $|x'| < a/2$. Biến đổi Fourier một chiều của khe là
$$ T(f_x) = \int_{-a/2}^{a/2} e^{i2\pi f_x x'}\,\mathrm{d}x' = a\,\frac{\sin(\pi a f_x)}{\pi a f_x} . $$ {#eq:fop-slit}
Với $f_x = \sin\theta/\lambda$, góc $\pi a f_x$ chính là $\beta$ của @eq:dif-slit, và $|T|^2$ là ảnh nhiễu xạ của một khe. Điểm không đầu tiên nằm ở $f_x = 1/a$.

Một hình chữ nhật rộng $a_x$ và cao $a_y$ có $t = 1$ ở chỗ có cả $|x'| < a_x/2$ lẫn $|y'| < a_y/2$. Tích phân cho hình chữ nhật tách thành tích của hai tích phân khe, như ở @eq:dif-rectangle. Một lỗ tròn đường kính $D$ có biến đổi Fourier chỉ phụ thuộc vào khoảng cách $f_r = \sqrt{f_x^2 + f_y^2}$ tới tâm của ảnh nhiễu xạ:
$$ T(f_r) = \frac{\pi D^2}{4}\,\frac{2J_1(\pi D f_r)}{\pi D f_r} . $$ {#eq:fop-circle}
Bình phương của $T$ là ảnh nhiễu xạ Airy của @sec:dif-circle, với vòng tối đầu tiên ở $f_r = 1{,}22/D$. Trong mỗi trường hợp, giá trị ở tâm $T(0, 0)$ là diện tích của lỗ mở. Biến đổi Fourier ở tần số không cộng toàn bộ ánh sáng mà mặt nạ cho đi qua. @fig:fop-apertures đặt bốn lỗ mở cạnh ảnh nhiễu xạ của chúng.

::: figure fig:fop-apertures {fig=e3-11-apertures width=1 interactive=fop-transform}
Bốn lỗ mở và ảnh nhiễu xạ ở xa của chúng, tính toán và tô bóng theo thang logarit. (a) Một hình vuông rộng \qty{0.10}{mm}. (b) Một lỗ tròn đường kính \qty{0.10}{mm}. (c) Một tam giác đều cạnh \qty{0.10}{mm}. (d) Hai lỗ tròn đường kính \qty{0.05}{mm}, có tâm cách nhau \qty{0.15}{mm}. Mỗi ảnh nhiễu xạ được vẽ theo $f_x$ và $f_y$, từ $-40$ tới \qty{40}{mm^{-1}}. Trong hình động, hãy vẽ lỗ mở của riêng bạn và xem ảnh nhiễu xạ thay đổi theo.
:::

## Ba quy tắc để đọc ảnh nhiễu xạ

Có phải tính một tích phân cho mọi ảnh nhiễu xạ không? Thường thì không, vì ba quy tắc suy ra ngay từ @eq:fop-transform. Thứ nhất, dịch mặt nạ sang ngang một đoạn $x_0$. Hệ số truyền qua mới là $t(x' - x_0)$. Đặt $u = x' - x_0$ trong tích phân, để $x' = u + x_0$:
$$ \int t(x' - x_0)\,e^{i2\pi f_x x'}\,\mathrm{d}x' = e^{i2\pi f_x x_0}\int t(u)\,e^{i2\pi f_x u}\,\mathrm{d}u = e^{i2\pi f_x x_0}\,T(f_x) . $$ {#eq:fop-shift}
Phasor đứng trước có độ dài 1. Nên độ rọi năng lượng $|T|^2$ giữ nguyên khi mặt nạ dịch đi, miễn là chùm tia vẫn phủ kín nó. Ảnh nhiễu xạ cho biết hình dạng của lỗ mở, không cho biết vị trí của lỗ.

Thứ hai, làm mặt nạ rộng gấp $s$ lần, để hệ số truyền qua thành $t(x'/s)$. Đặt $u = x'/s$, và cùng các bước đó cho $s\,T(sf_x)$. Ảnh nhiễu xạ hẹp đi $s$ lần, và tâm sáng gấp $s^2$ lần. Khe rộng gấp đôi cho vân hẹp bằng một nửa, như @fig:dif-slit-widths đã cho thấy.

Thứ ba, cho $t$ là số thực. Khi đó biến đổi Fourier tại $(-f_x, -f_y)$ là liên hợp phức của biến đổi Fourier tại $(f_x, f_y)$. Lí do là hai hàm mũ liên hợp với nhau. Hai giá trị có cùng độ dài. Nên mặt nạ thực cho ảnh nhiễu xạ trông như cũ sau nửa vòng quay quanh tâm. Đây cũng là lí do dấu ở số mũ không làm đổi độ rọi năng lượng. Tam giác của @fig:fop-apertures không có tính đối xứng này. Nhưng ảnh nhiễu xạ của tam giác thì có, và ba cạnh cho sáu nhánh.

::: check chk:fop-transform
1. Một cách tử có 250 vạch trên milimét. Tìm tần số không gian của cách tử theo $\mathrm{m^{-1}}$, và góc của các chấm thứ nhất trong ánh sáng lục \qty{532}{nm}.
2. Một bức tường cách mặt nạ \qty{1.5}{m} được chiếu bằng ánh sáng \qty{600}{nm}. Tần số không gian nào của mặt nạ gửi ánh sáng tới điểm $X = \qty{12}{mm}$?
3. Vì sao ảnh nhiễu xạ của khe giữ nguyên khi khe dịch sang ngang \qty{1}{mm} trong một chùm tia rộng?
4. Một lỗ mở có $t = 1$ ở trong và $t = 0$ ở ngoài, và biến đổi Fourier của lỗ tại $f_x = f_y = 0$ bằng \qty{0.020}{mm^2}. Con số này cho bạn biết điều gì?
:::
