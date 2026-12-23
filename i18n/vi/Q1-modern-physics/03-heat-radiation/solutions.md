---
title: Lời giải
source: content/Q1-modern-physics/03-heat-radiation/solutions.md
source_hash: "ade228ff"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bbr-black-body
1. Hệ số hấp thụ là $1 - 0{,}30 = 0{,}70$, vì không có ánh sáng nào đi qua. Theo định luật Kirchhoff, hệ số phát xạ ở tần số đó cũng là 0,70.
2. Ánh sáng đi vào lỗ gặp lớp sơn xám nhiều lần trước khi nó có thể tìm lại được lỗ. Mỗi lần, lớp sơn hấp thụ một phần của nó. Chỉ ít ánh sáng đi ra, nên hệ số hấp thụ của lỗ gần bằng 1 (@eq:bbr-hole).
3. $B_\nu = \lambda^2B_\lambda/c$ với $\lambda = \qty{1}{\micro m}$, tức là $B_\lambda$ nhân với $\qty{3.34e-21}{m s}$.
:::

::: answer chk:bbr-stefan-wien
1. Công suất tăng $2^4 = 16$ lần. Bước sóng $\lambda_\mathrm{max}$ giảm còn một nửa.
2. $T = (M/\sigma)^{1/4} = \qty{364.4}{K}$, tức là $\qty{91}{°C}$.
3. Đỉnh của một đường cong phụ thuộc vào biến số. Trên một đơn vị tần số, cùng phổ đó có đỉnh tại $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times T$, tức là $\qty{339.3}{THz}$ với $\qty{5772}{K}$, hay ánh sáng $\qty{883}{nm}$. Thừa số $c/\lambda^2$ trong @eq:bbr-jacobian làm dịch đỉnh.
:::

::: answer chk:bbr-modes
1. Theo Rayleigh-Jeans, độ chói tăng theo $T$, không giới hạn. Theo Wien, nó tăng theo $\mathrm{e}^{-c_2/(\lambda T)}$, tiến về một giá trị cố định khi $T$ tăng.
2. Pin nhiệt điện ở $\qty{293}{K}$, và nó phát bức xạ ngược về vật đen. Số đọc là hiệu của hai độ chói, và hiệu này âm khi vật đen lạnh hơn pin nhiệt điện.
3. Rayleigh-Jeans khớp khi $x$ nhỏ: sai lệch dưới 10 phần trăm khi $x$ nhỏ hơn khoảng 0,19. Wien khớp khi $x$ lớn: sai lệch dưới 10 phần trăm khi $x$ lớn hơn khoảng 2,3.
:::

::: answer chk:bbr-planck
1. $1/(e - 1) = 0{,}582$.
2. Khi $x = hc/(\lambda k_\mathrm{B}T)$ nhỏ, $e^{x} - 1 \approx x$, nên $B_\lambda \approx (2hc^2/\lambda^5)(\lambda k_\mathrm{B}T/(hc)) = 2ck_\mathrm{B}T/\lambda^4$.
3. Thứ nhất là hằng số của định luật dịch chuyển Wien của Lummer và Pringsheim, $\lambda_\mathrm{max}T = \qty{0.294}{cm K}$. Thứ hai là hằng số $a$ của mật độ năng lượng của hốc, từ các phép đo của Kurlbaum.
:::

::: answer chk:bbr-integrals
1. Tăng 8 lần: $n$ tăng theo $T^3$ (@eq:bbr-photon-number).
2. Ở một $T$ cố định, $B_\lambda$ là một hằng số nhân với $x^5/(e^{x} - 1)$ và $B_\nu$ là một hằng số nhân với $x^3/(e^{x} - 1)$. Đạo hàm của $x^m/(e^{x} - 1)$ bằng 0 khi $m(e^{x} - 1) = xe^{x}$, hay $x = m(1 - e^{-x})$, với $m = 5$ hay 3.
3. $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$. Đơn vị là $\unit{J^4 K^-4}$ chia cho $\unit{J^3 s^3}$ và cho $\unit{m^2 s^-2}$, tức là $\unit{J s^-1 m^-2 K^-4}$, hay $\unit{W m^-2 K^-4}$.
:::

::: answer chk:bbr-cmb
1. Hiệu của hai phổ gần bằng nhau gần như không phụ thuộc vào sự hiệu chuẩn của đầu thu. Một phép đo chỉ riêng bầu trời sẽ cần độ nhạy tuyệt đối của đầu thu ở mỗi tần số, một đại lượng khó biết chính xác.
2. $\qty{7.6}{\micro K}$ là độ bất định thống kê của phép khớp trên thang của tệp. $\qty{0.57}{mK}$ bao gồm sai số hệ thống của sự hiệu chuẩn các nhiệt kế. Sai số này chung cho mọi điểm, nên không lộ ra trong độ phân tán của chúng.
3. Kéo dài các bước sóng và tăng thể tích biến một phổ Planck ở $T$ thành một phổ Planck ở $T/s$ (@ex:bbr-redshift-shape). Một bóng đèn phát ra hệ số phát xạ của nó nhân với phổ Planck, và hệ số phát xạ là một tính chất của vật liệu ở mỗi bước sóng. Phổ bị kéo dài mang hệ số phát xạ sang các bước sóng khác, nên nó không phải là phổ của cùng bóng đèn đó ở bất kì nhiệt độ nào.
:::

::: answer chk:bbr-solids
1. Khi $k_\mathrm{B}T$ lớn so với bậc $h\nu_\mathrm{E}$, nhiều mức của mỗi dao động tử được lấp đầy. Vậy năng lượng trung bình của mỗi dao động tử tiến đến $k_\mathrm{B}T$, như sự phân bố đều nói. Khi đó $U \to 3RT$ và $C_V \to 3R$. Giá trị của $\Theta_\mathrm{E}$ chỉ đặt nhiệt độ mà tại đó điều này xảy ra.
2. Kim cương. $\Theta_\mathrm{E} = \qty{1296}{K}$ của nó đặt nhiệt độ phòng tại $T/\Theta_\mathrm{E} = 0{,}23$, nơi $C_V = 0{,}25 \times 3R$. Chì, với $\Theta_\mathrm{E} = \qty{50}{K}$, ở $T/\Theta_\mathrm{E} = 6$ và gần $3R$. Các liên kết cứng và các nguyên tử nhẹ cho kim cương một bậc $h\nu_\mathrm{E}$ lớn.
3. Độ bất định hình thức giả thiết rằng các phần dư là tản mạn ngẫu nhiên quanh một đường cong đúng. Một quy luật cho thấy đường cong có hình dạng sai, nên các phần dư không độc lập. Khi đó giá trị của $\Theta_\mathrm{E}$ phụ thuộc vào các điểm bạn dùng: $\qty{1296}{K}$ từ cả mười hai điểm, $\qty{1302}{K}$ khi bỏ một điểm, và $\qty{1317}{K}$ từ một điểm.
:::

## Bài tập

::: answer exr:bbr-metal-cavity
0,917 với $f = 0{,}010$ và 0,991 với $f = 0{,}0010$.
:::

::: solution exr:bbr-metal-cavity
Trong @eq:bbr-hole, hệ số hấp thụ của lỗ là $(1 - P_\mathrm{out})$ với $P_\mathrm{out} = (1 - \alpha)f/(1 - (1 - \alpha)(1 - f))$. Với $\alpha = 0{,}10$ và $f = 0{,}010$: $P_\mathrm{out} = 0{,}0090/0{,}1090 = 0{,}0826$, nên lỗ hấp thụ 0,917. Với $f = 0{,}0010$: $P_\mathrm{out} = 0{,}00090/0{,}1009 = 0{,}0089$, và lỗ hấp thụ 0,991. Kim loại sáng tạo ra một hốc kém trừ khi lỗ nhỏ; đó là lí do Lummer và Wien bôi đen mặt trong các hốc của họ.
:::

::: answer exr:bbr-exitance
$M_\nu = \pi B_\nu$.
:::

::: solution exr:bbr-exitance
Từ @eq:bbr-radiance, công suất trên một đơn vị diện tích và trên một đơn vị tần số là $\int B_\nu\cos\theta\,\mathrm{d}\Omega = B_\nu\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm{d}\theta = B_\nu \times 2\pi \times \tfrac{1}{2} = \pi B_\nu$. Góc khối của nửa không gian là $2\pi$, nhưng thừa số $\cos\theta$ làm bề mặt trông nhỏ hơn khi nhìn xiên. Giá trị trung bình của thừa số này trên nửa không gian là $\tfrac{1}{2}$.
:::

::: answer exr:bbr-firas-per-length
$\nu = \qty{163.39}{GHz}$, $\lambda = \qty{1.8349}{mm}$ và $B_\lambda = \qty{3.415e-4}{W m^-2 sr^-1 m^-1}$.
:::

::: solution exr:bbr-firas-per-length
Số sóng $\qty{5.45}{cm^-1}$ là $\qty{545}{m^-1}$, nên $\lambda = 1/\qty{545}{m^-1} = \qty{1.8349}{mm}$ và $\nu = c/\lambda = \qty{163.39}{GHz}$. Theo @eq:bbr-jacobian, $B_\lambda = cB_\nu/\lambda^2 = \qty{3.415e-4}{W m^-2 sr^-1 m^-1}$, tức là $\qty{3.415e-10}{W m^-2 sr^-1 \micro m^-1}$.
:::

::: answer exr:bbr-hot-glass
Thuỷ tinh trong suốt hấp thụ ít ánh sáng nhìn thấy, nên hệ số phát xạ của nó trong vùng nhìn thấy nhỏ. Trong vùng hồng ngoại xa hơn khoảng $\qty{5}{\micro m}$, thuỷ tinh hấp thụ mạnh, và ở đó nó phát ra gần bằng miếng sắt.
:::

::: solution exr:bbr-hot-glass
Theo định luật Kirchhoff (@law:bbr-kirchhoff), một vật ở nhiệt độ $T$ phát ra, ở mỗi tần số, hệ số hấp thụ của nó nhân với độ chói của một vật đen. Ánh sáng của dải nhìn thấy đi qua thuỷ tinh trong suốt với ít hao hụt. Vì vậy hệ số hấp thụ và hệ số phát xạ của thuỷ tinh ở đó nhỏ, và thuỷ tinh phát sáng yếu. Miếng sắt hấp thụ phần lớn ánh sáng nhìn thấy chiếu lên nó, và vì vậy nó phát sáng mạnh. Trong vùng hồng ngoại, xa hơn khoảng $\qty{5}{\micro m}$, vài milimét thuỷ tinh hấp thụ gần hết ánh sáng. Vì vậy hệ số phát xạ của thuỷ tinh ở đó gần bằng 1, và nó phát ra bằng miếng sắt hoặc nhiều hơn. Ở $\qty{1300}{K}$ đỉnh của $B_\lambda$ ở $\qty{2.23}{\micro m}$, nên một phần lớn công suất nằm trong dải này.
:::

::: answer exr:bbr-tyndall
(a) 11,6. (b) 6,29 với $T^3$ và 27,3 với luỹ thừa bậc bốn của nhiệt độ tính bằng độ Celsius. Chỉ $T^4$ khớp.
:::

::: solution exr:bbr-tyndall
Các nhiệt độ tuyệt đối là $\qty{1473}{K}$ và $\qty{798}{K}$, với tỉ số 1,846. Khi đó $1{,}846^4 = 11{,}6$ và $1{,}846^3 = 6{,}29$. Tính bằng độ Celsius, tỉ số là $1200/525 = 2{,}286$, và $2{,}286^4 = 27{,}3$. Giá trị đo được 11,7 chỉ phù hợp với luỹ thừa bậc bốn của nhiệt độ tuyệt đối.
:::

::: answer exr:bbr-filament
$\qty{57.5}{W}$, hay $\qty{58}{W}$ theo hai chữ số có nghĩa của diện tích, và $\qty{1.035}{\micro m}$.
:::

::: solution exr:bbr-filament
$P = \varepsilon\sigma AT^4 = 0{,}33 \times \const{sigma} \times \qty{5.0e-5}{m^2} \times (\qty{2800}{K})^4 = \qty{57.5}{W}$. Theo định luật Wien (@law:bbr-wien), $\lambda_\mathrm{max} = b/T = \qty{1.035}{\micro m}$, trong vùng hồng ngoại. Chỉ khoảng 6 phần trăm bức xạ của một vật đen ở nhiệt độ này là ánh sáng nhìn thấy (@sec:bbr-stefan-wien). Hai chữ số có nghĩa của diện tích giới hạn công suất ở $\qty{58}{W}$.
:::

::: answer exr:bbr-earth
(a) $\qty{255}{K}$. (b) Hiệu ứng nhà kính.
:::

::: solution exr:bbr-earth
(a) Trái Đất hấp thụ $(1 - 0{,}30)S\pi R^2$ và phát ra $\sigma T^4 \times 4\pi R^2$. Hai đại lượng này bằng nhau khi $T = ((1 - 0{,}30)S/(4\sigma))^{1/4} = \qty{254.6}{K}$. Bán kính bị triệt tiêu. Mô hình lấy một nhiệt độ cho toàn bộ bề mặt, và hệ số phát xạ 1 trong vùng hồng ngoại. (b) Không khí hấp thụ phần lớn bức xạ hồng ngoại từ mặt đất, chủ yếu trong hơi nước và cacbon điôxit. Nó gửi một phần bức xạ này trở lại xuống dưới. Khi đó mặt đất ấm hơn, khoảng $\qty{33}{K}$, so với nhiệt độ mà ở đó Trái Đất gửi nhiệt của nó ra không gian.
:::

::: answer exr:bbr-stars
$\qty{289.8}{nm}$ trong vùng tử ngoại, và $\qty{827.9}{nm}$ trong vùng hồng ngoại gần. Ngôi sao nóng phát ra công suất trên một đơn vị diện tích nhiều gấp 66,6 lần.
:::

::: solution exr:bbr-stars
$\lambda_\mathrm{max} = b/T$ cho $\qty{289.8}{nm}$ với $\qty{10000}{K}$ và $\qty{827.9}{nm}$ với $\qty{3500}{K}$. Bước sóng thứ nhất nằm trong vùng tử ngoại, dưới đầu tím của dải nhìn thấy ở khoảng $\qty{400}{nm}$. Bước sóng thứ hai nằm ngoài đầu đỏ ở khoảng $\qty{700}{nm}$. Cả hai ngôi sao đều phát ra nhiều ánh sáng nhìn thấy, vì đường cong rộng. Tỉ số của các độ trưng là $(10000/3500)^4 = 66{,}6$.
:::

::: answer exr:bbr-skin-peaks
$\lambda_\mathrm{max} = \qty{9.44}{\micro m}$, $\nu_\mathrm{max} = \qty{18.05}{THz}$, tức là ánh sáng $\qty{16.6}{\micro m}$. Chỉ đỉnh thứ nhất nằm trong dải của camera.
:::

::: solution exr:bbr-skin-peaks
$\lambda_\mathrm{max} = b/T = \qty{9.439}{\micro m}$. $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times \qty{307}{K} = \qty{1.805e13}{Hz}$, và $c/\nu_\mathrm{max} = \qty{16.61}{\micro m}$. Camera thấy dải của đỉnh của $B_\lambda$, nhưng đỉnh của $B_\nu$ nằm ngoài dải đó. Cả hai đường cong mô tả cùng một ánh sáng; các đỉnh khác nhau vì một dải có độ rộng cố định theo bước sóng thì rộng hơn theo tần số ở bước sóng ngắn.
:::

::: answer exr:bbr-solar-fractions
(a) $\qty{1366.1}{W/m^2}$. (b) 7,8 phần trăm, 38,8 phần trăm và 53,4 phần trăm. (c) Mặt Trời phát ra ít tử ngoại hơn vật đen và nhiều hơn trong hai dải kia.
:::

::: hint exr:bbr-solar-fractions
(a) Với mỗi cặp hàng, cộng độ rộng của bước nhân với trung bình của hai độ rọi. (b) Một biên của dải rơi vào giữa hai hàng: lấy độ rọi ở biên bằng nội suy tuyến tính, và tách bước đó tại biên.
:::

::: solution exr:bbr-solar-fractions
(a) Quy tắc hình thang trên mọi hàng, từ $\qty{0.1195}{\micro m}$ đến $\qty{1000}{\micro m}$, cho $\qty{1366.1}{W/m^2}$. (b) Các mép dải $\qty{0.4}{\micro m}$ và $\qty{0.7}{\micro m}$ rơi vào giữa các hàng của tệp. Vậy lấy độ rọi ở mỗi mép bằng nội suy tuyến tính giữa hai hàng kề nó. Ba phần là $\qty{106.6}{W/m^2}$, $\qty{530.1}{W/m^2}$ và $\qty{729.4}{W/m^2}$, hay 7,8, 38,8 và 53,4 phần trăm của tổng. (c) Vật đen ở $\qty{5772}{K}$ có 12,2 phần trăm dưới $\qty{0.4}{\micro m}$, nhiều hơn Mặt Trời. Trong vùng tử ngoại, nhiều vạch của các kim loại trong các lớp ngoài của Mặt Trời hấp thụ ánh sáng (@sec:bbr-stefan-wien). Cùng công suất toàn phần đó khi ấy xuất hiện trong hai dải còn lại.
:::

::: answer exr:bbr-rj-divergence
(b) $2ck_\mathrm{B}T/(3\lambda_0^3)$, tăng không giới hạn khi $\lambda_0 \to 0$. (c) $\lambda T = c_2/5 = \qty{2877.6}{\micro m K}$.
:::

::: solution exr:bbr-rj-divergence
(a) Với $\nu = c/\lambda$, $B_\lambda = (c/\lambda^2)B_\nu = (c/\lambda^2) \times 2c^2k_\mathrm{B}T/(c^2\lambda^2) = 2ck_\mathrm{B}T/\lambda^4$. (b) $\int_{\lambda_0}^{\infty}2ck_\mathrm{B}T\lambda^{-4}\,\mathrm{d}\lambda = 2ck_\mathrm{B}T/(3\lambda_0^3)$. Khi $\lambda_0$ nhỏ đi mười lần, tích phân lớn lên một nghìn lần, nên độ chói toàn phần không có giá trị hữu hạn. (c) $\ln B_\lambda = \ln c_1 - 5\ln\lambda - c_2/(\lambda T)$. Đạo hàm của nó theo $\lambda$ là $-5/\lambda + c_2/(\lambda^2T)$, bằng 0 khi $\lambda T = c_2/5 = \qty{2877.6}{\micro m K}$. Giá trị này nhỏ hơn $b$ ngày nay 0,7 phần trăm, nên định luật Wien đặt đỉnh gần đúng chỗ.
:::

::: answer exr:bbr-wien-limit
(a) 194,5. (b) Số đọc 196,8 lớn hơn giá trị lớn nhất mà định luật Wien có thể cho ở bất kì nhiệt độ nào.
:::

::: solution exr:bbr-wien-limit
(a) Khi $T \to \infty$, $\mathrm{e}^{-\theta/T} \to 1$, và @eq:bbr-isochromat cho định luật Wien tiến về $132 \times (1 - \mathrm{e}^{-\theta/(\qty{293}{K})})/(\mathrm{e}^{-\theta/(\qty{1273}{K})} - \mathrm{e}^{-\theta/(\qty{293}{K})})$. Với $\theta = \qty{281.0}{K}$ giá trị này là 194,5. (b) Định luật Wien cho ít hơn 194,5 ở mọi nhiệt độ, và 148,2 ở $\qty{1773}{K}$. Số đọc 196,8 đã vượt giới hạn đó, và các số đọc vẫn tăng khoảng 33 cho mỗi $\qty{250}{K}$. Không sai số nào cỡ vài đơn vị làm thay đổi điều này.
:::

::: answer exr:bbr-fluorspar
(a) Trên thang này, định luật Rayleigh-Jeans cho $132(T - \qty{293}{K})/(\qty{980}{K})$ ở mọi bước sóng. (b) 165,7 so với 167, 199,3 so với 201,5, và $-28{,}0$ so với $-15{,}5$. (c) Có.
:::

::: solution exr:bbr-fluorspar
(a) Theo @eq:bbr-rj-lambda, độ chói ở một bước sóng cố định là một hằng số nhân với $T$. Trong @eq:bbr-isochromat hằng số bị triệt tiêu, và kết quả là $132(T - \qty{293}{K})/(\qty{1273}{K} - \qty{293}{K})$, như nhau với mọi bước sóng. (b) Ở $\qty{1523}{K}$ và $\qty{1773}{K}$, các số đọc cao hơn định luật 0,8 phần trăm và 1,1 phần trăm. Ở $\qty{85}{K}$ định luật cho $-28{,}0$ và số đọc là $-15{,}5$, hơn một nửa giá trị đó một chút. (c) Các tia của fluorit có bước sóng $\qty{24.0}{\micro m}$ và $\qty{31.6}{\micro m}$, nên $\theta = c_2/\lambda$ là $\qty{599.5}{K}$ và $\qty{455.3}{K}$, so với $\qty{281.0}{K}$ của muối mỏ. Ở $\qty{85}{K}$, $x = \theta/T$ nằm giữa 5,4 và 7,1, so với 3,3 của muối mỏ. Định luật sai nhiều hơn khi $x$ lớn hơn: nó sai 36 phần trăm với số đọc của muối mỏ và 81 phần trăm với số đọc của fluorit.
:::

::: answer exr:bbr-rubens-line
(a) Hệ số góc là $\qty{0.13290}{K^-1}$, đường thẳng cho 0 ở $\qty{286.6}{K}$, và phần dư lớn nhất là 0,90 ở $\qty{1273}{K}$. (b) Hệ số góc nhỏ hơn $\qty{0.13469}{K^-1}$ 1,3 phần trăm. (c) Khoảng 0,85, cỡ các phần dư.
:::

::: hint exr:bbr-rubens-line
(a) Dùng các tổng của $T$, $E$, $T^2$ và $TE$ trên sáu điểm; độ dốc là $(n\sum TE - \sum T\sum E)/(n\sum T^2 - (\sum T)^2)$. (c) Một thay đổi của điểm 0 một lượng $\Delta T$ với độ dốc $s$ dời mọi điểm của đường thẳng một lượng $s\,\Delta T$.
:::

::: solution exr:bbr-rubens-line
(a) Với sáu điểm từ $\qty{523}{K}$ đến $\qty{1773}{K}$, phương pháp bình phương tối thiểu cho hệ số góc $\qty{0.13290}{K^-1}$ và giá trị $-38{,}09$ tại $T = 0$. Vậy đường thẳng cho 0 ở $38{,}09/\qty{0.13290}{K^-1} = \qty{286.6}{K}$. Các phần dư, số đọc trừ đường thẳng, là $-0{,}42$, $-0{,}14$, $0{,}23$, $0{,}90$, $0{,}18$ và $-0{,}75$. (b) Định luật Rayleigh-Jeans có hệ số góc $132/(\qty{980}{K}) = \qty{0.13469}{K^-1}$. Hệ số góc của các số đọc nhỏ hơn 1,3 phần trăm. Đường thẳng qua các số đọc thẳng với sai lệch dưới 1 đơn vị, như định luật Rayleigh-Jeans tiên đoán, nhưng hơi kém dốc hơn. (c) Dời điểm không đi $\qty{6.4}{K}$ với cùng hệ số góc làm thay đổi mỗi giá trị của đường thẳng $0{,}13290 \times 6{,}4 = 0{,}85$. Con số này cỡ phần dư lớn nhất, nên sáu số đọc này không thể phân biệt một điểm không ở $\qty{286.6}{K}$ với một điểm không ở $\qty{293}{K}$.
:::

::: answer exr:bbr-mean-energy-values
$0{,}951$ với $y = 0{,}1$, $0{,}582$ với $y = 1$ và $4{,}54 \times 10^{-4}$ với $y = 10$, so với 1 của dao động tử cổ điển.
:::

::: solution exr:bbr-mean-energy-values
Theo @eq:bbr-mean-energy, $\bar{\varepsilon}/(k_\mathrm{B}T) = y/(e^{y} - 1)$. Với $y = 0{,}1$ giá trị này là $0{,}1/0{,}10517 = 0{,}951$, thấp hơn giá trị cổ điển 5 phần trăm. Với $y = 1$ nó là $1/1{,}71828 = 0{,}582$. Với $y = 10$ nó là $10/22025 = 4{,}54 \times 10^{-4}$: một mode có bậc gấp mười lần $k_\mathrm{B}T$ gần như không chứa năng lượng.
:::

::: answer exr:bbr-planck-limits
(b) $x = 0{,}1877$, tức là $\lambda T = \qty{0.0767}{m K}$. (c) Chuỗi cho $0{,}90801$, trùng với giá trị chính xác đến năm chữ số.
:::

::: solution exr:bbr-planck-limits
(a) Tỉ số là $(2hc^2/\lambda^5)/(e^{x} - 1)$ chia cho $2ck_\mathrm{B}T/\lambda^4$, tức là $(hc/(\lambda k_\mathrm{B}T))/(e^{x} - 1) = x/(e^{x} - 1)$. Khi $x$ nhỏ, $e^{x} - 1 = x(1 + x/2 + x^2/6 + \ldots)$, nên $x/(e^{x} - 1) = 1/(1 + x/2 + x^2/6 + \ldots) = 1 - x/2 - x^2/6 + x^2/4 + \ldots = 1 - x/2 + x^2/12 + \ldots$. (b) Định luật Rayleigh-Jeans cao quá 10 phần trăm khi $(e^{x} - 1)/x = 1{,}10$. Chuỗi cho $x/2 + x^2/6 = 0{,}10$, hay $x = 0{,}188$ làm giá trị đầu, và vài bước chia đôi trên phương trình chính xác cho $x = 0{,}1877$. Khi đó $\lambda T = c_2/x = \qty{0.0767}{m K}$: ở $\qty{300}{K}$ định luật chỉ đúng đến 10 phần trăm khi bước sóng trên $\qty{256}{\micro m}$. (c) $1 - 0{,}095 + 0{,}0030083 = 0{,}90801$, và $0{,}19/(e^{0{,}19} - 1) = 0{,}90801$. Số hạng tiếp theo của chuỗi, $-x^4/720$, vào khoảng $2 \times 10^{-6}$.
:::

::: answer exr:bbr-planck-constants
$h/k_\mathrm{B} = \qty{4.79924e-11}{s K}$, $k_\mathrm{B} = \qty{1.38065e-23}{J/K}$ và $h = \qty{6.62607e-34}{J s}$, các giá trị chính xác.
:::

::: solution exr:bbr-planck-constants
Từ $\lambda_\mathrm{max}T = hc/(4{,}9651142\,k_\mathrm{B})$, $h/k_\mathrm{B} = 4{,}9651142\,b/c = \qty{4.79924e-11}{s K}$. @eq:bbr-sigma là $\sigma = 2\pi^5k_\mathrm{B}/(15c^2(h/k_\mathrm{B})^3)$, nên $k_\mathrm{B} = 15\sigma c^2(h/k_\mathrm{B})^3/(2\pi^5) = \qty{1.38065e-23}{J/K}$, và $h = k_\mathrm{B} \times (h/k_\mathrm{B}) = \qty{6.62607e-34}{J s}$. Từ năm 2019 hệ SI cố định $h$, $k_\mathrm{B}$ và $c$. Các giá trị của $b$ và $\sigma$ được tính từ chúng theo @eq:bbr-sigma và @eq:bbr-root-five. Phép tính đi ngược lại cùng các hệ thức đó, nên nó trả lại đúng các giá trị chính xác. Năm 1901 chiều đi ngược lại: $b$ và $a$ được đo, và $h$ và $k_\mathrm{B}$ ra đời cùng các sai số của các phép đo.
:::

::: answer exr:bbr-rk-planck
(a) Định luật Planck cho $-22{,}47$; $-12{,}22$; 0; $30{,}21$; $63{,}92$; $97{,}91$; 132; $166{,}15$ và $200{,}33$. Các phần dư của nó là $1{,}87$; $0{,}42$; 0; $0{,}79$; $0{,}58$; $0{,}19$; 0; $-1{,}65$ và $-3{,}53$. Các phần dư của đường thẳng Rayleigh-Jeans là $7{,}42$; $1{,}67$; 0; $0{,}02$; $-0{,}15$; $-0{,}23$; 0; $-1{,}17$ và $-2{,}55$. (b) $1{,}49$ cho định luật Planck và $2{,}70$ cho đường thẳng Rayleigh-Jeans. (c) Số đọc tại $\qty{85}{K}$: định luật Planck lệch khỏi nó $1{,}87$, đường thẳng lệch $7{,}42$.
:::

::: hint exr:bbr-rk-planck
(a) Ở một bước sóng cố định, $B_\lambda(T)$ là một hằng số nhân với $1/(e^{\theta/T} - 1)$, và hằng số triệt tiêu trong @eq:bbr-isochromat. Đường thẳng Rayleigh-Jeans là $132(T - \qty{293}{K})/(\qty{980}{K})$ (@exr:bbr-fluorspar). (b) Cả hai định luật cho 0 tại $\qty{293}{K}$ và 132 tại $\qty{1273}{K}$ do cách chọn thang. Vậy hai trong chín phần dư bằng 0 với cả hai.
:::

::: solution exr:bbr-rk-planck
(a) Với $P(T) = 1/(e^{\theta/T} - 1)$ và $\theta = \qty{281.0}{K}$, định luật Planck trên thang của @eq:bbr-isochromat là $E(T) = 132(P(T) - P(\qty{293}{K}))/(P(\qty{1273}{K}) - P(\qty{293}{K}))$. Nó cho các giá trị trong đáp số. Đường thẳng Rayleigh-Jeans cho $-28{,}02$; $-13{,}47$; 0; $30{,}98$; $64{,}65$; $98{,}33$; 132; $165{,}67$ và $199{,}35$, và từ đó có các phần dư. (b) Tổng bình phương của chín phần dư là $19{,}9$ với định luật Planck và $65{,}7$ với đường thẳng. Chia cho 9 rồi lấy căn bậc hai, ta được $1{,}49$ và $2{,}70$. (c) Trên $\qty{293}{K}$, $x = \theta/T$ nhỏ hơn 1, và hai định luật khác nhau ít hơn 1. Các phần dư của chúng ở đó đều nhỏ hơn $3{,}6$ về độ lớn, và các phần dư của đường thẳng nhỏ hơn một chút. Tại $\qty{85}{K}$, $x = 3{,}31$, và hai định luật khác nhau $5{,}5$. Số đọc $-20{,}6$ cao hơn định luật Planck $1{,}87$ và cao hơn đường thẳng $7{,}42$. Phần lớn sự khác nhau của hai căn quân phương đến từ số đọc này. Phần dư lớn nhất của định luật Planck, $-3{,}53$ tại $\qty{1773}{K}$, gần với con số $3{,}2$ mà Rubens và Kurlbaum tìm được với công thức của Planck năm 1900.
:::

::: answer exr:bbr-band-fraction
(c) $0{,}122$ dưới $\qty{400}{nm}$ và $0{,}512$ trên $\qty{700}{nm}$, nên $0{,}366$ trong vùng nhìn thấy. Số hạng đầu cho $0{,}1217$, so với tổng $0{,}1218$.
:::

::: solution exr:bbr-band-fraction
(a) Các bước sóng dưới $\lambda$ là các tần số trên $c/\lambda$, tức là các giá trị của $x = h\nu/(k_\mathrm{B}T)$ trên $x_0 = hc/(\lambda k_\mathrm{B}T) = c_2/(\lambda T)$. Theo @eq:bbr-total, độ trưng trong dải này là cùng thừa số đó nhân với $\int_{x_0}^{\infty}x^3\,\mathrm{d}x/(e^{x} - 1)$. Toàn bộ độ trưng có tích phân $\pi^4/15$, nên phần đó là $F(x_0)$. (b) Với $x > 0$, $1/(e^{x} - 1) = \sum_{n \ge 1}e^{-nx}$, và mọi số hạng đều dương, nên tổng và tích phân có thể đổi chỗ. Ba lần tích phân từng phần cho $\int_{x_0}^{\infty}x^3e^{-nx}\,\mathrm{d}x = e^{-nx_0}(x_0^3/n + 3x_0^2/n^2 + 6x_0/n^3 + 6/n^4)$. (c) Tại $\qty{400}{nm}$, $x_0 = c_2/(\qty{400e-9}{m} \times \qty{5772}{K}) = 6{,}232$, và tổng cho $F = 0{,}1218$. Số hạng $n = 1$ cho $0{,}1217$; số hạng $n = 2$ nhỏ hơn hơn 1000 lần. Tại $\qty{700}{nm}$, $x_0 = 3{,}561$, và $F = 0{,}4882$, nên phần trên $\qty{700}{nm}$ là $0{,}512$. Vùng nhìn thấy có $0{,}4882 - 0{,}1218 = 0{,}366$. Đây là các phần của vật đen trong @exr:bbr-solar-fractions.
:::

::: answer exr:bbr-wien-iteration
$4{,}966310$; $4{,}965156$; $4{,}965116$; $4{,}9651143$ và $4{,}96511423$: sáu chữ số đúng sau bốn bước. Phương pháp Newton có mười chữ số sau hai bước.
:::

::: solution exr:bbr-wien-iteration
Với $g(x) = 5(1 - e^{-x})$, các bước là $4{,}966310$; $4{,}965156$; $4{,}965116$; $4{,}9651143$ và $4{,}96511423$, so với nghiệm $4{,}965114232$. Bước thứ tư là bước đầu tiên có sáu chữ số đúng. Gần nghiệm $x^*$, $x_{k+1} - x^* = g(x_k) - g(x^*) \approx g'(x^*)(x_k - x^*)$, và $g'(x) = 5e^{-x}$. Tại nghiệm $5e^{-x^*} = 5 - x^* = 0{,}0349$, vì $x^* = 5 - 5e^{-x^*}$. Vậy mỗi bước làm sai số nhỏ đi khoảng 29 lần, và thêm khoảng một chữ số rưỡi. Phương pháp Newton nhân đôi số chữ số đúng sau mỗi bước (@ex:bbr-newton-root), nhưng nó cần đạo hàm. Phép lặp hội tụ vì $\lvert g'(x^*)\rvert < 1$.
:::

::: answer exr:bbr-penzias
(a) $\qty{7.35}{cm}$ và $y = 0{,}05595$. (b) $0{,}9723$, thấp hơn $2{,}8$ phần trăm. (c) $\qty{205.8}{GHz}$. Một điểm ở $\qty{4.08}{GHz}$ khớp với một vật đen ở một nhiệt độ nào đó, nhưng nó cũng khớp với nhiều phổ khác.
:::

::: solution exr:bbr-penzias
(a) $\lambda = c/\nu = \qty{7.35}{cm}$, và $y = h\nu/(k_\mathrm{B}T) = 0{,}05595$. (b) Theo @exr:bbr-planck-limits tỉ số là $y/(e^{y} - 1) = 0{,}9723$, nên ở tần số này định luật Planck gần định luật Rayleigh-Jeans. (c) Đỉnh của $B_\nu$ ở $2{,}821439\,k_\mathrm{B}T/h = \qty{205.8}{GHz}$, gấp năm mươi lần tần số của phép đo. Một điểm cho một con số, và luôn có một vật đen ở một nhiệt độ nào đó đi qua một điểm. Hình dạng, đỉnh và sự giảm ở tần số cao mới cho thấy một vật đen. Chúng nằm ở nơi không khí hấp thụ, và chúng phải chờ các phép đo ở trên tầng khí quyển.
:::

::: answer exr:bbr-firas-three
(a) $T = \qty{2.725019}{K}$, $\sigma_T = \qty{2.32e-5}{K}$ và $\chi^2 = 6{,}96$ với 2 bậc tự do. (b) Tỉ số là $3{,}06$: ba điểm mang $10{,}7$ phần trăm trọng số, chứ không phải $7{,}0$ phần trăm. (c) Một $\chi^2$ lớn bằng hay lớn hơn giá trị này xuất hiện do ngẫu nhiên trong 3 phần trăm số phép khớp.
:::

::: solution exr:bbr-firas-three
(a) Các điểm có $\sigma_i = 18$, 18 và 16 kJy/sr. Hai bước của @eq:bbr-fit-t cho $T = \qty{2.725019}{K}$, với $\sigma_T = (\sum J_i^2/\sigma_i^2)^{-1/2} = \qty{2.32e-5}{K}$ và $\chi^2 = 6{,}96$. (b) Tỉ số là $2{,}32/0{,}7578 = 3{,}06$. Trọng số của ba điểm trong $\sum J_i^2/\sigma_i^2$ là $1/3{,}06^2 = 0{,}107$ trọng số của cả 43 điểm, lớn hơn $3/43 = 0{,}070$. Các điểm này có $\sigma_i$ nhỏ nhất trong tệp, và $J_i = \partial B_\nu/\partial T$ lớn gần đỉnh. (c) Với 2 bậc tự do, xác suất của một $\chi^2$ trên $c$ là $e^{-c/2}$, bằng $0{,}031$ với $c = 6{,}96$. Giá trị này cao nhưng không phải không thể; với ba điểm nó nói lên ít điều.
:::

::: answer exr:bbr-firas-chi2
(a) $(15{,}33/7{,}578)^2 = 4{,}09$, và $49{,}19 - 45{,}10 = 4{,}09$. (b) $T_\mathrm{best}$ giữ nguyên, $\sigma_T = \qty{15.16}{\micro K}$ và $\chi^2_\mathrm{min} = 11{,}3$, nhỏ hơn 42 nhiều: các độ bất định sẽ là quá lớn. (c) $T = \qty{2.7250003}{K}$ và $\chi^2 = 45{,}02$: nhiệt độ dịch lùi $\qty{15}{\micro K}$, và $\chi^2$ thay đổi ít hơn $0{,}1$.
:::

::: hint exr:bbr-firas-chi2
(a) Với $\Delta = T - T_0$, $\chi^2 = \sum(r_i - J_i\Delta)^2/\sigma_i^2$ là một đa thức bậc 2 theo $\Delta$. (c) Tệp cho các phần dư theo kJy/sr, và 1 MJy/sr là $\qty{1e-20}{W m^-2 sr^-1 Hz^-1}$.
:::

::: solution exr:bbr-firas-chi2
(a) Với mô hình tuyến tính, $\chi^2(\Delta) = \sum r_i^2/\sigma_i^2 - 2\Delta\sum J_ir_i/\sigma_i^2 + \Delta^2\sum J_i^2/\sigma_i^2$. Cực tiểu của nó ở $\Delta^* = \sum J_ir_i/\sigma_i^2 / \sum J_i^2/\sigma_i^2$, chính là @eq:bbr-fit-t, và phép bổ sung bình phương cho $\chi^2 = \chi^2_\mathrm{min} + (\Delta - \Delta^*)^2\sum J_i^2/\sigma_i^2$. Tổng cuối là $1/\sigma_T^2$. Tại $\qty{2.725}{K}$, $(15{,}33/7{,}578)^2 = 4{,}09$, bằng $49{,}19 - 45{,}10$. Đây là quy tắc của @fig:bbr-firas-fit: $\chi^2$ tăng 1 khi cách cực tiểu một $\sigma_T$. (b) Khi mọi $\sigma_i$ tăng gấp đôi, mọi trọng số nhân với $1/4$. $T$ tốt nhất là tỉ số của hai tổng có trọng số và giữ nguyên. $\sigma_T$ tăng gấp đôi thành $\qty{15.16}{\micro K}$, và $\chi^2_\mathrm{min}$ thành $45{,}10/4 = 11{,}3$. Với 42 bậc tự do, một $\chi^2$ gần 11 nói rằng các điểm phân tán ít hơn nhiều so với độ bất định của chúng, và các độ bất định khi đó là quá lớn. (c) Phép khớp cho $T = \qty{2.7250003}{K}$ và $\chi^2 = 45{,}02$. Sự thay đổi của $c_2$ thay đổi mọi giá trị của mô hình giống như một thay đổi $\qty{15}{\micro K}$ của $T$. Vậy phép khớp đưa thay đổi đó vào $T$, và các phần dư gần như giữ nguyên. Một sai số tác động như một độ dịch của tham số của phép khớp không lộ ra trong $\chi^2$. Chỉ một phép so sánh với một thang độc lập, ở đây là các hằng số ngày nay, mới tìm ra nó.
:::

::: answer exr:bbr-einstein-limits
(b) Tại $y = 1$: chính xác $0{,}9207$, gần đúng $0{,}9167$. Tại $y = 5$: chính xác $0{,}1707$, gần đúng $0{,}1684$. (c) $y = 2{,}983$, nên $T/\Theta_\mathrm{E} = 0{,}3352$.
:::

::: solution exr:bbr-einstein-limits
(a) Với $u = y/2$ nhỏ, $\sinh u = u(1 + u^2/6 + \ldots)$, nên $(u/\sinh u)^2 = (1 + u^2/6)^{-2} \approx 1 - u^2/3 = 1 - y^2/12$. Với $y$ lớn, $e^{y} - 1 \approx e^{y}$, và dạng thứ nhất cho $y^2e^{y}/e^{2y} = y^2e^{-y}$. (b) Tại $y = 1$ giá trị chính xác là $e/(e - 1)^2 = 0{,}9207$ và $1 - 1/12 = 0{,}9167$. Tại $y = 5$ giá trị chính xác là $25e^{5}/(e^{5} - 1)^2 = 0{,}1707$ và $25e^{-5} = 0{,}1684$, thấp hơn 1,3 phần trăm. (c) Giải $y^2e^{y}/(e^{y} - 1)^2 = 0{,}5$: $g(2{,}9) = 0{,}5182$ và $g(3{,}0) = 0{,}4963$ kẹp nghiệm, và phương pháp Newton cho $y = 2{,}983$. Vậy $C_V = 3R/2$ tại $T = \Theta_\mathrm{E}/2{,}983 = 0{,}3352\,\Theta_\mathrm{E}$.
:::

::: answer exr:bbr-copper-theta
(a) $\Theta_\mathrm{E} = \qty{235.7}{K}$. (b) $\qty{22.25}{J/(mol.K)}$ và $\qty{23.70}{J/(mol.K)}$, thấp hơn JANAF 1,7 phần trăm và 3,1 phần trăm.
:::

::: solution exr:bbr-copper-theta
(a) $C/3R = 16{,}010/24{,}943 = 0{,}6419$. Với $g(y) = y^2e^{y}/(e^{y} - 1)^2$, $g(2{,}3) = 0{,}6552$ và $g(2{,}4) = 0{,}6320$. Một đường thẳng giữa chúng cho $y = 2{,}3574$, và phương pháp Newton giữ nguyên bốn chữ số đó. Vậy $\Theta_\mathrm{E} = 2{,}3574 \times \qty{100}{K} = \qty{235.7}{K}$. (b) Tại $\qty{200}{K}$, $y = 1{,}1787$ và $C_V = \qty{22.25}{J/(mol.K)}$; tại $\qty{300}{K}$, $y = 0{,}7858$ và $C_V = \qty{23.70}{J/(mol.K)}$. JANAF cho $C_p$, lớn hơn $C_V$ vài phần trăm đối với kim loại gần nhiệt độ phòng. Ngoài ra, tần số duy nhất của mô hình không chính xác (@sec:bbr-solids).
:::

::: answer exr:bbr-einstein-weber
(a) $\Theta_\mathrm{E} = \qty{1296}{K}$, căn quân phương của phần dư $\qty{0.50}{J/(mol.K)}$. (b) $\qty{1302}{K}$. (c) $\qty{15}{K}$.
:::

::: hint exr:bbr-einstein-weber
(a) Tính $S$ trên một lưới các giá trị $\Theta_\mathrm{E}$: $S(\qty{1250}{K}) = 5{,}70$, $S(\qty{1296}{K}) = 2{,}95$ và $S(\qty{1350}{K}) = 6{,}40$, theo $(\mathrm{J/(mol\,K)})^2$. Sau đó tinh chỉnh gần cực tiểu. (c) Với $J_i = \partial C_V(T_i)/\partial\Theta_\mathrm{E}$ và $s^2 = S_\mathrm{min}/(12 - 1)$, độ bất định chuẩn là $s/\sqrt{\sum J_i^2}$.
:::

::: solution exr:bbr-einstein-weber
(a) Cực tiểu của $S$ ở $\Theta_\mathrm{E} = \qty{1296.0}{K}$, với $S_\mathrm{min} = 2{,}953\ (\mathrm{J/(mol\,K)})^2$. Căn quân phương của phần dư là $\sqrt{2{,}953/12} = \qty{0.50}{J/(mol.K)}$. (b) Không có điểm tại $\qty{879.7}{K}$, cực tiểu dịch đến $\qty{1301.9}{K}$. (c) Phép khớp có $12 - 1 = 11$ bậc tự do, nên $s = \sqrt{2{,}953/11} = \qty{0.518}{J/(mol.K)}$. Các đạo hàm $J_i$, tính với một bước nhỏ của $\Theta_\mathrm{E}$, cho $s/\sqrt{\sum J_i^2} = \qty{14.7}{K}$. Con số này giả thiết rằng các phần dư tản mạn ngẫu nhiên quanh một đường cong đúng. Các phần dư của @fig:bbr-einstein-solid có một quy luật, nên mô hình có hình dạng sai, và kết quả phụ thuộc vào các điểm bạn dùng. Độ phân tán của các giá trị, $\qty{1296}{K}$, $\qty{1302}{K}$ và $\qty{1317}{K}$ từ một điểm, cho thấy mô hình xác định $\Theta_\mathrm{E}$ đến mức nào.
:::

::: answer exr:bbr-filament-slope
(a) $4{,}784 \pm 0{,}019$. (b) $4{,}987$. (c) Hệ số góc thay đổi ít hơn $0{,}001$.
:::

::: solution exr:bbr-filament-slope
(a) Với $x = \ln(T/\mathrm{K})$ và $y = \ln(P/\mathrm{W})$, đường bình phương tối thiểu có hệ số góc $4{,}784$, và các phần dư cho sai số chuẩn $0{,}019$. (b) Phép khớp của $\ln W'$ cho hệ số góc $4{,}987$. Bức xạ đi theo $\varepsilon(T)T^4$. Hệ số phát xạ của vonfram tăng gần tỉ lệ với $T$, từ 0,195 tại $\qty{1500}{K}$ đến 0,286 tại $\qty{2200}{K}$. Vì vậy công suất đi gần theo $T^5$. Hệ số góc của bóng đèn nhỏ hơn vì các dây dẫn lấy một phần công suất lớn hơn ở nhiệt độ thấp. (c) Với $R_{295}$ lớn hơn 1 phần trăm, mọi tỉ số $R_\mathrm{f}/R_{295}$ nhỏ hơn 1 phần trăm. Sáu nhiệt độ trở thành 1483,2, 1647,6, 1746,6, 1955,8, 2128,5 và $\qty{2213.0}{K}$, mỗi giá trị thấp hơn khoảng 0,8 phần trăm. Một thay đổi của mọi $T$ theo gần cùng một thừa số cộng gần cùng một hằng số vào mỗi $\ln T$. Nó làm dịch đường thẳng nhưng không làm thay đổi hệ số góc của nó: phép khớp cho $4{,}7837$ thay cho $4{,}7838$.
:::

::: answer exr:bbr-filament-size
(a) $d = \qty{39.9}{\micro m}$, $L = \qty{1.573}{cm}$. (b) $I = \qty{0.304}{A}$ và $V_\mathrm{b} = \qty{2.54}{V}$, gần định mức.
:::

::: solution exr:bbr-filament-size
(a) Theo xentimét, $R_\mathrm{f} = R'L/d^2$ và $W = W'Ld$. Chia biểu thức thứ hai cho biểu thức thứ nhất: $d^3 = (W/W')(R'/R_\mathrm{f}) = (0{,}750/119{,}5)(84{,}40 \times 10^{-6}/8{,}34) = 6{,}351 \times 10^{-8}\ \mathrm{cm^3}$, nên $d = 3{,}990 \times 10^{-3}\ \mathrm{cm} = \qty{39.9}{\micro m}$. Khi đó $L = W/(W'd) = 0{,}750/(119{,}5 \times 3{,}990 \times 10^{-3}) = \qty{1.573}{cm}$. (b) Công suất điện là $P = 0{,}750/0{,}97 = \qty{0.7732}{W}$. Với $P = I^2R_\mathrm{f}$, $I = \sqrt{0{,}7732/8{,}34} = \qty{0.304}{A}$, và $V_\mathrm{b} = IR_\mathrm{f} = \qty{2.54}{V}$. Dây tóc của mô hình chạy gần $\qty{2200}{K}$ ở định mức của nó.
:::

::: answer exr:bbr-spectrum-ratio
(a) $T_4 = \qty{1960}{K}$. (b) Đáp ứng của camera.
:::

::: solution exr:bbr-spectrum-ratio
(a) $\ln(118/65) = 0{,}5963$ và $\ln(970/983) = -0{,}0133$. Với $1/\lambda = 2{,}2222$ và $\qty{1.5385}{\micro m^-1}$, hệ số góc là $(0{,}5963 + 0{,}0133)/(2{,}2222 - 1{,}5385) = \qty{0.8916}{\micro m}$. Khi đó $1/T_4 = 1/2231{,}5 + 0{,}8916/14388$, và $T_4 = \qty{1960}{K}$, gần giá trị $\qty{1963}{K}$ của phép khớp với năm bước sóng. (b) Định luật Wien phải đúng, $c_2/(\lambda T)$ lớn, điều này đúng ở đây đến 1 phần $10^4$. Hệ số phát xạ tại mỗi bước sóng phải thay đổi giữa hai nhiệt độ theo cùng một thừa số, hoặc sự thay đổi của nó phải được biết. Điện thoại không được di chuyển giữa các ảnh, để mỗi bước sóng rơi vào cùng các điểm ảnh. Đáp ứng của camera tại mỗi bước sóng triệt tiêu trong tỉ số của hai số đọc tại cùng một bước sóng. Thời gian phơi sáng cũng không ảnh hưởng đến hệ số góc, vì nó chỉ nằm trong số hạng không phụ thuộc vào $\lambda$.
:::
