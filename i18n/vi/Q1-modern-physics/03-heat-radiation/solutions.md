---
title: Lời giải
source: content/Q1-modern-physics/03-heat-radiation/solutions.md
source_hash: "dcf8c70b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bbr-black-body
1. Hệ số hấp thụ là $1 - 0{,}30 = 0{,}70$, vì không có ánh sáng nào đi qua. Theo định luật Kirchhoff, hệ số phát xạ ở tần số đó cũng là 0,70.
2. Ánh sáng đi vào lỗ gặp lớp sơn xám nhiều lần trước khi nó có thể tìm lại được lỗ, và mỗi lần lớp sơn hấp thụ một phần của nó. Chỉ ít ánh sáng đi ra, nên hệ số hấp thụ của lỗ gần bằng 1 (@eq:bbr-hole).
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
Từ @eq:bbr-radiance, công suất trên một đơn vị diện tích và trên một đơn vị tần số là $\int B_\nu\cos\theta\,\mathrm{d}\Omega = B_\nu\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm{d}\theta = B_\nu \times 2\pi \times \tfrac{1}{2} = \pi B_\nu$. Góc khối của nửa không gian là $2\pi$, nhưng thừa số $\cos\theta$ làm bề mặt trông nhỏ hơn khi nhìn xiên, và giá trị trung bình của nó trên nửa không gian là $\tfrac{1}{2}$.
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
Theo định luật Kirchhoff (@law:bbr-kirchhoff), một vật ở nhiệt độ $T$ phát ra, ở mỗi tần số, hệ số hấp thụ của nó nhân với độ chói của một vật đen. Ánh sáng của dải nhìn thấy đi qua thuỷ tinh trong suốt với ít hao hụt, nên hệ số hấp thụ và hệ số phát xạ của thuỷ tinh ở đó nhỏ, và thuỷ tinh phát sáng yếu. Miếng sắt hấp thụ phần lớn ánh sáng nhìn thấy chiếu lên nó, và vì vậy nó phát sáng mạnh. Trong vùng hồng ngoại, xa hơn khoảng $\qty{5}{\micro m}$, vài milimét thuỷ tinh hấp thụ gần hết ánh sáng, nên hệ số phát xạ của nó ở đó gần bằng 1, và thuỷ tinh phát ra bằng miếng sắt hoặc nhiều hơn. Ở $\qty{1300}{K}$ đỉnh của $B_\lambda$ ở $\qty{2.23}{\micro m}$, nên một phần lớn công suất nằm trong dải này.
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
(a) Trái Đất hấp thụ $(1 - 0{,}30)S\pi R^2$ và phát ra $\sigma T^4 \times 4\pi R^2$. Hai đại lượng này bằng nhau khi $T = ((1 - 0{,}30)S/(4\sigma))^{1/4} = \qty{254.6}{K}$. Bán kính bị triệt tiêu. Mô hình lấy một nhiệt độ cho toàn bộ bề mặt, và hệ số phát xạ 1 trong vùng hồng ngoại. (b) Không khí hấp thụ phần lớn bức xạ hồng ngoại từ mặt đất, chủ yếu trong hơi nước và cacbon điôxit, và gửi một phần của nó trở lại xuống dưới. Khi đó mặt đất ấm hơn, khoảng $\qty{33}{K}$, so với nhiệt độ mà ở đó Trái Đất gửi nhiệt của nó ra không gian.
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
(a) Quy tắc hình thang trên mọi hàng, từ $\qty{0.1195}{\micro m}$ đến $\qty{1000}{\micro m}$, cho $\qty{1366.1}{W/m^2}$. (b) Các mép dải $\qty{0.4}{\micro m}$ và $\qty{0.7}{\micro m}$ rơi vào giữa các hàng của tệp, nên lấy độ rọi ở mỗi mép bằng nội suy tuyến tính giữa hai hàng kề nó. Ba phần là $\qty{106.6}{W/m^2}$, $\qty{530.1}{W/m^2}$ và $\qty{729.4}{W/m^2}$, hay 7,8, 38,8 và 53,4 phần trăm của tổng. (c) Vật đen ở $\qty{5772}{K}$ có 12,2 phần trăm dưới $\qty{0.4}{\micro m}$, nhiều hơn Mặt Trời. Trong vùng tử ngoại, nhiều vạch của các kim loại trong các lớp ngoài của Mặt Trời hấp thụ ánh sáng (@sec:bbr-stefan-wien). Cùng công suất toàn phần đó khi ấy xuất hiện trong hai dải còn lại.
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
(a) Với sáu điểm từ $\qty{523}{K}$ đến $\qty{1773}{K}$, phương pháp bình phương tối thiểu cho hệ số góc $\qty{0.13290}{K^-1}$ và giá trị $-38{,}09$ tại $T = 0$, nên đường thẳng cho 0 ở $38{,}09/\qty{0.13290}{K^-1} = \qty{286.6}{K}$. Các phần dư, số đọc trừ đường thẳng, là $-0{,}42$, $-0{,}14$, $0{,}23$, $0{,}90$, $0{,}18$ và $-0{,}75$. (b) Định luật Rayleigh-Jeans có hệ số góc $132/(\qty{980}{K}) = \qty{0.13469}{K^-1}$. Hệ số góc của các số đọc nhỏ hơn 1,3 phần trăm. Đường thẳng qua các số đọc thẳng với sai lệch dưới 1 đơn vị, như định luật Rayleigh-Jeans tiên đoán, nhưng hơi kém dốc hơn. (c) Dời điểm không đi $\qty{6.4}{K}$ với cùng hệ số góc làm thay đổi mỗi giá trị của đường thẳng $0{,}13290 \times 6{,}4 = 0{,}85$. Con số này cỡ phần dư lớn nhất, nên sáu số đọc này không thể phân biệt một điểm không ở $\qty{286.6}{K}$ với một điểm không ở $\qty{293}{K}$.
:::
