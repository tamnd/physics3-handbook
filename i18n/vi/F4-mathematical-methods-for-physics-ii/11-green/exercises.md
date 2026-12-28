---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/11-green/exercises.md
source_hash: "4b1a4271"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:grn-predict-check {level=1 kind=computation}
Quay lại @fig:grn-predict và dự đoán của bạn. Sợi dây dài \qty{1.20}{m}, lực căng \qty{6.0}{N}, điểm A ở \qty{30}{cm}, điểm B ở chính giữa, và túi nặng \qty{50}{g}. (a) Dùng @eq:grn-string để tìm độ võng ở B khi túi treo ở A. (b) Tìm độ võng ở A khi túi treo ở B. (c) Tìm độ võng ngay dưới túi trong mỗi trường hợp. (d) Hai hình dạng khác nhau, nhưng có một cặp số trùng nhau. Quy tắc nào của chương nói rằng chúng phải trùng nhau?
:::

## Tải điểm

::: exercise exr:grn-two-bags {level=1 kind=computation}
Sợi dây của @fig:grn-opening, dài \qty{1.20}{m} với lực căng \qty{6.0}{N}, mang một túi \qty{50}{g} ở \qty{30}{cm} và một túi \qty{100}{g} ở \qty{90}{cm}. (a) Tìm độ võng dưới mỗi túi và ở chính giữa, dưới dạng tổng của hai hình lều. (b) Tìm độ dốc của ba đoạn thẳng. (c) Kiểm tra rằng hai lực kéo lên của sợi dây ở hai cái cột đỡ được hai trọng lượng. (d) Các độ dốc có đủ nhỏ để mô hình còn dùng được không?
:::

::: exercise exr:grn-slackline {level=1 kind=estimation}
Một sợi dây slackline dài \qty{15}{m} căng giữa hai thân cây. Một người \qty{70}{kg} đứng ở chính giữa, và ở đó dây thấp hơn đường nối hai điểm neo \qty{1.0}{m}. (a) Dùng @eq:grn-tent-depth để ước lượng lực căng. (b) Độ dốc của dây ngay cạnh người là bao nhiêu, và giả thiết độ dốc nhỏ của mô hình có chấp nhận được không? (c) Nếu lực căng giữ nguyên, người ấy phải đứng ở đâu trên dây để dây chỉ võng \qty{0.50}{m}?
:::

::: exercise exr:grn-washing-line {level=2 kind=computation}
Một dây phơi dài \qty{6.0}{m} với lực căng \qty{250}{N} (@fig:grn-exr-washing-line). Một chiếc khăn ướt \qty{1.2}{kg} treo bằng một cái kẹp ở \qty{1.5}{m}. Một tấm ga \qty{2.0}{kg} được kẹp đều dọc dây từ \qty{3.0}{m} đến \qty{5.0}{m}. (a) Viết độ võng thành tổng của một hình lều và một tích phân, theo @eq:grn-string-response. (b) Tìm độ võng dưới chiếc khăn và ở \qty{4.0}{m}. (c) Dây thẳng ở đâu, và cong ở đâu? (d) Tìm chỗ dây thấp nhất và dây thấp bao nhiêu ở đó.
:::

::: figure fig:grn-exr-washing-line {fig=f4-11-exr-washing-line width=0.8}
Dây phơi của @exr:grn-washing-line, dài \qty{6.0}{m}, với độ võng vẽ sâu gấp mười lần thật. Một chiếc khăn \qty{1.2}{kg} treo ở \qty{1.5}{m}, và một tấm ga \qty{2.0}{kg} được kẹp dọc dây từ \qty{3.0}{m} đến \qty{5.0}{m} (màu nhấn).
:::

::: exercise exr:grn-kink-check {level=1 kind=derivation}
Lấy $G(x, x') = x_<(L - x_>)/L$ của @eq:grn-string. (a) Chứng tỏ $G$ bằng không ở cả hai đầu với mọi $x'$ và liên tục tại $x = x'$. (b) Chứng tỏ $\partial G/\partial x$ giảm đi $1$ tại $x = x'$. (c) Chứng tỏ $\int_0^L G(x, x')\,\mathrm{d}x' = x(L - x)/2$, và từ đó kiểm tra @eq:grn-sag.
:::

## Dựng một hàm Green

::: exercise exr:grn-recipe-string {level=1 kind=derivation}
(a) Dùng cách dựng @eq:grn-recipe cho $-u'' = f$ trên $0 < x < L$ với $u(0) = u(L) = 0$, lấy $u_1 = x$ và $u_2 = L - x$. (b) Làm lại với $u_1 = 2x$ và $u_2 = 3(L - x)$. Chứng tỏ $G$ không đổi, và giải thích vì sao. (c) Dùng $G$ để giải $-u'' = 1$, rồi kiểm tra kết quả bằng cách thay nó vào phương trình.
:::

::: exercise exr:grn-wire-end {level=2 kind=computation}
Bộ nung của @ex:grn-wire được dời đến chỗ cách khối bên trái \qty{5}{cm}. (a) Dùng @eq:grn-wire-green để tìm độ tăng nhiệt độ ngay dưới bộ nung và ở \qty{25}{cm}. (b) Nhiệt đi vào một khối bằng $kA$ nhân với độ dốc của $\theta$ ở đó. Tìm công suất đi vào mỗi khối. (c) Bao nhiêu trong \qty{0.20}{W} đi ra không khí? (d) Vì sao khối ở xa nhận được ít như vậy?
:::

::: exercise exr:grn-free-end {level=2 kind=computation}
Sợi dây của @fig:grn-opening được buộc vào một cái cột ở $x = 0$. Ở $x = L = \qty{1.20}{m}$ nó được buộc vào một cái vòng nhẹ, trượt không ma sát trên một cột nhẵn dựng đứng (@fig:grn-exr-free-end). Lực căng là \qty{6.0}{N}. (a) Cột chỉ đẩy được vòng theo phương ngang. Vì sao sợi dây phải nằm ngang ở chỗ vòng, tức $u'(L) = 0$? (b) Dùng cách dựng với $u_1 = x$ và $u_2 = 1$ để chứng tỏ $G = x_</F_\mathrm{T}$. (c) Tìm độ võng dưới một túi \qty{50}{g} treo ở \qty{30}{cm} và ở \qty{90}{cm}, và độ võng ở vòng trong mỗi trường hợp. (d) Hàm $G$ này có đối xứng không?
:::

::: figure fig:grn-exr-free-end {fig=f4-11-exr-free-end width=0.8}
Sợi dây của @exr:grn-free-end, buộc vào một cái cột ở bên trái và vào một cái vòng trượt trên cột nhẵn ở bên phải. Khi có túi ở $x'$, dây chạy thẳng xuống từ cột đến túi, rồi nằm ngang đến vòng (màu nhấn). Độ võng được vẽ sâu gấp mười lần thật.
:::

## Một đáp ứng biết chờ

::: exercise exr:grn-causal-check {level=1 kind=derivation}
Xét một dao động tử không có giảm chấn, $m\ddot{x} + kx = F(t)$, lúc đầu đứng yên. (a) Dựng hàm Green của nó như ở @sec:grn-oscillator: bằng không trước $t'$, là một chuyển động tự do sau $t'$, liên tục tại $t'$, và vận tốc nhảy một lượng $1/m$. (b) Đối chiếu kết quả với @eq:grn-causal khi $\gamma = 0$. (c) Có phải $G(t, t') = G(t', t)$ không? Vì sao không?
:::

::: exercise exr:grn-ramp-period {level=2 kind=derivation}
Góc xe của @ex:grn-car được lắp mà không có giảm chấn, nên nó nảy với tần số $f_0 = \qty{1.2}{Hz}$, và độ lún cuối cùng của nó là $F_0/k = \qty{3.70}{cm}$. Trọng lượng $F_0$ được đặt vào đều đặn trong thời gian $\tau$ (@fig:grn-exr-ramp). (a) Chứng tỏ rằng sau khi tải tăng xong, $x(t) = (F_0/k)\bigl[1 - \bigl(\sin\omega_0t - \sin\omega_0(t - \tau)\bigr)/(\omega_0\tau)\bigr]$. (b) Chứng tỏ dao động quanh độ lún cuối cùng có biên độ $(F_0/k)\,\lvert\sin(\omega_0\tau/2)\rvert/(\omega_0\tau/2)$. (c) Tìm điểm sâu nhất khi $\tau = \qty{0.2}{s}$ và khi $\tau$ bằng nửa chu kì. (d) Chứng tỏ rằng tải tăng dần trong đúng một chu kì, \qty{0.83}{s}, không để lại dao động nào.
:::

::: figure fig:grn-exr-ramp {fig=f4-11-exr-ramp width=0.8}
Góc xe của @exr:grn-ramp-period không có giảm chấn, được đặt tải đều đặn trong đúng một chu kì, \qty{0.83}{s}. Tải (nét đứt) tăng lên tới giá trị cuối, góc xe (màu nhấn) đi theo nó, hơi chao lên xuống, rồi dừng hẳn ở độ lún cuối cùng \qty{3.70}{cm} đúng lúc tải tăng xong.
:::

::: exercise exr:grn-laplace {level=2 kind=derivation}
(a) Tìm biến đổi Laplace của hàm Green @eq:grn-causal với $t' = 0$, và chứng tỏ nó là hàm truyền $H(s) = 1/\bigl(m(s^2 + 2\gamma s + \omega_0^2)\bigr)$. (b) Với lực $F_0\,t/\tau$ tăng mãi không dừng, viết $X(s)$. (c) Khai triển $H(s)$ tới bậc nhất theo $s$ và chứng tỏ rằng, rất lâu sau lúc bắt đầu, $x(t) \approx (F_0/k\tau)\,(t - 2\gamma/\omega_0^2)$. (d) Khi đó góc xe của @ex:grn-car trễ sau tải một khoảng thời gian cố định. Tìm khoảng thời gian ấy, và giải thích vì sao nó gây ra độ vọt lố nhỏ của @fig:grn-overshoot ngay cả khi tải được đặt chậm.
:::

## Thế của một điện tích bất kì

::: exercise exr:grn-ball-check {level=1 kind=derivation}
(a) Với $r = \sqrt{x^2 + y^2 + z^2}$, chứng tỏ $\partial^2(1/r)/\partial x^2 = (3x^2 - r^2)/r^5$, và từ đó $\nabla^2(1/r) = 0$ khi $r \ne 0$. (b) Chứng tỏ hàm Green của nửa không gian phía trên một tấm kim loại nối đất, $\bigl(1/\lvert\mathbf{r} - \mathbf{r}'\rvert - 1/\lvert\mathbf{r} - \mathbf{r}'^*\rvert\bigr)/4\pi$, đối xứng theo $\mathbf{r}$ và $\mathbf{r}'$. (c) Chứng tỏ nó bằng không khi $\mathbf{r}$ nằm trên tấm.
:::

::: exercise exr:grn-surface-total {level=2 kind=computation}
(a) Lấy tích phân @eq:grn-surface-charge trên cả tấm, theo từng vành tròn bán kính $s$ và bề rộng $\mathrm{d}s$, và chứng tỏ tổng bằng $-q$. (b) Chứng tỏ phần điện tích nằm trong bán kính $s$ chiếm tỉ lệ $1 - z_0/\sqrt{s^2 + z_0^2}$. (c) \qty{90}{\%} điện tích nằm trong bán kính nào? (d) Tổng điện tích không phụ thuộc $z_0$. Dùng định luật Gauss cho một hộp lớn bao quanh điện tích và tấm để giải thích vì sao.
:::

::: exercise exr:grn-corner {level=3 kind=computation}
Hai tấm kim loại nối đất gặp nhau theo một góc vuông dọc trục $z$, và chiếm hai nửa mặt phẳng $x = 0$, $y \ge 0$ và $y = 0$, $x \ge 0$. Một điện tích $q = \qty{1.0}{nC}$ đặt ở $(a, a, 0)$ với $a = \qty{1.0}{cm}$ (@fig:grn-exr-corner). (a) Chứng tỏ rằng ba điện tích ảnh, $-q$ ở $(-a, a, 0)$, $-q$ ở $(a, -a, 0)$ và $+q$ ở $(-a, -a, 0)$, làm cho thế bằng không trên cả hai tấm. (b) Tìm lực tác dụng lên $q$, cả độ lớn lẫn hướng. (c) So sánh nó với lực của một tấm duy nhất ở khoảng cách $a$. (d) Với những góc nào giữa hai tấm thì một số hữu hạn điện tích ảnh là đủ?
:::

::: figure fig:grn-exr-corner {fig=f4-11-exr-corner width=0.8}
Góc vuông kim loại của @exr:grn-corner, nhìn dọc theo đường mà hai tấm gặp nhau. Điện tích $q$ nằm ở $(a, a)$ trong góc (màu nhấn), và ba điện tích ảnh, $-q$, $-q$ và $+q$, nằm ở các điểm đối xứng của nó trong ba góc phần tư còn lại (vòng tròn nét đứt).
:::

## Lan ra và truyền đi

::: exercise exr:grn-heat-peak {level=1 kind=computation}
Lấy thanh đồng của @ex:grn-iron, đường kính \qty{4.0}{mm}, được chạm với \qty{10}{J}. (a) Dùng @eq:grn-heat-peak để tìm xem một cảm biến ở \qty{4.5}{cm} nóng nhất vào lúc nào, và nóng thêm bao nhiêu. (b) Bây giờ thanh làm bằng nhôm, cùng kích thước, với $k = \qty{237}{W/(m.K)}$, $\rho = \qty{2700}{kg/m^3}$ và $c_p = \qty{897}{J/(kg.K)}$. Tìm giá trị đỉnh ở \qty{3}{cm}. (c) Nhôm dẫn nhiệt kém hơn đồng, vậy mà cảm biến lại nóng hơn. Vì sao?
:::

::: exercise exr:grn-lasting-source {level=2 kind=derivation}
Mỏ hàn của @ex:grn-iron được giữ yên trên thanh đồng và cấp cho nó một công suất không đổi $P = \qty{1.0}{W}$ kể từ $t = 0$. (a) Viết nguồn dưới dạng $q = P\,\delta(x)\,\Theta(t)$ và dùng @eq:grn-heat-response để chứng tỏ độ tăng nhiệt độ ngay dưới mỏ hàn là $T(0, t) = (P/\rho c_pA)\sqrt{t/(\pi D)}$. (b) Tính nó sau \qty{10}{s} và sau \qty{60}{s}. (c) Theo công thức này, độ tăng lớn mãi không dừng. Trong một thanh thật, điều gì chặn nó lại?
:::

::: exercise exr:grn-thunder {level=1 kind=estimation}
Tia chớp lóe lên, và \qty{3.0}{s} sau mới nghe tiếng sấm. (a) Chỗ sét đánh cách bao xa? Ánh sáng của nó đi mất bao lâu? (b) Có một quy tắc: đếm số giây rồi chia cho ba thì được số kilômét. Hãy kiểm tra nó. (c) Theo @eq:grn-retarded, nếu không khí không lấy đi chút năng lượng nào, tiếng sấm của một tia sét cách \qty{3}{km} yếu hơn tiếng sấm của một tia sét cách \qty{1}{km} bao nhiêu đêxiben?
:::

::: exercise exr:grn-flick {level=2 kind=computation}
Cú búng của @fig:grn-flick, \qty{2.0}{mN s} ở \qty{30}{cm}, được truyền cho sợi dây của @fig:grn-opening giữa hai cột, với $c = \qty{31.6}{m/s}$. (a) Thêm một cú búng ảnh $-\qty{2.0}{mN s}$ ở $-\qty{30}{cm}$, phía sau cột bên trái, và chứng tỏ tổng của hai bậc thang theo @eq:grn-wave-1d giữ cho sợi dây đứng yên tại $x = 0$ ở mọi thời điểm. (b) Tìm hình dạng sợi dây ở \qty{15}{ms}. (c) Cặp bậc thang này mô tả được cả sợi dây cho tới thời điểm nào?
:::

::: exercise exr:grn-pop-wall {level=2 kind=computation}
Quả bóng bay của @ex:grn-pop nổ cách một điện thoại \qty{2.0}{m}. Cả hai cùng cách một bức tường cứng \qty{1.0}{m}, bức tường phản xạ toàn bộ âm thanh. (a) Ở sát tường cứng, âm thanh chỉ làm không khí chuyển động dọc theo tường, và một ảnh của quả bóng nằm sau tường, cùng dấu, cho đúng điều đó. Ảnh nằm ở đâu? (b) Tiếng vọng tới lúc nào, và muộn hơn tiếng nổ trực tiếp bao lâu? (c) So với tiếng nổ trực tiếp, tiếng vọng cao bao nhiêu? (d) Vì sao ảnh của một điện tích trước tấm kim loại nối đất mang dấu ngược lại, còn ảnh của quả bóng thì cùng dấu?
:::

## Hàm Green từ các mode

::: exercise exr:grn-mode-sum {level=2 kind=derivation}
(a) Đặt $x = x' = L/2$ vào @eq:grn-modes. So sánh với cái lều ở giữa dây, $G = L/4$, và chứng tỏ $1 + 1/3^2 + 1/5^2 + \dots = \pi^2/8$. (b) Cần bao nhiêu số hạng của tổng này để đạt \qty{99}{\%} giá trị của nó? (c) Tổng cho sợi dây võng dưới trọng lượng riêng, @eq:grn-sag, có các số hạng giảm như $1/n^3$. Vì sao các số hạng của một tải trơn giảm nhanh hơn các số hạng của một túi?
:::

::: exercise exr:grn-shake-node {level=3 kind=derivation}
Máy rung của @ex:grn-shaker chạy ở tần số $2f_1$, nên $k = 2\pi/L$. (a) Dùng @eq:grn-modes-omega để chứng tỏ biên độ của điểm giữa là $(F_0/F_\mathrm{T})(2L/\pi^2)\sum 1/(n^2 - 4)$, lấy tổng theo các $n$ lẻ. (b) Chứng tỏ tổng này bằng không. (c) Máy rung đẩy liên tục, vậy mà điểm nó đẩy không hề chuyển động. Nó sinh công bao nhiêu, và vì sao sợi dây vẫn dao động được mà không cần nó?
:::

## Thí nghiệm: sợi dây dưới các tải

::: exercise exr:grn-lab-tension {level=1 kind=computation}
Trong thí nghiệm, một túi \qty{50}{g} treo ở giữa một sợi dây dài \qty{1.20}{m} làm nó võng xuống \qty{21}{mm}. (a) Tìm lực căng từ @eq:grn-lab-tension. (b) Dự đoán độ võng ngay dưới túi khi túi treo ở \qty{30}{cm}, và độ võng ở giữa dây khi đó. (c) Độ võng \qty{21}{mm} được đọc chính xác tới \qty{1}{mm}. Lực căng được biết chính xác tới đâu?
:::
