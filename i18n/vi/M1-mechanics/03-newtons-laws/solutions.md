---
title: Lời giải
source: content/M1-mechanics/03-newtons-laws/solutions.md
source_hash: "9036b741"
translator: agent:m1ch03
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:ready-newtons-laws
1. Có hai lực: trọng lực $\mathbf{F}_g$ hướng xuống, do Trái Đất tác dụng, và phản lực pháp tuyến $\mathbf{F}_N$ hướng lên, do mặt bàn tác dụng. Hai lực có độ lớn bằng nhau, vì quyển sách không có gia tốc.
2. $\sqrt{3^2 + 4^2}$ N = 5 N, hợp với lực 3 N góc 53°.
3. $v = \mathrm{d}x/\mathrm{d}t = 4t - 1$, nên $v = 3$ m/s tại $t = 1$ s. $a = \mathrm{d}v/\mathrm{d}t = 4$ m/s² tại mọi thời điểm.
4. Tách biến: $\mathrm{d}v/v = -\mathrm{d}t/\tau$, nên $\ln(v/v_0) = -t/\tau$ và $v = v_0 e^{-t/\tau}$.
:::

## Tự kiểm tra

::: answer chk:first-law
1. Có. Vận tốc thay đổi, nên hợp lực khác không. Mặt băng và không khí tác dụng lực này, ngược chiều chuyển động. Độ lớn của nó là $m \times 0{,}2$ m/s².
2. Không. Quả bóng không chịu thêm lực nằm ngang nào, nhưng nó nhanh dần so với xe buýt. Trong hệ quy chiếu gắn với mặt đất, quả bóng giữ nguyên vận tốc, còn xe buýt chậm dần dưới nó.
3. Đoàn tàu chuyển động với vận tốc không đổi so với mặt đất, nên nó đo được các gia tốc giống như mặt đất (Chương 2). Nó là hệ quy chiếu quán tính với cùng sai số 3 phần nghìn của $g$.
:::

::: answer chk:force-and-mass
1. $2{,}5 \times 3{,}0$ cm = 7,5 cm.
2. $m = 2{,}0\ \text{kg} \times 0{,}90/0{,}30 = 6{,}0$ kg.
3. 5,0 N, hợp với trục $x$ góc 60°. Hai lực và tổng của chúng tạo thành một tam giác đều.
:::

::: answer chk:second-law
1. $a = 12/4{,}0 = 3{,}0$ m/s². Lực bằng $4{,}0 \times 0{,}50 = 2{,}0$ N.
2. Gia tốc là $\mathbf{g}$, 9,81 m/s² hướng xuống, và hợp lực là trọng lực $m\mathbf{g}$. Vận tốc bằng không trong một khoảnh khắc, nhưng gia tốc thì không.
3. Khi tốc độ không đổi, $a_y = 0$, nên $F_N = mg$ và cân chỉ 60 kg.
:::

## Bài tập

::: solution exr:frames-inertial
**Đáp số.** (a) 0,5 m/s², tức 5 phần trăm của $g$: không phải hệ quy chiếu quán tính với sai số 1 phần trăm. (b) 5 m/s², bằng nửa $g$: không phải hệ quy chiếu quán tính. (c) Bằng không so với mặt đất: là hệ quy chiếu quán tính với cùng độ chính xác như mặt đất, khoảng 0,35 phần trăm của $g$.

(a) $a = \Delta v/\Delta t = 30/60 = 0{,}50$ m/s², bằng $0{,}50/9{,}81 = 5{,}1$ phần trăm của $g$. (b) Ô tô chuyển động trên một đường tròn, nên $a = v^2/r = 100/20 = 5{,}0$ m/s² hướng vào tâm (Chương 2), bằng 51 phần trăm của $g$. (c) Vận tốc không đổi so với mặt đất cho gia tốc bằng không so với mặt đất. Hệ quy chiếu gắn với máy bay cũng là hệ quy chiếu quán tính như mặt đất, với sai số khoảng 0,35 phần trăm của $g$ (@est:ground-frame-error).
:::

::: hint exr:air-track-limit
Với một đường thẳng khớp với các điểm có cùng độ bất định $u$, độ bất định của hệ số góc là $u/\sqrt{\sum_i (t_i - \bar t)^2}$ (tập F2). Ở đây $\sum_i (t_i - \bar t)^2 = 11{,}2$ s². Với câu (b), lấy hệ số góc bằng hai độ bất định chuẩn rồi nhân với khối lượng, ta được lực. Với câu (c), hãy xem tổng này tăng như thế nào theo số điểm đo và theo khoảng thời gian mà các điểm trải ra.
:::

::: solution exr:air-track-limit
**Đáp số.** (a) 0,0021 m/s². (b) Khoảng 0,85 mN. (c) Đo trong thời gian dài hơn: với tốc độ khung hình cố định, độ bất định của hệ số góc giảm theo lũy thừa $-3/2$ của thời gian đo.
:::

::: solution exr:mass-comparison
**Đáp số.** (a) 2,0 kg. (b) 0,24 m/s².

(a) Theo @eq:mass-ratio, $m = 0{,}50\ \text{kg} \times 1{,}2/0{,}30 = 2{,}0$ kg. (b) Khối lượng có tính cộng được, nên hai vật có khối lượng 2,5 kg. Cùng lực đó truyền cho vật chuẩn gia tốc 1,2 m/s², nên nó truyền cho hai vật gia tốc $1{,}2 \times 0{,}50/2{,}5 = 0{,}24$ m/s².
:::

::: solution exr:two-forces-angle
**Đáp số.** 12,2 N, hợp với trục $x$ góc 34,7°; $a = 6{,}1$ m/s² theo cùng hướng.

Các thành phần: $F_{\text{net},x} = 6{,}0 + 8{,}0\cos 60^\circ = 10{,}0$ N và $F_{\text{net},y} = 8{,}0\sin 60^\circ = 6{,}93$ N. Độ lớn là $\sqrt{10{,}0^2 + 6{,}93^2}$ N = 12,2 N, hợp với trục $x$ góc $\arctan(6{,}93/10{,}0) = 34{,}7^\circ$. Trọng lực và phản lực pháp tuyến của mặt bàn triệt tiêu nhau, nên $a = 12{,}2/2{,}0 = 6{,}1$ m/s² theo hướng của hợp lực.
:::

::: solution exr:kibble-power
**Đáp số.** (a) $UI = mgv = 0{,}0196$ W. (b) Khoảng 20 mA. (c) Cũng vào khoảng 1 phần $10^8$, vì $m$ tỉ lệ với $1/v$.

(a) $UI = mgv = 1\ \text{kg} \times 9{,}81\ \text{m/s}^2 \times 0{,}002\ \text{m/s} = 0{,}0196$ W. (b) $I = 0{,}0196/1 = 0{,}0196$ A, khoảng 20 mA. (c) Từ $m = UI/(gv)$, một sai số tỉ đối của $v$ cho cùng sai số tỉ đối đó của $m$. Vậy phải biết $v$, và cả $g$, với độ chính xác khoảng 1 phần $10^8$. Cân đo $v$ bằng một giao thoa kế laser và đo $g$ bằng một trọng lực kế tuyệt đối.
:::

::: solution exr:stop-car
**Đáp số.** 6,25 m/s², 4,0 s, 9,4 kN.

Từ $v^2 = v_0^2 + 2a_x\Delta x$ với $v = 0$: $a_x = -25^2/(2 \times 50) = -6{,}25$ m/s². Thời gian hãm là $t = 25/6{,}25 = 4{,}0$ s. Giản đồ lực giống như trên @fig:car-braking-fbd: lực ma sát chính là hợp lực, $f = 1500 \times 6{,}25 = 9375$ N, tức 9,4 kN.
:::

::: solution exr:block-pulled-angle
**Đáp số.** (a) 3,5 m/s². (b) 39 N. (c) 98 N.

Các lực tác dụng lên khối là trọng lực $mg = 49{,}1$ N hướng xuống, phản lực pháp tuyến $F_N$ hướng lên và lực kéo của dây. Lực kéo có thành phần $20\cos 30^\circ = 17{,}3$ N theo trục $x$ và $20\sin 30^\circ = 10{,}0$ N hướng lên. (a) $a_x = 17{,}3/5{,}0 = 3{,}46$ m/s². (b) Khối vẫn nằm trên sàn, nên $a_y = 0$ và $F_N = 49{,}1 - 10{,}0 = 39{,}1$ N. (c) Khối rời sàn khi $F_N = 0$, tức là khi $F\sin 30^\circ = mg$, hay $F = 49{,}1/0{,}5 = 98{,}1$ N.
:::

::: solution exr:lift-scale-rope
**Đáp số.** (a) 1,19 m/s² hướng lên. (b) 660 N, cân chỉ 67,3 kg. (c) 4,91 kN.

(a) Buồng và người, tổng cộng 500 kg, chịu hai lực: lực căng của cáp, 5500 N hướng lên, và trọng lực, $500 \times 9{,}81 = 4905$ N hướng xuống. Vậy $a_y = (5500 - 4905)/500 = 1{,}19$ m/s². (b) Người chịu trọng lực 589 N hướng xuống và phản lực pháp tuyến của cân hướng lên. Khi đó $F_N = 60 \times (9{,}81 + 1{,}19) = 660$ N, và cân chỉ $660/9{,}81 = 67{,}3$ kg. (c) Cân chỉ 60 kg khi $a_y = 0$, tức là khi lực căng bằng tổng trọng lượng, 4905 N.
:::

::: solution exr:jump-force
**Đáp số.** Khoảng hai lần trọng lượng: với người 70 kg, độ hạ người 0,4 m và độ cao nhảy 0,4 m, lực vào khoảng 1,4 kN.

Giả sử khối lượng là 70 kg, độ hạ người khi khuỵu là 0,40 m, và khối tâm lên cao thêm 0,40 m sau khi chân rời sàn. Lúc rời sàn, tốc độ là $v = \sqrt{2gh} = \sqrt{2 \times 9{,}81 \times 0{,}40} = 2{,}8$ m/s. Trong lúc đạp sàn, khối tâm tăng tốc từ 0 lên 2,8 m/s trên quãng đường 0,40 m, nên gia tốc trung bình của nó là $v^2/(2d) = 9{,}8$ m/s² hướng lên. Định luật 2 Newton cho cơ thể, với trọng lực hướng xuống và lực của sàn hướng lên, cho $F = m(g + a) = 70 \times 19{,}6 = 1{,}4$ kN, bằng hai lần trọng lượng. Khuỵu nông hơn thì lực lớn hơn với cùng độ cao nhảy.
:::
