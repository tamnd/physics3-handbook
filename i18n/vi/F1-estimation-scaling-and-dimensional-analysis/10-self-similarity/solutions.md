---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/solutions.md
source_hash: "3c6458ce"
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
