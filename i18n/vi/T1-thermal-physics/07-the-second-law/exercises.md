---
title: Bài tập
source: content/T1-thermal-physics/07-the-second-law/exercises.md
source_hash: "42433545"
translator: agent
reviewed_by: ""
---

## Những quá trình chỉ đi một chiều

::: exercise exr:sdl-sort {level=1 kind=context}
Với mỗi quá trình sau, hãy nói nó thuận nghịch hay không thuận nghịch, và gọi tên nguồn gốc của mỗi tính không thuận nghịch. (a) Một cuốn sách trượt trên mặt bàn rồi dừng. (b) Khí lí tưởng trong xilanh có pit-tông không cọ xát bị nén chậm, khi tiếp xúc với một bể ở đúng nhiệt độ của nó. (c) Một thìa đường tan trong trà. (d) Một con lắc dao động trong chân không, trên một trục quay không ma sát.
:::

::: exercise exr:sdl-tea-work {level=1 kind=estimation}
Một cốc chứa \qty{0.30}{kg} trà ở \qty{80}{°C} trong căn phòng ở \qty{20}{°C}. Coi trà là nước. (a) Dùng @eq:sdl-max-work để tìm công lớn nhất mà một động cơ bất kì lấy được từ trà khi nó nguội. (b) Cốc và trà có khối lượng \qty{0.60}{kg}. Công ấy nâng chúng lên được bao cao? (c) Vì sao một cốc trà đang nguội không bao giờ nhảy khỏi mặt bàn?
:::

::: exercise exr:sdl-undo-more {level=1 kind=computation}
\qty{0.50}{mol} khí lí tưởng ở \qty{290}{K} giãn nở tự do vào chân không, từ \qty{4.0}{L} tới \qty{12.0}{L}. (a) Tìm độ biến thiên nội năng và nhiệt độ của khí. (b) Tìm công nhỏ nhất mà pit-tông phải thực hiện để đưa khí về \qty{4.0}{L} ở \qty{290}{K}. (c) Công ấy cuối cùng đi đâu?
:::

## Kelvin và Clausius

::: exercise exr:sdl-lamp {level=1 kind=context}
Một thiết bị được quảng cáo là thắp sáng một bóng đèn \qty{5}{W} bằng hơi ấm của không khí trong phòng, không cần pin hay nguồn nào khác. (a) Nó có vi phạm nguyên lí thứ nhất không? (b) Nó vi phạm phát biểu nào của nguyên lí thứ hai, và vì sao? (c) Thiết bị có thể chạy nếu có thêm một thứ. Đó là thứ gì?
:::

::: exercise exr:sdl-kelvin-to-clausius {level=2 kind=derivation}
Cỗ máy K vi phạm phát biểu Kelvin. Mỗi chu trình, nó lấy \qty{40}{J} từ nguồn nóng và sinh công \qty{40}{J}. Công ấy chạy một tủ lạnh F, tủ lạnh này lấy \qty{60}{J} từ nguồn lạnh và nhả \qty{100}{J} cho nguồn nóng. (a) Kiểm tra nguyên lí thứ nhất cho F. (b) Tìm nhiệt lượng thực mà mỗi nguồn nhận hay mất trong một chu trình của cặp máy, và công thực. (c) Cặp máy vi phạm phát biểu nào? So sánh với @der:sdl-equivalence.
:::

::: exercise exr:sdl-claims {level=1 kind=context}
@fig:sdl-claims vẽ ba động cơ mà các nhà phát minh nói rằng mình đã chế tạo. Mỗi động cơ chạy giữa \qty{500}{K} và \qty{300}{K}. (a) Tìm hiệu suất mà mỗi người tuyên bố. (b) Động cơ nào vi phạm nguyên lí thứ nhất? (c) Động cơ nào thoả mãn nguyên lí thứ nhất nhưng vi phạm định lí Carnot? (d) Động cơ nào có thể chế tạo được?
:::

::: figure fig:sdl-claims {fig=t1-07-claims width=1}
Ba động cơ được tuyên bố, chạy giữa \qty{500}{K} và \qty{300}{K}, với các năng lượng của một chu trình. (a) Vào \qty{1000}{J}, công \qty{300}{J} và ra \qty{700}{J}. (b) Vào \qty{1000}{J}, công \qty{450}{J} và ra \qty{550}{J}. (c) Vào \qty{1000}{J}, công \qty{400}{J} và ra \qty{700}{J}.
:::

## Định lí Carnot

::: exercise exr:sdl-theorem-numbers {level=1 kind=computation}
Hai nguồn nhiệt ở \qty{600}{K} và \qty{300}{K}. Động cơ X được cho là có $\eta_\mathrm{X} = 0{,}60$. Mỗi chu trình, nó lấy \qty{100}{J}, và công của nó cho một động cơ thuận nghịch R chạy ngược. (a) Tìm $\eta_\mathrm{R}$. (b) Tìm các nhiệt lượng mà R nhận vào và nhả ra. (c) Tìm nhiệt lượng thực truyền giữa hai nguồn trong một chu trình của cặp máy, và nói nó vi phạm phát biểu nào.
:::

::: exercise exr:sdl-two-stage {level=2 kind=derivation}
Động cơ thuận nghịch A chạy giữa \qty{600}{K} và \qty{400}{K}. Toàn bộ nhiệt lượng nó nhả ra ở \qty{400}{K} đi vào động cơ thuận nghịch thứ hai B, động cơ này nhả nhiệt ở \qty{300}{K}. (a) Tìm hiệu suất của mỗi động cơ. (b) Tìm hiệu suất của cặp máy. (c) Chứng tỏ rằng với ba nhiệt độ bất kì, hai động cơ thuận nghịch mắc nối tiếp có hiệu suất bằng một động cơ thuận nghịch chạy giữa hai nhiệt độ ngoài cùng.
:::

::: exercise exr:sdl-fridge-limits {level=1 kind=computation}
Căn bếp ở \qty{295}{K}. (a) Dùng @eq:sdl-fridge-limit để tìm nhiệt lượng lớn nhất mà tủ lạnh chuyển được cho mỗi jun công, từ \qty{277}{K} và từ ngăn đá ở \qty{255}{K}. (b) Một tủ đông phải lấy \qty{50}{W} nhiệt từ bên trong. Tìm công suất điện nhỏ nhất mà nó cần. (c) Vì sao tủ đông tốn điện hơn tủ lạnh cùng cỡ?
:::

::: exercise exr:sdl-bath-work {level=2 kind=computation}
Một ấm chứa \qty{1.0}{kg} nước ở \qty{100}{°C}. Bên cạnh có một bể lớn nước đá lẫn nước ở \qty{0}{°C}. (a) Tìm nhiệt lượng nước nhả ra khi nguội tới \qty{0}{°C}. (b) Tìm công lớn nhất mà một động cơ bất kì lấy được từ nó. (c) Công ấy bằng bao nhiêu phần nhiệt lượng? So sánh với hiệu suất Carnot lúc đầu.
:::

::: exercise exr:sdl-two-cups {level=3 kind=derivation}
Hai cốc, mỗi cốc chứa \qty{0.20}{kg} nước, một cốc ở \qty{80}{°C} và một cốc ở \qty{20}{°C}. Một động cơ thuận nghịch chạy giữa chúng, không có gì khác, cho tới khi hai cốc cùng một nhiệt độ $T_\mathrm{f}$. (a) Trong mỗi chu trình nhỏ, động cơ lấy $\delta Q_1$ từ cốc nóng và nhả $\delta Q_2$ cho cốc lạnh. Dùng @eq:sdl-thermodynamic-temperature để chứng tỏ rằng $T_1 T_2$ không đổi, do đó $T_\mathrm{f} = \sqrt{T_1 T_2}$. (b) Tìm $T_\mathrm{f}$ và công. (c) Trộn hai cốc không qua động cơ, nước đạt \qty{50}{°C}. Vì sao $T_\mathrm{f}$ thấp hơn?
:::

::: exercise exr:sdl-chain-program {level=2 kind=computation}
Viết một chương trình ngắn, bằng Go hay một ngôn ngữ khác, làm nguội cốc nước của @ex:sdl-max-work qua một chuỗi $n$ động cơ thuận nghịch. Chia độ giảm \qty{70}{K} thành $n$ bậc bằng nhau. Cho mỗi động cơ lấy nhiệt lượng của một bậc ở nhiệt độ đáy của bậc ấy, vì nhiệt chỉ chảy vào nó từ nước ấm hơn. (a) Tìm tổng công với $n = 10$, 100 và 1000. (b) So sánh nó với @eq:sdl-max-work. Vì sao chuỗi không bao giờ vượt được giá trị ấy? (c) Phần thiếu hụt giảm đi bao nhiêu lần khi $n$ tăng gấp mười?
:::

## Nhiệt độ nhiệt động lực học

::: exercise exr:sdl-nitrogen {level=1 kind=computation}
Một động cơ thuận nghịch chạy giữa một bình điểm ba của nước và một bình nitơ lỏng đang sôi. Mỗi chu trình, nó lấy \qty{1000}{J} từ bình điểm ba và nhả \qty{283.2}{J} cho nitơ. (a) Tìm nhiệt độ của nitơ. (b) Tìm hiệu suất của động cơ. (c) Nhiệt kế khí nạp nitơ có đo được nhiệt độ này không?
:::

::: exercise exr:sdl-chain-steps {level=1 kind=computation}
Một chuỗi động cơ thuận nghịch, như ở @fig:sdl-chain, bắt đầu với \qty{300}{J} lấy ở \qty{600}{K}. Mỗi động cơ sinh công \qty{50}{J}. (a) Tìm bậc nhiệt độ. (b) Tìm nhiệt độ của các nguồn và nhiệt lượng tới mỗi nguồn. (c) Chuỗi chứa được bao nhiêu động cơ?
:::

::: exercise exr:sdl-thomson-1848 {level=3 kind=derivation}
Thang đo đầu tiên năm 1848 của Thomson đòi hỏi rằng một đơn vị nhiệt rơi qua một độ cho cùng một công ở mọi độ cao trên thang. (a) Một động cơ thuận nghịch lấy nhiệt lượng $Q$ ở $T$ và nhả nhiệt ở $T - \mathrm{d}T$. Chứng tỏ rằng công của nó là $Q\,\mathrm{d}T/T$. (b) Gọi $\theta$ là thang đo mà trên đó các bậc bằng nhau của $\theta$ cho công bằng nhau với mỗi đơn vị nhiệt nhận vào. Chứng tỏ rằng $\theta = a\ln T + b$. (c) Chọn $a$ và $b$ sao cho $\theta$ bằng 0 ở \qty{273.15}{K} và bằng 100 ở \qty{373.15}{K}. Tìm $\theta$ ở \qty{1000}{K}, và nói độ không tuyệt đối nằm ở đâu trên thang này.
:::

## Thực hành: mô-đun Peltier

::: exercise exr:sdl-lab-minute7 {level=2 kind=data}
Dùng @tbl:sdl-lab-engine. (a) Từ độ giảm nhiệt độ của cốc giữa phút 6 và phút 8, tìm nhiệt lượng cốc mất mỗi giây. Lấy lượng mất vào không khí là $0{,}12 \times (60{,}75 - 21) = \qty{4.77}{W}$, rồi tìm $\Phi_\mathrm{h}$. (b) Tìm công suất điện và hiệu suất ở phút 7. (c) Tìm hiệu suất Carnot giữa cốc và bát ở phút 7. Mô-đun có gần giới hạn ấy hơn so với ở phút 3 không?
:::

::: exercise exr:sdl-lab-early {level=2 kind=data}
Dùng @tbl:sdl-lab-fridge cho hai phút đầu của phần 2. (a) Trong khoảng thời gian ấy, không khí truyền cho cốc khoảng \qty{19}{J}. Tìm $Q_\mathrm{c}$. (b) Lấy cường độ dòng điện là trung bình của hai số đọc. Tìm công và tỉ số $Q_\mathrm{c}/W_\mathrm{in}$. (c) Tìm giới hạn thuận nghịch ở phút 2, và phần giới hạn ấy mà mô-đun đạt được. Vì sao phần ấy nhỏ hơn nhiều so với lúc cuối lần chạy?
:::
