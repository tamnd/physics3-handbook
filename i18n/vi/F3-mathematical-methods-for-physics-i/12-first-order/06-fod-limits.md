---
title: Khi mô hình không còn đúng
source: content/F3-mathematical-methods-for-physics-i/12-first-order/06-fod-limits.md
source_hash: "71e48b9d"
translator: agent
reviewed_by: ""
---

Đậy nắp lên cốc cà phê thì cà phê nóng lâu hơn. Vậy hơi nước trước đó thoát ra hẳn đã mang nhiệt đi, mà định luật làm nguội Newton, @eq:fod-cooling, không nói gì về chuyện này. Định luật ấy dựa trên hai điều kiện. Vật có một nhiệt độ chung, và nó mất nhiệt với tốc độ tỉ lệ với phần vượt $\Delta = T - T_\mathrm{a}$ so với nhiệt độ phòng. Một chiếc cốc thật không thỏa đúng điều kiện nào. Phần này trình bày hai cách mất nhiệt làm điều kiện thứ hai không còn đúng, và cách nhận ra chúng trên đồ thị logarit của các số đọc.

## Đối lưu tự nhiên

Không khí chạm vào cốc ấm lên, bay lên và mang nhiệt đi. Cốc càng nóng thì không khí bay lên càng nhanh và mang đi càng nhiều nhiệt. Trong một lớp không khí bay lên và chảy tầng, hệ số truyền nhiệt tăng theo căn bậc bốn của phần vượt [@bergman2011]. Khi đó tốc độ mất nhiệt tỉ lệ với $\Delta^{5/4}$, không phải với $\Delta$. Với hằng số thời gian $\tau_0$ tại phần vượt ban đầu $\Delta_0$,
$$ \frac{\mathrm{d}\Delta}{\mathrm{d}t} = -\frac{\Delta}{\tau_0}\left(\frac{\Delta}{\Delta_0}\right)^{1/4} . $$ {#eq:fod-convection}
Phương trình này tách biến được, và @exr:fod-convection giải nó. Chia $\Delta$ cho tốc độ mất nhiệt, ta được hằng số thời gian tức thời, $\tau_0(\Delta_0/\Delta)^{1/4}$. Hằng số này tăng dần khi cốc nguội đi. Vì thế thời gian để phần vượt giảm một nửa không phải là một con số cố định: mỗi lần giảm một nửa lâu gấp $2^{1/4} = 1{,}189$ lần thời gian của lần trước. Chu kì bán rã của @eq:fod-half-life chỉ không đổi khi tốc độ mất tỉ lệ với lượng còn lại.

## Sự bay hơi và nắp đậy

Từ một cốc để hở, nước còn bay hơi vào không khí, và mỗi gam nước bay đi mang theo nhiệt hóa hơi. Nước bay hơi nhanh hay chậm tùy vào áp suất hơi bão hòa $p_\mathrm{s}$ ở mặt nước. Áp suất này tăng rất nhanh theo nhiệt độ: \qty{2.34}{kPa} ở \qty{20}{°C}, \qty{7.39}{kPa} ở \qty{40}{°C} và \qty{47.4}{kPa} ở \qty{80}{°C} [@wagner2002]. Mô hình của chúng tôi cho cốc để hở có hai cách mất nhiệt. Tiếp xúc và bức xạ tuân theo định luật Newton với hằng số thời gian $\tau = \qty{40}{min}$. Sự bay hơi góp thêm một phần tỉ lệ với $p_\mathrm{s}(T) - p_\mathrm{s}(T_\mathrm{a})$:
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -\frac{T - T_\mathrm{a} + b\,\bigl(p_\mathrm{s}(T) - p_\mathrm{s}(T_\mathrm{a})\bigr)}{\tau} . $$ {#eq:fod-evaporation}
Chúng tôi chọn hằng số $b = \qty{1.331}{°C/kPa}$ sao cho ở \qty{80}{°C}, trong phòng \qty{20}{°C}, sự bay hơi chiếm một nửa lượng nhiệt mất đi. Đó là một giả thiết của mô hình, không phải một giá trị đo được. Nắp đậy chặn sự bay hơi, và khi đó chỉ còn định luật Newton với $\tau = \qty{40}{min}$. Trong mô hình, sự bay hơi dừng lại khi cà phê nguội tới nhiệt độ phòng. Không khí thật chưa bão hòa hơi nước, nên một cốc để hở thật vẫn tiếp tục bay hơi và cuối cùng lạnh hơn phòng một chút.

@eq:fod-evaporation tách biến được, nhưng tích phân của nó không có dạng đóng. Vì vậy chúng tôi tính các đường cong của @fig:fod-lid bằng phương pháp Runge-Kutta cổ điển, một phương pháp cấp 4, với bước \qty{0.01}{min}. Dùng bước ngắn hơn mười lần, nhiệt độ tại \qty{60}{min} thay đổi chưa tới \qty{1e-12}{°C}. Cốc để hở xuống tới \qty{40}{°C} tại \qty{28.6}{min}, còn cốc có nắp tại $\tau\ln 3 = \qty{43.9}{min}$. Hằng số thời gian tức thời của cốc để hở, $(T - T_\mathrm{a})$ chia cho tốc độ nguội, là \qty{20.0}{min} ở \qty{80}{°C}, \qty{29.9}{min} ở \qty{40}{°C} và \qty{31.9}{min} ở \qty{30}{°C}. Nó tăng vì sự bay hơi chiếm một phần ngày càng nhỏ trong lượng nhiệt mất đi.

::: figure fig:fod-lid {fig=f3-12-lid width=1}
Một cốc để hở và một cốc có nắp trong mô hình @eq:fod-evaporation, cả hai bắt đầu từ \qty{80}{°C} trong một căn phòng ở \qty{20}{°C} (nét đứt), được tính bằng máy. (a) Nhiệt độ: cốc để hở xuống tới \qty{40}{°C} tại \qty{28.6}{min}, cốc có nắp tại \qty{43.9}{min}. (b) Logarit của phần vượt trên nhiệt độ phòng, $\Delta/\Delta_0$ với $\Delta_0 = \qty{60}{°C}$: với cốc có nắp là một đường thẳng có độ dốc $-1/\tau$, với cốc để hở là một đường cong lúc đầu dốc gấp đôi.
:::

## Sai số của phép khớp

Để kiểm tra định luật bằng các số đọc, hãy vẽ $\ln(T - T_\mathrm{a})$ theo $t$. Theo @eq:fod-cooling-solution đó là một đường thẳng có độ dốc $-1/\tau$, và phép khớp bình phương tối thiểu cho ta độ dốc cùng độ bất định [@taylor1997]. Đồ thị này có thể đánh lừa bạn theo hai cách.

Thứ nhất, các điểm nằm trên một đường cong, như với cốc để hở, vẫn có một đường thẳng khớp nhất. Khi đó độ dốc chỉ là một giá trị trung bình trên khoảng khớp. Các phần dư, tức hiệu giữa các điểm và đường thẳng, làm lộ chỗ cong dưới dạng một vòng cung, nên hãy xem chúng trước khi tin vào độ dốc.

Thứ hai, đồ thị cần $T_\mathrm{a}$, mà số đọc nhiệt độ phòng của bạn có sai số $\delta$. Sai số này dời mỗi điểm đi $-\delta/(T - T_\mathrm{a})$, tức đạo hàm của $\ln(T - T_\mathrm{a})$ theo $T_\mathrm{a}$ nhân với $\delta$. Với $\delta = \qty{0.2}{°C}$ lượng đó là 0,004 khi phần vượt là \qty{50}{°C}, nhưng là 0,04 khi phần vượt là \qty{5}{°C}. Vì vậy nhiệt độ phòng sai làm cong phần cuối của đồ thị, còn sự bay hơi làm cong phần đầu. Trong bài thực hành của @sec:fod-cooling-lab bạn sẽ gặp cả hai.
