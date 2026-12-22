---
title: Khi mô hình không còn đúng
source: content/F3-mathematical-methods-for-physics-i/12-first-order/06-fod-limits.md
source_hash: "dba2c813"
translator: agent
reviewed_by: ""
---

Định luật làm nguội Newton, @eq:fod-cooling, dựa trên hai điều kiện: vật có một nhiệt độ duy nhất, và nó mất nhiệt với tốc độ tỉ lệ với phần vượt $\Delta = T - T_\mathrm{a}$ trên nhiệt độ phòng. Một cốc cà phê không thỏa đúng điều kiện nào. Phần này trình bày hai cách mất nhiệt phá vỡ điều kiện thứ hai, và cách một đồ thị logarit của các số đọc đo được làm lộ ra chúng.

## Đối lưu tự nhiên

Không khí ấm bốc lên từ cốc và mang nhiệt đi. Không khí bốc lên càng nhanh thì càng mang đi nhiều nhiệt, và nó bốc lên nhanh hơn trên một cốc nóng hơn: trong một lớp không khí bốc lên chảy tầng, hệ số truyền nhiệt tăng theo căn bậc bốn của phần vượt [@bergman2011]. Khi đó sự mất nhiệt tỉ lệ với $\Delta^{5/4}$, không phải với $\Delta$. Với hằng số thời gian $\tau_0$ tại phần vượt ban đầu $\Delta_0$,
$$ \frac{\mathrm{d}\Delta}{\mathrm{d}t} = -\frac{\Delta}{\tau_0}\left(\frac{\Delta}{\Delta_0}\right)^{1/4} . $$ {#eq:fod-convection}
Phương trình này tách biến được, và @exr:fod-convection giải nó. Hằng số thời gian cục bộ của nó, tức $\Delta$ chia cho tốc độ mất nhiệt, là $\tau_0(\Delta_0/\Delta)^{1/4}$: nó tăng khi cốc nguội đi, nên thời gian để phần vượt giảm một nửa không phải là một con số cố định, và mỗi lần giảm một nửa kéo dài gấp $2^{1/4} = 1{,}189$ lần lần trước. Chu kì bán rã của @eq:fod-half-life chỉ không đổi khi sự mất mát tỉ lệ với lượng còn lại.

## Sự bay hơi và nắp đậy

Một cốc để hở còn mất nước vào không khí, và mỗi gam nước rời đi mang theo nhiệt bay hơi của nó. Tốc độ bay hơi đi theo áp suất hơi bão hòa $p_\mathrm{s}$ của nước tại bề mặt, đại lượng tăng nhanh theo nhiệt độ: \qty{2.34}{kPa} ở \qty{20}{°C}, \qty{7.39}{kPa} ở \qty{40}{°C} và \qty{47.4}{kPa} ở \qty{80}{°C} [@wagner2002]. Một mô hình của cốc để hở cộng vào sự mất nhiệt do tiếp xúc và bức xạ, với hằng số thời gian $\tau = \qty{40}{min}$, một sự mất nhiệt do bay hơi tỉ lệ với $p_\mathrm{s}(T) - p_\mathrm{s}(T_\mathrm{a})$:
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -\frac{T - T_\mathrm{a} + b\,\bigl(p_\mathrm{s}(T) - p_\mathrm{s}(T_\mathrm{a})\bigr)}{\tau} . $$ {#eq:fod-evaporation}
Hằng số $b = \qty{1.331}{°C/kPa}$ được chọn sao cho sự bay hơi gánh một nửa sự mất nhiệt ở \qty{80}{°C} trong một căn phòng ở \qty{20}{°C}; đó là một giả thiết của mô hình, không phải một giá trị đo được. Nắp đậy chặn sự bay hơi, và khi đó còn lại định luật Newton với $\tau = \qty{40}{min}$. Mô hình cho sự bay hơi dừng ở nhiệt độ phòng; trong không khí thật, vốn chưa bão hòa hơi nước, một cốc nước để hở vẫn tiếp tục bay hơi và ổn định ở mức thấp hơn nhiệt độ phòng một chút.

@eq:fod-evaporation tách biến được nhưng không có tích phân ở dạng đóng. Các đường cong của @fig:fod-lid được tính bằng phương pháp Runge-Kutta cổ điển, một phương pháp bậc 4, với bước \qty{0.01}{min}; một bước ngắn hơn mười lần làm nhiệt độ tại \qty{60}{min} thay đổi ít hơn \qty{1e-12}{°C}. Cốc để hở đạt \qty{40}{°C} tại \qty{28.6}{min} và cốc có nắp tại $\tau\ln 3 = \qty{43.9}{min}$. Hằng số thời gian cục bộ của cốc để hở, $(T - T_\mathrm{a})$ chia cho tốc độ nguội, là \qty{20.0}{min} ở \qty{80}{°C}, \qty{29.9}{min} ở \qty{40}{°C} và \qty{31.9}{min} ở \qty{30}{°C}, vì sự bay hơi chiếm một phần nhỏ dần của sự mất nhiệt.

::: figure fig:fod-lid {fig=f3-12-lid width=1}
Một cốc để hở và một cốc có nắp trong mô hình @eq:fod-evaporation, cả hai bắt đầu từ \qty{80}{°C} trong một căn phòng ở \qty{20}{°C} (nét đứt), được tính bằng máy. (a) Nhiệt độ: cốc để hở đạt \qty{40}{°C} tại \qty{28.6}{min}, cốc có nắp tại \qty{43.9}{min}. (b) Logarit của phần vượt trên nhiệt độ phòng, $\Delta/\Delta_0$ với $\Delta_0 = \qty{60}{°C}$: một đường thẳng có độ dốc $-1/\tau$ cho cốc có nắp, và với cốc để hở là một đường cong lúc đầu dốc gấp đôi.
:::

## Sai số của phép khớp

Để kiểm tra định luật trên các số đọc, hãy vẽ $\ln(T - T_\mathrm{a})$ theo $t$. Theo @eq:fod-cooling-solution đó là một đường thẳng có độ dốc $-1/\tau$, và một đường thẳng bình phương tối thiểu cho độ dốc cùng với độ bất định của nó [@taylor1997]. Đồ thị này có hai cái bẫy. Thứ nhất, một đường cong bị uốn, như của cốc để hở, vẫn có một đường thẳng tốt nhất, và độ dốc của nó là một giá trị trung bình trên khoảng khớp. Các phần dư, tức hiệu giữa các điểm và đường thẳng, cho thấy chỗ uốn dưới dạng một vòng cung, nên hãy xem chúng trước khi tin vào độ dốc. Thứ hai, đồ thị cần $T_\mathrm{a}$. Một sai số $\delta$ trong nó dời mỗi điểm đi $-\delta/(T - T_\mathrm{a})$, tức đạo hàm của $\ln(T - T_\mathrm{a})$ theo $T_\mathrm{a}$ nhân với $\delta$. Với $\delta = \qty{0.2}{°C}$ lượng đó là 0,004 khi phần vượt là \qty{50}{°C} nhưng là 0,04 khi phần vượt là \qty{5}{°C}: một nhiệt độ phòng sai làm uốn phần cuối của đồ thị, giống như sự bay hơi làm uốn phần đầu. Bài thực hành của @sec:fod-cooling-lab gặp cả hai cái bẫy.
