---
title: Sự giãn thời gian, sự co độ dài và độ trễ từ một công thức
source: content/R1-special-relativity/04-the-lorentz-transformation/02-lrt-consequences.md
source_hash: "da1b8f5a"
translator: agent
reviewed_by: ""
---

Chương 3 cần một đồng hồ ánh sáng cho sự giãn thời gian và một đồng hồ đi ngang qua cho sự co độ dài, còn Chương 2 cần một đoàn tàu cho độ trễ. Phép biến đổi Lorentz chứa cả ba. Mỗi hiệu ứng là một câu hỏi về hai sự kiện, và mỗi hiệu ứng cho một trong các hiệu tọa độ của chúng bằng không trong một hệ quy chiếu. Mục này đọc ba hiệu ứng ra từ @eq:lrt-boost.

## Phép biến đổi các hiệu tọa độ

Hãy lấy hai sự kiện có tọa độ $(x_1, t_1)$ và $(x_2, t_2)$ trong $S$. Viết $\Delta x = x_2 - x_1$ và $\Delta t = t_2 - t_1$, và viết tương tự với dấu phẩy trong $S'$. Phép biến đổi là tuyến tính, nên các hiệu tọa độ tuân theo cùng một quy tắc:

$$
\Delta x' = \gamma\,(\Delta x - v\,\Delta t), \qquad \Delta t' = \gamma\left(\Delta t - \frac{v\,\Delta x}{c^2}\right) .
$$ {#eq:lrt-differences}

Theo @eq:lrt-inverse, phép biến đổi ngược có cùng dạng, với $v$ được thay bằng $-v$. Hai sự kiện không cần dính dáng tới các gốc tọa độ. Chỉ khoảng cách giữa chúng là có mặt trong công thức.

## Sự giãn thời gian

Cho một đồng hồ đứng yên trong $S'$, và lấy hai tiếng tích tắc của nó làm hai sự kiện (@fig:lrt-three a). Đồng hồ có mặt ở cả hai sự kiện, nên $\Delta x' = 0$, và nó chỉ $\Delta t' = \Delta t_0$. Điều kiện được đặt trong $S'$, nên ta dùng phép biến đổi ngược:

$$
\Delta t = \gamma\left(\Delta t' + \frac{v\,\Delta x'}{c^2}\right) = \gamma\,\Delta t_0 .
$$

Đây chính là @eq:tdl-dilation. Dòng còn lại của phép biến đổi ngược cho $\Delta x = \gamma v\,\Delta t_0 = v\,\Delta t$: đồng hồ chuyển động với vận tốc $v$ trong $S$, đúng như phải thế.

Dòng thuận @eq:lrt-differences cho cùng kết quả theo một con đường khác. Trong $S$ đồng hồ chuyển động, nên $\Delta x = v\,\Delta t$. Khi đó $\Delta t' = \gamma\,\Delta t\,(1 - v^2/c^2) = \Delta t/\gamma$. Đi đường nào cũng vậy, đồng hồ có mặt ở cả hai sự kiện chỉ khoảng thời gian ngắn hơn.

## Sự co độ dài

Cho một thanh nằm yên trong $S'$, từ $x' = 0$ đến $x' = L_0$ (@fig:lrt-three b). Để đo nó trong $S$, ta đánh dấu hai đầu của nó cùng một thời điểm của $S$. Hai lần đánh dấu là hai sự kiện, nên $\Delta t = 0$, và khoảng cách giữa hai dấu là độ dài $L$ trong $S$, nên $\Delta x = L$. Điều kiện được đặt trong $S$, nên ta dùng dòng thuận:

$$
\Delta x' = \gamma\,(L - v \times 0) = \gamma L .
$$

Hai đầu thanh đứng yên trong $S'$, nên trong $S'$ hai dấu cũng nằm ở hai đầu thanh, và $\Delta x' = L_0$. Khi đó $L = L_0/\gamma$, chính là @eq:tdl-contraction.

Dòng thời gian cho thấy vì sao hệ quy chiếu của thanh phản đối. Hai lần đánh dấu có $\Delta t' = \gamma(0 - vL/c^2) = -\gamma vL/c^2$. Đối với $S'$, dấu ở đầu trước được đánh trước. Hai hệ quy chiếu đồng ý với nhau về các sự kiện và về mọi tọa độ của chúng. Chúng chỉ bất đồng về chuyện cách đánh dấu có công bằng hay không.

## Độ trễ của các đồng hồ chuyển động

Cho hai đồng hồ đứng yên trong $S'$ tại $x' = 0$ và $x' = L_0$ (@fig:lrt-three c). Chúng được chỉnh cùng giờ theo quy tắc Einstein trong $S'$. Đọc cả hai vào cùng một lúc của $S$, nên $\Delta t = 0$. Trong $S$, hai đồng hồ cách nhau $\Delta x = L_0/\gamma$, theo sự co độ dài vừa tìm được ở trên. Dòng thời gian của @eq:lrt-differences cho hiệu số chỉ của chúng:

$$
\Delta t' = \gamma\left(0 - \frac{v L_0}{\gamma c^2}\right) = -\frac{L_0 v}{c^2} .
$$

Đồng hồ phía trước, ở $x' = L_0$, chỉ ít hơn đồng hồ phía sau một lượng $L_0v/c^2$. Đó là @eq:pst-lag, và công thức này đúng chính xác khi $L_0$ là khoảng cách giữa hai đồng hồ trong hệ quy chiếu của chính chúng. Chương 2 tìm ra nó ở bậc nhất theo $v/c$, và @sec:tdl-length-contraction làm nó trở nên chính xác nhờ hai hiệu chỉnh. Ở đây nó hiện ra chỉ từ một dòng.

::: figure fig:lrt-three {fig=r1-04-three width=1}
Ba hiệu ứng từ một phép biến đổi, cho một đoàn tàu chuyển động dọc sân ga với tốc độ $0{,}6c$, nên $\gamma = 1{,}25$. (a) Một đồng hồ trên tàu đi qua hai đồng hồ của sân ga đặt cách nhau \qty{1.80}{km}. Hai đồng hồ sân ga chỉ hai số cách nhau \qty{10.0}{\micro s}, còn đồng hồ trên tàu chỉ \qty{8.0}{\micro s}. (b) Một đoàn tàu dài \qty{1.80}{km} khi đứng yên được đánh dấu hai đầu cùng một lúc trên sân ga, hai dấu cách nhau \qty{1.44}{km}. (c) Hai đồng hồ ở hai đầu đoàn tàu ấy, được chỉnh theo quy tắc Einstein trên tàu, được đọc cùng một lúc trên sân ga. Đồng hồ ở đuôi tàu chạy nhanh hơn \qty{3.6}{\micro s}.
:::

Ba hiệu ứng khác nhau ở chỗ hiệu tọa độ nào bằng không, và bằng không trong hệ quy chiếu nào:

| Hiệu ứng | Các sự kiện | Điều kiện | Kết quả |
| --- | --- | --- | --- |
| sự giãn thời gian | hai tiếng tích tắc của một đồng hồ đứng yên trong $S'$ | $\Delta x' = 0$ | $\Delta t = \gamma\,\Delta t'$ |
| sự co độ dài | hai đầu của một thanh đứng yên trong $S'$, đánh dấu cùng lúc trong $S$ | $\Delta t = 0$ | $\Delta x = \Delta x'/\gamma$ |
| độ trễ | hai đồng hồ đứng yên trong $S'$, đọc cùng lúc trong $S$ | $\Delta t = 0$ | $\Delta t' = -v\,\Delta x'/c^2$ |

Một bảng như thế giúp tránh một lỗi hay gặp. Công thức $\Delta t' = \gamma\,\Delta t$ không phải là một định luật cho mọi cặp sự kiện. Nó chỉ đúng khi $\Delta x = 0$, và $\Delta t = \gamma\,\Delta t'$ chỉ đúng khi $\Delta x' = 0$. Trong trường hợp chung, ta cần đến @eq:lrt-differences với đủ cả hai số hạng.

## Lại là đoàn tàu

Các con số của @ex:tdl-train suy ra được từ phép biến đổi chỉ trong vài dòng.

::: example ex:lrt-train (Đoàn tàu của Chương 3 qua phép biến đổi)
*Bài toán.* Một đoàn tàu chuyển động dọc sân ga với tốc độ $0{,}6c$. Hai đồng hồ A và B của sân ga cách nhau \qty{1.80}{km} và được chỉnh theo quy tắc Einstein. Một đồng hồ trên tàu đi qua A đúng lúc A và đồng hồ trên tàu cùng chỉ số không. Hãy dùng @eq:lrt-boost để tìm số chỉ của đồng hồ trên tàu khi nó đi qua B. Sau đó, trong hệ quy chiếu của đoàn tàu, hãy tìm số chỉ của B vào lúc đồng hồ trên tàu đi qua A.

*Lời giải.* Gọi sân ga là $S$ và đoàn tàu là $S'$, với đồng hồ trên tàu ở $x' = 0$ và A ở $x = 0$. Cuộc gặp của đồng hồ trên tàu với B là sự kiện $x = \qty{1800}{m}$, $t = 1800/(0{,}6 \times 299{,}79) = \qty{10.0}{\micro s}$. Thời điểm của nó trong $S'$ là

$$
t' = 1.25\left(10.0 - \frac{0.6 \times 1800}{299.79}\right) = 1.25\,(10.0 - 3.60) = \qty{8.0}{\micro s} ,
$$

và vị trí của nó là $x' = \gamma(x - vt) = 0$, vì $x = vt$ đối với đồng hồ trên tàu. Sự kiện xảy ra ngay tại đồng hồ trên tàu, đúng như phải thế. Với câu hỏi thứ hai, đồng hồ B luôn ở $x = \qty{1800}{m}$. Hãy tìm sự kiện trên B mà tại đó $t' = 0$, tức thời điểm đồng hồ trên tàu đi qua A trong hệ quy chiếu của đoàn tàu. Dòng thời gian cho $0 = t - vx/c^2$, nên $t = 0{,}6 \times 1800/299{,}79 = \qty{3.6}{\micro s}$.

*Kiểm tra.* Đây là ba con số của @fig:tdl-reciprocal. Đồng hồ trên tàu chỉ \qty{8.0}{\micro s} còn B chỉ \qty{10.0}{\micro s}, và trong hệ quy chiếu của đoàn tàu, B xuất phát sớm hơn \qty{3.6}{\micro s}.
:::

::: check chk:lrt-consequences
1. Một đồng hồ đứng yên trong $S'$ tích tắc mỗi giây một lần. Hai tiếng tích tắc có $\Delta x' = 0$ và $\Delta t' = \qty{1}{s}$. Tìm $\Delta x$ và $\Delta t$ khi $v = 0{,}8c$.
2. Hai sự kiện trong $S$ có $\Delta t = 0$ và $\Delta x = \qty{3.0}{m}$. Tìm $\Delta x'$ và $\Delta t'$ khi $v = 0{,}6c$.
3. Ở câu 2, trong $S'$ sự kiện nào xảy ra trước, sự kiện có $x$ lớn hơn hay sự kiện có $x$ nhỏ hơn?
4. Vì sao $\Delta x'$ ở câu 2 lại lớn hơn \qty{3.0}{m}, trong khi thanh chuyển động thì ngắn đi?
:::
