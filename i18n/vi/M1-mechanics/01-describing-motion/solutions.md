---
title: Lời giải
source: content/M1-mechanics/01-describing-motion/solutions.md
source_hash: "2feab2e0"
translator: agent:m1ch01
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:position-and-time
1. Ở hình (a), ô tô kết thúc tại $x = 50\ \mathrm{m}$ và độ dịch chuyển của nó là $50\ \mathrm{m} - 30\ \mathrm{m} = 20\ \mathrm{m}$. Ở hình (b), nó kết thúc tại $x = 0$ và độ dịch chuyển là $0 - (-20\ \mathrm{m}) = 20\ \mathrm{m}$. Các vị trí phụ thuộc vào gốc tọa độ; độ dịch chuyển thì không.
2. Độ dịch chuyển bằng không, vì cô kết thúc ở nơi xuất phát. Quãng đường đi được là $4 \times 50\ \mathrm{m} = 200\ \mathrm{m}$.
3. 50 m đầu mất 5,47 s tính từ tiếng súng, hay $5{,}47\ \mathrm{s} - 0{,}146\ \mathrm{s} = 5{,}32\ \mathrm{s}$ tính từ lúc anh bắt đầu chuyển động. 50 m sau mất $9{,}58\ \mathrm{s} - 5{,}47\ \mathrm{s} = 4{,}11\ \mathrm{s}$.
4. $1/60\ \mathrm{s} = 0{,}0167\ \mathrm{s}$, tức 16,7 ms.
:::

::: answer chk:velocity
1. Độ dịch chuyển là $30\ \mathrm{km} - 10\ \mathrm{km} = 20\ \mathrm{km}$ về phía bắc trong 0,5 h, nên vận tốc trung bình là $+40\ \mathrm{km/h}$, hướng về phía bắc. Quãng đường đi được là 40 km, nên tốc độ trung bình là 80 km/h.
2. $v = \mathrm{d}x/\mathrm{d}t = 4 - 2t$, tính bằng m/s. Lúc 1 s, $v = 2\ \mathrm{m/s}$; lúc 3 s, $v = -2\ \mathrm{m/s}$. Chất điểm đứng yên tại $t = 2\ \mathrm{s}$, khi nó quay đầu tại $x = 4\ \mathrm{m}$.
3. $50\ \mathrm{m} / (9{,}58\ \mathrm{s} - 5{,}47\ \mathrm{s}) = 50\ \mathrm{m} / 4{,}11\ \mathrm{s} = 12{,}2\ \mathrm{m/s}$. Sai số 0,028 s trên 4,11 s là 0,7 phần trăm, tức 0,08 m/s.
4. $[d(0{,}40\ \mathrm{s}) - d(0{,}20\ \mathrm{s})] / 0{,}20\ \mathrm{s} = (0{,}7848\ \mathrm{m} - 0{,}1962\ \mathrm{m}) / 0{,}20\ \mathrm{s} = 2{,}943\ \mathrm{m/s}$. Đây đúng là vận tốc $g t$. Giá trị trung bình về phía trước với cùng $\Delta t$, 3,43 m/s, lớn hơn 17 phần trăm.
:::

::: answer chk:acceleration
1. $\bar a = (18\ \mathrm{m/s} - 30\ \mathrm{m/s}) / 40\ \mathrm{s} = -0{,}30\ \mathrm{m/s^2}$. Dấu âm vì đoàn tàu chuyển động về phía $x$ dương và chậm dần.
2. $v = 4 - 2t$ và $a = \mathrm{d}v/\mathrm{d}t = -2\ \mathrm{m/s^2}$ tại mọi thời điểm. Lúc 3 s, $v = -2\ \mathrm{m/s}$ cùng dấu với $a$, nên chất điểm nhanh dần khi chuyển động về phía $x$ âm.
3. Đặt $t_n = t_0 + n\,\Delta t$. Khi đó $t_{n+1}^2 - 2t_n^2 + t_{n-1}^2 = (t_n + \Delta t)^2 - 2t_n^2 + (t_n - \Delta t)^2 = 2\,\Delta t^2$, vì các số hạng chứa $t_n \Delta t$ triệt tiêu nhau. Vậy $d_{n+1} - 2d_n + d_{n-1} = \tfrac12 g \times 2\,\Delta t^2 = g\,\Delta t^2$, và sai phân bậc hai chia cho $\Delta t^2$ bằng $g$.
4. $g\,\Delta t^2 = 9{,}81\ \mathrm{m/s^2} \times (0{,}10\ \mathrm{s})^2 = 0{,}098\ \mathrm{m}$, khoảng 9,8 cm.
:::

::: answer chk:motion-from-acceleration
1. $v = \int_0^t 6t'\,\mathrm{d}t' = 3t^2$ và $x = \int_0^t 3t'^2\,\mathrm{d}t' = t^3$, tính bằng m/s và m. Lúc 2 s, $v = 12\ \mathrm{m/s}$ và $x = 8\ \mathrm{m}$.
2. Đoàn tàu dừng sau $20\ \mathrm{m/s} / 0{,}50\ \mathrm{m/s^2} = 40\ \mathrm{s}$. Với $v = 0$ trong @eq:const-a-speed, nó đi được $(20\ \mathrm{m/s})^2 / (2 \times 0{,}50\ \mathrm{m/s^2}) = 400\ \mathrm{m}$.
3. Đồ thị đi lên theo một đường thẳng từ 0 đến 6 m/s trong 3 s, giữ ở 6 m/s đến 7 s, rồi đi xuống theo một đường thẳng về 0 lúc 9 s. Diện tích dưới đồ thị là $\tfrac12 \times 3\ \mathrm{s} \times 6\ \mathrm{m/s} + 4\ \mathrm{s} \times 6\ \mathrm{m/s} + \tfrac12 \times 2\ \mathrm{s} \times 6\ \mathrm{m/s} = 9\ \mathrm{m} + 24\ \mathrm{m} + 6\ \mathrm{m} = 39\ \mathrm{m}$.
4. Chia @eq:const-a-position cho $t$: $(x - x_0)/t = v_0 + \tfrac12 a t$. Với $a t = v - v_0$ từ @eq:const-a-velocity, biểu thức này bằng $v_0 + \tfrac12 (v - v_0) = \tfrac12 (v_0 + v)$.
:::

::: answer chk:free-fall
1. $d = \tfrac12 g t^2 = \tfrac12 \times 9{,}81\ \mathrm{m/s^2} \times (2{,}0\ \mathrm{s})^2 = 19{,}6\ \mathrm{m}$, khoảng 20 m. Độ sâu thật nhỏ hơn, vì một phần của 2,0 s là thời gian âm thanh đi lên. Với tốc độ âm thanh 343 m/s, hòn đá rơi trong 1,95 s, và độ sâu khoảng 18,6 m.
2. Quả bóng lên đến điểm cao nhất sau $8{,}0/9{,}81\ \mathrm{s} = 0{,}82\ \mathrm{s}$. Điểm cao nhất ở trên bàn tay $(8{,}0\ \mathrm{m/s})^2 / (2 \times 9{,}81\ \mathrm{m/s^2}) = 3{,}3\ \mathrm{m}$.
3. $g = 2H/t^2 = 1{,}200\ \mathrm{m} / (0{,}348\ \mathrm{s})^2 = 9{,}909\ \mathrm{m/s^2}$. Độ bất định tương đối là $2 \times 0{,}005/0{,}348 = 2{,}9$ phần trăm, và độ cao hầu như không thêm gì. Vậy $\delta g = 0{,}28\ \mathrm{m/s^2}$, và $g = 9{,}9 \pm 0{,}3\ \mathrm{m/s^2}$.
4. Tốc độ có thứ nguyên $\mathrm{L\,T^{-1}}$. Tích $g h$ có thứ nguyên $\mathrm{L^2\,T^{-2}}$, nên $\sqrt{gh}$ là một tốc độ, và khối lượng không thể có mặt. Phương trình thứ ba của @eq:free-fall-equations với $v_{0y} = 0$ cho $v_y^2 = 2gh$, nên $C = \sqrt2$.
:::

::: answer chk:sensor-data
1. $20\ \mathrm{ms} \times 400\ \mathrm{s^{-1}} = 8$ mẫu.
2. $\sigma_v = \sqrt2 \times 1\ \mathrm{mm} \times 60\ \mathrm{s^{-1}} = 0{,}085\ \mathrm{m/s}$.
3. Vận tốc sai $0{,}02\ \mathrm{m/s^2} \times 30\ \mathrm{s} = 0{,}6\ \mathrm{m/s}$. Vị trí sai $\tfrac12 \times 0{,}02\ \mathrm{m/s^2} \times (30\ \mathrm{s})^2 = 9\ \mathrm{m}$.
4. $\tfrac12 (0 + 1{,}0) \times 0{,}50 + \tfrac12 (1{,}0 + 2{,}0) \times 0{,}50 = 0{,}25 + 0{,}75 = 1{,}0\ \mathrm{m/s}$. Các mẫu nằm trên một đường thẳng, nên ở đây quy tắc cho kết quả chính xác.
:::

## Bài tập

::: answer exr:cyclist-graph
$+5{,}0\ \mathrm{m/s}$, $0$ và $-5{,}0\ \mathrm{m/s}$; độ dịch chuyển 900 m; quãng đường 1500 m; vận tốc trung bình $2{,}1\ \mathrm{m/s}$ trong 7 phút của chuyến đi.
:::

::: solution exr:cyclist-graph
Mỗi vận tốc là độ dốc của một đoạn thẳng trên đồ thị. Đoạn đầu cho $1200\ \mathrm{m} / 240\ \mathrm{s} = 5{,}0\ \mathrm{m/s}$. Trong lúc chờ, độ dốc bằng không. Đoạn thứ ba cho $-300\ \mathrm{m} / 60\ \mathrm{s} = -5{,}0\ \mathrm{m/s}$; dấu trừ cho biết bạn ấy đạp xe quay lại. Chuyến đi kết thúc lúc 7 phút tại $x = 900\ \mathrm{m}$, nên độ dịch chuyển là 900 m. Quãng đường là $1200\ \mathrm{m} + 300\ \mathrm{m} = 1500\ \mathrm{m}$. Vận tốc trung bình là $900\ \mathrm{m} / 420\ \mathrm{s} = 2{,}1\ \mathrm{m/s}$, nhỏ hơn tốc độ đạp xe của bạn ấy vì có lúc chờ và đoạn quay lại.
:::

::: answer exr:stopping-distance-wet
40,8 m trên đường ướt, so với 30,4 m trên đường khô.
:::

::: solution exr:stopping-distance-wet
Tốc độ là $50\ \mathrm{km/h} = 13{,}9\ \mathrm{m/s}$. Trong thời gian phản ứng, ô tô đi được $13{,}9\ \mathrm{m/s} \times 1{,}2\ \mathrm{s} = 16{,}7\ \mathrm{m}$. Quãng đường phanh suy ra từ $v^2 = v_0^2 + 2a(x - x_0)$ với $v = 0$: $v_0^2 / (2 \times 4{,}0\ \mathrm{m/s^2}) = 24{,}1\ \mathrm{m}$. Tổng cộng là 40,8 m. Trên đường khô, quãng đường phanh là $v_0^2 / (2 \times 7{,}0\ \mathrm{m/s^2}) = 13{,}8\ \mathrm{m}$, và tổng cộng là $16{,}67\ \mathrm{m} + 13{,}78\ \mathrm{m} = 30{,}4\ \mathrm{m}$. Quãng đường phản ứng không đổi; quãng đường phanh tăng theo $1/\lvert a \rvert$.
:::

::: answer exr:integrate-6t
$v = 3t^2 - 3$ và $x = t^3 - 3t$, theo đơn vị SI. Hạt đổi chiều tại $t = 1\ \mathrm{s}$, ở $x = -2\ \mathrm{m}$.
:::

::: solution exr:integrate-6t
Lấy tích phân một lần: $v(t) = -3 + \int_0^t 6t'\,\mathrm{d}t' = 3t^2 - 3$. Lấy tích phân lần nữa: $x(t) = \int_0^t (3t'^2 - 3)\,\mathrm{d}t' = t^3 - 3t$. Kiểm tra: $\mathrm{d}x/\mathrm{d}t = 3t^2 - 3$ và $\mathrm{d}v/\mathrm{d}t = 6t$. Hạt đổi chiều khi $v = 0$, tức là $t^2 = 1$ và $t = 1\ \mathrm{s}$. Khi đó $x = 1 - 3 = -2\ \mathrm{m}$. Trước 1 s hạt chuyển động theo chiều âm của $x$; sau 1 s nó chuyển động theo chiều dương của $x$.
:::

::: answer exr:dimensions
(a) và (d) không thể đúng. (b), (c) và (e) có thứ nguyên đúng, nhưng (e) sai một thừa số 2. Thứ nguyên có thể chỉ ra rằng một công thức sai, nhưng không chứng tỏ được rằng nó đúng.
:::

::: solution exr:dimensions
Kí hiệu L là độ dài và T là thời gian. (a) $v t^2$ có thứ nguyên $\mathrm{L\,T^{-1}} \cdot \mathrm{T^2} = \mathrm{L\,T}$, không phải L. (b) Cả hai vế đều có thứ nguyên $\mathrm{L^2\,T^{-2}}$. (c) $x/a$ có thứ nguyên $\mathrm{L} / (\mathrm{L\,T^{-2}}) = \mathrm{T^2}$, và căn của nó là một thời gian. (d) $a x$ có thứ nguyên $\mathrm{L^2\,T^{-2}}$, không phải $\mathrm{L\,T^{-1}}$. (e) $v^2/a$ có thứ nguyên $\mathrm{L^2\,T^{-2}} / (\mathrm{L\,T^{-2}}) = \mathrm{L}$. Quãng đường thật để dừng từ tốc độ $v$ với gia tốc hãm không đổi $a$ là $v^2/2a$, nên (e) có thứ nguyên đúng nhưng hệ số sai. Thứ nguyên không thấy được một hệ số thuần số.
:::

::: answer exr:eyes-off-the-road
Khoảng 60 m nếu mắt rời mặt đường 2 s; từ 30 m đến 110 m nếu thời gian đó từ 1 s đến 4 s.
:::

::: solution exr:eyes-off-the-road
Số liệu đầu vào: 100 km/h là 28 m/s, và đọc một tin nhắn ngắn mất khoảng 2 s, trong khoảng từ 1 s đến 4 s. Ô tô chuyển động với vận tốc không đổi, nên quãng đường là $28\ \mathrm{m/s} \times 2\ \mathrm{s} \approx 56\ \mathrm{m}$, tức khoảng 60 m với một chữ số có nghĩa. Đó là nửa chiều dài một sân bóng đá, đi qua mà không nhìn đường.
:::

::: answer exr:bolt-ends
7,3 m/s trên 20 m đầu tiên và 12,0 m/s trên 20 m cuối cùng.
:::

::: solution exr:bolt-ends
Chuyển động của anh bắt đầu 0,146 s sau tiếng súng. 20 m đầu tiên mất $2{,}88\ \mathrm{s} - 0{,}146\ \mathrm{s} = 2{,}73\ \mathrm{s}$, nên $\bar v = 20\ \mathrm{m} / 2{,}73\ \mathrm{s} = 7{,}3\ \mathrm{m/s}$. 20 m cuối cùng mất $9{,}58\ \mathrm{s} - 7{,}92\ \mathrm{s} = 1{,}66\ \mathrm{s}$, nên $\bar v = 12{,}0\ \mathrm{m/s}$. Lúc xuất phát anh tăng tốc từ trạng thái nghỉ, nên vận tốc trung bình trên 20 m đầu nhỏ hơn nhiều so với tốc độ của anh tại mốc 20 m. Ở cuối cuộc chạy anh chạy gần với tốc độ lớn nhất. Thời gian phản ứng không thuộc chuyển động của anh, nên không tính vào khoảng đầu tiên.
:::

::: answer exr:balcony-throw
Quả bóng chạm đất 3,04 s sau khi ném, với tốc độ 19,9 m/s. Điểm cao nhất ở độ cao 20,1 m, tại thời điểm 1,02 s.
:::

::: solution exr:balcony-throw
Với $y_0 = 15\ \mathrm{m}$, $v_0 = 10\ \mathrm{m/s}$ và $a = -g$: $y = 15 + 10t - 4{,}905t^2$. Đặt $y = 0$ và giải phương trình bậc hai: $t = (10 + \sqrt{100 + 2 \times 9{,}81 \times 15})/9{,}81\ \mathrm{s} = (10 + 19{,}86)/9{,}81\ \mathrm{s} = 3{,}04\ \mathrm{s}$. Nghiệm còn lại âm và không có ý nghĩa ở đây. Tốc độ suy ra từ $v^2 = v_0^2 + 2a(y - y_0) = 100 + 2 \times 9{,}81 \times 15 = 394$, nên $\lvert v \rvert = 19{,}9\ \mathrm{m/s}$. Đồ thị $y$-$t$ là một parabol có đỉnh tại $t = 10/9{,}81\ \mathrm{s} = 1{,}02\ \mathrm{s}$ và $y = 15 + 100/19{,}62 = 20{,}1\ \mathrm{m}$. Đồ thị $v$-$t$ là một đường thẳng đi từ $+10$ đến $-19{,}9\ \mathrm{m/s}$ với độ dốc $-g$.
:::

::: answer exr:two-trains
Hai tàu gặp nhau 272,5 s sau khi tàu A rời ga, cách P 6,81 km.
:::

::: solution exr:two-trains
Chọn $t = 0$ khi tàu A rời P, và trục $x$ từ P hướng về Q. Khi đó $x_A = 25t$, và với $t \ge 60\ \mathrm{s}$, $x_B = 10\,000 - 15(t - 60)$, tính bằng mét và giây. Hai tàu gặp nhau khi $x_A = x_B$: $25t = 10\,900 - 15t$, nên $t = 272{,}5\ \mathrm{s}$ và $x = 6812\ \mathrm{m}$. Trên đồ thị $x$-$t$, tàu A là một đường thẳng đi lên từ gốc tọa độ với độ dốc 25 m/s. Tàu B nằm ngang tại 10 km đến 60 s rồi đi xuống với độ dốc $-15\ \mathrm{m/s}$. Giao điểm của hai đường là chỗ gặp nhau.
:::

::: answer exr:lift-record
Tốc độ lớn nhất là 2,0 m/s và thang máy đi lên 25 m.
:::

::: solution exr:lift-record
Diện tích dưới đồ thị $a$-$t$ đến 2,5 s là $0{,}80 \times 2{,}5 = 2{,}0\ \mathrm{m/s}$, nên thang máy đạt 2,0 m/s. Trong 2,5 s cuối, cùng diện tích đó bị trừ đi, và thang máy dừng lại. Đồ thị $v$-$t$ là một hình thang: đi lên trong 2,5 s, nằm ngang trong 10 s, đi xuống trong 2,5 s. Độ cao bằng diện tích của nó: $\tfrac12 \times 2{,}5 \times 2{,}0 + 10 \times 2{,}0 + \tfrac12 \times 2{,}5 \times 2{,}0 = 2{,}5 + 20 + 2{,}5 = 25\ \mathrm{m}$. Đồ thị $y$-$t$ cong lên trong 2,5 s, đi lên theo đường thẳng trong 10 s rồi cong xuống đến một đoạn nằm ngang ở cuối.
:::

::: answer exr:ruler-drop
(a) 0,19 s. (b) Tại 4,9 cm, 11,0 cm và 19,6 cm. (c) Quãng đường tăng theo bình phương của thời gian.
:::

::: solution exr:ruler-drop
Thước rơi tự do từ trạng thái nghỉ, nên $d = \tfrac12 g t^2$ và $t = \sqrt{2d/g}$. (a) $t = \sqrt{2 \times 0{,}18/9{,}81}\ \mathrm{s} = 0{,}19\ \mathrm{s}$. (b) $d = \tfrac12 g t^2$ cho 4,9 cm với 0,10 s, 11,0 cm với 0,15 s và 19,6 cm với 0,20 s. (c) Thước nhanh dần, nên mỗi 0,05 s thêm vào ứng với một đoạn dài hơn đoạn trước. Thời gian phản ứng gần 0,2 s là thường gặp; một cây thước dài 30 cm đo được đến 0,25 s.
:::

::: answer exr:central-difference-exact
Sai phân trung tâm bằng $v_0 + a t = v(t)$; sai phân tiến bằng $v(t) + \tfrac12 a\,\Delta t$, tức là vận tốc chính xác tại $t + \tfrac12 \Delta t$.
:::

::: solution exr:central-difference-exact
$x(t + \Delta t) - x(t - \Delta t) = v_0 \cdot 2\Delta t + \tfrac12 a [(t + \Delta t)^2 - (t - \Delta t)^2] = 2 v_0 \Delta t + 2 a t\,\Delta t$. Chia cho $2\Delta t$: $v_0 + a t$, bằng $v(t)$ với mọi $\Delta t$. Với sai phân tiến, $x(t + \Delta t) - x(t) = v_0 \Delta t + \tfrac12 a (2t\,\Delta t + \Delta t^2)$, và chia cho $\Delta t$ được $v_0 + a t + \tfrac12 a\,\Delta t = v(t) + \tfrac12 a\,\Delta t$. Vì $v(t + \tfrac12\Delta t) = v_0 + a t + \tfrac12 a\,\Delta t$, sai phân tiến là vận tốc chính xác tại điểm giữa của bước.
:::

::: answer exr:galileo-odd
(a) 33, 97, 168, 228, 298, 368, 428, 484; chia cho 33: 1,0; 2,9; 5,1; 6,9; 9,0; 11,2; 13,0; 14,7, gần với 1, 3, 5, ..., 15. (b) 33,0; 32,5; 33,1; 32,9; 33,0; 33,1; 33,1; 32,9. (c) Quãng đường tính từ trạng thái nghỉ tăng theo $t^2$: gia tốc không đổi.
:::

::: solution exr:galileo-odd
(a) Lấy mỗi tổng trừ đi tổng trước nó. Các tỉ số so với khoảng đầu tiên gần với các số lẻ; chênh lệch lớn nhất là 0,3 ở khoảng cuối, khoảng 2 phần trăm. (b) Tỉ số $d/n^2$ không đổi, sai khác trong vòng 2 phần trăm. (c) Với gia tốc không đổi từ trạng thái nghỉ, $d = \tfrac12 a t^2$, nên $d/n^2$ không đổi, và quãng đường trong khoảng thứ $n$ là $\tfrac12 a \Delta t^2 [n^2 - (n - 1)^2] = \tfrac12 a \Delta t^2 (2n - 1)$, tăng theo các số lẻ. Số liệu ủng hộ gia tốc không đổi trên mặt dốc. Chúng không cho được $a$ theo đơn vị SI, vì ta không biết chính xác độ dài của punto và khoảng thời gian.
:::

::: answer exr:trapezoid-program
(a) Kết quả theo quy tắc hình thang khớp với giá trị chính xác $x(10\ \mathrm{s}) = 0$ đến dưới $10^{-6}\ \mathrm{m}$. (b) Sai số là 0,50 m, đúng như $\tfrac12 \times 0{,}01 \times 10^2 = 0{,}5\ \mathrm{m}$ dự đoán.
:::

::: solution exr:trapezoid-program
Chương trình giữ $v$ và $x$ và lặp lại, với $k = 0$ đến 499 và $\Delta t = 0{,}02\ \mathrm{s}$: $v_{k+1} = v_k + \tfrac12 (a_k + a_{k+1}) \Delta t$ và $x_{k+1} = x_k + \tfrac12 (v_k + v_{k+1}) \Delta t$, bắt đầu từ $v_0 = x_0 = 0$. Một bản ghi có 50 mẫu trong mỗi chu kì rung cho sai số nhỏ hơn rất nhiều so với biên độ dao động, 10 cm. Khi có độ lệch, mỗi bước cộng thêm $0{,}01\ \mathrm{m/s^2} \times \Delta t$ vào vận tốc, nên sau 10 s vận tốc sai 0,10 m/s và vị trí sai 0,50 m. Độ lệch không triệt tiêu; dao động thì có.
:::

::: answer exr:throw-in-the-hand
Khoảng $200\ \mathrm{m/s^2}$, tức khoảng $20g$.
:::

::: solution exr:throw-in-the-hand
Mô hình: bàn tay cho quả bóng một gia tốc không đổi từ trạng thái nghỉ trên quãng $d = 1\ \mathrm{m}$. Khi đó $v^2 = 2 a d$, nên $a = v^2/2d = (20\ \mathrm{m/s})^2 / 2\ \mathrm{m} = 200\ \mathrm{m/s^2}$, gấp $200/9{,}81 \approx 20$ lần $g$. Gia tốc thật không phải là hằng số, nên giá trị đỉnh của nó lớn hơn giá trị trung bình này. Cú ném kéo dài $2d/v = 0{,}1\ \mathrm{s}$.
:::

::: answer exr:phone-on-the-floor
(a) $g = 10{,}11 \pm 0{,}13\ \mathrm{m/s^2}$. (b) Không: nó cao hơn $0{,}32\ \mathrm{m/s^2}$, bằng 2,5 lần độ bất định chuẩn. (c) Tiếng cách đến điện thoại muộn. Sau khi hiệu chỉnh, $g = 9{,}87 \pm 0{,}13\ \mathrm{m/s^2}$, khớp với giá trị tại chỗ.
:::

::: solution exr:phone-on-the-floor
(a) Đặt $X = \sqrt{H}$: 0,6325, 0,8367, 1,0000, 1,1180 và 1,2247 tính bằng $\sqrt{\mathrm{m}}$. Phép khớp bình phương tối thiểu cho $\beta = 0{,}4448 \pm 0{,}0028\ \mathrm{s/\sqrt{m}}$ và $\tau = 0{,}009 \pm 0{,}003\ \mathrm{s}$, với độ bất định lấy từ độ phân tán của năm điểm quanh đường thẳng. Khi đó $g = 2/\beta^2 = 10{,}11\ \mathrm{m/s^2}$ và $\delta g = g \times 2\,\delta\beta/\beta = 0{,}13\ \mathrm{m/s^2}$.

(b) Độ chênh lệch so với giá trị tại chỗ là $10{,}11 - 9{,}787 = 0{,}32\ \mathrm{m/s^2}$, bằng 2,5 lần độ bất định chuẩn. Một độ chênh lệch ngẫu nhiên lớn như vậy là hiếm gặp, nên nhiều khả năng có một sai số hệ thống.

(c) Điện thoại nằm trên sàn. Tiếng cách của thước phát ra ở độ cao $H$, và cần thời gian $H/(343\ \mathrm{m/s})$ để đến điện thoại. Tiếng chạm ván phát ra ngay cạnh điện thoại. Vậy đồng hồ bắt đầu muộn, và mỗi thời gian bị ngắn đi $H/(343\ \mathrm{m/s})$: 1,2 ms ở 0,4 m và 4,4 ms ở 1,5 m. Sai số này tăng theo $H$, nên nó làm đổi hệ số góc chứ không chỉ đổi tung độ gốc. Cộng $H/(343\ \mathrm{m/s})$ vào mỗi thời gian: 0,2922, 0,3820, 0,4569, 0,5116 và 0,5574 s. Phép khớp mới cho $\beta = 0{,}4501 \pm 0{,}0029\ \mathrm{s/\sqrt{m}}$, $\tau = 0{,}007\ \mathrm{s}$ và $g = 9{,}87 \pm 0{,}13\ \mathrm{m/s^2}$. Nó chênh với $9{,}787\ \mathrm{m/s^2}$ một lượng $0{,}08\ \mathrm{m/s^2}$, nhỏ hơn một độ bất định chuẩn. Khi điện thoại ở nửa độ cao, như bài thực hành yêu cầu, hai độ trễ triệt tiêu nhau.
:::

::: answer exr:mean-speed-of-a-fall
(a) $\tfrac12 v_\mathrm{f}$. (b) $\tfrac23 v_\mathrm{f}$. (c) Giá trị trung bình theo thời gian là vận tốc trung bình của @eq:average-velocity.
:::

::: hint exr:mean-speed-of-a-fall
Theo thời gian, tốc độ là $g t$, một đường thẳng. Theo độ cao, dùng tốc độ sau khi rơi được quãng $s$, $v = \sqrt{2 g s}$, rồi lấy tích phân $s^{1/2}$. Hòn đá ở tốc độ thấp lâu hơn ở tốc độ cao, nhưng trong (b) mỗi xentimét độ cao được tính như nhau.
:::

::: answer exr:best-step
Bước tốt nhất vào khoảng $m = 12$ khung hình, tức $\Delta t \approx 0{,}05\ \mathrm{s}$, với sai số căn quân phương khoảng 0,016 m/s.
:::

::: hint exr:best-step
Với sai phân trung tâm trên $\pm\Delta t$, sai số do độ cong vào khoảng $\tfrac16 \lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert \Delta t^2$ và sai số do nhiễu là $\sigma_x / (\sqrt2\,\Delta t)$. Ở đây $\lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert$ không vượt quá $A\omega^3$. Tìm chỗ tổng của chúng nhỏ nhất, rồi so sánh với chương trình.
:::

::: answer exr:window
Khoảng 2,2 m.
:::

::: hint exr:window
Vận tốc trung bình khi đi qua cửa sổ, $1{,}5\ \mathrm{m} / 0{,}20\ \mathrm{s}$, bằng vận tốc tại thời điểm giữa của 0,20 s đó, vì gia tốc không đổi. Tìm vận tốc 0,10 s sau đó, tại mép trên cửa sổ, rồi dùng $v^2 = 2 g H$.
:::
