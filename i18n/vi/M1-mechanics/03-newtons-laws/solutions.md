---
title: Lời giải
source: content/M1-mechanics/03-newtons-laws/solutions.md
source_hash: "bbd481ab"
translator: agent:m1ch03
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:ready-newtons-laws
1. Có hai lực: trọng lực $\mathbf{F}_g$ hướng xuống, do Trái Đất tác dụng, và phản lực pháp tuyến $\mathbf{F}_N$ hướng lên, do mặt bàn tác dụng. Hai lực có độ lớn bằng nhau, vì quyển sách không có gia tốc.
2. $\sqrt{3^2 + 4^2}\ \mathrm{N} = \qty{5}{N}$, hợp với lực \qty{3}{N} góc \qty{53}{\degree}.
3. $v = \mathrm{d}x/\mathrm{d}t = 4t - 1$, nên $v = \qty{3}{m/s}$ tại $t = \qty{1}{s}$. $a = \mathrm{d}v/\mathrm{d}t = \qty{4}{m/s^2}$ tại mọi thời điểm.
4. Tách biến: $\mathrm{d}v/v = -\mathrm{d}t/\tau$, nên $\ln(v/v_0) = -t/\tau$ và $v = v_0 e^{-t/\tau}$.
:::

## Tự kiểm tra

::: answer chk:first-law
1. Có. Vận tốc thay đổi, nên hợp lực khác không. Mặt băng và không khí tác dụng lực này, ngược chiều chuyển động. Độ lớn của nó là $m \times 0{,}2$ m/s².
2. Không. Quả bóng không chịu thêm lực nằm ngang nào, nhưng nó nhanh dần so với xe buýt. Trong hệ quy chiếu gắn với mặt đất, quả bóng giữ nguyên vận tốc, còn xe buýt chậm dần dưới nó.
3. Đoàn tàu chuyển động với vận tốc không đổi so với mặt đất, nên nó đo được các gia tốc giống như mặt đất (Chương 2). Nó là hệ quy chiếu quán tính với cùng sai số 3 phần nghìn của $g$.
:::

::: answer chk:force-and-mass
1. $2{,}5 \times 3{,}0$ cm = \qty{7.5}{cm}.
2. $m = \qty{2.0}{kg} \times 0{,}90/0{,}30 = \qty{6.0}{kg}$.
3. \qty{5.0}{N}, hợp với trục $x$ góc \qty{60}{\degree}. Hai lực và tổng của chúng tạo thành một tam giác đều.
:::

::: answer chk:second-law
1. $a = 12/4{,}0 = \qty{3.0}{m/s^2}$. Lực bằng $4{,}0 \times 0{,}50 = \qty{2.0}{N}$.
2. Gia tốc là $\mathbf{g}$, \const[3]{g_n} hướng xuống, và hợp lực là trọng lực $m\mathbf{g}$. Vận tốc bằng không trong một khoảnh khắc, nhưng gia tốc thì không.
3. Khi tốc độ không đổi, $a_y = 0$, nên $F_N = mg$ và cân chỉ \qty{60}{kg}.
:::

::: answer chk:third-law
1. Theo định luật 3, hai lực có độ lớn bằng nhau. Ô tô nhỏ có khối lượng nhỏ hơn, nên nó có gia tốc lớn hơn.
2. Lực ép của quyển sách lên mặt bàn. Nó có cùng độ lớn với phản lực pháp tuyến, hướng xuống, và tác dụng lên mặt bàn.
3. Với lực \qty{1.5}{N}, hướng lên, tác dụng lên Trái Đất.
:::

::: answer chk:free-body-diagrams
1. Chỉ có trọng lực $m\mathbf{g}$, hướng xuống. Không có lực nào tác dụng theo hướng vận tốc: quả bóng giữ vận tốc nằm ngang vì không có lực nào làm thay đổi nó.
2. \qty{2.0}{N}, hướng về phía bàn tay. Đây là lực cặp với lực đẩy của khối 1 lên khối 2.
3. $a = (1{,}0/5{,}0) \times \const[3]{g_n} = \qty{1.96}{m/s^2}$, và $F_T = (2 \times \qty{2.0}{kg} \times \qty{3.0}{kg}/\qty{5.0}{kg}) \times \const[3]{g_n} = \qty{23.5}{N}$.
:::

::: answer chk:equations-of-motion
1. $a = \qty{3.0}{m/s^2}$, nên $v = \qty{9.0}{m/s}$ và $x = \tfrac{1}{2} \times 3{,}0 \times 3{,}0^2\ \mathrm{m} = \qty{13.5}{m}$.
2. $1 - e^{-1} = 0{,}632$, tức 63 phần trăm của $v_\text{max}$.
3. $x = 1{,}0 + 2{,}0 \times 0{,}2 = \qty{1.4}{m}$ và $v = 2{,}0 - 3{,}0 \times 0{,}2 = \qty{1.4}{m/s}$.
:::

## Bài tập

::: answer exr:frames-inertial
(a) \qty{0.5}{m/s^2}, tức 5 phần trăm của $g$: không phải hệ quy chiếu quán tính với sai số 1 phần trăm. (b) \qty{5}{m/s^2}, bằng nửa $g$: không phải hệ quy chiếu quán tính. (c) Bằng không so với mặt đất: là hệ quy chiếu quán tính với cùng độ chính xác như mặt đất, khoảng 0,35 phần trăm của $g$.
:::

::: solution exr:frames-inertial
(a) $a = \Delta v/\Delta t = 30/60 = \qty{0.50}{m/s^2}$, bằng $\qty{0.50}{m/s^2}/g = 0{,}051$, tức 5,1 phần trăm của $g$. (b) Ô tô chuyển động trên một đường tròn, nên $a = v^2/r = 100/20 = \qty{5.0}{m/s^2}$ hướng vào tâm (Chương 2), bằng 51 phần trăm của $g$. (c) Vận tốc không đổi so với mặt đất cho gia tốc bằng không so với mặt đất. Hệ quy chiếu gắn với máy bay cũng là hệ quy chiếu quán tính như mặt đất, với sai số khoảng 0,35 phần trăm của $g$ (@est:ground-frame-error).
:::

::: answer exr:air-track-limit
(a) \qty{0.0021}{m/s^2}. (b) Khoảng 0,85 mN. (c) Đo trong thời gian dài hơn: với tốc độ khung hình cố định, độ bất định của hệ số góc giảm theo lũy thừa $-3/2$ của thời gian đo.
:::

::: hint exr:air-track-limit
Với một đường thẳng khớp với các điểm có cùng độ bất định $u$, độ bất định của hệ số góc là $u/\sqrt{\sum_i (t_i - \bar t)^2}$ (tập F2). Ở đây $\sum_i (t_i - \bar t)^2 = \qty{11.2}{s^2}$. Với câu (b), lấy hệ số góc bằng hai độ bất định chuẩn rồi nhân với khối lượng, ta được lực. Với câu (c), hãy xem tổng này tăng như thế nào theo số điểm đo và theo khoảng thời gian mà các điểm trải ra.
:::

::: answer exr:mass-comparison
(a) \qty{2.0}{kg}. (b) \qty{0.24}{m/s^2}.
:::

::: solution exr:mass-comparison
(a) Theo @eq:mass-ratio, $m = \qty{0.50}{kg} \times 1{,}2/0{,}30 = \qty{2.0}{kg}$. (b) Khối lượng có tính cộng được, nên hai vật có khối lượng \qty{2.5}{kg}. Cùng lực đó truyền cho vật chuẩn gia tốc \qty{1.2}{m/s^2}, nên nó truyền cho hai vật gia tốc $1{,}2 \times 0{,}50/2{,}5 = \qty{0.24}{m/s^2}$.
:::

::: answer exr:two-forces-angle
\qty{12.2}{N}, hợp với trục $x$ góc \qty{34.7}{\degree}; $a = \qty{6.1}{m/s^2}$ theo cùng hướng.
:::

::: solution exr:two-forces-angle
Các thành phần: $F_{\text{net},x} = 6{,}0 + 8{,}0\cos 60^\circ = \qty{10.0}{N}$ và $F_{\text{net},y} = 8{,}0\sin 60^\circ = \qty{6.93}{N}$. Độ lớn là $\sqrt{10{,}0^2 + 6{,}93^2}\ \mathrm{N} = \qty{12.2}{N}$, hợp với trục $x$ góc $\arctan(6{,}93/10{,}0) = 34{,}7^\circ$. Trọng lực và phản lực pháp tuyến của mặt bàn triệt tiêu nhau, nên $a = 12{,}2/2{,}0 = \qty{6.1}{m/s^2}$ theo hướng của hợp lực.
:::

::: answer exr:kibble-power
(a) $UI = mgv = \qty{0.0196}{W}$. (b) Khoảng 20 mA. (c) Cũng vào khoảng 1 phần $10^8$, vì $m$ tỉ lệ với $1/v$.
:::

::: solution exr:kibble-power
(a) $UI = mgv = \qty{1}{kg} \times \const[3]{g_n} \times \qty{0.002}{m/s} = \qty{0.0196}{W}$. (b) $I = 0{,}0196/1 = 0{,}0196$ A, khoảng 20 mA. (c) Từ $m = UI/(gv)$, một sai số tỉ đối của $v$ cho cùng sai số tỉ đối đó của $m$. Vậy phải biết $v$, và cả $g$, với độ chính xác khoảng 1 phần $10^8$. Cân đo $v$ bằng một giao thoa kế laser và đo $g$ bằng một trọng lực kế tuyệt đối.
:::

::: answer exr:stop-car
\qty{6.25}{m/s^2}, \qty{4.0}{s}, \qty{9.4}{kN}.
:::

::: solution exr:stop-car
Từ $v^2 = v_0^2 + 2a_x\Delta x$ với $v = 0$: $a_x = -25^2/(2 \times 50) = \qty{-6.25}{m/s^2}$. Thời gian hãm là $t = 25/6{,}25 = \qty{4.0}{s}$. Giản đồ lực giống như trên @fig:car-braking-fbd: lực ma sát chính là hợp lực, $F_f = 1500 \times 6{,}25 = \qty{9375}{N}$, tức \qty{9.4}{kN}.
:::

::: answer exr:block-pulled-angle
(a) \qty{3.5}{m/s^2}. (b) \qty{39}{N}. (c) \qty{98}{N}.
:::

::: solution exr:block-pulled-angle
Các lực tác dụng lên khối là trọng lực $mg = \qty{49.1}{N}$ hướng xuống, phản lực pháp tuyến $F_N$ hướng lên và lực kéo của dây. Lực kéo có thành phần $20\cos 30^\circ = \qty{17.3}{N}$ theo trục $x$ và $20\sin 30^\circ = \qty{10.0}{N}$ hướng lên. (a) $a_x = 17{,}3/5{,}0 = \qty{3.46}{m/s^2}$. (b) Khối vẫn nằm trên sàn, nên $a_y = 0$ và $F_N = 49{,}1 - 10{,}0 = \qty{39.1}{N}$. (c) Khối rời sàn khi $F_N = 0$, tức là khi $F\sin 30^\circ = mg$, hay $F = 49{,}1/0{,}5 = \qty{98.1}{N}$.
:::

::: answer exr:lift-scale-rope
(a) \qty{1.19}{m/s^2} hướng lên. (b) \qty{660}{N}, cân chỉ \qty{67.3}{kg}. (c) \qty{4.91}{kN}.
:::

::: solution exr:lift-scale-rope
(a) Buồng và người, tổng cộng \qty{500}{kg}, chịu hai lực: lực căng của cáp, \qty{5500}{N} hướng lên, và trọng lực, $\qty{500}{kg} \times \const[3]{g_n} = \qty{4905}{N}$ hướng xuống. Vậy $a_y = (5500 - 4905)/500 = \qty{1.19}{m/s^2}$. (b) Người chịu trọng lực \qty{589}{N} hướng xuống và phản lực pháp tuyến của cân hướng lên. Khi đó $F_N = \qty{60}{kg} \times (\const[3]{g_n} + \qty{1.19}{m/s^2}) = \qty{660}{N}$, và cân chỉ $\qty{660}{N}/\const[3]{g_n} = \qty{67.3}{kg}$. (c) Cân chỉ \qty{60}{kg} khi $a_y = 0$, tức là khi lực căng bằng tổng trọng lượng, \qty{4905}{N}.
:::

::: answer exr:jump-force
Khoảng hai lần trọng lượng: với người \qty{70}{kg}, độ hạ người \qty{0.4}{m} và độ cao nhảy \qty{0.4}{m}, lực vào khoảng \qty{1.4}{kN}.
:::

::: solution exr:jump-force
Giả sử khối lượng là \qty{70}{kg}, độ hạ người khi khuỵu là \qty{0.40}{m}, và khối tâm lên cao thêm \qty{0.40}{m} sau khi chân rời sàn. Lúc rời sàn, tốc độ là $v = \sqrt{2gh} = \sqrt{2 \times \const[3]{g_n} \times \qty{0.40}{m}} = \qty{2.8}{m/s}$. Trong lúc đạp sàn, khối tâm tăng tốc từ 0 lên \qty{2.8}{m/s} trên quãng đường \qty{0.40}{m}, nên gia tốc trung bình của nó là $v^2/(2d) = \qty{9.8}{m/s^2}$ hướng lên. Định luật 2 Newton cho cơ thể, với trọng lực hướng xuống và lực của sàn hướng lên, cho $F = m(g + a) = 70 \times 19{,}6 = \qty{1.4}{kN}$, bằng hai lần trọng lượng. Khuỵu nông hơn thì lực lớn hơn với cùng độ cao nhảy.
:::

::: answer exr:book-pairs
(a) \qty{16.8}{N}. (b) Ba cặp: quyển sách kéo Trái Đất lên với \qty{11.8}{N}, quyển sách đẩy bàn tay lên với \qty{5.0}{N}, và quyển sách ép mặt bàn xuống với \qty{16.8}{N}.
:::

::: solution exr:book-pairs
(a) Ba vật tác dụng lên quyển sách: Trái Đất (trọng lực, $\qty{1.2}{kg} \times \const[3]{g_n} = \qty{11.8}{N}$ hướng xuống), bàn tay (\qty{5.0}{N} hướng xuống) và mặt bàn (phản lực pháp tuyến $F_N$ hướng lên). Quyển sách không có gia tốc, nên $F_N = 11{,}8 + 5{,}0 = \qty{16.8}{N}$. (b) Lực cặp với mỗi lực tác dụng lên vật đã tác dụng lực đó. Trọng lực cặp với lực hút của quyển sách lên Trái Đất, \qty{11.8}{N} hướng lên. Lực ấn của bàn tay cặp với lực đẩy của quyển sách lên bàn tay, \qty{5.0}{N} hướng lên. Phản lực pháp tuyến cặp với lực ép của quyển sách lên mặt bàn, \qty{16.8}{N} hướng xuống.
:::

::: answer exr:three-blocks
(a) \qty{2.0}{m/s^2}; sợi dây giữa khối \qty{1.0}{kg} và khối \qty{2.0}{kg} có lực căng \qty{2.0}{N}, và sợi dây giữa khối \qty{2.0}{kg} và khối \qty{3.0}{kg} có lực căng \qty{6.0}{N}. (b) \qty{10}{N} và \qty{6.0}{N}.
:::

::: solution exr:three-blocks
(a) Cả hệ có khối lượng \qty{6.0}{kg} và một ngoại lực nằm ngang, nên $a = 12/6{,}0 = \qty{2.0}{m/s^2}$. Giản đồ lực của khối \qty{1.0}{kg} có một lực nằm ngang là lực của sợi dây thứ nhất, nên $F_{T1} = 1{,}0 \times 2{,}0 = \qty{2.0}{N}$. Sợi dây thứ hai kéo khối \qty{1.0}{kg} và khối \qty{2.0}{kg}, nên $F_{T2} = 3{,}0 \times 2{,}0 = \qty{6.0}{N}$. Kiểm tra với khối \qty{3.0}{kg}: $12 - 6{,}0 = 3{,}0 \times 2{,}0$. (b) Gia tốc vẫn như cũ. Bây giờ sợi dây thứ nhất kéo khối \qty{2.0}{kg} và khối \qty{3.0}{kg}: $F_{T1} = 5{,}0 \times 2{,}0 = \qty{10}{N}$. Sợi dây thứ hai kéo khối \qty{3.0}{kg}: $F_{T2} = \qty{6.0}{N}$. Sợi dây gần bàn tay kéo nhiều khối lượng hơn, nên lực căng của nó lớn hơn.
:::

::: answer exr:atwood-rider
(a) \qty{0.467}{m/s^2} và \qty{10.28}{N}. (b) \qty{0.934}{N}. (c) \qty{0.61}{m/s}; sau vòng chặn, các vật chuyển động với tốc độ không đổi.
:::

::: solution exr:atwood-rider
(a) Theo @eq:atwood-a với $m_1 = \qty{1.0}{kg}$ và $m_2 = \qty{1.10}{kg}$, $a = (0.10/2.10) \times \const[3]{g_n} = \qty{0.467}{m/s^2}$. Vật bên trái cho $F_T = m_1(g + a) = 1{,}0 \times 10{,}28 = \qty{10.28}{N}$. (b) Gia trọng chịu trọng lực \qty{0.981}{N} hướng xuống và lực đẩy $N$ của vật hướng lên, và nó đi xuống với gia tốc $a$: $0{,}981 - N = 0{,}10 \times 0{,}467$, nên $N = \qty{0.934}{N}$. (c) $v = \sqrt{2ad} = \sqrt{2 \times 0{,}467 \times 0{,}40} = \qty{0.61}{m/s}$. Sau đó hai vật có khối lượng bằng nhau, hợp lực lên mỗi vật bằng không, và theo định luật 1 chúng tiếp tục chuyển động với \qty{0.61}{m/s}. Atwood đã dùng cách này để kiểm tra định luật 1 và để đo tốc độ.
:::

::: answer exr:atwood-table
$a = m_2g/(m_1 + m_2)$ và $F_T = m_1m_2g/(m_1 + m_2)$; với câu (d), \qty{1.96}{m/s^2} và \qty{3.92}{N}.
:::

::: solution exr:atwood-table
(a) Với $m_1$: trọng lực và phản lực pháp tuyến triệt tiêu nhau, và lực căng $F_T$ kéo nó về phía ròng rọc. Với $m_2$: $F_T$ hướng lên và $m_2g$ hướng xuống. Dây không giãn, nên hai gia tốc có cùng độ lớn $a$: $m_1$ hướng về phía mép bàn và $m_2$ hướng xuống. (b) $F_T = m_1a$ và $m_2g - F_T = m_2a$. Cộng hai phương trình: $m_2 g = (m_1 + m_2)a$. Sau đó $F_T = m_1a$. (c) Với $m_1 = 0$, $a = g$ và $F_T = 0$: $m_2$ rơi tự do. Với $m_2 = 0$, $a = 0$: không có gì kéo. Với $m_1 \gg m_2$, $a \approx (m_2/m_1)g$ nhỏ và $F_T \approx m_2g$: vật treo gần như không chuyển động và dây giữ trọng lượng của nó. (d) $a = 0.50 \times \const[3]{g_n}/2.50 = \qty{1.96}{m/s^2}$ và $F_T = 2{,}0 \times 1{,}96 = \qty{3.92}{N}$.
:::

::: answer exr:chain-table
$y = y_0\cosh(t\sqrt{g/L})$; sợi xích rời bàn sau \qty{0.73}{s} với tốc độ \qty{3.1}{m/s}.
:::

::: hint exr:chain-table
Coi cả sợi xích là một vật khối lượng $m$. Mọi mắt xích chuyển động với cùng tốc độ. Phần nằm trên bàn có trọng lượng được mặt bàn cân bằng. Lực căng tại mép bàn là một nội lực. Vì vậy hợp lực dọc theo sợi xích là trọng lượng của phần buông thõng, $(y/L)mg$. Thử $y = A\cosh(\omega t) + B\sinh(\omega t)$.
:::

::: solution exr:chain-table
(a) Định luật 2 dọc theo sợi xích cho $m\ddot{y} = (y/L)mg$. (b) Với $\omega = \sqrt{g/L} = \qty{3.13}{s^-1}$, nghiệm thoả mãn $y(0) = y_0 = \qty{0.20}{m}$ và $\dot{y}(0) = 0$ là $y = y_0\cosh\omega t$. (c) Sợi xích rời bàn khi $y = L$: $t = \text{arcosh}(L/y_0)/\omega = \text{arcosh}(5)/3{,}13\ \mathrm{s} = \qty{0.73}{s}$. Khi đó $\dot{y} = y_0\omega\sinh\omega t = \omega\sqrt{L^2 - y_0^2} = 3{,}13 \times 0{,}98\ \mathrm{m/s} = \qty{3.1}{m/s}$.
:::

::: answer exr:quadratic-drag
$v = v_0/(1 + t/T)$ và $x = (m/b)\ln(1 + t/T)$ với $T = m/(bv_0) = \qty{40}{s}$; tốc độ giảm một nửa sau \qty{40}{s} và \qty{277}{m}; người đi xe không bao giờ dừng lại, và quãng đường không có giới hạn.
:::

::: hint exr:quadratic-drag
Tách biến: $\mathrm{d}v/v^2 = -(b/m)\,\mathrm{d}t$. Đặt hằng số thời gian $T = m/(bv_0)$. Lấy tích phân $v(t)$ thêm một lần để có $x(t)$.
:::

::: solution exr:quadratic-drag
(a) Lấy tích phân được $1/v - 1/v_0 = bt/m$, nên $v = v_0/(1 + t/T)$. Sau đó $x = \int_0^t v\,\mathrm{d}t' = v_0T\ln(1 + t/T) = (m/b)\ln(1 + t/T)$. (b) $T = 80/(0{,}20 \times 10)\ \mathrm{s} = \qty{40}{s}$. Tại $t = T$, $v = \qty{5.0}{m/s}$ và $x = 400\ln 2\ \mathrm{m} = \qty{277}{m}$. (c) $v$ không bao giờ bằng không, và $x$ tăng không giới hạn, nhưng chỉ tăng như một hàm lôgarit. Khi xe chạy theo quán tính trong thực tế, ma sát lăn của lốp xe, vốn không giảm theo tốc độ, làm xe dừng lại.
:::

::: answer exr:euler-midpoint
(a) \qty{6.51}{m/s} so với \qty{6.32}{m/s}. (b) Euler cần $\Delta t = \qty{0.00625}{s}$, và phương pháp điểm giữa cần $\Delta t = \qty{0.1}{s}$. (c) Euler 320 lần, phương pháp điểm giữa 40 lần.
:::

::: solution exr:euler-midpoint
(a) Mỗi bước Euler nhân $10 - v$ với $0{,}9$, nên $v_{10} = 10(1 - 0{,}9^{10}) = \qty{6.51}{m/s}$. Giá trị chính xác là $10(1 - e^{-1}) = \qty{6.32}{m/s}$, nên Euler cao hơn 3 phần trăm. (b) Các sai số Euler tại \qty{2.0}{s} là 0,138, 0,068, 0,034, 0,017 và \qty{0.0085}{m/s} với $\Delta t$ = 0,1, 0,05, 0,025, 0,0125 và \qty{0.00625}{s}. Sai số điểm giữa là \qty{0.0049}{m/s} tại $\Delta t = \qty{0.1}{s}$, và \qty{0.021}{m/s} tại \qty{0.2}{s}. (c) Euler thực hiện 320 bước, mỗi bước tính lực một lần. Phương pháp điểm giữa thực hiện 20 bước, mỗi bước tính lực hai lần. Với sai số nhỏ hơn, khoảng cách này còn tăng, vì sai số Euler giảm theo $\Delta t$ còn sai số điểm giữa giảm theo $(\Delta t)^2$.
:::

::: answer exr:bolt-splits
(a) \qty{10.0}{m/s} và \qty{11.1}{m/s}. (b) \qty{1.17}{m/s^2}, nên \qty{1.17}{N/kg}. (c) Mô hình cho \qty{1.1}{N/kg}, nhỏ hơn khoảng 6 phần trăm. (d) Khoảng \qty{0.6}{m/s^2}, bằng một nửa giá trị.
:::

::: solution exr:bolt-splits
(a) Hai đoạn mất $2{,}88 - 1{,}88 = \qty{1.00}{s}$ và $3{,}78 - 2{,}88 = \qty{0.90}{s}$. Tốc độ trung bình là $\qty{10}{m}/\qty{1.00}{s} = \qty{10.0}{m/s}$ và $\qty{10}{m}/\qty{0.90}{s} = \qty{11.1}{m/s}$.

(b) Tính từ lúc bắt đầu chuyển động, các thời điểm giữa là $(1{,}88 + 2{,}88)/2 - 0{,}146 = \qty{2.234}{s}$ và $(2{,}88 + 3{,}78)/2 - 0{,}146 = \qty{3.184}{s}$, cách nhau \qty{0.95}{s}. Gia tốc trung bình là $(11{,}11 - 10{,}00)\ \text{m/s} / \qty{0.95}{s} = \qty{1.17}{m/s^2}$. Theo định luật thứ hai, hợp lực trên mỗi kilôgam là \qty{1.17}{N/kg}.

(c) Tại thời điểm nằm giữa hai thời điểm giữa, $t = \qty{2.71}{s}$, mô hình cho $(12{,}21/1{,}24)\ \text{m/s}^2 \times e^{-2{,}71/1{,}24} = \qty{1.1}{N/kg}$. Giá trị của (b) lớn hơn khoảng 6 phần trăm.

(d) Kết quả của (b) là $a = [10/(t_{30} - t_{20}) - 10/(t_{20} - t_{10})] / [(t_{30} - t_{10})/2]$, với quãng đường tính bằng mét. Một thay đổi \qty{0.02}{s} của $t_{10}$, $t_{20}$ hoặc $t_{30}$ làm $a$ thay đổi 0,20, 0,47 hoặc \qty{0.27}{m/s^2}. Ba sai số này độc lập, nên chúng cộng theo bình phương thành \qty{0.58}{m/s^2}. Vậy $a = \qty{1.2}{m/s^2} \pm \qty{0.6}{m/s^2}$, và độ bất định bằng một nửa giá trị. Gia tốc tính từ thời gian từng đoạn là hiệu của các hiệu, và điều này làm các sai số nhỏ của thời gian trở nên lớn. Phép khớp của @ex:sprinter dùng cả mười thời gian cùng lúc, và cho lực lúc xuất phát với độ chính xác 1,4 phần trăm.
:::

::: answer exr:tow-rope
Lực kéo khoảng \qty{3.5}{kN}, nên dây chịu được nếu khởi động êm. Một cú giật trên dây chùng có thể cho một lực lớn hơn \qty{5}{kN} nhiều lần.
:::

::: solution exr:tow-rope
Giản đồ lực của ô tô có trọng lực, phản lực pháp tuyến của mặt đường, ma sát lăn (hướng xuống dốc) và lực kéo của dây (hướng lên dốc). Chọn trục $x$ hướng lên dốc. Gia tốc là $1{,}4/3 = \qty{0.47}{m/s^2}$. Theo trục $x$: $F_T - mg\sin 10^\circ - 0{,}015\,mg\cos 10^\circ = ma$. Ba số hạng là \qty{2.56}{kN}, \qty{0.22}{kN} và \qty{0.70}{kN}, nên $F_T = \qty{3.5}{kN}$, khoảng 70 phần trăm giới hạn chịu lực của dây. Người lái xe kéo phải khởi động khi dây đã căng. Nếu dây chùng và xe kéo đang chạy \qty{1}{m/s} lúc dây căng ra, dây phải truyền cho ô tô tốc độ này trong vài xentimét mà nó giãn ra. Với \qty{5}{cm}, gia tốc trung bình là $v^2/(2d) = \qty{10}{m/s^2}$, và cần một lực khoảng \qty{15}{kN}.
:::

::: answer exr:cart-lab-predict
(a) $\qty{3.18}{m/s^2} \pm \qty{0.06}{m/s^2}$. (b) Độ bất định của $M$: \qty{0.055}{m/s^2}, so với \qty{0.025}{m/s^2} từ $F_f$. (c) \qty{2.65}{N}, nhỏ hơn trọng lượng \qty{3.92}{N}.
:::

::: solution exr:cart-lab-predict
(a) Theo @eq:lab-cart, $a = (m_h g - F_f)/M = (\qty{0.400}{kg} \times \const[3]{g_n} - \qty{0.09}{N}) / \qty{1.207}{kg} = \qty{3.834}{N} / \qty{1.207}{kg} = \qty{3.18}{m/s^2}$.

(b) Độ bất định của $M$ bằng 1,7 phần trăm của $M$, và nó cho $3{,}18 \times 0{,}017 = \qty{0.055}{m/s^2}$. Độ bất định của $F_f$ cho $\qty{0.03}{N} / \qty{1.207}{kg} = \qty{0.025}{m/s^2}$. Cộng theo bình phương, hai độ bất định cho \qty{0.06}{m/s^2}, và phần lớn đến từ $M$. Hai kết quả của phép khớp không độc lập: một phép khớp có đường thẳng dốc hơn cũng có tung độ gốc thấp hơn. Khi tính đến tương quan này, phép khớp cho \qty{0.035}{m/s^2}. Dự đoán cũng nằm ngoài khoảng số liệu, vốn dừng ở \qty{0.300}{kg}, nên nó kiểm tra đường thẳng.

(c) Định luật 2 cho túi, với trục hướng xuống, là $m_h g - F_T = m_h a$. Vậy $F_T = m_h (g - a) = \qty{0.400}{kg} \times (\const[3]{g_n} - \qty{3.18}{m/s^2}) = \qty{2.65}{N}$. Trọng lượng của túi là \qty{3.92}{N}. Lực căng nhỏ hơn, vì túi có gia tốc hướng xuống: nếu $F_T$ bằng trọng lượng của nó, hợp lực lên túi sẽ bằng không.
:::
