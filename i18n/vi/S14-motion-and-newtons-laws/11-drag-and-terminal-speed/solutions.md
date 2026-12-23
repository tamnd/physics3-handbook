---
title: Lời giải
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/solutions.md
source_hash: "3bcf56f7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drg-ready
1. $F_g = m g = \qty{2.5}{kg} \times \const{g} = \qty{24.5}{N}$.
2. Bằng không. Ô tô chuyển động thẳng với tốc độ không đổi, nên nó ở trạng thái cân bằng.
3. $a = F_\text{net} / m = \qty{0.20}{N} / \qty{0.050}{kg} = \qty{4.0}{m/s^2}$.
4. $\Delta v = a \, \Delta t = \qty{2.0}{m/s^2} \times \qty{0.10}{s} = \qty{0.20}{m/s}$.
5. Một chấm với hai mũi tên. Lực kéo của Trái Đất hướng xuống. Lực đẩy nhỏ hơn của không khí, tức lực cản, hướng lên.
:::

::: answer chk:drg-air-pushes
1. Sang phải. Lực cản ngược chiều với vận tốc của quả bóng so với không khí.
2. Tốc độ tăng gấp 3 lần, nên lực cản tăng gấp $3^2 = 9$ lần.
3. $F_D = b v^2 = \qty{0.0020}{kg/m} \times (\qty{20}{m/s})^2 = \qty{0.80}{N}$.
4. Cô có thể cúi thấp trên ghi đông. Cô cũng có thể mặc quần áo bó sát và đội mũ bảo hiểm nhẵn.
5. Không khí chuyển động về phía cô với \qty{2}{m/s}, nên so với không khí, cô chuyển động với $\qty{8}{m/s} + \qty{2}{m/s} = \qty{10}{m/s}$.
:::

::: answer chk:drg-terminal
1. Hợp lực bằng không, và gia tốc cũng bằng không. Lực cản cân bằng với trọng lượng.
2. Lực cản cân bằng với trọng lượng: $F_D = m g = \qty{0.20}{kg} \times \const{g} = \qty{1.96}{N}$.
3. $v_t = \sqrt{m g / b} = \sqrt{\qty{0.981}{N} / \qty{0.010}{kg/m}} = \qty{9.90}{m/s}$.
4. Theo @eq:drg-terminal, tốc độ giới hạn tăng theo căn bậc hai của khối lượng. Vậy quả bóng nặng hơn rơi nhanh gấp $\sqrt{4} = 2$ lần.
5. Lực cản tăng trong mỗi bước, nên gia tốc giảm. Mỗi bước dùng gia tốc ở đầu bước cho cả bước. Trong bước ngắn hơn, gia tốc thay đổi ít hơn, nên sai số nhỏ hơn.
:::

::: answer chk:drg-raindrops
1. Hai quả bóng có cùng $b$, nên $v_t$ tăng theo $\sqrt{m}$. Quả bóng nặng hơn rơi nhanh gấp $\sqrt{9} = 3$ lần.
2. Giọt lớn bị dẹt khi rơi, nên nó gặp nhiều không khí hơn quả cầu cùng khối lượng. $b$ của nó lớn hơn giá trị mà mô hình quả cầu cho. Các giọt lớn nhất còn chao đảo và vỡ ra.
3. Hợp lực hướng lên, vì lúc này lực cản lớn hơn trọng lượng. Cô vẫn chuyển động xuống, nhưng ngày càng chậm.
4. $v_t = \sqrt{m g / b} = \sqrt{\qty{588.6}{N} / \qty{25}{kg/m}} = \qty{4.85}{m/s}$.
5. Khoảng gấp đôi. Với vật nhỏ và chậm, lực cản tỉ lệ thuận với tốc độ (@mis:drg-linear).
:::

::: answer chk:drg-cases-lab
1. Chồng cốc xuất phát từ trạng thái đứng yên, nên lúc đầu lực cản nhỏ, và chồng cốc nhanh dần. Lực cản tăng theo tốc độ cho tới khi bằng trọng lượng. Sau đó tốc độ không đổi, và đồ thị là đường thẳng.
2. Khối lượng gấp chín cho tốc độ gấp $\sqrt{9} = 3$ lần: $3 \times \qty{0.996}{m/s} = \qty{2.99}{m/s}$, khoảng \qty{3.0}{m/s}. Nhưng chồng cốc phải rơi khoảng \qty{1.8}{m} mới đạt 99 phần trăm tốc độ này. Quãng đường đó dài hơn độ cao thả \qty{1.50}{m}, nên chồng cốc chạm sàn với tốc độ nhỏ hơn.
3. Theo @eq:drg-terminal, $v_t^2 = (g/b) \, m$. Vậy đồ thị $v_t^2$ theo $m$ là đường thẳng đi qua gốc tọa độ, với độ dốc $g/b$. Đồ thị $v_t$ theo $m$ là đường cong, và đường thẳng dễ kiểm tra hơn.
4. $b = m g / v_t^2 = \qty{5.886e-3}{N} / (\qty{1.10}{m/s})^2 = \qty{0.0049}{kg/m}$.
5. Quá nhỏ. Chồng cốc ở gần điện thoại hơn thước, nên trông lớn hơn, và mọi tốc độ đều quá lớn. Khi đó $b = m g / v_t^2$ quá nhỏ.
:::

## Bài tập

::: answer exr:drg-wind
(a) \qty{16.2}{N}, hướng ra sau. (b) \qty{12.0}{m/s} và \qty{28.8}{N}, lớn gấp 1,78 lần. (c) \qty{7.2}{N}, hướng ra sau. (d) \qty{1.8}{N}, hướng tới trước.
:::

::: solution exr:drg-wind
(a) Khi không khí lặng, tốc độ của cô so với không khí là \qty{9.0}{m/s}. Theo @eq:drg-quadratic, $F_D = b v^2 = \qty{0.20}{kg/m} \times (\qty{9.0}{m/s})^2 = \qty{16.2}{N}$. Lực cản hướng ra sau, ngược chiều vận tốc của cô.

(b) Không khí chuyển động về phía cô với \qty{3.0}{m/s}. Vậy cô chuyển động trong không khí với $\qty{9.0}{m/s} + \qty{3.0}{m/s} = \qty{12.0}{m/s}$. Lực cản là $\qty{0.20}{kg/m} \times (\qty{12.0}{m/s})^2 = \qty{28.8}{N}$, hướng ra sau. Lực cản tăng gấp $\qty{28.8}{N} / \qty{16.2}{N} = 1{,}78$ lần, bằng bình phương của $12{,}0/9{,}0$.

(c) Lúc này không khí chuyển động cùng chiều với cô, với \qty{3.0}{m/s}. Tốc độ của cô so với không khí là $\qty{9.0}{m/s} - \qty{3.0}{m/s} = \qty{6.0}{m/s}$. Lực cản là $\qty{0.20}{kg/m} \times (\qty{6.0}{m/s})^2 = \qty{7.2}{N}$, hướng ra sau. Giá trị này bằng 0,44 lần lực cản khi không khí lặng.

(d) Gió nhanh hơn cô. So với không khí, cô chuyển động ra sau với $\qty{12}{m/s} - \qty{9.0}{m/s} = \qty{3.0}{m/s}$. Lực cản ngược chiều vận tốc này, nên nó hướng tới trước. Độ lớn của nó là $\qty{0.20}{kg/m} \times (\qty{3.0}{m/s})^2 = \qty{1.8}{N}$. Gió đẩy cô đi dọc theo con đường.
:::

::: answer exr:drg-tunnel
(a) \qty{0.00622}{kg/m}. (b) \qty{3.89}{N}. (c) \qty{20.6}{m/s}. Quả bóng rơi từ độ cao lớn đạt tới tốc độ giới hạn này. (d) Lực cản phụ thuộc vào vận tốc của quả bóng so với không khí.
:::

::: solution exr:drg-tunnel
(a) Quả bóng đứng yên, nên cảm biến lực giữ nó chống lại lực cản, và số chỉ chính là lực cản. Theo @eq:drg-quadratic, $b = F_D / v^2 = \qty{1.40}{N} / (\qty{15.0}{m/s})^2 = \qty{0.00622}{kg/m}$.

(b) $F_D = b v^2 = \qty{0.006222}{kg/m} \times (\qty{25}{m/s})^2 = \qty{3.89}{N}$. Kiểm tra: tốc độ tăng gấp $25/15{,}0$ lần, nên lực cản tăng gấp $(25/15{,}0)^2 = 2{,}78$ lần. Khi đó $\qty{1.40}{N} \times 2{,}78 = \qty{3.89}{N}$.

(c) Trọng lượng là $m g = \qty{0.27}{kg} \times \const{g} = \qty{2.649}{N}$. Lực cản bằng trọng lượng khi $v = \sqrt{m g / b} = \sqrt{\qty{2.649}{N} / \qty{0.006222}{kg/m}} = \qty{20.6}{m/s}$. Đây là tốc độ giới hạn của quả bóng (@eq:drg-terminal). Quả bóng thả từ độ cao lớn nhanh dần tới khoảng \qty{20.6}{m/s}, rồi rơi với tốc độ đó.

(d) Không khí chuyển động qua quả bóng với \qty{15.0}{m/s}, nên quả bóng chuyển động với \qty{15.0}{m/s} so với không khí. Lực cản chỉ phụ thuộc vào vận tốc tương đối này (@sec:drg-air-pushes). Quả bóng bay với \qty{15.0}{m/s} trong không khí lặng có cùng vận tốc so với không khí. Vì vậy nó chịu cùng lực cản, và ống khí động đo lực này với một quả bóng đứng yên.
:::

::: answer exr:drg-table-tennis
(a) \qty{26.49}{mN} và \qty{8.35}{m/s}. (b) \qty{6.62}{mN}, \qty{19.87}{mN} hướng xuống và \qty{7.36}{m/s^2} hướng xuống. (c) \qty{54.72}{mN}, \qty{28.23}{mN} hướng lên và \qty{10.5}{m/s^2} hướng lên. (d) Quả bóng chậm dần, tiến về tốc độ giới hạn của nó.
:::

::: solution exr:drg-table-tennis
(a) Trọng lượng là $m g = \qty{0.0027}{kg} \times \const{g} = \qty{0.02649}{N} = \qty{26.49}{mN}$. Theo @eq:drg-terminal, $v_t = \sqrt{m g / b} = \sqrt{\qty{0.02649}{N} / \qty{3.8e-4}{kg/m}} = \qty{8.35}{m/s}$.

(b) Ở nửa tốc độ giới hạn, lực cản bằng $(1/2)^2 = 1/4$ lực cản ở $v_t$. Tức là một phần tư trọng lượng, $\qty{26.49}{mN} / 4 = \qty{6.62}{mN}$, hướng lên. Hợp lực là $\qty{26.49}{mN} - \qty{6.62}{mN} = \qty{19.87}{mN}$, hướng xuống. Theo @law:snd-second-law, $a = \qty{19.87}{mN} / \qty{2.7}{g} = \qty{7.36}{m/s^2}$, hướng xuống. Gia tốc này bằng ba phần tư $g$.

(c) Lực cản là $b v^2 = \qty{3.8e-4}{kg/m} \times (\qty{12}{m/s})^2 = \qty{0.05472}{N} = \qty{54.72}{mN}$, hướng lên. Nó lớn hơn trọng lượng. Hợp lực là $\qty{54.72}{mN} - \qty{26.49}{mN} = \qty{28.23}{mN}$, hướng lên. Vậy $a = \qty{28.23}{mN} / \qty{2.7}{g} = \qty{10.5}{m/s^2}$, hướng lên.

(d) Mỗi giản đồ có trọng lượng \qty{26.49}{mN} hướng xuống và lực cản hướng lên. Ở $v_t$, hai mũi tên dài bằng nhau. Ở nửa $v_t$, mũi tên lực cản dài bằng một phần tư mũi tên trọng lượng. Ở (c), nó dài khoảng gấp đôi. Ở (c), hợp lực hướng lên trong khi quả bóng chuyển động xuống, nên quả bóng chậm dần. Khi nó chậm lại, lực cản giảm. Quả bóng tiến ngày càng gần tới \qty{8.35}{m/s} từ phía trên.
:::

::: answer exr:drg-steps-ball
(a) Tốc độ ở cuối các bước là 1,96, 3,81, 5,36 và \qty{6.51}{m/s}. (b) \qty{6.51}{m/s} cao hơn cả hai giá trị. (c) \qty{7.85}{m/s}. (d) Khoảng 74 phần trăm.
:::

::: solution exr:drg-steps-ball
(a) Mỗi bước bắt đầu với tốc độ $v$. Lực cản là $b v^2$, và hợp lực là $\qty{26.49}{mN} - b v^2$. Gia tốc là hợp lực chia cho \qty{2.7}{g}, và tốc độ ở cuối bước là $v + a \, \Delta t$. Một niutơn trên mỗi kilôgam là một mét trên giây bình phương, nên mN chia cho g cũng cho m/s². Bước đầu tiên bắt đầu từ trạng thái đứng yên: $F_D = 0$, $a = \const{g}$, và $v = \qty{9.81}{m/s^2} \times \qty{0.2}{s} = \qty{1.96}{m/s}$. Bước thứ hai có $F_D = \qty{3.8e-4}{kg/m} \times (\qty{1.96}{m/s})^2 = \qty{1.46}{mN}$.

| $t$ (s) | $v$ ở đầu bước (m/s) | $F_D$ (mN) | $F_\text{net}$ (mN) | $a$ (m/s²) | $v$ ở cuối bước (m/s) |
| --- | --- | --- | --- | --- | --- |
| 0,0 | 0,00 | 0,00 | 26,49 | 9,81 | 1,96 |
| 0,2 | 1,96 | 1,46 | 25,03 | 9,27 | 3,81 |
| 0,4 | 3,81 | 5,52 | 20,97 | 7,77 | 5,36 |
| 0,6 | 5,36 | 10,92 | 15,57 | 5,77 | 6,51 |

(b) Bốn điểm nằm cao hơn đường cong, và khoảng cách tăng dần qua từng bước. Tại \qty{0.8}{s}, các bước \qty{0.2}{s} cho \qty{6.51}{m/s}, so với \qty{6.32}{m/s} và \qty{6.14}{m/s}. Mỗi bước dùng gia tốc ở đầu bước cho cả bước. Đó là gia tốc lớn nhất trong bước, vì lực cản tăng khi quả bóng nhanh dần. Vì vậy mỗi bước thêm quá nhiều tốc độ, và bước dài hơn thêm nhiều sai số này hơn.

(c) Khi không có không khí, $v = g t = \const{g} \times \qty{0.8}{s} = \qty{7.85}{m/s}$.

(d) Đường cong cho \qty{6.14}{m/s} tại \qty{0.8}{s}. Tỉ lệ là $\qty{6.14}{m/s} / \qty{8.35}{m/s} = 0{,}735$, khoảng 74 phần trăm.
:::

::: answer exr:drg-formation
(a) \qty{46.5}{m/s} với A và \qty{57.8}{m/s} với B. Không. (b) \qty{0.386}{kg/m}. (c) \qty{0.162}{kg/m}. Cô cũng có thể mang thêm khối lượng, chẳng hạn một đai gắn vật nặng. (d) Trọng lượng \qty{834}{N} hướng xuống và lực cản \qty{834}{N} hướng lên. (e) \qty{294}{N} hướng xuống và \qty{3.46}{m/s^2} hướng xuống. B tụt xuống dưới A.
:::

::: solution exr:drg-formation
(a) Theo @eq:drg-terminal, A rơi với $\sqrt{\qty{55}{kg} \times \const{g} / \qty{0.25}{kg/m}} = \qty{46.46}{m/s}$, khoảng \qty{46.5}{m/s}. B rơi với $\sqrt{\qty{85}{kg} \times \const{g} / \qty{0.25}{kg/m}} = \qty{57.8}{m/s}$. B rơi nhanh hơn, nên cô tụt xuống dưới A. Họ không thể rơi cạnh nhau ở cùng tư thế.

(b) B phải có $m g / b = v_t^2$ với tốc độ của A. Vậy $b = \qty{85}{kg} \times \const{g} / (\qty{46.46}{m/s})^2 = \qty{0.386}{kg/m}$. Tỉ số hai khối lượng cũng cho cùng kết quả: $\qty{0.25}{kg/m} \times 85/55 = \qty{0.386}{kg/m}$.

(c) A phải có $b = \qty{0.25}{kg/m} \times 55/85 = \qty{0.162}{kg/m}$, ứng với tư thế thu gọn hơn. Khối lượng lớn hơn cũng làm tăng tốc độ giới hạn của cô. Vì vậy cô có thể đeo một chiếc đai gắn thêm vật nặng.

(d) B rơi với tốc độ không đổi, nên các lực lên cô cân bằng (@law:inr-first-law). Trọng lượng của cô là $\qty{85}{kg} \times \const{g} = \qty{834}{N}$, hướng xuống. Lực cản của không khí lên cô là \qty{834}{N}, hướng lên.

(e) Ở \qty{46.46}{m/s}, lực cản lúc này là $\qty{0.25}{kg/m} \times (\qty{46.46}{m/s})^2 = \qty{539.6}{N}$, hướng lên. Hợp lực là $\qty{834}{N} - \qty{539.6}{N} = \qty{294}{N}$, hướng xuống. Gia tốc của cô là $\qty{294}{N} / \qty{85}{kg} = \qty{3.46}{m/s^2}$, hướng xuống. Cô nhanh dần và tụt xuống dưới A, tiến tới tốc độ giới hạn \qty{57.8}{m/s} của riêng cô.
:::

::: answer exr:drg-descent
(a) Lực cản tăng cho tới khi cân bằng với thành phần của trọng lượng dọc theo mặt đường: $b v^2 = m g h / L$. (b) \qty{14.0}{m/s}, khoảng \qty{50}{km/h}. (c) \qty{11.4}{m/s}, khoảng \qty{41}{km/h}. (d) \qty{15.7}{m/s}, khoảng \qty{56}{km/h}. Thành phần của trọng lượng dọc theo mặt đường tăng theo khối lượng, còn thừa số cản thì không.
:::

::: hint exr:drg-descent
(a) Tách trọng lượng thành thành phần dọc theo mặt đường và thành phần vuông góc với mặt đường, như ở @sec:frc-slope-parts. Phản lực pháp tuyến cân bằng với thành phần vuông góc. Dọc theo mặt đường, thành phần $m g h/L$ hướng xuống dốc, còn lực cản $b v^2$ hướng lên dốc. Lực cản tăng theo tốc độ. Tìm tốc độ mà tại đó hai lực dọc theo mặt đường cân bằng (@law:inr-first-law). (b) Thành phần dọc theo mặt đường là $\qty{80}{kg} \times \const{g} \times 0{,}050 = \qty{39.24}{N}$. Chia nó cho $b$, rồi lấy căn bậc hai. Để đổi m/s ra km/h, nhân với 3,6. (c) Dùng cùng thành phần của trọng lượng với $b$ mới. (d) Lúc này thành phần dọc theo mặt đường là $\qty{100}{kg} \times \const{g} \times 0{,}050$. So sánh tốc độ lớn nhất với kết quả (b), và xét tỉ số $m/b$.
:::

::: answer exr:drg-rain-data
(a) 4,67, 6,60, 8,08, 9,33 và \qty{10.44}{m/s}. (b) 16, 2, 0, 6 và 15 phần trăm. Mô hình khớp tốt nhất ở \qty{2.0}{mm} và \qty{3.0}{mm}. (c) Khối lượng tăng gấp 1,95 lần, còn tốc độ tăng gấp 1,029 lần. (d) \qty{248}{s} và \qty{110}{s}.
:::

::: solution exr:drg-rain-data
(a) Mô hình cho $\qty{6.60}{m/s} \times \sqrt{d / \qty{2.0}{mm}}$. Với \qty{1.0}{mm}, giá trị này là $\qty{6.60}{m/s} \times \sqrt{0{,}5} = \qty{4.67}{m/s}$. Các đường kính khác cho \qty{6.60}{m/s}, \qty{8.08}{m/s}, \qty{9.33}{m/s} và \qty{10.44}{m/s}.

(b) Với \qty{1.0}{mm}, $\qty{4.67}{m/s} / \qty{4.03}{m/s} = 1{,}16$, nên mô hình cao hơn 16 phần trăm. Các đường kính khác cho 2, 0, 6 và 15 phần trăm. Mô hình khớp tốt nhất với các giọt từ 2 tới \qty{3}{mm}. Giọt nhỏ hơn hay lớn hơn đều rơi chậm hơn mô hình dự đoán.

(c) Khối lượng tăng theo $d^3$, nên tăng gấp $(5{,}0/4{,}0)^3 = 1{,}95$ lần. Tốc độ đo được tăng gấp $9{,}09 / 8{,}83 = 1{,}029$ lần, chỉ 3 phần trăm. Mô hình cho $\sqrt{5{,}0/4{,}0} = 1{,}118$, tức 12 phần trăm. Giọt lớn bị dẹt khi rơi, và các giọt lớn nhất chao đảo. Giọt dẹt gặp nhiều không khí hơn quả cầu cùng khối lượng, nên $b$ của nó tăng nhanh hơn $d^2$. Vì vậy tốc độ giới hạn tăng ít hơn mô hình dự đoán (@sec:drg-raindrops).

(d) Ở tốc độ không đổi, $t = \qty{1000}{m} / v_t$. Giọt \qty{1.0}{mm} cần $\qty{1000}{m} / \qty{4.03}{m/s} = \qty{248}{s}$, khoảng bốn phút. Giọt \qty{5.0}{mm} cần $\qty{1000}{m} / \qty{9.09}{m/s} = \qty{110}{s}$.
:::

::: answer exr:drg-drizzle
(a) 1,48, 2,09 và \qty{3.30}{m/s}. Các tỉ lệ là 0,18, 0,34 và 0,62. (b) Gấp 2,67 lần theo số đo, và gấp 1,41 lần theo mô hình. (c) Lớn hơn, khoảng 8,4 lần. (d) \qty{694}{s} và khoảng \qty{3.5}{km}. Với \qty{2.0}{mm}, \qty{77}{s} và khoảng \qty{385}{m}. (e) Bụi rơi còn chậm hơn nhiều, và không khí chuyển động trong phòng mang nó đi.
:::

::: solution exr:drg-drizzle
(a) Mô hình cho $\qty{6.60}{m/s} \times \sqrt{d / \qty{2.0}{mm}}$. Với \qty{0.1}{mm}, \qty{0.2}{mm} và \qty{0.5}{mm}, nó cho \qty{1.48}{m/s}, \qty{2.09}{m/s} và \qty{3.30}{m/s}. Các tốc độ đo được bằng $0{,}27/1{,}48 = 0{,}18$, $0{,}72/2{,}09 = 0{,}34$ và $2{,}06/3{,}30 = 0{,}62$ lần các giá trị này. Giọt càng nhỏ, mô hình càng khớp kém.

(b) Tốc độ đo được tăng gấp $0{,}72 / 0{,}27 = 2{,}67$ lần. Mô hình cho $\sqrt{2} = 1{,}41$.

(c) Giọt \qty{0.2}{mm} rơi với tốc độ không đổi \qty{0.72}{m/s}. Vậy ở tốc độ đó, lực cản thật lớn bằng trọng lượng của giọt (@law:inr-first-law). Mô hình chỉ đạt tới trọng lượng ở \qty{2.09}{m/s}. Ở \qty{0.72}{m/s}, mô hình cho $(0{,}72/2{,}09)^2 = 0{,}12$ lần trọng lượng. Vậy lực cản thật lớn hơn, khoảng $(2{,}09/0{,}72)^2 = 8{,}4$ lần. Với vật nhỏ và chậm, lực cản tăng tỉ lệ thuận với tốc độ (@sec:drg-raindrops). Ở tốc độ thấp, lực cản này lớn hơn $b v^2$, nên giọt rơi chậm hơn.

(d) Giọt mưa phùn cần $\qty{500}{m} / \qty{0.72}{m/s} = \qty{694}{s}$, khoảng 12 phút. Trong thời gian đó, gió mang nó đi $\qty{5.0}{m/s} \times \qty{694}{s} = \qty{3470}{m}$, khoảng \qty{3.5}{km}. Giọt \qty{2.0}{mm} cần $\qty{500}{m} / \qty{6.49}{m/s} = \qty{77}{s}$ và trôi đi khoảng \qty{385}{m}.

(e) Hạt bụi nhỏ hơn giọt nhỏ nhất ở (a), nên tốc độ giới hạn của nó còn nhỏ hơn. Không khí trong phòng chuyển động nhẹ lên xuống nhờ hơi ấm của người và máy sưởi. Các dòng khí này nhanh hơn tốc độ rơi của hạt bụi, nên chúng giữ nó lơ lửng trong không khí hàng giờ.
:::

::: answer exr:drg-cargo
(a) \qty{49.5}{m/s} và \qty{6.07}{m/s}. (b) \qty{1.88}{m}. (c) \qty{98.1}{kN}, gấp 66,7 lần trọng lượng. (d) \qty{8.58}{m/s}, lớn gấp 1,41 lần.
:::

::: solution exr:drg-cargo
(a) Trọng lượng là $\qty{150}{kg} \times \const{g} = \qty{1471.5}{N}$. Theo @eq:drg-terminal, trước khi tán dù mở, $v_t = \sqrt{\qty{1471.5}{N} / \qty{0.60}{kg/m}} = \qty{49.5}{m/s}$. Khi tán dù đã mở, $v_t = \sqrt{\qty{1471.5}{N} / \qty{40}{kg/m}} = \qty{6.07}{m/s}$.

(b) Rơi từ trạng thái đứng yên khi không có không khí cho $v^2 = 2 g h$ (@eq:acc-v2). Vậy $h = v^2 / (2 g) = (\qty{6.07}{m/s})^2 / (2 \times \const{g}) = \qty{1.88}{m}$. Thùng hàng chạm đất như khi rơi từ mái một nhà kho thấp.

(c) Ở tốc độ giới hạn thứ nhất, $v_t^2 = \qty{1471.5}{N} / \qty{0.60}{kg/m} = \qty{2452.5}{m^2/s^2}$. Lực cản sẽ là $\qty{40}{kg/m} \times \qty{2452.5}{m^2/s^2} = \qty{98.1}{kN}$. Ở tốc độ giới hạn thứ nhất, lực cản bằng trọng lượng với $b = \qty{0.60}{kg/m}$. Vậy lực cản mới gấp $40 / 0{,}60 = 66{,}7$ lần trọng lượng. Dây đai và thùng hàng sẽ phải chịu lực này trong tích tắc, và chúng có thể bị đứt. Tán dù phồng lên trong vài giây cho thùng hàng chậm lại trong khi $b$ tăng dần. Với người nhảy dù ở @sec:drg-raindrops, lực cản chỉ đạt khoảng 7,6 lần trọng lượng của cô.

(d) $v_t = \sqrt{\qty{300}{kg} \times \const{g} / \qty{40}{kg/m}} = \qty{8.58}{m/s}$. Khối lượng gấp đôi cho tốc độ giới hạn gấp $\sqrt{2} = 1{,}41$ lần.
:::

::: answer exr:drg-scale
(a) $v_t^2 = m g / b$ tăng theo $k^3 / k^2 = k$. (b) \qty{19.8}{m/s} và \qty{28.0}{m/s}. (c) \qty{17.7}{m/s}. (d) Tỉ lệ khoảng 1/125, nên chiều cao khoảng \qty{1.4}{cm}. Vật nhỏ có tốc độ giới hạn nhỏ.
:::

::: hint exr:drg-scale
(a) Khối lượng bằng khối lượng riêng nhân với thể tích, và mỗi kích thước của thể tích tăng $k$ lần. Thừa số cản tăng theo diện tích hướng về phía luồng khí, như ở @ex:drg-raindrop. Thay cả hai vào @eq:drg-terminal. (b) Với \qty{2.0}{cm}, khối lượng là $\qty{900}{kg/m^3} \times \pi (\qty{0.020}{m})^3/6 = \qty{3.77e-3}{kg}$. Tiết diện là $\pi (\qty{0.020}{m})^2/4$, và $b = \qty{9.42e-5}{kg/m}$. Hạt mưa đá \qty{4.0}{cm} có $k = 2$. Để kiểm tra, hạt mưa đá có kích thước gấp 10 lần giọt mưa \qty{2.0}{mm}, và khối lượng riêng bằng 0,9 lần khối lượng riêng của giọt. (c) Dùng (a) với $k = 1/10$ và tốc độ giới hạn \qty{56.0}{m/s}. (d) Tìm $k$ từ $\sqrt{k} = \qty{5.0}{m/s} / \qty{56.0}{m/s}$. Con kiến nhỏ hơn vật này rất nhiều.
:::

::: answer exr:drg-filters
(a) $\qty{1.32}{g} \pm \qty{0.01}{g}$. Các chồng có khối lượng 1,32, 2,64, 3,96 và \qty{5.28}{g}. (b) $v_t^2$: 1,3225, 2,56, 3,9204 và \qty{5.1529}{m^2/s^2}. Độ bất định: 0,069, 0,128, 0,198 và \qty{0.227}{m^2/s^2}. (c) $b = \qty{0.0100}{kg/m} \pm \qty{0.0004}{kg/m}$. (d) \qty{0.00979}{kg/m}. Có. (e) \qty{3.22}{m/s}. Chồng tám giấy lọc vẫn đang nhanh dần khi chạm sàn.
:::

::: solution exr:drg-filters
(a) Một giấy lọc có khối lượng $\qty{132}{g} / 100 = \qty{1.32}{g}$. Cân đọc tới \qty{1}{g}, nên độ bất định của một giấy lọc là $\qty{1}{g}/100 = \qty{0.01}{g}$. Các chồng có khối lượng \qty{1.32}{g}, \qty{2.64}{g}, \qty{3.96}{g} và \qty{5.28}{g}.

(b) Với một giấy lọc, $v_t^2 = (\qty{1.15}{m/s})^2 = \qty{1.3225}{m^2/s^2}$, và $2 v_t \Delta v = 2 \times \qty{1.15}{m/s} \times \qty{0.03}{m/s} = \qty{0.069}{m^2/s^2}$. Các chồng khác cho $v_t^2$ = 2,56, 3,9204 và \qty{5.1529}{m^2/s^2}, với độ bất định 0,128, 0,198 và \qty{0.227}{m^2/s^2}.

(c) Đường thẳng tốt nhất đi qua gốc tọa độ có độ dốc khoảng \qty{980}{m^2/(s^2 kg)}. Đường dốc nhất đi qua đầu trên thanh sai số của chồng hai giấy lọc: $\qty{2.688}{m^2/s^2} / \qty{0.00264}{kg} = \qty{1018}{m^2/(s^2 kg)}$. Đường ít dốc nhất đi qua đầu dưới thanh sai số của một giấy lọc: $\qty{1.2535}{m^2/s^2} / \qty{0.00132}{kg} = \qty{950}{m^2/(s^2 kg)}$. Như ở @ex:drg-lab-slope, $b = g / \text{độ dốc}$. Đường thẳng tốt nhất cho $\const{g} / \qty{980}{m^2/(s^2 kg)} = \qty{0.0100}{kg/m}$. Hai đường kia cho \qty{0.0096}{kg/m} và \qty{0.0103}{kg/m}. Nửa hiệu của chúng là \qty{0.00035}{kg/m}, nên $b = \qty{0.0100}{kg/m} \pm \qty{0.0004}{kg/m}$.

(d) $b = m g / v_t^2 = \qty{0.00132}{kg} \times \const{g} / \qty{1.3225}{m^2/s^2} = \qty{0.00979}{kg/m}$. Giá trị này nằm trong khoảng ở (c), nên hai giá trị phù hợp với nhau.

(e) Tám giấy lọc có khối lượng \qty{10.56}{g}. Đường thẳng cho $v_t^2 = \qty{980}{m^2/(s^2 kg)} \times \qty{0.01056}{kg} = \qty{10.35}{m^2/s^2}$, nên $v_t = \qty{3.22}{m/s}$. Số đọc \qty{2.98}{m/s} quá thấp. Chồng giấy lọc phải rơi khoảng $2 \times \qty{0.01056}{kg} / \qty{0.0100}{kg/m} = \qty{2.1}{m}$ mới đạt 99 phần trăm tốc độ giới hạn. Quãng đường này dài hơn cả độ cao thả \qty{1.50}{m}. Vì vậy dưới mốc, chồng giấy lọc vẫn đang nhanh dần, và tốc độ trung bình của nó ở đó nhỏ hơn $v_t$. Sai số này làm số đọc lệch về một phía, nên nó là sai số hệ thống. Thả từ cao hơn, chẳng hạn xuống giếng cầu thang, sẽ khắc phục được nó.
:::

::: answer exr:drg-frame-rate
(a) Dài gấp 8 lần giá trị đúng. Có. (b) \qty{0.1245}{m/s} và \qty{0.246}{m/s}. (c) \qty{0.316}{kg/m}, lớn gấp 64 lần giá trị đúng. (d) Mọi $v_t^2$ đều nhỏ hơn giá trị đúng 64 lần. Đây là sai số hệ thống. (e) Bấm giờ một lần thả bằng đồng hồ bấm giây, và so sánh với thời gian của Tracker. Rồi đặt tốc độ khung hình là 240 trong Tracker.
:::

::: solution exr:drg-frame-rate
(a) Điện thoại ghi một khung hình mỗi $1/240$ giây. Tracker coi mỗi khung hình kéo dài $1/30$ giây, gấp $240/30 = 8$ lần. Vậy mọi thời gian trong bảng của cô dài gấp 8 lần giá trị đúng. Quãng đường lấy từ thước mét trong hình, nên chúng đúng.

(b) Mỗi tốc độ là quãng đường chia cho thời gian dài gấp 8 lần giá trị đúng. Vậy mỗi tốc độ nhỏ hơn giá trị đúng 8 lần. Một cốc cho $\qty{0.996}{m/s} / 8 = \qty{0.1245}{m/s}$, và bốn cốc cho $\qty{1.970}{m/s} / 8 = \qty{0.246}{m/s}$.

(c) $b = m g / v_t^2 = \qty{4.905e-3}{N} / (\qty{0.1245}{m/s})^2 = \qty{0.316}{kg/m}$. Giá trị này gấp $8^2 = 64$ lần giá trị đúng \qty{0.00494}{kg/m}.

(d) Mọi tốc độ đều giảm 8 lần như nhau, nên mọi $v_t^2$ đều giảm 64 lần. Các điểm cùng dịch xuống, nên chúng vẫn nằm trên một đường thẳng đi qua gốc tọa độ. Chỉ có độ dốc nhỏ hơn giá trị đúng 64 lần. Sai số làm mọi số đọc lệch theo cùng một kiểu là sai số hệ thống, và thả thêm nhiều lần không loại bỏ được nó.

(e) Một cốc rơi \qty{1.50}{m} với tốc độ gần \qty{1}{m/s}, nên lần rơi kéo dài khoảng \qty{1.5}{s}. Đồng hồ bấm giây cho thấy điều này. Theo đồng hồ của Tracker, lần rơi kéo dài gấp 8 lần, khoảng \qty{12}{s}. Để sửa lỗi, đặt tốc độ khung hình của đoạn video là 240 khung hình mỗi giây trong Tracker.
:::

::: answer exr:drg-claims
(a) Trọng lượng và lực cản cùng tác dụng lên giọt mưa và cân bằng nhau. (b) Quả bóng thép có tốc độ giới hạn lớn hơn. (c) Lực cản tăng gấp bốn. (d) Người bạn vẫn chuyển động xuống; cô chỉ chậm lại.
:::

::: solution exr:drg-claims
(a) Hai lực tác dụng lên giọt mưa. Trái Đất kéo nó xuống, và không khí đẩy nó lên bằng lực cản. Ở tốc độ không đổi, hai lực có cùng độ lớn, nên hợp lực bằng không (@law:inr-first-law, @mis:drg-no-forces).

(b) Hai quả bóng có cùng kích thước và hình dạng, nên chúng có cùng $b$. Quả bóng thép có khối lượng lớn hơn, nên trọng lượng lớn hơn. Theo @eq:drg-terminal, $v_t = \sqrt{m g / b}$, nên quả bóng thép đạt tốc độ giới hạn lớn hơn và chạm đất trước (@mis:drg-same-speed). Các vật chỉ rơi như nhau khi không có không khí.

(c) Với ô tô, lực cản là $b v^2$, nên tốc độ gấp đôi cho lực cản gấp $2^2 = 4$ lần (@sec:drg-air-pushes). Lực cản tỉ lệ thuận với tốc độ chỉ đúng với vật nhỏ và chậm như bụi (@mis:drg-linear).

(d) Máy quay rơi cùng người nhảy dù, với tốc độ gần bằng tốc độ giới hạn của cô. Khi người bạn mở dù, lực cản lên người bạn tăng vượt trọng lượng của cô. Hợp lực lên người bạn hướng lên, nên cô chậm lại, nhưng vẫn chuyển động xuống. So với máy quay đang rơi nhanh hơn, cô chuyển động lên (@sec:vel-relative, @mis:drg-parachute-up).
:::
