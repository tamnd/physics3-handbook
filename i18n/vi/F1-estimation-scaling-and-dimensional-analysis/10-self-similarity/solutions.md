---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/solutions.md
source_hash: "63e24951"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ssm-ready
1. Vế trái có đơn vị của $u$ chia cho giây, và $\partial^{2} u/\partial x^{2}$ có đơn vị của $u$ chia cho mét vuông. Vậy $D$ có đơn vị $\unit{m^2/s}$.
2. $\partial u/\partial t = x^{2}$ và $\partial^{2} u/\partial x^{2} = 2t$.
3. $32^{2/5} = (2^{5})^{2/5} = 2^{2} = 4$.
:::

::: answer chk:ssm-similarity-variable
1. Độ cao tăng theo $\sqrt{t}$, nên độ cao gấp đôi cần thời gian gấp bốn, tức là 8 giờ.
2. $\eta = x/\sqrt{Dt}$, với $x$ đo dọc theo thanh từ đầu nóng. Một thanh dài không cho chiều dài nào, như chiếc cốc cao.
3. Chiều cao $H$ của cốc là một chiều dài của bài toán. Khi đường đã lên tới miệng cốc, nó dồn lại ở đó, và phân bố phụ thuộc cả vào $Dt/H^{2}$ lẫn $\eta$.
:::

::: answer chk:ssm-diffusion
1. Thời gian gấp bốn cho bề rộng gấp $\sqrt{4} = 2$, nên $\sigma = \qty{2}{mm}$.
2. Bề dày gấp đôi cần thời gian gấp bốn, $4 \times 10 = 40$ phút.
3. $D = a^{2}/(2\tau) = (10^{-3})^{2}/2\ \unit{m^2/s} = \qty{5e-7}{m^2/s}$. Sau 3600 bước, khoảng cách căn quân phương là $a\sqrt{3600} = \qty{60}{mm}$.
:::

::: answer chk:ssm-blast
1. $U = \frac{2}{5} \times 130/0.025\ \unit{m/s} = \qty{2080}{m/s}$. Theo @eq:ssm-jump, $\rho_2 = 6 \times 1.2 = \qty{7.2}{kg/m^3}$ và $p_2 = 2 \times 1.2 \times 2080^{2}/2.4\ \unit{Pa} = \qty{4.33e6}{Pa}$.
2. Năng lượng tỉ lệ với $\xi_0^{-5}$, nên nó tăng theo thừa số $(1.033/0.974)^{5} = 1.34$.
3. Một mặt sóng mạnh hơn đẩy không khí mạnh hơn, nhưng nó cũng làm không khí nóng hơn. Không khí nóng hơn đẩy lại mạnh hơn, nên khối lượng riêng phía sau mặt sóng tiến tới một giới hạn. Các điều kiện bước nhảy cho giới hạn này, và $U$ bị giản ước khỏi tỉ số $\rho_2/\rho_0$.
:::

::: answer chk:ssm-rising-liquids
1. Thời gian tăng theo $h^{2}$, nên 3 cm cần thời gian gấp $3^{2} = 9$ lần, tức là 0,45 s.
2. Theo @eq:ssm-jurin, $h_\text{J} = 2 \times 0.072/(998 \times 9.81 \times 2 \times 10^{-5})\ \unit{m} = \qty{0.735}{m}$, khoảng 74 cm.
3. Thời gian tăng theo $R^{10}$, nên bán kính gấp đôi cần thời gian gấp $2^{10} = 1024$ lần, tính từ lúc bắt đầu.
:::

::: answer chk:ssm-limits
1. $R_0 = (4 \times 10^{9}/10^{5})^{1/3}\ \unit{m} = \qty{34}{m}$.
2. $t/\tau_\text{J} = -0.5 - \ln 0.5 = 0.193$.
3. Các điểm muộn nằm ngoài cửa sổ. Ở đó một thang đo của bài toán đã quay lại và làm sự tăng chậm đi, nên chúng kéo hệ số góc của đường thẳng xuống.
:::

::: answer chk:ssm-wicking-lab
1. $t = (4/0.5)^{2}\ \unit{s} = \qty{64}{s}$.
2. Các điểm muộn nằm ngoài cửa sổ của @eq:ssm-window. Gần $h_\text{J}$, mặt ướt chậm lại nhiều hơn so với định luật căn bậc hai, nên các điểm này nằm dưới đường thẳng và kéo hệ số góc của nó xuống.
3. $h^{2}/t = (0.02)^{2}/25\ \unit{m^2/s} = \qty{1.6e-5}{m^2/s}$.
:::

## Bài tập

::: answer exr:ssm-which-scale
(a) Có, $x/\sqrt{Dt}$. (b) Không, chiều dài của thanh là một thang đo. (c) Không, chu kì là một thang đo thời gian. (d) Có, $r/\sqrt{Dt}$.
:::

::: solution exr:ssm-which-scale
(a) Thanh dài và đầu thanh được giữ ở một nhiệt độ, nên danh sách chỉ chứa $x$, $t$ và $D$. Biến đồng dạng là $x/\sqrt{Dt}$, như ở @sec:ssm-similarity-variable.

(b) Chiều dài $L = \qty{10}{cm}$ đi vào danh sách, nên nhiệt độ phụ thuộc vào $x/L$ và $Dt/L^{2}$. Sau một thời gian cỡ $L^{2}/D$, thanh có một phân bố dừng thẳng từ đầu nóng tới đầu lạnh.

(c) Chu kì $P$ đi vào danh sách. Sóng nhiệt đi vào đất tới một độ sâu cỡ $\sqrt{DP}$, và độ sâu đó không tăng theo thời gian.

(d) Các thành bể ở xa, và giọt thuốc nhuộm là một lượng thả tại một điểm. Danh sách chứa $r$, $t$, $D$ và lượng thuốc nhuộm, nên biến đồng dạng là $r/\sqrt{Dt}$, như ở @eq:ssm-point-form.
:::

::: answer exr:ssm-level-times
(a) Sau 18,75 giờ. (b) 5,7 mm. (c) 8 mm.
:::

::: solution exr:ssm-level-times
Mỗi mức dịch chuyển theo $x = \eta\sqrt{Dt}$, nên $x^{2}/t$ như nhau tại mọi thời điểm.

(a) $t = 3 \times (5/2)^{2}$ giờ $= 18.75$ giờ.

(b) Một ngày bằng 8 lần 3 giờ, nên $x = 2\sqrt{8}$ mm $= 5.7$ mm.

(c) 12 giờ bằng 4 lần 3 giờ, nên $x = 4\sqrt{4}$ mm $= 8$ mm. Mức xuất phát cao gấp đôi thì luôn cao gấp đôi.
:::

::: answer exr:ssm-find-exponent
(a) Các nửa bề rộng 0,83, 1,67 và 3,33; các đỉnh 1, 0,5 và 0,25. (b) $\beta = 1/3$. (c) $-1/3$. (d) Tích của độ cao và bề rộng như nhau. (e) $x/t^{1/3}$.
:::

::: solution exr:ssm-find-exponent
(a) Các đường chấm cắt các phân bố tại $x = 0.83$, 1,67 và 3,33. Các đỉnh là 1, 0,5 và 0,25.

(b) Mỗi thừa số 8 của thời gian làm bề rộng tăng gấp đôi. Vậy $8^{\beta} = 2$ và $\beta = \ln 2/\ln 8 = 1/3$.

(c) Mỗi thừa số 8 của thời gian làm độ cao giảm một nửa, nên độ cao tỉ lệ với $t^{-1/3}$.

(d) Các phân bố có cùng một hình dạng, nên diện tích bằng một con số cố định nhân với độ cao và bề rộng. Tích đó bằng $t^{-1/3} t^{1/3} = 1$ tại mọi thời điểm.

(e) $x/t^{1/3}$. Hãy vẽ độ cao nhân với $t^{1/3}$ theo $x/t^{1/3}$, và ba phân bố rơi trên một đường cong. Đại lượng này không tuân theo phương trình khuếch tán, vì phương trình đó sẽ cho $\beta = 1/2$.
:::

::: answer exr:ssm-gauss-solves
(a) Cả hai vế bằng $u \left( x^{2}/(4Dt^{2}) - 1/(2t) \right)$. (b) Cả hai vế nhận thừa số $\lambda^{2}$. (c) Bề rộng tăng theo $\sqrt{t}$.
:::

::: solution exr:ssm-gauss-solves
(a) Viết $u = M (4\pi D t)^{-1/2} e^{-x^{2}/(4Dt)}$. Khi đó
$$ \frac{\partial u}{\partial t} = u \left( -\frac{1}{2t} + \frac{x^{2}}{4 D t^{2}} \right) , \qquad \frac{\partial u}{\partial x} = -\frac{x}{2 D t}\, u , $$
$$ \frac{\partial^{2} u}{\partial x^{2}} = u \left( -\frac{1}{2 D t} + \frac{x^{2}}{4 D^{2} t^{2}} \right) . $$
$D$ nhân với đạo hàm cấp hai bằng biểu thức thứ nhất, nên @eq:ssm-diffusion được thỏa mãn.

(b) Theo quy tắc đạo hàm hàm hợp, $\partial v/\partial t = \lambda^{2}\, \partial u/\partial t$ và $\partial^{2} v/\partial x^{2} = \lambda^{2}\, \partial^{2} u/\partial x^{2}$, cả hai tại $(\lambda x, \lambda^{2} t)$. Vì $u$ là nghiệm của phương trình tại đó, $v$ cũng là nghiệm.

(c) Theo (b) với $\lambda = 1/2$, đám mây tại thời điểm $4t$ là đám mây tại thời điểm $t$ được kéo giãn với hệ số 2. Vậy bề rộng tăng gấp đôi từ $t$ tới $4t$, và thời gian thêm là $3t$.
:::

::: answer exr:ssm-dye-centimetre
(a) 35 giờ. (b) 2,5 s. (c) Các dòng không khí mang mùi đi.
:::

::: solution exr:ssm-dye-centimetre
(a) $t = \sigma^{2}/(2D) = 10^{-4}/(8 \times 10^{-10})\ \unit{s} = \qty{1.25e5}{s}$, tức là 35 giờ.

(b) $t = 10^{-4}/(4 \times 10^{-5})\ \unit{s} = \qty{2.5}{s}$.

(c) Khuếch tán qua 5 m trong không khí sẽ cần $25/(4 \times 10^{-5})$ s, vào khoảng 7 ngày. Mùi đi qua một căn phòng trong vài giây vì không khí chuyển động. Các dòng nhỏ từ cơ thể ấm, từ cửa ra vào và cửa sổ mang nó đi, và khuếch tán chỉ trộn nó qua vài milimét cuối cùng.
:::

::: answer exr:ssm-thick-steak
(a) 4,5 phút. (b) 1,9 giờ. (c) Dày gấp đôi thì lâu gấp bốn.
:::

::: solution exr:ssm-thick-steak
Thời gian để điểm giữa nhận một nửa bước nhảy là $(L/2)^{2}/(D\eta^{2})$ với $\eta = 1.627$, nên nó tỉ lệ với $L^{2}$.

(a) $607 \times (2/3)^{2}$ s $= \qty{270}{s}$, tức là 4,5 phút.

(b) $607 \times (10/3)^{2}$ s $= \qty{6740}{s}$, tức là 1,9 giờ.

(c) Thời gian tỉ lệ với bình phương của bề dày. Một tảng thịt nướng dày gấp đôi cần thời gian gấp bốn.
:::

::: answer exr:ssm-walk-numbers
(a) $\qty{2.5e-6}{s}$. (b) $\qty{0.63}{\mu m}$ và $\qty{38}{\mu m}$. (c) Có, sai khác trong một thừa số 2.
:::

::: solution exr:ssm-walk-numbers
(a) $\tau = a^{2}/(2D) = 10^{-18}/(4 \times 10^{-13})\ \unit{s} = \qty{2.5e-6}{s}$.

(b) $\sqrt{2Dt} = \sqrt{4 \times 10^{-13}}\ \unit{m} = \qty{0.63}{\mu m}$ sau một giây. Một giờ dài gấp 3600 lần, nên khoảng cách lớn gấp 60 lần, $\qty{38}{\mu m}$.

(c) Bước đi ngẫu nhiên cho $\qty{0.63}{\mu m}$ theo một phương, còn kính hiển vi thấy khoảng $\qty{1}{\mu m}$ trong mặt phẳng của ảnh. Hai phương cho giá trị lớn gấp $\sqrt{2}$ lần, $\qty{0.9}{\mu m}$. Hai giá trị khớp nhau.
:::

::: answer exr:ssm-front-numbers
(a) $\qty{7240}{m/s}$. (b) $\qty{7.2}{kg/m^3}$, $\qty{6030}{m/s}$ và $\qty{5.24e7}{Pa}$. (c) Khoảng 520 lần.
:::

::: solution exr:ssm-front-numbers
(a) $U = \frac{2}{5} \times 59.0/0.00326\ \unit{m/s} = \qty{7240}{m/s}$.

(b) Theo @eq:ssm-jump, $\rho_2 = 6 \times 1.2 = \qty{7.2}{kg/m^3}$, $u_2 = 2U/2.4 = \qty{6030}{m/s}$ và $p_2 = 2 \times 1.2 \times 7240^{2}/2.4\ \unit{Pa} = \qty{5.24e7}{Pa}$.

(c) $p_2/p_0 = 524$. Sóng xung kích là mạnh, và định luật đúng tốt tại thời điểm này.
:::

::: answer exr:ssm-gamma-energy
(a) 33,4, 22,3, 16,6 và 9,6 kt. (b) $\gamma = 1.27$. (c) Ít hơn 10 %.
:::

::: solution exr:ssm-gamma-energy
(a) $E = 19.47/\xi_0^{5}$ kt, với giá trị chưa làm tròn 19,47 của phép khớp. Với 0,898, 0,974, 1,033 và 1,152, điều này cho 33,4, 22,3, 16,6 và 9,6 kt.

(b) $\xi_0 = (19.47/24.8)^{1/5} = 0.953$. Giá trị này nằm giữa 0,898 tại 1,2 và 0,974 tại 1,3, ở phần $(0.953 - 0.898)/(0.974 - 0.898) = 0.72$ của bước. Vậy $\gamma = 1.2 + 0.072 = 1.27$.

(c) Theo @eq:ssm-alpha, $E$ tỉ lệ với $\rho_0$, nên năng lượng ít hơn 10 %.
:::

::: answer exr:ssm-small-blast
(a) 0,40. (b) Khoảng 1,0 kg. (c) 45, 20, 6,4 và 2,8 lần $p_0$; chỉ hai điểm đầu tiên.
:::

::: solution exr:ssm-small-blast
(a) $\log_{10}(1.33/0.53)/\log_{10}(1.0/0.1) = 0.3996/1 = 0.40$.

(b) Trung bình của $\log_{10} R - \frac{2}{5}\log_{10} t$, với $t$ tính bằng giây, là $A = 1.3233$. Khi đó $E = 1.2 \times 10^{5A}/1.175\ \unit{J} = \qty{4.2e6}{J}$, vào khoảng 1,0 kg TNT.

(c) $U = \frac{2}{5} R/t$ bằng 2120, 1400, 800 và 532 m/s. Khi đó $p_2 = 2\rho_0 U^{2}/2.4$ với $\gamma = 1.4$, tức là 45, 20, 6,4 và 2,8 lần $p_0$. Chỉ hai điểm đầu tiên có sóng xung kích mạnh. Các số đọc giả định tuân theo định luật tại cả bốn điểm, vì chúng được tạo ra từ định luật. Một mặt sóng thật sẽ rời khỏi định luật tại hai điểm cuối.
:::

::: answer exr:ssm-energy-shell
(a) $E = \frac{2}{3}\pi \rho_0 R^{3} U^{2}$. (b) $\beta = 2/5$ và $K = 1.244\,(E/\rho_0)^{1/5}$. (c) Con số 1,244 lớn hơn 1,033 khoảng 20 %.
:::

::: hint exr:ssm-energy-shell
Động năng bằng một nửa khối lượng nhân với bình phương tốc độ. Hãy đặt luật lũy thừa vào $E$, và tìm số mũ của $t$ làm cho $E$ như nhau tại mọi thời điểm. Với (c), hãy so sánh con số $\alpha$ của mô hình với 0,851 của @eq:ssm-alpha.
:::

::: solution exr:ssm-energy-shell
(a) Khối lượng bị quét là $\frac{4}{3}\pi R^{3}\rho_0$, nên $E = \frac{1}{2} \times \frac{4}{3}\pi R^{3}\rho_0 U^{2} = \frac{2}{3}\pi\rho_0 R^{3} U^{2}$.

(b) Với $R = K t^{\beta}$ và $U = \beta K t^{\beta - 1}$, $E = \frac{2}{3}\pi\rho_0 \beta^{2} K^{5} t^{5\beta - 2}$. $E$ không thay đổi theo thời gian, nên $\beta = 2/5$. Khi đó $E = \frac{8\pi}{75}\rho_0 K^{5}$, và $K = (75/(8\pi))^{1/5} (E/\rho_0)^{1/5} = 1.244\,(E/\rho_0)^{1/5}$.

(c) Con số của mô hình, 1,244, lớn hơn $\xi_0 = 1.033$ khoảng 20 %. Mô hình có $\alpha = 8\pi/75 = 0.335$ thay cho 0,851. Trong dòng chảy thật, phần lớn năng lượng là nội năng của không khí nóng. Không khí trong lớp vỏ cũng chuyển động với tốc độ $0.83\,U$, không phải $U$. Vậy vụ nổ thật cần nhiều năng lượng hơn cho cùng một bán kính, và mặt sóng của nó chạy ra chậm hơn.
:::

::: answer exr:ssm-strip-time
(a) 120 s và 270 s. (b) Thời gian cho 4 cm. Các thời gian thật dài hơn, khoảng 134 s và 340 s.
:::

::: solution exr:ssm-strip-time
(a) Theo @eq:ssm-washburn, thời gian tỉ lệ với $h^{2}$. Vậy 4 cm cần $30 \times 2^{2} = 120$ s, và 6 cm cần $30 \times 3^{2} = 270$ s.

(b) Mặt ướt ở 4 cm nằm ở 27 % của $h_\text{J}$, và mặt ướt ở 6 cm nằm ở 40 %. Trọng lượng của cột nước có ảnh hưởng lớn hơn ở 6 cm, nên thời gian cho 4 cm đáng tin hơn. Trọng lượng làm mặt ướt chậm lại, nên các thời gian thật dài hơn. @eq:ssm-rise-full với $\tau_\text{J} = \qty{3070}{s}$, giá trị đặt mặt ướt ở 2 cm sau 30 s, cho 134 s và 340 s.
:::

::: answer exr:ssm-tanner-wait
(a) Sau 178 phút, khoảng 3,0 giờ. (b) 2,4 mm. (c) Gấp 1024 lần.
:::

::: solution exr:ssm-tanner-wait
Theo @eq:ssm-tanner, thời gian tỉ lệ với $R^{10}$.

(a) $t = 10 \times (4/3)^{10}$ phút $= 10 \times 17.8$ phút, tức là 178 phút. Đó là khoảng 3,0 giờ.

(b) $R = 3.0 \times 0.1^{1/10}$ mm $= 3.0 \times 0.794$ mm $= 2.38$ mm.

(c) $2^{10} = 1024$. Bán kính tăng 33 % từ phút thứ 10 tới giờ thứ 3, và nó cần một tuần để tăng gấp đôi.
:::

::: answer exr:ssm-tube-data
(a) Khoảng $\qty{1.8e-3}{m^2/s}$. (b) 0,050 mm. (c) $h_\text{J} = \qty{29}{cm}$ và $\tau_\text{J} = \qty{96}{s}$. (d) Có.
:::

::: solution exr:ssm-tube-data
(a) Các điểm nằm trên một đường thẳng qua gốc tọa độ. Điểm tại 0,5 s có $h^{2} = \qty{8.88}{cm^2}$, nên hệ số góc là $\qty{17.8}{cm^2/s}$. Một phép khớp qua gốc tọa độ với cả năm điểm cho $\qty{1.79e-3}{m^2/s}$.

(b) @eq:ssm-washburn cho $h^{2}/t = \gamma_\mathrm{s} r_\text{t}/(2\mu)$. Vậy $r_\text{t} = 2 \times 10^{-3} \times 1.79 \times 10^{-3}/0.072\ \unit{m} = \qty{5.0e-5}{m}$, tức là 0,050 mm.

(c) Theo @eq:ssm-jurin, $h_\text{J} = 2 \times 0.072/(998 \times 9.81 \times 5 \times 10^{-5})\ \unit{m} = \qty{0.294}{m}$. Theo @eq:ssm-tau-jurin, $\tau_\text{J} = 8 \times 10^{-3} \times 0.294/(9790 \times 2.5 \times 10^{-9})\ \unit{s} = \qty{96}{s}$.

(d) Dòng chảy Poiseuille hình thành trong thời gian khởi đầu $\rho r_\text{t}^{2}/(8\mu) = \qty{0.31}{ms}$, nhỏ hơn nhiều so với số đọc đầu tiên tại 0,1 s. Số đọc cuối cùng là 29,8 mm tại 0,5 s. Đó là 10 % của $h_\text{J}$, và 0,5 % của $\tau_\text{J}$. Vậy các số đọc nằm trong cửa sổ. Tại điểm cuối cùng, trọng lượng làm thời gian dài thêm khoảng 7 %, nên một ống thật sẽ cho một điểm thấp hơn một chút ở đó.
:::

::: answer exr:ssm-drop-data
(a) $n = 0.10$. (b) Nó khớp với $1/10$. (c) 2,9 mm, như trong @fig:ssm-tanner.
:::

::: solution exr:ssm-drop-data
(a) $n = \log_{10}(4.01/2.27)/\log_{10}(3000/10) = 0.2472/2.4771 = 0.0998$. Một phép khớp với cả sáu điểm cho 0,099.

(b) @eq:ssm-tanner có số mũ $1/10$. Dữ liệu khớp với nó.

(c) Tại một thời điểm cố định, $R$ tỉ lệ với $V^{3/10}$. Thể tích bằng một nửa cho thừa số $0.5^{0.3} = 0.812$, nên $R = 3.57 \times 0.812$ mm $= 2.90$ mm. @fig:ssm-tanner cho 2,93 mm tại 1000 s. Hai giá trị khớp nhau tới 1 %, nên dầu của các số đọc có $\gamma_\mathrm{s}/\mu$ gần bằng dầu của hình.
:::

::: answer exr:ssm-chromatography
(a) Sau 25 phút. (b) Gần độ cao Jurin của nó, mặt dung môi chậm lại nhiều hơn hẳn, và nó không bao giờ dừng trong một thời gian mà bạn có thể chờ.
:::

::: solution exr:ssm-chromatography
(a) Thời gian tỉ lệ với $h^{2}$, nên 10 cm cần $1 \times 5^{2} = 25$ phút.

(b) Mặt dung môi chậm lại khi nó dâng lên, lúc đầu theo định luật căn bậc hai, rồi chậm hơn nữa khi nó tới gần $h_\text{J}$. Theo @eq:ssm-rise-full, vài phần trăm cuối cùng của $h_\text{J}$ cần nhiều lần $\tau_\text{J}$, nên mặt dung môi không bao giờ dừng hẳn một cách rõ ràng. Dung môi cũng bay hơi khỏi giấy ướt, và các vết mực loang rộng ra. Một lần chạy tới khoảng 10 cm cho một sự tách tốt trong một thời gian ít hơn một giờ.
:::

::: answer exr:ssm-blast-window
(a) 0,58 m. (b) 3,5 m. (c) Một thừa số 3, nhỏ hơn thừa số của Trinity quá 10 lần. (d) 0,13 ms và 2,0 ms. Máy quay cần khoảng $10^{5}$ khung hình mỗi giây.
:::

::: solution exr:ssm-blast-window
(a) $\frac{4}{3}\pi R^{3} \times 1.2 = 1$, nên $R = (3/(4\pi \times 1.2))^{1/3}\ \unit{m} = \qty{0.58}{m}$.

(b) $R_0 = (4.2 \times 10^{6}/10^{5})^{1/3}\ \unit{m} = 42^{1/3}\ \unit{m} = \qty{3.48}{m}$.

(c) Cửa sổ đi từ 0,58 m tới 1,74 m, một thừa số 3. Với Trinity, thừa số là khoảng 40. Cả hai đầu của cửa sổ tỉ lệ với căn bậc ba của năng lượng, nên tỉ số của chúng không phụ thuộc vào năng lượng. Nó phụ thuộc vào năng lượng trên một đơn vị khối lượng của khối thuốc nổ, vì cửa sổ mở ra khi mặt sóng đã quét qua một khối lượng không khí bằng khối lượng của khối thuốc nổ. Với Trinity, đó là cả quả bom, khoảng 5 t. 16,6 kt từ 5 t là khoảng 3000 lần năng lượng trên một đơn vị khối lượng của TNT. Tỉ số giữa hai đầu tỉ lệ với căn bậc ba, và $3000^{1/3} = 14$ biến thừa số 3 thành khoảng 40. Một thừa số $10^{6}$ sẽ cho 300.

(d) @eq:ssm-blast cho $t = (R/\xi_0)^{5/2} (\rho_0/E)^{1/2}$, với $(\rho_0/E)^{1/2} = \qty{5.35e-4}{s/m^{5/2}}$. Tại 0,58 m, $t = \qty{1.3e-4}{s}$, và tại 1,74 m, $t = \qty{2.0e-3}{s}$. Cửa sổ kéo dài ít hơn 2 ms. Một máy quay với $10^{5}$ khung hình mỗi giây chụp khoảng 13 khung hình trước khi cửa sổ mở ra và khoảng 200 khung hình trong cửa sổ.
:::

::: answer exr:ssm-guderley-data
(a) $\beta = 0.708$. (b) Thấp hơn 0,717 khoảng 1 %. (c) Khoảng 3600 m/s. (d) $U \propto R^{1 - 1/\beta} = R^{-0.41}$.
:::

::: solution exr:ssm-guderley-data
(a) $\beta = \log_{10}(15.32/0.96)/\log_{10}(5/0.1) = 1.203/1.699 = 0.708$.

(b) Nó thấp hơn 0,717 khoảng 1 %. Một phép khớp với cả sáu điểm cho 0,716.

(c) Viết $\tau = t_\text{c} - t$, khi đó $R = K\tau^{\beta}$. Mặt sóng chạy vào trong, và tốc độ của nó là $U = -\mathrm{d}R/\mathrm{d}t = \beta K \tau^{\beta - 1} = \beta R/\tau$. Tại $\qty{1}{\mu s}$, $U = 0.708 \times \qty{5.05}{mm}/\qty{1}{\mu s} = \qty{3580}{m/s}$. Nếu chất khí phía trước là không khí ở 20 °C, tốc độ đó gấp 10 lần tốc độ âm thanh, và tại $\qty{5}{\mu s}$ nó vẫn gấp 6 lần. Vậy sóng xung kích là mạnh, như @eq:ssm-jump cần.

(d) Từ $R = K\tau^{\beta}$, ta có $\tau = (R/K)^{1/\beta}$. Vậy $U = \beta R/\tau = \beta K^{1/\beta} R^{1 - 1/\beta}$. Với $\beta = 0.708$, số mũ là $1 - 1/0.708 = -0.41$. Tốc độ tăng khi bán kính nhỏ đi, và nó không có giới hạn tại $R = 0$.
:::

::: answer exr:ssm-rise-full
(a) Xem lời giải. (b) $s = -x - \ln(1 - x)$. (c) $s = x^{2}/2$. (d) $s = 1.40$ và $s = 3.61$.
:::

::: hint exr:ssm-rise-full
Dùng $\Delta p = w h_\text{J}$, tức là @eq:ssm-jurin. Với (b), viết $x/(1 - x)$ thành $-1 + 1/(1 - x)$. Với (c), dùng $\ln(1 - x) = -x - x^{2}/2 - x^{3}/3$, cộng các số hạng bậc cao hơn, và giữ số hạng đầu tiên không bị triệt tiêu.
:::

::: solution exr:ssm-rise-full
(a) Theo @eq:ssm-jurin, $\Delta p = w h_\text{J}$. Thay $h = h_\text{J} x$ và $t = \tau_\text{J} s$ vào phương trình:
$$ \frac{8\mu h_\text{J}^{2}}{r_\text{t}^{2}\tau_\text{J}}\, x \frac{\mathrm{d}x}{\mathrm{d}s} = w h_\text{J} (1 - x) . $$
Theo @eq:ssm-tau-jurin, $8\mu h_\text{J}/(r_\text{t}^{2}\tau_\text{J}) = w$. Chia cho $w h_\text{J}$, ta được $x\, \mathrm{d}x/\mathrm{d}s = 1 - x$.

(b) $\mathrm{d}s = x\, \mathrm{d}x/(1 - x) = \left(-1 + 1/(1 - x)\right) \mathrm{d}x$. Lấy tích phân từ 0, ta được $s = -x - \ln(1 - x)$. Đây là @eq:ssm-rise-full.

(c) Với $x$ nhỏ, $-\ln(1 - x) = x + x^{2}/2$, cộng các số hạng bậc cao hơn. Vậy $s = x^{2}/2$, hay $h^{2} = 2 h_\text{J}^{2} t/\tau_\text{J}$. Với @eq:ssm-jurin và @eq:ssm-tau-jurin, $2 h_\text{J}^{2}/\tau_\text{J} = 2 h_\text{J} w r_\text{t}^{2}/(8\mu) = \gamma_\mathrm{s} r_\text{t}\cos\theta/(2\mu)$. Đây là @eq:ssm-washburn.

(d) Tại 90 %, $s = -0.9 - \ln 0.1 = 1.40$. Tại 99 %, $s = -0.99 - \ln 0.01 = 3.61$. Mỗi lần cột nước tới gần $h_\text{J}$ thêm một thừa số 10, thời gian tăng thêm khoảng $2.3\,\tau_\text{J}$.
:::
