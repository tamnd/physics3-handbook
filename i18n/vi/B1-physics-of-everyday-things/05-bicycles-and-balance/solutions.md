---
title: Lời giải
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/solutions.md
source_hash: "8c316266"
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
1. $T_\mathrm{f} = \sqrt{\qty{0.60}{m}/\const{g}} = \qty{0.247}{s}$. Đứa trẻ đổ nhanh hơn: hằng số thời gian ngắn hơn $\qty{0.335}{s}$ của một người lớn.
2. Không có gì. Ở $v = 0$ số hạng lái $v^2\delta/w$ bằng không, nên quay tay lái không cho lực ngang nào. Người đi xe phải chuyển động, hoặc đặt một chân xuống đất.
3. Góc lái giữ một góc nghiêng tỉ lệ với $1/v^2$, nên góc lái gấp đôi cần tốc độ $\qty{5.0}{m/s}/\sqrt{2} = \qty{3.54}{m/s}$.
:::

::: answer chk:bik-turning
1. $v = \qty{10}{m/s}$, nên $\tan\phi = (\qty{10}{m/s})^2/(\const{g} \times \qty{40}{m}) = 0{,}255$, và $\phi = 14{,}3°$.
2. $F_\mathrm{f} = mv^2/R$, nên lực ma sát phải tăng 4 lần. Điều này chỉ có thể khi $\tan\phi \le \mu_s$. Trong lần rẽ của câu 1, tốc độ gấp đôi cần $\tan\phi = 4 \times 0{,}255 = 1{,}02$, lớn hơn $0{,}8$ của một mặt đường khô, nên lốp bị trượt.
3. Trước hết người đi xe đánh lái một chút sang trái. Các điểm tiếp xúc chạy sang trái, ra khỏi vị trí dưới khối tâm, và xe đạp bắt đầu nghiêng sang phải. Sau đó người đi xe đánh lái sang phải và giữ góc nghiêng của lần rẽ.
:::

::: answer chk:bik-steering-geometry
1. $r\cos\theta = \qty{340}{mm} \times 0{,}3420 = \qty{116.3}{mm}$, nên $c_\mathrm{n} = \qty{116.3}{mm} - \qty{50}{mm} = \qty{66.3}{mm}$ và $c = \qty{66.3}{mm}/0{,}9397 = \qty{70.6}{mm}$.
2. Khoảng vết bằng không khi $d = r\cos\theta = \qty{340}{mm} \times 0{,}2924 = \qty{99.4}{mm}$.
3. Lực thẳng đứng của mặt đất lên bánh trước đang nghiêng có một thành phần vuông góc với bánh xe, hướng ra phía ngoài chiều nghiêng. Lực này tác dụng tại điểm tiếp xúc, ở sau trục lái một khoảng bằng khoảng vết pháp tuyến, nên nó quay phía trước của bánh xe sang trái, vào chiều nghiêng.
:::

## Bài tập

::: answer exr:bik-tall-bike
(a) $\qty{0.428}{s}$. (b) $\qty{1.46}{s}$, so với $\qty{1.14}{s}$ khi $h = \qty{1.1}{m}$. (c) Hằng số thời gian tăng theo $\sqrt{h}$, nên một cây chổi dài đổ chậm và bàn tay có thời gian để di chuyển tới dưới nó.
:::

::: solution exr:bik-tall-bike
(a) Theo @eq:bik-fall, $T_\mathrm{f} = \sqrt{\qty{1.8}{m}/\const{g}} = \qty{0.428}{s}$.

(b) Theo @eq:bik-fall-time với tỉ số $30°/2° = 15$, $t_1 = \qty{0.428}{s} \times \operatorname{arcosh} 15 = \qty{0.428}{s} \times 3{,}400 = \qty{1.46}{s}$. Với $h = \qty{1.1}{m}$, $t_1 = \qty{0.335}{s} \times 3{,}400 = \qty{1.14}{s}$. Xe đạp cao cho người đi xe thêm khoảng $\qty{0.3}{s}$.

(c) Cây chổi và cây bút chì cũng là các con lắc ngược, với bàn tay là điểm tiếp xúc. Với một cây bút chì có $h = \qty{7}{cm}$, hằng số thời gian $\sqrt{h/\const{g}}$ là $\qty{0.084}{s}$, quá ngắn để bàn tay theo kịp. Một cây chổi có $h$ gần $\qty{1}{m}$ cho khoảng $\qty{0.3}{s}$, bằng của một chiếc xe đạp.
:::

::: answer exr:bik-spread-mass
(a) Xem lời giải. (b) $T_\mathrm{f} = \qty{0.351}{s}$, cú đổ mất $\qty{0.870}{s}$, nhiều hơn $\qty{0.830}{s}$ khoảng 5 phần trăm.
:::

::: solution exr:bik-spread-mass
(a) Theo @eq:radius-of-gyration, mômen quán tính đối với trục qua khối tâm là $mk^2$. Đường tiếp xúc song song với trục đó ở khoảng cách $h$, nên theo @eq:parallel-axis mômen quán tính đối với đường tiếp xúc là $I = mk^2 + mh^2$. Mômen lực của trọng lực vẫn là $m\const{g}h\sin\phi$, nên với một góc nghiêng nhỏ
$$ m(h^2 + k^2)\,\ddot\phi = m\const{g}h\phi , \qquad T_\mathrm{f} = \sqrt{\frac{h^2 + k^2}{\const{g}h}} . $$

(b) $h^2 + k^2 = \qty{1.21}{m^2} + \qty{0.1225}{m^2} = \qty{1.3325}{m^2}$, nên $T_\mathrm{f} = \sqrt{\qty{1.3325}{m^2}/(\const{g} \times \qty{1.1}{m})} = \qty{0.351}{s}$. Thời gian từ $5°$ tới $30°$ là $\qty{0.351}{s} \times \operatorname{arcosh} 6 = \qty{0.351}{s} \times 2{,}478 = \qty{0.870}{s}$. Tỉ số so với khối lượng điểm là $0{,}351/0{,}335 = 1{,}05$, nên cú đổ chậm hơn khoảng 5 phần trăm. Mô hình khối lượng điểm đủ tốt cho ô Dự đoán.
:::

::: answer exr:bik-steer-gain
(a) Xem gợi ý. (b) $K = 0{,}392$. (c) $\qty{2.10}{s}$. (d) Dao động giữ nguyên biên độ mãi mãi; một người đi xe thật còn đánh lái theo tốc độ thay đổi của góc nghiêng.
:::

::: hint exr:bik-steer-gain
(a) Với $\delta = K\phi$, @eq:bik-steer-lean trở thành $h\ddot\phi = -(v^2K/w - \const{g})\phi$. Hãy so sánh nó với phương trình của một vật nặng gắn vào lò xo. (b) $K = \const{g}w/v^2$. (c) Với $K = 2\const{g}w/v^2$, biểu thức trong ngoặc là $\const{g}$, nên tần số góc là $\sqrt{\const{g}/h} = 1/T_\mathrm{f}$ và thời gian của một dao động là $2\pi T_\mathrm{f}$. (d) Phương trình không có số hạng nào chứa $\dot\phi$, như một lò xo không có ma sát. Hãy nghĩ tới quy tắc $\delta = K\phi + K'\dot\phi$.
:::

::: answer exr:bik-tracks-dir
(a) Vết B. (b) Sang trái. (c) Khoảng $\qty{1.1}{m}$.
:::

::: solution exr:bik-tracks-dir
(a) Vết B lệch ra xa hơn về mỗi phía so với vết A và cắt vết A. Bánh sau cố định trong khung và đi theo một đường cong trơn hơn, nên A là vết bánh sau và B là vết bánh trước.

(b) Khung xe hướng dọc theo vết bánh sau, về phía bánh trước, nên tiếp tuyến vẽ về phía trước gặp vết bánh trước ở cùng khoảng cách $w$ tính từ mỗi điểm. Về bên trái, các tiếp tuyến tại P và Q đều gặp vết B ở cùng khoảng cách tính từ điểm của chúng. Về bên phải, tiếp tuyến tại Q gặp vết B gần Q hơn nhiều so với tiếp tuyến tại P gặp vết B tính từ P. Vậy chỉ bên trái cho cùng một khoảng cách tại cả hai điểm, và xe đạp đã đi sang trái.

(c) Về bên trái, mỗi tiếp tuyến gặp vết B ở cách điểm của nó khoảng hai ô lưới và hơn một chút, nên chiều dài cơ sở khoảng $2{,}2 \times \qty{0.5}{m} = \qty{1.1}{m}$.
:::

::: answer exr:bik-wet-bend
(a) $\qty{7.28}{m/s}$, tức là $\qty{26.2}{km/h}$. (b) $24{,}2°$. (c) Phanh dùng một phần của lực ma sát dọc theo đường đi, và phần còn lại cho lần rẽ ít hơn.
:::

::: solution exr:bik-wet-bend
(a) Theo @eq:bik-min-radius với $R_\mathrm{min} = \qty{12}{m}$, $v^2 = \mu_s\const{g}R = 0{,}45 \times \const{g} \times \qty{12}{m} = \qty{52.96}{m^2/s^2}$, nên $v = \qty{7.28}{m/s}$, và $\qty{7.28}{m/s} \times 3{,}6 = \qty{26.2}{km/h}$.

(b) Ở giới hạn, $\tan\phi = \mu_s = 0{,}45$ theo @eq:bik-lean-limit, nên $\phi = 24{,}2°$.

(c) Lực ma sát lên một lốp có thể nhiều nhất là $\mu_sF_\mathrm{N}$ tổng cộng, dọc theo đường đi và ngang qua nó gộp lại. Ở tốc độ giới hạn, toàn bộ lực ma sát giữ lần rẽ, nên bất kì lực phanh nào cũng làm lốp trượt. Một người đi xe phanh trước khúc cua, trên một đường thẳng, có toàn bộ lực ma sát cho phanh, và sau đó toàn bộ lực ma sát cho lần rẽ.
:::

::: answer exr:bik-countersteer-speed
(a) $\qty{0.0049}{rad} = 0{,}28°$ ở $\qty{10}{km/h}$; $\qty{0.0440}{rad} = 2{,}52°$ ở $\qty{30}{km/h}$. (b) Đánh lái ngược nhiều hơn hoặc lâu hơn, hoặc bắt đầu góc nghiêng bằng cơ thể.
:::

::: solution exr:bik-countersteer-speed
(a) Với $\phi = 0$, @eq:bik-steer-lean cho $\ddot\phi = v^2\delta/(hw)$ không đổi, nên sau thời gian $t$ góc nghiêng là $\tfrac12\ddot\phi\,t^2$. Ở $\qty{10}{km/h} = \qty{2.78}{m/s}$, $v^2 = \qty{7.72}{m^2/s^2}$ và $\ddot\phi = 7{,}72 \times 0{,}0349/(1{,}1 \times 1{,}0)\ \unit{rad/s^2} = \qty{0.245}{rad/s^2}$. Góc nghiêng là $\tfrac12 \times \qty{0.245}{rad/s^2} \times (\qty{0.20}{s})^2 = \qty{0.0049}{rad}$, tức là $0{,}28°$. Ở $\qty{30}{km/h} = \qty{8.33}{m/s}$, $v^2 = \qty{69.4}{m^2/s^2}$, $\ddot\phi = \qty{2.20}{rad/s^2}$, và góc nghiêng là $\qty{0.0440}{rad}$, tức là $2{,}52°$. Góc nghiêng tăng theo $v^2$: tốc độ gấp ba cho góc nghiêng gấp chín.

(b) Ở tốc độ thấp, cùng một lần đánh lái ngược cho một góc nghiêng nhỏ. Người đi xe đánh lái ngược nhiều hơn, hoặc lâu hơn, hoặc nghiêng cơ thể trước, như khi không cầm tay lái. Những người đi xe chậm như đi bộ làm việc này mà không cần nghĩ.
:::

::: answer exr:bik-velodrome
(a) $\qty{14.86}{m/s}$, tức là $\qty{53.5}{km/h}$. (b) $26{,}7°$. (c) Lên dốc.
:::

::: solution exr:bik-velodrome
(a) Xe đạp đứng vuông góc với đường đua khi $\phi = \beta$. Theo @eq:bik-lean, $v^2 = \const{g}R\tan\beta = \const{g} \times \qty{25}{m} \times 0{,}9004 = \qty{220.7}{m^2/s^2}$, nên $v = \qty{14.86}{m/s}$, tức là $\qty{53.5}{km/h}$. Ở tốc độ này, lực của đường đua vuông góc với mặt của nó, và không cần lực ma sát, như trên khúc cua có mặt đường nghiêng của @eq:banked-curve.

(b) $v = \qty{40}{km/h} = \qty{11.11}{m/s}$ và $v^2 = \qty{123.5}{m^2/s^2}$. Khi đó $\tan\phi = \qty{123.5}{m^2/s^2}/(\const{g} \times \qty{25}{m}) = 0{,}504$, và $\phi = 26{,}7°$. @eq:bik-lean cũng đúng trên đường đua có mặt đường nghiêng, vì nó chỉ dùng tổng lực của mặt đất, lực này phải hướng dọc theo xe đạp tới khối tâm.

(c) Lực của đường đua hướng dọc theo xe đạp, lệch $26{,}7°$ so với phương thẳng đứng. Đường vuông góc với đường đua lệch $42°$ so với phương thẳng đứng, về cùng một phía. Lực bị quay từ đường đó về phía mép ngoài và mép trên của đường đua, nên thành phần của nó dọc theo mặt đường, tức là lực ma sát, hướng lên dốc. Chậm hơn $\qty{53.5}{km/h}$, xe đạp sẽ trượt xuống mặt nghiêng nếu không có ma sát.
:::

::: answer exr:bik-rider-lean
(a) Xem gợi ý. (b) $\phi_\mathrm{b} = 36{,}4°$. (c) Khoảng $12°$, theo chiều ngược lại.
:::

::: hint exr:bik-rider-lean
(a) Hãy viết khoảng cách ngang của khối tâm chung tới đường tiếp xúc, và độ cao của nó, dưới dạng trung bình của hai vật có trọng số là khối lượng của chúng. (b) Nhân ra và dùng công thức của $\sin(a - b)$ để được $m_\mathrm{b}h_\mathrm{b}\sin(\phi_\mathrm{b} - \phi) = m_\mathrm{r}h_\mathrm{r}\sin(\phi - \phi_\mathrm{r})$. Ở đây $m_\mathrm{r}h_\mathrm{r}/(m_\mathrm{b}h_\mathrm{b}) = 81{,}6/6{,}6 = 12{,}36$ và $\sin 1{,}5° = 0{,}02618$. (c) Với các hiệu nhỏ, $\sin x \approx x$.
:::

::: answer exr:bik-wide-tyre
(a) Xem gợi ý. (b) Nhiều hơn $0{,}40°$, tức là $17{,}9°$. (c) $52{,}2°$.
:::

::: hint exr:bik-wide-tyre
(a) Tâm của tiết diện ngang ở độ cao $\rho$ phía trên điểm tiếp xúc. Khối tâm ở khoảng cách $h - \rho$ tính từ tâm đó dọc theo mặt phẳng của bánh xe, nên nó ở về một bên của điểm tiếp xúc một khoảng $(h - \rho)\sin\phi_\mathrm{w}$ và ở phía trên điểm tiếp xúc một khoảng $\rho + (h - \rho)\cos\phi_\mathrm{w}$. Hãy đặt tỉ số bằng $\tan\phi$ và dùng công thức của $\sin(a - b)$. (b) $\sin 17{,}5° = 0{,}3007$. (c) $\sin 45° = 0{,}7071$.
:::

::: answer exr:bik-trail-mtb
(a) $c_\mathrm{n} = \qty{106.5}{mm}$, $c = \qty{116.6}{mm}$. (b) Xe đạp địa hình, với mômen lực khoảng gấp đôi.
:::

::: solution exr:bik-trail-mtb
(a) $r\cos\theta = \qty{370}{mm} \times 0{,}4067 = \qty{150.5}{mm}$. Theo @eq:bik-normal-trail, $c_\mathrm{n} = \qty{150.5}{mm} - \qty{44}{mm} = \qty{106.5}{mm}$, và theo @eq:bik-trail, $c = \qty{106.5}{mm}/\sin 66° = \qty{106.5}{mm}/0{,}9135 = \qty{116.6}{mm}$.

(b) Theo @eq:bik-steer-torque, mômen lực ở một góc nghiêng và một tải trọng cho trước tỉ lệ với $c_\mathrm{n}$. Tỉ số là $106{,}5/54{,}4 = 1{,}96$, nên xe đạp địa hình tự lái vào chiều nghiêng với mômen lực khoảng gấp đôi. Góc cổ lái nhỏ và bánh xe lớn cho nó một khoảng vết dài, làm nó giữ được hướng đi trên nền đất gồ ghề.
:::

::: answer exr:bik-trolley
(a) Điểm tiếp xúc ở sau chốt xoay, nên một lực ngang lên nó quay bánh xe cho tới khi bánh xe lăn ở phía sau chốt xoay. (b) Chúng quay ngược lại nửa vòng, để lại ở phía sau. (c) Chúng xác định hướng của xe đẩy, như bánh sau của một chiếc xe đạp.
:::

::: solution exr:bik-trolley
(a) Trục bánh ở sau chốt xoay, nên điểm tiếp xúc cũng ở sau chốt xoay: bánh xe xoay có khoảng vết dương. Khi bánh xe không hướng dọc theo chuyển động, mặt đất đẩy điểm tiếp xúc sang một bên. Lực này tác dụng ở sau chốt xoay, nên nó quay bánh xe cho tới khi bánh xe lăn dọc theo chuyển động, ở sau chốt xoay, như trong @sec:bik-steering-geometry.

(b) Khi xe đẩy chuyển động lùi, điểm tiếp xúc ở trước chốt xoay theo hướng chuyển động: khoảng vết âm. Bây giờ một lực ngang nhỏ quay bánh xe ra xa hơn khỏi hướng chuyển động, không quay nó trở lại. Bánh xe quay ngược lại nửa vòng, cho tới khi điểm tiếp xúc của nó lại ở sau chốt xoay.

(c) Một xe đẩy có bốn bánh xe xoay tự do không có hướng: một cú đẩy ngang làm nó di chuyển sang một bên. Các bánh sau cố định, như bánh sau của một chiếc xe đạp, chỉ có thể lăn dọc theo mặt phẳng của chúng, nên xe đẩy quay quanh một điểm trên đường thẳng chứa các trục bánh của chúng.
:::

::: answer exr:bik-trail-rate
(a) Xem lời giải. (b) $\qty{-6.24}{mm}$ cho mỗi độ, $\qty{-1.046}{mm}$ cho mỗi milimét. (c) $6{,}24/1{,}046 = 5{,}97$, khoảng $\qty{6}{mm}$.
:::

::: solution exr:bik-trail-rate
(a) Hãy viết @eq:bik-trail thành $c = r\cos\theta/\sin\theta - d/\sin\theta$. Khi đó
$$ \frac{\mathrm{d}c}{\mathrm{d}\theta} = -\frac{r}{\sin^2\theta} + \frac{d\cos\theta}{\sin^2\theta} = -\frac{r - d\cos\theta}{\sin^2\theta} , $$
và độ lệch chỉ có mặt trong $-d/\sin\theta$, nên $\mathrm{d}c/\mathrm{d}d = -1/\sin\theta$.

(b) Ở $73°$, $r - d\cos\theta = \qty{340}{mm} - \qty{45}{mm} \times 0{,}2924 = \qty{326.8}{mm}$ và $\sin^2\theta = 0{,}9145$. Vậy $\mathrm{d}c/\mathrm{d}\theta = -\qty{326.8}{mm}/0{,}9145 = \qty{-357.4}{mm}$ cho mỗi radian, và một độ là $\pi/180 = 0{,}01745$ rad, nên khoảng vết thay đổi $\qty{-6.24}{mm}$ cho mỗi độ. Với độ lệch, $-1/0{,}9563 = -1{,}046$: mỗi milimét độ lệch lấy đi $\qty{1.046}{mm}$ của khoảng vết.

(c) Một độ của góc cổ lái thay đổi khoảng vết bằng $6{,}24/1{,}046 = 5{,}97$ milimét độ lệch, khoảng 6 milimét. Góc cổ lái lớn hơn và độ lệch lớn hơn đều làm khoảng vết nhỏ hơn.
:::

::: answer exr:bik-bent-fork
(a) $c_\mathrm{n} = \qty{69.4}{mm}$, $c = \qty{72.6}{mm}$. (b) $\qty{1.90}{N m}$, nhiều hơn $\qty{1.49}{N m}$ 28 phần trăm. (c) Ghi đông kéo vào chiều nghiêng mạnh hơn.
:::

::: solution exr:bik-bent-fork
(a) Theo @eq:bik-normal-trail, $c_\mathrm{n} = \qty{99.4}{mm} - \qty{30}{mm} = \qty{69.4}{mm}$, và theo @eq:bik-trail, $c = \qty{69.4}{mm}/0{,}9563 = \qty{72.6}{mm}$.

(b) $\tau = \qty{314}{N} \times \qty{0.0694}{m} \times \sin 5° = \qty{1.90}{N m}$. Tỉ số so với phuộc thẳng là $1{,}90/1{,}49 = 1{,}28$, bằng tỉ số của các khoảng vết pháp tuyến.

(c) Khi xe đạp nghiêng, bánh trước quay vào chiều nghiêng với mômen lực lớn hơn, nên tay lái có cảm giác nặng hơn. Để đánh lái ngược với chiều nghiêng, như khi đánh lái ngược, người đi xe phải đẩy tay lái mạnh hơn. Chỗ cong thật cũng làm góc cổ lái thay đổi một chút, điều mà chúng ta đã bỏ qua.
:::
