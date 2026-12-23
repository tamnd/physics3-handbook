---
title: Lời giải
source: content/S14-motion-and-newtons-laws/04-falling-bodies/solutions.md
source_hash: "25d31f9b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ffa-ready
1. $\sqrt{0{,}25} = 0{,}5$ và $\sqrt{2 \times 8} = \sqrt{16} = 4$. Từ $t^2 = 0{,}36$, ta có $t = 0{,}6$.
2. Đồ thị là một parabol mở xuống dưới, cắt trục ở $t = 0$ và $t = 4$. Điểm cao nhất của nó nằm ở giữa, tại $t = 2$, nơi $y = 8 - 4 = 4$.
3. $t = \dfrac{-1 \pm \sqrt{1 + 40}}{10} = \dfrac{-1 \pm 6{,}40}{10}$, nên nghiệm dương là $t = 0{,}540$.
4. $\Delta x = \frac{1}{2} a t^2 = \frac{1}{2} \times \qty{2.0}{m/s^2} \times (\qty{3.0}{s})^2 = \qty{9.0}{m}$, và $v = at = \qty{6.0}{m/s}$.
5. Vận tốc âm. Xe chậm dần, nên gia tốc có dấu ngược lại: nó dương.
:::

::: answer chk:ffa-galileo
1. Tốc độ 6. Hai hòn đá rơi với cùng tốc độ, nên sợi dây không giữ hòn này lại cũng không kéo hòn kia theo.
2. Chúng chạm đất cùng lúc, trong chừng mực bạn có thể nhìn thấy. Không khí làm tờ giấy chậm lại nhiều hơn, vì nó có diện tích lớn so với trọng lượng nhỏ của nó, nên nó chạm đất muộn hơn (@sec:ffa-air).
3. Có: khi quả bóng đã rời tay, chỉ có trọng lực tác dụng lên nó, nếu không khí không đáng kể. Không: trong lúc tay đẩy, có một lực khác ngoài trọng lực tác dụng lên quả bóng.
:::

::: answer chk:ffa-g
1. Cả ba đều âm: quả bóng ở dưới điểm thả, nó chuyển động xuống, và $a_y = -g$.
2. Trong những giây bằng nhau, các quãng đường có tỉ lệ như 1, 3 và 5, với \qty{4.9}{m} trong giây đầu tiên. Trong giây thứ ba, hòn đá rơi được $5 \times \qty{4.9}{m} = \qty{24.5}{m}$.
3. Thời gian rơi tăng theo $\sqrt{h}$, nên hòn đá rơi từ $4h$ rơi lâu gấp đôi.
:::

::: answer chk:ffa-throw-up
1. Trên đường lên, $v_y > 0$ và $a_y = -g$. Ở điểm cao nhất, $v_y = 0$ và $a_y = -g$. Trên đường xuống, $v_y < 0$ và $a_y = -g$. Gia tốc như nhau ở mọi điểm.
2. Độ cao gấp bốn cần tốc độ gấp đôi. Với \qty{5.0}{m}, $v_0 = \sqrt{2 \times \const{g} \times \qty{5.0}{m}} = \qty{9.9}{m/s}$; với \qty{20}{m}, nó là \qty{19.8}{m/s}.
3. $v_y = \qty{-8.0}{m/s}$: cùng tốc độ như lúc ném, hướng xuống.
:::

::: answer chk:ffa-air
1. Lực cản, tức là lực đẩy của không khí ngược với chuyển động. Vo tờ giấy lại làm diện tích hướng về phía chuyển động nhỏ đi, nên lực cản nhỏ hơn ở mỗi tốc độ và tờ giấy rơi nhanh hơn.
2. Không. Trọng lượng của chiếc lông chim như nhau khi có và không có không khí. Chỉ có lực cản mất đi.
3. Với trục $y$ hướng lên, $a_y = -g_\mathrm{M}$, và sự rơi từ trạng thái đứng yên cho $h = \frac{1}{2} g_\mathrm{M} t^2$. Vậy $t = \sqrt{2 \times \qty{2.0}{m} / \qty{1.62}{m/s^2}} = \qty{1.6}{s}$.
:::

::: answer chk:ffa-sound-lab
1. Với sự rơi từ trạng thái đứng yên, $2h = g t^2$. Vậy đồ thị $2h$ theo $t^2$ là một đường thẳng đi qua gốc tọa độ với độ dốc $g$, dễ kiểm tra và dễ đo. Đồ thị $h$ theo $t$ là một đường cong.
2. $h = \frac{1}{2} g t^2 = \frac{1}{2} \times \const{g} \times (\qty{0.452}{s})^2 = \qty{1.00}{m}$.
3. $\qty{1.0}{m} / \qty{343}{m/s} = \qty{0.0029}{s}$, khoảng \qty{3}{ms}.
:::

## Bài tập

::: answer exr:ffa-bridge
(a) \qty{31}{m}. (b) $v_y = \qty{-25}{m/s}$, hướng xuống.
:::

::: solution exr:ffa-bridge
(a) Hòn đá bắt đầu từ trạng thái đứng yên ở gốc tọa độ, với trục $y$ hướng lên. @eq:ffa-drop-y cho vị trí của nó sau \qty{2.5}{s}: $y = -\frac{1}{2} g t^2 = -\frac{1}{2} \times \const{g} \times (\qty{2.5}{s})^2 = \qty{-30.7}{m}$. Tay ở cao hơn mặt nước \qty{31}{m}.

(b) @eq:ffa-drop-v cho $v_y = -g t = -\const{g} \times \qty{2.5}{s} = \qty{-24.5}{m/s}$, tức là khoảng \qty{-25}{m/s}. Kiểm tra bằng @eq:ffa-fall-speed: $\sqrt{2 \times \const{g} \times \qty{30.66}{m}} = \qty{24.5}{m/s}$.
:::

::: answer exr:ffa-strobe-photo
(a) \qty{1.2}{cm}, \qty{3.7}{cm}, \qty{6.1}{cm}, \qty{8.6}{cm} và \qty{11.1}{cm}, gần bằng 1, 3, 5, 7 và 9 lần khoảng đầu tiên. (b) $g = \qty{9.8}{m/s^2}$.
:::

::: solution exr:ffa-strobe-photo
(a) Lấy mỗi số đọc trừ đi số đọc trước nó: $1{,}2 - 0 = 1{,}2$, $4{,}9 - 1{,}2 = 3{,}7$, $11{,}0 - 4{,}9 = 6{,}1$, $19{,}6 - 11{,}0 = 8{,}6$ và $30{,}7 - 19{,}6 = 11{,}1$, tính bằng xentimét. Chia cho khoảng đầu tiên, ta được 1; 3,1; 5,1; 7,2 và 9,3. Thước được đọc đến \qty{0.1}{cm}, nên khoảng đầu tiên chỉ được biết với độ chính xác khoảng một phần mười hai. Các tỉ số khớp với 1, 3, 5, 7 và 9 trong giới hạn đó.

(b) Vị trí cuối cùng ở $y = \qty{-0.307}{m}$, năm lần chớp sau lúc bắt đầu, tức là ở $t = 5 \times \qty{0.05}{s} = \qty{0.25}{s}$. @eq:ffa-drop-y cho $g = -2y/t^2 = 2 \times \qty{0.307}{m} / (\qty{0.25}{s})^2 = \qty{9.82}{m/s^2}$, tức là khoảng \qty{9.8}{m/s^2}. Kiểm tra bằng @eq:ffa-odd-gaps: các khoảng tăng thêm $(\qty{11.1}{cm} - \qty{1.2}{cm})/4 = \qty{2.48}{cm}$ sau mỗi lần chớp, và $\qty{0.0248}{m} / (\qty{0.05}{s})^2 = \qty{9.9}{m/s^2}$.
:::

::: answer exr:ffa-double-speed
(a) \qty{5.4}{m/s}. (b) \qty{6.0}{m}, gấp bốn lần độ cao. (c) Lâu gấp đôi.
:::

::: solution exr:ffa-double-speed
(a) Từ trạng thái đứng yên, @eq:ffa-fall-speed cho $|v_y| = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{1.5}{m}} = \qty{5.4}{m/s}$.

(b) Tốc độ tăng theo $\sqrt{h}$. Tốc độ gấp đôi cần độ cao gấp $2^2 = 4$ lần: $4 \times \qty{1.5}{m} = \qty{6.0}{m}$. Kiểm tra: $\sqrt{2 \times \const{g} \times \qty{6.0}{m}} = \qty{10.8}{m/s}$, gấp đôi \qty{5.4}{m/s}.

(c) @eq:ffa-fall-time: thời gian cũng tăng theo $\sqrt{h}$, nên độ cao gấp bốn cho thời gian gấp đôi, $\qty{0.55}{s}$ so với \qty{1.1}{s}. Điều này cũng suy ra từ $v_y = -gt$: tốc độ gấp đôi cần thời gian gấp đôi.
:::

::: answer exr:ffa-two-balls
(a) \qty{2.02}{s} với quả bóng được thả và \qty{1.57}{s} với quả bóng được ném. (b) \qty{19.8}{m/s} và \qty{20.4}{m/s}. (c) Không: chỉ lớn hơn \qty{0.6}{m/s}.
:::

::: solution exr:ffa-two-balls
(a) Cả hai quả bóng chạm đất ở $y = \qty{-20.0}{m}$ với $a_y = -g$. Quả bóng được thả bắt đầu từ trạng thái đứng yên, nên @eq:ffa-fall-time cho $t = \sqrt{2 \times \qty{20.0}{m} / \const{g}} = \qty{2.02}{s}$. Quả bóng được ném có $v_0 = \qty{-5.0}{m/s}$, và @eq:acc-x cho $-20{,}0 = -5{,}0\,t - 4{,}905\,t^2$, với $t$ tính bằng giây. Vậy $4{,}905\,t^2 + 5{,}0\,t - 20{,}0 = 0$, và nghiệm dương theo công thức nghiệm của phương trình bậc hai là $t = (-5{,}0 + \sqrt{25 + 392{,}4})/(2 \times 4{,}905) = \qty{1.57}{s}$.

(b) Quả bóng được thả: $|v_y| = g t = \const{g} \times \qty{2.019}{s} = \qty{19.8}{m/s}$. Quả bóng được ném: @eq:acc-v2 cho $v_y^2 = (\qty{5.0}{m/s})^2 + 2 \times \const{g} \times \qty{20.0}{m} = \qty{417.4}{m^2/s^2}$, nên $|v_y| = \qty{20.4}{m/s}$. Kiểm tra bằng @eq:acc-v: $\qty{5.0}{m/s} + \const{g} \times \qty{1.573}{s} = \qty{20.4}{m/s}$.

(c) Quả bóng được ném chạm đất chỉ nhanh hơn \qty{0.6}{m/s}. Cả hai tăng tốc với cùng tốc độ thay đổi $g$, nhưng quả bóng được ném ở trong không khí ít hơn \qty{0.45}{s}, nên nó tăng tốc ít hơn $g \times \qty{0.45}{s} = \qty{4.4}{m/s}$. Bình phương của các tốc độ chênh nhau $(\qty{5.0}{m/s})^2$, chứ không phải các tốc độ.
:::

::: answer exr:ffa-drips
(a) 1 : 3 : 5 : 7. (b) \qty{0.100}{s}. (c) \qty{0.43}{s}. (d) Bốn giọt trong hầu hết thời gian, và năm giọt trong một khoảng thời gian ngắn sau khi mỗi giọt mới rời vòi.
:::

::: solution exr:ffa-drips
(a) Mỗi giọt bắt đầu từ trạng thái đứng yên ở vòi. Ở thời điểm của hình, B đã rơi trong một khoảng thời gian, C trong hai, D trong ba và E trong bốn. Các quãng đường tính từ vòi có tỉ lệ như 1, 4, 9 và 16. Vì vậy các khoảng AB, BC, CD và DE có tỉ lệ như các số lẻ 1, 3, 5 và 7, đúng như @eq:ffa-odd-gaps nói.

(b) Giọt E đã rơi trong bốn khoảng thời gian. @eq:ffa-fall-time cho $4\,\Delta t = \sqrt{2 \times \qty{0.785}{m} / \const{g}} = \qty{0.400}{s}$, nên $\Delta t = \qty{0.100}{s}$.

(c) $t = \sqrt{2 \times \qty{0.90}{m} / \const{g}} = \qty{0.43}{s}$.

(d) Một giọt ở trong không khí \qty{0.43}{s}, hơn bốn khoảng \qty{0.100}{s} một chút. Ở thời điểm của hình, B, C, D và E ở trong không khí, và E chạm bồn rửa sau đó \qty{0.03}{s}. Ngay sau khi một giọt mới rời vòi, giọt cũ nhất chưa chạm bồn rửa, nên trong khoảng thời gian ngắn đó có năm giọt ở trong không khí.
:::

::: answer exr:ffa-up-15
(a) \qty{11}{m}. (b) \qty{3.1}{s}. (c) $g$ hướng xuống, $a_y = -g$.
:::

::: solution exr:ffa-up-15
Lấy trục $y$ hướng lên, gốc tọa độ ở tay, nên $a_y = -g$.

(a) @eq:ffa-max-height cho $h = v_0^2/(2g) = (\qty{15}{m/s})^2 / (2 \times \const{g}) = \qty{11.5}{m}$, tức là khoảng \qty{11}{m}.

(b) @eq:ffa-time-in-air cho $t = 2v_0/g = 2 \times \qty{15}{m/s} / \const{g} = \qty{3.06}{s}$, tức là khoảng \qty{3.1}{s}. Kiểm tra: bóng đến điểm cao nhất ở $v_0/g = \qty{1.53}{s}$, và @eq:ffa-throw-y cho $\qty{15}{m/s} \times \qty{1.529}{s} - \frac{1}{2} \times \const{g} \times (\qty{1.529}{s})^2 = \qty{11.5}{m}$ ở đó.

(c) Gia tốc là $g$ hướng xuống ở mọi điểm của chuyến bay, kể cả điểm cao nhất (@sec:ffa-throw-up). Vận tốc bằng không ở điểm cao nhất, nhưng ở đó nó thay đổi với cùng tốc độ như ở mọi nơi khác.
:::

::: answer exr:ffa-balcony
(a) Khoảng \qty{0.8}{s}; $v_0/g = \qty{0.82}{s}$. (b) \qty{13.3}{m}. (c) $v_y = \qty{-16.1}{m/s}$, sau lúc ném \qty{2.46}{s}. (d) $-g$, vì gia tốc là $g$ hướng xuống trong suốt chuyến bay.
:::

::: solution exr:ffa-balcony
(a) Đường thẳng cắt $v_y = 0$ ngay sau \qty{0.8}{s} một chút. @eq:ffa-throw-v với $v_y = 0$ cho $t = v_0/g = \qty{8.0}{m/s} / \const{g} = \qty{0.815}{s}$.

(b) @eq:ffa-max-height cho độ cao bóng lên được so với ban công, $h = (\qty{8.0}{m/s})^2 / (2 \times \const{g}) = \qty{3.26}{m}$. Điểm cao nhất ở cao hơn mặt đất $\qty{10.0}{m} + \qty{3.26}{m} = \qty{13.3}{m}$.

(c) Mặt đất ở $\Delta y = \qty{-10.0}{m}$. @eq:acc-v2 cho $v_y^2 = (\qty{8.0}{m/s})^2 + 2 \times \const{g} \times \qty{10.0}{m} = \qty{260.2}{m^2/s^2}$. Quả bóng chuyển động xuống, nên $v_y = \qty{-16.1}{m/s}$. @eq:ffa-throw-v cho thời gian: $t = (v_0 - v_y)/g = (\qty{8.0}{m/s} + \qty{16.13}{m/s}) / \const{g} = \qty{2.46}{s}$. Đường thẳng của @fig:ffa-exr-balcony kết thúc ở đó.

(d) Độ dốc là $(\qty{-16.13}{m/s} - \qty{8.0}{m/s}) / \qty{2.46}{s}$, khoảng \qty{-9.8}{m/s^2}, nên nó bằng $-g$. Đó là một đường thẳng duy nhất, vì gia tốc như nhau trên đường lên, ở điểm cao nhất và trên đường xuống.
:::

::: answer exr:ffa-juggler
(a) \qty{4.0}{m/s}. (b) \qty{0.81}{s}. (c) \qty{1.2}{m}.
:::

::: solution exr:ffa-juggler
(a) Từ @eq:ffa-max-height, $v_0 = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$, tức là khoảng \qty{4.0}{m/s}.

(b) @eq:ffa-time-in-air cho $t = 2v_0/g = 2 \times \qty{3.962}{m/s} / \const{g} = \qty{0.81}{s}$.

(c) Lên và xuống mất cùng thời gian, nên quả bóng đi lên trong \qty{0.50}{s}. Đường xuống là một lần thả rơi từ trạng thái đứng yên ở điểm cao nhất trong \qty{0.50}{s}, nên @eq:ffa-drop-y cho $h = \frac{1}{2} \times \const{g} \times (\qty{0.50}{s})^2 = \qty{1.2}{m}$. Kiểm tra: $v_0 = g \times \qty{0.50}{s} = \qty{4.9}{m/s}$, và $(\qty{4.9}{m/s})^2 / (2 \times \const{g}) = \qty{1.2}{m}$.
:::

::: answer exr:ffa-moon-rock
(a) \qty{1.36}{s}. (b) \qty{2.20}{m/s}. (c) \qty{0.553}{s} và \qty{5.42}{m/s}; sự rơi trên Mặt Trăng lâu gấp 2,46 lần.
:::

::: solution exr:ffa-moon-rock
(a) Hòn đá bắt đầu từ trạng thái đứng yên ở $y = \qty{1.50}{m}$ và chạm đất ở $y = 0$, nên $\Delta y = \qty{-1.50}{m}$. Với $a_y = -g_\mathrm{M}$, @eq:acc-x cho $\qty{-1.50}{m} = -\frac{1}{2} g_\mathrm{M} t^2$, nên $t = \sqrt{2 \times \qty{1.50}{m} / \qty{1.62}{m/s^2}} = \qty{1.361}{s}$, khoảng \qty{1.36}{s}.

(b) @eq:acc-v2 với $v_0 = 0$ cho $v_y^2 = 2 g_\mathrm{M} h$, và hòn đá chuyển động xuống, nên $v_y = -\sqrt{2 \times \qty{1.62}{m/s^2} \times \qty{1.50}{m}} = \qty{-2.20}{m/s}$. Tốc độ là \qty{2.20}{m/s}.

(c) Trên Trái Đất, $t = \sqrt{2 \times \qty{1.50}{m} / \const{g}} = \qty{0.553}{s}$ và tốc độ là $\sqrt{2 \times \const{g} \times \qty{1.50}{m}} = \qty{5.42}{m/s}$. Tỉ số của hai thời gian là $\qty{1.361}{s} / \qty{0.553}{s} = 2{,}46$, bằng căn bậc hai của tỉ số của hai gia tốc.
:::

::: answer exr:ffa-vacuum-tube
(a) \qty{0.404}{s}. (b) \qty{3.96}{m/s}. (c) Khi không có không khí, mọi vật rơi với cùng gia tốc $g$.
:::

::: solution exr:ffa-vacuum-tube
(a) Lấy trục $y$ hướng lên, nên $a_y = -g$. Các vật bắt đầu từ trạng thái đứng yên và rơi được $h = \qty{0.80}{m}$, nên $h = \frac{1}{2} g t^2$ và $t = \sqrt{2 \times \qty{0.80}{m} / \const{g}} = \qty{0.404}{s}$.

(b) $v^2 = 2gh$, nên tốc độ là $\sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$, hướng xuống.

(c) Các phương trình đúng với mọi vật rơi với gia tốc $g$, và chúng không chứa khối lượng. Trong ống không có lực cản, nên đồng xu và chiếc lông chim đều rơi với gia tốc $g$ (@sec:ffa-air).
:::

::: answer exr:ffa-apollo-frames
(a) \qty{1.76}{m/s^2} với 34 khung hình, \qty{1.41}{m/s^2} với 38 khung hình. (b) 35,4 khung hình. (c) Phim chỉ có những khung hình nguyên.
:::

::: solution exr:ffa-apollo-frames
(a) 34 khung hình với 30 khung hình mỗi giây kéo dài $t = \qty{1.133}{s}$, nên $g_\mathrm{M} = 2h/t^2 = 2 \times \qty{1.13}{m} / (\qty{1.133}{s})^2 = \qty{1.76}{m/s^2}$. 38 khung hình kéo dài \qty{1.267}{s}, nên $g_\mathrm{M} = 2 \times \qty{1.13}{m} / (\qty{1.267}{s})^2 = \qty{1.41}{m/s^2}$.

(b) $t = \sqrt{2h/g_\mathrm{M}} = \sqrt{2 \times \qty{1.13}{m} / \qty{1.62}{m/s^2}} = \qty{1.181}{s}$, tức là $1{,}181 \times 30 = 35{,}4$ khung hình.

(c) Phim chụp một hình mỗi $\frac{1}{30}$ s. Lúc thả và lúc chạm đất có thể rơi vào bất kỳ thời điểm nào giữa hai khung hình. Vì vậy một lần đếm chỉ cho thời gian với độ chính xác khoảng một khung hình ở mỗi đầu. Thay đổi một khung hình làm $g_\mathrm{M}$ thay đổi khoảng 6 phần trăm.
:::

::: answer exr:ffa-video
(a) \qty{0.050}{m}, \qty{0.145}{m}, \qty{0.245}{m} và \qty{0.345}{m}, gần với 1 : 3 : 5 : 7. (b) \qty{4.90}{m/s^2}. (c) \qty{9.80}{m/s^2}.
:::

::: solution exr:ffa-video
(a) Hiệu của các số đọc là $0{,}050 - 0 = 0{,}050$, $0{,}195 - 0{,}050 = 0{,}145$, $0{,}440 - 0{,}195 = 0{,}245$ và $0{,}785 - 0{,}440 = 0{,}345$, tính bằng mét. Chia cho \qty{0.050}{m}, chúng là 1; 2,9; 4,9 và 6,9, gần với 1, 3, 5 và 7.

(b) Các thời điểm là 0,1; 0,2; 0,3 và \qty{0.4}{s}, nên $t^2$ là 0,01; 0,04; 0,09 và \qty{0.16}{s^2}. Các điểm nằm trên một đường thẳng đi qua gốc tọa độ. Độ dốc của đường thẳng tốt nhất đi qua gốc tọa độ là $\sum t^2 d / \sum t^4 = \qty{4.90}{m/s^2}$. Một đường vẽ bằng mắt cho kết quả gần như vậy, và riêng điểm cuối cùng cho $\qty{0.785}{m} / \qty{0.16}{s^2} = \qty{4.91}{m/s^2}$.

(c) Với trục $y$ hướng lên, một lần thả rơi từ trạng thái đứng yên đi được $d = \frac{1}{2} g t^2$, nên độ dốc của $d$ theo $t^2$ là $g/2$, và $g = 2 \times \qty{4.901}{m/s^2} = \qty{9.80}{m/s^2}$.
:::

::: answer exr:ffa-steel-paper
(a) Các khoảng của nó tăng cùng một lượng \qty{0.024}{m} trong mỗi khoảng thời gian, và $2d/t^2 = \qty{9.80}{m/s^2}$ ở \qty{0.30}{s}. (b) Thép \qty{2.68}{m/s}, giấy \qty{1.74}{m/s}. (c) Các khoảng của quả bóng giấy mỗi lần tăng ít hơn, nên nó tiến dần đến một tốc độ không đổi.
:::

::: solution exr:ffa-steel-paper
(a) Các khoảng của quả bóng thép là 0,012; 0,037; 0,061; 0,086; 0,111 và \qty{0.134}{m}. Mỗi khoảng dài hơn khoảng trước nó khoảng \qty{0.024}{m}. Vì vậy tốc độ tăng cùng một lượng trong mỗi khoảng thời gian bằng nhau, và gia tốc không đổi. Từ trạng thái đứng yên, $d = \frac{1}{2} a t^2$, nên ở \qty{0.30}{s} gia tốc là $a = 2 \times \qty{0.441}{m} / (\qty{0.30}{s})^2 = \qty{9.80}{m/s^2}$, bằng $g$ trong giới hạn của các số đọc. Quả bóng thép rơi tự do.

(b) Thép: $(\qty{0.441}{m} - \qty{0.307}{m}) / \qty{0.05}{s} = \qty{2.68}{m/s}$. Giấy: $(\qty{0.338}{m} - \qty{0.251}{m}) / \qty{0.05}{s} = \qty{1.74}{m/s}$.

(c) Các khoảng của quả bóng giấy là 0,012; 0,035; 0,055; 0,069; 0,080 và \qty{0.087}{m}. Chúng tăng ít dần sau mỗi khoảng thời gian, nên quả bóng giấy tăng tốc ngày càng ít. Lực cản tăng theo tốc độ, và với quả bóng giấy nhẹ, nó sớm gần bằng trọng lượng. Khi đó quả bóng rơi với tốc độ gần như không đổi (Chương 11).
:::

::: answer exr:ffa-one-reading
(a) \qty{9.92}{m/s^2}. (b) \qty{9.79}{m/s^2}. (c) Nó làm $g$ giảm 1,3 phần trăm.
:::

::: solution exr:ffa-one-reading
(a) Với trục $y$ hướng lên, sự rơi từ trạng thái đứng yên cho $2h = g t^2$, nên $g = 2 \times \qty{1.000}{m} / (\qty{0.449}{s})^2 = \qty{9.92}{m/s^2}$.

(b) Âm thanh của tiếng gõ cần $\qty{1.000}{m} / \qty{343}{m/s} = \qty{0.0029}{s}$ để đến điện thoại, nên đồng hồ bấm giờ bắt đầu muộn. Thời gian rơi là $\qty{0.449}{s} + \qty{0.0029}{s} = \qty{0.4519}{s}$, và $g = 2 \times \qty{1.000}{m} / (\qty{0.4519}{s})^2 = \qty{9.79}{m/s^2}$.

(c) $(9{,}793 - 9{,}921) / 9{,}921 = -0{,}013$: phép hiệu chỉnh làm $g$ giảm 1,3 phần trăm. Nó nhỏ, nhưng nó đẩy mọi số đọc về cùng một phía.
:::

::: answer exr:ffa-lab-second
(a) $\qty{0.3047}{s^2} \pm \qty{0.0044}{s^2}$. (b) $g = \qty{9.81}{m/s^2}$. (c) \qty{9.99}{m/s^2} và \qty{9.67}{m/s^2}, nên $g = \qty{9.81}{m/s^2} \pm \qty{0.16}{m/s^2}$.
:::

::: solution exr:ffa-lab-second
(a) $t^2 = (\qty{0.552}{s})^2 = \qty{0.3047}{s^2}$, và độ bất định của nó là $2t\,\delta t = 2 \times \qty{0.552}{s} \times \qty{0.004}{s} = \qty{0.0044}{s^2}$.

(b) Các giá trị của $t^2$ là 0,0630; 0,0918; 0,1289; 0,1608 và \qty{0.3047}{s^2}, và $2h$ là 0,630; 0,904; 1,256; 1,572 và \qty{2.994}{m}. Đường thẳng tốt nhất đi qua gốc tọa độ có độ dốc $\sum t^2 \cdot 2h / \sum t^4$, nên $g = \qty{9.81}{m/s^2}$. Riêng điểm cao nhất cho $\qty{2.994}{m} / \qty{0.3047}{s^2} = \qty{9.83}{m/s^2}$.

(c) Thanh sai số của $2h$ là \qty{0.006}{m}. Đường dốc nhất đi qua góc trên bên trái của hộp sai số của điểm cao nhất, ở $\qty{0.3047}{s^2} - \qty{0.0044}{s^2} = \qty{0.3003}{s^2}$ và $2h = \qty{3.000}{m}$: độ dốc của nó là \qty{9.99}{m/s^2}. Đường ít dốc nhất đi qua góc dưới bên phải, ở \qty{0.3091}{s^2} và \qty{2.988}{m}: độ dốc của nó là \qty{9.67}{m/s^2}. Một nửa hiệu số là \qty{0.16}{m/s^2}, nên $g = \qty{9.81}{m/s^2} \pm \qty{0.16}{m/s^2}$.
:::

::: answer exr:ffa-top
(a) Đúng. (b) Sai: gia tốc là $a_y = -g$, hướng xuống. (c) Sai: trọng lượng tác dụng lên quả bóng. (d) Đúng: lực duy nhất là trọng lượng, và gia tốc là $g$ hướng xuống.
:::

::: solution exr:ffa-top
(a) Đúng. Vận tốc đổi từ hướng lên sang hướng xuống, và nó bằng không trong một thời điểm.

(b) Sai. Ở điểm cao nhất, vận tốc thay đổi với cùng tốc độ như ở mọi nơi khác, nên ở đó cũng có $a_y = -g$ (@sec:ffa-throw-up).

(c) Sai. Trọng lượng của quả bóng tác dụng ở mọi nơi, kể cả ở điểm cao nhất. Lực của tay chỉ tác dụng trong lúc tay chạm vào quả bóng.

(d) Đúng. Rơi tự do là chuyển động chỉ dưới tác dụng của trọng lượng, bỏ qua không khí. Điều đó đúng trên đường lên, ở điểm cao nhất và trên đường xuống.
:::

::: answer exr:ffa-deep-well
(a) \qty{44.1}{m}. (b) \qty{40.7}{m}. (c) Sai số của (a) là \qty{3.4}{m}, khoảng 8 phần trăm, so với \qty{1.0}{m}, khoảng 6 phần trăm, ở cái giếng của @ex:ffa-well. Thời gian của âm thanh quan trọng hơn với một cái giếng sâu hơn.
:::

::: hint exr:ffa-deep-well
Làm theo @ex:ffa-well. Thời gian đo được là thời gian rơi $t_f$ cộng với thời gian của âm thanh, $h/(\qty{343}{m/s})$, với $h = \frac{1}{2} g t_f^2$. Điều này cho một phương trình bậc hai theo $t_f$; hãy giữ nghiệm dương của nó. Với (c), thời gian của âm thanh tăng theo độ sâu, trong khi thời gian rơi chỉ tăng theo căn bậc hai của độ sâu.
:::

::: answer exr:ffa-reaction-ruler
(a) \qty{0.19}{s}. (b) \qty{0.10}{s} ở \qty{4.9}{cm}, \qty{0.15}{s} ở \qty{11.0}{cm} và \qty{0.20}{s} ở \qty{19.6}{cm}; vạch \qty{30}{cm} ứng với \qty{0.25}{s}. (c) Quãng đường đã rơi tăng theo bình phương của thời gian, nên những bước thời gian bằng nhau cần những đoạn thước ngày càng dài.
:::

::: hint exr:ffa-reaction-ruler
Cây thước được thả từ trạng thái đứng yên, nên số đọc ở ngón tay bạn là độ cao $h$ mà nó đã rơi trong thời gian phản xạ của bạn. Với (a), dùng @eq:ffa-fall-time. Với (b), hãy đảo phương trình lại: $h = \frac{1}{2} g t^2$ cho vạch ứng với mỗi thời gian.
:::

::: answer exr:ffa-report-height
Không. Một lần rơi \qty{1.6}{m} sẽ kéo dài \qty{1.41}{s}, tức là 42 khung hình, còn phim cho thấy 36. Với 36 khung hình, độ cao là \qty{1.17}{m}, gần với 2,9 lần chiều dài cái búa.
:::

::: hint exr:ffa-report-height
Tìm thời gian của một lần rơi \qty{1.6}{m} với \qty{1.62}{m/s^2}, và đổi nó ra số khung hình. Sau đó làm theo chiều ngược lại: tìm độ cao mà 36 khung hình cho, và so sánh nó với độ cao của cái búa tính theo chiều dài cái búa.
:::

::: answer exr:ffa-phone-ledge
(a) Âm thanh lúc chạm sàn, muộn \qty{4.4}{ms}. (b) \qty{0.557}{s} và \qty{9.66}{m/s^2}, nhỏ hơn 1,6 phần trăm. (c) Ở chỗ cách đều chỗ gõ và chỗ chạm sàn, ví dụ trên một giá đỡ ở một nửa độ cao.
:::

::: hint exr:ffa-phone-ledge
Bây giờ chỗ gõ ở cạnh điện thoại, còn chỗ chạm sàn ở cách xa \qty{1.50}{m}. Tìm thời gian rơi thật bằng $t = \sqrt{2h/g}$, cộng thêm độ trễ của âm thanh, và đưa thời gian mới vào $g = 2h/t^2$. Với (c), hãy nghĩ xem điều gì xảy ra với khoảng thời gian giữa hai âm thanh khi cả hai đều đến muộn cùng một lượng.
:::
