---
title: Lời giải
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/solutions.md
source_hash: "62a69910"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:acc-ready
1. Độ dốc là $(14 - 4)/(5 - 0) = 10/5 = 2$, và đường thẳng cắt trục $y$ tại 4, nên $y = 2x + 4$.
2. Thay $y = 3x$ vào $x + y = 8$: $4x = 8$, nên $x = 2$ và $y = 6$.
3. $t = \dfrac{-2 \pm \sqrt{4 + 32}}{2} = \dfrac{-2 \pm 6}{2}$, nên $t = 2$ hoặc $t = -4$. Kiểm tra: $(t - 2)(t + 4) = t^2 + 2t - 8$.
4. Nó không phải là đường thẳng. Nó là một đường cong bắt đầu nằm ngang ở gốc tọa độ rồi dốc dần lên: nó đi qua (1; 1), (2; 4) và (3; 9).
5. $v = (\qty{70}{m} - \qty{10}{m}) / \qty{4}{s} = \qty{15}{m/s}$.
:::

::: answer chk:acc-changing-velocity
1. $a = (\qty{16}{m/s} - \qty{10}{m/s}) / \qty{12}{s} = \qty{6}{m/s} / \qty{12}{s} = \qty{0.5}{m/s^2}$.
2. Vật chậm dần, vì $v$ và $a$ trái dấu. Vật chuyển động theo chiều âm và mất \qty{2}{m/s} tốc độ trong mỗi giây.
3. Vật chuyển động theo chiều dương và chậm dần. Vận tốc của nó giảm \qty{3}{m/s} trong mỗi giây.
:::

::: answer chk:acc-velocity-graphs
1. Độ dốc bằng 0, nên $a = 0$. Vật chuyển động đều với tốc độ \qty{4}{m/s} theo chiều âm.
2. $a = (\qty{2}{m/s} - (\qty{-6}{m/s})) / \qty{4}{s} = \qty{8}{m/s} / \qty{4}{s} = \qty{2}{m/s^2}$. Vận tốc bằng 0 khi nó đã tăng thêm \qty{6}{m/s}, tức sau $\qty{6}{m/s} / \qty{2}{m/s^2} = \qty{3}{s}$.
3. Trong khoảng thời gian đó, đồ thị nằm trên trục thời gian, ở $v = 0$. Một đồ thị nằm ngang ở độ cao khác nghĩa là vận tốc không đổi, không phải là đứng yên.
:::

::: answer chk:acc-area
1. Hình chữ nhật dưới đường nằm ngang, với chiều cao \qty{5}{m/s} và chiều rộng \qty{6}{s}. Diện tích của nó là $\qty{5}{m/s} \times \qty{6}{s} = \qty{30}{m}$.
2. Diện tích dưới đồ thị là một tam giác: $\frac{1}{2} \times \qty{4}{s} \times \qty{10}{m/s} = \qty{20}{m}$.
3. Nó cộng thêm \qty{-6}{m}: trong phần đó vật đi \qty{6}{m} theo chiều âm.
:::

::: answer chk:acc-equations
1. @eq:acc-v2, $v^2 = v_0^2 + 2a\,\Delta x$. Phương trình này không chứa $t$, đại lượng mà bạn không biết.
2. Với @eq:acc-v, $v = \qty{2.0}{m/s} + \qty{0.50}{m/s^2} \times \qty{4.0}{s} = \qty{4.0}{m/s}$.
3. Không. Bốn phương trình chỉ đúng khi gia tốc không đổi. Hãy vẽ đồ thị vận tốc theo thời gian và tìm diện tích dưới nó, chẳng hạn bằng các dải mỏng như trong @fig:acc-strips.
:::

::: answer chk:acc-stopping
1. $\qty{26.82}{m/s} \times \qty{0.67}{s} = \qty{18.0}{m}$. Bảng cho \qty{18}{m}.
2. $(\qty{20}{m/s})^2 / (2 \times \qty{5.0}{m/s^2}) = \qty{40}{m}$. Từ \qty{10}{m/s} thì quãng đường là $(\qty{10}{m/s})^2 / (2 \times \qty{5.0}{m/s^2}) = \qty{10}{m}$, chỉ bằng một phần tư.
3. Quãng đường phản xạ tăng gấp đôi, vì nó tỉ lệ với $v$. Quãng đường phanh tăng gấp bốn, vì nó tỉ lệ với $v^2$. Tổng là tổng của hai phần. Vì vậy nó tăng lên một số lần nằm giữa 2 và 4, nếu thời gian phản xạ và gia tốc hãm không đổi.
:::

::: answer chk:acc-ramp-lab
1. Quãng đường từ trạng thái đứng yên tỉ lệ với $t^2$, nên trong \qty{2.0}{s} bóng lăn được $4 \times \qty{0.40}{m} = \qty{1.6}{m}$. Chỉ riêng trong giây thứ hai, bóng lăn được $\qty{1.6}{m} - \qty{0.40}{m} = \qty{1.2}{m}$, gấp ba lần giây đầu, đúng như các số lẻ của Galileo.
2. Từ trạng thái đứng yên với gia tốc không đổi, $\Delta x = \frac{1}{2} a t^2$. Khi vẽ theo $t$, các điểm nằm trên một đường cong, khó kiểm tra bằng mắt. Khi vẽ theo $t^2$, các điểm nằm trên một đường thẳng đi qua gốc tọa độ nếu gia tốc không đổi, và độ dốc của đường thẳng là $a/2$.
3. Độ dốc là $a/2$, nên $a = 2 \times \qty{0.15}{m/s^2} = \qty{0.30}{m/s^2}$.
:::

## Bài tập

::: answer exr:acc-sprinter
(a) \qty{5.0}{m/s^2}. (b) \qty{8.3}{m/s^2}. (c) Con báo săn, lớn hơn khoảng 1,7 lần.
:::

::: solution exr:acc-sprinter
(a) $a = \Delta v / \Delta t = \qty{9.0}{m/s} / \qty{1.8}{s} = \qty{5.0}{m/s^2}$.

(b) Trước hết đổi đơn vị: $\qty{90}{km/h} = 90/3{,}6\ \mathrm{m/s} = \qty{25}{m/s}$. Khi đó $a = \qty{25}{m/s} / \qty{3.0}{s} = \qty{8.33}{m/s^2}$, khoảng \qty{8.3}{m/s^2}.

(c) Con báo săn có gia tốc trung bình lớn hơn: $\qty{8.33}{m/s^2} / \qty{5.0}{m/s^2} = 1{,}67$, nên lớn hơn khoảng 1,7 lần. Kiểm tra: con báo tăng được gần gấp ba tốc độ, trong thời gian chưa đến gấp đôi.
:::

::: answer exr:acc-motion-diagrams
A: $v > 0$, $a > 0$, nhanh dần. B: $v > 0$, $a < 0$, chậm dần. C: $v < 0$, $a < 0$, nhanh dần. D: $v < 0$, $a > 0$, chậm dần.
:::

::: solution exr:acc-motion-diagrams
Hướng từ chấm lúc 0 s đến chấm lúc 4 s cho dấu của vận tốc. Khoảng cách giữa các chấm cho thấy tốc độ: trong mỗi giây vật đi được một khoảng cách như vậy.

A: các chấm đi sang phải, nên $v > 0$. Các khoảng cách lớn dần, nên vật nhanh dần, và $a$ cùng dấu với $v$: $a > 0$.

B: các chấm đi sang phải, nên $v > 0$. Các khoảng cách nhỏ dần, nên vật chậm dần, và $a$ trái dấu với $v$: $a < 0$.

C: các chấm đi sang trái, nên $v < 0$. Các khoảng cách lớn dần, nên vật nhanh dần và $a < 0$, cùng dấu với $v$.

D: các chấm đi sang trái, nên $v < 0$. Các khoảng cách nhỏ dần, nên vật chậm dần và $a > 0$. Kiểm tra: trong C và D gia tốc trái dấu nhau, nhưng cả hai vật đều đi sang trái. Chỉ riêng dấu của $a$ không cho bạn biết vật nhanh dần hay không.
:::

::: answer exr:acc-bounce
(a) $\Delta v = \qty{-10}{m/s}$. (b) $a = \qty{-200}{m/s^2}$. (c) Vận tốc đổi dấu, nên độ biến thiên là $\qty{-4.0}{m/s} - \qty{6.0}{m/s}$, không phải $\qty{4.0}{m/s} - \qty{6.0}{m/s}$.
:::

::: solution exr:acc-bounce
(a) Chiều hướng vào tường là chiều dương, nên vận tốc trước là $+\qty{6.0}{m/s}$ và vận tốc sau là $\qty{-4.0}{m/s}$. Độ biến thiên là $\Delta v = \qty{-4.0}{m/s} - \qty{6.0}{m/s} = \qty{-10}{m/s}$.

(b) $a = \Delta v / \Delta t = \qty{-10}{m/s} / \qty{0.050}{s} = \qty{-200}{m/s^2}$. Gia tốc hướng ra xa tường, theo chiều mà tường đẩy quả bóng.

(c) Bạn ấy đã trừ các tốc độ, mà tốc độ thì không có dấu. Quả bóng trước hết mất \qty{6.0}{m/s} hướng vào tường, rồi được thêm \qty{4.0}{m/s} hướng ra xa tường. Vậy tổng cộng vận tốc của nó thay đổi $\qty{6.0}{m/s} + \qty{4.0}{m/s} = \qty{10}{m/s}$. Kiểm tra: một quả bóng dừng hẳn ở tường chỉ thay đổi vận tốc \qty{6.0}{m/s}. Quả bóng bật lại thì thay đổi nhiều hơn.
:::

::: answer exr:acc-graph-read
(a) \qty{2}{m/s^2}, 0, \qty{-3}{m/s^2} và 0. (b) Từ \qty{4}{s} đến \qty{9}{s}, và từ \qty{11}{s} đến \qty{16}{s}. (c) \qty{24}{m}. (d) \qty{108}{m}.
:::

::: solution exr:acc-graph-read
(a) Mỗi phần là một đoạn thẳng, nên gia tốc của nó là độ dốc của nó. Từ 0 đến \qty{4}{s}: $(\qty{10}{m/s} - \qty{2}{m/s}) / \qty{4}{s} = \qty{2}{m/s^2}$. Từ \qty{4}{s} đến \qty{9}{s} đường nằm ngang: $a = 0$. Từ \qty{9}{s} đến \qty{11}{s}: $(\qty{4}{m/s} - \qty{10}{m/s}) / \qty{2}{s} = \qty{-3}{m/s^2}$. Từ \qty{11}{s} đến \qty{16}{s} đường lại nằm ngang: $a = 0$.

(b) Trong hai phần nằm ngang, từ \qty{4}{s} đến \qty{9}{s} và từ \qty{11}{s} đến \qty{16}{s}. Xe máy vẫn chuyển động trong cả hai phần, với \qty{10}{m/s} và \qty{4}{m/s}: gia tốc bằng 0 không có nghĩa là đứng yên.

(c) Diện tích dưới phần thứ nhất gồm một hình chữ nhật $\qty{2}{m/s} \times \qty{4}{s} = \qty{8}{m}$ và một tam giác $\frac{1}{2} \times \qty{4}{s} \times \qty{8}{m/s} = \qty{16}{m}$, nên $\Delta x = \qty{24}{m}$.

(d) Ba phần còn lại cộng thêm $\qty{10}{m/s} \times \qty{5}{s} = \qty{50}{m}$, rồi $\frac{1}{2}(\qty{10}{m/s} + \qty{4}{m/s}) \times \qty{2}{s} = \qty{14}{m}$, rồi $\qty{4}{m/s} \times \qty{5}{s} = \qty{20}{m}$. Tổng cộng $\Delta x = \qty{24}{m} + \qty{50}{m} + \qty{14}{m} + \qty{20}{m} = \qty{108}{m}$. Kiểm tra: vận tốc trung bình là $\qty{108}{m} / \qty{16}{s} = \qty{6.75}{m/s}$, nằm giữa vận tốc nhỏ nhất và lớn nhất trên đồ thị.
:::

::: answer exr:acc-lift
(a) Đi lên từ 0 đến \qty{10}{s}, đứng yên từ \qty{10}{s} đến \qty{12}{s}, đi xuống từ \qty{12}{s} đến \qty{18}{s}. (b) \qty{1}{m/s^2} và \qty{-1}{m/s^2}. (c) $\Delta x = +\qty{8}{m}$ và $s = \qty{24}{m}$. Thang máy ở trên tầng trệt \qty{8}{m}.
:::

::: solution exr:acc-lift
(a) Thang máy đi lên khi $v > 0$, từ 0 đến \qty{10}{s}. Nó đứng yên khi $v = 0$, từ \qty{10}{s} đến \qty{12}{s}. Nó đi xuống khi $v < 0$, từ \qty{12}{s} đến \qty{18}{s}.

(b) Từ 0 đến \qty{2}{s}: $a = \qty{2}{m/s} / \qty{2}{s} = \qty{1}{m/s^2}$. Từ \qty{12}{s} đến \qty{14}{s}: $a = (\qty{-2}{m/s} - 0) / \qty{2}{s} = \qty{-1}{m/s^2}$. Trong khoảng này vận tốc cũng âm. Vận tốc và gia tốc cùng dấu, nên thang máy nhanh dần, theo chiều đi xuống.

(c) Diện tích phía trên trục là một hình thang có hai cạnh song song \qty{10}{s} và \qty{6}{s} và chiều cao \qty{2}{m/s}: $\frac{1}{2}(\qty{10}{s} + \qty{6}{s}) \times \qty{2}{m/s} = \qty{16}{m}$. Diện tích phía dưới trục là một hình thang có hai cạnh \qty{6}{s} và \qty{2}{s}: $\frac{1}{2}(\qty{6}{s} + \qty{2}{s}) \times \qty{2}{m/s} = \qty{8}{m}$, được tính là \qty{-8}{m}. Vậy $\Delta x = \qty{16}{m} - \qty{8}{m} = +\qty{8}{m}$, và $s = \qty{16}{m} + \qty{8}{m} = \qty{24}{m}$. Thang máy xuất phát ở tầng trệt, nên lúc \qty{18}{s} nó ở trên tầng trệt \qty{8}{m}. Kiểm tra: thang máy đi lên \qty{16}{m} và chỉ đi xuống lại một nửa quãng đó.
:::

::: answer exr:acc-match
(a) với (e), (b) với (f), (c) với (d).
:::

::: solution exr:acc-match
Độ dốc của mỗi đồ thị vị trí theo thời gian là vận tốc. Vì vậy hãy so sánh độ dốc của (d), (e) và (f) với độ cao của (a), (b) và (c).

(a) Vận tốc không đổi và dương, nên đồ thị vị trí theo thời gian có cùng một độ dốc dương ở mọi chỗ. Đó là đường thẳng (e).

(b) Vận tốc bắt đầu từ 0 và tăng dần. Đồ thị vị trí theo thời gian bắt đầu nằm ngang rồi dốc dần lên, nên nó cong lên: (f).

(c) Vận tốc bắt đầu dương rồi giảm về 0. Đồ thị vị trí theo thời gian bắt đầu dốc rồi thoải dần, cho đến khi tiếp tuyến của nó nằm ngang ở cuối: (d). Kiểm tra: trong (d) vị trí không bao giờ giảm, vì vận tốc trong (c) không bao giờ âm.
:::

::: answer exr:acc-train
(a) Một đoạn thẳng đi lên từ 0 đến \qty{20}{m/s} trong \qty{40}{s}, một đoạn nằm ngang trong \qty{60}{s}, và một đoạn thẳng đi xuống về 0 trong \qty{20}{s}. (b) \qty{120}{s}. (c) \qty{1800}{m}, tức \qty{1.8}{km}.
:::

::: solution exr:acc-train
(a) Tăng tốc mất $t = \qty{20}{m/s} / \qty{0.50}{m/s^2} = \qty{40}{s}$, và phanh mất $t = \qty{20}{m/s} / \qty{1.0}{m/s^2} = \qty{20}{s}$. Đồ thị đi lên theo một đường thẳng từ 0 đến \qty{20}{m/s} lúc \qty{40}{s} và nằm ngang đến \qty{100}{s}. Sau đó nó đi xuống theo một đường thẳng về 0 lúc \qty{120}{s}.

(b) $\qty{40}{s} + \qty{60}{s} + \qty{20}{s} = \qty{120}{s}$.

(c) Quãng đường là diện tích dưới đồ thị. Tam giác thứ nhất cho $\frac{1}{2} \times \qty{40}{s} \times \qty{20}{m/s} = \qty{400}{m}$, hình chữ nhật cho $\qty{20}{m/s} \times \qty{60}{s} = \qty{1200}{m}$, và tam giác cuối cho $\frac{1}{2} \times \qty{20}{s} \times \qty{20}{m/s} = \qty{200}{m}$. Tổng cộng $\qty{400}{m} + \qty{1200}{m} + \qty{200}{m} = \qty{1800}{m}$. Kiểm tra: tốc độ trung bình là $\qty{1800}{m} / \qty{120}{s} = \qty{15}{m/s}$, nhỏ hơn tốc độ lớn nhất, đúng như phải thế.
:::

::: answer exr:acc-takeoff
(a) \qty{1.6}{m/s^2}. (b) \qty{50}{s}.
:::

::: solution exr:acc-takeoff
(a) Chưa biết thời gian, nên dùng @eq:acc-v2 với $v_0 = 0$, $v = \qty{80}{m/s}$ và $\Delta x = \qty{2000}{m}$: $a = v^2 / (2\,\Delta x) = (\qty{80}{m/s})^2 / (2 \times \qty{2000}{m}) = \qty{1.6}{m/s^2}$.

(b) Với @eq:acc-v, $t = (v - v_0)/a = \qty{80}{m/s} / \qty{1.6}{m/s^2} = \qty{50}{s}$. Kiểm tra bằng @eq:acc-x-mean: $\frac{1}{2} \times \qty{80}{m/s} \times \qty{50}{s} = \qty{2000}{m}$, đúng bằng chiều dài quãng chạy đà.
:::

::: answer exr:acc-ramp-ball
(a) \qty{3.75}{m}. (b) Lúc \qty{1.0}{s} khi đi lên và lúc \qty{4.0}{s} khi lăn xuống. (c) $+\qty{1.8}{m/s}$ và \qty{-1.8}{m/s}.
:::

::: solution exr:acc-ramp-ball
(a) Ở điểm cao nhất, bóng dừng lại trong một khoảnh khắc, nên ở đó $v = 0$. Chưa biết thời gian, nên dùng @eq:acc-v2: $0 = v_0^2 + 2a\,\Delta x$, nên $\Delta x = -v_0^2 / (2a) = -(\qty{3.0}{m/s})^2 / (2 \times \qty{-1.2}{m/s^2}) = \qty{3.75}{m}$.

(b) Dùng @eq:acc-x với $\Delta x = \qty{2.4}{m}$: $2{,}4 = 3{,}0\,t - 0{,}6\,t^2$, với $t$ tính bằng giây. Chuyển mọi số hạng về một vế và chia cho 0,6: $t^2 - 5t + 4 = 0$. Phương trình này phân tích được thành $(t - 1)(t - 4) = 0$, nên $t = \qty{1.0}{s}$ hoặc $t = \qty{4.0}{s}$. Cả hai nghiệm đều sau lúc xuất phát, nên cả hai đều là đáp số. Bóng đi qua điểm cách \qty{2.4}{m} theo chiều lên dốc một lần khi đi lên và một lần nữa khi lăn xuống.

(c) Với @eq:acc-v: lúc \qty{1.0}{s}, $v = \qty{3.0}{m/s} - \qty{1.2}{m/s^2} \times \qty{1.0}{s} = +\qty{1.8}{m/s}$, hướng lên dốc. Lúc \qty{4.0}{s}, $v = \qty{3.0}{m/s} - \qty{1.2}{m/s^2} \times \qty{4.0}{s} = \qty{-1.8}{m/s}$, hướng xuống dốc. Kiểm tra: bóng có cùng tốc độ ở cùng một điểm khi đi lên và khi lăn xuống. Bóng ở điểm cao nhất lúc $t = \qty{3.0}{m/s} / \qty{1.2}{m/s^2} = \qty{2.5}{s}$, đúng giữa hai thời điểm đó.
:::

::: answer exr:acc-catch-up
(a) Sau \qty{6.0}{s}, cách đèn \qty{36}{m}. (b) Ô tô chạy với tốc độ \qty{12}{m/s}, gấp đôi \qty{6.0}{m/s}.
:::

::: hint exr:acc-catch-up
Đặt $x = 0$ ở chỗ đèn và $t = 0$ lúc đèn chuyển xanh. Viết vị trí của mỗi xe theo $t$ và cho hai biểu thức bằng nhau: một nghiệm là lúc xuất phát. Với câu (b), vẽ cả hai đồ thị vận tốc theo thời gian trên cùng một hệ trục. Hai xe có cùng độ dịch chuyển khi hai diện tích bằng nhau. Đó là tam giác dưới đường của ô tô và hình chữ nhật dưới đường của người đi xe đạp.
:::

::: answer exr:acc-think
(a) \qty{15.0}{m}, bằng \qty{15}{m} của bảng. (b) \qty{44.7}{m}, xa gấp ba lần.
:::

::: solution exr:acc-think
(a) Ô tô giữ nguyên tốc độ trong lúc người lái xe phản xạ, nên quãng đường phản xạ là $v t_r = \qty{22.35}{m/s} \times \qty{0.67}{s} = \qty{15.0}{m}$. Bảng cho \qty{15}{m}.

(b) $v t_r = \qty{22.35}{m/s} \times \qty{2.0}{s} = \qty{44.7}{m}$. Ô tô đi gần \qty{45}{m} trước khi phanh bắt đầu tác dụng. Quãng đường này gần bằng cả quãng đường dừng xe của bảng ở tốc độ này, \qty{53}{m}.
:::

::: answer exr:acc-stop-graph
(a) \qty{0.8}{s} và \qty{16}{m}. (b) \qty{5.0}{m/s^2}. (c) \qty{40}{m}. (d) \qty{56}{m}.
:::

::: solution exr:acc-stop-graph
(a) Đường nằm ngang ở \qty{20}{m/s} từ 0 đến \qty{0.8}{s}, nên thời gian phản xạ là \qty{0.8}{s}. Quãng đường phản xạ là diện tích hình chữ nhật dưới phần nằm ngang, $\qty{20}{m/s} \times \qty{0.8}{s} = \qty{16}{m}$.

(b) Vận tốc giảm từ \qty{20}{m/s} về 0 trong $\qty{4.8}{s} - \qty{0.8}{s} = \qty{4.0}{s}$. Độ dốc là $\qty{-20}{m/s} / \qty{4.0}{s} = \qty{-5.0}{m/s^2}$, nên độ lớn của gia tốc hãm là \qty{5.0}{m/s^2}.

(c) Quãng đường phanh là diện tích tam giác dưới phần đi xuống, $\frac{1}{2} \times \qty{4.0}{s} \times \qty{20}{m/s} = \qty{40}{m}$. Phương trình $v^2/(2a) = (\qty{20}{m/s})^2 / (2 \times \qty{5.0}{m/s^2}) = \qty{40}{m}$ cho cùng giá trị.

(d) Quãng đường dừng xe là $\qty{16}{m} + \qty{40}{m} = \qty{56}{m}$.
:::

::: answer exr:acc-triple-speed
(a) Phản xạ \qty{18}{m}, phanh \qty{54}{m}, dừng xe \qty{72}{m}. (b) Bảng cho \qty{18}{m}, \qty{55}{m} và \qty{73}{m}. (c) Cùng thời gian phản xạ và cùng gia tốc hãm không đổi ở cả hai tốc độ, trên cùng một con đường.
:::

::: solution exr:acc-triple-speed
(a) Quãng đường phản xạ $v t_r$ tỉ lệ với $v$, nên ở tốc độ gấp ba nó là $3 \times \qty{6}{m} = \qty{18}{m}$. Quãng đường phanh $v^2/(2a)$ tỉ lệ với $v^2$, nên nó là $3^2 \times \qty{6}{m} = \qty{54}{m}$. Quãng đường dừng xe là $\qty{18}{m} + \qty{54}{m} = \qty{72}{m}$.

(b) Bảng cho \qty{18}{m}, \qty{55}{m} và \qty{73}{m}. Các dự đoán khớp đến \qty{1}{m}, đúng bằng mức làm tròn của bảng.

(c) Người lái xe phải có cùng thời gian phản xạ ở cả hai tốc độ. Ô tô phải phanh với cùng gia tốc hãm không đổi, trên cùng mặt đường và trong cùng thời tiết. Các hệ số 3 và 9 chỉ đúng khi đó.
:::

::: answer exr:acc-hazard
(a) Có. Nó dừng trong \qty{22.8}{m}, cách quả bóng \qty{2.2}{m}. (b) \qty{12.3}{m/s}, khoảng \qty{44}{km/h}.
:::

::: solution exr:acc-hazard
(a) Quãng đường phản xạ là $\qty{13.41}{m/s} \times \qty{0.67}{s} = \qty{8.99}{m}$. Quãng đường phanh là $(\qty{13.41}{m/s})^2 / (2 \times \qty{6.5}{m/s^2}) = \qty{13.8}{m}$. Ô tô dừng trong \qty{22.8}{m}, cách quả bóng \qty{2.2}{m}.

(b) Quãng đường phản xạ là $\qty{17.88}{m/s} \times \qty{0.67}{s} = \qty{11.98}{m}$, nên ô tô chỉ phanh được $\qty{25}{m} - \qty{11.98}{m} = \qty{13.02}{m}$ trước khi đến chỗ quả bóng. Với $a$ là độ lớn của gia tốc hãm, $v^2 = v_0^2 - 2 a \Delta x$ cho tốc độ ở chỗ quả bóng.

$$v^2 = (\qty{17.88}{m/s})^2 - 2 \times \qty{6.5}{m/s^2} \times \qty{13.02}{m} = \qty{150.5}{m^2/s^2}$$

Vậy $v = \qty{12.3}{m/s}$, tức \qty{44}{km/h}. Ô tô cần \qty{36.6}{m} để dừng từ 40 dặm/giờ (mph), và khi đến chỗ quả bóng nó vẫn chạy với khoảng 27 mph.
:::

::: answer exr:acc-two-rows-20-50
$t_r = \qty{0.66}{s}$ và $a = \qty{6.5}{m/s^2}$, giống đường xu hướng đi qua cả sáu hàng đến hai chữ số có nghĩa.
:::

::: solution exr:acc-two-rows-20-50
Chia mỗi quãng đường dừng xe cho tốc độ của nó: $\qty{12}{m} / \qty{8.94}{m/s} = \qty{1.342}{s}$ và $\qty{53}{m} / \qty{22.35}{m/s} = \qty{2.371}{s}$. Mỗi giá trị là $d/v = t_r + v/(2a)$. Lấy giá trị thứ hai trừ giá trị thứ nhất.

$$\qty{2.371}{s} - \qty{1.342}{s} = \frac{1}{2a} \times (\qty{22.35}{m/s} - \qty{8.94}{m/s})$$

Vậy $1/(2a) = \qty{1.029}{s} / \qty{13.41}{m/s} = \qty{0.0767}{s^2/m}$ và $a = \qty{6.52}{m/s^2}$. Khi đó $t_r = \qty{1.342}{s} - \qty{0.0767}{s^2/m} \times \qty{8.94}{m/s} = \qty{0.66}{s}$. Đường xu hướng đi qua cả sáu hàng cho \qty{0.66}{s} và \qty{6.52}{m/s^2}. Hai hàng 30 mph và 70 mph trong @ex:acc-two-rows cho \qty{0.70}{s} và \qty{6.61}{m/s^2}. Hai hàng cho các giá trị phụ thuộc vào việc bạn chọn hàng nào.
:::

::: answer exr:acc-two-second
(a) \qty{62.6}{m}, ngắn hơn \qty{96}{m} của bảng. (b) Xe phía trước cũng cần quãng đường phanh. Khi phanh như nhau, khoảng cách chỉ ngắn đi một quãng đường phản xạ, \qty{21}{m}, nên còn lại khoảng \qty{42}{m}. (c) \qty{125}{m}.
:::

::: hint exr:acc-two-second
Xe phía trước không thể dừng ngay: nó cũng phải phanh. Nếu hai xe phanh như nhau, cả hai đi cùng một quãng đường phanh. Phần nào của quãng đường dừng xe mà xe phía sau đi còn xe phía trước thì không?
:::

::: answer exr:acc-galileo-quarter
(a) Một phần tư. (b) Một phần chín.
:::

::: solution exr:acc-galileo-quarter
Từ trạng thái đứng yên với gia tốc không đổi, $\Delta x = \frac{1}{2} a t^2$, nên quãng đường tỉ lệ với bình phương của thời gian. (a) Một nửa thời gian cho $(1/2)^2 = 1/4$ chiều dài. (b) Một phần ba thời gian cho $(1/3)^2 = 1/9$ chiều dài. Galileo tìm ra kết quả thứ nhất với rãnh và đồng hồ nước của ông.
:::

::: answer exr:acc-flash
(a) \qty{0.10}{m}, \qty{0.30}{m}, \qty{0.50}{m} và \qty{0.70}{m}, theo tỉ lệ 1, 3, 5, 7: có. (b) \qty{0.80}{m/s^2}. (c) \qty{1.6}{m/s}.
:::

::: solution exr:acc-flash
(a) Các vị trí là 0, \qty{0.10}{m}, \qty{0.40}{m}, \qty{0.90}{m} và \qty{1.60}{m}. Các hiệu là \qty{0.10}{m}, \qty{0.30}{m}, \qty{0.50}{m} và \qty{0.70}{m}, tức là 1, 3, 5 và 7 lần \qty{0.10}{m}. Đó là các số lẻ của Galileo, nên gia tốc không đổi.

(b) Từ trạng thái đứng yên, $\Delta x = \frac{1}{2} a t^2$. Trong \qty{2.0}{s} bóng lăn được \qty{1.60}{m}, nên $a = 2 \times \qty{1.60}{m} / (\qty{2.0}{s})^2 = \qty{0.80}{m/s^2}$.

(c) $v = a t = \qty{0.80}{m/s^2} \times \qty{2.0}{s} = \qty{1.6}{m/s}$.
:::

::: answer exr:acc-lab-second
(a) $t^2$ lần lượt là 1,00; 2,04; 3,03; 4,04 và \qty{4.88}{s^2}. (b) Độ dốc khoảng \qty{0.31}{m/s^2}. (c) $a = \qty{0.61}{m/s^2}$, khoảng 1,5 lần \qty{0.40}{m/s^2} của tấm ván thứ nhất.
:::

::: solution exr:acc-lab-second
(a) $(\qty{1.00}{s})^2 = \qty{1.00}{s^2}$, $(\qty{1.43}{s})^2 = \qty{2.04}{s^2}$, $(\qty{1.74}{s})^2 = \qty{3.03}{s^2}$, $(\qty{2.01}{s})^2 = \qty{4.04}{s^2}$ và $(\qty{2.21}{s})^2 = \qty{4.88}{s^2}$. Đó là vị trí của các điểm trên trục nằm ngang.

(b) Các điểm nằm gần một đường thẳng đi gần gốc tọa độ. Một đường xu hướng tính từ các điểm có độ dốc \qty{0.307}{m/s^2} và cắt trục $\Delta x$ tại \qty{-0.02}{m}. Một đường kẻ bằng mắt cho độ dốc gần với giá trị này.

(c) Độ dốc là $a/2$, nên $a = 2 \times \qty{0.307}{m/s^2} = \qty{0.61}{m/s^2}$. Tấm ván dốc hơn cho gia tốc lớn hơn \qty{0.40}{m/s^2} của @lab:acc-ramp.
:::

::: answer exr:acc-lab-late
(a) \qty{1.32}{s} và \qty{2.84}{s}. (b) Mỗi điểm dịch sang phải, dịch nhiều hơn ở các vạch xa, và đường thẳng không còn đi qua gốc tọa độ. (c) Khoảng \qty{0.38}{m/s^2}, nhỏ hơn 5 phần trăm; đường xu hướng cắt trục $t^2$ tại khoảng \qty{0.2}{s^2} chứ không đi qua gốc tọa độ.
:::

::: hint exr:acc-lab-late
Thời gian thật ở mỗi vạch là $t = \sqrt{2 \Delta x / a}$ với $a = \qty{0.40}{m/s^2}$. Cộng thêm \qty{0.10}{s}, bình phương kết quả, và vẽ $\Delta x$ theo giá trị đó. Một đồ thị đúng phải đi qua gốc tọa độ, vì bóng ở điểm xuất phát lúc $t = 0$.
:::
