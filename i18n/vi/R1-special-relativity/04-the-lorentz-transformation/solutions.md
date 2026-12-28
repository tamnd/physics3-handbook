---
title: Lời giải
source: content/R1-special-relativity/04-the-lorentz-transformation/solutions.md
source_hash: "8820dceb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lrt-ready
1. $x' = x - vt$, $y' = y$, $z' = z$ và $t' = t$. Phép biến đổi ngược là $x = x' + vt'$, $y = y'$, $z = z'$ và $t = t'$.
2. $\gamma = 1/0{,}8 = 1{,}25$ khi $\beta = 0{,}6$, và $1/0{,}6 = 1{,}67$ khi $\beta = 0{,}8$.
3. $10 \times 0{,}6 = \qty{6.0}{\micro s}$.
4. $1{,}00 \times 0{,}6 = \qty{0.60}{m}$.
5. Tích bằng $(2 \times 1 + 1 \times 3, 1 \times 1 + 1 \times 3) = (5, 4)$, và định thức bằng $2 \times 1 - 1 \times 1 = 1$.
:::

::: answer chk:lrt-derivation
1. $\gamma = 5/3 = 1{,}67$. Với $vt = 0{,}8 \times 299{,}79 \times 1{,}00 = \qty{239.8}{m}$, ta có $x' = 1{,}667 \times (0 - 239{,}8) = \qty{-400}{m}$ và $t' = 1{,}667 \times (1{,}00 - 0) = \qty{1.67}{\micro s}$.
2. Thay $x = ct$ vào @eq:lrt-boost. Khi đó $x' = \gamma(c - v)t$ và $t' = \gamma(1 - v/c)t = \gamma(c - v)t/c$. Vậy $ct' = \gamma(c - v)t = x'$.
3. Thay $x = ct$ vào ánh xạ. Khi đó $x' = (c - v)t = (c - v)t'$, nên ánh sáng chuyển động với tốc độ $c - v$ trong $S'$. Khi hai hệ quy chiếu dùng chung một thời gian, các tốc độ trừ cho nhau, và không có cách chọn $x'$ nào thuộc dạng này giữ được $c$.
4. Trong $S$, $c^2t^2 - x^2 = (\qty{299.79}{m})^2$. Trong $S'$, $ct' = \tfrac{5}{3} \times \qty{299.79}{m}$ và $x' = -\tfrac{4}{3} \times \qty{299.79}{m}$. Vậy $c^2t'^2 - x'^2 = \tfrac{25 - 16}{9} \times (\qty{299.79}{m})^2 = (\qty{299.79}{m})^2$, vẫn giá trị ấy.
:::

::: answer chk:lrt-consequences
1. $\Delta t = \gamma\,\Delta t' = \qty{1.67}{s}$ và $\Delta x = \gamma v\,\Delta t' = \tfrac{5}{3} \times 0{,}8 \times \qty{2.998e8}{m} = \qty{4.0e8}{m}$.
2. $\Delta x' = \gamma\,\Delta x = 1{,}25 \times 3{,}0 = \qty{3.75}{m}$ và $\Delta t' = -\gamma v\,\Delta x/c^2 = -1{,}25 \times 0{,}6 \times 3{,}0/(2{,}998 \times 10^8) = \qty{-7.5}{ns}$.
3. $\Delta t'$ âm, nên trong $S'$ sự kiện có $x$ lớn hơn xảy ra trước.
4. Sự co độ dài nói về hai đầu của một thanh được đánh dấu cùng một lúc trong hệ quy chiếu tiến hành phép đo. Hai sự kiện ở đây xảy ra cùng một lúc trong $S$, không phải trong $S'$. Trong $S'$ chúng cách nhau \qty{7.5}{ns}, nên khoảng cách giữa chúng ở đó không phải là độ dài của bất cứ vật nào đứng yên trong $S$.
:::

::: answer chk:lrt-matrix
1. $\Lambda(0{,}8)$ có các hàng $(5/3, -4/3)$ và $(-4/3, 5/3)$. Định thức của nó bằng $25/9 - 16/9 = 1$.
2. $\tfrac{1}{3}(1, 1)$ và $3\,(1, -1)$.
3. $\beta = 1{,}2/1{,}36 = 0{,}882$ và $\gamma = 1{,}25^2 \times 1{,}36 = 2{,}125$.
4. $\Lambda(-\beta)$ đưa tọa độ trong $S'$ trở về $S$, vì $S$ chuyển động với vận tốc $-v$ dọc theo $S'$. Một chuyến sang $S'$ rồi quay về trả lại cho mỗi sự kiện đúng tọa độ ban đầu của nó, và ma trận làm việc ấy là ma trận đơn vị.
:::

## Bài tập

::: answer exr:lrt-coordinates
(a) $x' = \qty{-199}{m}$ và $t' = \qty{2.33}{\micro s}$. (b) $c^2t^2 - x^2 = \qty{4.49e5}{m^2}$ trong cả hai hệ quy chiếu.
:::

::: solution exr:lrt-coordinates
(a) Tính bằng mét, $ct = 299{,}79 \times 3{,}00 = \qty{899.4}{m}$, nên $vt = 0{,}8 \times 899{,}4 = \qty{719.5}{m}$. Với $\gamma = 5/3$, $x' = \tfrac{5}{3}(600 - 719{,}5) = \qty{-199}{m}$. Tiếp theo, $vx/c^2 = 0{,}8 \times 600/299{,}79 = \qty{1.601}{\micro s}$, và $t' = \tfrac{5}{3}(3{,}00 - 1{,}601) = \qty{2.33}{\micro s}$. (b) Trong $S$, $899{,}4^2 - 600^2 = \qty{4.49e5}{m^2}$. Trong $S'$, $ct' = 299{,}79 \times 2{,}3316 = \qty{699.0}{m}$, và $699{,}0^2 - 199{,}2^2 = \qty{4.49e5}{m^2}$.
:::

::: answer exr:lrt-inverse
$x = \gamma(x' + vt')$ và $t = \gamma(t' + vx'/c^2)$, chính là @eq:lrt-inverse.
:::

::: solution exr:lrt-inverse
Từ hai dòng, lập biểu thức $x' + vt'$: $\gamma(x - vt + vt - v^2x/c^2) = \gamma x(1 - v^2/c^2) = x/\gamma$. Vậy $x = \gamma(x' + vt')$. Lập biểu thức $t' + vx'/c^2$ theo cùng cách: $\gamma(t - vx/c^2 + vx/c^2 - v^2t/c^2) = \gamma t(1 - v^2/c^2) = t/\gamma$. Vậy $t = \gamma(t' + vx'/c^2)$. Hai dòng của $y$ và $z$ đảo ngược được ngay.
:::

::: answer exr:lrt-slow
(a) Chừng \qty{14}{ns}. (b) Chừng \qty{1.7}{\micro m}. (c) Số hạng $vx/c^2$ trong thời gian.
:::

::: solution exr:lrt-slow
(a) $vx/c^2 = 250 \times 5{,}0 \times 10^6/(2{,}998 \times 10^8)^2 = \qty{1.39e-8}{s}$, chừng \qty{14}{ns}. (b) Theo @eq:pst-gamma-small, $\gamma - 1 = \beta^2/2 = (250/2{,}998 \times 10^8)^2/2 = 3{,}5 \times 10^{-13}$. Khi đó $x(\gamma - 1) = 5{,}0 \times 10^6 \times 3{,}5 \times 10^{-13} = \qty{1.7e-6}{m}$. (c) Một đồng hồ chính xác tới một nano giây thấy được \qty{14}{ns}, nên số hạng thời gian nằm trong tầm đo. Một thay đổi \qty{1.7}{\micro m} trên \qty{5000}{km} thì không. Số hạng thời gian là bậc một theo $v/c$, còn hệ số $\gamma$ chỉ là bậc hai.
:::

::: answer exr:lrt-sideways-light
(a) $x' = -ct'$. (b) $x' = -\gamma vt$, $y' = ct$ và $t' = \gamma t$. (c) Tốc độ bằng $c$.
:::

::: solution exr:lrt-sideways-light
(a) Thay $x = -ct$ vào @eq:lrt-boost: $x' = \gamma(-ct - vt) = -\gamma(c + v)t$ và $t' = \gamma(t + vt/c) = \gamma(c + v)t/c$. Vậy $x' = -ct'$. (b) Với $x = 0$, $x' = -\gamma vt$ và $t' = \gamma t$, còn $y' = y = ct$. (c) Trong $S'$, vào thời điểm $\gamma t$, đầu sóng cách gốc tọa độ một khoảng $\sqrt{x'^2 + y'^2} = t\sqrt{\gamma^2v^2 + c^2}$. Bình phương tốc độ của nó bằng $(\gamma^2v^2 + c^2)/\gamma^2 = v^2 + c^2(1 - v^2/c^2) = c^2$. Ánh sáng chuyển động với vận tốc $-v$ dọc theo $x'$ và $c/\gamma$ dọc theo $y'$, và hai thành phần ấy hợp lại thành $c$.
:::

::: answer exr:lrt-two-lamps
(a) Đèn trước, sớm hơn \qty{2.25}{\micro s}. (b) \qty{1125}{m}. (c) Giữa hai chớp sáng, các ngọn đèn lùi lại \qty{405}{m}, và $720 + 405 = 1125$.
:::

::: solution exr:lrt-two-lamps
(a) Đặt đèn sau ở $x = 0$ và đèn trước ở $x = \qty{900}{m}$, với $\Delta t = 0$. Theo @eq:lrt-differences, $\Delta t' = -\gamma v\,\Delta x/c^2 = -1{,}25 \times 0{,}6 \times 900/299{,}79 = \qty{-2.25}{\micro s}$. Đèn trước, ở $x$ lớn hơn, chớp trước. (b) $\Delta x' = \gamma(\Delta x - v \times 0) = 1{,}25 \times 900 = \qty{1125}{m}$. (c) Trong hệ quy chiếu của tên lửa, các ngọn đèn chuyển động lùi với tốc độ $0{,}6c$. Giữa chớp của đèn trước và chớp của đèn sau, chúng đi được $0{,}6 \times 299{,}79 \times 2{,}25 = \qty{405}{m}$. Khi đèn sau chớp, nó ở sau đèn trước \qty{720}{m}. Đèn trước đã lùi \qty{405}{m} khỏi chỗ nó chớp. Vậy hai chớp sáng cách nhau $720 + 405 = \qty{1125}{m}$. Khoảng cách giữa hai chớp sáng xảy ra vào hai thời điểm khác nhau không phải là độ dài của dãy đèn.
:::

::: answer exr:lrt-rod-marks
(a) Ở $x = 0$ và $x = \qty{1.20}{m}$. (b) $t' = \qty{-5.34}{ns}$. (c) Ở $x' = \qty{0.72}{m}$. (d) Trên cây thước chuyển động, hai vạch dấu cách nhau \qty{1.20}{m}, và $1{,}20/\gamma = \qty{0.72}{m}$.
:::

::: hint exr:lrt-rod-marks
Với (a) và (b), các vạch dấu được vạch lúc $t = 0$, nên hãy thay $t = 0$ vào hai dòng của @eq:lrt-boost. Với (c), từ lúc được vạch, vạch dấu chuyển động cùng cây thước.
:::

::: solution exr:lrt-rod-marks
(a) Với $t = 0$, $x' = \gamma x$, nên $x = x'/\gamma$. Ở tốc độ $0{,}8c$, $\gamma = 5/3$, nên các vạch dấu nằm ở $x = 0$ và $x = 2{,}00 \times 0{,}6 = \qty{1.20}{m}$. (b) Dòng thời gian cho $t' = \gamma(0 - vx/c^2) = -\tfrac{5}{3} \times 0{,}8 \times 1{,}20/(2{,}998 \times 10^8) = \qty{-5.34e-9}{s}$. Vạch dấu ở đầu trước được vạch sớm hơn $t' = 0$ một khoảng \qty{5.34}{ns}. (c) Ánh sáng đi được \qty{0.2998}{m} trong một nano giây, nên trong \qty{5.34}{ns} cây thước lùi $0{,}8 \times 0{,}2998 \times 5{,}34 = \qty{1.28}{m}$. Vạch dấu ở đầu trước được vạch tại $x' = \qty{2.00}{m}$, nên lúc $t' = 0$ nó ở $2{,}00 - 1{,}28 = \qty{0.72}{m}$. (d) Vạch dấu ở đầu sau được vạch tại $x' = 0$ lúc $t' = 0$. Vậy tại cùng một thời điểm của $S'$, hai vạch dấu cách nhau \qty{0.72}{m}. Trên cây thước chúng cách nhau \qty{1.20}{m}, mà cây thước chuyển động với tốc độ $0{,}8c$ trong $S'$, nên đối với $S'$ khoảng cách ấy co lại còn $1{,}20 \times 0{,}6 = \qty{0.72}{m}$. Mỗi hệ quy chiếu đều thấy độ dài của hệ kia ngắn lại, và độ trễ giữa hai lần vạch dấu làm hai cách kể khớp với nhau.
:::

::: answer exr:lrt-rocket-flash
(a) $t = \qty{1.25}{\micro s}$ và $x = \qty{225}{m}$. (b) Lúc $t = \qty{2.00}{\micro s}$. (c) Cứ \qty{2.00}{\micro s} một lần, bằng hệ số $\gamma(1 + \beta) = 2$ của @eq:lrt-light-rays nhân với chu kì trên tên lửa.
:::

::: solution exr:lrt-rocket-flash
(a) Ngọn đèn ở $x' = 0$, nên @eq:lrt-inverse cho $t = \gamma t' = 1{,}25 \times 1{,}00 = \qty{1.25}{\micro s}$ và $x = \gamma vt' = 1{,}25 \times 0{,}6 \times 299{,}79 \times 1{,}00 = \qty{225}{m}$. (b) Ánh sáng đi ngược lại \qty{225}{m} với tốc độ \qty{299.79}{m} mỗi micrô giây, mất \qty{0.75}{\micro s}. Nó tới nơi lúc $1{,}25 + 0{,}75 = \qty{2.00}{\micro s}$. (c) Chớp sáng đầu tiên, lúc tên lửa đi qua, tới Trái Đất lúc $t = 0$. Mỗi chớp sau phát ra từ chỗ xa hơn \qty{225}{m} và muộn hơn \qty{1.25}{\micro s}, nên các chớp sáng tới nơi cứ \qty{2.00}{\micro s} một lần. Đó là $\gamma(1 + \beta) = 1{,}25 \times 1{,}6 = 2$ lần chu kì trên tên lửa, tức hệ số của tia đi lùi. Ánh sáng quay về Trái Đất theo $x = -ct$.
:::

::: answer exr:lrt-matrix-numbers
(a) $ct' = \tfrac{13}{3}\,\mathrm{m}$ và $x' = -\tfrac{5}{3}\,\mathrm{m}$. (b) $\qty{16}{m^2}$ trong cả hai hệ quy chiếu.
:::

::: solution exr:lrt-matrix-numbers
(a) $\Lambda(0{,}8)$ có các hàng $(5/3, -4/3)$ và $(-4/3, 5/3)$. Vậy $ct' = \tfrac{5}{3} \times 5 - \tfrac{4}{3} \times 3 = \tfrac{13}{3}\,\mathrm{m}$ và $x' = -\tfrac{4}{3} \times 5 + \tfrac{5}{3} \times 3 = -\tfrac{5}{3}\,\mathrm{m}$. (b) Trong $S$, $25 - 9 = \qty{16}{m^2}$. Trong $S'$, $(169 - 25)/9 = 144/9 = \qty{16}{m^2}$.
:::

::: answer exr:lrt-boost-pair
(a) $0{,}929c$. (b) Cả hai công thức đều cho $\gamma = 2{,}69$. (c) Tích chỉ phụ thuộc vào $\beta_1 + \beta_2$ và $\beta_1\beta_2$.
:::

::: solution exr:lrt-boost-pair
(a) $\beta = (0{,}5 + 0{,}8)/(1 + 0{,}4) = 1{,}3/1{,}4 = 0{,}929$. (b) $\gamma_1 = 1{,}1547$ và $\gamma_2 = 1{,}6667$, nên $\gamma = 1{,}1547 \times 1{,}6667 \times 1{,}4 = 2{,}69$. Mặt khác $1/\sqrt{1 - 0{,}9286^2} = 1/0{,}3711 = 2{,}69$. (c) Theo @der:lrt-two-boosts, tích bằng $\gamma_1\gamma_2$ nhân với một ma trận có các phần tử $1 + \beta_1\beta_2$ và $-(\beta_1 + \beta_2)$. Đổi chỗ $\beta_1$ và $\beta_2$ không làm thay đổi lượng nào trong số đó, nên $\Lambda(\beta_1)\Lambda(\beta_2) = \Lambda(\beta_2)\Lambda(\beta_1)$.
:::

::: answer exr:lrt-galilean-matrix
(a) Ma trận có các hàng $(1, 0)$ và $(-\beta, 1)$. Định thức của nó bằng 1, và ma trận nghịch đảo có $+\beta$ thay cho $-\beta$. (b) Tích có phần tử $-(\beta_1 + \beta_2)$, nên tốc độ gộp là $(\beta_1 + \beta_2)c$. (c) Kết quả là $(1, 1 - \beta)$, không nằm trên một tia sáng; ánh sáng chuyển động với tốc độ $c - v$.
:::

::: solution exr:lrt-galilean-matrix
(a) Tính bằng mét, quy tắc có dạng $ct' = ct$ và $x' = x - \beta ct$. Vậy ma trận có các hàng $(1, 0)$ và $(-\beta, 1)$. Định thức của nó bằng $1 \times 1 - 0 \times (-\beta) = 1$. Ma trận nghịch đảo là chính ma trận ấy với $+\beta$, tức quy tắc Galilei với vận tốc $-v$. (b) Nhân hàng với cột, tích của các ma trận ứng với $\beta_2$ và $\beta_1$ có các hàng $(1, 0)$ và $(-\beta_1 - \beta_2, 1)$. Đó là quy tắc cho tốc độ $(\beta_1 + \beta_2)c$, không có giới hạn nào. (c) Cột $(1, 1)$ biến thành $(1, 1 - \beta)$, nên $x' = (1 - \beta)\,ct'$. Ánh sáng chuyển động với tốc độ $(1 - \beta)c = c - v$ trong $S'$. Ma trận Galilei giữ nguyên diện tích như một phép chuyển hệ, nhưng không giữ nguyên ánh sáng.
:::
