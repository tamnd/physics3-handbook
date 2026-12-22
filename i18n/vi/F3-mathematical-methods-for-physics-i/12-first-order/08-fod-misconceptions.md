---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/12-first-order/08-fod-misconceptions.md
source_hash: "73ac52c8"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về phương trình bậc nhất là phổ biến, cả ở những sinh viên biết giải chúng. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:fod-constant-rate (Một vật nguội đi với tốc độ không đổi)
Tốc độ tỉ lệ với phần vượt so với nhiệt độ phòng, và phần vượt giảm dần (@eq:fod-cooling). Cà phê của @ex:fod-coffee mất \qty{20}{°C} trong mười phút đầu, trong khi phần vượt của nó giảm từ \qty{60}{°C} xuống \qty{40}{°C}; trong mười phút tiếp theo nó mất một phần ba của \qty{40}{°C}, tức \qty{13.33}{°C}. Ở phút thứ hai mươi nó ở \qty{46.67}{°C}, không phải \qty{40}{°C}, và nó đạt \qty{40}{°C} sau \qty{27.10}{min} (@fig:fod-predict, @sec:fod-separable).
:::

::: misconception mis:fod-half-life-amount (Chu kì bán rã phụ thuộc vào lượng còn lại)
Với một sự phân rã có tốc độ tỉ lệ với lượng chất, $N(t + \tau\ln 2) = N(t)/2$ với mọi $t$ và mọi $N_0$ (@eq:fod-half-life, @sec:fod-separable): một gam radon-222 và một micrôgam radon-222 đều giảm một nửa sau \qty{3.8232}{d}. Một thời gian giảm một nửa thay đổi là dấu hiệu của một định luật khác, như đối lưu tự nhiên của @sec:fod-limits, nơi mỗi lần phần vượt giảm một nửa kéo dài gấp 1,189 lần lần trước.
:::

::: misconception mis:fod-no-limit (Một vật rơi trong không khí ngày càng nhanh hơn mãi)
Lực cản tăng theo tốc độ cho tới khi nó bằng trọng lượng, và khi đó tốc độ thôi tăng (@sec:fod-drag). Chiếc giấy lọc cà phê của @ex:fod-filter đạt 95 phần trăm tốc độ giới hạn \qty{1.20}{m/s} của nó sau \qty{0.224}{s} và \qty{0.171}{m}. Một hòn đá cũng có tốc độ giới hạn; tốc độ này lớn hơn, và một cú rơi ngắn kết thúc trước khi hòn đá tới gần nó.
:::

::: misconception mis:fod-small-step (Bước Euler càng nhỏ càng tốt)
Sai số của phương pháp Euler giảm tỉ lệ với $h$ chỉ khi phép tính số học là chính xác (@sec:fod-euler). Máy tính lưu một nhiệt độ gần \qty{50}{°C} dưới dạng một số có độ chính xác kép, và các số này cách nhau \qty{7.1e-15}{°C} ở đó. Cà phê ở \qty{50}{°C} nguội với tốc độ \qty{1.216}{°C/min}; với $h = \qty{1e-15}{min}$, bước $hf$, \qty{1.2e-15}{°C}, nhỏ hơn một nửa khoảng cách đó, và tổng được làm tròn trở lại \qty{50}{°C}: cà phê tính được không bao giờ nguội. Từ lâu trước đó, sai số làm tròn của nhiều bước đã cộng dồn lại, và điều này đặt ra một bước tốt nhất cho mỗi phương pháp.
:::

::: misconception mis:fod-never-ends (Một hàm mũ không bao giờ kết thúc, nên hằng số thời gian của nó vô dụng)
Phần vượt giảm còn 5,0 phần trăm sau $3\tau$ và còn 0,67 phần trăm sau $5\tau$ (@sec:fod-separable). Phần vượt \qty{60}{°C} của cà phê giảm xuống dưới \qty{0.1}{°C}, mức mà một nhiệt kế nhà bếp phân giải được, sau $\tau\ln 600 = 6{,}40\,\tau$, tức \qty{157.8}{min}: với mọi phép đo, sự nguội đi đã kết thúc. Hằng số thời gian cho biết điều đó xảy ra sớm đến đâu, và nó là con số mà bài thực hành đo (@lab:fod-cooling-mug).
:::

::: misconception mis:fod-room-no-role (Nhiệt độ phòng không đóng vai trò gì)
Tốc độ tỉ lệ với $T - T_\mathrm{a}$, không phải với $T$ (@eq:fod-cooling): cà phê ở \qty{80}{°C} nguội nhanh gấp đôi trong một căn phòng ở \qty{20}{°C} so với trong một căn phòng ở \qty{50}{°C}. Nhiệt độ phòng cũng đi vào phép phân tích. Trong bài thực hành, một sai số \qty{0.2}{°C} của $T_\mathrm{a}$ làm dịch hằng số thời gian ở phần cuối đi \qty{0.33}{min}, hơn ba lần sai số của nó từ độ tản (@lab:fod-cooling-mug, @sec:fod-limits).
:::
