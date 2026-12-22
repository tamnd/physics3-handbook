---
title: Lời giải
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/solutions.md
source_hash: "32953524"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bik-ready
1. $a = v^2/r = (\qty{5.0}{m/s})^2/\qty{10}{m} = \qty{2.5}{m/s^2}$, hướng vào tâm.
2. $F_\mathrm{max} = 0{,}80 \times \qty{785}{N} = \qty{628}{N}$.
3. $\tau = \qty{300}{N} \times \qty{0.050}{m} = \qty{15}{N m}$.
4. $\tan 20° = 0{,}364$, và $\arctan 0{,}50 = 26{,}6°$.
5. $\qty{20}{km/h} = \qty{20000}{m}/\qty{3600}{s} = \qty{5.56}{m/s}$.
:::

::: answer chk:bik-balance-by-steering
1. $T_\mathrm{f} = \sqrt{\qty{0.60}{m}/\const{g}} = \qty{0.247}{s}$. Đứa trẻ đổ nhanh hơn, vì hằng số thời gian ngắn hơn $\qty{0.335}{s}$ của người lớn.
2. Không làm gì được. Ở $v = 0$ số hạng lái $v^2\delta/w$ bằng không, nên xoay tay lái không tạo ra lực ngang nào. Người lái phải cho xe chạy, hoặc chống chân xuống đất.
3. Góc lái cần để giữ góc nghiêng tỉ lệ với $1/v^2$. Muốn góc lái gấp đôi thì tốc độ phải là $\qty{5.0}{m/s}/\sqrt{2} = \qty{3.54}{m/s}$.
:::

::: answer chk:bik-turning
1. $v = \qty{10}{m/s}$, nên $\tan\phi = (\qty{10}{m/s})^2/(\const{g} \times \qty{40}{m}) = 0{,}255$, và $\phi = 14{,}3°$.
2. $F_\mathrm{f} = mv^2/R$, nên ma sát phải tăng 4 lần. Điều đó chỉ làm được khi $\tan\phi \le \mu_s$. Ở khúc rẽ của câu 1, tốc độ gấp đôi cần $\tan\phi = 4 \times 0{,}255 = 1{,}02$, lớn hơn $0{,}8$ của mặt đường khô, nên lốp trượt.
3. Trước tiên người lái đánh lái nhẹ sang trái. Các điểm tiếp xúc chạy sang trái, ra khỏi chỗ dưới khối tâm, và xe bắt đầu nghiêng sang phải. Sau đó người lái đánh lái sang phải và giữ góc nghiêng của khúc rẽ.
:::

::: answer chk:bik-steering-geometry
1. $r\cos\theta = \qty{340}{mm} \times 0{,}3420 = \qty{116.3}{mm}$, nên $c_\mathrm{n} = \qty{116.3}{mm} - \qty{50}{mm} = \qty{66.3}{mm}$ và $c = \qty{66.3}{mm}/0{,}9397 = \qty{70.6}{mm}$.
2. Khoảng vết bằng không khi $d = r\cos\theta = \qty{340}{mm} \times 0{,}2924 = \qty{99.4}{mm}$.
3. Khi bánh trước nghiêng, lực thẳng đứng của mặt đất có thành phần vuông góc với bánh, hướng ra phía ngược chiều nghiêng. Lực này đặt tại điểm tiếp xúc, nằm sau trục lái đúng bằng khoảng vết pháp tuyến. Vì thế nó xoay đầu bánh sang trái, tức là vào chiều nghiêng.
:::

## Bài tập

::: answer exr:bik-tall-bike
(a) $\qty{0.428}{s}$. (b) $\qty{1.46}{s}$, so với $\qty{1.14}{s}$ khi $h = \qty{1.1}{m}$. (c) Hằng số thời gian tăng theo $\sqrt{h}$, nên cây chổi dài đổ chậm và bàn tay kịp đưa tới dưới nó.
:::

::: solution exr:bik-tall-bike
(a) Theo @eq:bik-fall, $T_\mathrm{f} = \sqrt{\qty{1.8}{m}/\const{g}} = \qty{0.428}{s}$.

(b) Theo @eq:bik-fall-time với tỉ số $30°/2° = 15$, $t_1 = \qty{0.428}{s} \times \operatorname{arcosh} 15 = \qty{0.428}{s} \times 3{,}400 = \qty{1.46}{s}$. Với $h = \qty{1.1}{m}$, $t_1 = \qty{0.335}{s} \times 3{,}400 = \qty{1.14}{s}$. Xe cao cho người lái thêm khoảng $\qty{0.3}{s}$.

(c) Cây chổi và cây bút chì cũng là con lắc ngược, với bàn tay đóng vai điểm tiếp xúc. Bút chì có $h = \qty{7}{cm}$ cho hằng số thời gian $\sqrt{h/\const{g}}$ là $\qty{0.084}{s}$, quá ngắn để tay theo kịp. Cây chổi có $h$ gần $\qty{1}{m}$ cho khoảng $\qty{0.3}{s}$, ngang với xe đạp.
:::

::: answer exr:bik-spread-mass
(a) Xem lời giải. (b) $T_\mathrm{f} = \qty{0.351}{s}$. Cú đổ mất $\qty{0.870}{s}$, lâu hơn $\qty{0.830}{s}$ khoảng 5 phần trăm.
:::

::: solution exr:bik-spread-mass
(a) Theo @eq:radius-of-gyration, mômen quán tính đối với trục qua khối tâm là $mk^2$. Đường tiếp xúc song song với trục này, cách nó $h$. Vậy theo @eq:parallel-axis, mômen quán tính đối với đường tiếp xúc là $I = mk^2 + mh^2$. Mômen lực của trọng lực vẫn là $m\const{g}h\sin\phi$, nên khi góc nghiêng nhỏ
$$ m(h^2 + k^2)\,\ddot\phi = m\const{g}h\phi , \qquad T_\mathrm{f} = \sqrt{\frac{h^2 + k^2}{\const{g}h}} . $$

(b) $h^2 + k^2 = \qty{1.21}{m^2} + \qty{0.1225}{m^2} = \qty{1.3325}{m^2}$, nên $T_\mathrm{f} = \sqrt{\qty{1.3325}{m^2}/(\const{g} \times \qty{1.1}{m})} = \qty{0.351}{s}$. Thời gian từ $5°$ tới $30°$ là $\qty{0.351}{s} \times \operatorname{arcosh} 6 = \qty{0.351}{s} \times 2{,}478 = \qty{0.870}{s}$. So với mô hình chất điểm, tỉ số là $0{,}351/0{,}335 = 1{,}05$, tức cú đổ chậm hơn khoảng 5 phần trăm. Với ô Dự đoán, mô hình chất điểm là đủ tốt.
:::

::: answer exr:bik-steer-gain
(a) Xem gợi ý. (b) $K = 0{,}392$. (c) $\qty{2.10}{s}$. (d) Dao động giữ nguyên biên độ mãi mãi. Người lái thật còn đánh lái theo tốc độ thay đổi của góc nghiêng.
:::

::: hint exr:bik-steer-gain
(a) Với $\delta = K\phi$, @eq:bik-steer-lean trở thành $h\ddot\phi = -(v^2K/w - \const{g})\phi$. So sánh với phương trình của vật nặng gắn lò xo. (b) $K = \const{g}w/v^2$. (c) Với $K = 2\const{g}w/v^2$, biểu thức trong ngoặc bằng $\const{g}$. Khi đó tần số góc là $\sqrt{\const{g}/h} = 1/T_\mathrm{f}$ và chu kì là $2\pi T_\mathrm{f}$. (d) Phương trình không có số hạng chứa $\dot\phi$, giống lò xo không ma sát. Hãy thử quy tắc $\delta = K\phi + K'\dot\phi$.
:::

::: answer exr:bik-tracks-dir
(a) Vết B. (b) Sang trái. (c) Khoảng $\qty{1.1}{m}$.
:::

::: solution exr:bik-tracks-dir
(a) Vết B lượn ra xa hơn vết A về cả hai phía và cắt qua vết A. Bánh sau gắn cứng vào khung nên đi theo đường cong trơn hơn. Vậy A là vết bánh sau, B là vết bánh trước.

(b) Khung xe nằm dọc theo vết bánh sau và chỉ về phía bánh trước. Vì thế tiếp tuyến vẽ về phía trước luôn gặp vết bánh trước cách điểm tiếp xúc đúng $w$. Về bên trái, tiếp tuyến tại P và tại Q gặp vết B ở cùng khoảng cách tính từ điểm của mình. Về bên phải, tiếp tuyến tại Q gặp vết B gần Q hơn nhiều so với tiếp tuyến tại P. Chỉ bên trái cho khoảng cách như nhau ở cả hai điểm, nên xe đã đi sang trái.

(c) Về bên trái, mỗi tiếp tuyến gặp vết B cách điểm của mình hơn hai ô lưới một chút. Vậy chiều dài cơ sở khoảng $2{,}2 \times \qty{0.5}{m} = \qty{1.1}{m}$.
:::

::: answer exr:bik-wet-bend
(a) $\qty{7.28}{m/s}$, tức là $\qty{26.2}{km/h}$. (b) $24{,}2°$. (c) Phanh dùng mất một phần ma sát theo dọc đường đi, nên phần còn lại cho khúc rẽ ít đi.
:::

::: solution exr:bik-wet-bend
(a) Theo @eq:bik-min-radius với $R_\mathrm{min} = \qty{12}{m}$, $v^2 = \mu_s\const{g}R = 0{,}45 \times \const{g} \times \qty{12}{m} = \qty{52.96}{m^2/s^2}$, nên $v = \qty{7.28}{m/s}$, và $\qty{7.28}{m/s} \times 3{,}6 = \qty{26.2}{km/h}$.

(b) Ở giới hạn, $\tan\phi = \mu_s = 0{,}45$ theo @eq:bik-lean-limit, nên $\phi = 24{,}2°$.

(c) Ma sát lên lốp, gộp cả phần dọc đường đi và phần ngang, nhiều nhất là $\mu_sF_\mathrm{N}$. Ở tốc độ giới hạn, toàn bộ ma sát đã dùng để giữ khúc rẽ, nên chỉ cần phanh thêm là lốp trượt. Phanh trước khúc cua, trên đoạn thẳng, thì người lái dùng được toàn bộ ma sát để phanh. Sau đó toàn bộ ma sát lại dành cho khúc rẽ.
:::

::: answer exr:bik-countersteer-speed
(a) $\qty{0.0049}{rad} = 0{,}28°$ ở $\qty{10}{km/h}$; $\qty{0.0440}{rad} = 2{,}52°$ ở $\qty{30}{km/h}$. (b) Đánh lái ngược mạnh hơn hoặc lâu hơn, hoặc nghiêng người để tạo góc nghiêng.
:::

::: solution exr:bik-countersteer-speed
(a) Với $\phi = 0$, @eq:bik-steer-lean cho $\ddot\phi = v^2\delta/(hw)$ không đổi. Sau thời gian $t$, góc nghiêng là $\tfrac12\ddot\phi\,t^2$. Ở $\qty{10}{km/h} = \qty{2.78}{m/s}$, $v^2 = \qty{7.72}{m^2/s^2}$ và $\ddot\phi = 7{,}72 \times 0{,}0349/(1{,}1 \times 1{,}0)\ \unit{rad/s^2} = \qty{0.245}{rad/s^2}$. Góc nghiêng là $\tfrac12 \times \qty{0.245}{rad/s^2} \times (\qty{0.20}{s})^2 = \qty{0.0049}{rad}$, tức là $0{,}28°$. Ở $\qty{30}{km/h} = \qty{8.33}{m/s}$, $v^2 = \qty{69.4}{m^2/s^2}$, $\ddot\phi = \qty{2.20}{rad/s^2}$, và góc nghiêng là $\qty{0.0440}{rad}$, tức là $2{,}52°$. Góc nghiêng tăng theo $v^2$, nên tốc độ gấp ba cho góc nghiêng gấp chín.

(b) Ở tốc độ thấp, cùng cú đánh lái ngược chỉ cho góc nghiêng nhỏ. Người lái phải đánh lái ngược mạnh hơn hoặc lâu hơn, hoặc nghiêng người trước, như khi buông tay lái. Ai đạp xe chậm như đi bộ cũng làm vậy mà không cần nghĩ.
:::

::: answer exr:bik-velodrome
(a) $\qty{14.86}{m/s}$, tức là $\qty{53.5}{km/h}$. (b) $26{,}7°$. (c) Lên dốc.
:::

::: solution exr:bik-velodrome
(a) Xe đạp đứng vuông góc với đường đua khi $\phi = \beta$. Theo @eq:bik-lean, $v^2 = \const{g}R\tan\beta = \const{g} \times \qty{25}{m} \times 0{,}9004 = \qty{220.7}{m^2/s^2}$, nên $v = \qty{14.86}{m/s}$, tức là $\qty{53.5}{km/h}$. Ở tốc độ này, lực của đường đua vuông góc với mặt đường. Không cần ma sát, như ở khúc cua nghiêng của @eq:banked-curve.

(b) $v = \qty{40}{km/h} = \qty{11.11}{m/s}$ và $v^2 = \qty{123.5}{m^2/s^2}$. Khi đó $\tan\phi = \qty{123.5}{m^2/s^2}/(\const{g} \times \qty{25}{m}) = 0{,}504$, và $\phi = 26{,}7°$. @eq:bik-lean vẫn đúng trên đường đua nghiêng. Nó chỉ dùng tổng lực của mặt đường, và lực này luôn hướng dọc theo xe tới khối tâm.

(c) Lực của đường đua hướng dọc theo xe, lệch $26{,}7°$ so với phương thẳng đứng. Pháp tuyến của mặt đường lệch $42°$ so với phương thẳng đứng, về cùng phía. Vậy lực lệch khỏi pháp tuyến về phía mép ngoài, tức mép cao của đường đua. Thành phần dọc mặt đường, chính là ma sát, hướng lên dốc. Chạy chậm hơn $\qty{53.5}{km/h}$ mà không có ma sát thì xe trượt xuống dốc.
:::

::: answer exr:bik-rider-lean
(a) Xem gợi ý. (b) $\phi_\mathrm{b} = 36{,}4°$. (c) Khoảng $12°$, theo chiều ngược lại.
:::

::: hint exr:bik-rider-lean
(a) Tìm khoảng cách ngang từ khối tâm chung tới đường tiếp xúc, và độ cao của khối tâm chung. Mỗi đại lượng là trung bình của hai vật, lấy trọng số theo khối lượng. (b) Nhân ra và dùng công thức $\sin(a - b)$ để được $m_\mathrm{b}h_\mathrm{b}\sin(\phi_\mathrm{b} - \phi) = m_\mathrm{r}h_\mathrm{r}\sin(\phi - \phi_\mathrm{r})$. Ở đây $m_\mathrm{r}h_\mathrm{r}/(m_\mathrm{b}h_\mathrm{b}) = 81{,}6/6{,}6 = 12{,}36$ và $\sin 1{,}5° = 0{,}02618$. (c) Khi hiệu góc nhỏ, $\sin x \approx x$.
:::

::: answer exr:bik-wide-tyre
(a) Xem gợi ý. (b) Hơn $0{,}40°$, tức là $17{,}9°$. (c) $52{,}2°$.
:::

::: hint exr:bik-wide-tyre
(a) Tâm tiết diện nằm cao hơn điểm tiếp xúc một đoạn $\rho$. Khối tâm cách tâm tiết diện $h - \rho$ dọc theo mặt phẳng bánh xe. Vậy khối tâm lệch sang bên so với điểm tiếp xúc $(h - \rho)\sin\phi_\mathrm{w}$ và cao hơn nó $\rho + (h - \rho)\cos\phi_\mathrm{w}$. Cho tỉ số bằng $\tan\phi$ rồi dùng công thức $\sin(a - b)$. (b) $\sin 17{,}5° = 0{,}3007$. (c) $\sin 45° = 0{,}7071$.
:::

::: answer exr:bik-trail-mtb
(a) $c_\mathrm{n} = \qty{106.5}{mm}$, $c = \qty{116.6}{mm}$. (b) Xe đạp địa hình, mômen lực lớn gần gấp đôi.
:::

::: solution exr:bik-trail-mtb
(a) $r\cos\theta = \qty{370}{mm} \times 0{,}4067 = \qty{150.5}{mm}$. Theo @eq:bik-normal-trail, $c_\mathrm{n} = \qty{150.5}{mm} - \qty{44}{mm} = \qty{106.5}{mm}$, và theo @eq:bik-trail, $c = \qty{106.5}{mm}/\sin 66° = \qty{106.5}{mm}/0{,}9135 = \qty{116.6}{mm}$.

(b) Theo @eq:bik-steer-torque, với cùng góc nghiêng và cùng tải, mômen lực tỉ lệ với $c_\mathrm{n}$. Tỉ số là $106{,}5/54{,}4 = 1{,}96$, nên xe địa hình tự lái vào chiều nghiêng với mômen gần gấp đôi. Góc cổ lái nhỏ và bánh to cho xe khoảng vết dài, nhờ đó xe giữ hướng tốt trên đường gồ ghề.
:::

::: answer exr:bik-trolley
(a) Điểm tiếp xúc nằm sau chốt, nên lực ngang lên nó xoay bánh cho tới khi bánh lăn phía sau chốt. (b) Chúng xoay nửa vòng để lại nằm phía sau chốt. (c) Chúng giữ hướng cho xe đẩy, như bánh sau xe đạp.
:::

::: solution exr:bik-trolley
(a) Trục bánh nằm sau chốt xoay, nên điểm tiếp xúc cũng nằm sau chốt. Nói cách khác, bánh xoay có khoảng vết dương. Khi bánh không hướng theo chuyển động, mặt đất đẩy điểm tiếp xúc sang bên. Lực này đặt sau chốt, nên nó xoay bánh cho tới khi bánh lăn theo chuyển động, phía sau chốt, như ở @sec:bik-steering-geometry.

(b) Khi xe lùi, điểm tiếp xúc nằm trước chốt theo hướng chuyển động, tức là khoảng vết âm. Giờ một lực ngang nhỏ đẩy bánh lệch xa thêm khỏi hướng chuyển động, chứ không kéo về. Bánh xoay nửa vòng, cho tới khi điểm tiếp xúc lại nằm sau chốt.

(c) Xe đẩy có cả bốn bánh xoay tự do thì không giữ được hướng, đẩy ngang là nó trượt sang bên. Bánh sau cố định, giống bánh sau xe đạp, chỉ lăn được trong mặt phẳng của bánh. Vì thế xe đẩy quay quanh một điểm nằm trên đường thẳng qua hai trục bánh sau.
:::

::: answer exr:bik-trail-rate
(a) Xem lời giải. (b) $\qty{-6.24}{mm}$ mỗi độ, $\qty{-1.046}{mm}$ mỗi milimét. (c) $6{,}24/1{,}046 = 5{,}97$, khoảng $\qty{6}{mm}$.
:::

::: solution exr:bik-trail-rate
(a) Viết @eq:bik-trail thành $c = r\cos\theta/\sin\theta - d/\sin\theta$. Khi đó
$$ \frac{\mathrm{d}c}{\mathrm{d}\theta} = -\frac{r}{\sin^2\theta} + \frac{d\cos\theta}{\sin^2\theta} = -\frac{r - d\cos\theta}{\sin^2\theta} , $$
còn độ lệch chỉ xuất hiện trong $-d/\sin\theta$, nên $\mathrm{d}c/\mathrm{d}d = -1/\sin\theta$.

(b) Ở $73°$, $r - d\cos\theta = \qty{340}{mm} - \qty{45}{mm} \times 0{,}2924 = \qty{326.8}{mm}$ và $\sin^2\theta = 0{,}9145$. Vậy $\mathrm{d}c/\mathrm{d}\theta = -\qty{326.8}{mm}/0{,}9145 = \qty{-357.4}{mm}$ mỗi radian. Một độ bằng $\pi/180 = 0{,}01745$ rad, nên khoảng vết đổi $\qty{-6.24}{mm}$ mỗi độ. Với độ lệch, $-1/0{,}9563 = -1{,}046$, tức mỗi milimét độ lệch bớt đi $\qty{1.046}{mm}$ khoảng vết.

(c) Một độ góc cổ lái làm khoảng vết đổi bằng $6{,}24/1{,}046 = 5{,}97$ milimét độ lệch, tức khoảng 6 milimét. Tăng góc cổ lái hay tăng độ lệch đều làm khoảng vết ngắn lại.
:::

::: answer exr:bik-bent-fork
(a) $c_\mathrm{n} = \qty{69.4}{mm}$, $c = \qty{72.6}{mm}$. (b) $\qty{1.90}{N m}$, lớn hơn $\qty{1.49}{N m}$ 28 phần trăm. (c) Tay lái kéo vào chiều nghiêng mạnh hơn.
:::

::: solution exr:bik-bent-fork
(a) Theo @eq:bik-normal-trail, $c_\mathrm{n} = \qty{99.4}{mm} - \qty{30}{mm} = \qty{69.4}{mm}$, và theo @eq:bik-trail, $c = \qty{69.4}{mm}/0{,}9563 = \qty{72.6}{mm}$.

(b) $\tau = \qty{314}{N} \times \qty{0.0694}{m} \times \sin 5° = \qty{1.90}{N m}$. So với phuộc thẳng, tỉ số là $1{,}90/1{,}49 = 1{,}28$, đúng bằng tỉ số hai khoảng vết pháp tuyến.

(c) Khi xe nghiêng, bánh trước xoay vào chiều nghiêng với mômen lớn hơn, nên tay lái nặng hơn. Muốn lái ngược chiều nghiêng, như khi đánh lái ngược, người lái phải đẩy tay lái mạnh hơn. Chỗ cong thật cũng làm góc cổ lái đổi chút ít, điều ta đã bỏ qua.
:::
