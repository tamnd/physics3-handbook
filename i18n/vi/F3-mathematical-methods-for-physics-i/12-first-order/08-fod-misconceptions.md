---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/12-first-order/08-fod-misconceptions.md
source_hash: "4e9bb31c"
translator: agent
reviewed_by: ""
---

Cốc cà phê, tờ giấy lọc và bài thực hành đã cho bạn các con số để kiểm tra sáu ý tưởng dưới đây. Với mỗi ý tưởng, hãy tìm con số bác bỏ nó trước khi đọc tiếp.

::: misconception mis:fod-constant-rate (Một vật nguội đi với tốc độ không đổi)
Tốc độ tỉ lệ với phần vượt so với nhiệt độ phòng, và phần vượt giảm dần (@eq:fod-cooling). Cà phê của @ex:fod-coffee giảm \qty{20}{°C} trong mười phút đầu, tức một phần ba của phần vượt \qty{60}{°C}. Trong mười phút tiếp theo nó giảm một phần ba của \qty{40}{°C} còn lại, tức \qty{13.33}{°C}. Ở phút thứ hai mươi cà phê ở \qty{46.67}{°C}, không phải \qty{40}{°C}, và phải sau \qty{27.10}{min} nó mới xuống tới \qty{40}{°C} (@fig:fod-predict, @sec:fod-separable).
:::

::: misconception mis:fod-half-life-amount (Chu kì bán rã phụ thuộc vào lượng còn lại)
Với một sự phân rã có tốc độ tỉ lệ với lượng chất, $N(t + \tau\ln 2) = N(t)/2$ với mọi $t$ và mọi $N_0$ (@eq:fod-half-life, @sec:fod-separable). Một gam radon-222 và một micrôgam radon-222 đều giảm một nửa sau \qty{3.8232}{d}. Nếu thời gian giảm một nửa thay đổi, đó là dấu hiệu của một định luật khác. Chẳng hạn trong đối lưu tự nhiên của @sec:fod-limits, mỗi lần phần vượt giảm một nửa lâu gấp 1,189 lần thời gian của lần trước.
:::

::: misconception mis:fod-no-limit (Một vật rơi trong không khí ngày càng nhanh hơn mãi)
Lực cản tăng theo tốc độ cho tới khi bằng trọng lượng, và khi đó tốc độ thôi tăng (@sec:fod-drag). Tờ giấy lọc cà phê của @ex:fod-filter đạt 95 phần trăm tốc độ giới hạn \qty{1.20}{m/s} sau \qty{0.224}{s} và \qty{0.171}{m}. Một hòn đá cũng có tốc độ giới hạn. Tốc độ này lớn hơn nhiều, và nếu rơi từ thấp thì hòn đá chạm đất trước khi tới gần nó.
:::

::: misconception mis:fod-small-step (Bước Euler càng nhỏ càng tốt)
Sai số của phương pháp Euler giảm tỉ lệ với $h$ chỉ khi phép tính số học là chính xác (@sec:fod-euler). Gần \qty{50}{°C}, các số mà máy tính lưu được ở độ chính xác kép cách nhau \qty{7.1e-15}{°C}. Cà phê ở \qty{50}{°C} nguội với tốc độ \qty{1.216}{°C/min}. Với $h = \qty{1e-15}{min}$, bước $hf$ là \qty{1.2e-15}{°C}, nhỏ hơn một nửa khoảng cách đó, và tổng lại được làm tròn về \qty{50}{°C}. Cà phê trong máy tính không bao giờ nguội. Ngay ở những bước dài hơn thế nhiều, sai số làm tròn của nhiều bước đã cộng dồn lại. Vì vậy mỗi phương pháp có một bước tốt nhất.
:::

::: misconception mis:fod-never-ends (Một hàm mũ không bao giờ kết thúc, nên hằng số thời gian của nó vô dụng)
Phần vượt giảm còn 5,0 phần trăm sau $3\tau$ và còn 0,67 phần trăm sau $5\tau$ (@sec:fod-separable). Một nhiệt kế nhà bếp phân biệt được \qty{0.1}{°C}. Phần vượt \qty{60}{°C} của cà phê xuống dưới mức đó sau $\tau\ln 600 = 6{,}40\,\tau$, tức \qty{157.8}{min}. Từ lúc ấy nhiệt kế của bạn không phân biệt được cà phê với căn phòng nữa. Hằng số thời gian cho biết bao lâu thì điều đó xảy ra, và đó là con số mà bài thực hành đo (@lab:fod-cooling-mug).
:::

::: misconception mis:fod-room-no-role (Nhiệt độ phòng không đóng vai trò gì)
Tốc độ tỉ lệ với $T - T_\mathrm{a}$, không phải với $T$ (@eq:fod-cooling): cà phê ở \qty{80}{°C} nguội nhanh gấp đôi trong một căn phòng ở \qty{20}{°C} so với trong một căn phòng ở \qty{50}{°C}. Khi phân tích bạn cũng cần nhiệt độ phòng. Trong bài thực hành, sai số \qty{0.2}{°C} của $T_\mathrm{a}$ làm hằng số thời gian ở phần cuối dịch đi \qty{0.33}{min}, hơn ba lần sai số do phân tán (@lab:fod-cooling-mug, @sec:fod-limits).
:::
