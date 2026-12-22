---
title: Lời giải
source: content/M1-mechanics/01-describing-motion/solutions.md
source_hash: "b234206d"
translator: agent:m1ch01
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:position-and-time
1. Ở hình (a), ô tô kết thúc tại $x = \qty{50}{m}$ và độ dịch chuyển của nó là $\qty{50}{m} - \qty{30}{m} = \qty{20}{m}$. Ở hình (b), nó kết thúc tại $x = 0$ và độ dịch chuyển là $0 - (-\qty{20}{m}) = \qty{20}{m}$. Các vị trí phụ thuộc vào gốc tọa độ; độ dịch chuyển thì không.
2. Độ dịch chuyển bằng không, vì cô kết thúc ở nơi xuất phát. Quãng đường đi được là $4 \times \qty{50}{m} = \qty{200}{m}$.
3. \qty{50}{m} đầu mất \qty{5.47}{s} tính từ tiếng súng, hay $\qty{5.47}{s} - \qty{0.146}{s} = \qty{5.32}{s}$ tính từ lúc anh bắt đầu chuyển động. \qty{50}{m} sau mất $\qty{9.58}{s} - \qty{5.47}{s} = \qty{4.11}{s}$.
4. $1/60\ \mathrm{s} = \qty{0.0167}{s}$, tức \qty{16.7}{ms}.
:::

::: answer chk:velocity
1. Độ dịch chuyển là $\qty{30}{km} - \qty{10}{km} = \qty{20}{km}$ về phía bắc trong \qty{0.5}{h}, nên vận tốc trung bình là $+\qty{40}{km/h}$, hướng về phía bắc. Quãng đường đi được là \qty{40}{km}, nên tốc độ trung bình là \qty{80}{km/h}.
2. $v = \mathrm{d}x/\mathrm{d}t = 4 - 2t$, tính bằng m/s. Lúc \qty{1}{s}, $v = \qty{2}{m/s}$; lúc \qty{3}{s}, $v = -\qty{2}{m/s}$. Chất điểm đứng yên tại $t = \qty{2}{s}$, khi nó quay đầu tại $x = \qty{4}{m}$.
3. $\qty{50}{m} / (\qty{9.58}{s} - \qty{5.47}{s}) = \qty{50}{m} / \qty{4.11}{s} = \qty{12.2}{m/s}$. Sai số \qty{0.028}{s} trên \qty{4.11}{s} là 0,7 phần trăm, tức \qty{0.08}{m/s}.
4. $[d(\qty{0.40}{s}) - d(\qty{0.20}{s})] / \qty{0.20}{s} = (\qty{0.7848}{m} - \qty{0.1962}{m}) / 0{,}20\ \mathrm{s} = \qty{2.943}{m/s}$. Đây đúng là vận tốc $g t$. Giá trị trung bình trên khoảng ngay sau đó với cùng $\Delta t$, \qty{3.43}{m/s}, lớn hơn 17 phần trăm.
:::

::: answer chk:acceleration
1. $\bar a = (\qty{18}{m/s} - \qty{30}{m/s}) / 40\ \mathrm{s} = -\qty{0.30}{m/s^2}$. Dấu âm vì đoàn tàu chuyển động về phía $x$ dương và chậm dần.
2. $v = 4 - 2t$ và $a = \mathrm{d}v/\mathrm{d}t = -\qty{2}{m/s^2}$ tại mọi thời điểm. Lúc \qty{3}{s}, $v = -\qty{2}{m/s}$ cùng dấu với $a$, nên chất điểm nhanh dần khi chuyển động về phía $x$ âm.
3. Đặt $t_n = t_0 + n\,\Delta t$. Khi đó $t_{n+1}^2 - 2t_n^2 + t_{n-1}^2 = (t_n + \Delta t)^2 - 2t_n^2 + (t_n - \Delta t)^2 = 2\,\Delta t^2$, vì các số hạng chứa $t_n \Delta t$ triệt tiêu nhau. Vậy $d_{n+1} - 2d_n + d_{n-1} = \tfrac12 g \times 2\,\Delta t^2 = g\,\Delta t^2$, và sai phân bậc hai chia cho $\Delta t^2$ bằng $g$.
4. $g\,\Delta t^2 = \const{g} \times (\qty{0.10}{s})^2 = \qty{0.098}{m}$, khoảng \qty{9.8}{cm}.
:::

::: answer chk:motion-from-acceleration
1. $v = \int_0^t 6t'\,\mathrm{d}t' = 3t^2$ và $x = \int_0^t 3t'^2\,\mathrm{d}t' = t^3$, tính bằng m/s và m. Lúc \qty{2}{s}, $v = \qty{12}{m/s}$ và $x = \qty{8}{m}$.
2. Đoàn tàu dừng sau $\qty{20}{m/s} / \qty{0.50}{m/s^2} = \qty{40}{s}$. Với $v = 0$ trong @eq:const-a-speed, nó đi được $(\qty{20}{m/s})^2 / (2 \times \qty{0.50}{m/s^2}) = \qty{400}{m}$.
3. Đồ thị đi lên theo một đường thẳng từ 0 đến \qty{6}{m/s} trong \qty{3}{s}, giữ ở \qty{6}{m/s} đến \qty{7}{s}, rồi đi xuống theo một đường thẳng về 0 lúc \qty{9}{s}. Diện tích dưới đồ thị là $\tfrac12 \times \qty{3}{s} \times \qty{6}{m/s} + \qty{4}{s} \times \qty{6}{m/s} + \tfrac12 \times \qty{2}{s} \times \qty{6}{m/s} = \qty{9}{m} + \qty{24}{m} + \qty{6}{m} = \qty{39}{m}$.
4. Chia @eq:const-a-position cho $t$: $(x - x_0)/t = v_0 + \tfrac12 a t$. Với $a t = v - v_0$ từ @eq:const-a-velocity, biểu thức này bằng $v_0 + \tfrac12 (v - v_0) = \tfrac12 (v_0 + v)$.
:::

::: answer chk:free-fall
1. $d = \tfrac12 g t^2 = \tfrac12 \times \const{g} \times (\qty{2.0}{s})^2 = \qty{19.6}{m}$, khoảng \qty{20}{m}. Độ sâu thật nhỏ hơn, vì một phần của \qty{2.0}{s} là thời gian âm thanh đi lên. Với tốc độ âm thanh \qty{343}{m/s}, hòn đá rơi trong \qty{1.95}{s}, và độ sâu khoảng \qty{18.6}{m}.
2. Quả bóng lên đến điểm cao nhất sau $\qty{8.0}{m/s} / \const{g} = \qty{0.82}{s}$. Điểm cao nhất ở trên bàn tay $(\qty{8.0}{m/s})^2 / (2 \times \const{g}) = \qty{3.3}{m}$.
3. $g = 2H/t^2 = \qty{1.200}{m} / (\qty{0.348}{s})^2 = \qty{9.909}{m/s^2}$. Độ bất định tương đối là $2 \times 0{,}005/0{,}348 = 2{,}9$ phần trăm, còn độ cao hầu như không góp thêm gì. Vậy $\delta g = \qty{0.28}{m/s^2}$, và $g = 9{,}9 \pm 0{,}3\ \mathrm{m/s^2}$.
4. Tốc độ có thứ nguyên $\mathrm{L\,T^{-1}}$. Tích $g h$ có thứ nguyên $\mathrm{L^2\,T^{-2}}$, nên $\sqrt{gh}$ là một tốc độ, và khối lượng không thể có mặt. Phương trình thứ ba của @eq:free-fall-equations với $v_{0y} = 0$ cho $v_y^2 = 2gh$, nên $C = \sqrt2$.
:::

::: answer chk:sensor-data
1. $\qty{20}{ms} \times \qty{400}{s^-1} = 8$ mẫu.
2. $\sigma_v = \sqrt2 \times \qty{1}{mm} \times \qty{60}{s^-1} = \qty{0.085}{m/s}$.
3. Vận tốc sai $\qty{0.02}{m/s^2} \times \qty{30}{s} = \qty{0.6}{m/s}$. Vị trí sai $\tfrac12 \times \qty{0.02}{m/s^2} \times (\qty{30}{s})^2 = \qty{9}{m}$.
4. $\tfrac12 (0 + 1{,}0) \times 0{,}50 + \tfrac12 (1{,}0 + 2{,}0) \times 0{,}50 = 0{,}25 + 0{,}75 = \qty{1.0}{m/s}$. Các mẫu nằm trên một đường thẳng, nên ở đây quy tắc cho kết quả chính xác.
:::

## Bài tập

::: answer exr:cyclist-graph
$+\qty{5.0}{m/s}$, $0$ và $-\qty{5.0}{m/s}$; độ dịch chuyển \qty{900}{m}; quãng đường \qty{1500}{m}; vận tốc trung bình $\qty{2.1}{m/s}$ trong 7 phút của chuyến đi.
:::

::: solution exr:cyclist-graph
Mỗi vận tốc là hệ số góc của một đoạn thẳng trên đồ thị. Đoạn đầu cho $\qty{1200}{m} / \qty{240}{s} = \qty{5.0}{m/s}$. Trong lúc chờ, hệ số góc bằng không. Đoạn thứ ba cho $-\qty{300}{m} / \qty{60}{s} = -\qty{5.0}{m/s}$; dấu trừ cho biết bạn ấy đạp xe quay lại. Chuyến đi kết thúc lúc 7 phút tại $x = \qty{900}{m}$, nên độ dịch chuyển là \qty{900}{m}. Quãng đường là $\qty{1200}{m} + \qty{300}{m} = \qty{1500}{m}$. Vận tốc trung bình là $\qty{900}{m} / \qty{420}{s} = \qty{2.1}{m/s}$, nhỏ hơn tốc độ đạp xe của bạn ấy vì có lúc chờ và đoạn quay lại.
:::

::: answer exr:stopping-distance-wet
\qty{40.8}{m} trên đường ướt, so với \qty{30.4}{m} trên đường khô.
:::

::: solution exr:stopping-distance-wet
Tốc độ là $\qty{50}{km/h} = \qty{13.9}{m/s}$. Trong thời gian phản ứng, ô tô đi được $\qty{13.9}{m/s} \times \qty{1.2}{s} = \qty{16.7}{m}$. Quãng đường phanh suy ra từ $v^2 = v_0^2 + 2a(x - x_0)$ với $v = 0$: $v_0^2 / (2 \times \qty{4.0}{m/s^2}) = \qty{24.1}{m}$. Tổng cộng là \qty{40.8}{m}. Trên đường khô, quãng đường phanh là $v_0^2 / (2 \times \qty{7.0}{m/s^2}) = \qty{13.8}{m}$, và tổng cộng là $\qty{16.67}{m} + \qty{13.78}{m} = \qty{30.4}{m}$. Quãng đường phản ứng không đổi; quãng đường phanh tăng theo $1/\lvert a \rvert$.
:::

::: answer exr:integrate-6t
$v = 3t^2 - 3$ và $x = t^3 - 3t$, theo đơn vị SI. Chất điểm đổi chiều tại $t = \qty{1}{s}$, ở $x = -\qty{2}{m}$.
:::

::: solution exr:integrate-6t
Lấy tích phân một lần: $v(t) = -3 + \int_0^t 6t'\,\mathrm{d}t' = 3t^2 - 3$. Lấy tích phân lần nữa: $x(t) = \int_0^t (3t'^2 - 3)\,\mathrm{d}t' = t^3 - 3t$. Kiểm tra: $\mathrm{d}x/\mathrm{d}t = 3t^2 - 3$ và $\mathrm{d}v/\mathrm{d}t = 6t$. Chất điểm đổi chiều khi $v = 0$, tức là $t^2 = 1$ và $t = \qty{1}{s}$. Khi đó $x = 1 - 3 = -\qty{2}{m}$. Trước \qty{1}{s} chất điểm chuyển động theo chiều âm của $x$; sau \qty{1}{s} nó chuyển động theo chiều dương của $x$.
:::

::: answer exr:dimensions
(a) và (d) không thể đúng. (b), (c) và (e) có thứ nguyên đúng, nhưng (e) sai một thừa số 2. Thứ nguyên có thể chỉ ra rằng một công thức sai, nhưng không chứng tỏ được rằng nó đúng.
:::

::: solution exr:dimensions
Kí hiệu L là độ dài và T là thời gian. (a) $v t^2$ có thứ nguyên $\mathrm{L\,T^{-1}} \cdot \mathrm{T^2} = \mathrm{L\,T}$, không phải L. (b) Cả hai vế đều có thứ nguyên $\mathrm{L^2\,T^{-2}}$. (c) $x/a$ có thứ nguyên $\mathrm{L} / (\mathrm{L\,T^{-2}}) = \mathrm{T^2}$, và căn của nó là một thời gian. (d) $a x$ có thứ nguyên $\mathrm{L^2\,T^{-2}}$, không phải $\mathrm{L\,T^{-1}}$. (e) $v^2/a$ có thứ nguyên $\mathrm{L^2\,T^{-2}} / (\mathrm{L\,T^{-2}}) = \mathrm{L}$. Quãng đường thật để dừng từ tốc độ $v$ với gia tốc hãm không đổi $a$ là $v^2/2a$, nên (e) có thứ nguyên đúng nhưng hệ số sai. Thứ nguyên không thấy được một hệ số thuần số.
:::

::: answer exr:eyes-off-the-road
Khoảng \qty{60}{m} nếu mắt rời mặt đường \qty{2}{s}; từ \qty{30}{m} đến \qty{110}{m} nếu thời gian đó từ \qty{1}{s} đến \qty{4}{s}.
:::

::: solution exr:eyes-off-the-road
Số liệu đầu vào: \qty{100}{km/h} là \qty{28}{m/s}, và đọc một tin nhắn ngắn mất khoảng \qty{2}{s}, trong khoảng từ \qty{1}{s} đến \qty{4}{s}. Ô tô chuyển động với vận tốc không đổi, nên quãng đường là $\qty{28}{m/s} \times \qty{2}{s} \approx \qty{56}{m}$, tức khoảng \qty{60}{m} với một chữ số có nghĩa. Như vậy xe chạy hết nửa chiều dài một sân bóng đá trong khi người lái không nhìn đường.
:::

::: answer exr:bolt-ends
\qty{7.3}{m/s} trên \qty{20}{m} đầu tiên và \qty{12.0}{m/s} trên \qty{20}{m} cuối cùng.
:::

::: solution exr:bolt-ends
Chuyển động của anh bắt đầu \qty{0.146}{s} sau tiếng súng. \qty{20}{m} đầu tiên mất $\qty{2.88}{s} - \qty{0.146}{s} = \qty{2.73}{s}$, nên $\bar v = \qty{20}{m} / \qty{2.73}{s} = \qty{7.3}{m/s}$. \qty{20}{m} cuối cùng mất $\qty{9.58}{s} - \qty{7.92}{s} = \qty{1.66}{s}$, nên $\bar v = \qty{12.0}{m/s}$. Lúc xuất phát anh tăng tốc từ trạng thái nghỉ, nên vận tốc trung bình trên \qty{20}{m} đầu nhỏ hơn nhiều so với tốc độ của anh tại mốc \qty{20}{m}. Ở cuối cuộc chạy anh chạy gần với tốc độ lớn nhất. Thời gian phản ứng không thuộc chuyển động của anh, nên không tính vào khoảng đầu tiên.
:::

::: answer exr:balcony-throw
Quả bóng chạm đất \qty{3.04}{s} sau khi ném, với tốc độ \qty{19.9}{m/s}. Điểm cao nhất ở độ cao \qty{20.1}{m}, tại thời điểm \qty{1.02}{s}.
:::

::: solution exr:balcony-throw
Với $y_0 = \qty{15}{m}$, $v_0 = \qty{10}{m/s}$ và $a = -g$: $y = 15 + 10t - 4{,}905t^2$. Đặt $y = 0$ và giải phương trình bậc hai: $t = (\qty{10}{m/s} + \sqrt{(\qty{10}{m/s})^2 + 2 \times \const{g} \times \qty{15}{m}})/\const{g} = (\qty{10}{m/s} + \qty{19.86}{m/s})/\const{g} = \qty{3.04}{s}$. Nghiệm còn lại âm và không có ý nghĩa ở đây. Tốc độ suy ra từ $v^2 = v_0^2 + 2a(y - y_0) = (\qty{10}{m/s})^2 + 2 \times \const{g} \times \qty{15}{m} = \qty{394}{m^2/s^2}$, nên $\lvert v \rvert = \qty{19.9}{m/s}$. Đồ thị $y$-$t$ là một parabol có đỉnh tại $t = \qty{10}{m/s} / \const{g} = \qty{1.02}{s}$ và $y = 15 + 100/19{,}62 = \qty{20.1}{m}$. Đồ thị $v$-$t$ là một đường thẳng đi từ $+10$ đến $-\qty{19.9}{m/s}$ với hệ số góc $-g$.
:::

::: answer exr:two-trains
Hai tàu gặp nhau \qty{272.5}{s} sau khi tàu A rời ga, cách P \qty{6.81}{km}.
:::

::: solution exr:two-trains
Chọn $t = 0$ khi tàu A rời P, và trục $x$ từ P hướng về Q. Khi đó $x_A = 25t$, và với $t \ge \qty{60}{s}$, $x_B = 10\,000 - 15(t - 60)$, tính bằng mét và giây. Hai tàu gặp nhau khi $x_A = x_B$: $25t = 10\,900 - 15t$, nên $t = \qty{272.5}{s}$ và $x = \qty{6812}{m}$. Trên đồ thị $x$-$t$, tàu A là một đường thẳng đi lên từ gốc tọa độ với hệ số góc \qty{25}{m/s}. Tàu B nằm ngang tại \qty{10}{km} đến \qty{60}{s} rồi đi xuống với hệ số góc $-\qty{15}{m/s}$. Giao điểm của hai đường là chỗ gặp nhau.
:::

::: answer exr:lift-record
Tốc độ lớn nhất là \qty{2.0}{m/s} và thang máy đi lên \qty{25}{m}.
:::

::: solution exr:lift-record
Diện tích dưới đồ thị $a$-$t$ đến \qty{2.5}{s} là $0{,}80 \times 2{,}5 = \qty{2.0}{m/s}$, nên thang máy đạt \qty{2.0}{m/s}. Trong \qty{2.5}{s} cuối, cùng diện tích đó bị trừ đi, và thang máy dừng lại. Đồ thị $v$-$t$ là một hình thang: đi lên trong \qty{2.5}{s}, nằm ngang trong \qty{10}{s}, đi xuống trong \qty{2.5}{s}. Độ cao bằng diện tích của nó: $\tfrac12 \times 2{,}5 \times 2{,}0 + 10 \times 2{,}0 + \tfrac12 \times 2{,}5 \times 2{,}0 = 2{,}5 + 20 + 2{,}5 = \qty{25}{m}$. Đồ thị $y$-$t$ cong lên trong \qty{2.5}{s}, đi lên theo đường thẳng trong \qty{10}{s} rồi cong xuống đến một đoạn nằm ngang ở cuối.
:::

::: answer exr:ruler-drop
(a) \qty{0.19}{s}. (b) Tại \qty{4.9}{cm}, \qty{11.0}{cm} và \qty{19.6}{cm}. (c) Quãng đường tăng theo bình phương của thời gian.
:::

::: solution exr:ruler-drop
Thước rơi tự do từ trạng thái nghỉ, nên $d = \tfrac12 g t^2$ và $t = \sqrt{2d/g}$. (a) $t = \sqrt{2 \times \qty{0.18}{m} / \const{g}} = \qty{0.19}{s}$. (b) $d = \tfrac12 g t^2$ cho \qty{4.9}{cm} với \qty{0.10}{s}, \qty{11.0}{cm} với \qty{0.15}{s} và \qty{19.6}{cm} với \qty{0.20}{s}. (c) Thước nhanh dần, nên mỗi \qty{0.05}{s} thêm vào ứng với một đoạn dài hơn đoạn trước. Thời gian phản ứng gần \qty{0.2}{s} là thường gặp; một cây thước dài \qty{30}{cm} đo được đến \qty{0.25}{s}.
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
(a) Kết quả theo quy tắc hình thang khớp với giá trị chính xác $x(\qty{10}{s}) = 0$ đến dưới $10^{-6}\ \mathrm{m}$. (b) Sai số là \qty{0.50}{m}, đúng như $\tfrac12 \times 0{,}01 \times 10^2 = \qty{0.5}{m}$ dự đoán.
:::

::: solution exr:trapezoid-program
Chương trình giữ $v$ và $x$ và lặp lại, với $k = 0$ đến 499 và $\Delta t = \qty{0.02}{s}$: $v_{k+1} = v_k + \tfrac12 (a_k + a_{k+1}) \Delta t$ và $x_{k+1} = x_k + \tfrac12 (v_k + v_{k+1}) \Delta t$, bắt đầu từ $v_0 = x_0 = 0$. Một bản ghi có 50 mẫu trong mỗi chu kì rung cho sai số nhỏ hơn rất nhiều so với biên độ dao động, \qty{10}{cm}. Khi có độ lệch, mỗi bước cộng thêm $\qty{0.01}{m/s^2} \times \Delta t$ vào vận tốc, nên sau \qty{10}{s} vận tốc sai \qty{0.10}{m/s} và vị trí sai \qty{0.50}{m}. Độ lệch không triệt tiêu; dao động thì có.
:::

::: answer exr:throw-in-the-hand
Khoảng $\qty{200}{m/s^2}$, tức khoảng $20g$.
:::

::: solution exr:throw-in-the-hand
Mô hình: bàn tay cho quả bóng một gia tốc không đổi từ trạng thái nghỉ trên quãng $d = \qty{1}{m}$. Khi đó $v^2 = 2 a d$, nên $a = v^2/2d = (\qty{20}{m/s})^2 / 2\ \mathrm{m} = \qty{200}{m/s^2}$, gấp $\qty{200}{m/s^2} / \const{g} \approx 20$ lần $g$. Gia tốc thật không phải là hằng số, nên giá trị đỉnh của nó lớn hơn giá trị trung bình này. Cú ném kéo dài $2d/v = \qty{0.1}{s}$.
:::

::: answer exr:phone-on-the-floor
(a) $g = 10{,}11 \pm 0{,}13\ \mathrm{m/s^2}$. (b) Không: nó cao hơn $\qty{0.32}{m/s^2}$, bằng 2,5 lần độ bất định chuẩn. (c) Tiếng cách đến điện thoại muộn. Sau khi hiệu chỉnh, $g = 9{,}87 \pm 0{,}13\ \mathrm{m/s^2}$, khớp với giá trị tại chỗ.
:::

::: solution exr:phone-on-the-floor
(a) Đặt $X = \sqrt{H}$: 0,6325; 0,8367; 1,0000; 1,1180 và 1,2247, tính bằng $\sqrt{\mathrm{m}}$. Phép khớp bình phương tối thiểu cho $\beta = 0{,}4448 \pm 0{,}0028\ \mathrm{s/\sqrt{m}}$ và $\tau = 0{,}009 \pm 0{,}003\ \mathrm{s}$, với độ bất định lấy từ độ phân tán của năm điểm quanh đường thẳng. Khi đó $g = 2/\beta^2 = \qty{10.11}{m/s^2}$ và $\delta g = g \times 2\,\delta\beta/\beta = \qty{0.13}{m/s^2}$.

(b) Độ chênh lệch so với giá trị tại chỗ là $10{,}11 - 9{,}787 = \qty{0.32}{m/s^2}$, bằng 2,5 lần độ bất định chuẩn. Một độ chênh lệch ngẫu nhiên lớn như vậy là hiếm gặp, nên nhiều khả năng có một sai số hệ thống.

(c) Điện thoại nằm trên sàn. Tiếng cách của thước phát ra ở độ cao $H$, và cần thời gian $H/(\qty{343}{m/s})$ để đến điện thoại. Tiếng chạm ván phát ra ngay cạnh điện thoại. Vậy đồng hồ bắt đầu muộn, và mỗi thời gian bị ngắn đi $H/(\qty{343}{m/s})$: \qty{1.2}{ms} ở \qty{0.4}{m} và \qty{4.4}{ms} ở \qty{1.5}{m}. Sai số này tăng theo $H$, nên nó làm đổi hệ số góc chứ không chỉ đổi tung độ gốc. Cộng $H/(\qty{343}{m/s})$ vào mỗi thời gian: 0,2922; 0,3820; 0,4569; 0,5116 và \qty{0.5574}{s}. Phép khớp mới cho $\beta = 0{,}4501 \pm 0{,}0029\ \mathrm{s/\sqrt{m}}$, $\tau = \qty{0.007}{s}$ và $g = 9{,}87 \pm 0{,}13\ \mathrm{m/s^2}$. Nó chênh với $\qty{9.787}{m/s^2}$ một lượng $\qty{0.08}{m/s^2}$, nhỏ hơn một độ bất định chuẩn. Khi điện thoại ở nửa độ cao, như thí nghiệm yêu cầu, hai độ trễ triệt tiêu nhau.
:::

::: answer exr:mean-speed-of-a-fall
(a) $\tfrac12 v_\mathrm{f}$. (b) $\tfrac23 v_\mathrm{f}$. (c) Giá trị trung bình theo thời gian là vận tốc trung bình của @eq:average-velocity.
:::

::: hint exr:mean-speed-of-a-fall
Theo thời gian, tốc độ là $g t$, một đường thẳng. Theo độ cao, dùng tốc độ sau khi rơi được quãng $s$, $v = \sqrt{2 g s}$, rồi lấy tích phân $s^{1/2}$. Hòn đá ở tốc độ thấp lâu hơn ở tốc độ cao, nhưng trong (b) mỗi xentimét độ cao được tính như nhau.
:::

::: answer exr:best-step
Bước tốt nhất vào khoảng $m = 12$ khung hình, tức $\Delta t \approx \qty{0.05}{s}$, với sai số căn quân phương khoảng \qty{0.016}{m/s}.
:::

::: hint exr:best-step
Với sai phân trung tâm trên $\pm\Delta t$, sai số do độ cong vào khoảng $\tfrac16 \lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert \Delta t^2$ và sai số do nhiễu là $\sigma_x / (\sqrt2\,\Delta t)$. Ở đây $\lvert \mathrm{d}^3x/\mathrm{d}t^3 \rvert$ không vượt quá $A\omega^3$. Tìm chỗ tổng của chúng nhỏ nhất, rồi so sánh với chương trình.
:::

::: answer exr:window
Khoảng \qty{2.2}{m}.
:::

::: hint exr:window
Vận tốc trung bình khi đi qua cửa sổ, $\qty{1.5}{m} / \qty{0.20}{s}$, bằng vận tốc tại thời điểm giữa của \qty{0.20}{s} đó, vì gia tốc không đổi. Tìm vận tốc \qty{0.10}{s} sau đó, tại mép trên cửa sổ, rồi dùng $v^2 = 2 g H$.
:::
