---
title: Lời giải
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/solutions.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:amo-ready
1. Lực tác dụng vuông góc, nên cánh tay đòn của nó là cả đoạn \qty{0.40}{m}. Theo @eq:trq-torque, $\tau = \qty{20}{N} \times \qty{0.40}{m} = \qty{8.0}{N m}$.
2. 60 vòng/phút là một vòng mỗi giây, và một vòng là $2\pi$ rad. Vậy $\omega = 2\pi \times \qty{1}{s^{-1}} = \qty{6.28}{rad/s}$, @eq:rot-period.
3. Theo @tbl:moi-shapes, $I = \frac{1}{2} \times \qty{4.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.020}{kg m^2}$. Theo @eq:moi-krot, $K_\text{rot} = \frac{1}{2} \times \qty{0.020}{kg m^2} \times (\qty{10}{rad/s})^2 = \qty{1.0}{J}$.
4. Theo @eq:imp-momentum, $p = \qty{0.50}{kg} \times \qty{2.0}{m/s} = \qty{1.0}{kg m/s}$. Hai xe giữ nguyên động lượng này, nên tốc độ của chúng là $\qty{1.0}{kg m/s}/\qty{1.00}{kg} = \qty{1.0}{m/s}$.
5. Lực tác dụng dọc theo chuyển động, nên $W = \qty{30}{N} \times \qty{0.40}{m} = \qty{12}{J}$.
:::

::: answer chk:amo-angular-momentum
1. Theo @eq:amo-l, $L = \qty{0.40}{kg m^2} \times \qty{5.0}{rad/s} = \qty{2.0}{kg m^2/s}$.
2. Từ @eq:amo-point, $L = \qty{0.10}{kg} \times \qty{4.0}{m/s} \times \qty{0.80}{m} = \qty{0.32}{kg m^2/s}$. Theo cách kia, $I = m r^2 = \qty{0.064}{kg m^2}$ và $\omega = v/r = \qty{5.0}{rad/s}$, nên lại có $I\omega = \qty{0.32}{kg m^2/s}$.
3. Theo @eq:amo-point, $L = \qty{0.50}{kg} \times \qty{2.0}{m/s} \times \qty{0.30}{m} = \qty{0.30}{kg m^2/s}$. Nó không đổi, vì $v$ và $r_\perp$ giữ nguyên khi đĩa tiếp tục trượt.
4. Quạt được thêm $\Delta L = \qty{0.010}{kg m^2} \times \qty{50}{rad/s} = \qty{0.50}{kg m^2/s}$, nên theo @eq:amo-torque, $\tau_\text{net} = \qty{0.50}{kg m^2/s}/\qty{2.0}{s} = \qty{0.25}{N m}$.
5. Khi quay cùng chiều kim đồng hồ, $L$ âm. Vậy $L = -(\qty{0.20}{kg m^2} \times \qty{3.0}{rad/s}) = -\qty{0.60}{kg m^2/s}$.
:::

::: answer chk:amo-conservation
1. Theo @eq:amo-conservation, $\omega_2 = \qty{2.0}{kg m^2} \times \qty{4.0}{rad/s}/\qty{0.80}{kg m^2} = \qty{10}{rad/s}$.
2. Đĩa thứ nhất có $L = \qty{0.030}{kg m^2} \times \qty{12}{rad/s} = \qty{0.36}{kg m^2/s}$. Trục trơn, và các mômen lực giữa hai đĩa là mômen của nội lực. Vậy $\omega = \qty{0.36}{kg m^2/s}/\qty{0.040}{kg m^2} = \qty{9.0}{rad/s}$.
3. Ma sát của mặt băng lên lưỡi giày và lực đẩy của không khí tạo ra một mômen lực nhỏ từ bên ngoài. Mômen lực này ngược chiều quay. Qua nhiều vòng, nó lấy đi mômen động lượng.
4. Vận tốc góc tăng gấp ba lần. Điều kiện là không có mômen lực tổng hợp từ bên ngoài đối với trục quay. Trên không, trọng lượng không tạo ra mômen lực đối với khối tâm.
5. Lúc chạm đất, $L = 0$, như lúc bắt đầu. Con mèo quay hai nửa thân theo hai chiều ngược nhau. Nửa có chân co lại có $I$ nhỏ và quay được nhiều. Nửa có chân duỗi ra có $I$ lớn và quay một chút theo chiều kia. Rồi con mèo đổi vai trò hai cặp chân, nên tổng vẫn bằng không.
:::

::: answer chk:amo-spin-energy
1. Theo @eq:amo-krot, $K_\text{rot} = (\qty{2.0}{kg m^2/s})^2/(2 \times \qty{0.40}{kg m^2}) = \qty{5.0}{J}$.
2. $L$ không đổi, nên theo @eq:amo-krot, $K_\text{rot}$ tăng gấp $4{,}0/2{,}0 = 2$ lần.
3. Bánh xe B có động năng quay gấp đôi. Lí do là với cùng $L$, @eq:amo-krot cho $K_\text{rot}$ lớn hơn ứng với $I$ nhỏ hơn.
4. Lực kéo tác dụng dọc theo cánh tay, hướng về trục. Nó là nội lực, nên không tạo ra mômen lực tổng hợp, và $L$ không đổi. Nhưng hai bàn tay chuyển động một phần dọc theo lực kéo, theo góc nhỏ hơn 90°. Vì vậy lực kéo thực hiện công dương, và $K_\text{rot}$ tăng.
5. $L$ không đổi và $I$ tăng gấp ba, nên $K_\text{rot} = \qty{100}{J}/3 = \qty{33}{J}$. Công của lực kéo là $\qty{33}{J} - \qty{100}{J} = -\qty{67}{J}$. Công này âm: hai cánh tay giữ hai bàn tay lại, và năng lượng trở thành nhiệt trong các cơ.
:::

::: answer chk:amo-earth
1. Ngắn đi, khoảng 1 %. $L$ không đổi và $I$ giảm 1 %, nên $\omega$ tăng khoảng 1 %. Ngày ngắn đi khoảng $0{,}01 \times \qty{86164}{s} = \qty{862}{s}$, tức khoảng 14 phút.
2. Trong 1000 năm, Mặt Trăng lùi xa thêm $1000 \times \qty{38.3}{mm} = \qty{38.3}{m}$.
3. Ngày cần $\qty{9}{ms}/(\qty{1.8}{ms} \text{ mỗi thế kỉ}) = 5$ thế kỉ, tức 500 năm.
4. Lực hút hướng thẳng về Mặt Trời, nên nó không có cánh tay đòn đối với Mặt Trời. Nó không tạo ra mômen lực, và $L$ đối với Mặt Trời không đổi.
5. Theo @eq:amo-kepler, $v_2 = \qty{51}{km/s} \times \qty{1.0e8}{km}/\qty{5.0e9}{km} = \qty{1.02}{km/s}$, khoảng \qty{1.0}{km/s}.
:::

## Bài tập

::: answer exr:amo-car-post
(a) \qty{18000}{kg m/s}; $+\qty{1.4e5}{kg m^2/s}$; (b) \qty{60.5}{m}; như cũ, $+\qty{1.4e5}{kg m^2/s}$; (c) bằng không.
:::

::: solution exr:amo-car-post
(a) Động lượng là $p = \qty{1200}{kg} \times \qty{15}{m/s} = \qty{18000}{kg m/s}$. Cánh tay đòn đối với cột đèn là $r_\perp = \qty{8.0}{m}$. Theo @eq:amo-point,
$$ L = m v r_\perp = \qty{1200}{kg} \times \qty{15}{m/s} \times \qty{8.0}{m} = \qty{1.44e5}{kg m^2/s} , $$
tức khoảng \qty{1.4e5}{kg m^2/s}. Ô tô đi qua cột đèn ngược chiều kim đồng hồ, nên $L$ dương.

(b) Ô tô ở cách điểm gần nhất \qty{60}{m} dọc theo đường, và cách cột \qty{8.0}{m} sang một bên. Theo định lí Pythagoras, khoảng cách từ ô tô tới cột đèn là $\sqrt{60^2 + 8{,}0^2} = \qty{60.5}{m}$. Cánh tay đòn vẫn là khoảng cách từ cột đèn tới đường đi của ô tô, \qty{8.0}{m}. Tốc độ cũng không đổi, nên $L$ vẫn là \qty{1.4e5}{kg m^2/s}.

(c) Đường đi của ô tô này đi qua cột đèn, nên $r_\perp = 0$ và $L = 0$. Động lượng lớn không có nghĩa là mômen động lượng lớn: cánh tay đòn cũng quan trọng.
:::

::: answer exr:amo-grinder
(a) \qty{0.010}{kg m^2}; \qty{3.0}{kg m^2/s}; (b) \qty{5.0}{s}; (c) \qty{60}{s}.
:::

::: solution exr:amo-grinder
(a) Theo @tbl:moi-shapes, $I = \frac{1}{2} \times \qty{2.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.010}{kg m^2}$, và theo @eq:amo-l, $L = \qty{0.010}{kg m^2} \times \qty{300}{rad/s} = \qty{3.0}{kg m^2/s}$.

(b) Bánh mài bắt đầu từ trạng thái nghỉ, nên $\Delta L = \qty{3.0}{kg m^2/s}$. Theo @eq:amo-torque, $\Delta t = \Delta L/\tau_\text{net}$:
$$ \Delta t = \frac{\qty{3.0}{kg m^2/s}}{\qty{0.60}{N m}} = \qty{5.0}{s} . $$
Kiểm tra: theo @eq:moi-second-law, $\alpha = \qty{0.60}{N m}/\qty{0.010}{kg m^2} = \qty{60}{rad/s^2}$. Với gia tốc góc này, cần $300/60 = \qty{5.0}{s}$ để đạt \qty{300}{rad/s}, đúng bằng thời gian ở trên.

(c) Bây giờ mômen lực tổng hợp là $-\qty{0.050}{N m}$, và $\Delta L = 0 - \qty{3.0}{kg m^2/s}$. Vậy $\Delta t = \qty{3.0}{kg m^2/s}/\qty{0.050}{N m} = \qty{60}{s}$. Mômen của lực ma sát chỉ bằng 1/12 mômen lực của động cơ, nên thời gian dừng gấp 12 lần thời gian khởi động.
:::

::: answer exr:amo-merry-go-round
(a) \qty{269}{kg m^2} trước, \qty{197}{kg m^2} sau; (b) \qty{1.64}{rad/s}, khi không có mômen lực tổng hợp từ bên ngoài đối với trục; (c) \qty{193.5}{J} và \qty{264.3}{J}; phần tăng khoảng \qty{71}{J} đến từ các cơ của đứa trẻ; (d) \qty{1.2}{rad/s}; $-\qty{71}{J}$.
:::

::: solution exr:amo-merry-go-round
(a) Đĩa có $I = \frac{1}{2} \times \qty{150}{kg} \times (\qty{1.6}{m})^2 = \qty{192}{kg m^2}$, theo @tbl:moi-shapes. Ở vành, đứa trẻ thêm vào $m r^2 = \qty{30}{kg} \times (\qty{1.6}{m})^2 = \qty{76.8}{kg m^2}$, @eq:moi-point. Vậy $I_1 = \qty{268.8}{kg m^2}$, tức khoảng \qty{269}{kg m^2}. Ở \qty{0.40}{m}, đứa trẻ chỉ thêm vào \qty{4.8}{kg m^2}, nên $I_2 = \qty{196.8}{kg m^2}$, tức khoảng \qty{197}{kg m^2}.

(b) Trục quay tự do, và các lực giữa đứa trẻ và đĩa là nội lực. Vậy không có mômen lực tổng hợp từ bên ngoài đối với trục, và $L$ không đổi. Ta có $L = \qty{268.8}{kg m^2} \times \qty{1.2}{rad/s} = \qty{322.56}{kg m^2/s}$. Theo @eq:amo-conservation,
$$ \omega_2 = \frac{\qty{322.56}{kg m^2/s}}{\qty{196.8}{kg m^2}} = \qty{1.64}{rad/s} . $$

(c) Theo @eq:amo-krot, $K_1 = (\qty{322.56}{kg m^2/s})^2/(2 \times \qty{268.8}{kg m^2}) = \qty{193.5}{J}$. Theo cùng cách, $K_2 = (\qty{322.56}{kg m^2/s})^2/(2 \times \qty{196.8}{kg m^2}) = \qty{264.3}{J}$. Vậy năng lượng tăng thêm $\qty{264.3}{J} - \qty{193.5}{J} = \qty{70.8}{J}$, khoảng \qty{71}{J}. Để đi vào trong, đứa trẻ phải kéo vào đu quay, và lực kéo này thực hiện công dương. Các cơ của đứa trẻ cung cấp năng lượng, như hai cánh tay của vận động viên trượt băng ở @sec:amo-spin-energy.

(d) Đứa trẻ trở lại vành, nên $I$ lại là \qty{268.8}{kg m^2}. $L$ vẫn không đổi, nên $\omega$ lại là \qty{1.2}{rad/s}, và $K_\text{rot}$ lại là \qty{193.5}{J}. Công của đứa trẻ là $\qty{193.5}{J} - \qty{264.3}{J} = -\qty{70.8}{J}$, khoảng $-\qty{71}{J}$. Khi đứa trẻ đi ra ngoài, lực ma sát từ đu quay kéo đứa trẻ vào trong, về phía trục. Vì vậy công này âm.
:::

::: answer exr:amo-clay-ring
(a) \qty{0.040}{kg m^2}; (b) \qty{2.4}{rad/s}; (c) \qty{0.48}{J} trước, \qty{0.29}{J} sau, mất 40 %; (d) lực ma sát giữa vòng và bàn xoay là nội lực; nó biến năng lượng thành nhiệt.
:::

::: solution exr:amo-clay-ring
(a) Toàn bộ khối lượng của vòng mảnh nằm ở bán kính của vòng, nên $I = m r^2 = \qty{1.0}{kg} \times (\qty{0.20}{m})^2 = \qty{0.040}{kg m^2}$.

(b) Trục trơn, và vòng rơi thẳng xuống bàn xoay. Vậy không có mômen lực tổng hợp từ bên ngoài đối với trục. Bàn xoay có $L = \qty{0.060}{kg m^2} \times \qty{4.0}{rad/s} = \qty{0.24}{kg m^2/s}$, còn vòng không có mômen động lượng. Gộp lại, chúng có $I = \qty{0.100}{kg m^2}$, nên theo @eq:amo-conservation
$$ \omega_2 = \frac{\qty{0.24}{kg m^2/s}}{\qty{0.100}{kg m^2}} = \qty{2.4}{rad/s} . $$

(c) Trước khi vòng rơi xuống, $K_1 = \frac{1}{2} \times \qty{0.060}{kg m^2} \times (\qty{4.0}{rad/s})^2 = \qty{0.48}{J}$, theo @eq:moi-krot. Sau đó, $K_2 = \frac{1}{2} \times \qty{0.100}{kg m^2} \times (\qty{2.4}{rad/s})^2 = \qty{0.288}{J}$, tức khoảng \qty{0.29}{J}. Phần mất đi là \qty{0.19}{J}, và $0{,}192/0{,}48 = 0{,}40$, nên 40 % năng lượng bị mất. Kiểm tra: với $L$ không đổi, @eq:amo-krot cho thấy $K_\text{rot}$ được nhân với $0{,}060/0{,}100 = 0{,}60$, cùng kết quả.

(d) Trong lúc vòng trượt, lực ma sát tác dụng giữa vòng và bàn xoay. Các lực này là nội lực, nên tổng các mômen của chúng bằng không và $L$ không đổi. Nhưng hai bề mặt trượt lên nhau, và lực ma sát biến động năng thành nhiệt. Đây là một va chạm mềm của các vật quay, giống các va chạm ở @sec:mom-sticky.
:::

::: answer exr:amo-one-second
(a) Khoảng 556 thế kỉ, tức khoảng 56 000 năm; (b) khoảng 435 thế kỉ, tức khoảng 43 000 năm; (c) khoảng \qty{1.1}{s}; khoảng mỗi năm một giây nhuận.
:::

::: solution exr:amo-one-second
(a) Một giây là \qty{1000}{ms}, nên với \qty{1.8}{ms} mỗi thế kỉ, cần $1000/1{,}8 = 556$ thế kỉ. Đó là khoảng 56 000 năm, hay $5{,}6 \times 10^{4}$ năm.

(b) Với \qty{2.3}{ms} mỗi thế kỉ, cần $1000/2{,}3 = 435$ thế kỉ, khoảng 43 000 năm, hay $4{,}3 \times 10^{4}$ năm.

(c) Mỗi ngày làm độ trễ tăng thêm \qty{3.1}{ms}. Sau 365 ngày, độ trễ thành $365 \times \qty{3.1}{ms} = \qty{1.13}{s}$, tức khoảng \qty{1.1}{s}. Vậy khi đó đồng hồ cần thêm khoảng một giây nhuận mỗi năm. Điều này không đòi hỏi ngày phải dài thêm: độ trễ cộng dồn vì cùng một phần dư nhỏ lặp lại mỗi ngày.
:::

::: answer exr:amo-powers
(a) Khoảng $10^{34}$ kg m²/s; (b) khoảng \qty{75}{kg m^2/s}, tức $10^2$ kg m²/s; (c) khoảng $10^{32}$ bánh xe; (d) khoảng \qty{1.6e26}{kg m^2/s} trong một thế kỉ, và mômen lực khoảng \qty{5e16}{N m}.
:::

::: solution exr:amo-powers
(a) \qty{5.85e33}{kg m^2/s} nằm giữa $10^{33}$ và $10^{34}$. Trên thang lũy thừa của mười, điểm chính giữa hai số này là $\sqrt{10} \times 10^{33} = 3{,}16 \times 10^{33}$. Số đã cho lớn hơn điểm đó, nên nó gần $10^{34}$ hơn.

(b) Bánh xe có $I = \frac{1}{2} \times \qty{20}{kg} \times (\qty{0.30}{m})^2 = \qty{0.90}{kg m^2}$, theo @tbl:moi-shapes. Bánh xe lăn, nên $\omega = v/r = \qty{25}{m/s}/\qty{0.30}{m} = \qty{83}{rad/s}$ theo @eq:moi-rolling, và $L = I\omega = \qty{0.90}{kg m^2} \times \qty{83}{rad/s} = \qty{75}{kg m^2/s}$, khoảng $10^2$ kg m²/s.

(c) Tỉ số là $5{,}85 \times 10^{33}/75 = 7{,}8 \times 10^{31}$, khoảng $10^{32}$. Bánh xe thật có phần lớn khối lượng ở lốp, xa trục, nên $I$ của nó có thể lớn hơn một chút. Điều đó không làm thay đổi lũy thừa của mười.

(d) Trong một thế kỉ, ngày dài thêm theo tỉ lệ $\qty{2.3e-3}{s}/\qty{86400}{s} = 2{,}7 \times 10^{-8}$. Vậy $\omega$ và $L$ giảm theo cùng tỉ lệ: $\Delta L \approx 2{,}7 \times 10^{-8} \times \qty{5.85e33}{kg m^2/s} = \qty{1.6e26}{kg m^2/s}$. Một thế kỉ là $100 \times 365{,}25 \times \qty{86400}{s} = \qty{3.16e9}{s}$. Vì vậy theo @eq:amo-torque, mômen lực vào khoảng $\qty{1.6e26}{kg m^2/s}/\qty{3.16e9}{s} = \qty{5e16}{N m}$, ngược chiều quay. Đó là một mômen lực rất lớn, nhưng Trái Đất còn có một mômen động lượng lớn hơn nhiều để mất đi.
:::

::: answer exr:amo-lod-years
(a) $-\qty{2.27}{ms}$, tức khoảng $-\qty{3.8}{ms}$ mỗi thế kỉ; (b) khoảng \qty{1.1}{ms}; (c) từ 1995 đến 2005, khoảng $-\qty{19}{ms}$ mỗi thế kỉ, gấp mười lần tốc độ tìm từ nhật thực và nguyệt thực và ngược dấu; (d) lõi lỏng, đại dương và khí quyển.
:::

::: solution exr:amo-lod-years
(a) Từ năm 1965 đến năm 2025, phần dư thay đổi $-0{,}07 - 2{,}20 = -\qty{2.27}{ms}$. 60 năm là 0,60 thế kỉ, nên tốc độ trung bình là $-2{,}27/0{,}60 = -\qty{3.8}{ms}$ mỗi thế kỉ. Nhìn chung ngày đã ngắn đi, như ở @sec:amo-earth.

(b) Trong 0,60 thế kỉ, tốc độ tìm từ nhật thực và nguyệt thực cho $0{,}60 \times \qty{1.8}{ms} = \qty{1.08}{ms}$, tức phần tăng khoảng \qty{1.1}{ms}.

(c) Các thay đổi giữa các năm liền nhau trong bảng là $+0{,}49$; $-1{,}24$; $+0{,}86$; $-1{,}87$; $+0{,}82$ và $-\qty{1.33}{ms}$. Mức giảm lớn nhất là từ năm 1995 đến năm 2005, \qty{1.87}{ms} trong 0,10 thế kỉ. Đó là tốc độ $-1{,}87/0{,}10 = -\qty{18.7}{ms}$ mỗi thế kỉ, khoảng $-\qty{19}{ms}$. Tốc độ này nhanh gấp mười lần tốc độ \qty{1.8}{ms} mỗi thế kỉ tìm từ nhật thực và nguyệt thực, và ngược dấu.

(d) Ngày ngắn hơn nghĩa là $\omega$ lớn hơn. Với $I$ không đổi, phần rắn của Trái Đất khi đó có $L = I\omega$ lớn hơn. Không có mômen lực từ bên ngoài nào tác dụng nhanh như vậy, nên mômen động lượng đến từ các phần khác của Trái Đất. Lõi lỏng, đại dương và khí quyển mất đúng lượng mà phần rắn của Trái Đất nhận được.
:::

::: answer exr:amo-mars-areas
(a) \qty{22.0}{km/s}; (b) \qty{2.37e20}{m^2} ở cả hai điểm; (c) \qty{0.0111}{rad} và \qty{0.00763}{rad}, tỉ số 1,45; (d) xem lời giải.
:::

::: hint exr:amo-mars-areas
Với câu (b), diện tích tam giác bằng một nửa đáy nhân với chiều cao. Với câu (d), viết mỗi góc dưới dạng $v\,\Delta t/r$ và chia góc này cho góc kia. Sau đó dùng @eq:amo-kepler để thay $v_1/v_2$.
:::

::: solution exr:amo-mars-areas
(a) Theo @eq:amo-kepler,
$$ v_2 = v_1 \frac{r_1}{r_2} = \qty{26.5}{km/s} \times \frac{\qty{2.07e11}{m}}{\qty{2.49e11}{m}} = \qty{22.0}{km/s} . $$
Tốc độ giảm theo đúng tỉ lệ mà khoảng cách tăng.

(b) Một ngày là \qty{86400}{s}, nên ở điểm gần nhất, Sao Hoả đi được $\qty{26.5e3}{m/s} \times \qty{86400}{s} = \qty{2.29e9}{m}$ trong một ngày. Diện tích tam giác là
$$ \frac{1}{2} \times \qty{2.07e11}{m} \times \qty{2.29e9}{m} = \qty{2.37e20}{m^2} . $$
Ở điểm xa nhất, Sao Hoả đi được $\qty{22.0e3}{m/s} \times \qty{86400}{s} = \qty{1.90e9}{m}$. Diện tích là $\frac{1}{2} \times \qty{2.49e11}{m} \times \qty{1.90e9}{m} = \qty{2.37e20}{m^2}$, bằng diện tích ở điểm gần nhất. Đây là định luật thứ hai của Kepler: những khoảng thời gian bằng nhau cho những diện tích bằng nhau.

(c) Theo @eq:rot-arc, góc bằng độ dài cung chia cho bán kính. Ở điểm gần nhất, góc là $\qty{2.29e9}{m}/\qty{2.07e11}{m} = \qty{0.0111}{rad}$ mỗi ngày. Ở điểm xa nhất, góc là $\qty{1.90e9}{m}/\qty{2.49e11}{m} = \qty{0.00763}{rad}$. Tỉ số là $0{,}0111/0{,}00763 = 1{,}45$. Vậy nhìn từ Mặt Trời, Sao Hoả quay nhanh gấp 1,45 lần ở điểm gần nhất.

(d) Trong cùng thời gian $\Delta t$, hai góc là $v_1\,\Delta t/r_1$ và $v_2\,\Delta t/r_2$. Tỉ số của chúng là
$$ \frac{v_1\,\Delta t/r_1}{v_2\,\Delta t/r_2} = \frac{v_1}{v_2} \times \frac{r_2}{r_1} . $$
Theo @eq:amo-kepler, $v_1/v_2 = r_2/r_1$, nên tỉ số bằng $(r_2/r_1)^2$. Với Sao Hoả, $(2{,}49/2{,}07)^2 = 1{,}45$, như ở câu (c). Kiểm tra: tốc độ cho một thừa số $r_2/r_1$, còn khoảng cách ngắn hơn cho thừa số thứ hai.
:::
