---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/exercises.md
source_hash: "276b8c98"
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
Một nhiệt kế ở \qty{20}{°C} được nhúng vào nước \qty{80}{°C} tại $t = 0$. Số chỉ của nó tuân theo $\tau\,T' + T = \qty{80}{°C}$, với $\tau = \qty{20}{s}$. (a) Tìm $T(s)$ và $T(t)$ bằng phép biến đổi. (b) Khi nào số chỉ cách đích không quá \qty{1}{\%} khoảng chênh ban đầu, tức trong khoảng \qty{0.6}{°C} quanh \qty{80}{°C}?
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
