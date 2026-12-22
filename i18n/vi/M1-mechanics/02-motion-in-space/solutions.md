---
title: Lời giải
source: content/M1-mechanics/02-motion-in-space/solutions.md
source_hash: "2491ff48"
translator: agent:m1ch02
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ready-motion-in-space
1. $x = \qty{5.0}{m} \times \cos 37^\circ = \qty{4.0}{m}$ và $y = \qty{5.0}{m} \times \sin 37^\circ = \qty{3.0}{m}$.
2. $\overrightarrow{AB} = (4 - 1;\ 6 - 2;\ 2 - 2)\ \mathrm{m} = (3;\ 4;\ 0)\ \mathrm{m}$, có độ dài $\sqrt{9 + 16}\ \mathrm{m} = \qty{5}{m}$.
3. Theo quy tắc đạo hàm của hàm hợp, $\dfrac{\mathrm{d}}{\mathrm{d}t}\cos(\omega t) = -\omega\sin(\omega t)$.
4. $v = \omega r = \qty{2.0}{rad/s} \times \qty{0.30}{m} = \qty{0.60}{m/s}$.
:::

::: answer chk:vectors-for-motion
1. $\Delta\mathbf{r} = (3{,}0;\ 4{,}0;\ 0)\ \mathrm{m}$ và $\lvert\Delta\mathbf{r}\rvert = \qty{5.0}{m}$.
2. Độ dịch chuyển bằng không, vì cô kết thúc ở điểm xuất phát. Quãng đường đi được là $\qty{400}{m}$.
3. Với $\varphi = 90^\circ$, @eq:rotate-components cho $x' = y = \qty{3.0}{m}$ và $y' = -x = \qty{-4.0}{m}$. Mũi tên vẫn như cũ; chỉ các thành phần của nó thay đổi.
:::

::: answer chk:velocity-and-acceleration-vectors
1. $\mathbf{v} = 3{,}0\,\hat{\mathbf{x}} + (12 - 9{,}8\,t)\,\hat{\mathbf{y}}$, nên lúc $\qty{1.0}{s}$, $\mathbf{v} = (3{,}0;\ 2{,}2)\ \mathrm{m/s}$. $\mathbf{a} = -9{,}8\,\hat{\mathbf{y}}\ \mathrm{m/s^2}$ tại mọi thời điểm.
2. Tốc độ không đổi, nên $a_\parallel = 0$. $a_\perp = v^2/\rho = (\qty{8.0}{m/s})^2/(\qty{20}{m}) = \qty{3.2}{m/s^2}$, hướng về phía trong của đường cong.
3. Đường ray thẳng, nên $\rho = \infty$ và $a_\perp = 0$. Đoàn tàu chậm dần, nên $a_\parallel < 0$.
:::

::: answer chk:projectiles
1. $t_\text{f} = 2 \times \qty{20}{m/s} \times \sin 30^\circ/\const{g} = \qty{2.04}{s}$ và $R = (\qty{20}{m/s})^2 \sin 60^\circ/\const{g} = \qty{35.3}{m}$. Ném theo góc 60° cho cùng tầm xa.
2. Chúng chạm sàn cùng lúc. Chuyển động theo phương thẳng đứng của mỗi quả là $y = -\tfrac12 gt^2$, và tốc độ ngang không có mặt trong đó.
3. Ở đỉnh $v_y = 0$, nên $\mathbf{v} = (10 \cos 60^\circ;\ 0)\ \mathrm{m/s} = (5{,}0;\ 0)\ \mathrm{m/s}$, nằm ngang. Gia tốc là $\mathbf{g}$, $\const{g}$ hướng xuống, như tại mọi điểm của đường đi. Không đại lượng nào bằng không.
:::

::: answer chk:projectiles-in-air
1. Tỉ số là $(v/v_t)^2$: 0,01 ở $\qty{4}{m/s}$ và 1 ở $\qty{40}{m/s}$. Ở $\qty{40}{m/s}$, không khí triệt tiêu trọng lực với một quả bóng đang rơi.
2. Vật không thể vượt qua $x = v_{0x}v_t/g = \qty{10}{m/s} \times \cos 60^\circ \times \qty{5}{m/s}/\const{g} = \qty{2.55}{m}$.
3. Trên đường đi lên, không khí và trọng lực đều làm quả bóng chậm lại, nên độ lớn gia tốc của nó lớn hơn $g$. Trên đường đi xuống, không khí chống lại trọng lực, nên độ lớn này nhỏ hơn $g$. Đoạn rơi đi hết cùng độ cao với một gia tốc nhỏ hơn, nên nó mất nhiều thời gian hơn.
:::

::: answer chk:circular-motion
1. $\omega = 2\pi \times \qty{3.0}{Hz} = \qty{18.8}{rad/s}$ và $T = 1/\qty{3.0}{Hz} = \qty{0.33}{s}$.
2. Hai điểm có cùng $\omega$. Điểm ở $\qty{10}{cm}$ có tốc độ gấp đôi, $v = \omega r$, và gia tốc gấp đôi, $a = \omega^2 r$.
3. $\hat{\mathbf{r}}$ hướng ra xa tâm, còn $\hat{\boldsymbol{\theta}}$ và $\mathbf{v}$ hướng theo chuyển động. Ô tô chậm dần, nên $\mathbf{a}$ hướng vào trong và về phía sau, giữa $-\hat{\mathbf{r}}$ và $-\hat{\boldsymbol{\theta}}$.
:::

::: answer chk:relative-motion
1. $\mathbf{v}_\mathrm{BA} = \mathbf{v}_\mathrm{B} - \mathbf{v}_\mathrm{A}$: $\qty{35}{m/s}$ về phía tây. A chuyển động so với B với tốc độ $\qty{35}{m/s}$ về phía đông.
2. $\mathbf{v}' = \mathbf{v} - \mathbf{v}_0 = (2{,}0;\ 4{,}0)\ \mathrm{m/s}$. Gia tốc như cũ, $(0;\ -9{,}8)\ \mathrm{m/s^2}$, theo @prop:same-acceleration.
3. Nó rơi trở lại tay bạn: trong hệ quy chiếu của tàu, nó chuyển động thẳng lên rồi thẳng xuống. Trong hệ quy chiếu của mặt đất, nó chuyển động trên một parabol, tiến về phía trước cùng tàu, và bạn cũng tiến về phía trước cùng nó.
:::

## Bài tập

::: answer exr:hiker-displacement
$\Delta\mathbf{r} = (2{,}50;\ 2{,}60;\ 0{,}50)\ \mathrm{km}$, có độ lớn $\qty{3.64}{km}$. Cô đi $\qty{7.04}{km}$, gấp 1,9 lần.
:::

::: solution exr:hiker-displacement
Chặng thứ nhất là $(4{,}0;\ 0;\ 0)\ \mathrm{km}$. Chặng thứ hai hướng tây lệch bắc 60°, nên phần nằm ngang của nó là $\qty{3.0}{km} \times (-\cos 60^\circ;\ \sin 60^\circ) = (-1{,}50;\ 2{,}598)\ \mathrm{km}$, và nó lên cao $\qty{0.50}{km}$. Tổng là $\Delta\mathbf{r} = (2{,}50;\ 2{,}598;\ 0{,}50)\ \mathrm{km}$, và $\lvert\Delta\mathbf{r}\rvert = \sqrt{6{,}25 + 6{,}75 + 0{,}25}\ \mathrm{km} = \qty{3.64}{km}$. Chặng thứ hai là đường thẳng, nên độ dài của nó là $\sqrt{3{,}0^2 + 0{,}50^2}\ \mathrm{km} = \qty{3.04}{km}$, và quãng đường đi được là $\qty{4.0}{km} + \qty{3.04}{km} = \qty{7.04}{km}$. Quãng đường lớn hơn độ lớn của độ dịch chuyển, đúng như phải thế: đường thẳng là đường ngắn nhất.
:::

::: answer exr:range-30-60
Ở 30°: $t_\text{f} = \qty{2.04}{s}$, $R = \qty{35.3}{m}$, $y_\text{max} = \qty{5.10}{m}$. Ở 60°: $t_\text{f} = \qty{3.53}{s}$, $R = \qty{35.3}{m}$, $y_\text{max} = \qty{15.3}{m}$. Chỉ có tầm xa là như nhau.
:::

::: solution exr:range-30-60
Theo @eq:projectile-range với $v_0^2/g = (\qty{20}{m/s})^2/\const{g} = \qty{40.77}{m}$: $R = \qty{40.77}{m} \times \sin 60^\circ = \qty{35.3}{m}$ với cả hai góc, vì $\sin 60^\circ = \sin 120^\circ$. Thời gian bay là $2v_0\sin\theta/g$: $\qty{4.077}{s} \times 0{,}5 = \qty{2.04}{s}$ và $\qty{4.077}{s} \times 0{,}866 = \qty{3.53}{s}$. Độ cao là $v_0^2\sin^2\theta/(2g)$: $\qty{20.39}{m} \times 0{,}25 = \qty{5.10}{m}$ và $\qty{20.39}{m} \times 0{,}75 = \qty{15.3}{m}$. Cú ném dốc ở trong không khí lâu gấp $\sqrt3$ lần và lên cao gấp 3 lần.
:::

::: answer exr:velocity-from-position
$\mathbf{v} = (3{,}0\,t;\ 4{,}0;\ -0{,}60\,t^2)\ \mathrm{m/s}$ và $\mathbf{a} = (3{,}0;\ 0;\ -1{,}2\,t)\ \mathrm{m/s^2}$. Lúc $\qty{2.0}{s}$, tốc độ là $\qty{7.60}{m/s}$ và $a = \qty{3.84}{m/s^2}$. Drone đang nhanh dần.
:::

::: solution exr:velocity-from-position
Theo @prop:vector-derivative, lấy đạo hàm từng thành phần: $\mathbf{v} = 3{,}0\,t\,\hat{\mathbf{x}} + 4{,}0\,\hat{\mathbf{y}} - 0{,}60\,t^2\,\hat{\mathbf{z}}$ và $\mathbf{a} = 3{,}0\,\hat{\mathbf{x}} - 1{,}2\,t\,\hat{\mathbf{z}}$. Tại $t = \qty{2.0}{s}$, $\mathbf{v} = (6{,}0;\ 4{,}0;\ -2{,}4)\ \mathrm{m/s}$ với $v = \sqrt{36 + 16 + 5{,}76}\ \mathrm{m/s} = \qty{7.60}{m/s}$, và $\mathbf{a} = (3{,}0;\ 0;\ -2{,}4)\ \mathrm{m/s^2}$ với $a = \sqrt{9 + 5{,}76}\ \mathrm{m/s^2} = \qty{3.84}{m/s^2}$. Khi đó $\mathbf{a} \cdot \mathbf{v} = (18 + 5{,}76)\ \mathrm{m^2/s^3} = \qty{23.8}{m^2/s^3} > 0$. Vì $v^2 = \mathbf{v} \cdot \mathbf{v}$, quy tắc đạo hàm của tích cho $2v\,\mathrm{d}v/\mathrm{d}t = 2\,\mathbf{a} \cdot \mathbf{v}$. Vậy tốc độ tăng, với tốc độ biến thiên $a_\parallel = \mathbf{a} \cdot \mathbf{v}/v = \qty{23.76}{m^2/s^3}/\qty{7.60}{m/s} = \qty{3.13}{m/s^2}$.
:::

::: answer exr:air-one-percent
Dưới $\qty{2.0}{m/s}$ với 1 phần trăm, và dưới $\qty{6.3}{m/s}$ với 10 phần trăm.
:::

::: solution exr:air-one-percent
Tỉ số giữa phần do không khí và $g$ là $(v/v_t)^2$. Nó nhỏ hơn 0,01 khi $v < 0{,}1\,v_t = \qty{2.0}{m/s}$, và nhỏ hơn 0,1 khi $v < \sqrt{0{,}1}\,v_t = \qty{6.3}{m/s}$.
:::

::: answer exr:washing-machine
$\omega = \qty{147}{rad/s}$, $T = \qty{42.9}{ms}$, $v = \qty{36.7}{m/s}$ và $a = \qty{5.37e3}{m/s^2}$, khoảng 548 lần $g$.
:::

::: solution exr:washing-machine
Tần số là $f = 1400/\qty{60}{s} = \qty{23.33}{Hz}$. Khi đó $\omega = 2\pi f = \qty{146.6}{rad/s}$ và $T = 1/f = \qty{0.0429}{s}$. Ở thành lồng, $v = \omega r = \qty{146.6}{rad/s} \times \qty{0.25}{m} = \qty{36.7}{m/s}$ và $a = \omega^2 r = (\qty{146.6}{rad/s})^2 \times \qty{0.25}{m} = \qty{5374}{m/s^2}$. Giá trị này bằng 548 lần $g$.
:::

::: answer exr:plane-crosswind
Hướng mũi lệch $8{,}7^\circ$ về phía tây so với hướng bắc. Tốc độ so với mặt đất là $\qty{58.6}{m/s}$, và chuyến bay mất $\qty{5.12e3}{s}$, khoảng 85 phút.
:::

::: solution exr:plane-crosswind
Lấy $\hat{\mathbf{x}}$ hướng đông và $\hat{\mathbf{y}}$ hướng bắc. Gió thổi về phía đông nam, nên vận tốc của gió là $\qty{15}{m/s} \times (\cos 45^\circ;\ -\sin 45^\circ) = (10{,}61;\ -10{,}61)\ \mathrm{m/s}$. Máy bay hướng mũi lệch một góc $\phi$ về phía tây so với hướng bắc, nên vận tốc của nó so với không khí là $\qty{70}{m/s} \times (-\sin\phi;\ \cos\phi)$. Vận tốc của nó so với mặt đất cộng thêm gió, theo @eq:relative-velocity. Để bay thẳng về phía bắc, phần hướng đông bằng không: $\sin\phi = 10{,}61/70 = 0{,}152$, nên $\phi = 8{,}7^\circ$. Tốc độ so với mặt đất là phần hướng bắc, $\qty{70}{m/s} \times \cos 8{,}7^\circ - \qty{10.61}{m/s} = \qty{69.19}{m/s} - \qty{10.61}{m/s} = \qty{58.6}{m/s}$, và chuyến bay mất $\qty{300}{km}/\qty{58.6}{m/s} = \qty{5.12e3}{s}$, tức 85,3 phút. Gió làm mất 16 phần trăm tốc độ. Việc quay mũi máy bay chỉ làm mất khoảng 1 phần trăm; phần còn lại là do thành phần của gió thổi ngược chiều máy bay, điều mà dòng nước của @ex:boat-river không có.
:::

::: answer exr:clear-the-wall
Mọi góc từ 31,7° đến 69,6°.
:::

::: solution exr:clear-the-wall
Quả bóng sượt qua đỉnh tường khi đường đi đi qua điểm $(20;\ 4{,}0)\ \mathrm{m}$. Với $gx^2/(2v_0^2) = \const{g} \times (\qty{20}{m})^2/(2 \times (\qty{18}{m/s})^2) = \qty{6.056}{m}$, @eq:aim-quadratic là $6{,}056\tan^2\theta - 20\tan\theta + 10{,}056 = 0$. Các nghiệm của nó là $\tan\theta = (20 \pm \sqrt{400 - 243{,}6})/12{,}11 = (20 \pm 12{,}51)/12{,}11$, tức là 2,684 và 0,6187, hay 69,6° và 31,7°. Giữa hai nghiệm, vế trái của phương trình bậc hai âm, nghĩa là đường đi tại $x = \qty{20}{m}$ ở cao hơn $\qty{4.0}{m}$. Vậy mọi góc từ 31,7° đến 69,6° đều vượt qua tường.
:::

::: answer exr:stone-from-cliff
Hòn đá chạm đất sau $\qty{2.95}{s}$, cách chân vách đá $\qty{30.7}{m}$, với tốc độ $\qty{25.2}{m/s}$ và hướng 65,6° dưới phương ngang.
:::

::: solution exr:stone-from-cliff
Đặt gốc tọa độ ở mép đỉnh vách, với $y$ hướng lên. Khi đó $v_x = \qty{12}{m/s} \times \cos 30^\circ = \qty{10.39}{m/s}$ và $v_{0y} = \qty{12}{m/s} \times \sin 30^\circ = \qty{6.0}{m/s}$. Hòn đá chạm đất tại $y = \qty{-25}{m}$: với độ dài tính bằng mét và thời gian tính bằng giây, $-25 = 6{,}0\,t - 4{,}905\,t^2$, nên $4{,}905\,t^2 - 6{,}0\,t - 25 = 0$ và nghiệm dương là $t = (6{,}0 + \sqrt{36 + 490{,}5})/(2 \times 4{,}905) = 2{,}95$, tức $\qty{2.95}{s}$. Khi đó $x = \qty{10.39}{m/s} \times \qty{2.951}{s} = \qty{30.7}{m}$. Ở mặt đất $v_y = v_{0y} - gt = \qty{6.0}{m/s} - \const{g} \times \qty{2.951}{s} = \qty{-22.95}{m/s}$, nên $v = \sqrt{v_x^2 + v_y^2} = \qty{25.2}{m/s}$, theo góc $\arctan(22{,}95/10{,}39) = 65{,}6^\circ$ dưới phương ngang. Kiểm tra: $v_y^2 = v_{0y}^2 + 2gh = (\qty{6.0}{m/s})^2 + 2 \times \const{g} \times \qty{25}{m} = \qty{526.5}{m^2/s^2}$, và $v^2 = v_x^2 + v_y^2 = \qty{634.5}{m^2/s^2}$, nên lại có $v = \qty{25.2}{m/s}$.
:::

::: answer exr:curvature-top
$\rho_\text{top} = v_0^2\cos^2\theta/g$ và $\rho_\text{launch} = v_0^2/(g\cos\theta)$. Với $\qty{20}{m/s}$ và 60°: $\qty{10.2}{m}$ ở đỉnh và $\qty{81.5}{m}$ ở điểm ném. Đường đi cong gấp hơn ở đỉnh.
:::

::: solution exr:curvature-top
Ở đỉnh, vận tốc nằm ngang, $v = v_0\cos\theta$, và $\mathbf{g}$ vuông góc với nó, nên toàn bộ $\mathbf{g}$ là $a_\perp$. Khi đó $a_\perp = v^2/\rho$ cho $\rho = v_0^2\cos^2\theta/g$. Ở điểm ném, tốc độ là $v_0$, và phần của $\mathbf{g}$ vuông góc với vận tốc là $g\cos\theta$, nên $\rho = v_0^2/(g\cos\theta)$. Với $\qty{20}{m/s}$ và 60°: $\rho_\text{top} = (\qty{20}{m/s})^2 \times 0{,}25/\const{g} = \qty{10.2}{m}$ và $\rho_\text{launch} = (\qty{20}{m/s})^2/(\const{g} \times 0{,}5) = \qty{81.5}{m}$. Đỉnh là nơi tốc độ nhỏ nhất và toàn bộ $\mathbf{g}$ làm quay vận tốc, nên đường đi cong gấp nhất ở đó.
:::

::: answer exr:galileo-folio
(1) 1131, 1306, 1329 và 1461 punti; các khoảng cách đo được lớn hơn 3,6; 1,7; 0,8 và 2,7 phần trăm. (2) $H = 7A^2/20 = 776(9)$ punti, nhỏ hơn 828 là 6 phần trăm.
:::

::: solution exr:galileo-folio
1. $800\sqrt{600/300} = 1131$, $800\sqrt{800/300} = 1306$, $800\sqrt{828/300} = 1329$ và $800\sqrt{1000/300} = 1461$ punti. Các khoảng cách đo được 1172, 1328, 1340 và 1500 lớn hơn 41, 22, 11 và 39 punti: 3,6; 1,7; 0,8 và 2,7 phần trăm. Cả bốn hiệu số cùng dấu, điều này gợi ý rằng điểm đầu tiên bị thấp chứ không phải quy luật sai.
2. Từ $A = 2\sqrt{5H/7}$, $H = 7A^2/20 = 7 \times 47{,}09^2/20 = 776$ punti. Độ bất định tương đối của $H$ gấp đôi của $A$, $2 \times 0{,}26/47{,}09 = 1{,}1$ phần trăm, nên $H = 776(9)$ punti. Cái bàn cao 828 punti, lớn hơn 52 punti, tức sáu lần độ bất định. Mô hình lăn không hao hụt không khớp; quả cầu rời mặt bàn chậm hơn khoảng 3 phần trăm so với mô hình.
3. Phép so sánh ở phần 1 lấy một điểm làm chuẩn, nên sai số của điểm đó đi vào mọi phép so sánh. Phép khớp dùng cả năm điểm và cho một độ bất định, nhưng nó cần một mô hình của sai số (bằng nhau và ngẫu nhiên), mà Galilei không nêu ra. Phép khớp là phép thử tốt hơn cho quy luật $d \propto \sqrt{h}$; phần 1 là phép thử mà Galilei có thể làm với dụng cụ của ông.
:::

::: answer exr:fire-hose
Theo góc 47,8° hoặc 73,1° phía trên phương ngang. Tia nước thấp tốt hơn.
:::

::: solution exr:fire-hose
Đặt gốc tọa độ ở vòi phun. Bậu cửa ở $x = \qty{15}{m}$ và $y = \qty{10}{m} - \qty{1.0}{m} = \qty{9.0}{m}$. Với $gx^2/(2v_0^2) = \const{g} \times (\qty{15}{m})^2/(2 \times (\qty{18}{m/s})^2) = \qty{3.406}{m}$, @eq:aim-quadratic là $3{,}406\tan^2\theta - 15\tan\theta + 12{,}406 = 0$, với các nghiệm $\tan\theta = (15 \pm \sqrt{225 - 169{,}0})/6{,}813 = (15 \pm 7{,}48)/6{,}813$, tức là 3,300 và 1,104, hay 73,1° và 47,8°. Tia thấp mất $t = \qty{15}{m}/(\qty{18}{m/s} \times \cos 47{,}8^\circ) = \qty{1.24}{s}$ và đến nơi với $v_y = \qty{18}{m/s} \times \sin 47{,}8^\circ - \const{g} \times \qty{1.24}{s} = \qty{1.2}{m/s}$: nó vẫn còn đi lên một chút, nên nó đi qua bậu cửa vào trong phòng. Tia cao mất $\qty{2.87}{s}$ và đến nơi với $v_y = \qty{-11.0}{m/s}$, nên nó rơi xuống dốc. Với tia cao, một sai số nhỏ của góc làm dời điểm nước gặp tường xa gấp khoảng năm lần so với tia thấp. Tia thấp tốt hơn. Trong không khí thật, một tia nước $\qty{18}{m/s}$ vỡ thành giọt và chậm lại, nên người lính cứu hỏa hướng vòi cao hơn 47,8° một chút.
:::

::: answer exr:hammer-release
(1) Đường A. (2) $\qty{27.6}{m/s}$ và $\qty{382}{m/s^2}$, hướng về tâm. (3) $\mathbf{g}$, $\const{g}$ hướng xuống.
:::

::: solution exr:hammer-release
1. Sau khi buông, không còn gì kéo quả tạ về tâm. Gia tốc duy nhất của nó là $\mathbf{g}$, theo phương thẳng đứng, nên phần nằm ngang của vận tốc không đổi. Nhìn từ trên xuống, quả tạ chuyển động trên một đường thẳng theo hướng vận tốc của nó lúc buông, tức là tiếp tuyến với đường tròn. Đây là đường A.
2. $\omega = 2\pi \times \qty{2.2}{Hz} = \qty{13.82}{rad/s}$, nên $v = \omega r = \qty{27.6}{m/s}$ và $a = \omega^2 r = (\qty{13.82}{rad/s})^2 \times \qty{2.0}{m} = \qty{382}{m/s^2}$, khoảng 39 lần $g$.
3. Ngay sau khi buông, gia tốc là $\mathbf{g}$. Nó đổi từ $\qty{382}{m/s^2}$ hướng về tâm thành $\const{g}$ hướng xuống ngay tại thời điểm buông.
:::

::: answer exr:roundabout
$r = \qty{47.0}{m}$ và $\mathrm{d}v/\mathrm{d}t = \qty{-2.57}{m/s^2}$. Ô tô đang chậm dần.
:::

::: solution exr:roundabout
Phần của $\mathbf{a}$ hướng về tâm là $v^2/r = \qty{4.0}{m/s^2} \times \cos 40^\circ = \qty{3.064}{m/s^2}$, nên $r = (\qty{12}{m/s})^2/(\qty{3.064}{m/s^2}) = \qty{47.0}{m}$. Phần dọc theo chuyển động là $\qty{4.0}{m/s^2} \times \sin 40^\circ = \qty{2.57}{m/s^2}$, và nó hướng về phía sau, nên theo @eq:circular-acceleration, $\mathrm{d}v/\mathrm{d}t = \qty{-2.57}{m/s^2}$. Ô tô đang chậm dần.
:::

::: answer exr:linear-drag-top
(3) $t_\text{top} = \qty{0.707}{s}$ và $y_\text{max} = \qty{3.13}{m}$, so với $\qty{1.02}{s}$ và $\qty{5.10}{m}$ trong chân không.
:::

::: solution exr:linear-drag-top
1. Từ @der:linear-drag-path, $e^{-gt_\text{top}/v_t} = v_t/(v_{0y} + v_t)$, nên $1 - e^{-gt_\text{top}/v_t} = v_{0y}/(v_{0y} + v_t)$. Thay điều này và $t_\text{top} = (v_t/g)\ln(1 + v_{0y}/v_t)$ vào $y(t)$: $y_\text{max} = (v_t/g)\,v_{0y} - (v_t^2/g)\ln(1 + v_{0y}/v_t)$.
2. Đặt $w = v_{0y}/v_t$, đại lượng này dần tới 0. Với $\ln(1 + w) = w - w^2/2 + w^3/3 - \dotsb$, $y_\text{max} = (v_t^2/g)(w^2/2 - w^3/3 + \dotsb) = v_{0y}^2/(2g) - v_{0y}^3/(3gv_t) + \dotsb$. Số hạng đầu là giá trị trong chân không, và các số hạng còn lại dần tới 0.
3. $t_\text{top} = (v_t/g)\ln 2 = \qty{0.707}{s}$ và $y_\text{max} = (v_t/g)(v_{0y} - v_t\ln 2) = \qty{3.13}{m}$. Trong chân không, $v_{0y}/g = \qty{1.02}{s}$ và $v_{0y}^2/(2g) = \qty{5.10}{m}$.
:::

::: answer exr:polar-acceleration
(3) $\mathbf{a} = -r\omega^2\,\hat{\mathbf{r}} + 2u\omega\,\hat{\boldsymbol{\theta}}$.
:::

::: solution exr:polar-acceleration
1. Lấy đạo hàm $\mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}$ từng số hạng với quy tắc đạo hàm của tích và @eq:polar-unit-derivatives: $\mathbf{a} = \ddot{r}\,\hat{\mathbf{r}} + \dot{r}\dot{\theta}\,\hat{\boldsymbol{\theta}} + (\dot{r}\dot{\theta} + r\ddot{\theta})\,\hat{\boldsymbol{\theta}} - r\dot{\theta}^2\,\hat{\mathbf{r}}$. Gom các số hạng lại.
2. Với $\dot{r} = \ddot{r} = 0$, $\mathbf{a} = -r\dot{\theta}^2\,\hat{\mathbf{r}} + r\ddot{\theta}\,\hat{\boldsymbol{\theta}}$, chính là @eq:circular-acceleration với $v = r\dot{\theta}$.
3. Với $\dot{r} = u$, $\ddot{r} = 0$, $\dot{\theta} = \omega$ và $\ddot{\theta} = 0$, $\mathbf{a} = -r\omega^2\,\hat{\mathbf{r}} + 2u\omega\,\hat{\boldsymbol{\theta}}$. Phần dọc theo $\hat{\boldsymbol{\theta}}$ có hai nguyên nhân, đóng góp bằng nhau. Hạt cườm đi ra ngoài, nên tốc độ của nó theo phương vuông góc với thanh, $\omega r$, tăng thêm $\omega u$ mỗi đơn vị thời gian. Vận tốc của nó dọc theo thanh, $u\,\hat{\mathbf{r}}$, quay cùng với thanh, và điều này cũng làm vận tốc thay đổi $u\omega$ mỗi đơn vị thời gian dọc theo $\hat{\boldsymbol{\theta}}$.
:::

::: answer exr:rain-streaks
1. $\qty{6.68}{m/s}$. 2. Từ $\qty{6.06}{m/s}$ (ở $68^\circ$) đến $\qty{7.32}{m/s}$ (ở $64^\circ$). 3. Khoảng $\qty{2.1}{mm}$, trong khoảng từ 1,8 đến $\qty{2.4}{mm}$.
:::

::: solution exr:rain-streaks
1. Lấy $\hat{\mathbf{x}}$ hướng về phía trước và $\hat{\mathbf{y}}$ hướng lên. So với tàu, các giọt mưa chuyển động với $\mathbf{v}_\mathrm{R} - \mathbf{v}_\mathrm{T}$, theo @eq:relative-velocity: về phía sau với $v_\mathrm{T}$ và xuống dưới với $v_\mathrm{R}$, như trong @ex:rain-on-car. Một vệt đi theo một giọt mưa qua mặt kính, nên $\tan\beta = v_\mathrm{T}/v_\mathrm{R}$, và $v_\mathrm{R} = v_\mathrm{T}/\tan\beta = \qty{15.0}{m/s}/\tan 66^\circ = \qty{6.68}{m/s}$.
2. Ở $64^\circ$, $v_\mathrm{R} = \qty{15.0}{m/s}/2{,}050 = \qty{7.32}{m/s}$. Ở $68^\circ$, $v_\mathrm{R} = \qty{15.0}{m/s}/2{,}475 = \qty{6.06}{m/s}$. Một sai số chỉ $2^\circ$ cho sai số khoảng 9 phần trăm của tốc độ, vì $\tan\beta$ thay đổi nhanh ở các góc lớn.
3. Tốc độ $\qty{6.68}{m/s}$ nằm giữa $\qty{6.49}{m/s}$ và $\qty{6.90}{m/s}$. Một đường thẳng nối hai giá trị này cho $\qty{2.0}{mm} + \qty{0.2}{mm} \times 0{,}19/0{,}41 = \qty{2.1}{mm}$. Khoảng ở phần 2 cho từ hơi dưới $\qty{1.8}{mm}$ đến hơi trên $\qty{2.4}{mm}$. Không khí chảy quanh tàu cũng làm cong đường đi của các giọt mưa ở gần kính, nên sai số thật lớn hơn.
:::

::: answer exr:spinner-limit
1. $\qty{18.8}{rad/s}$, tức 2,99 vòng mỗi giây. 2. $\qty{38.9}{m/s^2}$, khoảng $4g$.
:::

::: solution exr:spinner-limit
1. Từ $a = \omega^2 r$, cảm biến nằm trong giới hạn đo khi $\omega \le \sqrt{a_\text{max}/r} = \sqrt{\qty{30}{m/s^2}/\qty{0.0848}{m}} = \qty{18.8}{rad/s}$. Tính bằng vòng mỗi giây, $f = \omega/(2\pi) = 2{,}99$. Giới hạn 3 vòng mỗi giây trong khung an toàn của thí nghiệm giữ một cảm biến như vậy trong giới hạn đo của nó, nhưng không dư nhiều.
2. Ở cùng một tốc độ quay, $a$ tăng theo $r$, nên ở thành rổ $a = \qty{30}{m/s^2} \times 0{,}11/0{,}0848 = \qty{38.9}{m/s^2}$, khoảng bốn lần $g$.
3. Với hệ số góc $r$ của bạn, giới hạn là $\sqrt{(\qty{30}{m/s^2})/r}$. Một cảm biến gần trục hơn cho phép quay nhanh hơn.
:::

::: answer exr:envelope
(1) Tiêu điểm là điểm ném. (2) Đường đi chạm đường bao tại $x = v_0^2/(g\tan\theta)$. (3) Tại đó $\mathbf{v} \cdot \mathbf{v}_0 = 0$.
:::

::: hint exr:envelope
1. Viết đường bao dưới dạng $x^2 = -(2v_0^2/g)(y - v_0^2/(2g))$. Một parabol $x^2 = -4f(y - y_0)$ có tiêu điểm ở khoảng cách $f$ bên dưới đỉnh của nó. 2. Lấy đường bao trừ @eq:projectile-path: hiệu là một bình phương đúng theo $x$, chỉ bằng không tại một điểm. 3. Tại điểm đó $t = v_0/(g\sin\theta)$; hãy tính $\mathbf{v} \cdot \mathbf{v}_0$.
:::

::: answer exr:best-angle-height
Với $\qty{13}{m/s}$ từ độ cao $\qty{2.0}{m}$: 42,0°, với tầm xa $\qty{19.1}{m}$. Ở 45°, tầm xa là $\qty{19.0}{m}$, ít hơn $\qty{0.09}{m}$.
:::

::: hint exr:best-angle-height
Điểm chạm đất thỏa mãn $-h = x\tan\theta - gx^2(1 + \tan^2\theta)/(2v_0^2)$. Coi $x$ là một hàm của $\tan\theta$ và cho $\mathrm{d}x/\mathrm{d}(\tan\theta) = 0$: điều này cho $\tan\theta = v_0^2/(gx)$. Thay nó trở lại phương trình và giải tìm $x$. Một cách khác dùng đường bao: tầm xa lớn nhất ở nơi đường bao của @sec:envelope, dời xuống một đoạn $h$, cắt mặt đất.
:::

::: answer exr:river-least-drift
3. Hướng thuyền lệch $53{,}1^\circ$ so với hướng ngược dòng của bờ. Độ trôi nhỏ nhất là $\qty{80}{m}$, và việc qua sông mất $\qty{62.5}{s}$.
:::

::: hint exr:river-least-drift
Vẽ $\mathbf{u}$ từ một điểm. Dù thuyền hướng thế nào, đầu mút của $\mathbf{v} = \mathbf{u} + \mathbf{v}'$ nằm trên một đường tròn bán kính $v'$ quanh đầu mút của $\mathbf{u}$, và đường tròn này không chạm tới đường ngang qua sông khi $u > v'$. Độ trôi nhỏ nhất khi $\mathbf{v}$ hợp với bờ góc lớn nhất, tức là khi nó tiếp xúc với đường tròn. Khi đó $\sin\theta = v'/u$ với $\theta$ là góc giữa $\mathbf{v}$ và bờ, và độ trôi là $d/\tan\theta = d\sqrt{u^2 - v'^2}/v'$.
:::
