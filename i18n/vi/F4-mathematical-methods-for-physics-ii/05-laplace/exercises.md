---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/exercises.md
source_hash: "fcf6e45f"
translator: agent
reviewed_by: ""
---

## Phép biến đổi

::: exercise exr:lpl-predict-check {level=1 kind=computation}
Hãy quay lại @fig:lpl-predict và dự đoán của bạn. Mỗi hệ ở đó có $H(s) = (\sigma^2 + \omega^2)/\bigl((s - \sigma)^2 + \omega^2\bigr)$, với các cực tại $\sigma \pm i\omega$ tính bằng $\unit{ms^{-1}}$. Đáp ứng bậc thang của nó là $y = 1 - e^{\sigma t}\bigl(\cos\omega t - (\sigma/\omega)\sin\omega t\bigr)$. (a) Chứng tỏ rằng đỉnh đầu tiên đến tại $t = \pi/\omega$ và vượt quá $1$ một lượng $e^{\sigma\pi/\omega}$. (b) Tính thời điểm và độ cao của đỉnh cho A, B và C. (c) Đường cong nào ứng với cặp cực nào? Dự đoán của bạn có đúng không? (d) Điều gì quyết định mỗi đường cong ngân bao lâu?
:::

::: exercise exr:lpl-table-practice {level=1 kind=computation}
Dùng bảng và các quy tắc của nó để tìm biến đổi của (a) $4 - 3t + t^2$, (b) $e^{-2t}\sin 3t$, (c) $\cos^2 t$ và (d) $\sinh at$, với $a > 0$. Cho biết mỗi biến đổi tồn tại ở đâu.
:::

::: exercise exr:lpl-converge {level=1 kind=computation}
Biến đổi của (a) $e^{3t}$, (b) $e^{-3t}$, (c) $\cosh 2t$ và (d) $e^{t^2}$ tồn tại với những $s$ nào? Đánh dấu biên của mỗi nửa mặt phẳng, và cho biết cực nào nằm trên biên ấy.
:::

::: exercise exr:lpl-powers {level=2 kind=derivation}
(a) Lấy tích phân từng phần để chứng tỏ $\mathcal{L}\{t^n\} = (n/s)\,\mathcal{L}\{t^{n - 1}\}$, rồi suy ra @eq:lpl-power. (b) Đặt $t = x^2$ và dùng tích phân Gauss ở F3, Chương 3, để chứng tỏ $\mathcal{L}\{t^{-1/2}\} = \sqrt{\pi/s}$. (c) Dùng @eq:lpl-times-t để tìm $\mathcal{L}\{t^{1/2}\}$. (d) Kiểm tra (a) với $n = 3$ tại $s = 1$ bằng $\int_0^\infty t^3 e^{-t}\,\mathrm{d}t$, tính bằng tích phân từng phần.
:::

## Phương trình thành đại số

::: exercise exr:lpl-rl-switch {level=1 kind=computation}
Cuộn dây \qty{0.10}{H} mắc nối tiếp với \qty{50}{\Omega} được đóng vào \qty{5.0}{V} tại $t = 0$, trước đó không có dòng điện. Dòng điện tuân theo $L\,i' + R\,i = V_0$, như ở E1, Chương 11. (a) Biến đổi phương trình và giải tìm $I(s)$. (b) Tách $I(s)$ thành các phân thức và tìm $i(t)$. (c) Tìm hằng số thời gian, dòng điện cuối và thời điểm dòng điện đạt \qty{90}{\%} giá trị ấy. @fig:lpl-exr-rl vẽ dòng điện.
:::

::: figure fig:lpl-exr-rl {fig=f4-05-exr-rl width=1}
Dòng điện sau khi khóa nối \qty{5.0}{V} vào cuộn dây \qty{0.10}{H} mắc nối tiếp với \qty{50}{\Omega} (màu nhấn). Dòng điện tăng dần về \qty{100}{mA} (nét đứt) với hằng số thời gian \qty{2.0}{ms}, và vượt \qty{90}{mA} tại \qty{4.6}{ms} (chấm).
:::

::: exercise exr:lpl-thermometer {level=1 kind=computation}
Một nhiệt kế ở \qty{20}{°C} được nhúng vào nước \qty{80}{°C} tại $t = 0$. Số chỉ tuân theo $\tau\,T' + T = \qty{80}{°C}$, với $\tau = \qty{20}{s}$. (a) Tìm $T(s)$ và $T(t)$ bằng phép biến đổi. (b) Khi nào số chỉ cách đích không quá \qty{1}{\%} khoảng chênh ban đầu, tức trong khoảng \qty{0.6}{°C} quanh \qty{80}{°C}?
:::

::: exercise exr:lpl-free-oscillator {level=2 kind=computation}
(a) Giải $x'' + 4x = 0$ với $x(0) = 1$ và $x'(0) = 2$ bằng phép biến đổi, rồi tìm biên độ chuyển động. (b) Thêm tắt dần: giải $x'' + 2x' + 4x = 0$ với cùng điều kiện ban đầu. (c) Kiểm tra cả hai đáp số tại $t = 0$, cả giá trị lẫn độ dốc.
:::

## Trở về miền thời gian

::: exercise exr:lpl-fractions-practice {level=1 kind=computation}
Tìm các tín hiệu có biến đổi là (a) $(s + 3)/\bigl((s + 1)(s + 2)\bigr)$, (b) $1/\bigl(s^2(s + 1)\bigr)$ và (c) $(2s + 3)/(s^2 + 2s + 5)$. Kiểm tra giá trị của mỗi tín hiệu tại $t = 0$ bằng quy tắc giá trị đầu @eq:lpl-final-value.
:::

::: exercise exr:lpl-residue {level=2 kind=derivation}
(a) Chứng tỏ rằng quy tắc che @eq:lpl-cover-up cho $A_k = P(p_k)/Q'(p_k)$ khi $p_k$ là nghiệm đơn của $Q$. (b) Tìm biến đổi ngược của $F(s) = 1/\bigl((s + 1)(s + 2)(s + 3)\bigr)$ bằng quy tắc che. (c) Tìm cùng tín hiệu ấy như tổng các thặng dư của $F(s)\,e^{st}$. (d) Chứng tỏ $f(0) = 0$ và $f'(0) = 0$, rồi tìm $f''(0)$. Vì sao hai giá trị đầu bằng không?
:::

::: exercise exr:lpl-critical {level=2 kind=computation}
Giữ $L = \qty{100}{mH}$, $C = \qty{1.0}{\mu F}$ và bậc thang \qty{5.0}{V} của @ex:lpl-rlc-step, rồi thay đổi $R$. (a) Với $R$ nào thì hai cực gặp nhau trên trục thực? (b) Tại $R$ đó, tìm $v_C(t)$ từ các phân thức của $1/\bigl(s(s + 1)^2\bigr)$ ở @sec:lpl-partial-fractions, sau khi đổi thang. (c) Sau bao lâu thì $v_C$ ở yên trong khoảng \qty{2}{\%} quanh \qty{5}{V}? (d) Với $R = \qty{2000}{\Omega}$, tìm các cực và cùng thời gian ấy, chỉ giữ cực chậm. Điện trở nào trong ba điện trở ổn định trước? @fig:lpl-exr-critical vẽ ba đáp ứng bậc thang.
:::

::: figure fig:lpl-exr-critical {fig=f4-05-exr-critical width=1}
Đáp ứng bậc thang của mạch ở phần mở đầu với ba điện trở. Ở \qty{200}{\Omega} (nét liền), mạch ngân và chỉ ở yên trong khoảng \qty{2}{\%} quanh \qty{5}{V} sau \qty{3.54}{ms}. Ở \qty{632}{\Omega} (màu nhấn), các cực gặp nhau, và mạch ổn định trước nhất, sau \qty{1.84}{ms}. Ở \qty{2000}{\Omega} (nét đứt), điện áp bò lên chậm và ổn định sau \qty{7.68}{ms}.
:::

## Hàm truyền

::: exercise exr:lpl-inverted-control {level=3 kind=computation}
Một động cơ giữ cây gậy ở @ex:lpl-unstable. Nó đo góc nghiêng và thêm gia tốc góc $-K\theta - D\theta'$, để $\theta'' = 4\theta - K\theta - D\theta' + u$ với $t$ tính bằng giây. (a) Tìm hàm truyền từ cú đẩy $u$ đến góc nghiêng. (b) Với $K$ và $D$ nào thì gậy ổn định? (c) Tìm các cực khi $K = \qty{12}{s^{-2}}$ và $D = \qty{4}{s^{-1}}$. (d) Gậy bắt đầu đứng yên ở $\theta_0 = \qty{1}{mrad}$, không bị đẩy. Tìm $\theta(t)$, giá trị nhỏ nhất của nó và thời điểm đạt giá trị ấy. @fig:lpl-exr-control vẽ các cực và góc nghiêng.
:::

::: figure fig:lpl-exr-control {fig=f4-05-exr-control width=1}
Hồi tiếp dời các cực của cây gậy. (a) Các cực $\pm 2$ của gậy tự do (màu mực) và các cực $-2 \pm 2i$ khi có hồi tiếp của @exr:lpl-inverted-control (màu nhấn). (b) Góc nghiêng từ \qty{1}{mrad}: khi tự do, nó tăng như $\cosh 2t$ (nét đứt); khi có hồi tiếp (màu nhấn), nó quay về, hơi vượt xuống dưới không rồi ổn định.
:::

::: exercise exr:lpl-resonance {level=3 kind=derivation}
Dao động tử không ma sát, $x'' + x = \cos\omega t$, bắt đầu từ trạng thái nghỉ. (a) Tìm $X(s)$, và chứng tỏ $x(t) = (\cos t - \cos\omega t)/(\omega^2 - 1)$ khi $\omega \ne 1$. (b) Tại $\omega = 1$, $X(s)$ có các cực kép tại $\pm i$. Áp dụng @eq:lpl-times-t cho $1/(s^2 + 1)$ để chứng tỏ $x = \tfrac{1}{2}t\sin t$. (c) Với $\omega = 1{,}2$, tìm một cận của $|x|$ cho mọi thời điểm. So sánh nó với độ lớn của đáp ứng ở $\omega = 1$ tại $t = 40$. (d) Dùng các cực để giải thích vì sao một đáp ứng vẫn bị chặn còn đáp ứng kia thì không. @fig:lpl-exr-resonance vẽ cả hai.
:::

::: figure fig:lpl-exr-resonance {fig=f4-05-exr-resonance width=1}
Dao động tử không ma sát được kích thích từ trạng thái nghỉ. Tại $\omega = 1$ (màu nhấn), đáp ứng $\tfrac{1}{2}t\sin t$ tăng dần trong đường bao $\pm t/2$ (nét đứt). Tại $\omega = 1{,}2$ (nét liền), nó tạo phách và không bao giờ vượt $2/0{,}44 = 4{,}55$.
:::

## Độ trễ và tích chập

::: exercise exr:lpl-delay-practice {level=1 kind=computation}
Với $t$ tính bằng giây, tìm biến đổi của (a) $3\,\Theta(t - 2)$ và (b) $(t - 1)\,\Theta(t - 1)$. (c) Tìm tín hiệu có biến đổi $e^{-3s}/(s + 1)$. (d) Viết biến đổi của xung \qty{2}{V} từ $t = \qty{1}{s}$ tới $t = \qty{4}{s}$.
:::

::: exercise exr:lpl-convolution-check {level=2 kind=derivation}
(a) Tính $e^{-t} * e^{-2t}$ từ tích phân ở @sec:lpl-shifts, rồi kiểm tra kết quả bằng @eq:lpl-convolution. (b) Theo cả hai cách ấy, chứng tỏ $\Theta * e^{-at} = (1 - e^{-at})/a$ khi $t > 0$.
:::

::: exercise exr:lpl-ramp {level=2 kind=computation}
Mạch RC của @ex:lpl-rc-pulse, với $\tau = \qty{1.0}{ms}$ và tụ rỗng lúc đầu, được kích bằng hàm dốc $x = kt$ với $k = \qty{1}{V/ms}$. (a) Tìm $v_C(t)$. (b) Tìm $v_C$ tại \qty{5}{ms}, và điện áp trên tụ chậm sau đầu vào bao nhiêu. @fig:lpl-exr-ramp vẽ cả hai.
:::

::: figure fig:lpl-exr-ramp {fig=f4-05-exr-ramp width=1}
Hàm dốc \qty{1}{V/ms} (màu mực) đặt vào mạch RC với $\tau = \qty{1.0}{ms}$. Điện áp trên tụ (màu nhấn) xuất phát nằm ngang rồi bám theo, thấp hơn \qty{1}{V}, tức trễ $\tau$ theo thời gian (nét đứt).
:::

::: exercise exr:lpl-two-pulses {level=2 kind=computation}
Mạch RC của @ex:lpl-rc-pulse nhận hai xung \qty{5.0}{V}, mỗi xung dài \qty{1.0}{ms}. Chúng bắt đầu tại \qty{1.0}{ms} và \qty{3.0}{ms}. (a) Viết $V_C(s)$. (b) Tìm $v_C$ khi xung thứ hai kết thúc, và so sánh với đỉnh của xung đơn. @fig:lpl-exr-two-pulses vẽ đáp ứng.
:::

::: figure fig:lpl-exr-two-pulses {fig=f4-05-exr-two-pulses width=1}
Hai xung \qty{5.0}{V} đặt vào mạch RC với $\tau = \qty{1.0}{ms}$. Đầu vào vẽ bằng màu mực, điện áp trên tụ bằng màu nhấn. Đỉnh thứ hai, \qty{3.59}{V}, cao hơn đỉnh thứ nhất, \qty{3.16}{V} (nét đứt), vì tụ vẫn giữ \qty{0.43}{V} từ xung thứ nhất.
:::

## Mạch điện trong mặt phẳng s

::: exercise exr:lpl-rl-divider {level=1 kind=computation}
Điện trở \qty{100}{\Omega} và cuộn cảm \qty{10}{mH} mắc nối tiếp được kích bằng điện áp $x$. (a) Tìm hàm truyền tới điện áp trên điện trở, và cực của hàm ấy. (b) Tìm điện áp ấy sau bậc thang \qty{2.0}{V}. (c) Tìm hàm truyền tới điện áp trên cuộn cảm. Điện áp này dừng ở đâu, và vì sao?
:::

::: exercise exr:lpl-charged-start {level=2 kind=computation}
Mạch ở phần mở đầu không có nguồn: một sợi dây thay chỗ nguồn. Tụ bắt đầu ở $v_0 = \qty{5.0}{V}$ và chưa có dòng, rồi khóa đóng tại $t = 0$. (a) Dùng nguồn $v_0/s$ của @sec:lpl-circuits để tìm $V_C(s)$. (b) Tìm $v_C(t)$. (c) Khi nào $v_C$ chạm không lần đầu, và giá trị thấp nhất là bao nhiêu? (d) Chứng tỏ $v_C$ bằng \qty{5}{V} trừ đáp ứng bậc thang của @ex:lpl-rlc-step. @fig:lpl-exr-charged vẽ $v_C$.
:::

::: figure fig:lpl-exr-charged {fig=f4-05-exr-charged width=1}
Tụ đã nạp dao động tắt dần qua mạch ở phần mở đầu. Điện áp trên tụ (màu nhấn) bắt đầu ở \qty{5.0}{V}, qua không tại \qty{0.631}{ms} và xuống \qty{-1.75}{V} tại \qty{1.047}{ms}. Điện tích trên hai bản đã đổi dấu. Đường bao $\pm 5\sqrt{10/9}\,e^{-\alpha t}$ (nét đứt) chặn dao động.
:::

::: exercise exr:lpl-overshoot-design {level=3 kind=derivation}
Người thiết kế muốn bậc thang của mạch RLC nối tiếp chỉ vượt \qty{10}{\%}. (a) Chứng tỏ độ vượt của đỉnh đầu tiên bằng $e^{-\pi\alpha/\omega_\mathrm{d}}$ lần bậc thang. (b) Viết tỉ lệ này theo $Q = \omega_0/2\alpha$. (c) Với $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$, tìm $R$ cho độ vượt \qty{10}{\%}, và thời điểm của đỉnh. @fig:lpl-exr-overshoot vẽ độ vượt theo $R$.
:::

::: figure fig:lpl-exr-overshoot {fig=f4-05-exr-overshoot width=1}
Độ vượt của bậc thang theo $R$, với $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$. Độ vượt giảm từ \qty{100}{\%} tại $R = 0$ về không tại $R_\mathrm{c} = \qty{632}{\Omega}$. Các chấm đánh dấu \qty{35.1}{\%} tại \qty{200}{\Omega} và \qty{10}{\%} tại \qty{374}{\Omega}.
:::

## Bài thực hành

::: exercise exr:lpl-lab-poles {level=2 kind=computation}
Dùng kết quả của @sec:lpl-rlc-lab. (a) Từ $T_\mathrm{d} = \qty{2.0941}{ms}$ và $\Lambda = 2{,}0943$, tìm $\alpha$, $\omega_\mathrm{d}$, các cực và $Q$. (b) Người đọc khác, với cùng cuộn cảm \qty{100}{mH}, đo được $T_\mathrm{d} = \qty{2.12}{ms}$ và $\Lambda = 2{,}6$. Tìm điện trở tổng và điện dung của mạch ấy.
:::

::: exercise exr:lpl-lab-sampling {level=3 kind=computation}
Bài thực hành lấy mẫu sau mỗi $\Delta = \qty{110}{\mu s}$, nên mẫu cao nhất có thể lệch khỏi đỉnh đầu tới $\Delta/2$. (a) Chứng tỏ rằng gần đỉnh tại $t_\mathrm{p} = \pi/\omega_\mathrm{d}$, độ vượt bằng $A_1\bigl[1 - \tfrac{1}{2}\omega_0^2(t - t_\mathrm{p})^2\bigr]$ tới bậc hai. (b) Mẫu cao nhất có thể đọc thấp tới đâu, tính theo phần của $A_1$? (c) Khoảng $\Delta$ nào giữ sai số này dưới \qty{0.1}{\%} mà không cần parabol? @fig:lpl-exr-sampling cho thấy các mẫu gần đỉnh.
:::

::: figure fig:lpl-exr-sampling {fig=f4-05-exr-sampling width=1}
Đỉnh đầu tiên của dao động trong bài thực hành, lấy từ mô hình, với các mẫu sau mỗi \qty{110}{\mu s} (chấm). Mẫu cao nhất, tại \qty{1.10}{ms}, đọc \qty{6.731}{V}. Parabol qua mẫu ấy và hai mẫu kề (nét đứt) có đỉnh tại \qty{6.7515}{V}, gần đỉnh thật \qty{6.7546}{V} tại \qty{1.047}{ms}.
:::
