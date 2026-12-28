---
title: Lời giải
source: content/R1-special-relativity/04-the-lorentz-transformation/solutions.md
source_hash: "0eb0f096"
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

::: answer chk:lrt-velocities
1. Theo @eq:lrt-add, $u = (-0{,}5c + 0{,}5c)/(1 - 0{,}25) = 0$. Tàu thăm dò đứng yên đối với Trái Đất.
2. $u = (c + 0{,}8c)/(1 + 0{,}8) = 1{,}8c/1{,}8 = c$.
3. $1 - \beta_u = 0{,}1 \times 0{,}1/(1 + 0{,}81) = 0{,}01/1{,}81 = 0{,}0055$, nên $\beta_u = 0{,}9945$.
4. $u_x = (0 + 0{,}8c)/(1 + 0) = 0{,}8c$ và $u_y = 0$. Hòn đá giữ nguyên vận tốc của tên lửa.
:::

::: answer chk:lrt-rapidity
1. $\phi = \tfrac12 \ln(1{,}8/0{,}2) = \tfrac12 \ln 9 = \ln 3 = 1{,}099$.
2. Độ nhanh bằng 2, nên $\beta = \tanh 2 = (e^4 - 1)/(e^4 + 1) = 53{,}60/55{,}60 = 0{,}964$.
3. Chuỗi cho $\phi = \beta + \beta^3/3 + \dots$, và $\beta^3/3 = 3{,}3 \times 10^{-7}$ khi $\beta = 0{,}01$.
4. $g\tau/c = 0{,}5 \times 1{,}0326 = 0{,}5163$, nên $\beta = \tanh 0{,}5163 = 0{,}475$.
:::

::: answer chk:lrt-fizeau
1. $f = 1 - 1/1{,}50^2 = 1 - 0{,}444 = 0{,}556$.
2. Theo @eq:lrt-fizeau-shift, cả hai độ dịch đều mang cùng thừa số $8Ln^2w/(\lambda c)$. Tỉ số của chúng là $f/1 = f$, và bước sóng triệt tiêu.
3. Độ dịch tỉ lệ với $w$, nên bằng $0{,}40 \times 4/7{,}059 = 0{,}23$ vân.
4. $f = 1 - 1/1{,}0003^2 = 0{,}0006$. Độ dịch chỉ bằng phần ấy của độ dịch ứng với sự kéo theo hoàn toàn, thấp hơn rất xa một phần mười vân.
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
(a) $vx/c^2 = 250 \times 5{,}0 \times 10^6/(2{,}998 \times 10^8)^2 = \qty{1.39e-8}{s}$, chừng \qty{14}{ns}. (b) Theo @eq:pst-gamma-small, $\gamma - 1 = \beta^2/2 = (250/2{,}998 \times 10^8)^2/2 = 3{,}5 \times 10^{-13}$. Khi đó $x(\gamma - 1) = 5{,}0 \times 10^6 \times 3{,}5 \times 10^{-13} = \qty{1.7e-6}{m}$. (c) Một đồng hồ chính xác tới một nanô giây thấy được \qty{14}{ns}, nên số hạng thời gian nằm trong tầm đo. Một thay đổi \qty{1.7}{\micro m} trên \qty{5000}{km} thì không. Số hạng thời gian là bậc một theo $v/c$, còn hệ số $\gamma$ chỉ là bậc hai.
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
(a) Với $t = 0$, $x' = \gamma x$, nên $x = x'/\gamma$. Ở tốc độ $0{,}8c$, $\gamma = 5/3$, nên các vạch dấu nằm ở $x = 0$ và $x = 2{,}00 \times 0{,}6 = \qty{1.20}{m}$. (b) Dòng thời gian cho $t' = \gamma(0 - vx/c^2) = -\tfrac{5}{3} \times 0{,}8 \times 1{,}20/(2{,}998 \times 10^8) = \qty{-5.34e-9}{s}$. Vạch dấu ở đầu trước được vạch sớm hơn $t' = 0$ một khoảng \qty{5.34}{ns}. (c) Ánh sáng đi được \qty{0.2998}{m} trong một nanô giây, nên trong \qty{5.34}{ns} cây thước lùi $0{,}8 \times 0{,}2998 \times 5{,}34 = \qty{1.28}{m}$. Vạch dấu ở đầu trước được vạch tại $x' = \qty{2.00}{m}$, nên lúc $t' = 0$ nó ở $2{,}00 - 1{,}28 = \qty{0.72}{m}$. (d) Vạch dấu ở đầu sau được vạch tại $x' = 0$ lúc $t' = 0$. Vậy tại cùng một thời điểm của $S'$, hai vạch dấu cách nhau \qty{0.72}{m}. Trên cây thước chúng cách nhau \qty{1.20}{m}, mà cây thước chuyển động với tốc độ $0{,}8c$ trong $S'$, nên đối với $S'$ khoảng cách ấy co lại còn $1{,}20 \times 0{,}6 = \qty{0.72}{m}$. Mỗi hệ quy chiếu đều thấy độ dài của hệ kia ngắn lại, và độ trễ giữa hai lần vạch dấu làm hai cách kể khớp với nhau.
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

::: answer exr:lrt-add-numbers
(a) $0{,}966c$. (b) $0{,}727c$, vẫn hướng về phía trước. (c) $1{,}4c$ và $0{,}4c$.
:::

::: solution exr:lrt-add-numbers
(a) Theo @eq:lrt-add với $u' = 0{,}5c$ và $v = 0{,}9c$, $u = (0{,}5 + 0{,}9)c/(1 + 0{,}45) = 1{,}4c/1{,}45 = 0{,}966c$. (b) Lúc này $u' = -0{,}5c$, nên $u = (-0{,}5 + 0{,}9)c/(1 - 0{,}45) = 0{,}4c/0{,}55 = 0{,}727c$. Đối với Trái Đất, tàu thăm dò vẫn chuyển động về phía trước. (c) Các tổng Galilei là $1{,}4c$ và $0{,}4c$. Tổng thứ nhất vượt $c$, còn tổng thứ hai quá nhỏ, vì mẫu số $1 - 0{,}45$ làm kết quả lớn lên.
:::

::: answer exr:lrt-closing
(a) $0{,}9945c$. (b) $1{,}8c$. (c) Không vật nào và không tín hiệu nào chuyển động với tốc độ ấy.
:::

::: solution exr:lrt-closing
(a) Cho tên lửa A chuyển động với $v = 0{,}9c$, và tên lửa B với $u = -0{,}9c$ trong hệ quy chiếu của Trái Đất. Theo @eq:lrt-add-inverse, trong hệ quy chiếu của A, B chuyển động với $u' = (-0{,}9 - 0{,}9)c/(1 + 0{,}81) = -1{,}8c/1{,}81 = -0{,}9945c$. (b) Trong hệ quy chiếu của Trái Đất, mỗi giây mỗi tên lửa đi được $0{,}9c$ về phía chiếc kia, nên khoảng cách giảm với tốc độ $1{,}8c$. (c) Tốc độ ở (b) là tốc độ thay đổi của khoảng cách giữa hai vật, cả hai đều đo trong hệ quy chiếu của Trái Đất. Đó không phải vận tốc của vật nào trong hệ quy chiếu nào, và không có gì đi qua khoảng cách ấy với tốc độ đó. Các tiên đề giới hạn tốc độ của vật và của tín hiệu, nên tốc độ $1{,}8c$ không vi phạm quy tắc nào.
:::

::: answer exr:lrt-across-numbers
(a) $u_x = 0{,}8c$ và $u_y = 0{,}36c$. (b) $0{,}877c$ ở góc $24{,}2^\circ$. (c) $1{,}00c$.
:::

::: solution exr:lrt-across-numbers
(a) Ở đây $u'_x = 0$, $u'_y = 0{,}6c$ và $\gamma = 5/3$. Theo @eq:lrt-add-across, $u_x = 0{,}8c$ và $u_y = 0{,}6c/(5/3) = 0{,}36c$. (b) Tốc độ là $\sqrt{0{,}64 + 0{,}1296}\,c = \sqrt{0{,}7696}\,c = 0{,}877c$. Góc là $\arctan(0{,}36/0{,}8) = 24{,}2^\circ$. (c) Quy tắc Galilei giữ nguyên $u_y = 0{,}6c$, nên tốc độ theo quy tắc ấy là $\sqrt{0{,}64 + 0{,}36}\,c = 1{,}00c$, nhanh bằng ánh sáng.
:::

::: answer exr:lrt-light-any-angle
(a) Bình phương của tốc độ bằng $c^2$. (b) $\cos\theta = u_x/c$. (c) $53{,}1^\circ$.
:::

::: hint exr:lrt-light-any-angle
Ở câu (a), dùng $1 - \beta^2 = 1/\gamma^2$ và $\sin^2\theta' = 1 - \cos^2\theta'$ ở tử số.
:::

::: solution exr:lrt-light-any-angle
(a) Theo @eq:lrt-add-across với $v = \beta c$,

$$
u_x = c\,\frac{\cos\theta' + \beta}{1 + \beta\cos\theta'} , \qquad u_y = c\,\frac{\sin\theta'}{\gamma\,(1 + \beta\cos\theta')} .
$$

Tổng các bình phương có mẫu số $(1 + \beta\cos\theta')^2$. Với $1/\gamma^2 = 1 - \beta^2$, tử số của nó bằng $c^2$ nhân với

$$
(\cos\theta' + \beta)^2 + (1 - \beta^2)\sin^2\theta' = 1 + 2\beta\cos\theta' + \beta^2\cos^2\theta' = (1 + \beta\cos\theta')^2 .
$$

Bước ở giữa dùng $\cos^2\theta' + \sin^2\theta' = 1$ và $\beta^2 - \beta^2\sin^2\theta' = \beta^2\cos^2\theta'$. Vậy $u_x^2 + u_y^2 = c^2$. (b) Tốc độ bằng $c$, nên $\cos\theta = u_x/c$, chính là công thức cần chứng minh. (c) Khi $\theta' = 90^\circ$, $\cos\theta = 0{,}6$ và $\theta = 53{,}1^\circ$. Trong $S$, ánh sáng nghiêng về phía trước. Chương 10 gặp lại sự đổi hướng này dưới tên hiện tượng quang sai.
:::

::: answer exr:lrt-rapidity-numbers
(a) $\ln 2 = 0{,}693$ và $\ln 3 = 1{,}099$. (b) $\ln 6$, và $\beta = 35/37 = 0{,}9459$. (c) Cùng kết quả.
:::

::: solution exr:lrt-rapidity-numbers
(a) Theo @eq:lrt-rapidity, $\tfrac12 \ln(1{,}6/0{,}4) = \tfrac12 \ln 4 = \ln 2$ và $\tfrac12 \ln(1{,}8/0{,}2) = \tfrac12 \ln 9 = \ln 3$. (b) Tổng là $\ln 2 + \ln 3 = \ln 6$. Khi đó $e^{2\phi} = 36$ và $\beta = (36 - 1)/(36 + 1) = 35/37 = 0{,}9459$. (c) Theo @eq:lrt-two-boosts, $\beta = (0{,}6 + 0{,}8)/(1 + 0{,}48) = 1{,}4/1{,}48 = 0{,}9459$.
:::

::: answer exr:lrt-ten-boosts
(a) $0{,}763c$. (b) 27 phép chuyển hệ. (c) $1{,}0c$.
:::

::: solution exr:lrt-ten-boosts
(a) Một phép chuyển hệ có độ nhanh $\tfrac12 \ln(1{,}1/0{,}9) = 0{,}10034$. Mười phép có $1{,}0034$, nên $\beta = \tanh 1{,}0034 = 0{,}763$. (b) Độ nhanh của $0{,}99c$ là $\tfrac12 \ln(1{,}99/0{,}01) = \tfrac12 \ln 199 = 2{,}6467$. Khi đó $2{,}6467/0{,}10034 = 26{,}4$, nên 26 phép chuyển hệ còn thiếu, còn 27 phép thì vượt $0{,}99c$. (c) Quy tắc Galilei cộng mười lần $0{,}1c$ và cho $1{,}0c$, tức tốc độ ánh sáng.
:::

::: answer exr:lrt-doppler-rapidity
(a) Cả hai đều bằng $\sqrt{(1 \pm \beta)/(1 \mp \beta)}$. (b) Hệ số của hai phép chuyển hệ là $e^{\phi_1}e^{\phi_2}$, và nó phải bằng $e^{\phi}$.
:::

::: solution exr:lrt-doppler-rapidity
(a) Vì $\gamma = 1/\sqrt{(1 - \beta)(1 + \beta)}$, tích $\gamma(1 + \beta)$ bằng $\sqrt{(1 + \beta)/(1 - \beta)}$. Theo @eq:lrt-rapidity, căn ấy bằng $e^\phi$. Tương tự, $\gamma(1 - \beta) = \sqrt{(1 - \beta)/(1 + \beta)} = e^{-\phi}$. (b) Theo @eq:lrt-light-rays, phép chuyển hệ thứ nhất nhân cột $(1, -1)$ với $e^{\phi_1}$, và phép thứ hai nhân kết quả với $e^{\phi_2}$. Cũng theo phương trình ấy, phép chuyển hệ gộp nhân cột với $e^{\phi}$. Vậy $e^{\phi} = e^{\phi_1}e^{\phi_2} = e^{\phi_1 + \phi_2}$, và $\phi = \phi_1 + \phi_2$.
:::

::: answer exr:lrt-rocket-trip
(a) $0{,}950c$. (b) 3,54 năm. (c) 5,87 năm.
:::

::: hint exr:lrt-rocket-trip
Dùng dòng thứ hai của @eq:lrt-rocket để tìm $g\tau/c$ ở giữa chuyến đi. Nửa sau là ảnh đối xứng của nửa đầu.
:::

::: solution exr:lrt-rocket-trip
(a) Ở giữa chuyến đi, $x = 2{,}12$ năm ánh sáng. Theo @eq:lrt-rocket, $\cosh(g\tau/c) = 1 + 2{,}12/0{,}9684 = 3{,}1892$. Khi đó $\sinh(g\tau/c) = \sqrt{3{,}1892^2 - 1} = 3{,}0284$, và tốc độ lớn nhất là $\beta = \sinh/\cosh = 3{,}0284/3{,}1892 = 0{,}950$. (b) Độ nhanh là $g\tau/c = \ln(3{,}1892 + 3{,}0284) = \ln 6{,}2176 = 1{,}8274$. Vậy nửa đầu mất $\tau = 1{,}8274 \times 0{,}9684 = 1{,}7697$ năm của phi hành đoàn. Nửa sau là ảnh đối xứng và mất thời gian bằng thế, tổng cộng 3,54 năm. (c) Đối với Trái Đất, nửa đầu mất $t = 0{,}9684 \times 3{,}0284 = 2{,}9327$ năm, nên chuyến đi kéo dài 5,87 năm. Ánh sáng cần 4,24 năm, nên tên lửa tới nơi sau ánh sáng, đúng như phải thế.
:::

::: answer exr:lrt-drag-second-order
(a) Khai triển $1/(1 + w/(nc))$ tới bậc hai cho kết quả. (b) \qty{5.5e-8}{m/s}, cỡ $2 \times 10^{-8}$ của $fw$.
:::

::: hint exr:lrt-drag-second-order
Đặt $\epsilon = w/(nc)$, rồi dùng $1/(1 + \epsilon) = 1 - \epsilon + \epsilon^2$ tới bậc hai.
:::

::: solution exr:lrt-drag-second-order
(a) Đặt $\epsilon = w/(nc)$. Tới bậc hai, $1/(1 + \epsilon) = 1 - \epsilon + \epsilon^2$. Khi đó

$$
u = \left(\frac{c}{n} + w\right)\left(1 - \frac{w}{nc} + \frac{w^2}{n^2c^2}\right) = \frac{c}{n} + w - \frac{w}{n^2} - \frac{w^2}{nc} + \frac{w^2}{n^3c} ,
$$

trong đó đã bỏ một số hạng bậc ba. Hai số hạng cuối gộp lại thành $-(w^2/(nc))(1 - 1/n^2) = -fw^2/(nc)$. (b) Với $f = 0{,}4372$, $fw^2/(nc) = 0{,}4372 \times 7{,}059^2/(1{,}333 \times 2{,}998 \times 10^8) = 21{,}79/(3{,}996 \times 10^8) = \qty{5.45e-8}{m/s}$. Phần thêm vào bậc nhất là $fw = \qty{3.086}{m/s}$, nên tỉ số là $1{,}8 \times 10^{-8}$.
:::

::: answer exr:lrt-fizeau-air
(a) $f = 0{,}00058$. (b) 0,00048 vân. (c) Không.
:::

::: solution exr:lrt-fizeau-air
(a) $f = 1 - 1/1{,}00029^2 = 1 - 0{,}99942 = 0{,}00058$. Khi $n$ gần 1, $f$ xấp xỉ $2(n - 1)$. (b) Độ dịch kép tỉ lệ với $f$, nên bằng $0{,}82 \times 0{,}00058 = 0{,}00048$ vân. Fizeau in 0,000465, vì ông dùng một chiết suất của không khí hơi khác. (c) Một phần mười vân lớn hơn cỡ 200 lần, nên độ dịch quá nhỏ để thấy được. Sự kéo theo hoàn toàn sẽ cho 0,82 vân, và ông sẽ thấy ngay.
:::

::: answer exr:lrt-fizeau-wavelength
(a) \qty{541}{nm}. (b) Màu lục.
:::

::: solution exr:lrt-fizeau-wavelength
(a) Giải @eq:lrt-fizeau-shift theo bước sóng: $\lambda = 8Ln^2fw/(c\,\Delta N)$. Với $f = 1$ và $n^2 = 1{,}7769$, $\lambda = 8 \times 1{,}487 \times 1{,}7769 \times 7{,}059/(2{,}998 \times 10^8 \times 0{,}92) = 149{,}21/(2{,}758 \times 10^8) = \qty{5.41e-7}{m}$, tức \qty{541}{nm}. (b) Ánh sáng \qty{541}{nm} có màu lục, gần giữa vùng nhìn thấy và gần đỉnh phổ ánh sáng mặt trời. Một bước sóng khác sẽ thay đổi cả hai dự đoán của Fizeau theo cùng một hệ số, và hoàn toàn không đổi tỉ số của chúng.
:::
