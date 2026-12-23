---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/exercises.md
source_hash: "e1003cc5"
translator: agent:f1
reviewed_by: ""
---

## Một bài toán không có thang đo

::: exercise exr:ssm-which-scale {level=1 kind=derivation}
Với mỗi bài toán, hãy cho biết nó có một biến đồng dạng hay không, và nêu biến đó nếu có. (a) Một thanh đồng dài và lạnh, dài hơn nhiều so với mọi độ lan của nhiệt, có một đầu được giữ trong nước sôi từ $t = 0$. (b) Một thanh đồng dài 10 cm có một đầu được giữ trong nước sôi và đầu kia trong nước đá. (c) Mặt đất nóng lên và nguội đi theo ngày, một sóng nhiệt có chu kì 24 giờ. (d) Một giọt thuốc nhuộm được thả vào giữa một bể lớn chứa nước đứng yên, xa các thành bể.
:::

::: exercise exr:ssm-level-times {level=1 kind=computation}
Một mức của thuốc nhuộm nằm cao 2 mm phía trên một lớp thuốc nhuộm sau 3 giờ. (a) Khi nào nó nằm cao 5 mm phía trên lớp đó? (b) Sau một ngày nó nằm ở đâu? (c) Một mức khác nằm cao 4 mm phía trên lớp đó sau 3 giờ. Sau 12 giờ nó nằm ở đâu?
:::

::: exercise exr:ssm-find-exponent {level=2 kind=data}
@fig:ssm-exr-exponent vẽ các phân bố của một đại lượng lan ra từ một điểm, tại $t = \qty{1}{s}$, $\qty{8}{s}$ và $\qty{64}{s}$. (a) Hãy đọc nửa bề rộng tại nửa độ cao của mỗi phân bố, và độ cao của mỗi đỉnh. (b) Bề rộng tăng theo $t^{\beta}$. Hãy tìm $\beta$. (c) Hãy tìm số mũ của độ cao. (d) Hãy chứng tỏ rằng diện tích dưới mỗi phân bố giữ nguyên. (e) Biến đồng dạng nào làm ba phân bố chập lại?
:::

::: figure fig:ssm-exr-exponent {fig=f1-10-exr-exponent width=0.8}
Các phân bố của một đại lượng giả định lan ra từ một điểm, tại ba thời điểm, cho @exr:ssm-find-exponent. Các đường chấm đánh dấu một nửa của mỗi đỉnh.
:::

## Khuếch tán và căn bậc hai của thời gian

::: exercise exr:ssm-gauss-solves {level=2 kind=derivation}
(a) Bằng cách lấy đạo hàm, hãy chứng tỏ rằng @eq:ssm-gauss thỏa mãn @eq:ssm-diffusion với $t > 0$. (b) Hãy chứng tỏ rằng nếu $u(x, t)$ thỏa mãn @eq:ssm-diffusion thì $v(x, t) = u(\lambda x, \lambda^{2} t)$ cũng thỏa mãn với mọi $\lambda > 0$. (c) Một đám mây đạt một bề rộng tại thời điểm $t$. Hãy dùng (b) để giải thích vì sao nó cần thêm thời gian $3t$ để bề rộng đó tăng gấp đôi.
:::

::: exercise exr:ssm-dye-centimetre {level=1 kind=computation}
Một thuốc nhuộm có $D = \qty{4e-10}{m^2/s}$ trong nước. (a) Một giọt của nó cần bao lâu để lan tới $\sigma = \qty{1}{cm}$ theo một phương? (b) Oxy trong không khí có $D = \qty{2e-5}{m^2/s}$. Nó cần bao lâu để lan tới $\sigma = \qty{1}{cm}$? (c) Vì sao một mùi đi qua một căn phòng trong vài giây?
:::

::: exercise exr:ssm-thick-steak {level=2 kind=computation}
Hãy dùng hai mặt truyền nhiệt của @ex:ssm-steak. (a) Một miếng thịt bò dày 2 cm được thả vào bể. Giữa miếng thịt cần bao lâu để nhận một nửa bước nhảy? (b) Một tảng thịt nướng dày 10 cm được đặt vào một lò mà không khí của nó giữ bề mặt thịt ở nhiệt độ của lò. Giữa tảng thịt cần bao lâu để nhận một nửa bước nhảy? (c) Một người đầu bếp nói: dày gấp đôi thì lâu gấp đôi. Hãy sửa lại quy tắc này.
:::

::: exercise exr:ssm-walk-numbers {level=2 kind=computation}
Một hạt nhỏ trong nước thực hiện một bước đi ngẫu nhiên với $D = \qty{2e-13}{m^2/s}$. (a) Lấy một bước dài $a = \qty{1}{nm}$. Hãy tìm thời gian $\tau$ của một bước từ @eq:ssm-walk-d. (b) Hãy tìm khoảng cách căn quân phương sau một giây và sau một giờ. (c) Một kính hiển vi thấy hạt dịch chuyển khoảng $\qty{1}{\mu m}$ trong một giây. Bước đi ngẫu nhiên có khớp với điều đó không?
:::

## Sóng nổ

::: exercise exr:ssm-front-numbers {level=1 kind=computation}
Mặt sóng của vụ nổ Trinity ở 59,0 m sau 3,26 ms. Lấy $\gamma = 1.4$ và $\rho_0 = \qty{1.2}{kg/m^3}$. (a) Hãy tìm tốc độ $U$ của mặt sóng từ định luật. (b) Hãy tìm khối lượng riêng, tốc độ của không khí và áp suất ngay phía sau mặt sóng. (c) Áp suất đó lớn gấp bao nhiêu lần $p_0 = \qty{1e5}{Pa}$?
:::

::: exercise exr:ssm-gamma-energy {level=2 kind=computation}
Với $\xi_0 = 1$, phép khớp của @ex:ssm-trinity-energy cho 19,5 kt, và năng lượng tỉ lệ với $\xi_0^{-5}$. (a) Hãy dùng bảng của @sec:ssm-blast để tìm năng lượng với $\gamma = 1.2$, 1,3, 1,4 và $5/3$. (b) Giá trị $\gamma$ nào cho đương lượng nổ 24,8 kt của Selby và các cộng sự? Hãy nội suy trong bảng. (c) Giả sử khối lượng riêng của không khí tại nơi thử chỉ bằng 90 % của $\qty{1.2}{kg/m^3}$. Năng lượng thay đổi thế nào?
:::

::: exercise exr:ssm-small-blast {level=2 kind=data}
Một khối thuốc nổ nhỏ nổ trong không khí có $\rho_0 = \qty{1.2}{kg/m^3}$ và $\gamma = 1.4$. @fig:ssm-exr-small-blast cho các số đọc giả định của bán kính mặt sóng của nó. Chúng là 0,53 m tại 0,1 ms, 0,70 m tại 0,2 ms, 1,00 m tại 0,5 ms và 1,33 m tại 1,0 ms. (a) Hãy tìm số mũ từ điểm đầu tiên và điểm cuối cùng. (b) Hãy khớp @eq:ssm-blast với số mũ $\frac{2}{5}$, và tìm $E$ theo kilôgam TNT, với $\qty{4.184}{MJ}$ cho mỗi kilôgam. (c) Hãy tìm áp suất ngay phía sau mặt sóng tại mỗi điểm, với $p_0 = \qty{1e5}{Pa}$. Những điểm nào có thể kiểm tra định luật?
:::

::: figure fig:ssm-exr-small-blast {fig=f1-10-exr-small-blast width=0.7}
Các bán kính giả định của mặt sóng của một vụ nổ nhỏ trong không khí theo thời gian, trên các trục log-log, cho @exr:ssm-small-blast.
:::

::: exercise exr:ssm-energy-shell {level=3 kind=derivation}
Hãy lấy một mô hình thô hơn của vụ nổ. Toàn bộ không khí mà mặt sóng đã quét qua chuyển động cùng mặt sóng, trong một lớp vỏ mỏng có bán kính $R$ và tốc độ $U = \mathrm{d}R/\mathrm{d}t$. Năng lượng $E$ chỉ là động năng của lớp vỏ. (a) Hãy viết $E$ theo $\rho_0$, $R$ và $U$. (b) Thử $R = K t^{\beta}$ và tìm $\beta$ và $K$. (c) Hãy viết $K$ dưới dạng một con số nhân với $(E/\rho_0)^{1/5}$, và so sánh con số đó với $\xi_0 = 1.033$. Vì sao nó khác?
:::
