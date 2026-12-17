---
title: Lời giải
source: content/M1-mechanics/02-motion-in-space/solutions.md
source_hash: "23b4acfe"
translator: agent:m1ch02
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ready-motion-in-space
1. $x = 5{,}0\ \mathrm{m} \times \cos 37^\circ = 4{,}0$ m và $y = 5{,}0\ \mathrm{m} \times \sin 37^\circ = 3{,}0$ m.
2. $\overrightarrow{AB} = (4 - 1;\ 6 - 2;\ 2 - 2)$ m $= (3;\ 4;\ 0)$ m, có độ dài $\sqrt{9 + 16}$ m $= 5$ m.
3. Theo quy tắc đạo hàm của hàm hợp, $\dfrac{\mathrm{d}}{\mathrm{d}t}\cos(\omega t) = -\omega\sin(\omega t)$.
4. $v = \omega r = 2{,}0\ \mathrm{rad/s} \times 0{,}30\ \mathrm{m} = 0{,}60$ m/s.
:::

::: answer chk:vectors-for-motion
1. $\Delta\mathbf{r} = (3{,}0;\ 4{,}0;\ 0)$ m và $\lvert\Delta\mathbf{r}\rvert = 5{,}0$ m.
2. Độ dịch chuyển bằng không, vì cô kết thúc ở điểm xuất phát. Quãng đường đi được là 400 m.
3. Với $\varphi = 90^\circ$, @eq:rotate-components cho $x' = y = 3{,}0$ m và $y' = -x = -4{,}0$ m. Mũi tên vẫn như cũ; chỉ các thành phần của nó thay đổi.
:::

::: answer chk:velocity-and-acceleration-vectors
1. $\mathbf{v} = 3{,}0\,\hat{\mathbf{x}} + (12 - 9{,}8\,t)\,\hat{\mathbf{y}}$, nên lúc 1,0 s, $\mathbf{v} = (3{,}0;\ 2{,}2)$ m/s. $\mathbf{a} = -9{,}8\,\hat{\mathbf{y}}$ m/s² tại mọi thời điểm.
2. Tốc độ không đổi, nên $a_\parallel = 0$. $a_\perp = v^2/\rho = 64/20$ m/s² $= 3{,}2$ m/s², hướng về phía trong của đường cong.
3. Đường ray thẳng, nên $\rho = \infty$ và $a_\perp = 0$. Đoàn tàu chậm dần, nên $a_\parallel < 0$.
:::

::: answer chk:projectiles
1. $t_\text{f} = 2 \times 20 \times \sin 30^\circ/9{,}81$ s $= 2{,}04$ s và $R = 400 \sin 60^\circ/9{,}81$ m $= 35{,}3$ m. Ném theo góc 60° cho cùng tầm xa.
2. Chúng chạm sàn cùng lúc. Chuyển động theo phương thẳng đứng của mỗi quả là $y = -\tfrac12 gt^2$, và tốc độ ngang không có mặt trong đó.
3. Ở đỉnh $v_y = 0$, nên $\mathbf{v} = (10 \cos 60^\circ;\ 0)$ m/s $= (5{,}0;\ 0)$ m/s, nằm ngang. Gia tốc là $\mathbf{g}$, 9,81 m/s² hướng xuống, như tại mọi điểm của đường đi. Không đại lượng nào bằng không.
:::

## Bài tập

::: solution exr:hiker-displacement
Đáp số: $\Delta\mathbf{r} = (2{,}50;\ 2{,}60;\ 0{,}50)$ km, có độ lớn 3,64 km. Cô đi 7,04 km, gấp 1,9 lần.

Chặng thứ nhất là $(4{,}0;\ 0;\ 0)$ km. Chặng thứ hai hướng tây lệch bắc 60°, nên phần nằm ngang của nó là $3{,}0 \times (-\cos 60^\circ;\ \sin 60^\circ) = (-1{,}50;\ 2{,}598)$ km, và nó lên cao 0,50 km. Tổng là $\Delta\mathbf{r} = (2{,}50;\ 2{,}598;\ 0{,}50)$ km, và $\lvert\Delta\mathbf{r}\rvert = \sqrt{6{,}25 + 6{,}75 + 0{,}25}$ km $= 3{,}64$ km. Chặng thứ hai là đường thẳng, nên độ dài của nó là $\sqrt{3{,}0^2 + 0{,}50^2}$ km $= 3{,}04$ km, và quãng đường đi được là $4{,}0 + 3{,}04 = 7{,}04$ km. Quãng đường lớn hơn độ lớn của độ dịch chuyển, đúng như phải thế: đường thẳng là đường ngắn nhất.
:::

::: solution exr:range-30-60
Đáp số: Ở 30°: $t_\text{f} = 2{,}04$ s, $R = 35{,}3$ m, $y_\text{max} = 5{,}10$ m. Ở 60°: $t_\text{f} = 3{,}53$ s, $R = 35{,}3$ m, $y_\text{max} = 15{,}3$ m. Chỉ có tầm xa là như nhau.

Theo @eq:projectile-range với $v_0^2/g = 400/9{,}81$ m $= 40{,}77$ m: $R = 40{,}77 \sin 60^\circ$ m $= 35{,}3$ m với cả hai góc, vì $\sin 60^\circ = \sin 120^\circ$. Thời gian bay là $2v_0\sin\theta/g$: $40 \times 0{,}5/9{,}81 = 2{,}04$ s và $40 \times 0{,}866/9{,}81 = 3{,}53$ s. Độ cao là $v_0^2\sin^2\theta/(2g)$: $20{,}39 \times 0{,}25 = 5{,}10$ m và $20{,}39 \times 0{,}75 = 15{,}3$ m. Cú ném dốc ở trong không khí lâu gấp $\sqrt3$ lần và lên cao gấp 3 lần.
:::

::: solution exr:velocity-from-position
Đáp số: $\mathbf{v} = (3{,}0\,t;\ 4{,}0;\ -0{,}60\,t^2)$ m/s và $\mathbf{a} = (3{,}0;\ 0;\ -1{,}2\,t)$ m/s². Lúc 2,0 s, tốc độ là 7,60 m/s và $a = 3{,}84$ m/s². Drone đang nhanh dần.

Theo @prop:vector-derivative, lấy đạo hàm từng thành phần: $\mathbf{v} = 3{,}0\,t\,\hat{\mathbf{x}} + 4{,}0\,\hat{\mathbf{y}} - 0{,}60\,t^2\,\hat{\mathbf{z}}$ và $\mathbf{a} = 3{,}0\,\hat{\mathbf{x}} - 1{,}2\,t\,\hat{\mathbf{z}}$. Tại $t = 2{,}0$ s, $\mathbf{v} = (6{,}0;\ 4{,}0;\ -2{,}4)$ m/s với $v = \sqrt{36 + 16 + 5{,}76}$ m/s $= 7{,}60$ m/s, và $\mathbf{a} = (3{,}0;\ 0;\ -2{,}4)$ m/s² với $a = \sqrt{9 + 5{,}76}$ m/s² $= 3{,}84$ m/s². Khi đó $\mathbf{a} \cdot \mathbf{v} = 18 + 5{,}76 = 23{,}8$ m²/s³ $> 0$. Vì $\mathrm{d}(v^2)/\mathrm{d}t = 2\,\mathbf{a} \cdot \mathbf{v}$, tốc độ tăng: $a_\parallel = 23{,}76/7{,}60$ m/s² $= 3{,}13$ m/s².
:::

::: solution exr:clear-the-wall
Đáp số: Mọi góc từ 31,7° đến 69,6°.

Quả bóng sượt qua đỉnh tường khi đường đi đi qua điểm $(20;\ 4{,}0)$ m. Với $gx^2/(2v_0^2) = 9{,}81 \times 400/648$ m $= 6{,}056$ m, @eq:aim-quadratic là $6{,}056\tan^2\theta - 20\tan\theta + 10{,}056 = 0$. Các nghiệm của nó là $\tan\theta = (20 \pm \sqrt{400 - 243{,}6})/12{,}11 = (20 \pm 12{,}51)/12{,}11$, tức là 2,684 và 0,6187, hay 69,6° và 31,7°. Giữa hai nghiệm, vế trái của phương trình bậc hai âm, nghĩa là đường đi tại $x = 20$ m ở cao hơn 4,0 m. Vậy mọi góc từ 31,7° đến 69,6° đều vượt qua tường.
:::

::: solution exr:stone-from-cliff
Đáp số: Hòn đá chạm đất sau 2,95 s, cách chân vách đá 30,7 m, với 25,2 m/s và hướng 65,6° dưới phương ngang.

Đặt gốc tọa độ ở mép đỉnh vách, với $y$ hướng lên. Khi đó $v_x = 12 \cos 30^\circ = 10{,}39$ m/s và $v_{0y} = 12 \sin 30^\circ = 6{,}0$ m/s. Hòn đá chạm đất tại $y = -25$ m: $-25 = 6{,}0\,t - 4{,}905\,t^2$, nên $4{,}905\,t^2 - 6{,}0\,t - 25 = 0$ và nghiệm dương là $t = (6{,}0 + \sqrt{36 + 490{,}5})/9{,}81$ s $= 2{,}95$ s. Khi đó $x = 10{,}39 \times 2{,}951$ m $= 30{,}7$ m. Ở mặt đất $v_y = 6{,}0 - 9{,}81 \times 2{,}951 = -22{,}95$ m/s, nên $v = \sqrt{10{,}39^2 + 22{,}95^2}$ m/s $= 25{,}2$ m/s, theo góc $\arctan(22{,}95/10{,}39) = 65{,}6^\circ$ dưới phương ngang. Kiểm tra: $v_y^2 = 36 + 2 \times 9{,}81 \times 25 = 526{,}5$ m²/s², và $v^2 = 108{,}0 + 526{,}5 = 634{,}5$ m²/s², nên lại có $v = 25{,}2$ m/s.
:::

::: solution exr:curvature-top
Đáp số: $\rho_\text{top} = v_0^2\cos^2\theta/g$ và $\rho_\text{launch} = v_0^2/(g\cos\theta)$. Với 20 m/s và 60°: 10,2 m ở đỉnh và 81,5 m ở điểm ném. Đường đi cong gấp hơn ở đỉnh.

Ở đỉnh, vận tốc nằm ngang, $v = v_0\cos\theta$, và $\mathbf{g}$ vuông góc với nó, nên toàn bộ $\mathbf{g}$ là $a_\perp$. Khi đó $a_\perp = v^2/\rho$ cho $\rho = v_0^2\cos^2\theta/g$. Ở điểm ném, tốc độ là $v_0$, và phần của $\mathbf{g}$ vuông góc với vận tốc là $g\cos\theta$, nên $\rho = v_0^2/(g\cos\theta)$. Với 20 m/s và 60°: $\rho_\text{top} = 400 \times 0{,}25/9{,}81$ m $= 10{,}2$ m và $\rho_\text{launch} = 400/(9{,}81 \times 0{,}5)$ m $= 81{,}5$ m. Đỉnh là nơi tốc độ nhỏ nhất và toàn bộ $\mathbf{g}$ làm quay vận tốc, nên đường đi cong gấp nhất ở đó.
:::

::: solution exr:galileo-folio
Đáp số: (1) 1131, 1306, 1329 và 1461 punti; các khoảng cách đo được lớn hơn 3,6; 1,7; 0,8 và 2,7 phần trăm. (2) $H = 7A^2/20 = 776(9)$ punti, nhỏ hơn 828 là 6 phần trăm.

1. $800\sqrt{600/300} = 1131$, $800\sqrt{800/300} = 1306$, $800\sqrt{828/300} = 1329$ và $800\sqrt{1000/300} = 1461$ punti. Các khoảng cách đo được 1172, 1328, 1340 và 1500 lớn hơn 41, 22, 11 và 39 punti: 3,6; 1,7; 0,8 và 2,7 phần trăm. Cả bốn hiệu số cùng dấu, điều này gợi ý rằng điểm đầu tiên bị thấp chứ không phải quy luật sai.
2. Từ $A = 2\sqrt{5H/7}$, $H = 7A^2/20 = 7 \times 47{,}09^2/20 = 776$ punti. Độ bất định tương đối của $H$ gấp đôi của $A$, $2 \times 0{,}26/47{,}09 = 1{,}1$ phần trăm, nên $H = 776(9)$ punti. Cái bàn cao 828 punti, lớn hơn 52 punti, tức sáu lần độ bất định. Mô hình lăn không hao hụt không khớp; quả cầu rời mặt bàn chậm hơn khoảng 3 phần trăm so với mô hình.
3. Phép so sánh ở phần 1 lấy một điểm làm chuẩn, nên sai số của điểm đó đi vào mọi phép so sánh. Phép khớp dùng cả năm điểm và cho một độ bất định, nhưng nó cần một mô hình của sai số (bằng nhau và ngẫu nhiên), mà Galilei không nêu ra. Phép khớp là phép thử tốt hơn cho quy luật $d \propto \sqrt{h}$; phần 1 là phép thử mà Galilei có thể làm với dụng cụ của ông.
:::

::: solution exr:fire-hose
Đáp số: Theo góc 47,8° hoặc 73,1° phía trên phương ngang. Tia nước thấp tốt hơn.

Đặt gốc tọa độ ở vòi phun. Bậu cửa ở $x = 15$ m và $y = 10 - 1{,}0 = 9{,}0$ m. Với $gx^2/(2v_0^2) = 9{,}81 \times 225/648$ m $= 3{,}406$ m, @eq:aim-quadratic là $3{,}406\tan^2\theta - 15\tan\theta + 12{,}406 = 0$, với các nghiệm $\tan\theta = (15 \pm \sqrt{225 - 169{,}0})/6{,}813 = (15 \pm 7{,}48)/6{,}813$, tức là 3,300 và 1,104, hay 73,1° và 47,8°. Tia thấp mất $t = 15/(18\cos 47{,}8^\circ)$ s $= 1{,}24$ s và đến nơi với $v_y = 18 \sin 47{,}8^\circ - 9{,}81 \times 1{,}24 = +1{,}2$ m/s: nó vẫn còn đi lên một chút, nên nó đi qua bậu cửa vào trong phòng. Tia cao mất 2,87 s và đến nơi với $v_y = -11{,}0$ m/s, nên nó rơi xuống dốc. Với tia cao, một sai số nhỏ của góc làm dời điểm nước gặp tường xa gấp khoảng năm lần so với tia thấp. Tia thấp tốt hơn. Trong không khí thật, một tia nước 18 m/s vỡ thành giọt và chậm lại, nên người lính cứu hỏa hướng vòi cao hơn 47,8° một chút.
:::

::: hint exr:envelope
Đáp số: (1) Tiêu điểm là điểm ném. (2) Đường đi chạm đường bao tại $x = v_0^2/(g\tan\theta)$. (3) Tại đó $\mathbf{v} \cdot \mathbf{v}_0 = 0$.

1. Viết đường bao dưới dạng $x^2 = -(2v_0^2/g)(y - v_0^2/(2g))$. Một parabol $x^2 = -4f(y - y_0)$ có tiêu điểm ở khoảng cách $f$ bên dưới đỉnh của nó. 2. Lấy đường bao trừ @eq:projectile-path: hiệu là một bình phương đúng theo $x$, chỉ bằng không tại một điểm. 3. Tại điểm đó $t = v_0/(g\sin\theta)$; hãy tính $\mathbf{v} \cdot \mathbf{v}_0$.
:::

::: hint exr:best-angle-height
Đáp số: Với 13 m/s từ độ cao 2,0 m: 42,0°, với tầm xa 19,1 m. Ở 45°, tầm xa là 19,0 m, ít hơn 0,08 m.

Điểm chạm đất thỏa mãn $-h = x\tan\theta - gx^2(1 + \tan^2\theta)/(2v_0^2)$. Coi $x$ là một hàm của $\tan\theta$ và cho $\mathrm{d}x/\mathrm{d}(\tan\theta) = 0$: điều này cho $\tan\theta = v_0^2/(gx)$. Thay nó trở lại phương trình và giải tìm $x$. Một cách khác dùng đường bao: tầm xa lớn nhất ở nơi đường bao của @sec:envelope, dời xuống một đoạn $h$, cắt mặt đất.
:::
