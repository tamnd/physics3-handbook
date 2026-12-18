---
title: Lời giải
source: content/M1-mechanics/07-collisions/solutions.md
source_hash: "d2cae4e2"
translator: agent:m1ch07
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:collisions-ready
1. Chọn chiều sang phải là chiều dương: $0{,}50 \times 4{,}0 + 1{,}5 \times (-1{,}0) = 0{,}5\,\mathrm{kg\,m/s}$, hướng sang phải.
2. $K = \tfrac12 \times 0{,}50 \times 4{,}0^2\,\mathrm{J} = 4{,}0\,\mathrm{J}$. Với $p = mv$, $K = p^2/(2m) = 2{,}0^2/(2 \times 0{,}50)\,\mathrm{J} = 4{,}0\,\mathrm{J}$.
3. $20 + 1{,}5 = 21{,}5\,\mathrm{m/s}$.
4. $1/(1 - 0{,}8) = 5$.
5. $v = \sqrt{2 \times \const[3]{g_n} \times \qty{1.25}{m}} = \qty{4.95}{m/s}$.
:::

::: answer chk:collisions-1d
1. $v_\mathrm{f} = 6{,}0/3{,}0\,\mathrm{m/s} = 2{,}0\,\mathrm{m/s}$. Động năng giảm từ 9,0 J xuống $\tfrac12 \times 3{,}0 \times 2{,}0^2\,\mathrm{J} = 6{,}0\,\mathrm{J}$, nên 3,0 J biến thành các dạng năng lượng khác.
2. Hai quả cầu trao đổi vận tốc cho nhau: quả thứ nhất dừng lại, còn quả thứ hai chuyển động tiếp với tốc độ 4,0 m/s.
3. Với tốc độ 5,0 m/s, theo @eq:relative-velocity-reverses.
4. Với tốc độ gần 10 m/s. Quả bóng bowling nặng hơn khoảng 2500 lần, nên quả bóng bàn giữ lại toàn bộ tốc độ của nó, chỉ trừ khoảng 0,1 phần trăm.
:::

::: answer chk:restitution
1. $e = 4{,}0/5{,}0 = 0{,}80$. Quả bóng giữ lại $e^2 = 0{,}64$ động năng của nó.
2. $h_1 = 0{,}70^2 \times 2{,}0\,\mathrm{m} = 0{,}98\,\mathrm{m}$.
3. $e = 0{,}340/0{,}400 = 0{,}85$.
4. Một va chạm mềm: hai xe dính vào nhau.
:::

::: answer chk:centre-of-mass-frame
1. $v_\mathrm{cm} = 6{,}0/4{,}0\,\mathrm{m/s} = 1{,}5\,\mathrm{m/s}$. Trong hệ quy chiếu khối tâm, quả cầu nặng chuyển động với vận tốc $+0{,}5\,\mathrm{m/s}$ và quả cầu nhẹ với vận tốc $-1{,}5\,\mathrm{m/s}$. Các động lượng bằng $\pm 1{,}5\,\mathrm{kg\,m/s}$.
2. $\mu = 9{,}104 \times 10^{-31}\,\mathrm{kg}$, nhỏ hơn khối lượng electron 0,05 phần trăm.
3. $\mu = 1{,}0\,\mathrm{kg}$ và $v_\text{rel} = 6{,}0\,\mathrm{m/s}$, nên $K_\text{rel} = 18\,\mathrm{J}$. Va chạm biến $(1 - 0{,}36) \times 18\,\mathrm{J} = 11{,}5\,\mathrm{J}$ thành các dạng năng lượng khác.
4. $v_\mathrm{cm} = 1{,}0\,\mathrm{m/s}$, nên $v_{1\mathrm{f}} = (2{,}0 - 4{,}0)\,\mathrm{m/s} = -2{,}0\,\mathrm{m/s}$ và $v_{2\mathrm{f}} = (2{,}0 - 0)\,\mathrm{m/s} = 2{,}0\,\mathrm{m/s}$. Quả cầu nhẹ nảy ngược lại.
:::

## Bài tập

::: answer exr:sticky-wagons
(a) 0,80 m/s. (b) 24 kJ.
:::

::: solution exr:sticky-wagons
(a) Theo @eq:sticky, $v_\mathrm{f} = 20 \times 2{,}0/50\,\mathrm{m/s} = 0{,}80\,\mathrm{m/s}$. (b) Động năng bằng $\tfrac12 \times 20\,000 \times 2{,}0^2\,\mathrm{J} = 40\,\mathrm{kJ}$ trước va chạm và $\tfrac12 \times 50\,000 \times 0{,}80^2\,\mathrm{J} = 16\,\mathrm{kJ}$ sau va chạm, nên 24 kJ biến thành các dạng năng lượng khác. Đây là phần $30/50$ của @eq:sticky-energy-ratio. (c) Năng lượng đi vào các lò xo và bộ giảm chấn của các đệm va và khớp nối, nơi nó trở thành nội năng, và đi vào âm thanh của tiếng va mạnh.
:::

::: answer exr:puck-boards
(a) 5,6 m/s. (b) $2{,}3\,\mathrm{N\,s}$ và 460 N. (c) 51 phần trăm.
:::

::: solution exr:puck-boards
(a) Thành chắn không chuyển động, nên $v_\mathrm{f} = -e\,v_\mathrm{i} = -0{,}70 \times 8{,}0\,\mathrm{m/s} = -5{,}6\,\mathrm{m/s}$. (b) Xung lượng bằng $m\,\Delta v = 0{,}17 \times (5{,}6 + 8{,}0)\,\mathrm{N\,s} = 2{,}3\,\mathrm{N\,s}$, hướng ra xa thành chắn. Lực trung bình bằng $2{,}31\,\mathrm{N\,s}/0{,}0050\,\mathrm{s} = 460\,\mathrm{N}$, khoảng 280 lần trọng lượng của đĩa. (c) Đĩa giữ lại $e^2 = 0{,}49$ động năng của nó và mất 51 phần trăm.
:::

::: answer exr:three-ball-cradle
(a) A chuyển động ngược lại với tốc độ 0,67 m/s, B đứng yên, và C chuyển động về phía trước với tốc độ 1,33 m/s. (b) $0{,}20\,\mathrm{kg\,m/s}$ và 0,20 J, trước và sau.
:::

::: solution exr:three-ball-cradle
(a) A và B có khối lượng bằng nhau, nên A dừng lại và B chuyển động tiếp với tốc độ 2,0 m/s. Sau đó B đập vào C, với $q = 0{,}20/0{,}10 = 2$. Theo @eq:elastic-at-rest, B chuyển động với vận tốc $(1 - 2)/(1 + 2) \times 2{,}0\,\mathrm{m/s} = -0{,}67\,\mathrm{m/s}$ và C với vận tốc $2/3 \times 2{,}0\,\mathrm{m/s} = 1{,}33\,\mathrm{m/s}$. Bây giờ B chuyển động ngược lại vào A, lúc này đang đứng yên. Chúng có khối lượng bằng nhau, nên B dừng lại và A chuyển động ngược lại với tốc độ 0,67 m/s. A chuyển động ra xa về bên trái, C về bên phải, và B đứng yên, nên không còn quả cầu nào đập vào quả cầu khác. (b) Động lượng bằng $0{,}10 \times 2{,}0 = 0{,}20\,\mathrm{kg\,m/s}$ lúc đầu và $0{,}10 \times (-0{,}667) + 0{,}20 \times 1{,}333 = 0{,}20\,\mathrm{kg\,m/s}$ lúc cuối. Động năng bằng $\tfrac12 \times 0{,}10 \times 2{,}0^2 = 0{,}20\,\mathrm{J}$ lúc đầu và $\tfrac12 \times 0{,}10 \times 0{,}667^2 + \tfrac12 \times 0{,}20 \times 1{,}333^2 = 0{,}022 + 0{,}178 = 0{,}20\,\mathrm{J}$ lúc cuối.
:::

::: answer exr:elastic-from-cm-frame
Thay $v_\mathrm{cm}$ vào @eq:elastic-cm cho @eq:elastic-1d, và $v_{2\mathrm{f}} - v_{1\mathrm{f}} = v_{1\mathrm{i}} - v_{2\mathrm{i}}$.
:::

::: solution exr:elastic-from-cm-frame
Thay $v_\mathrm{cm}$ vào $v_{1\mathrm{f}} = 2v_\mathrm{cm} - v_{1\mathrm{i}}$ và viết $v_{1\mathrm{i}}$ với cùng mẫu số:
$$ v_{1\mathrm{f}} = \frac{2m_1 v_{1\mathrm{i}} + 2m_2 v_{2\mathrm{i}} - (m_1 + m_2)\,v_{1\mathrm{i}}}{m_1 + m_2} = \frac{(m_1 - m_2)\,v_{1\mathrm{i}} + 2m_2 v_{2\mathrm{i}}}{m_1 + m_2} . $$
Các bước tương tự với chỉ số 1 và 2 đổi chỗ cho nhau cho $v_{2\mathrm{f}}$. Với vận tốc tương đối, trừ hai phương trình của @eq:elastic-cm cho nhau: $v_{2\mathrm{f}} - v_{1\mathrm{f}} = -v_{2\mathrm{i}} + v_{1\mathrm{i}}$, đó chính là @eq:relative-velocity-reverses.
:::

::: answer exr:largest-energy-transfer
(a) $4q/(1 + q)^2$. (b) Tại $q = 1$, khi phần đó bằng 1. (c) Trong mỗi va chạm trực diện, một neutron mất toàn bộ năng lượng của nó khi va với hydrogen, 28 phần trăm khi va với carbon và 1,9 phần trăm khi va với chì. Hydrogen và carbon là những chất làm chậm tốt, còn chì là một chất làm chậm kém.
:::

::: hint exr:largest-energy-transfer
(a) Với @eq:elastic-at-rest, $K_{2\mathrm{f}}/K_{1\mathrm{i}} = (m_2/m_1)(v_{2\mathrm{f}}/v_{1\mathrm{i}})^2 = q \cdot 4/(1 + q)^2$. (b) Lấy đạo hàm theo $q$, hoặc để ý rằng $(1 + q)^2 - 4q = (1 - q)^2 \ge 0$. (c) Thay $q = 1$, 12 và 207. Một neutron chậm dần qua từng bước, và một chất làm chậm có phần nhỏ cần nhiều va chạm hơn hẳn.
:::

::: answer exr:stacked-balls
(a) $3v$ và $9h$. (b) Khoảng $7{,}0h$. (c) Cả hai va chạm đều mất năng lượng, và hai quả bóng không phải là chất điểm.
:::

::: hint exr:stacked-balls
(a) Cả hai quả bóng chạm với tốc độ $v = \sqrt{2gh}$. Quả bóng rổ rời sàn với vận tốc $+v$ và gặp quả bóng tennis, lúc này chuyển động với vận tốc $-v$. Trong giới hạn $m \ll M$, quả bóng rổ chính là khối tâm, nên $v_\mathrm{cm} = v$, và @eq:elastic-cm cho quả bóng tennis vận tốc $2v - (-v) = 3v$. Độ cao tăng theo bình phương của tốc độ. (b) Với $q = m/M = 0{,}097$, $v_\mathrm{cm} = (1 - q)\,v/(1 + q)$, và quả bóng tennis rời đi với vận tốc $v(3 - q)/(1 + q) = 2{,}65v$. Nó lên đến $2{,}65^2 h = 7{,}0h$. (c) Không va chạm nào là đàn hồi: một quả bóng rổ trên sàn có $e$ vào khoảng 0,8. Hơn nữa, va chạm thứ nhất chưa kết thúc khi va chạm thứ hai bắt đầu, nên các quả bóng không va chạm lần lượt từng cặp một. Hãy làm thử ở ngoài trời: quả bóng tennis bay cao và nhanh, thường lệch sang một bên.
:::

::: answer exr:car-crash-calories
(a) 145 kJ, tức 35 kcal. (b) Khoảng 1,4 MW. (c) Năng lượng được giải phóng trong 0,1 s, trong một thể tích nhỏ của ô tô.
:::

::: solution exr:car-crash-calories
(a) $50\,\mathrm{km/h} = 13{,}9\,\mathrm{m/s}$, nên $K = \tfrac12 \times 1500 \times 13{,}9^2\,\mathrm{J} = 145\,\mathrm{kJ}$. Con số này bằng $145\,000/4184 = 35\,\mathrm{kcal}$, khoảng năng lượng trong hai thìa cà phê đường. (b) $145\,\mathrm{kJ}/0{,}1\,\mathrm{s} \approx 1{,}4\,\mathrm{MW}$, bằng công suất của khoảng 15 ô tô chạy hết ga. (c) Cơ thể bạn giải phóng 35 kcal trong nhiều phút, dưới dạng nhiệt trải ra trong nhiều kilogram mô. Vụ đâm giải phóng cùng lượng năng lượng đó trong một phần mười giây, ở đầu xe và trong cơ thể những người ngồi trong xe. Thiệt hại đến từ các lực lớn và công suất cao, không phải từ lượng năng lượng.
:::

::: answer exr:head-on-truck
(a) 25 km/h, theo chiều chuyển động của xe tải. (b) Vận tốc của ô tô thay đổi 75 km/h, của xe tải thay đổi 25 km/h. (c) Những người trong ô tô cảm thấy gia tốc gấp ba. (d) 289 kJ.
:::

::: solution exr:head-on-truck
(a) Chọn chiều chuyển động của xe tải là chiều dương. $v_\mathrm{f} = (3000 \times 50 - 1000 \times 50)/4000\,\mathrm{km/h} = 25\,\mathrm{km/h}$. (b) Ô tô đi từ $-50$ đến $+25\,\mathrm{km/h}$, một độ thay đổi 75 km/h. Xe tải đi từ 50 xuống 25 km/h, một độ thay đổi 25 km/h. (c) Hai xe đẩy nhau bằng những lực bằng nhau và ngược chiều trong cùng một khoảng thời gian. Ô tô có khối lượng bằng một phần ba, nên vận tốc của nó thay đổi gấp ba, và hành khách trong ô tô cảm thấy gia tốc gấp ba. (d) $\mu = 3000 \times 1000/4000\,\mathrm{kg} = 750\,\mathrm{kg}$ và $v_\text{rel} = 100\,\mathrm{km/h} = 27{,}8\,\mathrm{m/s}$, nên $K_\text{rel} = \tfrac12 \times 750 \times 27{,}8^2\,\mathrm{J} = 289\,\mathrm{kJ}$. Toàn bộ năng lượng này biến thành các dạng khác, vì hai xe dính vào nhau.
:::

::: answer exr:e-two-heights
(a) 0,894. (b) 0,96 m. (c) 20 phần trăm.
:::

::: solution exr:e-two-heights
(a) Theo @eq:e-from-heights, $e = \sqrt{1{,}20/1{,}50} = \sqrt{0{,}80} = 0{,}894$. (b) Mỗi độ cao bằng $e^2 = 0{,}80$ lần độ cao trước nó: $0{,}80 \times 1{,}20\,\mathrm{m} = 0{,}96\,\mathrm{m}$. (c) Quả bóng giữ lại $e^2 = 0{,}80$ động năng của nó, nên nó mất 20 phần trăm ở mỗi lần nảy.
:::

::: answer exr:click-times
(a) Các khoảng thời gian 0,521; 0,448; 0,385; 0,332; 0,285 và 0,244 s; các tỉ số 0,860; 0,859; 0,862; 0,858 và 0,856. (b) $e = 0{,}859 \pm 0{,}001$. (c) 0,45 m. (d) Khoảng 3,7 s.
:::

::: solution exr:click-times
(a) Trừ các thời điểm kề nhau: 0,521; 0,448; 0,385; 0,332; 0,285 và 0,244 s. Tỉ số của các khoảng thời gian kề nhau là 0,860; 0,859; 0,862; 0,858 và 0,856. (b) Giá trị trung bình của chúng là 0,859 và độ lệch chuẩn của chúng là 0,0023, nên độ bất định chuẩn của giá trị trung bình là $0{,}0023/\sqrt5 = 0{,}001$: $e = 0{,}859 \pm 0{,}001$. (c) Theo @eq:bounce-intervals, khoảng thời gian thứ nhất là $\tau_1 = 2e\,t_0$, nên $t_0 = 0{,}521/(2 \times 0{,}859)\,\mathrm{s} = 0{,}303\,\mathrm{s}$, và $h_0 = \tfrac12 g t_0^2 = 0{,}45\,\mathrm{m}$. (d) Sau tiếng gõ đầu tiên, quả bóng bay trong $\tau_1 + \tau_2 + \dots = \tau_1/(1 - e) = 0{,}521/0{,}141\,\mathrm{s} = 3{,}7\,\mathrm{s}$.
:::

::: answer exr:reduced-mass-equal
(a) $\mu = m^2/(2m) = m/2$. (b) $\mu = m_1 \cdot m_2/(m_1 + m_2) < m_1$, và tương tự với $m_2$. (c) $\mu = m_1/(1 + m_1/m_2) \to m_1$.
:::

::: solution exr:reduced-mass-equal
(a) $\mu = m \cdot m/(m + m) = m/2$. (b) Viết $\mu = m_1 \times m_2/(m_1 + m_2)$. Thừa số thứ hai nhỏ hơn 1 vì $m_1 > 0$, nên $\mu < m_1$. Tương tự, $\mu = m_2 \times m_1/(m_1 + m_2) < m_2$. (c) $\mu = m_1/(1 + m_1/m_2)$, và $m_1/m_2 \to 0$. Với một quả bóng 0,1 kg và Trái Đất, $m_1/m_2 \approx 2 \times 10^{-26}$, nên $\mu$ bằng khối lượng của quả bóng đến độ chính xác đó. Trái Đất hầu như không chuyển động, và khoảng cách giữa hai vật thay đổi giống như chuyển động của quả bóng.
:::

::: answer exr:deuterium-line
(a) $\mu_\mathrm{H} = 0{,}999456\,m_e$ và $\mu_\mathrm{D} = 0{,}999728\,m_e$. (b) Ở 656,10 nm, ngắn hơn 0,18 nm. (c) Hai vạch chỉ cách nhau 0,027 phần trăm.
:::

::: solution exr:deuterium-line
(a) $\mu/m_e = 1/(1 + m_e/m_\text{hạt nhân})$. Với hydrogen, $m_e/m_p = 5{,}446 \times 10^{-4}$, nên $\mu_\mathrm{H} = 0{,}999456\,m_e$. Với deuterium, $m_e/m_d = 2{,}724 \times 10^{-4}$, nên $\mu_\mathrm{D} = 0{,}999728\,m_e$. (b) Các năng lượng của deuterium lớn hơn theo thừa số $\mu_\mathrm{D}/\mu_\mathrm{H} = 1{,}000272$, nên các bước sóng của nó nhỏ hơn theo cùng thừa số đó: $656{,}28\,\mathrm{nm}/1{,}000272 = 656{,}10\,\mathrm{nm}$. (c) Độ dịch là 0,18 nm, tức 0,027 phần trăm của bước sóng. Deuterium cũng hiếm, khoảng một nguyên tử trong 6400 nguyên tử của hydrogen tự nhiên, nên vạch của nó mờ và nằm sát một vạch sáng. Một máy quang phổ phải tách các vạch thật tốt mới cho thấy được vạch đó.
:::
