---
title: Dãy lỗ và cách tử
source: content/E3-optics/11-fourier-optics/03-fop-convolution.md
source_hash: "2c699eb6"
translator: agent
reviewed_by: ""
---

Cách tử là một khe lặp lại nhiều lần. Lưới là một lỗ vuông lặp lại theo hai hướng, và một hàng lỗ là một lỗ lặp lại dọc theo một đường. Có phải tính lại tổng cho ảnh nhiễu xạ của từng thứ không? Không. Mặt nạ gồm các bản sao có biến đổi Fourier là tích của hai biến đổi Fourier đơn giản hơn. Mục này dùng định lí tích chập để cho thấy vì sao. Rồi mục áp dụng định lí cho hai khe, cho cách tử, cho chùm tia có độ rộng hữu hạn và cho lưới.

## Bản sao và tích chập

Gọi $t_1(x')$ là hệ số truyền qua của một lỗ mở, chẳng hạn một khe. Gọi $h(x')$ là một hàng xung hẹp, mỗi xung có diện tích 1, đặt ở những chỗ có bản sao. Xung loại này là hàm delta của F4, Chương 4. Tích chập của $t_1$ và $h$ là
$$ (t_1 * h)(x') = \int t_1(u)\,h(x' - u)\,\mathrm{d}u . $$ {#eq:fop-convolution}
Trước hết lấy một xung, tại $x' = x_0$. Khi đó $h(x' - u)$ bằng không trừ chỗ $u = x' - x_0$, và tích phân lấy ra $t_1(x' - x_0)$. Đây là một bản sao của lỗ mở, dịch tới $x_0$. Nên một hàng xung cho một hàng bản sao, mỗi bản sao ở một xung. Mặt nạ gồm các bản sao là tích chập của một lỗ mở với hàng xung (@fig:fop-convolution).

Giờ lấy biến đổi Fourier của tích chập:
$$ \int (t_1 * h)(x')\,e^{i2\pi f_x x'}\,\mathrm{d}x' = \iint t_1(u)\,h(x' - u)\,e^{i2\pi f_x x'}\,\mathrm{d}u\,\mathrm{d}x' . $$
Với mỗi $u$, đặt $v = x' - u$. Khi đó $e^{i2\pi f_x x'} = e^{i2\pi f_x u}\,e^{i2\pi f_x v}$, và $\mathrm{d}x' = \mathrm{d}v$. Tích phân kép tách thành hai tích phân đơn:
$$ \int t_1(u)\,e^{i2\pi f_x u}\,\mathrm{d}u \int h(v)\,e^{i2\pi f_x v}\,\mathrm{d}v = T_1(f_x)\,H(f_x) . $$ {#eq:fop-convolution-theorem}
Biến đổi Fourier của một tích chập là tích của hai biến đổi Fourier. Đây là định lí tích chập (F4, Chương 3, @eq:ftr-convolution-rule). Với mặt nạ gồm các bản sao, định lí cho biết điều sau. Ảnh nhiễu xạ của các bản sao bằng ảnh nhiễu xạ của một lỗ mở nhân với ảnh nhiễu xạ của các xung.

## Hai khe

Hai khe rộng $a$, có tâm cách nhau $d$, là tích chập của một khe với hai xung tại $x' = \pm d/2$. Theo @eq:fop-shift, mỗi xung có biến đổi Fourier $e^{\pm i\pi d f_x}$. Tổng của chúng là
$$ H(f_x) = e^{i\pi d f_x} + e^{-i\pi d f_x} = 2\cos(\pi d f_x) . $$
Biến đổi Fourier của một khe là @eq:fop-slit. Nhân hai biến đổi với nhau, rồi bình phương tích, để tìm ảnh nhiễu xạ
$$ I = I_0\cos^2(\pi d f_x)\left(\frac{\sin(\pi a f_x)}{\pi a f_x}\right)^2 . $$ {#eq:fop-two-slits}
Ở đây $I_0$ là độ rọi năng lượng ở tâm. Bình phương cosin cho các vân của hai khe hẹp ở Chương 7 (@eq:ifr-young). Thừa số thứ hai là ảnh nhiễu xạ của một khe ở Chương 10, đóng vai trò đường bao. Các vân có đỉnh ở chỗ $f_x = m/d$, còn đường bao có các điểm không ở chỗ $f_x = m/a$.

::: figure fig:fop-convolution {fig=e3-11-convolution width=1}
Hai khe dưới dạng tích chập, với các khe rộng \qty{0.05}{mm} có tâm cách nhau \qty{0.25}{mm}. (a) Một khe, hai xung hẹp cách nhau \qty{0.25}{mm}, và tích chập của chúng là hai khe. (b) Các biến đổi Fourier theo $f_x$: ảnh nhiễu xạ của khe $T_1$, hàm cosin $H$ của hai xung, và tích của chúng. (c) Độ rọi năng lượng $|T_1H|^2$ theo đơn vị là giá trị ở tâm, với đường bao của một khe vẽ nét đứt. Các bậc $\pm 5$ rơi vào các điểm không của đường bao, tại $f_x = \pm\qty{20}{mm^{-1}}$.
:::

::: example ex:fop-two-slits (Hai khe rộng 0,05 mm)
Hai khe rộng \qty{0.05}{mm}, có tâm cách nhau \qty{0.25}{mm}, được chiếu bằng ánh sáng đỏ \qty{650}{nm}. Mô tả ảnh nhiễu xạ trên bức tường cách \qty{2.0}{m}. Tìm khoảng cách giữa các vân, độ rộng của vân sáng giữa của đường bao, và số vân sáng nằm trong đó.

*Ước lượng.* Khoảng cách giữa hai khe gấp năm lần độ rộng của khe. Nên khoảng năm vân sẽ nằm vừa giữa tâm và điểm không đầu tiên của đường bao.

*Lời giải.* Trên tường $f_x = X/(\lambda L)$, theo @eq:fop-wall. Đỉnh của các vân nằm ở $f_x = m/d$, tức là ở $X = m\lambda L/d$. Nên
$$ \frac{\lambda L}{d} = \frac{650 \times 10^{-9}\,\mathrm{m} \times 2.0\,\mathrm{m}}{0.25 \times 10^{-3}\,\mathrm{m}} = \qty{5.2}{mm} $$
là khoảng cách giữa hai vân kề nhau. Đường bao có các điểm không đầu tiên ở $X = \pm\lambda L/a = \pm\qty{26}{mm}$, nên vân sáng giữa của đường bao rộng \qty{52}{mm}. Vân thứ năm lẽ ra nằm ở $5 \times \qty{5.2}{mm} = \qty{26}{mm}$, trên điểm không của đường bao, nên vân này vắng mặt. Vân sáng giữa chứa các vân từ $m = -4$ tới $m = 4$, tổng cộng chín vân.

*Kiểm tra.* Vân thứ tư có $\pi a f_x = 4\pi/5$, ở đó đường bao bằng $(\sin 0{,}8\pi/0{,}8\pi)^2 = 0{,}055$. Vân này mờ, nhưng vẫn có mặt. Mọi bậc $m$ là bội của $d/a = 5$ đều vắng mặt.
:::

## Nhiều khe

Một cách tử gồm $N$ khe, mỗi khe cách khe kế tiếp một khoảng $d$, là tích chập của một khe với $N$ xung tại $x' = 0, d, 2d, \ldots, (N - 1)d$. Các xung có biến đổi Fourier
$$ H(f_x) = \sum_{n=0}^{N-1} e^{i2\pi n d f_x} = \frac{e^{i2\pi N d f_x} - 1}{e^{i2\pi d f_x} - 1} , $$
vì tổng là một cấp số nhân với công bội $e^{i2\pi d f_x}$. Với mọi góc $\phi$, độ dài $|e^{i\phi} - 1|$ bằng $2|\sin(\phi/2)|$. Nên độ dài của $H$ là
$$ |H(f_x)| = \left|\frac{\sin(N\pi d f_x)}{\sin(\pi d f_x)}\right| . $$ {#eq:fop-n-slits}
Ở chỗ $f_x = m/d$, mọi xung cộng vào nhau cùng pha, và $|H| = N$. Đó là các bậc, với độ rọi năng lượng gấp $N^2$ lần của một khe. Giữa hai bậc, $|H|$ có $N - 1$ điểm không, và điểm không đầu tiên cách bậc một khoảng $1/(Nd)$. Nên các chấm sáng của cách tử vẫn ở chỗ các vân của hai khe, nhưng hẹp dần khi $N$ tăng (@fig:fop-n-slits). Giữa chúng có các đỉnh yếu, $N - 2$ đỉnh trong mỗi khoảng. Chương 12 dùng các bậc sắc nét này để tách ánh sáng thành các màu.

::: figure fig:fop-n-slits {fig=e3-11-n-slits width=1}
Ảnh nhiễu xạ của $N$ khe rộng \qty{0.05}{mm}, có tâm cách nhau \qty{0.25}{mm}, theo $f_x$, với (a) $N = 2$, (b) $N = 5$ và (c) $N = 20$. Mỗi đường cong tính theo đơn vị là giá trị ở tâm, bằng $N^2$ lần giá trị của một khe. Các bậc vẫn ở các bội của \qty{4}{mm^{-1}}, và hẹp dần khi $N$ tăng. Đường bao của một khe vẽ nét đứt.
:::

Cùng tích đó giải thích các chấm của cách tử vạch trong @fig:fop-gratings. Các khe của cách tử này rộng nửa chu kì, $a = d/2$. Khi đó đường bao có các điểm không tại $f_x = 2/d$, $4/d$ và cứ thế, trên mọi bậc chẵn. Nên các chấm chẵn vắng mặt.

## Chùm tia có độ rộng hữu hạn

Cách tử thật được chiếu bằng một chùm tia có độ rộng hữu hạn. Trường sau cách tử là hệ số truyền qua của cách tử nhân với phân bố $g(x')$ của chùm tia. Đây là một tích, không phải tích chập. Định lí tích chập cũng đúng theo chiều ngược lại: biến đổi Fourier của một tích là tích chập của hai biến đổi Fourier (F4, Chương 3, @sec:ftr-rules). Nên mỗi chấm của cách tử trải ra thành một bản sao của biến đổi Fourier của chùm tia. Chùm tia rộng có biến đổi Fourier hẹp, và cho các chấm sắc nét.

Chùm tia laser có phân bố Gauss, $g(x') = e^{-x'^2/w^2}$. Ở đây $w$ là bán kính tại đó độ rọi năng lượng giảm tới $1/e^2$ giá trị trên trục. Biến đổi Fourier của hàm Gauss lại là một hàm Gauss (F4, Chương 3, @eq:ftr-gaussian):
$$ G(f_x) = \sqrt{\pi}\,w\,e^{-\pi^2 w^2 f_x^2} . $$ {#eq:fop-gaussian}
Độ rọi năng lượng $|G|^2$ giảm tới $1/e^2$ giá trị đỉnh ở chỗ $2\pi^2 w^2 f_x^2 = 2$, tức là tại $f_x = 1/(\pi w)$. Trong mặt phẳng tiêu của thấu kính, @eq:fop-scale biến giá trị này thành bán kính
$$ X_w = \frac{\lambda f}{\pi w} . $$ {#eq:fop-beam-spot}
Chùm tia càng rộng thì vết sáng càng nhỏ. Tích của hai bán kính, $wX_w = \lambda f/\pi$, do thấu kính và ánh sáng quyết định. Một chùm tia bán kính \qty{0.5}{mm} qua một thấu kính \qty{200}{mm}, trong ánh sáng \qty{650}{nm}, cho
$$ X_w = \frac{650 \times 10^{-9}\,\mathrm{m} \times 0.200\,\mathrm{m}}{\pi \times 0.5 \times 10^{-3}\,\mathrm{m}} = \qty{83}{\micro m} . $$
Các chấm của @ex:fop-lens-scale cách nhau \qty{13}{mm}, nên các vết sáng của chùm tia nằm cách xa nhau (@fig:fop-gaussian).

::: figure fig:fop-gaussian {fig=e3-11-gaussian width=1}
(a) Trường của hai chùm tia Gauss theo bề ngang, với các bán kính $w = \qty{0.5}{mm}$ và $w = \qty{1.0}{mm}$. (b) Độ rọi năng lượng của chúng trong mặt phẳng tiêu của một thấu kính \qty{200}{mm}, trong ánh sáng đỏ \qty{650}{nm}. Mỗi đường tính theo đơn vị là đỉnh riêng. Các bán kính tại $1/e^2$ là 83 và \qty{41}{\micro m}. Chùm tia rộng hơn cho vết sáng hẹp hơn.
:::

## Lưới

Lưới là một cách tử theo hai hướng. Các ô vuông hở cạnh $a$ lặp lại với chu kì $d$ dọc theo $x'$ và dọc theo $y'$. Nên lưới là tích chập của một lỗ vuông với một mạng vuông gồm các xung. Trong hai chiều, định lí tích chập đúng như trong một chiều. Mạng xung biến thành một mạng đỉnh sắc nét tại $f_x = m/d$ và $f_y = n/d$, với $m$ và $n$ là các số nguyên. Lỗ vuông cho đường bao, là tích của hai ảnh nhiễu xạ khe. Nên mặt phẳng tiêu cho thấy một mạng vuông gồm các chấm sáng, mờ dần khi ra xa tâm (@fig:fop-mesh). Với lưới ở đầu chương, $d = \qty{0.10}{mm}$ và $f = \qty{200}{mm}$. Nên trong ánh sáng đỏ, các chấm cách nhau $\lambda f/d = \qty{1.3}{mm}$.

::: figure fig:fop-mesh {fig=e3-11-mesh width=1}
Lưới dưới dạng tích chập, tính toán. (a) Một lỗ vuông rộng \qty{0.07}{mm}. (b) Một mạng vuông gồm các xung hẹp cách nhau \qty{0.10}{mm}. (c) Lưới, là tích chập của hai thứ trên. Bên dưới mỗi hình là ảnh nhiễu xạ trong mặt phẳng tiêu của một thấu kính \qty{200}{mm} trong ánh sáng đỏ \qty{650}{nm}, tô bóng theo thang logarit. (d) Ảnh nhiễu xạ của một lỗ, với các điểm không đầu tiên cách tâm \qty{1.86}{mm}. (e) Một mạng chấm sáng cách nhau \qty{1.3}{mm}. (f) Tích của chúng, là ảnh nhiễu xạ của lưới.
:::

Giờ khe hở của @fig:fop-opening đã có ý nghĩa. Hàng chấm giữa có $f_y = 0$. Hàng này mang các tần số không gian dọc theo $x'$, nhưng không mang tần số nào dọc theo $y'$. Khi chỉ hàng đó đi qua, ảnh chỉ có thể thay đổi dọc theo $x'$. Ảnh đó là một tập các vạch dọc. @sec:fop-4f dựng ảnh từ một tập chấm được chọn theo cách này.

::: check chk:fop-convolution
1. Hai khe, mỗi khe rộng \qty{0.10}{mm}, có tâm cách nhau \qty{0.30}{mm}. Những bậc nào vắng mặt trong ảnh nhiễu xạ của chúng?
2. Một cách tử 50 khe được chiếu trên toàn bộ bề rộng. Giữa hai bậc kề nhau có bao nhiêu điểm không, và bao nhiêu đỉnh yếu?
3. Một chùm tia laser bán kính \qty{1.0}{mm} đi qua một thấu kính \qty{100}{mm}, trong ánh sáng \qty{532}{nm}. Tìm bán kính của vết sáng trong mặt phẳng tiêu.
4. Vì sao chùm tia rộng hơn chiếu lên cách tử lại cho các chấm sắc nét hơn?
:::
