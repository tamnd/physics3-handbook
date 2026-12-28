---
title: Tóm tắt
source: content/E3-optics/11-fourier-optics/summary.md
source_hash: "6057d459"
translator: agent
reviewed_by: ""
---

- Một lưới có các vạch cách nhau \qty{0.10}{mm} đặt trong ánh sáng đỏ \qty{650}{nm}. Trong mặt phẳng tiêu của một thấu kính \qty{200}{mm}, lưới cho một mạng vuông gồm các chấm sáng cách nhau \qty{1.3}{mm}. Một khe hở chỉ cho hàng giữa đi qua sẽ xóa các vạch ngang khỏi ảnh.
- Ngay sau một mặt nạ mỏng, trường bằng sóng tới nhân với hệ số truyền qua $t(x', y')$. Khe có $t = 1$ hoặc 0, phim dương bản có các giá trị ở giữa. Một tấm trong có chỗ gồ lên có $|t| = 1$ với pha thay đổi.
- Trường xa của mọi mặt nạ là $E = C\,T(f_x, f_y)$, trong đó $T = \iint t\,e^{i2\pi(f_x x' + f_y y')}\,\mathrm{d}x'\,\mathrm{d}y'$ là biến đổi Fourier của hệ số truyền qua. Độ rọi năng lượng tỉ lệ với $|T|^2$.
- Các biến là các tần số không gian $f_x = \sin\theta_x/\lambda$ và $f_y = \sin\theta_y/\lambda$. Trên bức tường ở khoảng cách $L$, $f_x = X/(\lambda L)$.
- Mặt nạ có hệ số truyền qua là hàm cosin chu kì $d$ phát ra ba sóng phẳng, thẳng phía trước và tại $\sin\theta = \pm\lambda/d$. Mỗi chấm bên có độ rọi năng lượng bằng một phần tư chấm giữa.
- Biến đổi Fourier tách mặt nạ thành các sóng phẳng nghiêng, mỗi sóng ứng với một tần số không gian. Chi tiết thô gửi ánh sáng tới gần trục, còn chi tiết mảnh gửi ra xa.
- Cách tử vạch, với phần hở và phần tối rộng bằng nhau, cho các bậc 0, $\pm 1$, $\pm 3$ và cứ thế. Độ rọi năng lượng của chúng bằng 1; 0,405 và 0,045 lần chấm giữa. Cách tử 100 vạch trên milimét trong ánh sáng đỏ gửi các chấm thứ nhất ra ở góc $3{,}73^\circ$.
- Khe rộng $a$ có $T = a\sin(\pi a f_x)/(\pi a f_x)$, với điểm không đầu tiên tại $f_x = 1/a$. Lỗ tròn đường kính $D$ cho ảnh nhiễu xạ Airy, với vòng tối đầu tiên tại $f_r = 1{,}22/D$. Ở tâm, $T$ bằng diện tích của lỗ mở.
- Mặt nạ dịch sang ngang một đoạn $x_0$ có biến đổi Fourier nhân thêm $e^{i2\pi f_x x_0}$, nên độ rọi năng lượng giữ nguyên. Mặt nạ rộng gấp $s$ lần cho ảnh nhiễu xạ hẹp đi $s$ lần. Mặt nạ thực cho ảnh nhiễu xạ trông như cũ sau nửa vòng quay.
- Thấu kính mỏng nhân trường với $t_\mathrm{L} = e^{ik\rho^2/(2f)}$. Thủy tinh làm quang trình ở mép ngắn đi $\rho^2/(2f)$, bù cho đường đi dài hơn từ mép tới tiêu điểm.
- Khi mặt nạ áp sát thấu kính, mặt phẳng tiêu chứa $E = C\,e^{-ikX^2/(2f)}\,T(X/\lambda f)$. Độ rọi năng lượng ở đó là ảnh nhiễu xạ ở xa, với $f$ thay cho $L$. Pha cong biến mất khi mặt nạ nằm trong mặt phẳng tiêu trước.
- Tần số không gian $f_x$ tới vị trí $X = \lambda f f_x$. Sau thấu kính \qty{200}{mm}, cách tử 100 vạch trên milimét đặt các chấm thứ nhất cách trục \qty{13.0}{mm} trong ánh sáng đỏ. Trong ánh sáng lục \qty{532}{nm}, chúng cách trục \qty{10.6}{mm}.
- Các chấm trong mặt phẳng tiêu đứng yên khi cách tử dịch sang ngang hoặc dọc theo trục. Mỗi chấm là một tần số không gian của cả cách tử, không phải ảnh của một khe.
- Mặt nạ gồm các bản sao của một lỗ mở là tích chập của lỗ mở với một hàng xung hẹp. Theo định lí tích chập, biến đổi Fourier của mặt nạ là tích $T_1H$.
- Hai khe cho $I = I_0\cos^2(\pi d f_x)[\sin(\pi a f_x)/(\pi a f_x)]^2$. Các vân nằm tại $f_x = m/d$ dưới đường bao của một khe. Bậc nào rơi vào điểm không của đường bao thì vắng mặt.
- $N$ khe cho $|H| = |\sin(N\pi d f_x)/\sin(\pi d f_x)|$. Các bậc vẫn ở $f_x = m/d$, với độ rọi năng lượng gấp $N^2$ lần của một khe. Các điểm không đầu tiên cách bậc $1/(Nd)$, và mỗi khoảng giữa hai bậc có $N - 2$ đỉnh yếu.
- Chùm tia hữu hạn nhân với cách tử, nên mỗi chấm thành một bản sao của biến đổi Fourier của chùm tia. Chùm tia Gauss bán kính $w$ cho vết sáng bán kính $X_w = \lambda f/(\pi w)$. Với $w = \qty{0.5}{mm}$ và $f = \qty{200}{mm}$ trong ánh sáng đỏ, bán kính này là \qty{83}{\micro m}.
- Lưới là tích chập của một lỗ vuông với một mạng vuông gồm các xung. Ảnh nhiễu xạ của lưới là một mạng chấm tại $f_x = m/d$ và $f_y = n/d$, dưới ảnh nhiễu xạ của một lỗ. Hàng giữa chỉ mang các tần số không gian dọc theo $x'$, nên nó dựng ảnh gồm các vạch dọc.
- Trong hệ 4f, mặt nạ đặt trong mặt phẳng tiêu trước của thấu kính tiêu cự $f_1$. Tiếp theo là thấu kính thứ hai tiêu cự $f_2$. Màn cho thấy $E(x) \propto t(-f_1 x/f_2)$, tức ảnh lộn ngược và lớn gấp $f_2/f_1$ lần.
- Mặt phẳng giữa hai thấu kính là mặt phẳng Fourier. Tấm bìa đặt ở đó, với hệ số truyền qua $t_\mathrm{F}$, gán trọng số cho mỗi tần số không gian của ảnh. Đây là lọc không gian.
- Lỗ tròn đường kính $D$ trong mặt phẳng Fourier cho qua các tần số không gian tới $f_\mathrm{c} = D/(2\lambda f_1)$. Với $f_1 = \qty{200}{mm}$ trong ánh sáng đỏ, lỗ rộng \qty{3.0}{mm} giữ chu kì của lưới. Lỗ rộng \qty{2.0}{mm} xóa hẳn chu kì ấy. Chấm tối nhỏ làm điều ngược lại, và chỉ để lại các mép.
- Lỗ kim ở tiêu điểm của chùm tia laser cho qua chùm tia trơn và chặn các gợn mịn. Chùm tia bán kính \qty{0.50}{mm} sau thấu kính \qty{50}{mm} cho vết sáng \qty{20.7}{\micro m}. Lỗ kim rộng \qty{60}{\micro m} cho qua 0,985 chùm tia.
- Theo lí thuyết của Abbe, vật kính chỉ tạo ảnh từ các bậc mà nó hứng được. Cách tử cần bậc 0 và một bậc một ở trong nón. Vậy ánh sáng dọc trục cho thấy các chu kì nhỏ tới $d_\mathrm{min} = \lambda/\mathrm{NA}$, còn ánh sáng xiên tới $\lambda/(2\,\mathrm{NA})$. Với $\mathrm{NA} = 0{,}65$ trong ánh sáng lục, các giá trị này là \qty{846}{nm} và \qty{423}{nm}.
- Trong ánh sáng không kết hợp, thấu kính giữ chu kì của các vạch. Thấu kính làm giảm độ tương phản $\mathcal{V} = (I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$ theo thừa số $M$, là hàm truyền điều biến. Với đồng tử tròn không có khuyết tật, $M$ là phần chồng lên giữa đồng tử và bản sao của đồng tử dịch đi $\Delta\rho = \lambda f f_x$.
- Tần số cắt của hàm truyền là $f_\mathrm{c} = 1/(\lambda N)$, trong đó $N$ là số f. Giá trị này gấp đôi tần số cắt của laser qua cùng lỗ. Camera điện thoại ở f/1,8 đạt tới \qty{1010}{mm^{-1}} trong ánh sáng lục. Nó truyền $M = 0{,}56$ ở tần số \qty{355}{mm^{-1}} mà các điểm ảnh ghi được.
- Ảnh chụp ảnh nhiễu xạ bằng điện thoại kiểm tra được $|T|^2$. Đổi giá trị $p$ của mỗi điểm ảnh ra độ rọi năng lượng bằng $(p/255)^{2{,}2}$. Khi đó các đỉnh bên của khe đạt gần 0,047; 0,017 và 0,008 lần vân giữa, như dự đoán.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda$ | bước sóng của ánh sáng | @sec:fop-transform |
| $t$ | hệ số truyền qua của mặt nạ | @sec:fop-transform |
| $x'$ | vị trí ngang qua mặt nạ, sang bên | @sec:fop-transform |
| $y'$ | vị trí ngang qua mặt nạ, lên trên | @sec:fop-transform |
| $\theta_x$ | góc sang bên của một điểm ở xa | @sec:fop-transform |
| $\theta_y$ | góc lên trên của một điểm ở xa | @sec:fop-transform |
| $k$ | số sóng, $2\pi/\lambda$ | @sec:fop-transform |
| $E$ | trường ở xa, hoặc trong mặt phẳng tiêu của thấu kính | @sec:fop-transform |
| $C$ | thừa số hằng số của trường xa | @sec:fop-transform |
| $f_x$ | tần số không gian sang bên, $\sin\theta_x/\lambda$ | @sec:fop-transform |
| $f_y$ | tần số không gian lên trên, $\sin\theta_y/\lambda$ | @sec:fop-transform |
| $T$ | biến đổi Fourier của hệ số truyền qua của mặt nạ | @sec:fop-transform |
| $L$ | khoảng cách từ mặt nạ tới bức tường | @sec:fop-transform |
| $X$ | khoảng cách từ trục sang bên, trên tường hoặc trong mặt phẳng tiêu | @sec:fop-transform |
| $Y$ | khoảng cách từ trục lên trên, trên tường | @sec:fop-transform |
| $d$ | chu kì của cách tử, hoặc khoảng cách giữa tâm của hai khe | @sec:fop-transform |
| $\theta$ | góc của sóng phẳng, hoặc của điểm ở xa, so với trục | @sec:fop-transform |
| $a$ | độ rộng của khe, hoặc cạnh của lỗ vuông | @sec:fop-transform |
| $a_x$ | độ rộng của lỗ chữ nhật | @sec:fop-transform |
| $a_y$ | chiều cao của lỗ chữ nhật | @sec:fop-transform |
| $D$ | đường kính của lỗ tròn, của màn chắn sáng hoặc của đồng tử | @sec:fop-transform |
| $f_r$ | tần số không gian tính từ tâm của ảnh nhiễu xạ, $\sqrt{f_x^2 + f_y^2}$ | @sec:fop-transform |
| $J_1$ | hàm Bessel bậc một | @sec:fop-transform |
| $x_0$ | đoạn mà mặt nạ dịch sang ngang | @sec:fop-transform |
| $s$ | hệ số mà mặt nạ được làm rộng ra | @sec:fop-transform |
| $b$ | nửa độ rộng của mặt nạ | @sec:fop-lens |
| $f$ | tiêu cự của thấu kính | @sec:fop-lens |
| $\rho$ | khoảng cách tới trục của thấu kính hoặc của chùm tia | @sec:fop-lens |
| $\Delta$ | bề dày của thấu kính ở khoảng cách $\rho$ tới trục | @sec:fop-lens |
| $\Delta_0$ | bề dày của thấu kính trên trục | @sec:fop-lens |
| $n$ | chiết suất, hoặc bậc theo chiều lên trên của một chấm của lưới | @sec:fop-lens |
| $R$ | bán kính của một mặt cong của thấu kính | @sec:fop-lens |
| $R_1$ | bán kính của mặt thứ nhất của thấu kính | @sec:fop-lens |
| $R_2$ | bán kính của mặt thứ hai của thấu kính | @sec:fop-lens |
| $\ell$ | một quang trình thêm vào | @sec:fop-lens |
| $t_\mathrm{L}$ | hệ số truyền qua của thấu kính mỏng | @sec:fop-lens |
| $r$ | khoảng cách từ một điểm của mặt nạ tới một điểm của mặt phẳng tiêu, hoặc bán kính của lỗ kim | @sec:fop-lens |
| $t_1$ | hệ số truyền qua của một lỗ mở trong mặt nạ gồm các bản sao | @sec:fop-convolution |
| $h$ | một hàng xung hẹp, mỗi xung ở vị trí của một bản sao | @sec:fop-convolution |
| $T_1$ | biến đổi Fourier của một lỗ mở | @sec:fop-convolution |
| $H$ | biến đổi Fourier của hàng xung | @sec:fop-convolution |
| $I$ | độ rọi năng lượng của ảnh nhiễu xạ | @sec:fop-convolution |
| $I_0$ | độ rọi năng lượng ở tâm của ảnh nhiễu xạ | @sec:fop-convolution |
| $m$ | bậc của một chấm hoặc của một vân | @sec:fop-convolution |
| $N$ | số khe của cách tử, hoặc số f của thấu kính | @sec:fop-convolution |
| $g$ | phân bố của chùm tia theo bề ngang | @sec:fop-convolution |
| $w$ | bán kính của chùm tia Gauss, nơi độ rọi năng lượng giảm tới $1/e^2$ | @sec:fop-convolution |
| $G$ | biến đổi Fourier của phân bố của chùm tia Gauss | @sec:fop-convolution |
| $X_w$ | bán kính vết sáng của chùm tia Gauss trong mặt phẳng tiêu | @sec:fop-convolution |
| $x$ | vị trí trên màn của hệ 4f, hoặc trong ảnh | @sec:fop-4f |
| $f_1$ | tiêu cự của thấu kính thứ nhất trong hệ 4f | @sec:fop-4f |
| $f_2$ | tiêu cự của thấu kính thứ hai trong hệ 4f | @sec:fop-4f |
| $t_\mathrm{F}$ | hệ số truyền qua của tấm bìa đặt ở mặt phẳng Fourier | @sec:fop-4f |
| $f_\mathrm{c}$ | tần số không gian cắt của bộ lọc hoặc của thấu kính | @sec:fop-4f |
| $\alpha$ | nửa góc ở đỉnh nón ánh sáng mà vật kính thu nhận | @sec:fop-imaging |
| $\mathrm{NA}$ | khẩu độ số của vật kính, $n\sin\alpha$ | @sec:fop-imaging |
| $d_\mathrm{min}$ | chu kì nhỏ nhất của cách tử mà vật kính còn cho thấy | @sec:fop-imaging |
| $\mathcal{V}$ | độ tương phản của các vạch | @sec:fop-imaging |
| $I_\mathrm{max}$ | độ rọi năng lượng lớn nhất của các vạch | @sec:fop-imaging |
| $I_\mathrm{min}$ | độ rọi năng lượng nhỏ nhất của các vạch | @sec:fop-imaging |
| $M$ | hàm truyền điều biến, phần độ tương phản mà thấu kính giữ lại | @sec:fop-imaging |
| $\Delta\rho$ | khoảng cách giữa hai điểm trên đồng tử của thấu kính | @sec:fop-imaging |
| $p$ | giá trị của một điểm ảnh trong ảnh chụp, từ 0 tới 255 | @sec:fop-milestone-lab |
